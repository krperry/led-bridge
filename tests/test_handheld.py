"""The keys and the window of the original."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from cardplay import BETWEEN
from game import BID
from gamemenu import THE_ORIGINAL
from players import OVER
from tricks import PLAY


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play(THE_ORIGINAL, 4)
    app.game.AT_ONCE = True
    return app


def wait(app):
    for _ in range(3000):
        app.update(0.05)
        if app.game.human_turn or app.game.state in (BETWEEN, OVER):
            return
    pytest.fail("still moving")


def press(app, text):
    for each in text:
        app.key(pygame.K_RETURN if each == "!" else ord(each))


def test_a_bid_needs_number_suit_and_enter(app):
    wait(app)
    count = len(app.game.auction.calls)
    press(app, "7")
    assert app.now.window().split() == ["BID", "7-"]
    press(app, "n")
    assert app.now.window().split() == ["BID", "7N"]
    assert "7 no-trump" in app.spoken[-1]
    assert len(app.game.auction.calls) == count
    app.key(pygame.K_DELETE)
    press(app, "!")
    assert len(app.game.auction.calls) == count
    press(app, "7n!")
    assert app.game.auction.calls[count] == "7N"


def test_a_whole_deal(app):
    g = app.game
    wait(app)
    press(app, "7n!")
    wait(app)
    while g.state == BID:
        press(app, "p")
        wait(app)
    assert g.contract.name.startswith("7 no-trump")
    names = {14: "a", 13: "k", 12: "q", 11: "j", 10: "0"}
    typed = 0
    while g.state not in (BETWEEN, OVER):
        wait(app)
        if g.state != PLAY:
            break
        one = app.now.legal()[0]
        press(app, names.get(one.rank, str(one.rank)) + one.suit.lower())
        assert one.name in app.spoken[-1]
        app.draw()
        press(app, "!")
        typed += 1
    assert typed == 26                           # south's cards and dummy's
    assert g.state == BETWEEN and app.now.window()[:2] in ("NS", "EW")
    press(app, "t")
    assert "have" in app.spoken[-1]


def test_a_card_that_is_not_there(app):
    g = app.game
    wait(app)
    press(app, "7n!")
    while g.state == BID:
        wait(app)
        if g.state == BID:
            press(app, "p")
    wait(app)
    absent = next(c for c in "23456789" if not any(
        str(x.rank) == c and x.suit == "S" for x in app.now.hand()))
    count = len(app.now.hand())
    press(app, absent + "s!")
    assert "not in this hand" in app.spoken[-1]
    assert len(app.now.hand()) == count and heard(app, "refused")


def test_the_lamps_and_letters(app):
    from fidelity import LINES
    assert set("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") <= set(LINES)
    assert len({"".join(sorted(v)) for k, v in LINES.items()
                if k not in "0O"}) >= 34
    run_for(app, 1)
    app.draw()
