# Christmas Eve party games

Phone party games for an Aussie summer Christmas Eve. Each game is one self-contained HTML page: no build step, no accounts, no paid services. Open it in any phone browser (Android or iPhone) and play.

Open `index.html` for the menu, or go straight to a game's folder.

| Game | Folder | Players | What you need |
|---|---|---|---|
| Aussie Christmas trivia race | `trivia/` | 2 to 4 teams | One host screen, one phone per team |
| Forehead frenzy | `forehead/` | Teams take turns | One phone |
| Christmas emoji puzzles | `emoji/` | 2 to 4 teams | One host screen everyone can see |
| Christmas Eve bingo | `bingo/` | Everyone | Each person's own phone |
| The Case of the Missing Pavlova | `missing-pavlova/` | 6 to 10 players | One host screen, each player's own phone |
| Murder at the Christmas BBQ | `christmas-bbq-murder/` | 6 to 10 players | One host screen, each player's own phone |

Nothing connects between phones, so the games work with patchy Wi-Fi. Each page remembers its game on that device, so a refresh or a closed tab carries on where you left off.

## How to play

### Aussie Christmas trivia race
1. The host opens the page on the TV, a laptop or a phone and taps **Run the game**, then names 2 to 4 teams.
2. Each team opens the same page on one phone, taps **Open the answer pad**, picks its team and types the game number shown on the host screen. That number gives every phone the same questions in the same order.
3. The host screen shows the question and a countdown. Teams tap A to D and hold the phone up when time runs out.
4. The host reveals the answer and taps the teams that got it right. Five rounds of six questions; round 5 counts double.

### Forehead frenzy
1. Pick a word deck (Aussie Christmas, Act it out, Movies and songs, Aussie icons, Christmas classics or Mixed bag), the number of teams and 30, 60 or 90 seconds.
2. The guesser holds the phone on their forehead, screen facing the room, without looking.
3. Their team acts out, describes or sings the word, without saying it.
4. Tap the **right half** of the screen for got it, the **left half** to pass. Optional: turn on **Tilt to answer** between turns, then tip the screen down for got it and up to pass. Tapping always works.
5. When time's up, check the list (tap a word to fix it), save the score and pass the phone to the next team. Words don't repeat until a deck runs out.

### Christmas emoji puzzles
1. Put the page where everyone can see it and name 2 to 4 teams. Choose 4, 6 or 8 puzzles a round and a timer (or none).
2. Round 1 is carols and songs, round 2 films and TV, round 3 Aussie Christmas things, round 4 a lightning round of everything for double points.
3. Teams shout or write their guess. **Show a hint** shows the first letter of each word.
4. Tap **Reveal**, then tap every team that got it, and **Next puzzle**.

### Christmas Eve bingo
1. Everyone opens the page on their own phone and types their name. Each phone gets its own random card (the card number is shown at the top).
2. Tap a square when it happens tonight. The middle square is free.
3. A full row, column or diagonal is bingo: the phone celebrates and shows the name and card number. Keep going for more lines or a full house.
4. **New card** deals a fresh card; **Undo last tap** fixes a mis-tap.

### The two mysteries: Missing Pavlova and Christmas BBQ murder
Both work the same way. *The Case of the Missing Pavlova* is family friendly (someone ate Aunty Bev's pav during a blackout). *Murder at the Christmas BBQ* is a darker, cosy murder (Great-Uncle Reg is poisoned before he can change his will), with no gore.

1. The host opens the game on the TV or a laptop, taps **Host on this screen** and picks how many are playing (6 to 10, host included). The screen shows a four-letter game code and the cast with player numbers.
2. Each player opens the same page on their phone, taps **I'm a player**, types the code and picks their number. Their card shows who they are (read aloud), and a private part: whether they did it, the truth about where they were and two other facts, a secret to hide, three things they noticed about other people, and a personal goal. A notebook tab helps them track what they hear.
3. The code secretly picks the culprit, so nobody knows who did it, not even the host, and everyone can play.
4. The host screen reads the story, then runs three rounds. Each round shows a new piece of evidence that matches one fact about the culprit, a red herring, talking points and a timer. Innocent players tell the truth about their three facts; the culprit may lie, but someone else noticed each of their facts.
5. Everyone votes and the host taps in the votes, then **Reveal** plays a drumroll and shows the culprit, their confession and how the clues fit. **Play again** gives a new cast and a new culprit.

The two pages are built from `tools/mystery/engine.html` and the story text in `tools/mystery/build.py`. To change the wording, edit `build.py` and run `python3 tools/mystery/build.py` from the repo root.

## Music and sound

Every game has festive music and sound effects, made in the browser with the Web Audio API (no audio files). The menus play Jingle Bells or Deck the Halls (both public domain), the mysteries have an original suspense loop and a drumroll reveal, and the timers tick. Sound starts after the first tap, because phones need that.

The round speaker button in the corner turns sound and music on or off and sets the volume. Team answer pads, bingo cards and mystery player phones start muted so they don't clash with the host screen.

The sound code lives in `tools/sound/xmas-sound.html`. After changing it, run `python3 tools/sound/inject.py` and then `python3 tools/mystery/build.py` to update every page.

## Putting the games online

The games are live on GitHub Pages: https://insightsmith.github.io/party-games/. A push to `main` updates them after a minute or two.

## QR codes

Each game's start screen, both mystery setup screens and the menu have a QR code that opens that page. On a wide screen it shows straight away; on a phone, tap **QR code for guests' phones**. [`qr/`](https://insightsmith.github.io/party-games/qr/) shows every code on one page, to print on one A4 sheet or put on the TV.

The codes are inline SVG made by `tools/qr/build.mjs`. If the address changes, edit `BASE` there and run `npm i --no-save qrcode && node tools/qr/build.mjs && python3 tools/mystery/build.py` from the repo root.

## Adding a game

Put the game in its own folder as `index.html`, then add one line to the `GAMES` list near the bottom of the root `index.html`, one to `PAGES` in `tools/qr/build.mjs`, and a section to this README. A back link to the menu can point at `../`.
