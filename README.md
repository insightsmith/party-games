# Christmas Eve party games

Phone party games for an Aussie summer Christmas Eve. Each game is one self-contained HTML page: no build step, no accounts, no paid services. Open it in any phone browser (Android or iPhone) and play.

Open `index.html` for the menu, or go straight to a game's folder.

| Game | Folder | Players | What you need |
|---|---|---|---|
| Aussie Christmas trivia race | `trivia/` | 2 to 4 teams | One host screen, one phone per team |
| Forehead frenzy | `forehead/` | Teams take turns | One phone |
| Christmas emoji puzzles | `emoji/` | 2 to 4 teams | One host screen everyone can see |
| Christmas Eve bingo | `bingo/` | Everyone | Each person's own phone |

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

## Putting the games online

The repo is private, so guests can't open it yet. Two free ways to give everyone a link:

- **GitHub Pages:** make the repo public, then Settings → Pages → Deploy from branch `main`, folder `/`. The link looks like `https://insightsmith.github.io/party-games/`.
- **Netlify:** connect the repo (or drag the folder onto Netlify Drop). No build command; publish directory is the repo root.

## Adding a game

Put the game in its own folder as `index.html`, then add one line to the `GAMES` list near the bottom of the root `index.html` and a section to this README. A back link to the menu can point at `../`.
