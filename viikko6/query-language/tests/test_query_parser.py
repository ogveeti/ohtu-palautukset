import unittest
from unittest.mock import Mock

from player import Player
from query_parser import parse
from statistics import Statistics


class QueryParserTest(unittest.TestCase):
    def setUp(self):
        self.player = Player("Player", "NYR", 10, 7)

    def test_team_condition(self):
        self.assertTrue(parse("team=NYR").test(self.player))
        self.assertFalse(parse("team = PHI").test(self.player))

    def test_at_least_includes_the_boundary(self):
        self.assertTrue(parse("goals >= +10").test(self.player))
        self.assertFalse(parse("goals >= 11").test(self.player))

    def test_fewer_than_excludes_the_boundary(self):
        self.assertFalse(parse("goals<10").test(self.player))
        self.assertTrue(parse("goals < 11").test(self.player))

    def test_numeric_condition_supports_computed_attributes(self):
        self.assertTrue(parse("points >= 17").test(self.player))
        self.assertFalse(parse("assists < -1").test(self.player))

    def test_and_requires_all_conditions(self):
        self.assertTrue(parse("team = NYR and goals >= 10").test(self.player))
        self.assertFalse(parse("team = NYR and goals < 10").test(self.player))

    def test_or_accepts_either_condition(self):
        self.assertTrue(parse("goals < 10 or team = NYR").test(self.player))
        self.assertTrue(parse("team = NYR or goals < 10").test(self.player))
        self.assertFalse(parse("team = PHI or goals < 10").test(self.player))

    def test_and_binds_more_tightly_than_or(self):
        matcher = parse("team = NYR or team = PHI and goals >= 10")
        self.assertTrue(matcher.test(Player("NYR low", "NYR", 9, 0)))
        self.assertTrue(matcher.test(Player("PHI high", "PHI", 10, 0)))
        self.assertFalse(matcher.test(Player("PHI low", "PHI", 9, 0)))

    def test_not_negates_team_and_numeric_conditions(self):
        self.assertTrue(parse("not team = PHI").test(self.player))
        self.assertFalse(parse("not team = NYR").test(self.player))
        self.assertTrue(parse("not goals < 10").test(self.player))
        self.assertFalse(parse("not goals >= 10").test(self.player))

    def test_double_not_preserves_the_condition(self):
        self.assertTrue(parse("not not team = NYR").test(self.player))
        self.assertFalse(parse("not not goals < 10").test(self.player))

    def test_not_binds_more_tightly_than_and(self):
        matcher = parse("team = NYR or not team = PHI and goals >= 10")
        self.assertTrue(matcher.test(Player("NYR low", "NYR", 9, 0)))
        self.assertTrue(matcher.test(Player("BOS high", "BOS", 10, 0)))
        self.assertFalse(matcher.test(Player("BOS low", "BOS", 9, 0)))
        self.assertFalse(matcher.test(Player("PHI high", "PHI", 10, 0)))

    def test_negated_condition_can_follow_another_and_condition(self):
        matcher = parse("team = NYR and not goals >= 20")
        self.assertTrue(matcher.test(self.player))
        self.assertFalse(matcher.test(Player("NYR high", "NYR", 20, 0)))

    def test_invalid_queries_raise_value_error(self):
        for query in (
            "",
            "   ",
            "team =",
            "goals > 10",
            "goals >= ten",
            "goals < 10.5",
            "not",
            "team = NYR and and goals >= 10",
            "team = NYR or or goals >= 10",
            "team = NYR and",
            "team = NYR or",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_example_query_returns_expected_players_in_order(self):
        reader = Mock()
        reader.get_players.return_value = [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Upper boundary", "NYR", 20, 0),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Other team", "PHI", 15, 0),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Below lower boundary", "NYR", 9, 0),
        ]
        stats = Statistics(reader)

        matcher = parse("team = NYR and goals >= 10 and goals < 20")

        self.assertEqual(
            [player.name for player in stats.matches(matcher)],
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox"],
        )
