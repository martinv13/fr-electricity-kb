"""Parse a sequence diagram YAML block into dataclasses."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

import yaml

VALID_STYLES: frozenset[Optional[str]] = frozenset({None, "return", "financial", "self"})


@dataclass
class Actor:
    id: str
    label: str
    color: Optional[str] = None


@dataclass
class Message:
    from_actor: str
    to_actor: str
    label: str
    data: list[str] = field(default_factory=list)
    style: Optional[str] = None  # None | 'return' | 'financial' | 'self'


@dataclass
class Phase:
    id: str
    label: str
    messages: list[Message]
    note: Optional[str] = None
    loop: bool = False


@dataclass
class Diagram:
    actors: list[Actor]
    phases: list[Phase]


class ParseError(ValueError):
    pass


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _require(mapping: dict, key: str, context: str) -> object:
    if key not in mapping:
        raise ParseError(f"{context} : champ requis manquant '{key}'")
    return mapping[key]


def _parse_actor(raw: object, index: int) -> Actor:
    if not isinstance(raw, dict):
        raise ParseError(f"Acteur #{index} doit être un mapping")
    _require(raw, "id", f"Acteur #{index}")
    _require(raw, "label", f"Acteur #{index}")
    color = raw.get("color")
    if color is not None and not isinstance(color, str):
        raise ParseError(f"Acteur #{index} : 'color' doit être une chaîne hex")
    return Actor(id=str(raw["id"]), label=str(raw["label"]), color=color)


def _parse_message(raw: object, phase_id: str, index: int, actor_ids: set[str]) -> Message:
    ctx = f"Phase '{phase_id}', message #{index}"
    if not isinstance(raw, dict):
        raise ParseError(f"{ctx} doit être un mapping")
    _require(raw, "from", ctx)
    _require(raw, "to", ctx)
    _require(raw, "label", ctx)

    from_id = str(raw["from"])
    to_id = str(raw["to"])
    if from_id not in actor_ids:
        raise ParseError(f"{ctx} : unknown actor id '{from_id}'")
    if to_id not in actor_ids:
        raise ParseError(f"{ctx} : unknown actor id '{to_id}'")

    style = raw.get("style")
    if style not in VALID_STYLES:
        valid = sorted(s for s in VALID_STYLES if s is not None)
        raise ParseError(f"{ctx} : invalid style '{style}', valeurs acceptées : {valid}")

    data = raw.get("data", [])
    if not isinstance(data, list):
        raise ParseError(f"{ctx} : 'data' doit être une liste")

    return Message(
        from_actor=from_id,
        to_actor=to_id,
        label=str(raw["label"]),
        data=[str(d) for d in data],
        style=style,
    )


def _parse_phase(raw: object, index: int, actor_ids: set[str]) -> Phase:
    if not isinstance(raw, dict):
        raise ParseError(f"Phase #{index} doit être un mapping")
    _require(raw, "id", f"Phase #{index}")
    _require(raw, "label", f"Phase #{index}")
    _require(raw, "messages", f"Phase #{index}")

    phase_id = str(raw["id"])
    messages_raw = raw["messages"]
    if not isinstance(messages_raw, list):
        raise ParseError(f"Phase '{phase_id}' : 'messages' doit être une liste")
    if len(messages_raw) == 0:
        raise ParseError(f"Phase '{phase_id}' : 'messages' ne peut pas être vide")

    return Phase(
        id=phase_id,
        label=str(raw["label"]),
        messages=[_parse_message(m, phase_id, i, actor_ids) for i, m in enumerate(messages_raw)],
        note=str(raw["note"]) if raw.get("note") is not None else None,
        loop=bool(raw.get("loop", False)),
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def parse(source: str) -> Diagram:
    """Parse a YAML string and return a :class:`Diagram`.

    Raises :class:`ParseError` on any schema or validation problem.
    """
    try:
        data = yaml.safe_load(source)
    except yaml.YAMLError as exc:
        raise ParseError(f"YAML invalide : {exc}") from exc

    if not isinstance(data, dict):
        raise ParseError("Le document YAML doit être un mapping à la racine")

    _require(data, "actors", "Racine")
    _require(data, "phases", "Racine")

    actors_raw = data["actors"]
    if not isinstance(actors_raw, list) or len(actors_raw) == 0:
        raise ParseError("'actors' doit être une liste non vide")

    actors = [_parse_actor(a, i) for i, a in enumerate(actors_raw)]

    actor_ids = {a.id for a in actors}
    if len(actor_ids) != len(actors):
        raise ParseError("Les IDs d'acteurs doivent être uniques")

    phases_raw = data["phases"]
    if not isinstance(phases_raw, list) or len(phases_raw) == 0:
        raise ParseError("'phases' doit être une liste non vide")

    phases = [_parse_phase(p, i, actor_ids) for i, p in enumerate(phases_raw)]

    return Diagram(actors=actors, phases=phases)
