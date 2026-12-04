from math import gcd as math_gcd

import pytest

from brain_games.games import calc, even, gcd, progression
from brain_games.games.prime import is_prime


@pytest.mark.parametrize('number, expected', [
    (1, False),
    (2, True),
    (4, False),
    (9, False),
    (15, False),
    (97, True),
])
def test_is_prime(number, expected):
    assert is_prime(number) is expected


def test_even():
    task, answer = even.get_task_and_solution()
    assert answer == ('yes' if task % 2 == 0 else 'no')


def test_calc():
    task, answer = calc.get_task_and_solution()
    left, symbol, right = task.split()
    operation = calc.math_operations[symbol]
    assert answer == str(operation(int(left), int(right)))


def test_gcd():
    task, answer = gcd.get_task_and_solution()
    first, second = map(int, task.split())
    assert answer == str(math_gcd(first, second))


def test_progression():
    task, answer = progression.get_task_and_solution()
    items = task.split()
    assert len(items) == progression.SEQUENCE_LENGTH
    assert items.count('..') == 1

    numbers = [int(answer if item == '..' else item) for item in items]
    steps = {right - left for left, right in zip(numbers, numbers[1:])}
    assert len(steps) == 1
