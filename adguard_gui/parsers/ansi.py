from __future__ import annotations

import re

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def strip_ansi(text: str | bytes) -> str:
    """Strip ANSI escape sequences.

    Accepts bytes as well as str: some adguardvpn-cli subcommands (e.g. the
    update path) return raw bytes, and ui/pages/about.py feeds their output
    here directly, which crashed with
    "TypeError: cannot use a string pattern on a bytes-like object".
    """
    if isinstance(text, bytes):
        text = text.decode("utf-8", errors="replace")
    return ANSI_RE.sub("", text)
