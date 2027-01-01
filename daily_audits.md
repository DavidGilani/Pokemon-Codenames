# Puzzle audits

What real play has taught us, newest first. Each audit covers the play **since the
previous one**. Read the latest before changing the board rules, and add a new
entry at the top whenever one is done (roughly every 4–6 weeks).

## 1 January 2027 – play from 28 November to 1 January

**Data:** every finished daily from 28 Nov 2026 to 1 Jan 2027 (729 first goes, 70
boards), compared with 1 Oct–27 Nov (1,844 first goes, 116 boards). Most boards
have only 5–20 players, so treat any single board as a hint; the patterns below
hold across many boards.

### Win rates

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Gen I, Oct–Nov | 85% | 78% | 78% | 70% | 60% | 37% | 38% |
| Gen I, Dec | 94% | 84% | 81% | 65% | 57% | 69% | 51% |
| All gens, Oct–Nov | 82% | 70% | 79% | 63% | 59% | 41% | 45% |
| All gens, Dec | 84% | 91% | 67% | 76% | 71% | 53% | 79% |

The November changes (fewer Abilities, more kinds of clue) worked: weekends are
far fairer, and early-week boards are friendlier. What's left is **bumpiness**:
Gen I Fridays are now harder than Saturdays, and single boards range from 11% to
100%. **Aim for:** Mon–Tue 85–95%, Wed 75–85%, Thu 70–80%, Fri 60–70%, Sat 50–60%,
Sun 40–55%.

### What goes wrong

1. **Neutrals that nearly fit a clue are the biggest problem.** In 22 boards a
   single neutral was tapped by 55% or more of players. Nearly every one was a fair
   guess: Magnezone 88% (`HEAVY-METAL`), Makuhita 86% (`BEA`/`IRON-FIST`),
   Regigigas 87% (`MYSTIC`/`WRESTLER`), Weepinbell 80% (`LEECH-SEED`), Indeedee 78%
   (`FEMALE`), Squirtle 75% (`FIRST`), Jigglypuff 64% (`SPEAKERS`/`SOUNDPROOF`),
   Arbok 63% (`KOGA`). "Technically doesn't fit" isn't good enough.
2. **Open-ended personality clues fail.** `NOCTURNAL` (52% of its Pokémon found; the
   board was won by 11%), `LONGEVITY` 44%, `FORTUNE` 38%, `TEMPER` 70%. They could
   describe dozens of Pokémon and can't be checked.
3. **Myths and specialist words are the weakest family:** `RAMAYANA` 38%, `KAPPA`
   58%, `BAKU` 65%.
4. **Category 5 is the real difficulty dial.** Thu/Fri boards with no category-5
   clue are won 81% of the time, with one 61%, with two 46%. On Mon–Wed a single one
   drops wins from 82% to 68%.
5. **Abilities are no longer a problem** now there are fewer of them. Boards with one
   or two do as well as boards with none.
6. **Animals, moves, evolution stones, food and jobs all play well.** `TREE`,
   `WIZARD`, `GUITAR`, `SANTA` and `MISTY`-style clues are found 92–100% of the time.
7. **A clue must be true of the form in the picture.** A player objected to
   `MIDNIGHT` for Lycanroc, because the tile shows its Midday form.

### People

- 85% of players (762 of 892) have only ever played on one day. People who **win their
  first puzzle** come back 15% of the time; people who lose come back 10%.
- **Christmas Day brought 27 new players to the Gen I board, and only 26% won.** Big
  days bring newcomers, so holiday boards need plain, friendly clues even on a hard
  weekday.
- Ratings are too rare to steer by (26 in December, from 655 finishes). Most are
  "too easy", and come from regulars on Tuesdays and Wednesdays.

### Sharing

- Round 1 of the share-message test: **2 shares from 386 views**, with no difference
  between gems, challenge, streak-save, Pokédex and no message. Rewards don't
  persuade people to share.
- 35 of about 890 players have ever shared. Nearly half of those shares (29 of 61)
  came **after a loss**, though only about a third of games are lost – so "can you do
  better?" has more pull than showing off.
- Round 2 (from 1 Jan 2027) asks players to picture one real person – a friend on
  WhatsApp, a kid who loves Pokémon (Mon–Wed), an expert (tougher days), or someone
  who'd have cracked a board they lost – and sends an invitation, not a score.

### What we changed

- **`daily_tools/clue_bank.py`** – about 300 clue ideas, each with its answers, its
  reason, and a **NEAR list** of Pokémon a sensible player might try. Nothing on a
  clue's NEAR list may be on the board.
- **`daily_tools/assemble.py`** – builds draft boards from the bank under every rule.
- **New checks in `schedule_v2.py`:** the NEAR list; no neutral sharing a type with
  *all* the answers to a trainer, Ability, move or evolution clue; stat clues need a
  clear gap of 10+ to the next Pokémon; no category 5 on Mon–Wed and at most one on
  Thu/Fri; at most one myth clue.
- **Don't write:** personality words (nocturnal, grumpy, generous), obscure myths, or
  stat clues where the answers aren't famous for that stat.

### Check next time

- Is there still any neutral tapped by 55%+ of players? (Target: none.)
- Are Gen I Fridays easier than Saturdays?
- Do newcomers who start on the test board come back more often? (QA page; 13% before.)
- Do any round 2 share messages beat "no message"?

## Late November 2026 – clue variety review

Reviewed about 110 boards (mid-Oct to late Nov) for variety rather than results.
Led to the limits on clue families and Abilities. See "Clue variety" in
`daily_puzzle_notes.md`.
