"""Scores, the play of the cards, the dummy, and the table."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from bidding import PASS, Contract
from cardplay import BETWEEN
from cards import cards, new_deck
from game import (BID, CALLS, DECLARE, DEFEND, RUBBER, SEATS, Bridge, Rubber,
                  board_dealer, board_vulnerable, honors, imps, score)
from main import App
from players import OVER
from tricks import PLAY, follow, spread, winner_of


# ---- scores --------------------------------------------------------------
@pytest.mark.parametrize("bid, times, vulnerable, tricks, worth", (
    ("1N", 1, False, 7, 90), ("1N", 1, False, 9, 150),
    ("2S", 1, True, 8, 110), ("3N", 1, False, 9, 400),
    ("3N", 1, True, 10, 630), ("4H", 1, False, 10, 420),
    ("4S", 1, True, 11, 650), ("5C", 1, False, 11, 400),
    ("5D", 1, True, 11, 600), ("6S", 1, False, 12, 980),
    ("6N", 1, True, 12, 1440), ("7N", 1, True, 13, 2220),
    ("7C", 1, False, 13, 1440), ("2H", 2, False, 8, 470),
    ("2H", 2, True, 9, 870), ("1N", 4, False, 7, 560),
    ("1N", 4, True, 8, 1160), ("2D", 2, False, 8, 180),
    ("4H", 1, False, 9, -50), ("4H", 1, True, 7, -300),
    ("4H", 2, False, 9, -100), ("4H", 2, False, 6, -800),
    ("4H", 2, True, 8, -500), ("4H", 2, True, 6, -1100),
    ("4H", 4, True, 9, -400), ("4H", 4, False, 7, -1000)))
def test_scores(bid, times, vulnerable, tricks, worth):
    contract = Contract(0, int(bid[0]), bid[1], times)
    assert score(contract, vulnerable, tricks) == worth


def test_dealers_and_vulnerability():
    assert [SEATS[board_dealer(n)][0] for n in range(1, 6)] == list("NESWN")
    signs = "".join("-NEB"[a + 2 * b] for a, b in map(board_vulnerable,
                                                      range(1, 17)))
    assert signs == "-NEBNEB-EB-NB-NE"
    assert board_vulnerable(17) == (False, False)


def test_imps():
    assert [imps(n) for n in (0, 10, 20, 40, 50, 420, 4000, -620)] == [
        0, 0, 1, 1, 2, 9, 24, -12]


def test_a_rubber():
    sheet = Rubber()
    assert sheet.enter(Contract(0, 2, "S", 1), 9) == ""
    assert sheet.below == [60, 0] and sheet.above == [30, 0]
    assert sheet.enter(Contract(2, 1, "N", 1), 7) == "game"
    assert sheet.games == [1, 0] and sheet.below == [0, 0]
    assert sheet.vulnerable(0) and not sheet.vulnerable(1)
    sheet.enter(Contract(0, 4, "H", 2), 8)       # two down, vulnerable
    assert sheet.above == [30, 500]
    assert sheet.enter(Contract(2, 3, "N", 1), 9) == "rubber"
    assert sheet.over and sheet.totals == [60 + 40 + 100 + 30 + 700, 500]


def test_honors():
    hands = [cards("AS KS QS JS 2H"), cards("AH AD AC 2S"), [], []]
    assert honors(hands, "S") == (0, 100) and honors(hands, "N") is None
    assert honors([cards("AS KS QS JS 10S")], "S") == (0, 150)


# ---- tricks --------------------------------------------------------------
def trick(text):
    return list(enumerate(cards(text)))


def test_who_takes_a_trick():
    assert winner_of(trick("5H KH AS 9H")) == 1
    assert winner_of(trick("5H KH 2S 9H"), "S") == 2
    assert winner_of(trick("5H 3S 2S AH"), "S") == 1


def test_following_suit():
    hand = cards("5H KH AS")
    assert follow(hand, trick("2H")) == cards("5H KH")
    assert follow(hand, trick("2C")) == hand == follow(hand, [])


def test_spread_keeps_what_is_known():
    dice = random.Random(2)
    deck = new_deck(dice)
    for _ in range(20):
        hands = spread(dice, {0: deck[:13]}, deck[13:], [13] * 4,
                       [set(), {"S"}, set(), set()])
        assert [len(h) for h in hands] == [13] * 4
        assert sorted(c for h in hands for c in h) == sorted(deck)
        assert not [c for c in hands[1] if c.suit == "S"]


def finish(game, watch=lambda: None):
    game.AT_ONCE = True
    for _ in range(3000):
        if game.state in (BETWEEN, OVER):
            return
        watch()
        game.update(0.03)
    pytest.fail("it never ended")


def test_a_board_from_the_first_call_to_the_score():
    game = Bridge((), 5, 0, 0.01, boards=2)

    def watch():
        table = [c for h in game.hands for c in h] + [
            c for _, c in game.trick] + [*game.gone]
        assert len(table) == 52 == len(set(table))
    finish(game, watch)
    assert sum(game.won) == 13 and game.result[2]
    assert abs(game.result[2]) == max(game.totals)


def test_everybody_passes():
    game = Bridge((0, 1, 2, 3), 1, boards=2)
    for _ in range(4):
        game.call(PASS)
    assert game.state == BETWEEN and game.totals == [0, 0]
    game.go_on()
    assert game.number == 2 and game.auction.turn == 3   # east deals


def played(calls, humans=(0, 1, 2, 3), **how):
    game = Bridge(humans, 5, boards=1, **how)
    for call in calls.split():
        assert game.call(call)
    game.take_events()
    return game


def test_dummy_opens_after_the_first_card():
    game = played("1S P P P")                    # north deals and declares
    assert game.contract.declarer == 2 and game.due == 3 and not game.open
    assert game.trump == "S"
    assert not game.play(game.hands[0][0])       # not south's turn
    first = game.hands[3][0]
    game.play(first)
    assert game.open == {0} and game.due == 0
    assert game.actor == 2                       # the declarer chooses
    kinds = [event[0] for event in game.take_events()]
    assert kinds[-2:] == ["played", "dummy"]
    legal = game.legal_cards()
    if any(c.suit == first.suit for c in game.hands[0]):
        assert {c.suit for c in legal} == {first.suit}


def test_who_plays_when_partner_declares():
    game = played("1S P P P", (0, 1, 2, 3))
    game.humans = {0}
    game.partner_plays = False
    assert game.controller(0) == game.controller(2) == 0
    game.partner_plays = True
    assert game.controller(0) == game.controller(2) == 2


def test_practice_deals():
    for seed in range(3):
        game = Bridge((0,), seed, want=DECLARE)
        assert game.contract.declarer == 0 and game.state == PLAY
        game = Bridge((0,), seed, want=DEFEND)
        assert game.contract.declarer % 2 == 1


def test_deal_sets_and_replays():
    one, two = (Bridge((0,), seed, deals=2) for seed in (4, 9))
    assert one.dealt == two.dealt
    assert one.dealt != Bridge((0,), 4, deals=3).dealt
    game = Bridge((), 5, 0, 0.01, boards=2)
    finish(game)
    deal, totals = game.dealt, game.totals[:]
    game.play_again()
    assert game.state == BID and game.hands == deal and game.number == 1
    finish(game)
    assert game.totals == totals and game.state == BETWEEN
    game.go_on()
    assert game.number == 2 and game.dealt != deal


def test_the_computer_table():
    game = Bridge((), 5, 0, 0.01, boards=2, compare=True)
    finish(game)
    other = game.results[0][4]
    assert other == game.computer_table()        # always the same
    assert game.imps == imps(game.result[2] - other)


@pytest.mark.parametrize("level", (0, 1, 2))
def test_the_computer_does_not_look(level):
    """Swap the cards it cannot see: it plays the same card."""
    found = set()
    for swap in range(3):
        game = played("1S P P P", level=level)
        game.humans, game.AT_ONCE = set(), True
        game.dice.seed(1)
        hidden = game.hands[0] + game.hands[1] + game.hands[2]
        random.Random(swap).shuffle(hidden)
        game.hands[:3] = hidden[:13], hidden[13:26], hidden[26:]
        game.choose(3)
        if game.thoughts:
            game.tick()
        found.add(game.trick[0][1])
    assert len(found) == 1


def test_a_whole_rubber():
    game = Bridge((), 3, 0, 0.01, scoring=RUBBER)
    for _ in range(40):
        finish(game)
        if game.state == OVER:
            break
        game.go_on()
    assert game.rubber.over and 2 in game.rubber.games


# ---- at the table --------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 6, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def wait(app):
    for _ in range(3000):
        app.update(0.05)
        if not app.game.moving and not app.pending and (
                app.game.human_turn or app.game.state in (BETWEEN, OVER)):
            return
    pytest.fail("still moving")


def test_a_board_by_ear_and_no_secrets(app):
    app.chosen["When partner plays the contract"] = "you play"
    app.start_play("Duplicate match", 6)
    app.game.AT_ONCE = True
    g, open_ = app.game, set(app.game.hands[0])
    while g.state == BID:
        wait(app)
        if g.state == BID:
            assert "Your call" in app.spoken[-1]
            for key in "1n" if g.auction.allows("1N") else "p":
                app.key(ord(key))
    while g.state not in (BETWEEN, OVER):
        wait(app)
        if g.state in (BETWEEN, OVER):
            break
        open_ |= g.gone | {c for _, c in g.trick}
        for seat in g.open:
            open_ |= set(g.hands[seat])
        open_ |= set(app.now.hand())     # we may play for the computer
        for key in "hdtacslre":
            app.key(ord(key))
        hidden = {c.name for hand in g.hands for c in hand} - {
            c.name for c in open_}
        assert not [n for n in hidden if n in " ".join(app.spoken)]
        app.draw()
        assert app.now.legal()
        app.now.at = app.now.hand().index(app.now.legal()[0])
        app.key(pygame.K_RETURN)
    wait(app)
    assert g.state == BETWEEN and "Press Enter" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_RETURN)
    assert g.number == 2


def test_a_dummy_hears_each_trick(app):
    app.start_play("Duplicate match", 6)
    g = app.game
    g.AT_ONCE = True
    g.auction.calls[:] = ["2C", "P", "P"]        # north will declare
    g.turn(3)
    g.call(PASS)
    assert app.now.watching
    told = len(app.spoken)
    app.key(pygame.K_RETURN)
    wait(app)
    assert len([t for t in app.spoken[told:] if "the trick" in t]) == 13


def test_bidding_with_the_keys(app):
    app.start_play("Duplicate match", 6)
    g = app.game
    wait(app)
    app.key(pygame.K_7)
    app.key(pygame.K_h)                          # a bid now, not a question
    assert "7H" in g.auction.calls
    app.start_play("Duplicate match", 6)
    g = app.game
    wait(app)
    app.key(pygame.K_UP)
    picked = app.now.pick
    assert picked != PASS and app.spoken[-1]
    app.key(pygame.K_RETURN)
    assert picked in g.auction.calls


def test_a_bad_bid_is_refused(app):
    app.start_play("Duplicate match", 6)
    g = app.game
    wait(app)
    count = len(g.auction.calls)
    app.key(pygame.K_x)
    if g.auction.last_bid is None:
        assert len(g.auction.calls) == count and heard(app, "refused")


def test_advice_after_each_call(app):
    app.start_play("Bidding practice", 3)
    wait(app)
    app.key(pygame.K_p)
    assert heard(app, "point") or heard(app, "bad")
    assert app.game.want == CALLS
