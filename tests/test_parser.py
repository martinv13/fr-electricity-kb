"""Tests for plugins.sequence.parser."""

from pathlib import Path

import pytest

from sequence_plugin.parser import (
    Actor,
    Diagram,
    Message,
    ParseError,
    Phase,
    parse,
)

FIXTURES = Path(__file__).parent / "fixtures"
FOURNISSEUR_YAML = (FIXTURES / "fournisseur.yaml").read_text()


# ---------------------------------------------------------------------------
# Happy-path: fixture complète
# ---------------------------------------------------------------------------

class TestFournisseurFixture:
    def setup_method(self):
        self.d = parse(FOURNISSEUR_YAML)

    def test_returns_diagram(self):
        assert isinstance(self.d, Diagram)

    def test_actor_count(self):
        assert len(self.d.actors) == 5

    def test_phase_count(self):
        assert len(self.d.phases) == 5

    def test_actor_ids_order(self):
        assert [a.id for a in self.d.actors] == ["C", "F", "G", "B", "R"]

    def test_actor_labels(self):
        labels = {a.id: a.label for a in self.d.actors}
        assert labels["C"] == "Client"
        assert labels["F"] == "Fournisseur"
        assert labels["R"] == "RTE"

    def test_actors_no_custom_color(self):
        for actor in self.d.actors:
            assert actor.color is None

    # --- Phases ---

    def test_phase_labels(self):
        assert self.d.phases[0].label == "Contractualisation"
        assert self.d.phases[4].label == "Équilibrage et écarts"

    def test_phase_message_counts(self):
        expected = [3, 2, 3, 3, 4]
        assert [len(p.messages) for p in self.d.phases] == expected

    def test_phase_loop_flag(self):
        assert self.d.phases[2].loop is True   # P3
        assert self.d.phases[0].loop is False  # P1

    def test_phase_notes(self):
        assert self.d.phases[2].note == "boucle quotidienne J-1"
        assert self.d.phases[3].note == "mensuelle"
        assert self.d.phases[0].note is None

    # --- Messages : styles ---

    def test_style_return(self):
        # P1 message 1 : Offre tarifaire
        msg = self.d.phases[0].messages[1]
        assert msg.style == "return"
        assert msg.from_actor == "F"
        assert msg.to_actor == "C"

    def test_style_self(self):
        p5_messages = self.d.phases[4].messages
        self_msgs = [m for m in p5_messages if m.style == "self"]
        assert len(self_msgs) == 1
        assert self_msgs[0].from_actor == "R"
        assert self_msgs[0].to_actor == "R"

    def test_style_financial(self):
        p4_messages = self.d.phases[3].messages
        fin_msgs = [m for m in p4_messages if m.style == "financial"]
        assert len(fin_msgs) == 1
        assert fin_msgs[0].from_actor == "C"

    def test_style_none_default(self):
        # P1 message 0 : "Demande d'offre" — pas de style
        msg = self.d.phases[0].messages[0]
        assert msg.style is None

    # --- Messages : data ---

    def test_message_data_list(self):
        msg = self.d.phases[0].messages[0]  # "Demande d'offre"
        assert "infos PDL" in msg.data
        assert "profil de conso" in msg.data

    def test_message_no_data_is_empty_list(self):
        msg = self.d.phases[0].messages[2]  # "Contrat signé"
        assert msg.data == []

    def test_all_data_items_are_strings(self):
        for phase in self.d.phases:
            for msg in phase.messages:
                assert all(isinstance(d, str) for d in msg.data)


# ---------------------------------------------------------------------------
# Happy-path : cas simples construits inline
# ---------------------------------------------------------------------------

MINIMAL_YAML = """
actors:
  - id: A
    label: Actor A
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: B
        label: Hello
"""


def test_minimal_diagram():
    d = parse(MINIMAL_YAML)
    assert len(d.actors) == 2
    assert len(d.phases) == 1
    assert d.phases[0].messages[0].label == "Hello"


def test_actor_custom_color():
    yaml_src = """
actors:
  - id: A
    label: Actor A
    color: "#ff0000"
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: A
        label: Self
"""
    d = parse(yaml_src)
    assert d.actors[0].color == "#ff0000"


def test_self_message_same_actor():
    yaml_src = """
actors:
  - id: X
    label: System X
phases:
  - id: P1
    label: Internal
    messages:
      - from: X
        to: X
        label: Compute
        style: self
"""
    d = parse(yaml_src)
    msg = d.phases[0].messages[0]
    assert msg.from_actor == "X"
    assert msg.to_actor == "X"
    assert msg.style == "self"


# ---------------------------------------------------------------------------
# Error cases
# ---------------------------------------------------------------------------

def test_error_invalid_yaml():
    with pytest.raises(ParseError, match="YAML invalide"):
        parse("{ invalid: yaml: content: [")


def test_error_not_a_mapping():
    with pytest.raises(ParseError, match="mapping"):
        parse("- item1\n- item2\n")


def test_error_missing_actors_key():
    with pytest.raises(ParseError, match="actors"):
        parse("phases: [{id: P1, label: L, messages: [{from: A, to: A, label: x}]}]")


def test_error_missing_phases_key():
    with pytest.raises(ParseError, match="phases"):
        parse("actors: [{id: A, label: A}]")


def test_error_actors_empty_list():
    with pytest.raises(ParseError, match="non vide"):
        parse("actors: []\nphases: [{id: P1, label: L, messages: []}]")


def test_error_phases_empty_list():
    with pytest.raises(ParseError, match="non vide"):
        parse("actors: [{id: A, label: A}]\nphases: []")


def test_error_duplicate_actor_ids():
    yaml_src = """
actors:
  - id: A
    label: Alpha
  - id: A
    label: Alpha2
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: A
        label: Hello
"""
    with pytest.raises(ParseError, match="uniques"):
        parse(yaml_src)


def test_error_actor_missing_id():
    yaml_src = """
actors:
  - label: No ID here
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: A
        label: x
"""
    with pytest.raises(ParseError, match="'id'"):
        parse(yaml_src)


def test_error_actor_missing_label():
    yaml_src = """
actors:
  - id: A
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: A
        label: x
"""
    with pytest.raises(ParseError, match="'label'"):
        parse(yaml_src)


def test_error_unknown_from_actor():
    yaml_src = """
actors:
  - id: A
    label: Actor A
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: UNKNOWN
        to: A
        label: Hello
"""
    with pytest.raises(ParseError, match="unknown actor id 'UNKNOWN'"):
        parse(yaml_src)


def test_error_unknown_to_actor():
    yaml_src = """
actors:
  - id: A
    label: Actor A
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: UNKNOWN
        label: Hello
"""
    with pytest.raises(ParseError, match="unknown actor id 'UNKNOWN'"):
        parse(yaml_src)


def test_error_invalid_style():
    yaml_src = """
actors:
  - id: A
    label: Actor A
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: B
        label: Hello
        style: dashed
"""
    with pytest.raises(ParseError, match="invalid style 'dashed'"):
        parse(yaml_src)


def test_error_message_missing_label():
    yaml_src = """
actors:
  - id: A
    label: Actor A
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: B
"""
    with pytest.raises(ParseError, match="'label'"):
        parse(yaml_src)


def test_error_phase_missing_messages():
    yaml_src = """
actors:
  - id: A
    label: Actor A
phases:
  - id: P1
    label: Phase 1
"""
    with pytest.raises(ParseError, match="'messages'"):
        parse(yaml_src)


def test_error_phase_empty_messages():
    yaml_src = """
actors:
  - id: A
    label: Actor A
phases:
  - id: P1
    label: Phase 1
    messages: []
"""
    with pytest.raises(ParseError, match="vide"):
        parse(yaml_src)


def test_error_data_not_a_list():
    yaml_src = """
actors:
  - id: A
    label: Actor A
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: B
        label: Hello
        data: "not a list"
"""
    with pytest.raises(ParseError, match="liste"):
        parse(yaml_src)
