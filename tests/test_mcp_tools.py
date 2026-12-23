"""A tool that cannot answer yet must say so where an agent chooses it, not only when called."""

from __future__ import annotations

import sqlite3

import pytest

from sgcorpus.mcp import tools


@pytest.mark.parametrize("spec", tools.TOOL_SPECS, ids=lambda spec: spec["name"])
def test_descriptions_match_what_is_available(spec: dict) -> None:
    says_unavailable = spec["description"].startswith(tools.NOT_AVAILABLE)
    try:
        answer = tools.handle(sqlite3.connect(":memory:"), spec["name"], {})
    except (KeyError, sqlite3.Error):  # it tried to do the work
        answer = {}
    assert (answer.get("error") == "out_of_coverage") is says_unavailable
