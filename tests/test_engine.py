from types import SimpleNamespace

import pytest

from brain_games.engine import engine

fake_game = SimpleNamespace(
    GAME_RULE='rule',
    get_task_and_solution=lambda: ('task', 'right'),
)


@pytest.mark.parametrize('answer, expected', [
    ('right', 'Congratulations, Ann!'),
    ('wrong', "Let's try again, Ann!"),
])
def test_engine(monkeypatch, capsys, answer, expected):
    def fake_input(question):
        return 'Ann' if 'name' in question else answer

    monkeypatch.setattr('prompt.string', fake_input)
    engine(fake_game)
    assert expected in capsys.readouterr().out
