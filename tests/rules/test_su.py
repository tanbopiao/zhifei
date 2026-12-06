import pytest
from thefuck.rules.su import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize('script, output', [
    ('sudo ls', 'command not found: sudo'),
    ('sudo apt-get install vim', 'command not found: sudo'),
    ('sudo mkdir && touch a', 'command not found: sudo'),
    ('sudo echo a > b', 'command not found: sudo'),
    ('sudo mkdir and touch a', 'command not found: sudo')])
def test_match(script, output):
    assert match(Command(script, output))


@pytest.mark.parametrize('script, output', [
    ('', 'command not found: sudo'),
    ('su -c ls', 'command not found: sudo'),
    ('sudo ls', 'Permission denied'),
    ('sudo ls', 'command not found: ls'),
    ('ls', 'command not found: sudo'),
    ('ls', 'command not found: ls')])
def test_not_match(script, output):
    assert not match(Command(script, output))


@pytest.mark.parametrize('before, after', [
    ('sudo ls', 'su -c "ls"'),
    ('sudo echo a > b', 'su -c "echo a > b"'),
    ('sudo echo "a" >> b', 'su -c "echo \\"a\\" >> b"'),
    ('sudo mkdir && touch a', 'su -c "mkdir && touch a"'),
    ('sudo mkdir and touch a', 'su -c "mkdir and touch a"')])
def test_get_new_command(before, after):
    assert get_new_command(Command(before, '')) == after
