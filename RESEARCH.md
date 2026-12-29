# Research

The game that Play starts is made like Fidelity's Bridge Challenger, model
BRC, of 1979. This says what is known about it, how it was found, and what is
a guess.

## Sources

Read in December 2026:

- **Hardware notes:** the [MAME driver for Fidelity's card
  machines](https://github.com/mamedev/mame/blob/master/src/mame/fidelity/card.cpp),
  with the display, lamps and names of all keys. No program code was used.
- Laws of [duplicate
  bridge](https://web2.acbl.org/documentlibrary/play/laws-of-duplicate-bridge.pdf),
  for the calls, the play and the scores, and [Pagat on
  bridge](https://www.pagat.com/boston/bridge.html), for the rubber scores

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Display | eight blue-green characters of 14 lines each | MAME |
| Lamps | north, east, south and west, two for vulnerable, double and redouble | MAME |
| Keys | 32: RE CL EN BR PB DB SC DL CV VL PL, four suits, no-trump, pass, 1 and 2 to ace | MAME |
| Cards | real cards with a code on the edge, which the machine read | MAME |
| Sound | one beeper, and a voice in a later model | MAME |

## Guesses and choices

- What the keys do. Only their labels are known. Here BR reads the bids, PB
  plays the last trick back, SC shows the score, VL tells who is vulnerable,
  and DL deals. RE and CV do nothing.
- What the window shows while cards are bid and played.
- The bidding system. The machine had conventions of its own, which were not
  found.
- How the machine played. The computer players here are new.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The game deals the cards itself, because there is no card reader
- The arrow keys, and the keys that ask questions

## Scores

Board numbers decide who deals and who is vulnerable, as in every duplicate
club. A single board has its points only. The computer table is one table of
four computer players of regular strength. Its result is a comparison and no
field of real players.

In rubber bridge honors count: 100 for four of the five highest trumps in one
hand, 150 for all five, or for four aces in no-trump.

## What the bids mean

Openings: one of a suit has 13 to 21 points, a major at least five cards. One
no-trump is 15 to 17 with an even hand, two no-trump 20 to 21. Two clubs is
any hand from 22 points. Two of another suit is weak with six cards, and three
is weak with seven. Points are high cards and one for each card over four in a
suit. E explains the calls in the game.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
