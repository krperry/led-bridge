# LED Bridge

Contract bridge, as Fidelity's Bridge Challenger of 1979 played it, for blind
and sighted players. You can play it entirely by ear. Sighted players get the
machine with its blue-green letters and real cards beside it. Both play the
same game by the same rules.

The extended games are a duplicate match, a match against a computer table,
and rubber bridge, with practice for bidding, playing and defending.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-bridge/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like the Bridge Challenger, a machine of 1979. It sat at the table
and played the missing hands. Real cards lay beside it. Here it plays the
three other hands and deals the cards too.

First comes the auction. Type your bid as on the machine: a number, then C for
clubs, D for diamonds, H for hearts, S for spades or N for no-trump, then
Enter. P passes and X doubles.

Then the cards are played. Type a card: its number or J, Q, K or A, 0 for the
ten, then its suit, then Enter. Or go through your cards with the arrow keys
and press Enter. Delete clears what you typed.

If your side plays the contract and you are the declarer, you play the dummy's
cards too.

W reads your cards, M the dummy, I the trick on the table, B the bids, G the
contract, V who is vulnerable, T the score, L what you can do, and R what
happened last.

Each deal has a score of its own. A game of the machine is one match with the
number of deals you chose. The rules of bridge are on the help page for bridge
at a table.

| Key | What it does |
|---|---|
| 1 to 7, C D H S N, Enter | Bid |
| P | Pass |
| X | Double or redouble |
| 2 to 9, 0, J Q K A, then C D H S, Enter | Play a card |
| Arrow keys, Enter | Go through your cards, and play one |
| Delete | Clear what you typed |
| W | Your cards |
| M | The dummy's cards |
| I | The trick on the table |
| B | The bids |
| G | The contract |
| V | Who is vulnerable |
| T | Score |
| Y | Play the last trick back |
| L | What you can do now |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  play the cards.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Your seat:** south; west; north; east. At first south. Where you sit.
- **Boards in a match:** 1; 4; 8; 16. At first 4. How many deals a match has.

### The extended games

- **Duplicate match:** each board has its own score
- **Match against a computer table:** four computer players play the same
  boards, and you hear the difference in IMPs
- **Rubber bridge:** the old way to score, up to two games

Options:

- **Computer players:** easy; regular; hard. At first regular. How well they
  play the cards.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it plays.
- **Your seat:** south; west; north; east. At first south. Where you sit.
- **Boards in a match:** 1; 4; 8; 16. At first 4. How many deals a match has.
- **Bidding:** natural; with conventions. At first with conventions. With
  conventions means Stayman, transfers and asking for aces. Natural means none
  of these.
- **When partner plays the contract:** the computer plays; you play. At first
  the computer plays. Then your cards are the dummy. The computer can play
  both hands, or you can.
- **Deals:** new ones; set 1; set 2; set 3. At first new ones. A set has the
  same boards each time, so that you can play them again.
- **Practice:** Bidding practice; Play the contract; Defend.

## How to play the extended games

Four players, two against two: north and south, east and west. All cards are
dealt, 13 each. First comes the auction, then 13 tricks.

A bid says how many tricks above six your side will take, and which suit is
trump. The order is clubs, diamonds, hearts, spades, no-trump. To bid 1 heart,
press 1 and then H. Or go through all allowed calls with Up and Down Arrow and
press Enter. P passes, X doubles or redoubles. Three passes end the auction.

The side with the last bid plays the contract. The player who named that suit
first is the declarer. The player to the left leads a card. Then the
declarer's partner, the dummy, lays all cards on the table, and the declarer
plays both hands.

You must follow the suit that was led if you can. The highest trump takes the
trick, or else the highest card of the suit led. The winner leads next. Left
and Right Arrow go through your cards, Up and Down Arrow go to another suit,
Enter plays the card.

H reads your cards, D the dummy, T the trick, Y the last trick, A the auction,
C the contract, S the score, L what you can play. E explains what the calls of
the last round mean.

In a match each board has its own score, as in duplicate bridge. A contract
that is made brings its tricks, 50 more, or 300 for a game, or 500 if your
side is vulnerable. A game is a contract worth 100 points. Slams bring more.
Each trick missing costs 50, or 100 if vulnerable, and more if doubled.

A computer table can play the same boards after you. It is one table of
computer players and no real field. The difference is told in match points
called IMPs.

| Key | What it does |
|---|---|
| 1 to 7, then C, D, H, S or N | Bid, for example 1 and H for one heart |
| P | Pass |
| X | Double or redouble |
| Up and Down Arrow, Enter | In the auction: go through the calls, and make one |
| Left and Right Arrow | Go through your cards |
| Up and Down Arrow | Go to another suit |
| Enter or Space | Play this card, or go on |
| H | Your cards |
| D | The dummy's cards |
| A | The auction |
| E | What the last calls mean |
| C | The contract |
| T | The trick on the table |
| Y | The last trick |
| S | Score |
| L | The cards you can play now |
| Left and Right Arrow after a hand | Go through its tricks |
| B | Between boards: play this board again |

## Practice

Practice is in Options, when Game type is extended.

- **Bidding practice:** only auctions, and after each of your calls you hear
  what the computer would say and why
- **Play the contract:** you are always the declarer
- **Defend:** you always play against the contract

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original bridge

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go through your cards, and play one. |
| A | Make this call, play this card, or go on. |
| B | Pass. |
| X | Your cards. |
| Y | The dummy's cards. |
| Left bumper | The trick on the table. |
| Right bumper | The bids. |
| Left trigger | Double or redouble. |
| Right trigger | Score. |
| Right stick, left and right | Choose a character. Press the stick to type it. Bid. Play a card. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Clear what you typed; The contract; Who is vulnerable; Play the last trick back; What you can do now. |

### Bridge at a table

| Control | What it does |
| --- | --- |
| Directional pad or left stick, up and down | In the auction: go through the calls, and make one. |
| Directional pad or left stick, left and right | Go through your cards. |
| Directional pad or left stick, up and down | Go to another suit. |
| Directional pad or left stick, left and right, after a hand | Go through its tricks. |
| A | Make this call, play this card, or go on. |
| B | Pass. |
| X | Your cards. |
| Y | The dummy's cards. |
| Left bumper | The trick on the table. |
| Right bumper | The auction. |
| Left trigger | Double or redouble. |
| Right trigger | The contract. |
| Right stick, left and right | Choose a character. Press the stick to type it. Bid, for example 1 and H for one heart. |
| Right stick, up and down | Choose one of these, and press the stick to do it: What the last calls mean; The last trick; Score; The cards you can play now; Between boards: play this board again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Bridge`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBridgeSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `bidding.py`: the auction, and the rules for the computer's bids
- `game.py`: deals, contracts, scores and the computer's card play
- `handheld.py`: keys, words and picture of the original
- `tables.py`: keys, words and sounds of bridge at a table
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tricks.py`: following suit, taking tricks and looking ahead, shared by the
  trick games
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `fidelity.py`: the look of the old card machines
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Bridge is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Fidelity, and contains no
part of its programs, manuals, recordings or artwork.
