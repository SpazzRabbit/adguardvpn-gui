"""Parsing helpers for `adguardvpn-cli check-update` and version output.

Reconstructed module: the file referenced by services/command_runner.py
was never committed to the repository (see issue #2). Signatures match
the call sites in command_runner.py; the return object is attribute-based
to match usage in ui/pages/home.py and ui/pages/about.py.
"""

from __future__ import annotations

import re
from types import SimpleNamespace

_VERSION_RE = re.compile(r"v?\d+\.\d+(?:\.\d+)*")


def parse_cli_version(output: str) -> str:
    """Extract the CLI version string (e.g. 'v1.7.12') from output."""
    m = _VERSION_RE.search(output or "")
    return m.group(0) if m else (output or "").strip()


def parse_check_update(output: str, current: str = "") -> SimpleNamespace:
    """Parse `check-update` output into an UpdateInfo-like object."""
    text = (output or "").lower()
    m = _VERSION_RE.search(output or "")
    return SimpleNamespace(
        current=current or "",
        latest=m.group(0) if m else "",
        # Conservative detection; refine once real CLI output is known.
        available=bool("new version" in text or ("update" in text and "no update" not in text)),
        raw=output or "",
    )
