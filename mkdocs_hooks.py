"""MkDocs hook — ensure project root is on sys.path.

Required so that ``!!python/name:plugins.sequence.fence.fence_sequence``
resolves correctly when MkDocs loads mkdocs.yml.
"""

import sys
from pathlib import Path

_root = str(Path(__file__).parent)
if _root not in sys.path:
    sys.path.insert(0, _root)
