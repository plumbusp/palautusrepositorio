import pytest

from tuomari import Tuomari


@pytest.mark.parametrize(
    ("moves", "expected_winner", "expected_score"),
    [
        ([("k", "s"), ("k", "s")], None, (2, 0)),
        (
            [("k", "s"), ("k", "p"), ("k", "s"), ("k", "s")],
            1,
            (3, 1),
        ),
        (
            [("k", "p"), ("k", "s"), ("k", "p"), ("k", "p")],
            2,
            (1, 3),
        ),
        (
            [("k", "s"), ("k", "p"), ("k", "s"), ("k", "p"), ("k", "s")],
            None,
            (3, 2),
        ),
    ],
)
def test_voittaja_requires_three_wins_and_a_two_win_streak(
    moves, expected_winner, expected_score
):
    tuomari = Tuomari()
    for first_move, second_move in moves:
        tuomari.kirjaa_siirto(first_move, second_move)

    assert (tuomari.ekan_pisteet, tuomari.tokan_pisteet) == expected_score
    assert tuomari.voittaja() == expected_winner
