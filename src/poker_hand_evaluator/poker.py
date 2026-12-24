"""A 5-card poker hand evaluator - built from scratch - classifies
a hand into one of the 10 standard categories (royal flush down to
high card) and produces a tiebreaker key that correctly orders any
two hands, even two of the same category, the way real poker rules
require.

## Why evaluation needs a category AND a tiebreaker, not just one score

Two hands in the same category still need to be ranked against each
other - two full houses are compared by whose three-of-a-kind rank
is higher (and, if tied, whose pair rank is higher), two flushes by
their cards' ranks from highest to lowest, and so on. So
`evaluate_hand` returns `(category, tiebreaker)`: the category
alone says which of the 10 kinds of hand this is, and the
tiebreaker is built specifically for that category so comparing two
same-category hands with ordinary tuple comparison gives exactly
the right answer.

## Why the ace-low straight ("the wheel") needs special handling

A-2-3-4-5 is a valid straight (the lowest possible one) even though
the ace's rank value (14) is nowhere near 2-3-4-5 in a plain
numeric check - recognizing this straight means explicitly checking
for this one specific rank pattern as an alternative to the normal
"five consecutive ranks" rule, and treating its high card as 5 (not
14) for ranking purposes, since it's the lowest straight, not one
led by an ace.
"""

from __future__ import annotations

from collections import Counter

__all__ = ["evaluate_hand", "compare_hands"]

_CATEGORY_NAMES = [
    "high_card", "pair", "two_pair", "three_of_a_kind", "straight",
    "flush", "full_house", "four_of_a_kind", "straight_flush", "royal_flush",
]


def _is_straight(ranks):
    unique_sorted = sorted(set(ranks))
    if len(unique_sorted) != 5:
        return False, None
    if unique_sorted[-1] - unique_sorted[0] == 4:
        return True, unique_sorted[-1]
    if unique_sorted == [2, 3, 4, 5, 14]:
        return True, 5
    return False, None


def evaluate_hand(cards):
    """`cards` is a list of 5 `(rank, suit)` tuples, `rank` an int
    2-14 (11=J, 12=Q, 13=K, 14=A). Returns `(category_index,
    tiebreaker_tuple)`, where a higher `category_index` and, within
    the same category, a higher `tiebreaker_tuple`, both mean a
    stronger hand."""
    ranks = [rank for rank, suit in cards]
    suits = [suit for rank, suit in cards]

    is_flush = len(set(suits)) == 1
    is_straight, straight_high = _is_straight(ranks)

    rank_counts = Counter(ranks)
    groups = sorted(rank_counts.items(), key=lambda item: (item[1], item[0]), reverse=True)
    group_sizes = [count for _, count in groups]
    group_ranks = tuple(rank for rank, _ in groups)

    if is_straight and is_flush and straight_high == 14:
        return 9, ()
    if is_straight and is_flush:
        return 8, (straight_high,)
    if group_sizes == [4, 1]:
        return 7, group_ranks
    if group_sizes == [3, 2]:
        return 6, group_ranks
    if is_flush:
        return 5, tuple(sorted(ranks, reverse=True))
    if is_straight:
        return 4, (straight_high,)
    if group_sizes == [3, 1, 1]:
        return 3, group_ranks
    if group_sizes == [2, 2, 1]:
        return 2, group_ranks
    if group_sizes == [2, 1, 1, 1]:
        return 1, group_ranks
    return 0, tuple(sorted(ranks, reverse=True))


def compare_hands(hand_a, hand_b):
    """Returns `1` if `hand_a` beats `hand_b`, `-1` if `hand_b`
    beats `hand_a`, or `0` if they tie exactly."""
    score_a = evaluate_hand(hand_a)
    score_b = evaluate_hand(hand_b)
    if score_a > score_b:
        return 1
    if score_a < score_b:
        return -1
    return 0
