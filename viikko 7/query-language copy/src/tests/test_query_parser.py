import unittest

from player import Player
from query_parser import parse
from statistics import Statistics


class QueryParserTest(unittest.TestCase):
    def test_team_condition(self):
        matcher = parse("team = NYR")

        self.assertTrue(matcher.test(Player("Player", "NYR", 0, 0)))
        self.assertFalse(matcher.test(Player("Player", "BOS", 0, 0)))

    def test_at_least_condition(self):
        for attribute, matching_player, non_matching_player in (
            (
                "goals",
                Player("Player", "NYR", 10, 0),
                Player("Player", "NYR", 9, 0),
            ),
            (
                "assists",
                Player("Player", "NYR", 0, 10),
                Player("Player", "NYR", 0, 9),
            ),
            (
                "points",
                Player("Player", "NYR", 5, 5),
                Player("Player", "NYR", 5, 4),
            ),
        ):
            with self.subTest(attribute=attribute):
                matcher = parse(f"{attribute} >= 10")

                self.assertTrue(matcher.test(matching_player))
                self.assertFalse(matcher.test(non_matching_player))

    def test_fewer_than_condition(self):
        for attribute, matching_player, non_matching_player in (
            (
                "goals",
                Player("Player", "NYR", 9, 0),
                Player("Player", "NYR", 10, 0),
            ),
            (
                "assists",
                Player("Player", "NYR", 0, 9),
                Player("Player", "NYR", 0, 10),
            ),
            (
                "points",
                Player("Player", "NYR", 4, 5),
                Player("Player", "NYR", 5, 5),
            ),
        ):
            with self.subTest(attribute=attribute):
                matcher = parse(f"{attribute} < 10")

                self.assertTrue(matcher.test(matching_player))
                self.assertFalse(matcher.test(non_matching_player))

    def test_and_binds_more_strongly_than_or(self):
        matcher = parse(
            "team = NYR and goals >= 10 or team = EDM and points >= 50"
        )
        players = [
            Player("NYR match", "NYR", 10, 0),
            Player("NYR miss", "NYR", 9, 0),
            Player("EDM match", "EDM", 25, 25),
            Player("EDM miss", "EDM", 25, 24),
        ]

        self.assertEqual(
            ["NYR match", "EDM match"],
            [player.name for player in players if matcher.test(player)],
        )

    def test_supplied_query_returns_expected_players(self):
        players = [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Excluded by upper bound", "NYR", 20, 1),
            Player("Excluded by team", "BOS", 17, 28),
        ]
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        stats = Statistics(_PlayerReader(players))

        self.assertEqual(
            [
                "Alexis Lafrenière    NYR          17 + 28 = 45",
                "Jonny Brodzinski     NYR          12 + 7  = 19",
                "Adam Fox             NYR          10 + 51 = 61",
            ],
            [str(player) for player in stats.matches(matcher)],
        )

    def test_invalid_queries_raise_value_error(self):
        for query in (
            "",
            "team == NYR",
            "unknown >= 10",
            "goals > 10",
            "team = NYR and",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


class _PlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


if __name__ == "__main__":
    unittest.main()
