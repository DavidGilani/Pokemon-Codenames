# 1-player Daily Puzzle — design notes

How the solo daily puzzle works and how to author new boards. **Start with the
checklist below** — the sections after it are the detailed reference/history.

## Authoring checklist (read this first)

A board = **9 blue + 16 neutral** tiles (no assassin). Two boards drop per day
(**Gen I** and **mixed/all-gens**); each is the same for everyone, played in one
turn (find all 9 blue; **5th wrong tap ends it**), with **unlimited conditional
hints**. The tier is **fixed by weekday**: Mon Easy · Tue Medium · Wed
Challenging · Thu Hard · Fri Hard · Sat Brutal · Sun Evil.

To author one board:

1. **Pick 9 varied blues.** Draw 9 from the pool; make them span types and
   (mixed) generations — see the spread rule. Re-roll if they don't admit a good
   clue set.
2. **Write UP TO 5 clues that cover all 9 blues.** Fewer than 5 is fine if every
   blue is covered and the tier's mix still holds. Numbers may sum to >9
   (overlaps are good). **The AUTHOR invents the connection** — the fact bank is
   only for *checking*, never a menu of clue words.
3. **Every clue must be CORRECT (Rule 0).** A clue's property must hold for
   *exactly* its listed tiles and **no other tile** — neutral **or** another
   blue. In particular a **type clue must include EVERY blue of that type** (a
   Steel clue on 3 tiles when 5 blues are Steel is wrong).
4. **No redundant/overlapping-to-death clues.** No clue's tile-set may be
   **wholly contained in another clue's** (splitting {A,B,C} into a separate
   {A,B} is a dull split; identical sets are likewise out).
5. **Variety.** Use **≥3 different clue families** across the board (**≥4 on
   Hard/Brutal/Evil**), and **never more than 2 clues from one family** (Easy may
   use up to 3 type anchors). Gen I boards: **≤1 Ability clue, ideally 0**. See
   "Clue variety" below for the family list and fresh ideas (type,
   colour, sprite, real-world animal, lore/pun, trainer, move, stat…). **No
   disguised-type clues** (don't dress a shared type up as `WYRM`/`BLAZE` — use
   the honest type word, at most 1–2 type/colour anchors per board).
6. **Cap evolution-family clues.** A clue that groups a mon with its own
   evolution line counts as one "evo group": **≤1 per board, ≤3 per rolling 7
   days** (both pools). Prefer grouping blues by something *other* than a shared
   evo line.
7. **Hit the tier's category mix** (table below) and, for **Brutal/Evil**, the
   gate: clue numbers **sum ≥ 11** and **≤ 1 single-tile clue**.
8. **Anti-repetition** (both pools together): a clue **word** not reused within
   7 days; a **word→group** pairing not within 14 days; a **concept** (synonyms
   collapse) not within 5 days; a mon is a **blue** at most once per **5 days**
   (Gen I) / **10 days** (mixed).
9. **Strict letter rule.** A clue/hint word must not share **3+ consecutive
   letters** with ANY of the 25 tile names.
10. **Hints.** Every blue is covered by **≥1 easier hint**; each hint carries a
    one-line `explain`. **Randomise** clue order, hint order, and tile positions.

Everything above is enforced by `daily_tools/schedule_v2.py` (which reads the
hand-authored boards in `daily_tools/boards_v2.py`, checks them against the live
anti-rep corpus in `daily_tools/live_boards.json`, and emits new-board upserts to
`pending_upserts.sql`). It is self-contained — auto-detects the repo root, needs
no CSVs, and computes its date window from `today` — so it runs in any fresh
checkout. The rest of this doc explains the reasoning.

## Start from the clue bank (Jan 2027)

New boards come from **`daily_tools/clue_bank.py`** (clue ideas, answers, reasons and
NEAR lists) put together by **`daily_tools/assemble.py`**. The lessons behind it are in
**`daily_audits.md`** – read the newest entry first. The test for every board:
*look at each neutral and ask whether a sensible player could tap it for any clue.*
If yes, it goes on that clue's NEAR list and off the board.

## Holiday & special-day boards

Before authoring, check **`holiday_boards.md`**. If a date you're filling is
listed there, build that day's boards (both pools) around the listed theme,
following every normal rule and the date's weekday tier. Holiday boards may be
written as soon as their date enters the 8-week window, so the owner has time to QA them.

## Recurring QA themes to PRE-EMPT (distilled from weeks of owner feedback)

These are the things the owner flags again and again in QA. The verifier catches
some of them; the rest are *authoring judgement* the generator must apply up
front so boards don't come back for rework. **Check every board against this list
before shipping.**

1. **Repetition is the #1 complaint — so over-diversify, don't just scrape past
   the windows.** The owner repeatedly asks "have these clues/Pokémon been used
   recently? move the board if so." Two concrete habits:
   - **Actually run the anti-rep check and MOVE, don't ship-and-hope.** If a
     board would clash (a clue word within 7d, a group within 14d, a concept
     within 5d, a blue within its 5/10-day cap, or the evo-family window), push
     it to the next free date of the same weekday tier — never ship the clash.
   - **Watchlist of over-used mons — actively avoid these as blues** unless
     genuinely fresh: the poison-gas gang **Grimer, Muk, Koffing, Weezing**;
     also **Magneton, Gourgeist**, and any mon that has been blue in the last
     couple of weeks. The frequency cap is a *floor*, not a target — if a mon
     has been blue recently, pick a different one even if the cap technically
     allows it. Rotate the pool; the owner notices "these have come up a lot."
   - Same for **clue concepts**: if `BEAK`, `TAIL`, `SLUDGE`, `SEAL`, etc. feel
     familiar, they probably are — vary the handle.

2. **Clue words must be single, real, standalone words — NO hyphen-smushing.**
   The owner has rejected `skull-cap`→`skull`, `golem-trio`→`golem`,
   `magma-shell`→`magma`, and killed `serpent-beauty` outright ("abusing the
   hyphen to jam two words together"). Rule: **one honest word.** A hyphen is
   only allowed for a genuinely hyphenated real term or proper noun
   (`ROBIN-HOOD`, `WILL-O-WISP`, `TEAM-ROCKET`). Never bolt a second word on to
   force a clue to fit — if it needs two words, find a better single word.

3. **Ability clues must BE the ability's real name.** `MENACE`→`INTIMIDATE`,
   `BUOYANT`→the real ability. If you're cluing a shared Ability, the clue word
   is the Ability itself (INTIMIDATE, LEVITATE, SWIFT-SWIM), and the explanation
   names the Ability *and what it does* (see Clue explanations below). Don't
   paraphrase the ability into a vague word.

4. **A clue must not also fit a NON-blue (neutral) tile — Rule 0 covers neutrals,
   not just other blues.** This is the correctness gap the owner catches most:
   `TAILED` with **Tauros** (a neutral with a prominent tail) on the board;
   `SPIRIT` that also reads as **Greavard**; `STARTER` while **Froakie** (a
   starter, but neutral) sits there; a Psychic clue while neutral **Mew** is
   Psychic. **When filling the 16 neutrals, exclude any species that plausibly
   matches ANY clue's actual idea** — not only its type/colour (which the code
   bans) but its *concept*: starter, legendary, the animal, the tail/feature,
   the ability, the myth. If a neutral could tempt the player under a clue, swap
   it out. Treat the whole 25-tile board, not just the 9 blues.

5. **Every factual claim must be actually true — verify, don't trust a tag.**
   The owner has queried "is Machop really an ape?", "Piloswine looks like a
   mammoth, not a boar", "is Espeon a fox?", "I don't see a pouch on Morpeko's
   belly". The fact bank's `arch`/`based_on`/`sprite` are *candidates*, and some
   are arguable or wrong. Before using an animal / "based on" / sprite-feature
   clue or hint: **confirm it's genuinely defensible** (Piloswine → *mammoth*,
   not boar; if an archetype is debatable, pick the safer word or a different
   clue). Sprite-feature clues/hints must describe something **actually visible
   on that sprite**.

6. **Sanity-check *perceived* difficulty against the weekday tier.** The
   category formula is a floor, but an obscure or clever clue can make a "Hard"
   board *feel* Brutal, and vice-versa. The owner moves boards that feel off
   ("this is really Challenging → move to a Challenging day"; "Omen is too hard
   even for Hard"; "the juvenile clue is too hard"). If a clue is genuinely
   obscure (`OMEN`, `JUVENILE`, `KAPPA` without help), either make its
   *explanation* do the teaching, swap it for something fairer, or move the
   board to a harder day. Aim the felt difficulty at the weekday, not just the
   cat-count.

7. **Don't clue a mon by something a hyphen-buried second property "technically"
   satisfies.** Prefer the clean, central connection. (`SEAL`→Seel technically
   works but is a name fragment / weak; the owner preferred `BLUBBER`.) When a
   clue only *technically* passes, it usually reads as a stretch — find the
   clean one.

8. **Plain words beat clever synonyms.** Stat clues use the stat's own name
   (`SPEED`, not `FLEET`/`QUICKSILVER`/`SPRINTER`; Gen I `SPECIAL`, not
   `GENIUS`/`OVERDRIVE`). Lower tiers need everyday words (`PACHYDERM`, `TUFT`,
   `JUVENILE` were too hard for Easy/Medium); save rare vocabulary for Hard+,
   and even then the explanation must teach it. UK spelling (`GREY`, `COLOUR`).

9. **Sprite and "based on" claims must be obvious at tile size.** Rejected:
   Munna's "trunk" (too small to see), Morpeko's and Wingull's "pouch", Paras's
   "nippers", Machop as an "ape", Piloswine as a "boar". If you have to squint,
   don't use it.

10. **Check visible features across ALL 25 tiles.** `CLAWS` failed because
   Kingler and Spearow have claws too; `WINGS` because Articuno/Beedrill have
   wings; `YELLOW` because Sandshrew is yellow; `HUMANOID`/`BIPEDAL` are too broad
   (Hypno etc.). Colour clues: drop neutrals that are even *partly* that colour.
   Seasonal/theme clues: drop neutrals that fit the theme loosely (Ekans read as
   a Halloween "decoration" snake).

11. **No clue that sounds like a tile's name** (`SEAL` with Seel on the board),
   and a hint must never repeat a base-clue word (Haunter's `TONGUE` hint when
   `TONGUE` was already a clue).

12. **Gen I boards: avoid Abilities** (they didn't exist in Gen I). Reach for Gen
   I-native ideas instead: gym leaders / Elite Four / rival (`GIOVANNI`,
   `SABRINA`, `LORELEI`), the Gen I `SPECIAL` stat, Kanto places, Red/Blue
   version exclusives, evolution stones, the anime.

## Clue variety (Nov 2026 review – read before every board)

A review of ~110 boards (mid-Oct → late Nov) found the generator leaning on the
same three handles: **real-world animal ("arch") ~40% of all clues**, **type**
~18%, **Ability** ~15%. Many Hard boards had 3–4 animal clues; many Brutal/Evil
boards had 3 Abilities (the owner: "too ability heavy – ideally one clue of each
kind, two at most"). Both pools on the same day also often mirrored each other
(both Easy boards `WATER GROUND STEEL`). The verifier now enforces: **≤2 clues
per family** (≤3 type on Easy), **≥4 families on Hard+**, **≤1 Ability on Gen
I**, and **no clue word shared by the two pools on the same day**.

**Aim for a different *mix* each day.** Before writing clues, pick the families
first (e.g. today: trainer + object + stat + type + animal), then find blues and
neutrals that fit. Rotate which families appear across the week. The animal
family is the default crutch – use **at most one animal clue** on most boards.

**Families to rotate through** (category in brackets; examples are starting
points – every one still needs Rule 0, the letter rule and anti-repetition):

- **Type / colour anchor** (1) – `FIRE`, `GREY`. One per board on Medium+.
- **Sprite feature** (2) – `HORN`, `STRIPES`, `HEADBAND`. Must be obvious.
- **Everyday object it resembles** (2–3) – `CANDLE` (Litwick), `TEAPOT`
  (Sinistea/Polteageist), `KEYS` (Klefki), `ICE-CREAM` (Vanillite line),
  `MAGNET` (Magnemite), `POKEBALL` (Voltorb/Electrode, Foongus), `CHANDELIER`
  (Chandelure). Fresh and very fair.
- **Food & drink** (3) – `CAKE` (Alcremie, Slurpuff), `APPLE` (Applin line),
  `BREAD` (Dachsbun), `TEA` (Sinistea), `HONEY` (Combee/Teddiursa lore).
- **Music & instruments** (3–4) – `DRUM` (Rillaboom), `GUITAR` (Toxtricity),
  `VIOLIN` (Kricketune), `SPEAKERS` (Noivern/Exploud), `SINGER` (Jigglypuff,
  Primarina).
- **Jobs & roles** (3–4) – `NURSE`/`DOCTOR` (Chansey, Audino), `NINJA`
  (Greninja, Ninjask, Accelgor), `KNIGHT` (Sirfetch'd, Escavalier), `WIZARD`
  (Alakazam, Delphox, Mismagius), `BUILDER` (Timburr line), `DANCER`
  (Hitmontop, Oricorio, Lilligant), `CLOWN` (Mr. Mime).
- **Real animal** (3, technical name 4) – `FOX`, `CEPHALOPOD`. ≤1 per board now.
- **Pokédex category ("the ___ Pokémon")** (4) – from the fact bank's `genus`,
  e.g. `MOUSE` (Pikachu, Rattata, Sandshrew are all "Mouse Pokémon"),
  `BALLOON`, `HYPNOSIS`. Genuinely new and very Pokédex-flavoured.
- **Trainer / anime** (3) – gym leaders, Elite Four, champions, `TEAM-ROCKET`
  (Ekans/Arbok, Koffing/Weezing, Meowth, Wobbuffet), `ASH`, `BROCK`, `MISTY`.
- **Place / habitat** (3–4) – `VOLCANO`, `CAVE`, `DESERT`, `POWER-PLANT`
  (Kanto), `SAFARI`, a route or town (Lavender Town ghosts).
- **Famous move** (4) – `EXPLOSION`, `SPLASH`, `TRANSFORM`, a signature move.
- **Evolution method** (5) – `TRADE`, `FRIENDSHIP`, a stone, `NIGHT`.
- **Size / weight / stat** (4–5) – `TINY`, `GIANT`, `HEAVYWEIGHT`, `SPEED`,
  `DEFENSE`, `SPECIAL` (Gen I). Use the stat's real name.
- **Gender & breeding** (5) – `HER` (all-female), all-male species,
  `GENDERLESS`, an egg group.
- **Myth & folklore** (5) – `KITSUNE`, `KAPPA`, `GOLEM`, `GENIE`, `NAGA`.
- **Ability** (5) – the real Ability name. ≤1 per board (≤2 on mixed Evil),
  ideally 0 on Gen I.
- **Box art / mascots & firsts** (3–4) – version mascots (`COVER`), Pokédex
  `#001`-style trivia, the first Pokémon of a generation.
- **Anti-clue** (5) – `× 0`: a word that fits several neutrals but none of
  your Pokémon. Rarely used; good spice for Brutal/Evil.

## Clue explanations (the post-game "what each clue meant" — make them richer)

The reveal screen lists each clue with a one-line `explain` (and each revealed
hint with its own). **Owner feedback: these are too short and vague** — "It's
from their Pokédex lore – kappa" or "each was a landmark 'first' in Pokémon
history" doesn't teach or delight. Make **all** clue/hint explanations a bit
longer and genuinely informative (not only the lore ones).

**How we do it: the AUTHOR writes a bespoke `explain` per clue** (an optional 5th
element of the clue tuple in `boards_v2.py`), and the template in
`daily_common.py` is only the fallback. Write it as **one or two sentences that
say something concrete**:

- **Lore / Pokédex clues:** quote or closely paraphrase the *actual Pokédex
  entry* for the relevant mon, and connect it to the clue. Not "it's lore –
  kappa" but e.g. *"Golduck is the Duck Pokémon, but its webbed limbs, bill and
  the gem on its forehead come straight from the kappa — a mischievous Japanese
  river-spirit."* If it's a piece of real-world / franchise trivia (e.g. "which
  was the *first* Pokémon"), **look it up and get it right** — go beyond the
  fact table (Bulbasaur is #001; Rhydon was the first ever *designed*; etc.).
- **Ability clues:** name the Ability **and what it does** — *"They all have the
  Intimidate Ability, which lowers the opposing Pokémon's Attack when they enter
  battle."* (This is exactly the "explain X which does Y" the owner asked for.)
- **Animal / "based on" clues:** name the creature and the tell — *"Both are
  based on the cephalopod family: Octillery is a clear octopus, and Omastar an
  ammonite, an extinct shelled relative of squid."*
- **Myth clues:** name the specific myth and the link — *"The kitsune is a
  many-tailed fox-spirit of Japanese folklore said to live a thousand years —
  hence Ninetales' nine tails and long life."*
- **Sprite / stat / type clues** still get a fuller sentence than the terse
  default (point out *what* to look for, or *how* they stand out), but they
  needn't be paragraphs — match the effort to how much there is to say.

Keep them **accurate** (see theme 5 — no invented "facts"), friendly, and free
of the internal category jargon. Two sentences max. When you fix a board from QA
feedback, upgrade its explanations at the same time.

**Data vs. lookup (decided):** we do **not** bulk-expand `pokemon_facts.json`
with full Pokédex entries for all ~1,025 mons — only ~18 clues need an
explanation each day, the text is authored once per board, and dumping a
thousand copyrighted entries is heavy and unnecessary. Instead the **generator
writes the explanation at authoring time** (it already reasons about each clue,
and can look up the real dex entry / ability effect / trivia and verify it).
`pokemon_facts.json` stays the *verification* bank; the prose lives on the board.

## The concept (as agreed for the first cut)

- **One player.** No clue giver — the clues are pre-written ("by the AI").
- **5×5 board, 9 blue tiles** (same tile counts as a co-op board: 9 blue,
  15 neutral, 1 assassin).
- The player is given **up to 5 clues**, each with a number, that between them
  cover all 9 blue tiles (e.g. 2+2+2+2+1, or 3+2+2+1+1). Fewer than 5 is fine as
  long as all 9 are covered and the tier's mix still holds.
- The player gets **one turn** to find all 9 blue tiles. Success = all 9 found.
- **Two puzzles per day:** one drawn from **Gen I only**, and one drawn from
  **any generation (mixed)**. Same two puzzles for everyone that day
  (a "Wordle-style" daily), each with a shareable result.
- **Board-first generation** (owner preference): deal the 25 tiles randomly
  first, THEN write clues for whatever blues came up. This yields far more
  interesting, creative clues than choosing blues to fit a clue.
- **Player help:** the player may request **up to 3 extra clues** (one at a
  time) if stuck, so they can still finish with some assistance. (Track how many
  hints were used in the result/stats.)

## Locked decisions (from owner feedback)

- **Board:** 9 blue + **16 neutral**. **No red tiles and NO assassin** — both
  play identically to a neutral for a solo player, so the board is just 9 blue
  vs 16 neutral. (Earlier drafts kept an assassin; it was removed.)
- **Scoring:** you may keep tapping until you either find all 9 blue (win) or
  make your **5th mistake** (i.e. 4 mistakes allowed; the 5th ends the game —
  loosened from 3 so players get a bit more rope). On finish, reveal the full
  board, show **which Pokémon each clue was pointing to**, and show a **share
  button**. Score = blues found / 9, plus neutrals hit and time taken.
- **Share text carries NO board grid** — that would hand the answers to whoever
  you share with. Share only: outcome (all 9 or not), mistakes, guesses, time,
  and the difficulty label.
- **Difficulty badge (shown to the player):** derived from the clue-category
  spread — `highs`(cat≥4)≥4 → Evil, ≥3 → Brutal; else by count of cat-1 clues:
  0 → Hard, 1 → Challenging, 2 → Medium, 3+ → Easy.
- **Brutal / Evil structural gate (NEW):** the category spread above is
  necessary but NOT sufficient. For a board to ship as **Brutal or Evil** it must
  ALSO satisfy both:
  1. **At most ONE `× 1` clue** (i.e. at most one clue that points to a single
     tile). The rest must each group ≥ 2 blues.
  2. **The clue numbers must sum to ≥ 11** — i.e. at least **two overlaps**
     (a blue appearing under a second clue) beyond the 9 tiles. This forces the
     "which tile is double-clued?" ambiguity that makes the top tiers actually
     hard. If a board hits the category spread but fails either test, tighten the
     clues (merge singletons, add overlap) or label it Hard instead.
- **Randomise TILE positions (NEW — important):** the 9 blue tiles must be
  scattered to random grid positions, NOT left in a fixed pattern. The
  board-authoring convention put blues at positions `0,2,4,6,8,10,12,14,16`
  (a fixed checkerboard) on every board, which produced the exact same visual
  layout every single day — a dead giveaway for regulars. When emitting a
  puzzle, apply an independent random permutation of the 25 positions and remap
  the tiles AND every clue/hint `t` array through it together. (`28_updates.sql`
  retro-shuffled all saved boards.)
- **Randomise clue order (NEW):** the 5 base clues (and the hint list) must be
  shuffled, NOT listed in board order. Do not order clues to follow the tiles
  top-to-bottom / left-to-right — that quietly leaks which clue maps to which
  region of the grid. Shuffle the `clues` array (and `hints`) before storing.
- **Anti-repetition (two rules, both enforced; count BOTH pools together):**
  1. **No repeated grouping for 2 weeks.** A **(clue word → exact Pokémon)** or
     **(clue word → exact group of Pokémon)** pairing may NOT repeat within the
     **previous 14 days**. This explicitly includes single-Pokémon clues: if
     `FINS → Garchomp` or `PSEUDO → {Garchomp, Tyranitar, Salamence}` was used in
     the last fortnight, that exact pairing is off-limits. (A *different* group
     for the same word is allowed under this rule — but see rule 2.)
  2. **No repeated clue word for 1 week.** The **same clue word** may NOT be used
     at all within the **previous 7 days**, even for a completely different set of
     Pokémon. E.g. if `MEGA` appeared on any board in the last week, don't use the
     word `MEGA` again this week (regardless of which mons). This forces genuinely
     varied vocabulary day to day.
  Practically: keep a running list of the last fortnight's (word → group) pairs
  and the last week's words, and check every candidate clue against both before
  locking it.
- **Anti-repetition (three MORE rules, added after boards kept reusing the same
  ~20 Pokémon and the same connections under synonyms; count BOTH pools):**
  3. **Pokémon-frequency cap.** A Pokémon may appear as a **blue at most once per
     10 days** (across both pools). Before, a handful of "easily-clued" mons
     (Garchomp appeared in 55% of mixed boards; Rhydon/Cubone/Alakazam/Machamp
     ~1-in-3 gen1 boards) dominated because they were the ones we already had
     hooks for. The cap forces the pool to rotate. (As a neutral a mon may recur
     freely — only its use as a *blue* is capped.)
  4. **Clue-concept tracking (not just the word).** Rule 2 only blocked repeated
     *words*, so we dodged it with synonyms — `CEPHALOPOD`/`KRAKEN`/`SQUID`/
     `INKLING` are all the same idea, as are `FOSSIL`/`EXTINCT`/`RELIC`/`AMBER`/
     `TRILOBITE`, or `EARTHQUAKE`/`QUAKE`/`TREMOR`. Tag every clue with its
     **underlying concept** (its `arch`/`tags` fact, e.g. `cephalopod`, `fossil`,
     `fighter`, `intimidate`, `ghost`, `pseudo`) and use **no concept more than
     once per 5 days** — synonyms count as the same concept. This is what stops
     boards *feeling* repetitive even when the exact words differ.
  5. **Force cross-type / cross-gen spread.** A board's 9 blues must span at least
     **4 distinct primary types** (gen1) / **5 distinct primary types** (mixed),
     and mixed boards must span at least **3 generations**. Stops every board
     looking like the same cluster of dragons/fossils/fighters.
  6. **Cap evolution-family groupings.** Grouping a Pokémon with its own evolution
     (e.g. `SUMO → {Machop, Machoke}`, `LEVIATHAN → {Dratini, Dragonair,
     Dragonite}`) is the *easiest* 2–3-tile clue to write, so left unchecked it
     dominates — most boards ended up leaning on evolution pairs, which reads as
     lazy/repetitive. So: a clue counts as an **evolution-family group** when
     **≥2 of its members share an evolution family**. **At most ONE** such group
     per board, and **at most THREE** across any rolling **7-day** window (both
     pools counted together). In practice that means the *majority* of boards
     must group their blues by something OTHER than shared evo line — shared type
     across different families, a real-world archetype spanning families
     (`CANINE`, `RAPTOR`), colour, a shared move/lore/pun. This is the whole
     point: force genuinely varied, thought-about connections instead of "here's
     a mon and its next stage". Verifier-enforced in `schedule_v2.py`
     (`evo_groups`).
- **Use the Pokémon fact bank (`pokemon_facts.json`).** Clue authoring is now
  data-driven: pick 9 genuinely varied blues FIRST (obeying rules 3-5), then let
  each mon's facts (types, colour, `evo`, `egg`, `arch`, `tags`, `stat`) surface
  many candidate connections — instead of only reaching for the mons we already
  know a hook for (which is exactly what caused the repetition). The file lives in
  the repo root; it's an **authoring aid only** and is never shipped to the site.
  Built/validated by `daily_tools/build_facts.py`.
- **Extra clues are conditional + unlimited.** Hints carry hidden target
  positions; `daily_hint_next` serves the un-shown hint covering the most
  STILL-UNREVEALED blues (tie-break: easier category first). So **every blue
  must be covered by at least one hint** (grouped is fine), and hints should be
  **easier** than the base clues. The player can keep asking until no helpful
  clue remains.
- **Clues:** up to **5, all shown at once**. Single words.
  - **Group generously:** a clue can cover as many blues as genuinely fit
    (2, 3, 4, even more) — don't split a clean group into singletons. If BUG
    covers 4 blues, make it `BUG × 4`. And a **type clue must cover EVERY blue of
    that type** (don't say `STEEL × 3` when 5 blues are Steel).
  - **Overlap is GOOD and preferred where achievable:** a blue may appear in
    more than one clue (numbers can sum to >9), which adds a nice "which tile is
    double-clued?" layer. BUT **no clue's set of blues may be wholly contained in
    another clue's** — that includes two identical sets *and* the boring
    {A,B}-inside-{A,B,C} split. Overlap where the clues genuinely cross; never
    nest one entirely inside another.
  - **Anti-clues (number 0):** a clue may state a category with `× 0`, meaning
    **none of your blues are in it**. Use it to eliminate a tempting neutral —
    e.g. `LEGENDARY × 0` tells the player the legendary bird Articuno is NOT
    theirs, disambiguating a `BIRD` clue. Anti-clues count as one of the 5 and
    cover no tiles.
  - **Not traps:** clues are our best attempt to lead the player to all 9 blues
    and away from neutrals; we do NOT plant neutral collisions on purpose. Some
    residual risk is fine (and unavoidable on a random board) — note it, don't
    engineer it.
- **Timer:** runs for the attempt (starts on first tap) and is included in the
  shareable result.
- **Stats:** show blues found, neutrals hit, hints used, and time.
  **Streaks:** deferred — they'd rely on browser cache (`localStorage`), which
  breaks across devices without login, so not worth it for v1.
- **Generation:** two dailies — one Gen-I-only, one mixed (any generation).

## Where the clues come from — my recommendation

**Pre-generate puzzles offline and store them; do NOT call an LLM live in the
browser.** Reasons: there's no backend to hold an API key safely, clue quality
needs a human glance before it goes live, and a daily puzzle only needs one new
puzzle per day (cheap to batch a month ahead).

Concretely:
1. A small generator (script or just me, by hand at first) produces a dated
   puzzle: 25 Pokémon, which 9 are blue, and 5 clues with numbers + the blue
   tiles each clue is meant to link (kept server-side / not shown).
2. Store puzzles in a new Supabase table `daily_puzzles(date, board jsonb,
   clues jsonb, ...)` with RLS so the answer key isn't readable until after
   you submit (mirroring how `card_key` is hidden today).
3. The client loads **today's** puzzle, shows the 5 clues, takes one turn,
   scores it, and shows a shareable emoji-grid result.

**Do I need the Supabase human data to write clues?** Not strictly — public
Pokémon knowledge (types, colours, evolutions, Pokédex lore, name puns,
habitats, legendary groupings) is more than enough to write strong clues, and
the worked examples below were written that way. But your real data is genuinely
useful for **calibrating difficulty and tone** — seeing what words real clue
givers reach for, how ambitious their numbers are, and which links land. So
it's worth exporting.

## How to export the learning data (run in Supabase SQL editor)

This dumps, per finished game, the full board (Pokémon + secret colour) and the
clues + guesses that were actually played. Export the result as CSV/JSON from
the Supabase UI and send it over — I'll use it to tune clue style/difficulty.

```sql
select jsonb_pretty(jsonb_build_object(
  'mode',      r.mode,
  'clue_log',  r.clue_log,   -- [{team, word, number}]
  'guess_log', r.guess_log,  -- [{clue_index, name, colour, correct}]
  'board', (
    select jsonb_agg(
      jsonb_build_object('name', c.name, 'colour', k.colour)
      order by c.position
    )
    from cards c
    join card_key k on k.room_id = c.room_id and k.position = c.position
    where c.room_id = r.id
  )
)) as game
from rooms r
where r.clue_log is not null
  and r.clue_log <> '[]'::jsonb
order by r.created_at desc
limit 500;
```

(If `created_at` doesn't exist on `rooms`, drop the `order by` line.)

## Rule 0 — every clue must be CORRECT (non-negotiable)

A clue is **incorrect** if the property it names is true of **any tile that is
not one of your blues** (a neutral or the assassin). It doesn't matter that the
player *might* still guess right — the clue itself is wrong if it links tiles
that aren't all blue.

- ❌ `PSYCHIC × 2` when a neutral (or the assassin) is also Psychic-type.
- ❌ `BLUE × 3` when there are blue-coloured neutrals on the board (dense boards
  make colour clues frequently illegal — check every tile).
- ✅ Correct means: the clue's property holds for **exactly** its listed blues
  and for **no other tile** on the board.

This is why the generator is board-first + re-deal: on a random board most
type/colour words are *incorrect* (shared by a neutral), so we lean on narrower
handles (sprite/lore/pun/stats) or re-deal. Always verify correctness against
all 25 tiles before locking a clue. `WYRM × 3` for the dragons is fine only if
no neutral/assassin is Dragon-type (note: a dragon-*looking* Gyarados is
Water/Flying, so it is correctly excluded — that nuance is fair difficulty).

## Clue-difficulty categories (EVERY clue idea maps to ONE of these 5)

Tag every clue with a category 1–5. A good board **mixes categories AND clue
families** — variety is what makes it fun (see the mix section below).

**Category 1 — the easy, well-known groupings.** Read instantly once you know the
category. Use only when the property is unique to the blues (Rule 0).
- **Type / Colour:** `FIRE`, `GHOST`, `WATER`, `PINK`, `YELLOW`.
- **Same evolutionary family:** name the family so the shared line is obvious —
  `EEVEE` (the eeveelutions), `NIDO` (the Nido family).
- **Starters:** the blues are all starter Pokémon — `STARTER`.
- **Legendaries:** the blues are all legendary — `LEGENDARY` (as a *positive*
  grouping; the `× 0` anti-clue version is Cat 5, see below).

**Category 2 — Sprite / visual.** Something you can SEE on the tile: `SKULL`
(Cubone), `PUPA` (Kakuna), `HORN`, `THREE` (heads/bodies), `SHELL`, `BLADES`,
`SIX` (Exeggcute). Read, not thought.

**Category 3 — Trait/behaviour, EXACT animal, or era/who (light knowledge).**
- **Trait / behaviour:** `DIGGER`, `KICK` (Blaziken), `SLEEP`, `SING`.
- **Real-world archetype — the exact animal it most resembles:** `FELINE` (cat),
  `CANINE` (dog), `EQUINE` (horse), `SERPENT` (snake), a plain `BEAR`. You just
  recognise the animal.
- **Same generation / region:** the blues all debut in one generation/region —
  `KANTO`, `JOHTO`, `GEN-I`.
- **Popular trainer / character:** linked by a *well-known* trainer, gym leader,
  or series character (a famous leader's/rival's team).

**Category 4 — Lore / pun / technical grouping / route / move / niche character.**
- **Lore / Pokédex flavour / pun:** `AURA` (Lucario), `ORPHAN` (Cubone),
  `KING`→Nido**king**.
- **Real-world archetype — a TECHNICAL biological grouping** (not the obvious
  animal): `CEPHALOPOD`, `CRUSTACEAN`, `PRIMATE`, `RAPTOR` (birds of prey),
  `MUSTELID`. Harder because it's the scientific class, not "cat"/"dog".
- **Same route / area:** all found in one place — `CINNABAR`, `VIRIDIAN-FOREST`,
  `SAFARI`.
- **Shared popular / signature move:** they all learn a famous move —
  `EARTHQUAKE`, `HYPER-BEAM`, `FLY`, `SURF`.
- **Less-popular trainer / character grouping.**

**Category 5 — Stats / connection / mythology / anti-clue.** Link tiles that
share **nothing visible** — the hardest to spot.
- **Stats:** base-stat standouts (highest Special Attack, fastest, heaviest).
- **Connection:** same **Ability** (`INTIMIDATE`, `LEVITATE`), same **evolution
  method** (`TRADE`, `STONE`), same **egg group**, or **has a Mega Evolution**
  (`MEGA`).
- **Mythology / folklore origin:** `KITSUNE` (Ninetales), `PHOENIX`, `GENIE`,
  `GOLEM`.
- **Anti-clue (`× 0`):** a category NONE of your blues are in (`LEGENDARY × 0`),
  used to fence off a tempting neutral. Anti-clues are **always Cat 5**.

## Category mix per difficulty tier (balancing)

Difficulty is the whole mix, not just "how many Cat-1 clues". Two things drive it:

1. **Cat 2 is nearly as easy as Cat 1.** A sprite clue (`HORN`, `THREE`, `SHELL`,
   `BLADES`) is *read, not thought*, so a board built mostly from Cat-2 clues
   plays easy even with zero Cat-1 clues. That's why the top tiers **cap** Cat 2.
2. **Variety is required.** Use clues from at least **3 different families** across
   the 5 base clues — never stack (e.g. three sprite clues, or three connection
   clues). Variety is the fun, and it also spreads the difficulty honestly.

### Difficulty by day of week (FIXED schedule)

Every date's tier is set by its weekday — **the same for both pools that day**.
The week ramps up and peaks across the weekend:

| Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|-----|-----|-----|-----|-----|-----|-----|
| Easy | Medium | Challenging | Hard | Hard | **Brutal** | **Evil** |

This is a hard rule: when authoring/scheduling, a date MUST get a board of its
weekday's tier. If a good board is the wrong tier for its date, **move it to the
next free date whose weekday matches its tier** rather than discarding it.

Target mix over the 5 base clues (the tier is fixed by weekday, above):

| Tier | Cat 1 | Cat 2 (sprite) | Cat 3–5 | also |
|------|-------|----------------|---------|------|
| Easy | 3–4 | rest | — | — |
| Medium | 2 | ~2 | ≥1 Cat 3–4 (**≤1 Cat 4–5**) | — |
| Challenging | 1 | 1–2 | ≥2 Cat 3, **≤1 Cat 4–5** | keep it *below* Hard |
| **Hard** | 0 | **≤1** | exactly **2 Cat 4–5** + ≥1 Cat 3 | — |
| **Brutal** | ≤1 | ≤1 | exactly **3 Cat 4–5** | ≤1 `×1` clue, **sum ≥ 11** |
| **Evil** | 0 | **0** | **≥4 Cat 4–5** | ≤1 `×1` clue, **sum ≥ 11** |

**sum ≥ 11** = the five clue numbers add to **11 or more**, i.e. at least two
blue tiles are each covered by a second clue (the "which tile is double-clued?"
ambiguity that makes the top tiers genuinely hard). REQUIRED for Brutal and Evil
and verifier-enforced. (A single Cat-1 "type umbrella" is allowed in Brutal to
set up the overlaps; Evil stays pure — no Cat 1, no Cat 2.)

This keeps the **displayed** badge (`highs`=cat≥4: ≥4→Evil, 3→Brutal; else by
Cat-1 count 0/1/2/3+ → Hard/Challenging/Medium/Easy) in agreement with the
authored intent: Challenging ≤1 high, Hard exactly 2 highs, Brutal 3, Evil ≥4.
(Playtest note: early Challenging boards read a touch *hard* — the `≤1 Cat 4–5`
cap keeps Challenging genuinely easier than Hard.)

Guidance beyond the table: never make all five Category 1; prefer richer
multi-tile Cat 4–5 clues over strings of `×1` sprite clues.

**No disguised-type clues (IMPORTANT).** A higher-category clue must not simply
be a type word in disguise. `BLAZE`/`FLAME`/`INFERNO` = Fire, `SHADE`/`PHANTOM`
= Ghost, `WYRM`/`DRAKE` = Dragon, `DIRT`/`EARTH` = Ground, `AQUA`/`WAVE` =
Water, `BOLT`/`VOLT` = Electric, `FROST` = Ice, `TOXIN` = Poison, `PETAL`/`LEAF`
= Grass, etc. If the blues a clue links share **only a type**, a fancy synonym
adds no challenge over the plain type word — so **do not use it as one of the 5
base clues**. Instead:
- Use the **honest type word** (`FIRE`, `GHOST`, `WATER`…) as a plain Cat-1
  anchor — but **at most 1–2 type/colour anchors per board**.
- Make the other 3–4 clues **genuinely non-type**: group by sprite feature
  (`HORN`, `THREE`, `BLADES`, `SHELL`), lore/pun (`FOSSIL`, `PSEUDO`, `ORPHAN`,
  `ROYALS`, `BOND`), behaviour (`DIGGER`, `SING`, `KICK`), or stats — and prefer
  groupings that **span multiple types** (that's what makes them hard).
- Colour clues (`PINK`, `YELLOW`) are fine and are NOT type disguises — colour
  is a legitimate separate handle (as in classic Codenames).

**Skew harder (playtest feedback):** the first live puzzles played **too easy**.
The main lever is not just *which* categories but *how the hard ones group*:

- **Make higher-category clues cover MULTIPLE blues, not single tiles.** A
  Category-4/5 clue that links 3–4 blues (e.g. a shared Pokédex trait, a
  base-stat standout like *highest Special Attack*, or a subtle lore theme) is
  far more challenging — and more satisfying — than five easy 1-tile clues.
- Avoid puzzles that are mostly "one clue → one obvious Pokémon". Those solve
  themselves. Prefer fewer, richer, multi-tile clues at the harder tiers.
- Use the `daily_attempts` data (times, mistakes, ratings) to calibrate: if
  win-rates and speeds are high and ratings skew "too easy", push more
  Category-4/5 grouped clues.

## Generation scope

- **Gen I daily:** draw only from Gen I (Pokédex 1–151).
- **Mixed daily:** draw from **all generations, Gen I–IX**. The Supabase
  `pokemon` table contains **every Pokémon from all 9 generations**, so any
  national-dex name resolves to a sprite — use the full dex for the mixed pool.

## Clue-word restriction rule (IMPORTANT — must match the live site)

The live site (`clueOverlapsPokemon` in `app.js`) rejects a clue that shares a
**4+ character substring** with any Pokémon on the board (either direction),
case/punctuation-insensitive.

**For authoring Daily puzzles we use a STRICTER rule:** a clue word must not
share **3 or more consecutive letters** with ANY Pokémon on the board (blue,
neutral, or assassin), in either direction. So:
- ❌ `RAT` for Raticate, `CHOP` for Machop, `CROW` for Murkrow, `FAIRY` for
  Clefairy (the clue is a fragment of the name).
- ❌ `PINK` when **Weepin**bell is on the board (`pin`), `GROUND` when
  H**oun**doom is on the board (`oun`), `COCOON` when Tenta**coo**l is present
  (`coo`), `GRASS` when La**pras** is present (`ras`).
- ✅ Use a synonym/alt handle instead: `ROSY` (not PINK), `DIRT` (not GROUND),
  `PUPA` (not COCOON), `PLANT`/`PITCHER` (not GRASS).

Always run this check against all 25 names before locking a clue.

## Use the sprites — niche, specific clues welcome

Clues are chosen with the **on-tile sprite** in mind, not just type/colour.
Sprite details unlock clues that separate look-alikes:
- `FIST` / `PUNCH` for Machop (its sprite punches toward the camera) — a way to
  clue it *without* the word "fight", which would also point at a Fighting
  assassin like Poliwrath.
- `PUPA` (Kakuna's cocoon), `SKULL` (Cubone's helmet), `SIX` (Exeggcute's six
  eggs), `TONGUE` (Lickitung), `GIFT` (Delibird's sack), `DINO` (Tyranitar),
  `PITCHER` (Victreebel/Weepinbell).

## Philosophy: the fact bank VERIFIES, human/AI creativity AUTHORS

**Do NOT generate clues by matching against a fixed list of pre-written clue
words.** That was tried (`daily_tools/build_daily.py`) and it fails in exactly
the way you'd predict: the fixed vocabulary "runs out" after a few days, so the
generator either repeats or falls back to whichever clue *type* happens to have
the most canned options (it produced a monotonous "name-the-animal" parade —
`SIMIAN`, `PINNIPED`, `JELLYFISH`). The space of real connections is effectively
unlimited; a fixed word list is not.

The right division of labour:
- **`pokemon_facts.json` is GROUND TRUTH, not a clue menu.** Its job is to let
  you (a) *verify* any clue's correctness — Rule 0: does this property hold for
  exactly these blues and for **no** neutral? — and (b) enforce the anti-rep +
  spread guardrails. It has the full national dex (gens 1-9): types, colour, egg
  groups, base stats, weight, evolution method, legendary/mythical, plus curated
  archetype/sprite hooks. Complete + accurate, so any factual claim can be checked.
- **The AUTHOR (a person, or the AI) invents the connections.** For each clue
  *type* (the 1-5 categories) think up a FRESH link for *these particular* 9 mons
  — a sprite gag, a pun, shared lore, a signature move, a trainer's team, a
  real-world trivia link, a visual detail — rather than pulling from a list.
  Variety comes from creativity within each type, not from a bigger list.
- **Then verify mechanically:** Rule 0 (against the facts), strict letter rule,
  coverage, mix table, and all five anti-rep rules. `build_daily.py`'s value is
  this checking + surfacing candidate diverse blues — not writing the clue words.

So: pick varied blues → **creatively** write clues that link them (many types,
no repeats vs recent days) → verify against the fact bank → fill neutrals.

## Blues-first generation (the current method)

The old "deal 25, then hunt for clues" approach wasted most of its effort
re-dealing. The current method is **blues-first**:

1. **Pick the 9 blues.** Randomly draw 9 Pokémon from the pool (Gen I, or all
   gens for mixed).
2. **Write the 5 clues for those 9.** Craft a clue set that (a) covers all 9,
   (b) hits the **target difficulty** for that weekday (mix table), (c) **maximises
   variety** — ≥3 different clue families, no disguised types, and (d) passes the
   **anti-repetition** rules (no repeated group/single for 14 days; no repeated
   *word* for 7 days). If the random 9 don't admit a good varied set, **re-roll
   the 9** (far cheaper than re-dealing 25).
3. **Check Rule 0 against the other blues.** Each clue's property must hold for
   *exactly* its listed blues — including not accidentally matching a
   non-targeted blue.
4. **Fill the 16 neutrals to avoid conflicts.** Pick neutrals that do NOT match
   any of the 5 clues (exclude any species sharing a clue's property). This is
   the easy part.
5. **Finish + verify:** strict letter rule (no 3+ shared letters with any of the
   25 names), full hint coverage (every blue covered by ≥1 easier hint),
   randomise clue order and tile positions.

(There is no assassin — the board is 9 blue + 16 neutral.)

## Worked test examples

Current batch: **`daily_puzzle_batch_v2.json`** — 4 board-first puzzles (2 Gen I,
2 mixed) generated by the re-deal method above, each solvable in exactly 5 clues,
all passing the strict letter rule, with `decoys` noted (inherent risk, not
planted) and `kind`/sprite rationale per clue.

## Clue-writing principles (learned from the exported player data)

Strong human clues in the export were single words of a few kinds — the register
to target:
- **Type:** Bird, Water, Poison, Ghost, Dragon, Psychic.
- **Colour:** Blue, Pink.
- **Shape/trait:** Round, Pointy, Legless.
- **Lore / pun / sprite:** Pearl→Shellder, Otter→Buizel, Ruff→(dog),
  King→Nido**king**, Fist→Machop's punching sprite.

Hard rules for our solo clues (helpers, never traps):
1. Every clue points only at blue tiles; before locking it, confirm no neutral
   and **especially not the assassin** plausibly matches.
2. Prefer the **narrowest** word that links the intended blues (e.g. "TURTLE"
   not "WATER" when non-turtle Water neutrals are about).
3. **Mix the clue kinds** across the 5 — don't lean on types alone; on a random
   board a type is usually shared by a neutral/assassin.
4. **Group generously** (a clue can cover 4+ blues) and **favour overlap** —
   reuse a blue across clues for depth — but **no two clues share the identical
   set** of blues.
5. Obey the **letter rule** (no 3+ consecutive letters of any board name).
6. Consider the **sprite** for niche clues.
7. Consider an **anti-clue** (`× 0`) to fence off a dangerous neutral.

## Status — mode is now BUILT (v1 live on `main`)

- `20_updates.sql` creates the `daily_puzzles` table (RLS on, no direct reads)
  and the key-hiding RPCs: `get_daily_puzzle` (board without colours),
  `daily_reveal` (one tile's colour), `daily_hint` (one extra clue on request),
  `daily_solution` (full board for the end reveal). It seeds **two puzzles for
  today** — a Gen I board and a mixed (Gen I–VIII sample) board — each with
  `cat` difficulty tags and 3 hint clues.
- Client: a "Daily puzzle" card on the landing page (Gen I / All gens), a solo
  play screen with the 5 clues (+ Lv difficulty badges, anti-clues shown as
  `× 0`), tap-to-reveal via RPC, hearts/mistakes, hint button (up to 3), a timer
  that starts on the first tap, and a shareable emoji-grid result.

### Editing / adding puzzles in Supabase (the owner's edit path)
`daily_puzzles` rows are plain jsonb — edit `clues`, `hints`, or `tiles`
directly in the Supabase table editor, or `insert` a new `(puzzle_date, pool)`
row. `get_daily_puzzle` serves the latest row with `puzzle_date <= today`, so to
schedule ahead just insert future-dated rows.

### Next
1. Feedback on the two seeded puzzles (difficulty/tone/clue mix)?
2. Generate a reviewable multi-day batch (proper Gen I–IX for the mixed pool).
3. Optional hardening: enforce "finished" server-side before `daily_solution`
   can be called (v1 trusts the client).
