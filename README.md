# poker-hand-evaluator

A 5-card poker hand evaluator - built entirely from scratch -
classifies a hand into one of the 10 standard categories and
produces a tiebreaker key that correctly orders any two hands, even
two of the same category.

## Decisions worth knowing

- **`(category, tiebreaker)`, not a single score**: two hands in
  the same category still need ranking against each other - two
  full houses compare by trips rank then pair rank, two flushes by
  their cards high to low, and so on. The tiebreaker is built
  specifically per category so ordinary tuple comparison between
  two same-category results gives exactly the right answer.
- **The ace-low "wheel" straight (A-2-3-4-5) needs special
  handling**: it's a valid straight despite the ace's rank value
  (14) being nowhere near 2-3-4-5 numerically, and its high card for
  ranking purposes is 5, not 14 - it's the *lowest* straight, not
  one led by an ace.
- **Category comparison wins before any tiebreaker is consulted**:
  Python tuple comparison on `(category, tiebreaker)` naturally
  gives this precedence - any flush beats any straight regardless
  of specific ranks, since `(5, ...) > (4, ...)` always, before
  the tiebreaker tuples are ever compared.

## Usage

```python
from poker_hand_evaluator import evaluate_hand, compare_hands

evaluate_hand([(14,"S"), (13,"S"), (12,"S"), (11,"S"), (10,"S")])
# (9, ())  - royal flush
compare_hands(hand_a, hand_b)  # 1, -1, or 0
```

## Tests

`pytest` (15 tests, including 10 parametrized cases covering every
hand category and the ace-low wheel straight's special ranking)
plus an end-to-end demo: ranking a 4-player showdown table, a
higher straight beating a lower one, and the wheel straight losing
to a six-high straight.

- `test_each_hand_is_classified_in_the_correct_category` is the
  strongest available correctness check - every one of the 10
  standard poker hand categories is independently verified against
  a hand hand-constructed to be exactly that category.

## Known limitations

- Evaluates exactly 5-card hands - does not implement 7-card
  (Texas Hold'em style) best-5-of-7 selection, which would need an
  additional combination-search layer on top of this evaluator.
- Does not validate that the input is a legal hand (no duplicate
  cards, valid ranks/suits) - the caller is expected to supply a
  well-formed 5-card hand.
