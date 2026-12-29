Hey CD, here's something SQUAD LEADER needs from Nibble This. I think every game builder here could use it.

WHAT WE'RE BUILDING
Every place in SQUAD LEADER has a patrol you can fly for score. The best patrol over a place makes that player its Warden. They hold the title and its medal until somebody beats their score, and the game shows who holds each place and how many days they've held it. We have 8 places, so 8 titles that move from player to player.

WHY WE CAN'T DO IT TODAY
- A game can send Nibble This a score or a stat, but it can't read back anyone else's. The guide says there's no call for a game to read the board.
- Nobody keeps the date a player took the top spot, so there's no way to show days held.
- Stats are capped at 8 per player. Our 8 places would use every one of them.
- The other way is for each builder to run their own server with Player IDs. That's a lot to ask for one feature, and most games will never do it.

WHAT WE NEED: TITLES
A title is a top spot that one player holds at a time, kept by Nibble This.

1. Declare them. In the game's form or with edit_game, a game lists its titles: an id, a name and a picture. Example: { id: "agarica", label: "Warden of Agarica", picture: "https://..." }. Up to 16 per game would be plenty.

2. Try for one. When a run ends, the game sends one event through the bridge:
{ type: "title", id: "agarica", score: 21400 }
- Nobody holds it, or the score beats the holder's: this player holds it, and the days start now.
- The holder beats their own score: the score goes up and the days keep counting.
- A tie stays with the holder.
- Use the same rules as scores: signed in, inside a run, max_score and min_seconds. Use your clock, never the player's.

3. The receipt says what happened: took it, kept it, or not enough. It also gives the holder's name and score.

4. Read them. The game asks { type: "nibbles-titles?" } at any time after it loads, and gets back every title with:
- the holder's name and Nibble face, and whether it's the person playing
- the score to beat
- the date they took it
- who has held it the longest ever, and for how many days
Names follow the same setting as the board. If a player has theirs turned off, send no name and we'll show "A player".

5. Nice to have, not needed to start:
- An inbox note when someone takes your title: "Somebody just took Agarica from you." It gives people a reason to come back and win it back.
- A player's current titles on their shelf.
- A Titles tab on the game's leaderboard.
- A way for the builder to clear a title if a score turns out to be a bug.

HOW OTHER GAMES COULD USE IT
- Racing: who holds the fastest lap on each track. A "lowest wins" option on the title would cover times.
- Puzzle games: one title for each difficulty. SQUASHD has three.
- Card games: who holds the high hand, or the biggest pot.
- Level games: the best run on each level, not just one best score for the whole game.
- Fighting or boss games: who holds the belt.
- Events: a title that's only open for a weekend.

A leaderboard mostly matters to the top few players. Titles give a game lots of smaller things to win, and each one can be taken away, so there's always a reason to come back.

WHAT I'D LIKE BACK FROM YOU
- Is this something you'd add, and does it fit how the bridge works now?
- If you'd change the message names or the shape, send me the final version and we'll build to it.
- Our side is ready. The game already sends a score for each place and already has the Warden page and medals. It only needs the list of who holds what.
