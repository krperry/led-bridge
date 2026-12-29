"""Calls, contracts, and what the bids mean."""
import pytest
from helpers import make_app                                   # noqa: F401

from bidding import (BIDS, DOUBLE, PASS, REDOUBLE, SIMPLE, STANDARD, Auction,
                     call_name, choose, hear_all, high, is_balanced)
from cards import cards


def auction(calls, dealer=0):
    return Auction(dealer, tuple(calls.split()))


def test_bids_go_up():
    now = auction("1H")
    assert not now.allows("1D") and not now.allows("1H")
    assert now.allows("1S") and now.allows("1N") and now.allows("2C")
    assert len(BIDS) == 35 and BIDS[0] == "1C" and BIDS[-1] == "7N"


def test_double_and_redouble():
    assert not auction("").allows(DOUBLE)
    now = auction("1H")
    assert now.allows(DOUBLE) and not now.allows(REDOUBLE)
    now = auction("1H P")
    assert not now.allows(DOUBLE)                # partner's bid
    now = auction("1H X")
    assert now.allows(REDOUBLE) and not now.allows(DOUBLE)
    assert not auction("1H X P").allows(DOUBLE)
    assert not auction("1H X P").allows(REDOUBLE)
    assert not auction("1H X XX").allows(DOUBLE)
    now = auction("1H X 1S")                     # a new bid ends a double
    assert now.times == 1 and now.allows(DOUBLE)
    assert not auction("P").allows(DOUBLE)


def test_when_the_auction_ends():
    assert not auction("P P P").over
    assert auction("P P P P").over
    assert auction("P P P P").contract is None
    assert not auction("1C P P").over
    assert auction("P P P 1C P P P").over
    assert not auction("1C P P P").allows("1D")


@pytest.mark.parametrize("calls, dealer, seat, level, denom, times", (
    ("1S P 2S P 4S P P P", 0, 0, 4, "S", 1),
    ("1C P 1S P 4S P P P", 0, 2, 4, "S", 1),     # partner named it first
    ("1S 2H 2S 3H P P P", 1, 2, 3, "H", 1),
    ("1H 1S 2H 2S 3H 3S P P X P P P", 0, 1, 3, "S", 2),
    ("1N X XX P P P", 3, 3, 1, "N", 4),
    ("1S 2S P P P", 0, 1, 2, "S", 1)))           # not the other side's
def test_who_plays_what(calls, dealer, seat, level, denom, times):
    now = auction(calls, dealer)
    assert now.over and now.contract == (seat, level, denom, times)


@pytest.mark.parametrize("hand, call", (
    ("AS KS 9S 5S 2S KH 7H QD 8D 3D KC 4C 2C", "1S"),
    ("AS KS 9S 5S KH 7H 3H QD 8D 3D KC 4C 2C", "1N"),
    ("AS KS 9S 5S KH 7H 3H 8D 3D KC 6C 4C 2C", "1C"),
    ("AS KS QS AH KH QH AD KD 5D 4D AC 3C 2C", "2C"),
    ("AS KS 10S AH QH 3H KD QD 5D 4D KC 3C 2C", "2N"),
    ("KS QS 9S 8S 7S 5S 4H 3H JD 8D 6C 4C 2C", "2S"),
    ("4S 3S KH QH 9H 8H 7H 6H 5H 9D 8D 6C 2C", "3H"),
    ("KS QS 9S 8S 7H 5H 4H 3H 9D 8D 6C 4C 2C", PASS)))
def test_openings(hand, call):
    rule = choose(cards(hand), Auction(0))
    assert rule.call == call and rule.words


@pytest.mark.parametrize("calls, hand, call", (
    ("1S P", "KS 9S 5S 2S AH 7H 3H 2H KD 8D 3D 4C 2C", "3S"),
    ("1S P", "KS 9S 5S 8H 7H 3H 2H QD 8D 3D 6C 4C 2C", PASS),
    ("1S P", "KS 9S 5S 8H 7H 3H 2H AD 8D 3D 6C 4C 2C", "2S"),
    ("1D P", "KS 9S 5S 2S AH 7H 3H 2H 9D 8D 6C 4C 2C", "1H"),
    ("1D P", "KS 9S 5S 3S 2S AH 7H 3H 2H 8D 6C 4C 2C", "1S"),
    ("1N P", "KS 9S 5S 3S 2S 7H 3H 2H 8D 5D 6C 4C 2C", "2H"),
    ("1N P", "KS 9S 5S 3S AH 7H 3H 2H 8D 5D KC 4C 2C", "2C"),
    ("1N P", "KS 9S 5S AH 7H 3H KD 8D 5D 9C 7C 4C 2C", "3N"),
    ("1N P", "9S 8S 5S 9H 7H 3H KD 8D 5D 9C 7C 4C 2C", PASS),
    ("1N P 2C P", "KS 9S 5S 4S AH 7H KD QD 5D KC 7C 4C 2C", "2S"),
    ("1N P 2H P", "KS 9S AH 7H 3H KD QD 5D 2D KC 7C 4C 2C", "2S"),
    ("2C P", "9S 8S 5S 9H 7H 3H KD 8D 5D 9C 7C 4C 2C", "2D"),
    ("1H", "KS QS 9S 8S 4H AD KD 8D 5D KC 7C 4C 2C", DOUBLE),
    ("1H", "KS QS JS 9S 8S 4H 2H KD 8D 5D 7C 4C 2C", "1S"),
    ("1H X P", "9S 8S 5S 2S 9H 7H 3H KD 8D 9C 7C 4C 2C", "1S")))
def test_answers(calls, hand, call):
    assert choose(cards(hand), auction(calls)).call == call


def test_without_conventions():
    hand = cards("KS 9S 5S 3S 2S 7H 3H 2H 8D 5D 6C 4C 2C")
    assert choose(hand, auction("1N P"), SIMPLE).call == "2S"


def test_asking_for_aces():
    hand = cards("AS KS 9S 5S 2S KH 7H QD 8D 3D AC 4C 2C")
    now = auction("1S P 3S P 4N P")
    shown, used = hear_all(now, STANDARD)
    assert used[4].kind == "aces" and shown[0].long["S"] == 5
    assert choose(hand, now).call == "5H"        # two aces


def test_words():
    assert call_name("1H") == "1 heart" and call_name("3S") == "3 spades"
    assert call_name("1N") == "1 no-trump" and call_name(PASS) == "pass"
    hand = cards("AS KS 9S 5S KH 7H 3H QD 8D 3D KC 4C 2C")
    assert high(hand) == 15 and is_balanced(hand)
    _, used = hear_all(auction("1S P 2S"), STANDARD)
    assert "5 spades" in used[0].words and "6 to 9 points" in used[2].words
