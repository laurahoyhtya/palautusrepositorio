import unittest

from player import Player
from query_parser import parse
from src.statistics import Statistics


class _PlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserTest(unittest.TestCase):
    def test_parses_team_and_numeric_conditions(self):
        players = [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Excluded at upper bound", "NYR", 20, 1),
            Player("Wrong team", "BOS", 17, 28),
        ]
        stats = Statistics(_PlayerReader(players))

        matches = stats.matches(
            parse("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(
            [player.name for player in matches],
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox"],
        )

    def test_and_has_higher_precedence_than_or(self):
        players = [
            Player("Egor Zamula", "PHI", 3, 12),
            Player("Connor McDavid", "EDM", 26, 74),
            Player("Evan Bouchard", "EDM", 14, 53),
            Player("Rasmus Ristolainen", "PHI", 4, 15),
            Player("Nick Seeler", "PHI", 3, 17),
            Player("Leon Draisaitl", "EDM", 52, 54),
            Player("Cam York", "PHI", 4, 13),
            Player("Jamie Drysdale", "PHI", 7, 13),
            Player("Travis Sanheim", "PHI", 8, 22),
        ]
        stats = Statistics(_PlayerReader(players))

        matches = stats.matches(
            parse(
                "team = PHI and assists >= 10 and goals < 10 "
                "or team = EDM and points >= 50"
            )
        )

        self.assertEqual(
            [player.name for player in matches],
            [
                "Egor Zamula",
                "Connor McDavid",
                "Evan Bouchard",
                "Rasmus Ristolainen",
                "Nick Seeler",
                "Leon Draisaitl",
                "Cam York",
                "Jamie Drysdale",
                "Travis Sanheim",
            ],
        )

    def test_invalid_queries_raise_value_error(self):
        invalid_queries = [
            "",
            "team = NYR and",
            "team NYR",
            "goals = 10",
            "points > 50",
            "unknown >= 10",
            "goals >= ten",
            "team = NYR or",
        ]

        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
