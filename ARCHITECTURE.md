# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job |
|---|---|
| `bidding.py` | the auction, and the rules for the computer's bids |
| `game.py` | deals, contracts, scores and the computer's card play |
| `handheld.py` | keys, words and picture of the original |
| `tables.py` | keys, words and sounds of bridge at a table |
| `main.py` | the menus, options and high scores |
| `tricks.py` | following suit, taking tricks and looking ahead, shared by the trick games |
| `cards.py` | cards: the deck, their names and how they look |
| `cardplay.py` | a hand to walk through, shared by the card games |
| `fidelity.py` | the look of the old card machines |
| `tablesounds.py` | sounds that several games share |
| `players.py` | `Turns`, a game with turns; `Play`, the keys and words of one kind of game; `PlayApp`, which starts them |
| `engine.py` | equal steps of time, and the list of events |
| `waves.py`, `sounds.py` | tools for sounds, and this game's sounds |
| `panel.py`, `device.py`, `picture.py` | lights, keys and cases, and this game's pictures |
| `gamemenu.py` | the main menu: games and options by type |
| `shell.py` | menus, speech, settings, sound channels, main loop |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |

`engine.py`, `waves.py`, `panel.py`, `gamemenu.py`, `shell.py`, `players.py`
and `device.py` are the same in all games that have them. Each game has its
own copy, so each stands alone.

## A running game

`App.PLAYS` maps every menu line that starts a game to a `Play` and its
settings. `App.now` is the one that runs. A `Play` holds the rules in
`self.game`. A key goes from `Shell` to `Play.press()`, which calls the rules.
The rules answer with events, and each `on_<event>` method makes sounds and
words. Events never change the rules.

## Bidding by rules

`rules_for()` lists the rules that hold at this point of the auction. A rule
has the call, the points and suit lengths it needs, and whether partner must
go on. The computer takes the first rule that fits its hand. The same list
tells what the others' calls mean, so advice, explanations and the computer
cannot disagree.

## Playing the cards

`tricks.py` has simple rules for each card. Regular and hard players also look
ahead: they deal the cards they cannot see in several ways that fit what was
played, try each card, and take the best on average. They never read a hidden
hand, and a test checks this.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game.

The main loop uses `time.perf_counter` and never catches up by more than a
tenth of a second. The picture is drawn at most 60 times a second, and only
when something has changed.

## Sound and speech

Each kind of sound has its own channel. A new sound takes the place of the old
one there, and nothing is queued. The channels in `App.ALWAYS` are the game
sounds. All others are for blind players. Each of the two has a switch of its
own. Results are spoken after their sounds. Questions are answered at once.

## Stopping

Losing the window, Escape and F1 stop the game. No time passes there.

## Settings and high scores

They are two JSON files. Each is written to a new file which then replaces the
old one. Values that make no sense are ignored when they are read.

`assets/help.html` is made from README.md and ACCESSIBILITY.md by
`make_help.py`.
