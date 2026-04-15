from __future__ import annotations

import re
from collections.abc import Mapping, Sequence

# Full-string match only: NRIC/FIN-shaped tokens must not appear in demo payloads.
_NRIC_LIKE = re.compile(r"^[STFGM]\d{7}[A-Z]$")


def assert_payload_has_no_nric_like_strings(value: object) -> None:
    """Raise ValueError if any string in nested JSON-like data matches NRIC/FIN shape."""
    stack: list[object] = [value]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            if _NRIC_LIKE.fullmatch(node):
                raise ValueError(
                    "Disallowed NRIC/FIN-shaped token in payload (use DEMO-* synthetic IDs only)."
                )
        elif isinstance(node, Mapping):
            stack.extend(node.values())
        elif isinstance(node, Sequence) and not isinstance(node, (str, bytes, bytearray)):
            stack.extend(node)
