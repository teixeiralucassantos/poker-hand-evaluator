import pytest

from poker_hand_evaluator import compare_hands, evaluate_hand

_RANK_MAP = {"T": 10, "J": 11, "Q": 12, "K": 13, "A": 14}


def _hand(spec):
    cards = []
    for token in spec.split():
        rank_str, suit = token[:-1], token[-1]
        rank = _RANK_MAP.get(rank_str, int(rank_str) if rank_str.isdigit() else None)
        cards.append((rank, suit))
    return cards


class TestAllTenCategories:
    @pytest.mark.parametrize(
        "spec,expected_category",
        [
            ("AS KS QS JS TS", 9),
            ("9S 8S 7S 6S 5S", 8),
            ("4H 4D 4S 4C 9H", 7),
            ("3H 3D 3S 9C 9H", 6),
            ("2H 5H 9H JH KH", 5),
            ("5H 6D 7S 8C 9H", 4),
            ("7H 7D 7S 2C 9H", 3),
            ("8H 8D 5S 5C 9H", 2),
            ("6H 6D 2S 5C 9H", 1),
            ("2H 5D 9S JC KH", 0),
        ],
    )
    def test_each_hand_is_classified_in_the_correct_category(self, spec, expected_category):
        category, _ = evaluate_hand(_hand(spec))
        assert category == expected_category


class TestWheelStraight:
    def test_ace_low_straight_flush_is_still_a_straight_flush(self):
        category, _ = evaluate_hand(_hand("AS 2S 3S 4S 5S"))
        assert category == 8

    def test_ace_low_straights_high_card_is_five_not_fourteen(self):
        _, tiebreaker = evaluate_hand(_hand("AH 2D 3S 4C 5H"))
        assert tiebreaker == (5,)


class TestCompareHands:
    def test_a_flush_beats_a_straight(self):
        assert compare_hands(_hand("2H 5H 9H JH KH"), _hand("5H 6D 7S 8C 9H")) == 1

    def test_a_higher_trips_full_house_beats_a_lower_trips_one(self):
        assert compare_hands(_hand("9H 9D 9S 2C 2H"), _hand("3H 3D 3S 9C 9H")) == 1

    def test_identical_hand_strength_in_different_suits_ties(self):
        assert compare_hands(_hand("5H 6D 7S 8C 9H"), _hand("5D 6S 7H 8H 9D")) == 0
