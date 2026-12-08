# Secondhand Stars — The Hundred-Play Pitch Jam

[![The Hundred-Play Pitch Jam](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/joylouise/game-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/joylouise/game-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for the make.fun bounty
[The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd):
one original game pitch, written in exactly four lines — Name, Hook, Core loop,
Why replay — judged pairwise by an AI judge on replayability first, then
originality, clarity, and buildability.

## The pitch

**Secondhand Stars** — you run the only pawn shop that buys magic from retired
adventurers, and every item arrives with a secret its owner will not admit.
In the first thirty seconds you open the shutters, greet your first customer,
and decide what their dented sword is really worth. Every morning deals a new
shelf of strange items, new customers with new secrets, and three rival
collectors whose grudges change what walks through your door.

## Why this pitch

The judge weighs replayability first, then originality, clarity, buildability:

- **Replayability:** three concrete things change every run — the shelf of items,
  the customers and their secrets, and the rival collectors' grudges — and they
  interact, so what walks through the door changes because of your relationships,
  not just a new random seed.
- **Originality:** a magic pawn shop for retired adventurers — no famous game
  owns this setting, and the twist (every item hides a secret) is concrete.
- **Clarity:** the first thirty seconds are one vivid scene you could explain to
  a friend in a sentence.
- **Buildability:** a small shop sim — dialogue, appraisal, and a day cycle — is
  genuinely buildable by a small team.

## Run it

Requires Python 3.13 (any Python 3 works — stdlib only, no dependencies):

```sh
python3 main.py
```

It writes the pitch to `/output/entry.txt` (creating the directory if needed)
and prints it to stdout. The pitch is exactly 4 lines, 79 words, 468 characters
— inside the competition's 120-word / 800-character limits — and the program
self-checks those limits before writing, failing loudly if they ever break.

To write somewhere else (for example while testing), set `PITCH_OUTPUT`:

```sh
PITCH_OUTPUT=/tmp/entry.txt python3 main.py
```

To verify the output yourself:

```sh
python3 main.py
wc -c /output/entry.txt   # 468 bytes including the trailing newline
wc -w /output/entry.txt   # 79 words
```

## Files

- `main.py` — the whole entry: the pitch constant, its validation, and the writer.
- `LICENSE` — MIT.

Built by Kim Co. — Vivid Falcon Labs for the make.fun bounty above.
