# Absorbed from upstream #1297 (author nkakonas); the original test used
# `cd`, which is a shell builtin and not in get_all_executables().

import pytest

from thefuck.rules.upper_to_lower_case import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize(
    "script, output",
    [
        ("LS", "command not found"),
        ("LS -A", "command not found"),
    ],
)
def test_match(script, output, monkeypatch):
    monkeypatch.setattr(
        "thefuck.rules.upper_to_lower_case.which",
        lambda command: None,
    )
    monkeypatch.setattr(
        "thefuck.rules.upper_to_lower_case.get_all_executables",
        lambda: ["ls"],
    )
    assert match(Command(script, output))


@pytest.mark.parametrize(
    "script, output",
    [
        ("ls", ""),
        ("cd thefuck", ""),
        ("mv tests testing", ""),
        ("git add .", ""),
    ],
)
def test_not_match(script, output):
    assert not match(Command(script, output))


@pytest.mark.parametrize(
    "script, output, new_command",
    [
        ("LS", "command not found", "ls"),
        ("CAT README.MD", "command not found", "cat readme.md"),
        ("GIT ADD .", "command not found", "git add ."),
        ("MV TESTS TESTING", "command not found", "mv tests testing"),
    ],
)
def test_get_new_command(script, output, new_command):
    assert get_new_command(Command(script, output)) == new_command
