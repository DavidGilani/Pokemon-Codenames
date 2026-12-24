#!/usr/bin/env python3
"""
The Evil Dozen: 12 bonus boards, separate from the dailies (Dec 2026).

They live in daily_puzzles with pool = 'evil' and stand-in dates 2020-01-01..12
(board number = day of month), which keeps them out of the nightly snapshot,
gap check and verifier. Re-running this rewrites evil_upserts.sql (git-ignored).
Every clue is cat 4-5, and every board spans 5 clue families with overlaps.

    python3 daily_tools/evil_boards.py          # verify + emit
    SHOW=1 python3 daily_tools/evil_boards.py   # also list the neutrals

Neutrals are listed by hand in NEUTRALS, because the "does this neutral fit?"
check was made against game data that isn't in this repo.
"""
import os, re, json, random, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS = json.load(open(f"{ROOT}/pokemon_facts.json"))

# (clues, hints): clue = (WORD, cat, family, [blues], explain); hint = blue: (WORD, explain)
BOARDS = [
# 1
([("DEFIANT",5,"ability",["Ogerpon","Purugly","Braviary"],"All three can have the Ability Defiant, which sharply raises their Attack whenever an opponent lowers one of their stats."),
  ("KAHILI",4,"trainer",["Mandibuzz","Braviary","Skarmory"],"All three have flown for Kahili, the golf-mad Flying-type member of Alola's Elite Four, across Sun and Moon and their Ultra versions."),
  ("SISTERHOOD",4,"gender",["Chansey","Ogerpon","Mandibuzz"],"There's no such thing as a male one: Chansey, Ogerpon and Mandibuzz are always female."),
  ("ACHILLES",5,"matchup",["Chansey","Purugly","Zeraora","Regigigas"],"Like Achilles and his heel, each has exactly one weakness: Ground for the pure Electric-type Zeraora, and Fighting for the three Normal-types."),
  ("UNFRIENDLY",5,"friendship",["Zeraora","Regigigas","Buzzwole"],"Friendship is a hidden stat, and most Pokémon start at 50 or 70 when you catch them. These three start at a frosty 0.")],
 {"Ogerpon":("CUDGEL","Ogerpon swings a vine-wrapped cudgel – its signature move is Ivy Cudgel."),
  "Purugly":("CORSET","Purugly squeezes its waist in with its two tails to make itself look bigger."),
  "Braviary":("EAGLE","Braviary is based on a bald eagle, and is known for fighting for its friends."),
  "Mandibuzz":("BONES","Mandibuzz is the Bone Vulture Pokémon – it decorates itself with bones."),
  "Skarmory":("STEEL","Skarmory is a Steel- and Flying-type whose metal wings grow back every year."),
  "Chansey":("NURSE","Chansey is the classic Pokémon Center nurse's assistant."),
  "Zeraora":("THUNDERCLAP","Zeraora is the Thunderclap Pokémon, a Mythical cat that crackles with electricity."),
  "Regigigas":("COLOSSUS","Regigigas is the Colossal Pokémon, said to have towed the continents with ropes."),
  "Buzzwole":("MOSQUITO","Buzzwole is an Ultra Beast that looks like an absurdly muscular mosquito.")}),
# 2
([("MOONSTONE",4,"evolution",["Nidoking","Nidoqueen","Wigglytuff"],"All three only appear when you use a Moon Stone: on Nidorino, Nidorina and Jigglypuff."),
  ("DRILL",4,"category",["Nidoking","Nidoqueen","Rhyperior"],"The Pokédex files all three under the same category: the Drill Pokémon."),
  ("BROTHERHOOD",4,"gender",["Nidoking","Hitmontop","Sawk","Fezandipiti"],"All four are always male – yes, even the glamorous Fezandipiti."),
  ("TECHNICIAN",5,"ability",["Hitmontop","Fezandipiti","Roserade"],"All three can have the Ability Technician, which makes their weaker moves (60 power or less) hit 50% harder."),
  ("MARSHAL",4,"trainer",["Sawk","Conkeldurr"],"Both fight for Marshal, the Fighting-type member of Unova's Elite Four.")],
 {"Nidoking":("PYLON","The Pokédex says one swing of Nidoking's tail can topple a metal transmission tower."),
  "Nidoqueen":("MATERNAL","Nidoqueen is at its strongest when it's defending its young."),
  "Wigglytuff":("CUDDLY","Wigglytuff's fur is so soft that once you cuddle one, it's hard to stop."),
  "Rhyperior":("PROTECTOR","Rhydon evolves into Rhyperior when it's traded holding a Protector."),
  "Hitmontop":("BREAKDANCE","Hitmontop fights like a breakdancer, spinning on its head as it kicks."),
  "Sawk":("KARATE","Sawk is the Karate Pokémon, and trains alone in the mountains."),
  "Fezandipiti":("PHEASANT","Fezandipiti is based on the pheasant from the Japanese folk tale of Momotaro."),
  "Roserade":("THORNS","Roserade is the Bouquet Pokémon, hiding poisonous whips in its flowers."),
  "Conkeldurr":("CEMENT","Conkeldurr is said to have taught people how to make concrete over 2,000 years ago.")}),
# 3
([("DRASNA",4,"trainer",["Noivern","Druddigon"],"Both are on the team of Drasna, the cheerful Dragon-type member of Kalos's Elite Four."),
  ("TELEPATHY",5,"ability",["Palkia","Dialga","Wobbuffet","Noivern"],"All four can have the Ability Telepathy, which lets them dodge their own allies' attacks."),
  ("HEAVIEST",5,"size",["Palkia","Dialga","Iron Hands","Cetitan"],"These are the four heaviest on the board: Cetitan at 700 kg, Dialga at 683 kg, Iron Hands at 380.7 kg and Palkia at 336 kg."),
  ("HEALTHIEST",5,"stat",["Iron Hands","Cetitan","Wobbuffet","Slaking"],"These have the four highest HP stats on the board: Wobbuffet with 190, Cetitan with 170, Iron Hands with 154 and Slaking with 150."),
  ("SQUARES",5,"dex",["Palkia","Slaking","Kommo-o"],"Their National Pokédex numbers are all square numbers: Slaking is #289 (17 × 17), Palkia is #484 (22 × 22) and Kommo-o is #784 (28 × 28).")],
 {"Noivern":("ULTRASOUND","Noivern blasts ultrasonic waves from its huge, speaker-like ears."),
  "Druddigon":("SQUATTER","Druddigon moves into nests dug by other Pokémon and treats them as its own."),
  "Palkia":("SPACE","Palkia is the Spatial Pokémon, said to be able to distort space itself."),
  "Dialga":("TEMPORAL","Dialga is the Temporal Pokémon, said to control the flow of time."),
  "Wobbuffet":("COUNTER","Wobbuffet never attacks first – it strikes back with Counter and Mirror Coat."),
  "Iron Hands":("CYBORG","Iron Hands looks like a robotic Hariyama, and is likened to a cyborg from a paranormal magazine."),
  "Cetitan":("WHALE","Cetitan is the Terra Whale Pokémon, a giant that walks on land."),
  "Slaking":("LAZY","Slaking is the Lazy Pokémon, and only moves when it runs out of grass to eat."),
  "Kommo-o":("SCALES","Kommo-o is the Scaly Pokémon, and rattles its scales to warn off weaker foes.")}),
# 4
([("CYNTHIA",4,"trainer",["Garchomp","Lucario","Milotic"],"All three belong to Cynthia, the Champion of Sinnoh – and Garchomp is the reason so many players lost to her."),
  ("TRADE",4,"evolution",["Machamp","Slowking","Milotic"],"All three can come from a trade: Machoke with nothing special, Slowpoke holding a King's Rock and Feebas holding a Prism Scale."),
  ("STEADFAST",5,"ability",["Machamp","Lucario","Lycanroc"],"All three can have the Ability Steadfast, which makes them faster every time they flinch."),
  ("ROYAL",4,"category",["Slowking","Pyroar"],"The Pokédex files both of them under the same category: the Royal Pokémon."),
  ("INCUBATION",5,"egg",["Garchomp","Zweilous","Finizen"],"Their families have the slowest-hatching eggs of any ordinary Pokémon, taking 40 egg cycles. Most Pokémon need about 20.")],
 {"Garchomp":("JET","Garchomp folds itself up and flies as fast as a jet fighter."),
  "Lucario":("AURA","Lucario is the Aura Pokémon, and senses the energy that all living things give off."),
  "Milotic":("BEAUTIFUL","Milotic is said to be the most beautiful Pokémon of all."),
  "Machamp":("ARMS","Machamp has four arms, and throws punches faster than anyone can follow."),
  "Slowking":("GENIUS","The Shellder biting Slowking's head makes it brilliant – until it lets go."),
  "Lycanroc":("WOLF","Lycanroc is the Wolf Pokémon, with different forms for day, night and dusk."),
  "Pyroar":("MANE","Pyroar's fiery mane shows whether it's male or female."),
  "Zweilous":("SQUABBLE","Zweilous's two heads can't stand each other, and fight over food."),
  "Finizen":("DOLPHIN","Finizen is the Dolphin Pokémon, and plays with a ring of water.")}),
# 5
([("TRACE",5,"ability",["Porygon","Kirlia"],"Both can have the Ability Trace, which copies an opponent's Ability."),
  ("SHARPEN",4,"move",["Porygon","Carbink"],"Both can learn Sharpen as they level up. It makes the user's edges jagged to raise its Attack – perfect for a low-polygon duck and a living jewel."),
  ("EMOTION",4,"category",["Mesprit","Kirlia","Indeedee"],"The Pokédex files all three under the same category: the Emotion Pokémon."),
  ("FEATHERWEIGHT",5,"size",["Mesprit","Rotom","Cosmog"],"These are the three lightest on the board: Cosmog weighs just 0.1 kg, while Mesprit and Rotom are 0.3 kg each."),
  ("DEFENCE",5,"stat",["Toxapex","Steelix","Carbink"],"These have the three highest Defence stats on the board: Steelix with 200, Toxapex with 152 and Carbink with 150.")],
 {"Porygon":("VIRTUAL","Porygon is the Virtual Pokémon, made entirely of programming code."),
  "Kirlia":("BALLET","Kirlia spins and dances like a ballerina when its Trainer is happy."),
  "Mesprit":("LAKE","Mesprit sleeps at the bottom of Lake Verity in Sinnoh."),
  "Indeedee":("BUTLER","Indeedee serves its Trainer like a butler or a maid."),
  "Rotom":("GADGETS","Rotom slips inside household gadgets like fridges and washing machines to control them."),
  "Cosmog":("GAS","Cosmog's body is so gassy and light that the wind can blow it away."),
  "Toxapex":("STARFISH","Toxapex is based on a crown-of-thorns starfish, and hides in a dome made from its own legs."),
  "Steelix":("GIRDERS","Steelix is an iron snake that looks like a chain of steel blocks."),
  "Carbink":("DIAMONDS","Carbink is the Jewel Pokémon, and Diancie is a rare, sudden mutation of it.")}),
# 6
([("OBLIVIOUS",5,"ability",["Sealeo","Jynx","Mamoswine","Barboach"],"All four can have the Ability Oblivious, which stops them being infatuated or taunted."),
  ("LORELEI",4,"trainer",["Jynx","Cloyster"],"Both are on the team of Lorelei, the Ice-type member of Kanto's Elite Four."),
  ("SNORE",4,"move",["Sealeo","Grumpig","Barboach"],"All three learn Snore as they level up – an attack that only works while the user is fast asleep."),
  ("MANIPULATE",4,"category",["Grumpig","Gothorita"],"The Pokédex files both of them under the same category: the Manipulate Pokémon."),
  ("PRIMEVAL",4,"evolution",["Mamoswine","Yanmega","Tangrowth"],"Primeval means ancient: these three only appear once Piloswine, Yanma or Tangela learns the move Ancient Power.")],
 {"Sealeo":("JUGGLER","Sealeo loves balancing and rolling things on the end of its nose."),
  "Jynx":("DANCER","Jynx's walk looks like a dance, and people who see it can't help joining in."),
  "Mamoswine":("TUSKS","Mamoswine is the Twin Tusk Pokémon, with a huge pair made of ice."),
  "Barboach":("SLIME","Barboach is covered in slime, so it slips straight out of an enemy's grip."),
  "Cloyster":("PEARL","Cloyster's shell is harder than diamond, and holds what looks like a black pearl."),
  "Grumpig":("SNOUT","Grumpig is a dancing pig that boosts its powers with black pearls."),
  "Gothorita":("STARLIGHT","Gothorita's psychic power is strongest on starry nights."),
  "Yanmega":("DRAGONFLY","Yanmega is the Ogre Darner Pokémon – a darner is a kind of large dragonfly."),
  "Tangrowth":("TENDRILS","Tangrowth is the Vine Pokémon, and can lose its vine arms without any harm.")}),
# 7
([("METRONOME",4,"move",["Mew","Togepi"],"Both learn Metronome as they level up. The user waggles a finger, and almost any move in the game could come out."),
  ("FINALE",5,"dex",["Arceus","Enamorus","Celebi","Mew"],"Each is the very last National Pokédex entry of its generation: Mew is #151, Celebi #251, Arceus #493 and Enamorus #905."),
  ("EQUALITY",5,"stat",["Arceus","Celebi","Mew","Spinda"],"All six of their base stats are exactly the same: 60 across the board for Spinda, 100 for Mew and Celebi, and 120 for Arceus."),
  ("VULNERABLE",5,"matchup",["Celebi","Terrakion","Snover"],"Few Pokémon have more weaknesses than these: Celebi (Grass/Psychic), Terrakion (Rock/Fighting) and Snover (Grass/Ice) are each weak to seven different types."),
  ("CONTRARY",5,"ability",["Enamorus","Spinda","Servine"],"All three can have the Ability Contrary, which flips stat changes upside down, so a drop becomes a boost.")],
 {"Mew":("ANCESTOR","Mew is said to carry the DNA of every Pokémon, making it the possible ancestor of them all."),
  "Togepi":("EGGSHELL","Togepi's shell is said to be packed with happiness."),
  "Arceus":("CREATOR","Arceus is said to have created the whole Pokémon universe."),
  "Enamorus":("SPRINGTIME","When Enamorus arrives from across the sea, winter in Hisui comes to an end."),
  "Celebi":("PAST","Celebi is the Time Travel Pokémon, wandering between past and future."),
  "Spinda":("DIZZY","Spinda staggers about as if it's dizzy, and no two have the same spots."),
  "Terrakion":("MUSKETEER","Terrakion is based on Porthos from The Three Musketeers."),
  "Snover":("FROST","Snover is the Frost Tree Pokémon, and likes to visit people in snowy places."),
  "Servine":("GARDEN","Servine keeps itself spotless, because its leaves can't photosynthesise when they're dirty.")}),
# 8
([("SPOTLIGHT",4,"move",["Clefable","Lanturn","Starmie"],"All three could learn Spotlight in Alola – a move that shines a light on one Pokémon so that everybody attacks it."),
  ("UNAWARE",5,"ability",["Pyukumuku","Clodsire","Clefable"],"All three can have the Ability Unaware, which ignores any stat boosts an opponent has built up."),
  ("SLOWEST",5,"stat",["Pyukumuku","Bonsly","Gossifleur"],"These have the three lowest Speed stats on the board: 5 for Pyukumuku, and 10 each for Bonsly and Gossifleur."),
  ("LIGHT",4,"category",["Lanturn","Ampharos"],"The Pokédex files both of them under the same category: the Light Pokémon."),
  ("RIKA",4,"trainer",["Clodsire","Dugtrio"],"Both are on the team of Rika, the Ground-type member of Paldea's Elite Four.")],
 {"Clefable":("SHY","Clefable is so shy that very few people ever see one."),
  "Lanturn":("ANGLER","Lanturn is based on a deep-sea anglerfish."),
  "Starmie":("RADIO","Starmie's core glows in seven colours, and is said to send radio signals into space."),
  "Pyukumuku":("INNARDS","Pyukumuku fights by shooting out its own innards, which end in a fist-like shape."),
  "Clodsire":("SPINES","Clodsire is the Spiny Fish Pokémon, and jabs back with thick poisonous spines when it's attacked."),
  "Bonsly":("CRYBABY","Bonsly looks like it's always crying, but it's just getting rid of extra water."),
  "Gossifleur":("BREEZE","Gossifleur spins through the wind, singing a joyful song."),
  "Ampharos":("BEACON","Ampharos's tail shines so brightly that people once used it to send signals."),
  "Dugtrio":("BURROW","Dugtrio is a team of three moles that dig up to 60 miles underground.")}),
# 9
([("GRUDGE",4,"move",["Mismagius","Cofagrigus"],"Both can learn Grudge as they level up. If the user faints, the move that finished it off loses all of its uses."),
  ("CENTURIES",5,"dex",["Bibarel","Kleavor","Gholdengo"],"Their National Pokédex numbers are round hundreds: Bibarel is #400, Kleavor #900 and Gholdengo #1000."),
  ("MOODY",5,"ability",["Bibarel","Remoraid","Scovillain"],"All three can have the Ability Moody, which sharply raises one random stat and lowers another every turn."),
  ("DUSK",4,"evolution",["Mismagius","Chandelure"],"Both only appear when you use a Dusk Stone: on Misdreavus and Lampent."),
  ("SHAUNTAL",4,"trainer",["Cofagrigus","Chandelure","Golurk"],"All three haunt the team of Shauntal, the novelist and Ghost-type member of Unova's Elite Four.")],
 {"Mismagius":("WITCH","Mismagius looks like a witch in a pointed hat, and chants incantations."),
  "Cofagrigus":("TOMB","Cofagrigus is a living sarcophagus that swallows grave robbers."),
  "Bibarel":("DAM","Bibarel is the Beaver Pokémon, and dams up rivers to build its home."),
  "Kleavor":("AXES","Kleavor is the Axe Pokémon, cutting down trees with its stone blades."),
  "Gholdengo":("COINS","Gholdengo's body is made of 1,000 gold coins."),
  "Remoraid":("PISTOL","Remoraid shoots down prey with jets of water – and its first designs looked just like a gun."),
  "Scovillain":("PEPPERS","Scovillain is the Spicy Pepper Pokémon, named after the Scoville scale that measures heat."),
  "Chandelure":("FLAMES","Chandelure's flames burn up spirits rather than bodies."),
  "Golurk":("ROBOT","Golurk is the Automaton Pokémon, a giant guardian built by an ancient people.")}),
# 10
([("TRIPLETS",5,"dex",["Corsola","Darmanitan"],"Their National Pokédex numbers are the same digit three times: Corsola is #222 and Darmanitan is #555."),
  ("REGENERATOR",5,"ability",["Alomomola","Corsola","Ho-Oh"],"All three can have the Ability Regenerator, which heals a third of their HP whenever they switch out."),
  ("PALINDROME",4,"name",["Girafarig","Alomomola","Ho-Oh"],"Their names read the same backwards as forwards."),
  ("LUCIAN",4,"trainer",["Girafarig","Medicham","Mr. Mime"],"All three are on the team of Lucian, the book-loving Psychic-type member of Sinnoh's Elite Four."),
  ("ACUPRESSURE",4,"move",["Medicham","Qwilfish","Skorupi"],"All three can learn Acupressure as they level up. It presses the body's stress points to sharply raise one random stat – and it helps if you're covered in needles.")],
 {"Corsola":("REEF","Corsola is the Coral Pokémon, and large groups of them make a home for smaller Pokémon."),
  "Darmanitan":("ZEN","When it's hurt, Darmanitan can harden into a stone-like shape and meditate."),
  "Alomomola":("LIFEGUARD","Alomomola heals injured Pokémon and helps them back to shore."),
  "Ho-Oh":("RAINBOW","Ho-Oh is the Rainbow Pokémon, with feathers that glow in seven colours."),
  "Girafarig":("TAIL","Girafarig's tail has its own head, with its own small brain."),
  "Medicham":("YOGA","Medicham unlocked its sixth sense through meditation and yoga."),
  "Mr. Mime":("INVISIBLE","Mr. Mime acts out walls so well that they become real."),
  "Qwilfish":("BALLOON","Qwilfish is the Balloon Pokémon, and gulps down water to puff itself up."),
  "Skorupi":("STINGER","Skorupi is the Scorpion Pokémon, and holds on to its prey until the poison works.")}),
# 11
([("PICKPOCKET",5,"ability",["Morgrem","Weavile","Shiftry"],"All three can have the Ability Pickpocket, which steals the item of anyone who touches them."),
  ("DEVIOUS",4,"category",["Morgrem","Purrloin"],"The Pokédex files both of them under the same category: the Devious Pokémon."),
  ("RAZOR",4,"evolution",["Gliscor","Weavile"],"Each evolves at night while holding something razor-sharp: a Razor Fang for Gligar and a Razor Claw for Sneasel."),
  ("BERTHA",4,"trainer",["Gliscor","Golem","Hippowdon"],"All three have fought for Bertha, the Ground-type member of Sinnoh's Elite Four."),
  ("STEAMROLLER",4,"move",["Golem","Guzzlord","Scolipede"],"All three learn Steamroller as they level up – the user rolls over its target and flattens it.")],
 {"Morgrem":("GROVEL","Morgrem kneels and pretends to beg for forgiveness, then stabs with its spear-like hair."),
  "Weavile":("PACK","Weavile hunts in packs, with a leader calling the shots."),
  "Shiftry":("TENGU","Shiftry is based on the tengu, a long-nosed goblin that raises the wind with leaf fans."),
  "Purrloin":("BURGLAR","Purrloin steals things from people just for fun – to purloin is to steal."),
  "Gliscor":("VAMPIRE","Gliscor glides in silently at night and drains its prey's blood."),
  "Golem":("BOULDER","Golem rolls down mountains like a huge boulder."),
  "Hippowdon":("SANDSTORM","Hippowdon blasts sand from the holes in its body to whip up huge twisters."),
  "Guzzlord":("GLUTTON","Guzzlord is an Ultra Beast that eats everything in sight, even buildings."),
  "Scolipede":("MYRIAPOD","Scolipede is based on a giant centipede, and centipedes and millipedes are myriapods.")}),
# 12
([("ARMOUR",4,"category",["Tyranitar","Donphan"],"The Pokédex files both of them under the same category: the Armour Pokémon."),
  ("UNNERVE",5,"ability",["Tyranitar","Arbok","Masquerain"],"All three can have the Ability Unnerve, which makes opponents too nervous to eat their Berries."),
  ("AGATHA",4,"trainer",["Gengar","Arbok","Golbat"],"All three are on the team of Agatha, the elderly member of Kanto's Elite Four who has never forgiven Professor Oak."),
  ("NIGHTMARE",4,"move",["Hypno","Gengar","Darkrai"],"All three have learned Nightmare as they level up – a move that saps a quarter of a sleeping target's HP every turn."),
  ("BAKU",5,"folklore",["Hypno","Musharna"],"Their families are both based on the baku, a tapir-like creature from Japanese folklore that eats dreams.")],
 {"Tyranitar":("GODZILLA","Tyranitar looks a lot like Godzilla, and can bring down whole mountains."),
  "Donphan":("WHEEL","Donphan curls up and rolls at its enemies like a runaway tyre."),
  "Arbok":("COBRA","Arbok is the Cobra Pokémon, with a frightening face on its hood."),
  "Masquerain":("EYESPOTS","Masquerain scares off enemies with the big eye patterns on its antennae."),
  "Gengar":("SILHOUETTE","Gengar pretends to be your shadow, then laughs at your fright."),
  "Golbat":("FANGS","Golbat drinks so much blood through its fangs that it sometimes gets too heavy to fly."),
  "Hypno":("PENDULUM","Hypno swings a pendulum to put people to sleep."),
  "Darkrai":("INSOMNIA","Darkrai fills everyone's sleep with terrible dreams, just by being nearby."),
  "Musharna":("MIST","Musharna's dream mist changes colour with the dream it has eaten.")}),
]
NEUTRALS = json.load(open(f"{ROOT}/daily_tools/evil_neutrals.json")) if os.path.exists(f"{ROOT}/daily_tools/evil_neutrals.json") else {}

def norm(s): return re.sub(r"[^a-z]", "", s.lower())
def shares3(a, b):
    a, b = norm(a), norm(b)
    return next((a[i:i+3] for i in range(len(a)-2) if a[i:i+3] in b), None)
def rng(*k): return random.Random(int(hashlib.md5(repr(k).encode()).hexdigest()[:8], 16))

def check():
    errs, seen_w, seen_b = [], {}, {}
    for i, (clues, hints) in enumerate(BOARDS, 1):
        e = lambda m: errs.append(f"#{i}: {m}")
        blues = list(dict.fromkeys(b for c in clues for b in c[3]))
        neu = NEUTRALS.get(str(i), [])
        names = blues + neu
        if len(blues) != 9: e(f"{len(blues)} blues")
        if len(neu) != 16 or len(set(names)) != 25: e(f"{len(neu)} neutrals / {len(set(names))} unique tiles")
        if set(hints) != set(blues): e(f"hint mismatch {set(hints) ^ set(blues)}")
        for n in names:
            if n not in FACTS: e(f"unknown {n}")
        words = [c[0] for c in clues] + [h[0] for h in hints.values()]
        if len(set(words)) != len(words): e("repeated word")
        for w in words:
            for n in names:
                if shares3(w, n): e(f"LETTER {w}~{n} ({shares3(w, n)})")
        if any(c[1] < 4 for c in clues) or len(clues) != 5: e("needs five cat 4-5 clues")
        if len({c[2] for c in clues}) != 5: e("clue families repeat")
        if sum(len(c[3]) for c in clues) < 13 or min(len(c[3]) for c in clues) < 2: e("not enough overlap")
        S = [set(c[3]) for c in clues]
        if any(a <= b for x, a in enumerate(S) for y, b in enumerate(S) if x != y): e("nested clue")
        for c in clues:
            if c[0] in seen_w: e(f"clue {c[0]} already on #{seen_w[c[0]]}")
            seen_w[c[0]] = i
            if "—" in c[4]: e("em dash")
        for n in blues:
            if n in seen_b: e(f"blue {n} already on #{seen_b[n]}")
            seen_b[n] = i
    return errs

def built():
    """Boards as stored in the DB: [(date, clues, hints, tiles)]."""
    rows = []
    for i, (clues, hints) in enumerate(BOARDS, 1):
        blues = list(dict.fromkeys(b for c in clues for b in c[3]))
        names = blues + NEUTRALS[str(i)]
        perm = list(range(25)); rng("p", i).shuffle(perm)
        pos = {n: perm[k] for k, n in enumerate(names)}
        tiles = sorted(({"name": n, "colour": "blue" if n in blues else "neutral", "position": pos[n]} for n in names), key=lambda t: t["position"])
        co = [{"word": w, "number": len(m), "cat": c, "t": sorted(pos[x] for x in m), "explain": ex} for w, c, _f, m, ex in clues]
        ho = [{"word": w, "number": 1, "cat": 3, "t": [pos[n]], "explain": ex} for n, (w, ex) in hints.items()]
        rng("c", i).shuffle(co); rng("h", i).shuffle(ho)
        rows.append((f"2020-01-{i:02d}", co, ho, tiles))
    return rows

def emit(only=None):
    """Compact upsert: clue = word|cat|positions|why, hint = word|position|why, tiles = names in board order."""
    q = lambda s: "'" + s.replace("'", "''") + "'"
    out = []
    for d, co, ho, ti in built():
        if only and int(d[-2:]) not in only: continue
        c = "\n".join(f"{x['word']}|{x['cat']}|{','.join(map(str, x['t']))}|{x['explain']}" for x in co)
        h = "\n".join(f"{x['word']}|{x['t'][0]}|{x['explain']}" for x in ho)
        out.append(f"(date '{d}',\n{q(c)},\n{q(h)},\n{q(','.join(x['name'] for x in ti))})")
    return ("""with src(d, c, h, t) as (values
""" + ",\n".join(out) + """),
cl as (select d, jsonb_agg(jsonb_build_object('word', split_part(l,'|',1), 'cat', split_part(l,'|',2)::int,
    't', to_jsonb(string_to_array(split_part(l,'|',3),',')::int[]), 'number', cardinality(string_to_array(split_part(l,'|',3),',')),
    'explain', split_part(l,'|',4)) order by o) j from src, regexp_split_to_table(c, E'\\n') with ordinality x(l,o) group by d),
hi as (select d, jsonb_agg(jsonb_build_object('word', split_part(l,'|',1), 'number', 1, 'cat', 3,
    't', jsonb_build_array(split_part(l,'|',2)::int), 'explain', split_part(l,'|',3)) order by o) j
    from src, regexp_split_to_table(h, E'\\n') with ordinality x(l,o) group by d),
ti as (select src.d, jsonb_agg(jsonb_build_object('name', n, 'position', o-1, 'colour',
    case when exists (select 1 from cl, jsonb_array_elements(cl.j) e where cl.d = src.d and e->'t' @> to_jsonb((o-1)::int)) then 'blue' else 'neutral' end) order by o) j
    from src, regexp_split_to_table(t, ',') with ordinality x(n,o) group by src.d)
insert into public.daily_puzzles (puzzle_date, pool, clues, hints, tiles)
select d, 'evil', cl.j, hi.j, ti.j from cl join hi using (d) join ti using (d)
on conflict (puzzle_date, pool) do update set clues = excluded.clues, hints = excluded.hints, tiles = excluded.tiles;
""")

if __name__ == "__main__":
    errs = check()
    for x in errs: print("  x", x)
    if os.environ.get("SHOW"):
        for k, v in NEUTRALS.items(): print(k, ", ".join(v))
    if not errs:
        open(f"{ROOT}/daily_tools/evil_upserts.sql", "w").write(emit())
        print(f"ALL VALID - {len(BOARDS)} boards, wrote daily_tools/evil_upserts.sql")
