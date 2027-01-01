# Daily boards (loaded by schedule_v2.py).
# Tier fixed by weekday: Mon Easy / Tue Medium / Wed Challenging / Thu Hard /
# Fri Hard / Sat Brutal / Sun Evil. Brutal/Evil pass the overlap gate
# (clue numbers sum >= 11, <= 1 single-tile clue).
#
# Boards dated before 2026-10-25 were removed (nightly 2026-11-14/15): long since
# live in Supabase and outside the rolling anti-repetition window, so they were
# stale dead code the verifier mistook for new boards once live_boards.json
# was trimmed to [today-21, today+40].

# ===== 10-31 Sat : BRUTAL (Halloween holiday board, holiday_boards.md) =====
board("2026-10-31","gen1","Brutal",[
  ("POISON",1,"type:poison",["Gengar","Zubat","Weezing","Arbok"],"Gengar, Zubat, Weezing and Arbok are every Poison-type Pokemon on this board -- a fittingly toxic, unsettling crew for Halloween night."),
  ("MYTH",5,"myth:legend",["Gengar","Drowzee","Jynx","Cubone","Marowak"],"Each carries a specific folklore or legend: Gengar's own name means 'doppelganger', a shadow-double said to bring death; Drowzee is based on the baku, a Japanese dream-eating spirit; Jynx blends an opera diva with the Yuki-onna snow spirit; and Cubone and Marowak both trace back to Lavender Town's grieving ghost-mother legend from the original games."),
  ("DECEPTION",4,"lore:mimicry",["Mr. Mime","Arbok"],"Both survive by faking something they're not -- Mr. Mime (the Barrier Pokemon) mimes invisible walls into being, while Arbok's hood bears a menacing false-face pattern that bluffs predators into backing off."),
  ("HUMAN-LIKE",5,"egg:humanlike",["Drowzee","Jynx","Mr. Mime"],"Drowzee, Jynx and Mr. Mime all belong to the Human-Like Egg Group -- the games' own classification for Pokemon built on a human or human-like silhouette."),
], exclude=["Haunter","Gastly","Golbat","Koffing","Ekans","Hypno","Abra","Kadabra","Alakazam","Machop","Machoke","Machamp","Hitmonlee","Hitmonchan","Electabuzz","Magmar","Ditto","Voltorb","Electrode","Arcanine","Clefable","Clefairy","Dragonair","Golduck","Golem","Grimer","Gyarados","Lapras","Magikarp","Meowth","Moltres","Ninetales","Paras","Parasect","Vulpix","Zapdos"])
board("2026-10-31","mixed","Brutal",[  # QA 2026-10-09: reworked around a DECORATION clue (Pumpkaboo, Zubat, Chandelure, Ariados)
  ("GHOST",1,"type:ghost",["Banette","Pumpkaboo","Chandelure","Froslass","Mimikyu"],"Happy Halloween! Banette (a cursed doll), Pumpkaboo (a haunted pumpkin), Chandelure (a spirit-eating chandelier), Froslass (a snow-ghost) and Mimikyu (a lonely ghost in a Pikachu costume) are all Ghost-types."),
  ("DECORATION",4,"lore:decoration",["Pumpkaboo","Zubat","Chandelure","Ariados"],"Happy Halloween! Classic party decorations: Pumpkaboo is a carved pumpkin, Zubat a hanging bat, Chandelure a spooky candelabra and Ariados a spider spinning cobwebs."),
  ("OMEN",4,"lore:omen",["Absol","Murkrow"],"Both are explicitly tied to bad luck in their Pokedex lore: Absol is the 'Disaster Pokemon', wrongly blamed for the earthquakes and storms it merely senses coming, while Murkrow's crow-like look and cunning nature have long made trainers see it as a bird of ill omen."),
  ("INSOMNIA",5,"ability:insomnia",["Banette","Murkrow","Ariados"],"Banette, Murkrow and Ariados all share the Ability Insomnia, which stops them from ever falling asleep -- fitting, since Banette is too busy plotting revenge, Murkrow too mischievous, and Ariados too busy guarding its web."),
], exclude=["Yamask","Runerigus","Shuppet","Snorunt","Glalie","Phantump","Spinarak","Honchkrow","Capsakid","Delibird","Drowzee","Gourgeist","Hoothoot","Hypno","Noctowl","Pumpkaboo","Scovillain","Spidops","Tarountula","Terapagos","Venusaur","Charizard","Blastoise","Beedrill","Pidgeot","Alakazam","Slowbro","Gengar","Kangaskhan","Pinsir","Gyarados","Aerodactyl","Mewtwo","Ampharos","Steelix","Scizor","Heracross","Houndoom","Tyranitar","Sceptile","Blaziken","Swampert","Gardevoir","Sableye","Mawile","Aggron","Medicham","Manectric","Sharpedo","Camerupt","Altaria","Salamence","Metagross","Latias","Latios","Rayquaza","Lopunny","Gallade","Audino","Diancie","Garchomp","Lucario","Abomasnow"])

# ===== 4-week gap fill (nightly 2026-09-30): 10-22 .. 10-28 =====
def ex(*tags, extra=()):
    """Neutral-exclusion list: every species whose fact-bank record matches any tag (kind:value)."""
    out = set(extra)
    for nm, r in FACTS.items():
        for t in tags:
            k, _, v = t.partition(":")
            if (k == "arch" and v in r["arch"]) or (k == "sprite" and v in r["sprite"]) or \
               (k == "ability" and v in r["abilities"]) or (k == "role" and v in r.get("role", [])) or \
               (k == "type" and v in r["types"]) or (k == "trainer" and any(x.startswith(v) for x in r["trainer"])):
                out.add(nm)
    return sorted(out)

# ===== 10-22 Thu : HARD (gen1; mixed board already live) =====

# ===== 10-23 Fri : HARD =====

# ===== 10-26 Mon : EASY =====
board("2026-10-26","gen1","Easy",[
  ("WATER",1,"type:water",["Squirtle","Seaking","Kingler","Vaporeon"],"Squirtle, Seaking, Kingler and Vaporeon are all Water-type Pokémon."),
  ("GROUND",1,"type:ground",["Sandshrew","Rhydon"],"Sandshrew and Rhydon are both Ground-type Pokémon."),
  ("STEEL",1,"type:steel",["Magnemite"],"Magnemite is a Steel-type Pokémon (Electric/Steel)."),
  ("MOUSE",3,"arch:mouse",["Raichu"],"Raichu is an electric mouse -- the evolved form of Pikachu."),
  ("MANTIS",3,"arch:mantis",["Scyther"],"Scyther is a praying mantis, with a pair of razor-sharp scythes for arms."),
], exclude=ex("arch:mouse","arch:mantis","arch:rat","arch:rodent"))

# ===== 10-27 Tue : MEDIUM =====
board("2026-10-27","gen1","Medium",[
  ("FIGHTING",1,"type:fighting",["Mankey","Machoke","Hitmonlee"],"Mankey, Machoke and Hitmonlee are all Fighting-type Pokémon."),
  ("PSYCHIC",1,"type:psychic",["Kadabra","Slowpoke","Starmie"],"Kadabra, Slowpoke and Starmie are all Psychic-type Pokémon (Slowpoke and Starmie pair it with Water)."),
  ("BULL",3,"arch:bull",["Tauros"],"Tauros is a bull -- it lowers its horned head and charges, lashing itself with its three tails."),
  ("PLATYPUS",4,"arch:platypus",["Golduck"],"Golduck is partly modelled on the platypus (with a dash of the Japanese water-spirit kappa) -- webbed limbs and a duck-bill face."),
  ("CAT",3,"arch:cat",["Persian"],"Persian is a cat -- a sleek, Siamese-style feline with a jewel on its forehead."),
], exclude=ex("arch:bull","arch:bovine","arch:platypus","arch:cat","arch:feline",extra=["Psyduck","Kingler","Miltank","Meowth"]))

# ===== 10-28 Wed : CHALLENGING =====
board("2026-10-28","gen1","Challenging",[
  ("FIRE",1,"type:fire",["Vulpix","Ponyta","Moltres"],"Vulpix, Ponyta and Moltres are all Fire-type Pokémon."),
  ("HEADS",2,"sprite:many-heads",["Dugtrio","Dodrio","Exeggutor"],"Dugtrio, Dodrio and Exeggutor are each a cluster of several heads -- count them on the sprites."),
  ("ARMADILLO",4,"arch:armadillo",["Sandslash"],"Sandslash is armadillo- and pangolin-like -- it rolls into a spiny ball of armour when threatened."),
  ("SNAKE",3,"arch:snake",["Ekans"],"Ekans is a snake -- its name is 'snake' spelled backwards."),
  ("FROG",3,"arch:frog",["Poliwhirl"],"Poliwhirl is a tadpole-turned-frog -- the swirl on its belly is its coiled intestines showing through its skin."),
], exclude=ex("sprite:three-heads","sprite:two-heads","arch:armadillo","arch:pangolin","arch:snake","arch:serpent","arch:tadpole","arch:frog",extra=["Doduo","Magneton","Weezing","Diglett","Sandshrew"]))

# ===== MIXED (all-gens) boards 10-23 .. 10-28 =====
# ===== 10-23 Fri : HARD =====

# ===== 10-26 Mon : EASY =====
board("2026-10-26","mixed","Easy",[
  ("WATER",1,"type:water",["Froakie","Buizel","Popplio"],"Froakie, Buizel and Popplio are all Water-type Pokémon."),
  ("GROUND",1,"type:ground",["Trapinch","Drilbur"],"Trapinch and Drilbur are both Ground-type Pokémon."),
  ("STEEL",1,"type:steel",["Bronzor"],"Bronzor is a Steel-type Pokémon (Steel/Psychic)."),
  ("BEAR",3,"arch:bear",["Cubchoo","Teddiursa"],"Cubchoo and Teddiursa are both bear cubs -- Cubchoo a snotty polar-bear cub, Teddiursa a honey-loving teddy bear."),
  ("SHEEP",3,"arch:sheep",["Wooloo"],"Wooloo is a sheep -- a round bundle of wool that bounces about the Galar fields."),
], exclude=ex("arch:bear","arch:sheep",extra=["Ursaring","Beartic","Stufful","Bewear","Snorlax","Munchlax","Kubfu","Mareep","Flaaffy","Ampharos","Dubwool","Gogoat"]))

# ===== 10-27 Tue : MEDIUM =====
board("2026-10-27","mixed","Medium",[
  ("FIGHTING",1,"type:fighting",["Timburr","Pancham"],"Timburr and Pancham are both Fighting-type Pokémon."),
  ("PSYCHIC",1,"type:psychic",["Munna","Elgyem","Solosis"],"Munna, Elgyem and Solosis are all Psychic-type Pokémon."),
  ("MONKEY",3,"arch:monkey",["Aipom","Pansage"],"Aipom and Pansage are both monkeys -- Aipom a long-tailed monkey that grabs things with its hand-shaped tail, Pansage a leafy-crowned grass monkey."),
  ("ARACHNID",4,"arch:arachnid",["Joltik","Dewpider"],"Joltik and Dewpider are both arachnids -- eight-legged spider relatives (Joltik a tiny electric tick-spider, Dewpider a water spider in an air bubble)."),
], exclude=ex("arch:monkey","arch:primate","arch:arachnid","arch:spider"))

# ===== 10-28 Wed : CHALLENGING =====
board("2026-10-28","mixed","Challenging",[
  ("FIRE",1,"type:fire",["Litwick","Scorbunny"],"Litwick and Scorbunny are both Fire-type Pokémon."),
  ("UDDER",2,"sprite:udder",["Miltank"],"Look closely at the sprite -- Miltank, the Milk Cow Pokémon, has a pink udder."),
  ("DEER",3,"arch:deer",["Stantler","Sawsbuck"],"Stantler and Sawsbuck are both deer -- Stantler a stag whose twisting antlers warp the space around it, Sawsbuck a seasonal deer with a tree growing from its antlers."),
  ("HOOT",3,"arch:owl",["Hoothoot","Dartrix"],"Hoothoot and Dartrix are both owls -- Hoothoot a wide-eyed owl that keeps time, Dartrix a dapper archer-owl."),
  ("CHIROPTERAN",4,"arch:chiropteran",["Noivern","Crobat"],"Noivern and Crobat are chiropterans -- bats, the only mammals capable of true flight (Noivern a dragon-bat, Crobat a four-winged one)."),
], exclude=ex("arch:deer","arch:owl","arch:chiropteran","arch:bat","sprite:udder",extra=["Tauros","Bouffalant","Wooloo","Noibat","Zubat","Golbat","Woobat","Swoobat","Deerling","Wyrdeer","Xerneas"]))

# ===== 4-week gap fill (nightly 2026-10-01): 10-29 Thu HARD + 11-05 Thu HARD (Bonfire Night) =====
board("2026-10-29","gen1","Hard",[
  ("ARTHROPOD",4,"arch:arthropod",["Kabuto","Parasect","Venonat"],"Kabuto, Parasect and Venonat are all arthropods -- Kabuto a horseshoe-crab/trilobite fossil, Parasect a crab-like bug carrying a fungus, Venonat a fuzzy moth-and-fly bug."),
  ("MOON",4,"lore:moon",["Clefairy"],"Clefairy is the Moon Pokémon -- it evolves with a Moon Stone, is found on Mt. Moon, and its Pokédex entries say it dances in the light of a full moon."),
  ("AVIAN",3,"arch:bird",["Pidgey","Doduo"],"Pidgey and Doduo are both birds -- Pidgey a plain pigeon-sparrow, Doduo a two-headed ostrich-like runner."),
  ("HORN",2,"sprite:horn",["Nidorino","Dewgong","Rapidash"],"Nidorino has a sharp horn on its head, Dewgong a horn on its forehead, and Rapidash a single unicorn-like horn."),
], exclude=ex("arch:arthropod","arch:insect","arch:crab","arch:bird","arch:ratite","arch:trilobite","arch:fairy","sprite:horn","sprite:head-horn","sprite:nose-horn","sprite:horns",
              extra=["Clefable","Jigglypuff","Wigglytuff","Ponyta","Nidoking","Nidoqueen","Nidorina","Rhydon","Rhyhorn","Seaking","Goldeen","Pinsir","Tauros","Kangaskhan","Scyther","Butterfree",
                     "Fearow","Spearow","Pidgeotto","Pidgeot","Dodrio","Farfetch'd","Articuno","Zapdos","Moltres","Golbat","Beedrill","Weedle","Kakuna","Venomoth","Paras","Kingler","Krabby","Seel","Onix","Charmeleon","Electabuzz","Aerodactyl"]))
board("2026-10-29","mixed","Hard",[
  ("ECHINODERM",4,"arch:echinoderm",["Mareanie"],"Mareanie is based on a brittle star -- an echinoderm, the spiny-skinned sea group that also includes starfish and sea urchins."),
  ("SUCTION-CUPS",5,"ability:Suction Cups",["Inkay","Lileep","Cradily"],"Inkay, Lileep and Cradily all have the Ability Suction Cups, which stops them being forced out of battle by moves like Roar or Whirlwind."),
  ("PENGUIN",3,"arch:penguin",["Piplup","Eiscue"],"Piplup and Eiscue are both penguins -- Piplup a proud little emperor-penguin chick, Eiscue a penguin wearing a block of ice on its head."),
  ("MUSTACHE",2,"sprite:mustache",["Stoutland","Whiscash","Kricketune"],"Look at the sprites -- Kricketune has curling antennae like a handlebar moustache, Stoutland has a long, white, moustache-like fringe of fur, and Whiscash has long barbels that hang like a catfish's whiskers."),
], exclude=ex("arch:echinoderm","arch:penguin","arch:cephalopod","arch:octopus","ability:Suction Cups","sprite:mustache","sprite:mustache-fur",
              extra=["Pincurchin","Staryu","Starmie","Toxapex","Empoleon","Prinplup","Malamar","Octillery","Clobbopus","Grapploct","Barboach","Remoraid","Alakazam","Conkeldurr","Gurdurr","Kricketor","Gumshoos","Mabosstiff","Herdier","Lairon"]))

board("2026-11-05","gen1","Hard",[
  ("EXPLOSION",4,"move:explosion",["Electrode","Golem","Voltorb"],"Happy Bonfire Night! Voltorb, Electrode and Golem all go out with a bang -- they can learn Self-Destruct and Explosion, the biggest blasts in the game."),  # QA 2026-10-09: POKEBALL clue dropped (too easy)
  ("BIRD",3,"arch:bird",["Zapdos","Moltres","Articuno"],"The three legendary birds of Kanto -- Zapdos (lightning), Moltres (flame) and Articuno (frost) -- are all based on real-world birds."),
  ("STRIPES",2,"sprite:stripes",["Electabuzz","Arcanine"],"Look at the sprites -- Electabuzz has black tiger stripes across its body and arms, and Arcanine has bold black stripes on its orange coat."),
  ("CATTLE",3,"arch:bull",["Tauros"],"Tauros is a bull -- a charging wild bull that whips itself with its three tails."),
], exclude=ex("arch:bird","sprite:stripes","arch:bovine","arch:bull","sprite:ball-shape","sprite:three-tails",
              extra=["Cloyster","Weezing","Koffing","Exeggutor","Exeggcute","Geodude","Graveler","Magnemite","Magneton","Growlithe","Beedrill","Weedle","Pikachu","Raichu","Jolteon","Zubat","Persian","Meowth","Mankey","Primeape","Ponyta","Rapidash","Kangaskhan","Miltank","Charmander","Charmeleon","Charizard","Magmar","Flareon","Ninetales","Vulpix","Onix","Rhydon","Rhyhorn"]))
board("2026-11-05","mixed","Hard",[
  ("WHITE-SMOKE",5,"ability:White Smoke",["Centiskorch","Heatmor","Sizzlipede"],"Happy Bonfire Night! Centiskorch, Heatmor and Sizzlipede all have the Ability White Smoke, which stops other Pokémon lowering their stats -- named for the smoke that billows off a bonfire."),
  ("FIREFLY",4,"arch:firefly",["Volbeat","Illumise"],"Happy Bonfire Night! Volbeat and Illumise are both based on fireflies -- they glow and trace shapes in the night sky like sparklers."),
  ("SWINE",3,"arch:pig",["Tepig","Lechonk"],"Tepig and Lechonk are both pigs -- Tepig a fire-snorting piglet that sneezes embers, Lechonk a round, hungry hog."),
  ("TONGUE",2,"sprite:tongue",["Haunter","Shellder","Heatmor"],"Look at the sprites -- Haunter lolls a long tongue out of its grinning mouth, Shellder's big pink tongue pokes out between its shells, and Heatmor (an anteater) has a long tongue of flame."),  # QA 2026-10-09: Heatmor also ticks TONGUE
], exclude=ex("ability:White Smoke","arch:firefly","arch:pig","arch:boar","sprite:tongue",
              extra=["Pignite","Emboar","Oinkologne","Piloswine","Swinub","Mamoswine","Lickitung","Lickilicky","Gastly","Gengar","Chewtle","Drednaw","Cloyster","Croagunk","Toxicroak","Gulpin","Swalot","Frogadier","Carkol","Coalossal","Rolycoly","Torkoal","Litwick","Lampent","Chandelure","Lanturn","Chinchou","Sizzlipede","Magcargo","Slugma","Camerupt","Numel"]))

# ===== 4-week gap fill (nightly 2026-10-02): 10-30 Fri HARD =====
board("2026-10-30","gen1","Hard",[
  ("JELLYFISH",4,"arch:jellyfish",["Tentacool"],"Tentacool is based on a jellyfish -- a drifting, translucent sea jelly with long stinging tentacles."),
  ("AMMONITE",4,"arch:ammonite",["Omanyte"],"Omanyte is based on an ammonite -- an extinct spiral-shelled sea mollusc; it is revived from the Helix Fossil."),
  ("DRAGON-ISH",3,"arch:dragon",["Charizard","Gyarados"],"Charizard and Gyarados are both dragon-ish -- Charizard a fire-breathing winged dragon (but not a Dragon-type), Gyarados a rampaging sea dragon that evolves from a Magikarp."),  # QA 2026-10-09: owner asked DRAGON -> DRAGON-ISH
  ("FISH",3,"arch:fish",["Magikarp","Goldeen","Horsea"],"Magikarp, Goldeen and Horsea are all based on real-world fish -- Magikarp a flopping carp, Goldeen a graceful goldfish, Horsea a seahorse (a fish despite its looks)."),
  ("BEAK",2,"sprite:beak",["Spearow","Farfetch'd"],"Look at the sprites -- Spearow and Farfetch'd both have a prominent pointed beak."),
], exclude=ex("arch:jellyfish","arch:ammonite","arch:dragon","arch:fish","sprite:beak",
              extra=["Seadra","Seaking","Omastar","Kabuto","Kabutops","Dratini","Dragonair","Dragonite","Charmander","Charmeleon","Pidgeotto","Pidgeot","Fearow","Doduo","Dodrio","Lapras","Articuno","Zapdos","Moltres",
                     "Aerodactyl","Cloyster","Shellder","Staryu","Starmie","Tentacruel","Pidgey","Seadra","Psyduck","Golduck","Poliwag","Squirtle","Blastoise","Wartortle","Vaporeon","Slowpoke","Slowbro","Seel","Dewgong"]))
board("2026-10-30","mixed","Hard",[
  ("SCORPION",4,"arch:scorpion",["Skorupi","Gligar"],"Skorupi and Gligar are both based on scorpions -- Skorupi a buried scorpion with a poisonous tail, Gligar a flying scorpion that glides silently down to sting."),
  ("SAND-STREAM",5,"ability:Sand Stream",["Tyranitar","Hippowdon","Gigalith"],"Tyranitar, Hippowdon and Gigalith all have the Ability Sand Stream, which whips up a sandstorm the moment they enter battle."),
  ("GOAT",3,"arch:goat",["Skiddo"],"Skiddo is a goat -- a mountain goat with a leafy back that lets it grow plants."),
  ("ZEBRA",3,"arch:zebra",["Blitzle"],"Blitzle is a zebra -- a striped black-and-white zebra foal with a flickering electric mane."),
  ("HEADBAND",2,"sprite:headband",["Cinderace","Kubfu"],"Look at the sprites -- Cinderace wears a white bandage-like band across its face and Kubfu a white headband, like martial artists."),
], exclude=ex("arch:scorpion","ability:Sand Stream","arch:goat","arch:zebra","sprite:headband",
              extra=["Scorbunny","Raboot","Urshifu","Drapion","Gliscor","Gogoat","Zebstrika","Hippopotas","Pupitar","Larvitar","Talonflame","Combusken","Torchic","Rufflet","Staraptor","Fletchinder","Sandile","Sandshrew","Sandslash","Krokorok","Krookodile","Sandaconda","Silicobra","Palossand","Sandygast","Excadrill","Garchomp","Mudbray","Mudsdale","Stantler","Pidove","Unfezant","Honchkrow"]))

# ===== 4-week gap fill (nightly 2026-10-04): 11-01 Sun EVIL + 11-08 Sun EVIL (Diwali) =====
board("2026-11-01","gen1","Evil",[
  ("WEAK-ARMOR",5,"ability:Weak Armor",["Omastar","Kabutops","Onix"],"Omastar, Kabutops and Onix all have the Ability Weak Armor, which lowers their Defense but raises their Speed every time a physical move hits them."),
  ("CHLOROPHYLL",5,"ability:Chlorophyll",["Vileplume","Tangela","Exeggcute"],"Vileplume, Tangela and Exeggcute all have the Ability Chlorophyll, which doubles their Speed in harsh sunlight."),
  ("EFFECT-SPORE",5,"ability:Effect Spore",["Vileplume","Paras"],"Vileplume and Paras both have the Ability Effect Spore, which can poison, paralyse or put to sleep anything that makes contact with them."),
  ("MOLLUSC",4,"arch:mollusc",["Omastar","Cloyster"],"Omastar and Cloyster are both molluscs -- Omastar an extinct spiral-shelled ammonite revived from a fossil, Cloyster a spiked bivalve like a clam or oyster."),
  ("BEETLE",3,"arch:beetle",["Pinsir"],"Pinsir is a stag beetle -- its huge pincers are modelled on a stag beetle's jaws."),
], exclude=ex("ability:Weak Armor","ability:Chlorophyll","ability:Effect Spore","arch:mollusc","arch:beetle",
              extra=["Kabuto","Omanyte","Shellder","Parasect","Oddish","Gloom","Bellsprout","Weepinbell","Victreebel","Exeggutor","Venusaur","Bulbasaur","Ivysaur","Venonat","Scyther","Slowbro","Slowpoke","Krabby","Kingler","Aerodactyl","Geodude","Graveler","Golem","Rhyhorn","Rhydon"]))
board("2026-11-01","mixed","Evil",[
  ("FLOWER-VEIL",5,"ability:Flower Veil",["Flabébé","Comfey"],"Flabébé and Comfey both have the Ability Flower Veil, which protects Grass-type Pokémon on their side from having their stats lowered."),
  ("POISON-POINT",5,"ability:Poison Point",["Scolipede","Roserade","Qwilfish"],"Scolipede, Roserade and Qwilfish all have the Ability Poison Point, which can poison any Pokémon that touches them."),
  ("NATURAL-CURE",5,"ability:Natural Cure",["Roserade","Comfey","Pawmo"],"Roserade, Comfey and Pawmo all have the Ability Natural Cure, which heals any status condition the moment they switch out."),
  ("SIMIAN",4,"arch:primate",["Primeape","Slaking"],"Primeape and Slaking are both simians (apes and monkeys) -- Primeape a furious pig-monkey, Slaking a lazy gorilla-sloth that does nothing every other turn."),
  ("DUCK",3,"arch:duck",["Quaxly"],"Quaxly is a duck -- a cheerful duckling that practises its splashy dance moves."),
], exclude=ex("ability:Flower Veil","ability:Poison Point","ability:Natural Cure","arch:primate","arch:monkey","arch:duck",
              extra=["Floette","Florges","Quaxwell","Quaquaval","Venipede","Whirlipede","Budew","Roselia","Chansey","Blissey","Corsola","Mankey","Ambipom","Aipom","Simisage","Simisear","Simipour","Pansage","Pansear","Panpour","Oranguru","Passimian","Monferno","Infernape","Chimchar","Psyduck","Golduck","Ducklett","Swanna","Farfetch'd","Sirfetch'd","Slakoth","Vigoroth","Overqwil"]))

# ===== 4-week gap fill (nightly 2026-10-05): 11-02 Mon EASY =====
# ===== 4-week gap fill (nightly 2026-10-06): 11-03 Tue MEDIUM =====
board("2026-11-03","gen1","Medium",[
  ("WATER",1,"type:water",["Seel","Krabby","Lapras"],"Seel, Krabby and Lapras are all Water-types (Lapras pairs it with Ice) -- a seal, a crab and a gentle sea-plesiosaur."),
  ("PINK",1,"colour:pink",["Lickitung","Chansey","Ditto"],"Lickitung, Chansey and Ditto are all pink Pokémon -- a long-tongued lump, a nurse with an egg pouch and a blob that copies anything."),
  ("WINGS",2,"sprite:wings",["Golbat","Aerodactyl"],"Look closely at the sprites -- Golbat has broad bat wings and Aerodactyl has leathery pterosaur wings."),
  ("RHINO",3,"arch:rhino",["Rhyhorn"],"Rhyhorn is a rhinoceros -- a heavily armoured, horned charger that bulldozes through anything in its path."),
], exclude=ex("sprite:wings","arch:rhino","arch:pachyderm",extra=["Zubat","Rhydon","Pidgey","Pidgeotto","Pidgeot","Spearow","Fearow","Zapdos","Moltres","Articuno","Dragonite","Charizard","Butterfree","Beedrill","Venomoth","Scyther","Clefairy","Clefable","Dragonair","Gyarados","Mew","Jigglypuff","Wigglytuff","Slowpoke","Slowbro","Porygon","Mr. Mime","Jynx"]))
board("2026-11-03","mixed","Medium",[
  ("STEEL",1,"type:steel",["Aron","Pawniard"],"Aron and Pawniard are both Steel-types (Aron pairs it with Rock, Pawniard with Dark)."),
  ("STARTER",1,"group:starter",["Grookey","Fuecoco","Snivy"],"Grookey (Galar), Fuecoco (Paldea) and Snivy (Unova) are all starter Pokémon -- the first partners offered at the start of their games."),
  ("BELL",2,"sprite:bell",["Chimecho"],"Look closely at the sprite -- Chimecho is a little wind-chime bell, ringing a soft, soothing tone as it drifts about."),
  ("MAMMOTH",3,"arch:boar",["Piloswine"],"Piloswine is a woolly mammoth crossed with a boar -- a shaggy, tusked beast that hunts for food buried under the snow."),
  ("RAPTOR",4,"arch:raptor",["Talonflame","Braviary"],"Talonflame and Braviary are both raptors -- birds of prey, Talonflame a swift falcon that dive-bombs, Braviary a bold eagle that fights fearlessly."),
], exclude=ex("type:steel","role:starter","arch:raptor","arch:eagle","arch:falcon","arch:pig","arch:boar",extra=["Phanpy","Donphan","Cufant","Copperajah","Swinub","Lechonk","Oinkologne","Mamoswine","Rhydon","Rhyhorn","Rhyperior","Swablu","Altaria","Fletchling","Fletchinder","Staravia","Staraptor","Rufflet","Hawlucha","Pidgeot","Skarmory","Corviknight","Pelipper","Wingull","Hoothoot","Noctowl","Wooper","Xatu","Natu","Rotom","Jynx"]))

# ===== 4-week gap fill (nightly 2026-10-07): 11-04 Wed CHALLENGING =====
board("2026-11-04","gen1","Challenging",[
  ("GROUND",1,"type:ground",["Dugtrio","Sandslash"],"Dugtrio and Sandslash are both pure Ground-types -- a trio of burrowing moles and a spiny, clawed pangolin-armadillo."),
  ("WHISKERS",2,"sprite:whiskers",["Meowth","Nidoran♀","Raticate"],"Look closely at the sprites -- Meowth, Nidoran♀ and Raticate all sport prominent whiskers on their faces."),
  ("LARVA",3,"arch:caterpillar",["Caterpie","Weedle"],"Caterpie and Weedle are both bug larvae -- a green caterpillar that will become a butterfly and a hairy, stinger-tailed grub."),
  ("MERMAID",3,"arch:mermaid",["Vaporeon"],"Vaporeon is based on a mermaid -- its fin-tail, frilled collar and water-like body let it melt into the sea, as the Pokédex notes mermaid legends."),
  ("TAPIR",3,"arch:tapir",["Hypno"],"Hypno is based on the baku, the dream-eating tapir of Japanese folklore -- hence its long, trunk-like snout and its hypnotist's pendulum."),
], exclude=["Rattata","Persian","Nidorina","Nidorino","Nidoran♂","Magikarp","Kadabra","Alakazam","Raichu","Pikachu","Metapod","Butterfree","Kakuna","Beedrill","Weezing","Eevee","Jolteon","Flareon","Drowzee","Vaporeon","Seadra","Horsea","Lapras","Dewgong","Poliwhirl","Poliwrath","Sandshrew","Diglett","Rhydon","Rhyhorn","Geodude","Graveler","Golem","Onix","Cubone","Marowak","Nidoqueen","Nidoking","Slowpoke","Slowbro","Snorlax"])
board("2026-11-04","mixed","Challenging",[
  ("FIGHTING",1,"type:fighting",["Mienfoo","Sawk","Hitmontop","Makuhita"],"Mienfoo, Sawk, Hitmontop and Makuhita are all pure Fighting-types -- a martial-arts weasel, a karate-gi brawler, a spinning kicker and a sumo-style wrestler."),
  ("SLUG",3,"arch:slug",["Sliggoo","Shellos"],"Sliggoo and Shellos are both based on sea slugs -- Sliggoo a slimy, shell-antennaed dragon, Shellos a frilly nudibranch."),
  ("TIGER",3,"arch:tiger",["Incineroar"],"Incineroar is a tiger crossed with a heel pro-wrestler, with a flaming championship belt."),
  ("CICADA",4,"arch:cicada",["Ninjask"],"Ninjask is modelled on an adult cicada (crossed with a ninja) -- a buzzing insect that clings to trees and moves with blinding speed."),
  ("DONKEY",3,"arch:donkey",["Mudbray"],"Mudbray is a donkey -- a stubborn, hard-working beast that can haul loads many times its own weight."),
], exclude=["Goomy","Goodra","Slugma","Magcargo","Gastrodon","Litten","Torracat","Nincada","Shedinja","Mudsdale","Blitzle","Zebstrika","Ponyta","Rapidash","Hitmonlee","Hitmonchan","Machop","Machoke","Machamp","Timburr","Gurdurr","Conkeldurr","Throh","Pangoro","Riolu","Lucario","Meditite","Medicham","Hawlucha","Hariyama","Pancham","Tyrogue","Cranidos","Combusken","Blaziken","Mankey","Primeape","Scrafty","Scraggy","Passimian","Falinks","Kubfu","Urshifu","Obstagoon","Luxray","Shinx","Luxio","Liepard","Purrloin","Pyroar","Sprigatito","Raikou","Entei"])

# ===== 4-week gap fill (nightly 2026-10-09): 11-06 Fri HARD =====
board("2026-11-06","gen1","Hard",[
  ("GIOVANNI",3,"trainer:Giovanni",["Persian","Nidoking","Nidoqueen","Rhydon"],"Persian, Nidoking, Nidoqueen and Rhydon are all Pokémon used by Giovanni, the Team Rocket boss and Viridian City Gym leader."),  # QA 2026-10-09: LIMBER removed (no abilities in Gen I); Hitmonlee tile -> Nidoqueen
  ("TRILOBITE",4,"arch:trilobite",["Kabuto"],"Kabuto is based on a trilobite (with a touch of horseshoe crab) -- an extinct armoured sea arthropod, revived from the Dome Fossil."),
  ("HORN",2,"sprite:horn",["Nidoking","Rhydon","Rapidash"],"Look at the sprites -- Nidoking has a sharp horn on its head, Rhydon a drill-like horn on its snout, and Rapidash a single unicorn-like horn."),
  ("PLANT",3,"arch:plant",["Weepinbell","Exeggutor"],"Weepinbell and Exeggutor are both based on plants -- Weepinbell on a pitcher plant, Exeggutor on a tall palm tree."),
  ("LIZARD",3,"arch:lizard",["Charmander"],"Charmander is a lizard -- the Lizard Pokémon, a salamander-like reptile whose tail flame shows its health."),
], exclude=ex("arch:plant","arch:lizard","arch:trilobite","arch:arthropod","sprite:horn","sprite:head-horn","sprite:nose-horn","sprite:horns","ability:Limber","arch:cat","arch:feline",
              extra=["Charmeleon","Charizard","Slowpoke","Slowbro","Gyarados","Dragonair","Machop","Machoke","Machamp","Primeape","Meowth","Kabutops","Omanyte","Omastar","Tauros","Pinsir","Nidorino","Nidorina","Nidoqueen","Rhyhorn","Seaking","Dewgong","Ponyta","Exeggcute","Tangela","Oddish","Bellsprout","Victreebel","Gloom","Vileplume","Bulbasaur","Ivysaur","Venusaur","Ditto","Hitmonchan","Scyther","Ninetales","Vulpix","Growlithe","Arcanine","Lickitung","Snorlax"]))
board("2026-11-06","mixed","Hard",[
  ("SOLID-ROCK",5,"ability:Solid Rock",["Camerupt","Rhyperior","Carracosta"],"Camerupt, Rhyperior and Carracosta all have the Ability Solid Rock, which cuts the damage they take from super-effective moves."),
  ("PROBOSCIDEAN",4,"arch:elephant",["Donphan","Copperajah"],"Donphan and Copperajah are proboscideans -- the elephant order: Donphan an armoured Indian elephant that rolls like a tyre, Copperajah a big rusty working elephant."),
  ("RAVEN",3,"arch:corvid",["Honchkrow","Corviknight"],"Honchkrow and Corviknight are corvids -- Honchkrow a boss-like crow/raven, Corviknight an armoured raven."),
  ("SPIDER",3,"arch:spider",["Galvantula","Araquanid"],"Galvantula and Araquanid are spiders -- Galvantula an electrified spinner, Araquanid a water spider carrying an air bubble like a diving bell."),
], exclude=ex("arch:corvid","arch:elephant","arch:spider","arch:arachnid","arch:crow","arch:mammoth","ability:Solid Rock",
              extra=["Corvisquire","Rookidee","Murkrow","Phanpy","Cufant","Joltik","Ariados","Spinarak","Tarountula","Spidops","Dewpider","Tirtouga","Numel","Rhyhorn","Rhydon","Mamoswine","Piloswine","Swinub","Mudsdale","Hippowdon","Hippopotas","Skarmory","Talonflame","Braviary","Aegislash"]))

# ===== NIGHTLY 2026-10-11: QA rework (11-02 variety, 11-08 Diwali) + gap fill (11-07) + Friday-13th (11-13) =====
LEG=[n for n,r in FACTS.items() if r.get("legendary") or r.get("mythical") or any("Paradox" in x or "Ultra Beast" in x or "Treasures" in x or "Tapu" in x or "guardian" in x or "beast trio" in x for x in (r.get("nickname") or [])+(r.get("mythology") or []))]

# 11-02 Mon EASY -- QA: "needs more variety, can't be all types" -> types + a colour + real animals
board("2026-11-02","gen1","Easy",[
  ("ELECTRIC",1,"type:electric",["Magnemite","Jolteon"],"Magnemite and Jolteon are both Electric-types -- a floating magnet-ball and the sparkiest Eevee evolution."),
  ("PURPLE",1,"colour:purple",["Rattata","Gastly"],"Rattata and Gastly are both purple Pokémon -- a pushy little rat and a floating cloud of gas."),
  ("GRASS",1,"type:grass",["Oddish","Bellsprout","Ivysaur"],"Oddish, Bellsprout and Ivysaur are all Grass-types -- a weed, a sapling and a flower-budded dino-toad."),
  ("MARSUPIAL",3,"arch:marsupial",["Kangaskhan"],"Kangaskhan is a marsupial (a kangaroo), carrying its baby in a belly pouch."),
  ("WASP",3,"arch:wasp",["Beedrill"],"Beedrill is a wasp, with a stinger on each forearm and one on its tail."),
], exclude=ex("type:electric","type:grass","arch:marsupial","arch:wasp",
              extra=["Pikachu","Raichu","Eevee","Magneton","Voltorb","Electrode","Electabuzz","Zapdos","Vaporeon","Flareon","Gloom","Vileplume","Weepinbell","Victreebel","Tangela","Exeggcute","Exeggutor","Parasect","Ekans","Arbok","Haunter","Gengar","Koffing","Weezing","Grimer","Muk","Zubat","Golbat","Raticate","Nidoran♂","Nidorino","Nidoking","Tentacool","Tentacruel","Ditto","Venonat","Venomoth","Kakuna","Weedle","Metapod","Caterpie","Butterfree","Scyther","Pinsir"]))
board("2026-11-02","mixed","Easy",[
  ("PURPLE",1,"colour:purple",["Drapion","Mismagius","Toxtricity"],"Drapion, Mismagius and Toxtricity are all purple Pokémon -- a scorpion-ogre, a witchy ghost and a punk-rock lizard."),
  ("LEGENDARY",1,"group:legendary",["Lugia","Groudon"],"Lugia and Groudon are both legendary Pokémon -- the guardian of the seas and the continent-shaping titan."),
  ("ICE",1,"type:ice",["Vanillite","Bergmite"],"Vanillite and Bergmite are both pure Ice-types -- an ice-cream cone and a block of ice."),
  ("MOTH",3,"arch:moth",["Volcarona","Dustox"],"Volcarona and Dustox are both moths -- a fiery sun-moth and a poisonous night-moth."),
], exclude=ex("type:ice","arch:moth",
              extra=LEG+["Vanilish","Vanilluxe","Cubchoo","Beartic","Cryogonal","Beautifly","Butterfree","Venomoth","Mothim","Wormadam","Frosmoth","Ninjask","Masquerain","Vivillon","Sylveon","Glaceon","Crobat","Aipom","Sableye","Gastrodon","Trumbeak","Toucannon","Skuntank","Stunky","Spiritomb"]))

# 11-07 Sat BRUTAL -- gap fill (Brutal: sum>=11, <=1 single, exactly 3 Cat4-5)
board("2026-11-07","gen1","Brutal",[
  ("SAFFRON",4,"trainer:Sabrina",["Kadabra","Mr. Mime","Venomoth"],"Kadabra, Mr. Mime and Venomoth are all on Saffron City Gym leader Sabrina's psychic team (Alakazam completes it, but isn't here)."),
  ("PSYCHIC",1,"type:psychic",["Kadabra","Mr. Mime","Jynx"],"Kadabra, Mr. Mime and Jynx are all Psychic-types -- a spoon-bender, a pantomime and an ice-queen opera singer."),
  ("DEFENSE",5,"stat:defense",["Cloyster","Onix","Omastar"],"Cloyster (180), Onix (160) and Omastar (125) have some of the highest base Defense stats in Gen I -- only Golem (130) joins them, and it isn't here."),
  ("BLAINE",4,"trainer:Blaine",["Growlithe","Magmar"],"Growlithe and Magmar both fight for Cinnabar Island Gym leader Blaine's fire team (with Ponyta, Rapidash and Arcanine)."),
], exclude=ex("trainer:Sabrina","trainer:Blaine","type:psychic",
              extra=["Alakazam","Abra","Golem","Graveler","Geodude","Rhydon","Kingler","Marowak","Sandslash","Slowbro","Slowpoke","Weezing","Tangela","Kabutops","Kabuto","Omanyte","Shellder","Steelix","Ponyta","Rapidash","Arcanine","Vulpix","Ninetales","Flareon","Charmander","Charmeleon","Charizard","Moltres","Magikarp","Exeggcute","Exeggutor","Venonat","Mewtwo","Mew","Hypno","Drowzee"]))
board("2026-11-07","mixed","Brutal",[
  ("CYNTHIA",4,"trainer:Cynthia",["Spiritomb","Lucario","Milotic"],"Spiritomb, Lucario and Milotic are all on Sinnoh Champion Cynthia's team (with Garchomp, Roserade and Gastrodon)."),
  ("DARK",1,"type:dark",["Spiritomb","Houndoom"],"Spiritomb (Ghost/Dark) and Houndoom (Dark/Fire) are both part Dark-type."),
  ("FIRE",1,"type:fire",["Houndoom","Torkoal"],"Houndoom (Dark/Fire) and Torkoal (pure Fire) are both Fire-types -- a hellhound and a coal-burning tortoise."),
  ("MOLD-BREAKER",5,"ability:Mold Breaker",["Excadrill","Fraxure"],"Excadrill and Fraxure both have the Ability Mold Breaker, which lets their moves ignore abilities like Levitate or Sturdy."),
  ("CRUSTACEAN",4,"arch:crustacean",["Dwebble","Clauncher"],"Dwebble and Clauncher are both crustaceans -- a rock-lugging hermit-style crab and a snapping-shrimp."),
], exclude=ex("trainer:Cynthia","type:dark","type:fire","ability:Mold Breaker","arch:crustacean","arch:crab","arch:lobster",
              extra=["Garchomp","Roserade","Gastrodon","Riolu","Haxorus","Axew","Drilbur","Crustle","Clawitzer","Houndour","Milotic","Feebas","Tyranitar","Anorith","Armaldo","Kabuto","Kabutops","Omanyte","Omastar","Lileep","Cradily","Shuckle","Dwebble","Binacle","Barbaracle","Skrelp","Dragalge"]))

# 11-08 Sun EVIL -- QA: Diwali theme (no Moxie/Swarm); wealth, cleanliness, lights, Ganesh
board("2026-11-08","gen1","Evil",[
  ("RAMAYANA",5,"myth:ramayana",["Mankey"],"Happy Diwali! Mankey is a monkey -- like Hanuman and his Vanara army in the Ramayana, who helped Rama rescue Sita, the epic Diwali celebrates (Rama's return home). Primeape, its evolution, isn't here."),
  ("FLYING",1,"type:flying",["Pidgeot","Fearow","Gyarados","Charizard"],"Pidgeot, Fearow, Gyarados and Charizard are all part Flying-type -- two soaring birds, a sea serpent that takes to the air and a fire-breathing dragon."),
  ("NAGA",5,"myth:naga",["Arbok","Dragonair","Gyarados"],"Arbok, Dragonair and Gyarados are all serpent beings in the vein of the Nagas of Hindu myth -- divine cobras and snake-spirits, like Shesha, the serpent Vishnu rests upon."),
  ("FORTUNE",4,"lore:koi",["Magikarp","Goldeen"],"Happy Diwali! A carp and a goldfish -- koi-style fish are symbols of wealth, good fortune and perseverance, the blessings of Lakshmi that Diwali invites in."),
  ("LANCE",4,"trainer:Lance",["Dragonair","Gyarados","Charizard"],"Dragonair, Gyarados and Charizard are all on Lance's team, the Dragon-master Elite Four member and Champion (Dragonite and Aerodactyl join them, but aren't here)."),
], exclude=ex("type:flying","trainer:Lance","arch:monkey","arch:primate","arch:cobra","arch:fish","arch:carp","arch:serpent",
              extra=["Primeape","Dragonite","Dratini","Seaking","Horsea","Seadra","Machop","Machoke","Machamp","Ekans","Onix","Zubat","Golbat","Doduo","Dodrio","Farfetch'd","Aerodactyl","Spearow","Pidgey","Pidgeotto","Scyther","Butterfree","Moltres","Zapdos","Articuno","Gengar","Hitmonlee","Hitmonchan","Poliwag","Poliwrath"]))
board("2026-11-08","mixed","Evil",[
  ("ILLUMINATE",5,"ability:Illuminate",["Staryu","Chinchou","Watchog"],"Happy Diwali, the festival of lights! Staryu, Chinchou and Watchog all have the Ability Illuminate, which makes them glow and raises the chance of meeting wild Pokémon."),
  ("JEWELS",4,"arch:gem",["Staryu","Carbink","Sableye"],"Wealth and treasure are part of Diwali's Lakshmi blessings -- Staryu's glowing core-gem, Carbink's jewel body and Sableye's gem eyes (it feeds on gems) are all precious stones."),
  ("LAUNDRY",4,"lore:appliance",["Rotom"],"Cleanliness is a Diwali tradition -- homes are spring-cleaned before the festival. Rotom possesses household appliances -- Wash Rotom takes over a washing machine."),
  ("GANESH",5,"myth:ganesh",["Phanpy","Cufant"],"Ganesh, the elephant-headed god, is honoured alongside Lakshmi at Diwali. Phanpy and Cufant are both elephants."),
  ("NORMAL",1,"type:normal",["Watchog","Cinccino"],"Watchog and Cinccino are both pure Normal-types -- a meerkat lookout and a chinchilla with a fur stole."),
], exclude=ex("ability:Illuminate","arch:gem","type:normal","arch:pachyderm","arch:elephant",
              extra=["Starmie","Lanturn","Volbeat","Illumise","Morelull","Shiinotic","Diancie","Minior","Terapagos","Nihilego","Gimmighoul","Gholdengo","Minccino","Donphan","Copperajah","Mamoswine","Swinub","Piloswine","Mimikyu","Jynx","Mr. Mime","Mr. Rime","Corsola","Shuckle","Dwebble","Crustle","Rolycoly","Carkol","Coalossal","Stonjourner","Probopass","Nosepass"]))

# 11-13 Fri HARD -- Friday the 13th (superstition)
board("2026-11-13","gen1","Hard",[  # QA 2026-10-11: THIRTEEN (dex numbers) too hard -> reworked
  ("GROUND",1,"type:ground",["Diglett","Sandshrew","Cubone"],"Diglett, Sandshrew and Cubone are the only Ground-types on the board -- a mole, an armadillo and an orphan wearing its mother's skull, all at home in the dirt."),
  ("RABBIT",3,"arch:rabbit",["Nidoran♀","Nidorino"],"Nidoran♀ and Nidorino are rabbit-like -- long ears and a hop; a rabbit's foot is a classic lucky charm."),
  ("PINK",2,"colour:pink",["Chansey","Porygon"],"Look at the sprites -- Chansey is a round pink blob and Porygon is built from pink and blue polygons; nothing else on this board is pink."),
  ("LARVA",4,"arch:caterpillar",["Weedle"],"Weedle is the Hairy Bug Pokémon -- a larva (a caterpillar) that spends its days munching leaves before spinning a cocoon as Kakuna."),
  ("PLESIOSAUR",4,"arch:plesiosaur",["Lapras"],"Lapras's long neck, flippers and shell echo a plesiosaur -- the prehistoric sea reptile behind the Loch Ness Monster legend that inspired it."),
], exclude=ex("arch:rabbit","arch:mole","arch:armadillo","arch:pangolin",
              extra=["Gyarados","Ditto","Eevee","Vaporeon","Jolteon","Flareon","Omanyte","Omastar","Marowak","Kakuna","Beedrill","Nidorina","Nidoran♂","Nidoqueen","Nidoking","Dugtrio","Sandslash","Haunter","Gengar","Gastly"]))
board("2026-11-13","mixed","Hard",[
  ("BLACK-CAT",3,"arch:cat",["Purrloin","Liepard"],"Happy Friday the 13th! Purrloin and Liepard are sleek, mischievous black-and-purple cats -- the classic unlucky omen when one crosses your path."),
  ("SALT",5,"myth:salt",["Garganacl"],"Spilling salt is bad luck, so you throw a pinch over your shoulder. Garganacl is the Salt Pokémon, a rock-salt giant (Nacli and Naclstack, its pre-evolutions, aren't here)."),
  ("MIRROR",4,"lore:mirror",["Bronzor","Wobbuffet"],"Breaking a mirror means seven years' bad luck. Bronzor is modelled on an ancient bronze mirror, and Wobbuffet's signature move is Mirror Coat, reflecting special attacks back."),
  ("LUCKY",3,"group:lucky",["Togepi"],"Togepi is the Spike Ball Pokémon said to bring happiness and good luck to those who are kind to it -- the opposite of Friday the 13th."),
  ("RABBIT",3,"arch:rabbit",["Scorbunny","Bunnelby","Lopunny"],"Scorbunny, Bunnelby and Lopunny are all rabbits -- and a rabbit's foot is a classic lucky charm."),
], exclude=ex("arch:cat","arch:feline","arch:rabbit","arch:hare",
              extra=["Meowth","Persian","Espurr","Meowstic","Skitty","Delcatty","Litten","Torracat","Incineroar","Nacli","Naclstack","Bronzong","Mime Jr.","Mr. Mime","Ledyba","Ledian","Buneary","Raboot","Cinderace","Diggersby","Umbreon","Absol","Murkrow","Honchkrow","Sneasel","Weavile","Shuppet","Banette","Yamask","Cofagrigus","Wynaut","Sudowoodo","Lunatone","Solrock","Chansey","Blissey","Togetic","Togekiss","Happiny","Cleffa","Pichu","Jirachi","Manaphy","Shaymin"]))

# ===== 4-week gap fill (nightly 2026-10-12): 11-09 Mon EASY =====
board("2026-11-09","gen1","Easy",[
  ("BUG",1,"type:bug",["Butterfree","Scyther"],"Butterfree and Scyther are both Bug-types -- a big-winged butterfly and a razor-armed mantis."),
  ("ROCK",1,"type:rock",["Geodude","Aerodactyl"],"Geodude and Aerodactyl are both Rock-types -- a floating boulder with arms and a fossil sky-hunter."),
  ("POISON",1,"type:poison",["Ekans","Tentacool","Nidoran♂"],"Ekans, Tentacool and Nidoran♂ are every Poison-type on the board -- a venomous snake, a stinging jellyfish and a spiky little poison-barb."),
  ("OSTRICH",3,"arch:ratite",["Doduo"],"Doduo is an ostrich (or emu) -- a two-headed flightless bird that sprints across the plains on powerful legs."),
  ("SEAL",3,"arch:pinniped",["Seel"],"Seel is a seal -- a sleek, white-furred pinniped with a little horn that dives into icy seas."),
], exclude=ex("type:bug","type:rock","type:poison","arch:ratite","arch:pinniped","arch:bird",
              extra=["Dodrio","Dewgong","Seaking","Psyduck","Slowbro","Cloyster","Omanyte","Omastar","Kabuto","Kabutops","Caterpie","Metapod","Kakuna","Beedrill","Pinsir","Paras","Parasect","Venonat","Venomoth","Onix","Nidoking","Nidoqueen","Arbok","Tentacruel","Grimer","Muk","Koffing","Weezing","Zubat","Golbat"]))
board("2026-11-09","mixed","Easy",[
  ("DRAGON",1,"type:dragon",["Axew","Gible"],"Axew and Gible are both Dragon-types -- a tusk-sharpening hatchling and a land-shark that nests in caves."),
  ("FAIRY",1,"type:fairy",["Mawile","Togekiss"],"Mawile and Togekiss are both Fairy-types -- a deceiver with a hidden jaw and the Jubilee Pokémon that brings peace."),
  ("POISON",1,"type:poison",["Gulpin","Skrelp","Croagunk"],"Gulpin, Skrelp and Croagunk are every Poison-type on the board -- a stomach with legs, a sludgy seaweed seahorse and a croaking poison-frog."),
  ("FOX",3,"arch:fox",["Fennekin"],"Fennekin is a fox -- a fire-fox starter with big ears that it uses to vent heat."),
  ("LION",3,"arch:lion",["Litleo"],"Litleo is a lion cub -- a small fire-lion with a fluffy flaming mane that grows into Pyroar."),
], exclude=ex("type:dragon","type:fairy","type:poison","arch:dragon","arch:fox","arch:lion","arch:canine",
              extra=["Sylveon","Clefairy","Clefable","Togepi","Togetic","Mimikyu","Wooper","Quagsire","Carvanha","Sharpedo","Dratini","Dragonair","Dragonite","Fraxure","Haxorus","Garchomp","Gabite","Krookodile","Pyroar","Braixen","Delphox","Vulpix","Ninetales","Zorua","Zoroark","Shinx","Luxio","Luxray","Meowth","Persian","Skitty"]))

# ===== 4-week gap fill (nightly 2026-10-13): 11-10 Tue MEDIUM =====
board("2026-11-10","gen1","Medium",[
  ("ELECTRIC",1,"type:electric",["Pikachu","Magnemite"],"Pikachu and Magnemite are the only Electric-types among the blues -- the famous mouse and a floating magnet-ball."),
  ("GRASS",1,"type:grass",["Bulbasaur","Tangela","Exeggcute","Oddish"],"Bulbasaur, Tangela, Exeggcute and Oddish are all Grass-types (some paired with Poison or Psychic) -- a seed-bulb starter, a tangle of blue vines, a clutch of six eggs and a weed-bulb."),
  ("COCOON",2,"sprite:cocoon",["Metapod"],"Look at the sprite -- Metapod is a hard green cocoon, a caterpillar mid-way through turning into a butterfly."),
  ("VAMPIRE",3,"lore:vampire",["Golbat"],"Golbat drinks the blood of sleeping people and animals, and is a bat -- just like the vampire of legend."),
  ("TURTLE",3,"arch:turtle",["Blastoise"],"Blastoise is a giant turtle -- a heavy shell with water cannons poking out of it."),
], exclude=ex("type:electric","type:grass","arch:dog","sprite:cocoon","arch:bat","arch:turtle",
              extra=["Squirtle","Wartortle","Weepinbell","Exeggutor","Raichu","Magneton","Voltorb","Electrode","Electabuzz","Jolteon","Zapdos","Ivysaur","Venusaur","Gloom","Vileplume","Bellsprout","Victreebel","Exeggcute","Tangela","Paras","Parasect","Kakuna","Caterpie","Butterfree","Pinsir","Zubat","Arcanine","Vulpix","Ninetales","Eevee","Meowth","Persian","Pidgeot","Dragonite","Charizard","Aerodactyl","Venomoth","Weedle","Beedrill","Flareon","Vaporeon"]))
board("2026-11-10","mixed","Medium",[
  ("GHOST",1,"type:ghost",["Yamask","Drifloon","Sinistea"],"Yamask, Drifloon and Sinistea are all Ghost-types (Drifloon pairs it with Flying) -- a mask-clutching spirit, a balloon of souls and a haunted teacup."),
  ("ICE",1,"type:ice",["Cryogonal","Snorunt","Delibird"],"Cryogonal, Snorunt and Delibird are all Ice-types -- a drifting snowflake crystal, a snow-cone-hatted spirit and a gift-carrying penguin-like bird."),
  ("BEAVER",3,"arch:beaver",["Bidoof"],"Bidoof is a beaver -- a plump, buck-toothed gnawer that fells trees with its sturdy incisors."),
  ("SQUIRREL",3,"arch:squirrel",["Pachirisu"],"Pachirisu is a squirrel -- a chubby, bushy-tailed Electric-type that stores berries in its fluffy tail."),
  ("FLIPPERS",2,"sprite:flippers",["Palafin"],"Look at the sprite -- Palafin's Zero Form has two broad flippers on its sides, like a dolphin's."),
], exclude=ex("type:ghost","type:ice","arch:beaver","arch:squirrel","arch:dolphin","sprite:flippers",
              extra=["Piplup","Prinplup","Empoleon","Seel","Dewgong","Lapras","Spheal","Sealeo","Walrein","Popplio","Brionne","Primarina","Finneon","Lumineon","Wailord","Kingdra","Shuppet","Banette","Misdreavus","Mismagius","Phantump","Trevenant","Pumpkaboo","Gourgeist","Mimikyu","Litwick","Lampent","Chandelure","Froslass","Dusclops","Dusknoir","Duskull","Cofagrigus","Frillish","Drifblim","Spiritomb","Sandygast","Palossand","Polteageist","Greavard","Houndstone","Dreepy","Vanillite","Vanillish","Vanilluxe","Bergmite","Avalugg","Eiscue","Glalie","Cubchoo","Beartic","Swinub","Jynx","Regice","Abomasnow","Snover","Emolga","Dedenne","Bibarel","Buizel","Zigzagoon","Linoone","Furret","Sentret","Marill","Azumarill","Finizen","Wailmer","Lanturn","Mantyke","Mantine","Castform","Cetoddle","Cetitan","Skwovet","Greedent"]))

# ===== 4-week gap fill (nightly 2026-10-14): 11-11 Wed CHALLENGING =====
board("2026-11-11","gen1","Challenging",[  # QA 2026-10-19: FANGS dropped (other blues show teeth too) -> split into two sprite clues
  ("WATER",1,"type:water",["Wartortle","Poliwrath","Seadra"],"Wartortle, Poliwrath and Seadra are the board's only Water-types -- a fluffy-eared turtle, a muscular frog (Water/Fighting) and a spiny seahorse."),
  ("SYNCHRONIZE",5,"ability:Synchronize",["Mew","Alakazam"],"Mew and Alakazam both have the Ability Synchronize, which passes a burn, poison or paralysis they catch straight back to the Pokémon that inflicted it."),
  ("EYELESS",2,"sprite:no-eyes",["Zubat"],"Look closely at Zubat's sprite -- it has no eyes at all. The Pokédex says it finds its way around pitch-dark caves by sending out ultrasonic waves from its mouth."),
  ("FLOWER",2,"sprite:back-flower",["Venusaur"],"Look at Venusaur's sprite -- a huge flower blooms on its back. The Pokédex says the flower catches the sun's rays, and the sunlight is absorbed and turned into energy."),
  ("RODENT",3,"arch:rodent",["Rattata","Raichu"],"Rattata is a rat and Raichu is a mouse -- both members of the rodent family."),
], exclude=ex("type:water","ability:Synchronize","sprite:no-eyes","sprite:back-flower","arch:rodent","arch:rat","arch:mouse","arch:plant",
              extra=["Kadabra","Abra","Mewtwo","Squirtle","Tentacruel","Horsea","Poliwhirl","Poliwag","Blastoise","Ivysaur","Bulbasaur","Golbat","Crobat","Arbok","Ekans","Raticate","Pikachu","Nidorina","Nidorino","Nidoran♂","Nidoran♀","Nidoqueen","Nidoking","Gyarados","Dragonite","Dragonair","Dratini","Sandshrew","Sandslash","Meowth","Persian","Hypno","Drowzee","Mr. Mime","Jynx","Slowpoke","Slowbro","Starmie","Exeggutor","Exeggcute","Clefairy","Clefable","Jigglypuff","Wigglytuff","Eevee","Pinsir","Weedle","Beedrill","Oddish","Gloom","Vileplume","Bellsprout","Weepinbell","Victreebel","Tangela","Paras","Parasect","Cubone","Marowak","Hitmonlee","Hitmonchan"]))
board("2026-11-11","mixed","Challenging",[
  ("STEEL",1,"type:steel",["Skarmory","Bastiodon"],"Skarmory and Bastiodon are the board's only Steel-types -- a steel-feathered armoured bird and a shield-faced, armour-plated dinosaur (Rock/Steel)."),
  ("SNAKE",3,"arch:snake",["Seviper","Silicobra"],"Seviper is a fanged viper locked in a feud with Zangoose, and Silicobra is a sand cobra that hoods and burrows -- both are real-world snakes."),
  ("FLEECE",2,"sprite:wool",["Mareep","Dubwool"],"Look closely at the sprites -- Mareep's body is a fleecy ball of wool that stores static electricity, and Dubwool is a sheep wrapped in thick, springy wool."),
  ("DRIZZLE",5,"ability:Drizzle",["Politoed","Pelipper","Kyogre"],"Politoed, Pelipper and Kyogre all have the Ability Drizzle, which makes it rain the moment they enter battle."),
], exclude=ex("type:steel","arch:snake","arch:serpent","arch:cobra","sprite:wool","arch:sheep","ability:Drizzle","arch:raptor",
              extra=["Sandaconda","Ekans","Arbok","Dratini","Dragonair","Rayquaza","Onix","Steelix","Gyarados","Milotic","Zangoose","Flaaffy","Ampharos","Wooloo","Whimsicott","Cottonee","Eldegoss","Gossifleur","Gogoat","Skiddo","Bouffalant","Rampardos","Registeel","Jirachi","Aggron","Lairon","Aron","Poliwag","Poliwhirl","Poliwrath","Wingull","Groudon","Rayquaza","Salandit","Salazzle","Anorith","Armaldo","Tyrunt","Tyrantrum","Cranidos","Shieldon","Archen","Archeops","Rufflet","Braviary","Corviknight","Staraptor","Staravia","Talonflame","Kyurem","Palkia"]))

# ===== 4-week gap fill (nightly 2026-10-15): 11-12 Thu HARD =====
board("2026-11-12","gen1","Hard",[
  ("RUN-AWAY",5,"ability:Run Away",["Venonat","Ponyta","Eevee"],"Venonat, Ponyta and Eevee all have the Ability Run Away, which lets them flee guaranteed from any wild Pokémon battle."),
  ("ECHINODERM",4,"arch:echinoderm",["Starmie"],"Starmie is an echinoderm -- the spiny-skinned sea group of starfish, urchins and sea cucumbers -- its two-star body is a starfish with a glowing core."),
  ("WATERFOWL",3,"arch:duck",["Psyduck","Farfetch'd"],"Psyduck is a clumsy duckling with a permanent headache, and Farfetch'd is a wild duck that carries a leek -- from the Japanese saying that a duck arrives carrying its own onions. Both are waterfowl."),
  ("POUCH",2,"sprite:belly-pouch",["Kangaskhan"],"Look at the sprite -- Kangaskhan carries a baby joey in the pouch on its belly, just like a kangaroo."),
  ("HUMANOID",3,"arch:humanoid",["Hitmonlee","Mewtwo"],"Hitmonlee is a kicking martial artist and Mewtwo a tall, cloned psychic -- both stand and move on two legs like a person."),
], exclude=ex("ability:Run Away","arch:echinoderm","arch:starfish","arch:duck","arch:kangaroo","arch:marsupial","arch:humanoid","sprite:belly-egg-pouch",
              extra=["Chansey","Kadabra","Alakazam","Abra","Drowzee","Hypno","Staryu","Golduck","Rapidash","Dodrio","Caterpie","Raticate","Machop","Machoke","Machamp","Mr. Mime","Jynx","Hitmonchan","Electabuzz","Mew","Doduo","Pidgey","Spearow","Fearow","Pidgeotto","Pidgeot","Jolteon","Flareon","Vaporeon","Venomoth","Parasect","Paras"]))
board("2026-11-12","mixed","Hard",[  # QA 2026-10-19: CHIROPTERAN -> ECHOLOCATION; SKILL-LINK (too obscure) -> INTIMIDATE (Mightyena/Staraptor/Scrafty)
  ("ECHOLOCATION",4,"trait:echolocation",["Woobat","Noibat"],"Woobat and Noibat are bat Pokémon that find their way with sound -- like real bats' echolocation, they use ultrasonic waves to sense their surroundings in the dark."),
  ("INTIMIDATE",5,"ability:Intimidate",["Mightyena","Staraptor","Scrafty"],"Mightyena, Staraptor and Scrafty all have the Ability Intimidate, which lowers the opposing Pokémon's Attack stat as soon as they enter battle."),
  ("MANTIS",3,"arch:mantis",["Scizor","Leavanny"],"Scizor is a steel-red praying mantis with a pincer pair for forelegs, and Leavanny is a leafy mantis that stitches clothes for its young."),
  ("PENGUIN",3,"arch:penguin",["Empoleon","Eiscue"],"Empoleon is an emperor penguin with steel flippers and a trident crest, and Eiscue is an Antarctic penguin that wears a block of ice on its head like a hat."),
], exclude=ex("ability:Intimidate","arch:chiropteran","arch:bat","arch:mantis","arch:penguin","arch:scorpion","arch:arachnid",
              extra=["Zubat","Golbat","Crobat","Swoobat","Noivern","Gliscor","Scyther","Kleavor","Fomantis","Lurantis","Piplup","Prinplup","Heracross","Skorupi","Gligar","Wailmer","Wailord","Finizen","Palafin","Cetoddle","Cetitan","Lunala","Gyarados","Arcanine","Incineroar","Hitmontop","Landorus","Salamence","Sneasel","Weavile"]))
# ===== 4-week gap fill (nightly 2026-10-17): 11-14 Sat BRUTAL =====
board("2026-11-14","gen1","Brutal",[
  ("AGATHA",4,"trainer:Agatha",["Gengar","Haunter","Arbok"],"Gengar, Haunter and Arbok are all on Kanto Elite Four member Agatha's team (with Golbat, which isn't here) -- the ghost-and-poison specialist."),
  ("HEAVYWEIGHT",5,"stat:weight",["Snorlax","Golem","Onix","Gyarados"],"Snorlax (460 kg), Golem (300 kg), Gyarados (235 kg) and Onix (210 kg) all weigh over 200 kg -- only Lapras and Dragonite join them in Gen I, and neither is here."),
  ("SERPENT",3,"arch:serpent",["Arbok","Onix","Gyarados"],"Arbok is a cobra, Gyarados a sea serpent, and Onix is literally the Rock Snake Pokémon -- a chain of boulders shaped like a giant snake."),
  ("NIMBLE",5,"stat:speed",["Gengar","Dugtrio","Electrode"],"Gengar (110), Dugtrio (120) and Electrode (150) all have a base Speed of 110 or more -- among the fastest Pokémon in Gen I."),
], exclude=ex("trainer:Agatha","arch:serpent","arch:cobra","arch:snake",
              extra=["Golbat","Lapras","Dragonite","Ekans","Dragonair","Dratini","Seadra","Raichu","Persian","Alakazam","Dodrio","Starmie","Tauros","Jolteon","Aerodactyl","Mewtwo","Mew","Gastly","Marowak","Cubone","Rhydon","Kangaskhan","Charizard","Dewgong","Slowbro","Blastoise","Venusaur","Machamp"]))
board("2026-11-14","mixed","Brutal",[  # QA 2026-10-19: BAKU dropped; Metagross added to STEVEN (x4); new CEPHALOPOD clue
  ("STEVEN",4,"trainer:Steven",["Claydol","Aggron","Cradily","Metagross"],"Claydol, Aggron, Cradily and Metagross are all on Hoenn Champion Steven Stone's team (with Skarmory and Armaldo) -- a rock-and-steel collector whose ace is Metagross."),
  ("PRANKSTER",5,"ability:Prankster",["Klefki","Whimsicott","Tornadus"],"Klefki, Whimsicott and Tornadus all have the Ability Prankster, which gives their status moves priority so they strike first."),
  ("GRAY",1,"colour:gray",["Klefki","Aggron"],"Look at the sprites -- Klefki's ring of keys and Aggron's iron armour are both gray, and nothing else on this board is."),
  ("CEPHALOPOD",4,"arch:cephalopod",["Octillery","Malamar"],"Octillery is an octopus and Malamar is a squid -- both are cephalopods, the tentacled mollusc class that also includes cuttlefish and nautiluses."),
  ("WIND",3,"lore:wind",["Tornadus"],"Tornadus is the Cyclone Pokémon -- a storm genie that whips up violent winds from its tail, and Wind is its signature theme."),
], exclude=ex("trainer:Steven","ability:Prankster","arch:cephalopod","arch:octopus","arch:squid",
              extra=["Skarmory","Lileep","Armaldo","Anorith","Beldum","Metang","Aron","Lairon","Hypno","Sableye","Murkrow","Volbeat","Illumise","Riolu","Purrloin","Liepard","Cottonee","Thundurus","Meowstic","Impidimp","Morgrem","Grimmsnarl","Shroodle","Grafaiai","Baltoy","Bronzong","Bronzor","Lucario","Garchomp","Remoraid","Clobbopus","Grapploct","Dhelmise","Kraken"]))
# ===== 4-week gap fill (nightly 2026-10-18): 11-15 Sun EVIL =====
def _gen1_where(pred): return [n for n,r in FACTS.items() if r["gen"]==1 and pred(r)]
_atk120 = _gen1_where(lambda r: r["base"]["attack"]>=120)
_arthro = _gen1_where(lambda r: "bug" in r["types"] or any(a in r["arch"] for a in ("insect","crustacean","crab","arthropod","trilobite","spider","arachnid")))
board("2026-11-15","gen1","Evil",[
  ("KAPPA",3,"myth:kappa",["Golduck"],"Golduck is the Duck Pokémon, but its webbed hands and feet, beak-like snout and the gem on its forehead come straight from the kappa -- a mischievous Japanese river spirit."),
  ("ARTHROPOD",4,"arch:arthropod",["Kingler","Pinsir","Kabutops"],"Kingler (a crab), Pinsir (a stag beetle) and Kabutops (a fossil horseshoe crab/trilobite) are all arthropods -- the jointed-legged, hard-shelled animal group that includes crabs, insects and trilobites."),
  ("BRAWN",5,"stat:attack",["Machamp","Kingler","Pinsir"],"Machamp (130), Kingler (130) and Pinsir (125) all have a base Attack stat of 120 or more -- among the hardest hitters in Gen I (Golem, Rhydon, Dragonite and a few others share it, but aren't on this board)."),
  ("MOON-STONE",5,"evo:moon-stone",["Clefable","Wigglytuff"],"Clefable and Wigglytuff are both reached by evolving with a Moon Stone: Clefairy becomes Clefable and Jigglypuff becomes Wigglytuff."),
  ("OBLIVIOUS",5,"ability:Oblivious",["Lickitung","Jynx"],"Lickitung and Jynx can both have the Ability Oblivious, which makes them immune to infatuation (and, in later games, to Taunt) -- too absent-minded to be charmed or goaded."),
], exclude=ex("ability:Oblivious","myth:kappa","arch:platypus",
              extra=_atk120+_arthro+["Kabuto","Krabby","Psyduck","Squirtle","Wartortle","Blastoise","Poliwhirl","Poliwag","Poliwrath","Farfetch'd","Slowpoke","Slowbro","Clefairy","Jigglypuff","Nidorina","Nidorino","Nidoqueen","Nidoking","Golem","Rhydon","Hitmonlee","Hitmonchan","Dragonite","Flareon","Gyarados","Machoke","Machop","Mr. Mime","Chansey","Snorlax","Kangaskhan"]))
board("2026-11-15","mixed","Evil",[
  ("STARTER",1,"group:starter",["Greninja","Meowscarada","Popplio"],"Greninja, Meowscarada and Popplio are all starter Pokémon -- the Water-type pick of Kalos, the Grass-type pick of Paldea and the Water-type pick of Alola."),
  ("PROTEAN",5,"ability:Protean",["Greninja","Kecleon","Meowscarada"],"Greninja, Kecleon and Meowscarada can all have the Ability Protean, which changes their type to match the move they are about to use."),
  ("THICK-FAT",5,"ability:Thick Fat",["Walrein","Dewgong","Miltank"],"Walrein, Dewgong and Miltank all have the Ability Thick Fat, which halves the damage they take from Fire- and Ice-type moves -- blubber and milk-cow bulk in action."),
  ("PINNIPED",4,"arch:pinniped",["Walrein","Popplio","Dewgong"],"Walrein (a walrus), Popplio and Dewgong (both billed as the Sea Lion Pokémon) are pinnipeds -- the flippered marine mammals that include seals, sea lions and walruses."),
  ("FOSSIL",4,"role:fossil",["Archeops","Tyrantrum"],"Archeops and Tyrantrum are both revived from fossils -- the Plume Fossil (Archen, the First Bird) and the Jaw Fossil (Tyrunt, the Despot Pokémon) -- so each is a prehistoric creature brought back by science."),
], exclude=ex("role:starter","role:fossil","ability:Protean","ability:Thick Fat","arch:pinniped",
              extra=["Libero","Cinderace","Rillaboom","Primarina","Brionne","Sealeo","Spheal","Seel","Aurorus","Amaura","Dracozolt","Arctozolt","Dracovish","Arctovish","Aerodactyl","Kabuto","Kabutops","Omanyte","Omastar","Lileep","Cradily","Anorith","Armaldo","Cranidos","Rampardos","Shieldon","Bastiodon","Tirtouga","Carracosta","Archen","Tyrunt","Wailord","Kangaskhan","Tauros","Bouffalant","Gogoat","Camerupt","Numel","Chameleon","Castform","Zoroark","Zorua","Staraptor","Rufflet","Braviary","Corviknight","Pidgeot","Fearow","Dodrio","Doduo"]))


# ===== 4-week gap fill (nightly 2026-10-19): 11-16 Mon EASY =====
board("2026-11-16","gen1","Easy",[
  ("FIRE",1,"type:fire",["Charmander","Magmar","Flareon"],"Charmander, Magmar and Flareon are the board's only Fire-types -- a flame-tailed lizard, a living fireball and the Flame Pokémon."),
  ("PSYCHIC",1,"type:psychic",["Abra","Hypno"],"Abra and Hypno are the board's only Psychic-types -- a sleepy teleporter and a pendulum-swinging hypnotist."),
  ("FISTS",2,"sprite:fists",["Mankey","Hitmonchan"],"Look at the sprites -- Mankey shakes both fists in a permanent rage and Hitmonchan's are boxing gloves. They are the only two on this board throwing punches."),  # QA 2026-10-20: type clue swapped for FISTS; Electabuzz->Seel, Geodude->Diglett neutrals
  ("BIRD",3,"arch:bird",["Spearow","Doduo"],"Spearow is a tiny, fierce sparrow-like bird and Doduo is a two-headed flightless bird -- both are birds, and neither is a Fire-, Psychic- or Fighting-type."),
], exclude=ex("type:fire","type:psychic","sprite:fists","arch:bird",
              extra=["Farfetch'd","Aerodactyl","Articuno","Zapdos","Moltres","Pidgey","Pidgeotto","Pidgeot","Fearow","Dodrio","Kadabra","Alakazam","Mewtwo","Mew","Machop","Machoke","Machamp","Hitmonlee","Primeape","Drowzee","Jynx","Mr. Mime"]))
board("2026-11-16","mixed","Easy",[
  ("FIRE",1,"type:fire",["Cyndaquil","Torchic","Litten"],"Cyndaquil, Torchic and Litten are the board's only Fire-types -- three fire starters from Johto, Hoenn and Alola."),
  ("FIGHTING",1,"type:fighting",["Riolu","Timburr"],"Riolu and Timburr are the board's only Fighting-types -- an aura-sensing jackal cub and a log-carrying muscle-builder."),
  ("DARK",1,"type:dark",["Poochyena","Zorua"],"Poochyena and Zorua are the board's only Dark-types -- a snapping hyena pup and an illusion-casting fox cub."),
  ("BEAR",3,"arch:bear",["Teddiursa","Cubchoo"],"Teddiursa is a honey-loving teddy bear cub and Cubchoo is a polar bear cub with a runny nose -- both are bears."),
], exclude=ex("type:fire","type:fighting","type:dark","arch:bear",
              extra=["Ursaring","Ursaluna","Beartic","Munchlax","Stufful","Bewear","Kubfu","Urshifu","Lucario","Gallade","Mienfoo","Mienshao","Conkeldurr","Gurdurr","Zoroark","Mightyena","Houndour","Houndoom","Sneasel","Weavile","Absol","Umbreon","Murkrow","Honchkrow"]))


# ===== 4-week gap fill (nightly 2026-10-20): 11-17 Tue MEDIUM =====
board("2026-11-17","gen1","Medium",[
  ("ROCK",1,"type:rock",["Rhyhorn","Omanyte","Graveler"],"Rhyhorn (Ground/Rock), Omanyte (Rock/Water) and Graveler (Rock/Ground) are the board's only Rock-types -- an armoured rhino, a spiral-shelled fossil and a boulder with arms."),
  ("FLYING",1,"type:flying",["Pidgeotto","Dodrio"],"Pidgeotto and Dodrio (both Normal/Flying) are the board's only Flying-types -- a crested hawk and a three-headed ostrich."),
  ("CURLY",2,"sprite:curl",["Clefairy","Jigglypuff"],"Look at the sprites -- Clefairy and Jigglypuff both have a single curly tuft of hair on their foreheads, and nothing else on this board does."),
  ("MUSHROOM",2,"sprite:mushrooms",["Paras"],"Look at Paras's back -- two big mushrooms grow out of it, feeding off the little bug that carries them."),
  ("WASP",3,"arch:wasp",["Beedrill"],"Beedrill is a giant wasp-like bug with a stinger on each forearm and another on its tail -- built like a hornet, despite its 'Poison Bee' title."),
], exclude=ex("type:rock","type:flying","arch:wasp","arch:bee",
              extra=["Wigglytuff","Clefable","Mr. Mime","Poliwag","Poliwhirl","Poliwrath","Jynx","Magnemite","Pidgey","Pidgeot","Spearow","Fearow","Doduo","Farfetch'd","Aerodactyl","Zapdos","Articuno","Moltres","Parasect","Weedle","Kakuna","Tangela","Vileplume","Gloom","Oddish","Venonat","Venomoth","Scyther","Pinsir","Butterfree","Geodude","Golem","Onix","Kabuto","Kabutops","Omastar","Rhydon","Mew"]))
board("2026-11-17","mixed","Medium",[
  ("POISON",1,"type:poison",["Stunky","Salandit"],"Stunky (Poison/Dark) and Salandit (Poison/Fire) are the board's only Poison-types -- a spraying skunk and a toxic-gas lizard."),
  ("DRAGON",1,"type:dragon",["Goomy","Deino"],"Goomy and Deino (Dark/Dragon) are the board's only Dragon-types -- a slimy soft-bodied dragon and a blind, biting hatchling."),
  ("DEER",3,"arch:deer",["Stantler","Sawsbuck"],"Stantler is a stag with twisting, hypnotic antlers and Sawsbuck is a deer whose tree-like antlers change with the seasons -- both are deer."),
  ("SHELL",2,"sprite:shell",["Shuckle","Crustle"],"Shuckle hides inside a holed shell where it ferments berry juice, and Crustle hauls a boulder-slab shell on its back -- the only shelled Pokémon here."),
  # QA 2026-11-14: TRUNK (Munna's trunk too small to see) -> DREAMS.
  ("DREAMS",4,"genus:dream-eater",["Munna"],"Munna is the Dream Eater Pokémon: the Pokédex says it eats the dreams of people and Pokémon, and the mist it gives off shows what it has eaten. It is based on the baku, a dream-eating spirit from Japanese folklore."),
], exclude=ex("type:poison","type:dragon","sprite:shell","arch:tapir","arch:deer",
              extra=["Darkrai","Cresselia","Komala","Snorlax","Munchlax","Jigglypuff","Igglybuff","Wigglytuff","Slakoth","Slaking","Swablu","Wyrdeer","Deerling","Skiddo","Gogoat","Hypno","Drowzee","Musharna","Trumbeak","Toucannon","Skuntank","Toxel","Dwebble","Torkoal","Turtwig","Grotle","Torterra","Tirtouga","Carracosta","Chewtle","Drednaw","Shelmet","Cloyster","Shellder","Wartortle","Blastoise","Squirtle","Wimpod","Golisopod","Binacle","Barbaracle","Mudsdale","Kecleon","Gastrodon","Shellos","Zweilous","Hydreigon","Sliggoo","Goodra","Dratini","Dragonite","Salamence","Garchomp"]))


# ===== 4-week gap fill (nightly 2026-10-21): 11-18 Wed CHALLENGING =====
board("2026-11-18","gen1","Challenging",[
  ("GRASS",1,"type:grass",["Gloom","Victreebel","Tangela","Exeggutor"],"Gloom, Victreebel, Tangela and Exeggutor are the board's only Grass-types -- a drooling weed, a pitcher-plant trap, a mop of blue vines and a walking palm grove (Grass/Psychic)."),
  ("HORSE",3,"arch:horse",["Ponyta","Rapidash"],"Ponyta is a fire-maned foal and Rapidash its full-grown, unicorn-horned racehorse -- both are horses."),
  ("BICEPS",2,"sprite:muscles",["Machop"],"Look at the sprite -- Machop is a small but impossibly ripped fighter, flexing a body that's all muscle."),
  ("KITSUNE",5,"myth:kitsune",["Ninetales"],"Ninetales is based on the kitsune, the Japanese fox spirit that gains an extra tail for every century it lives, up to nine -- the Pokédex says it can live 1,000 years."),
  ("RUBIES",2,"sprite:red-jewels",["Tentacruel"],"Look at the sprite -- Tentacruel has two big red ruby-like jewels on its head, above its trailing tentacles; no other Pokémon on this board wears them."),
], exclude=ex("type:grass","arch:horse","arch:equine","sprite:muscles","sprite:red-jewels","arch:jellyfish","arch:cnidarian","arch:fox","arch:primate",
              extra=["Vulpix","Eevee","Machoke","Machamp","Hitmonlee","Hitmonchan","Primeape","Mankey","Tentacool","Seadra","Horsea","Dewgong","Cloyster","Doduo","Dodrio","Zebstrika","Parasect","Paras","Bulbasaur","Ivysaur","Venusaur","Oddish","Bellsprout","Weepinbell","Exeggcute","Vileplume","Charizard","Arcanine","Growlithe","Rhydon","Golem","Kangaskhan"]))
board("2026-11-18","mixed","Challenging",[
  ("ELECTRIC",1,"type:electric",["Emolga","Dedenne","Togedemaru"],"Emolga, Dedenne and Togedemaru are the board's only Electric-types -- three cheek-sparking, static-charged little rodents (Emolga is a flying squirrel)."),
  ("BELT",2,"sprite:belt",["Hariyama","Throh"],"Look at the sprites -- Hariyama wears a heavy sumo mawashi belt and Throh a black judo belt tied round its waist, and no other Pokémon here wears one."),
  ("HOOT",3,"arch:owl",["Noctowl","Decidueye"],"Noctowl is a tall, wise owl that sees in the dark and Decidueye is an archer owl with an arrow quill -- both are real-world owls."),
  ("WATER-VEIL",5,"ability:Water Veil",["Wailmer","Wailord"],"Wailmer and Wailord can both have the Ability Water Veil, which makes them immune to burns -- a nod to their water-soaked whale bodies."),
], exclude=ex("type:electric","sprite:belt","arch:owl","arch:whale","arch:cetacean","arch:rodent",
              extra=["Rowlet","Dartrix","Hoothoot","Plusle","Minun","Emolga","Pikachu","Raichu","Pawmi","Pawmot","Pachirisu","Marill","Azumarill","Sandslash","Dewgong","Lanturn","Chinchou","Primarina","Wishiwashi","Dondozo","Tatsugiri","Wailord","Machamp","Conkeldurr","Gurdurr","Timburr","Sawk","Hitmontop","Makuhita","Spinda","Rufflet","Hawlucha","Falinks","Sumo","Hoothoot","Ursaring","Bewear","Zeraora","Rotom","Morpeko","Mimikyu","Luxray","Shinx","Luxio","Stoutland","Loudred"]))


# ===== 4-week gap fill (nightly 2026-10-22): 11-19 Fri HARD =====
board("2026-11-19","gen1","Hard",[
  ("SHELL-ARMOR",5,"ability:Shell Armor",["Cloyster","Omastar"],"Cloyster and Omastar can both have the Ability Shell Armor, which blocks critical hits against them -- their hard shells are why."),
  ("SIMIAN",4,"arch:simian",["Primeape"],"Primeape is the Pig Monkey Pokémon -- a simian (monkey/ape), famously so furious it never stops being angry."),
  ("SPOONS",2,"sprite:spoons",["Alakazam"],"Look at the sprite -- Alakazam holds a silver spoon in each hand, the tools it uses to focus its psychic power."),
  ("FISH",3,"arch:fish",["Magikarp","Goldeen","Horsea"],"Magikarp, Goldeen and Horsea are all fish -- a flopping carp, a goldfish-like swimmer and a seahorse (which is a fish too)."),
  ("SNAKE",3,"arch:snake",["Ekans","Dragonair"],"Ekans is a coiling venomous snake and Dragonair a long, serpentine dragon with no legs -- both are snake-bodied."),
], exclude=ex("ability:Shell Armor","arch:simian","sprite:spoons","arch:fish","arch:snake",
              extra=["Dewgong","Lapras","Articuno","Seel","Kadabra","Abra","Machop","Machoke","Machamp","Mankey","Gyarados","Seaking","Seadra","Staryu","Starmie","Shellder","Omanyte","Kabuto","Kabutops","Kingler","Krabby","Blastoise","Squirtle","Wartortle","Hitmonlee","Hitmonchan","Mew","Mewtwo","Poliwag","Poliwhirl","Poliwrath","Raticate","Pikachu","Nidoran♀","Nidoran♂","Nidorina","Nidorino","Arbok","Dratini","Dragonite","Gyarados","Onix","Persian","Meowth"]))
board("2026-11-19","mixed","Hard",[
  ("DRONE",3,"arch:bee",["Combee","Cutiefly"],"Combee is a tiny honeycomb-shaped bee (a drone is a male honeybee) and Cutiefly the Bee Fly Pokémon -- both are based on bees."),
  ("MOLE",3,"arch:mole",["Drilbur"],"Drilbur is the Mole Pokémon -- a mole that tunnels with its steel claws, which is why it spins like a drill."),
  ("TUSKS",2,"sprite:tusks",["Mamoswine","Haxorus"],"Look at the sprites -- Mamoswine's huge ivory tusks and Haxorus's axe-like tusks jut from their faces; nothing else on this board has them."),
  ("LEPIDOPTERAN",4,"arch:butterfly",["Beautifly","Vivillon"],"Beautifly and Vivillon are butterflies -- lepidopterans, the scaly-winged insect order of moths and butterflies."),
  ("SPEED-BOOST",5,"ability:Speed Boost",["Blaziken","Yanmega"],"Blaziken and Yanmega can both have the Ability Speed Boost, which raises their Speed at the end of every turn they stay in battle."),
], exclude=ex("arch:bee","arch:mole","sprite:tusks","arch:butterfly","ability:Speed Boost",
              extra=["Beedrill","Vespiquen","Ribombee","Excadrill","Diglett","Dugtrio","Sandshrew","Sandslash","Wiglett","Wugtrio","Cubone","Marowak","Teddiursa","Ursaring","Ursaluna","Piloswine","Swinub","Fraxure","Axew","Donphan","Phanpy","Copperajah","Cufant","Walrein","Butterfree","Dustox","Volcarona","Mothim","Wormadam","Ledian","Ledyba","Torchic","Combusken","Ninjask","Nincada","Shedinja","Yanma","Accelgor","Zeraora","Regieleki","Sceptile","Hawlucha","Heracross","Pinsir"]))


# ===== 4-week gap fill (nightly 2026-10-25): 11-20 Fri HARD =====
board("2026-11-20","gen1","Hard",[
  ("SHED-SKIN",5,"ability:Shed Skin",["Metapod","Kakuna","Dratini"],"Metapod, Kakuna and Dratini can all have the Ability Shed Skin, which gives them a one-in-three chance each turn of shaking off any status condition -- just like a cocoon or a snake sloughing its old skin."),
  ("SURGE",3,"trainer:Lt.",["Voltorb","Raichu"],"Voltorb and Raichu are on Vermilion Gym leader Lt. Surge's team in the Red and Blue games (alongside Pikachu) -- the American soldier whose Gym is wired with electric traps."),
  ("RODENT",3,"arch:rodent",["Raichu","Raticate"],"Raichu is a giant electric mouse and Raticate a big-fanged rat -- both are rodents, with the gnawing front teeth to prove it."),
  ("CHIROPTERAN",4,"arch:chiropteran",["Zubat"],"Zubat is a chiropteran -- the scientific order of bats -- a blind cave-dweller that finds its way by ultrasonic squeals."),
  ("PLANT",3,"arch:plant",["Oddish","Bellsprout"],"Oddish is a walking weed with a tuft of leaves for hair and Bellsprout a slender flower-stalk on legs -- both are plant Pokémon."),
], exclude=ex("ability:Shed Skin","trainer:Lt.","arch:rodent","arch:mouse","arch:rat","arch:chiropteran","arch:bat","arch:plant",
              extra=["Bulbasaur","Ivysaur","Venusaur","Golbat","Pikachu","Magneton","Magnemite","Electabuzz","Jolteon","Ekans","Arbok","Dragonair","Rattata","Gloom","Vileplume","Weepinbell","Victreebel","Exeggcute","Exeggutor","Tangela","Cloyster","Omanyte","Omastar","Slowbro","Paras","Parasect","Nidoran♂","Nidoran♀","Nidorina","Nidorino","Eevee","Articuno","Zapdos"]))
board("2026-11-20","mixed","Hard",[
  ("HEAVY-METAL",5,"ability:Heavy Metal",["Aron","Duraludon","Bronzong","Cufant"],"Aron, Duraludon, Bronzong and Cufant can all have the Ability Heavy Metal, which doubles their weight -- fitting for a gang of iron-plated bruisers."),
  ("FLANNERY",3,"trainer:Flannery",["Slugma","Camerupt"],"Slugma and Camerupt are on Lavaridge Gym leader Flannery's Fire-type team in Hoenn (alongside Numel and Torkoal)."),
  ("CRUSTACEAN",4,"arch:isopod",["Wimpod"],"Wimpod is based on a sea slater, an isopod -- a crustacean, the same group as crabs, lobsters and shrimp."),
  ("PANGOLIN",3,"arch:pangolin",["Sandslash"],"Sandslash is based on a pangolin -- the scaly, ant-eating mammal that rolls itself into an armoured ball."),
  ("ANGLER",3,"arch:anglerfish",["Chinchou"],"Chinchou is an anglerfish -- the deep-sea fish that dangles a glowing lure from its head, just like Chinchou's two glowing antennae."),
], exclude=ex("ability:Heavy Metal","trainer:Flannery","arch:crustacean","arch:crab","arch:pangolin","arch:armadillo","arch:anglerfish",
              extra=["Lairon","Aggron","Copperajah","Numel","Torkoal","Magcargo","Golisopod","Lanturn","Sandshrew","Clauncher","Clawitzer","Corphish","Crawdaunt","Binacle","Barbaracle","Dwebble","Crustle","Krabby","Kingler"]))

# ===== 11-21 Sat BRUTAL =====
board("2026-11-21","gen1","Brutal",[
  ("KEEN-EYE",5,"ability:Keen Eye",["Pidgeot","Fearow","Farfetch'd"],"Pidgeot, Fearow and Farfetch'd can all have the Ability Keen Eye, which stops other Pokémon lowering their accuracy -- sharp-eyed birds, one and all."),
  ("INNER-FOCUS",5,"ability:Inner Focus",["Farfetch'd","Golbat","Kangaskhan"],"Farfetch'd, Golbat and Kangaskhan can all have the Ability Inner Focus, which stops them from flinching, however hard they are hit."),
  ("RIVAL",3,"trainer:Blue",["Pidgeot","Rhydon","Arcanine","Gyarados"],"Pidgeot, Rhydon, Arcanine and Gyarados are all on the team of Blue, your rival and the Kanto Champion, in the Red/Blue/Yellow games (alongside Alakazam, Exeggutor and a starter)."),
  ("ECHINODERM",4,"arch:echinoderm",["Staryu"],"Staryu is an echinoderm -- the spiny-skinned sea-animal group that includes starfish, sea urchins and sea cucumbers."),
], exclude=ex("ability:Keen Eye","ability:Inner Focus","arch:echinoderm","trainer:Blue",
              extra=["Starmie","Alakazam","Exeggutor","Blastoise","Charizard","Venusaur","Jolteon","Vaporeon","Flareon","Ninetales","Dragonite","Kadabra","Abra","Zubat","Spearow","Pidgey","Pidgeotto","Hitmonchan","Drowzee","Hypno","Dodrio","Doduo"]))
board("2026-11-21","mixed","Brutal",[
  ("ROUGH-SKIN",5,"ability:Rough Skin",["Sharpedo","Garchomp","Druddigon"],"Sharpedo, Garchomp and Druddigon can all have the Ability Rough Skin, which hurts any Pokémon that makes contact with them -- three sandpaper-tough hides."),
  ("CYNTHIA",3,"trainer:Cynthia",["Garchomp","Gastrodon","Roserade"],"Garchomp, Gastrodon and Roserade are all on Sinnoh Champion Cynthia's team (alongside Spiritomb, Lucario and Milotic)."),
  ("DRASNA",4,"trainer:Drasna",["Druddigon","Noivern","Altaria"],"Druddigon, Noivern and Altaria are on Kalos Elite Four member Drasna's dragon team (alongside Dragalge)."),
  ("SUPER-LUCK",5,"ability:Super Luck",["Murkrow","Absol"],"Murkrow and Absol can both have the Ability Super Luck, which raises their critical-hit ratio -- two classic bad-luck omens that make their own luck."),
], exclude=ex("ability:Rough Skin","trainer:Cynthia","trainer:Drasna","ability:Super Luck",
              extra=["Dragalge","Honchkrow","Togetic","Togekiss","Pidove","Tranquill","Unfezant","Gabite","Gible","Carvanha","Swablu","Crobat","Zubat","Golbat","Noibat","Milotic","Lucario","Spiritomb","Glaceon","Eelektross","Roselia","Budew","Shellos"]))

# ===== 11-22 Sun EVIL =====
board("2026-11-22","gen1","Evil",[
  ("SWIFT-SWIM",5,"ability:Swift Swim",["Psyduck","Kabuto","Poliwrath"],"Psyduck, Kabuto and Poliwrath can all have the Ability Swift Swim, which doubles their Speed when it is raining."),
  ("WEAK-ARMOR",5,"ability:Weak Armor",["Kabuto","Onix"],"Kabuto and Onix can both have the Ability Weak Armor, which drops their Defense and raises their Speed when hit by a physical move -- hard shells that crack under the blow."),
  ("STURDY",5,"ability:Sturdy",["Onix","Geodude","Magnemite"],"Onix, Geodude and Magnemite can all have the Ability Sturdy, which stops a full-health Pokémon being knocked out in one hit -- they always cling on with 1 HP."),
  ("CNIDARIAN",4,"arch:cnidarian",["Tentacool"],"Tentacool is a cnidarian -- the group that includes jellyfish, sea anemones and corals -- with a glassy bell and stinging tentacles."),
  ("CANINE",3,"arch:canine",["Growlithe","Vulpix"],"Growlithe is a loyal puppy and Vulpix a six-tailed fox -- both belong to the canine family of dogs, wolves and foxes."),
], exclude=ex("ability:Swift Swim","ability:Weak Armor","ability:Sturdy","arch:cnidarian","arch:jellyfish","arch:canine","arch:dog","arch:fox",
              extra=["Golduck","Poliwhirl","Kabutops","Omanyte","Omastar","Goldeen","Poliwag","Seaking","Tentacruel","Arcanine","Ninetales","Eevee","Golem","Graveler","Magneton","Cubone","Marowak"]))
# QA 2026-11-14: "too ability heavy" -> rebuilt with one Ability clue (was POISON-TOUCH/DRY-SKIN/STORM-DRAIN/GASTROPOD/FROG).
board("2026-11-22","mixed","Evil",[
  ("POISON-TOUCH",5,"ability:Poison Touch",["Toxicroak","Grafaiai","Sneasler"],"Toxicroak, Grafaiai and Sneasler can all have the Ability Poison Touch, which gives their contact moves a 30% chance of poisoning the target: venom-filled knuckles, toxic paint-fingers and poison claws."),
  ("GASTROPOD",4,"arch:gastropod",["Shellos","Sliggoo"],"Shellos is a sea slug and Sliggoo a slimy, snail-like slug. Both are gastropods, the mollusc class of slugs and snails."),
  ("DANCER",4,"job:dancer",["Oricorio","Bellossom","Maractus"],"Oricorio is the Dancing Pokémon and changes style with the nectar it drinks. The Pokédex says Bellossom gather to dance in a ritual to summon the sun, and Maractus does an up-tempo song and dance to scare off birds."),
  ("SUN-STONE",5,"evo:sun-stone",["Bellossom","Heliolisk"],"Both are made with a Sun Stone: Gloom becomes Bellossom and Helioptile becomes Heliolisk when exposed to one."),
  ("DESERT",3,"place:desert",["Maractus","Heliolisk"],"The Pokédex puts both in dry country: Maractus lives in arid regions, and Heliolisk thrives in dry, sandy areas where it soaks up sunlight to make electricity."),
], exclude=ex("ability:Poison Touch","arch:gastropod","arch:slug","arch:snail","arch:mollusc","type:poison",
              extra=["Mr. Rime","Croagunk","Sneasel","Weavile","Shroodle","Grimer","Muk","Gastrodon","Goomy","Goodra","Slugma","Magcargo","Shelmet","Accelgor","Ludicolo","Lombre","Lilligant","Petilil","Hitmontop","Spinda","Flamigo","Kricketune","Jigglypuff","Sunflora","Sunkern","Whimsicott","Cottonee","Helioptile","Oddish","Gloom","Vileplume","Cacnea","Cacturne","Sandile","Krokorok","Krookodile","Trapinch","Vibrava","Flygon","Hippopotas","Hippowdon","Sandshrew","Sandslash","Silicobra","Sandaconda","Sigilyph","Yamask","Cofagrigus","Baltoy","Claydol","Numel","Camerupt","Maractus","Gible","Gabite","Garchomp","Orthworm","Larvesta","Volcarona","Scovillain","Sizzlipede","Rapidash","Ponyta"]))


# ===== 4-week gap fill (nightly 2026-10-26): 11-23 Mon EASY =====
board("2026-11-23","gen1","Easy",[
  ("GHOST",1,"type:ghost",["Gastly","Haunter"],"Gastly and Haunter are both Ghost-types -- a floating cloud of gas and its grinning, disembodied-hands evolution."),
  ("ICE",1,"type:ice",["Jynx","Articuno","Lapras"],"Jynx, Articuno and Lapras all have the Ice type -- an ice-queen, the legendary freezing bird and a gentle sea-ferry (Articuno and Lapras are dual-types)."),
  ("NORMAL",1,"type:normal",["Ditto","Tauros"],"Ditto and Tauros are both pure Normal-types -- the shapeless copycat and a charging wild bull."),
  ("FOSSIL",3,"lore:fossil",["Aerodactyl"],"Aerodactyl is a fossil Pokémon -- it is revived from ancient amber, and was a sky-hunter in prehistoric times."),
  ("BEETLE",3,"arch:beetle",["Pinsir"],"Pinsir is the Stag Beetle Pokémon, with a pair of huge pincer-horns like a stag beetle's jaws."),
], exclude=ex("type:ghost","type:ice","type:normal","lore:fossil","arch:beetle","arch:stag-beetle",
              extra=["Gengar","Dewgong","Cloyster","Seel","Kabuto","Kabutops","Omanyte","Omastar","Scyther","Heracross","Paras","Parasect","Venonat","Venomoth","Eevee","Kangaskhan","Chansey","Porygon","Moltres","Zapdos","Dragonite","Dragonair","Pidgeot","Zubat","Golbat"]))
board("2026-11-23","mixed","Easy",[
  ("STEEL",1,"type:steel",["Klink","Beldum","Skarmory"],"Klink, Beldum and Skarmory are all Steel-types -- a clockwork gear, a floating iron ball and an armour-winged bird."),
  ("GROUND",1,"type:ground",["Hippopotas","Phanpy"],"Hippopotas and Phanpy are both pure Ground-types -- a sand-spouting hippo and a little elephant."),
  ("BUG",1,"type:bug",["Wurmple","Grubbin"],"Wurmple and Grubbin are both pure Bug-types -- a spiky red caterpillar and a mandibled grub."),
  ("DOLPHIN",3,"arch:dolphin",["Finizen"],"Finizen is the Dolphin Pokémon -- it swims in playful circles and uses its tail like a propeller."),
  ("WOODPECKER",3,"arch:woodpecker",["Pikipek"],"Pikipek is the Woodpecker Pokémon -- it drills into trees with its beak, up to sixteen pecks a second."),
], exclude=ex("type:steel","type:ground","type:bug","arch:dolphin","arch:woodpecker","arch:cetacean",
              extra=["Metang","Metagross","Klang","Klinklang","Lairon","Aron","Aggron","Bronzor","Bronzong","Corviknight","Donphan","Hippowdon","Vigoroth","Slaking","Silcoon","Cascoon","Beautifly","Dustox","Charjabug","Vikavolt","Cubone","Marowak","Trapinch","Skiploom","Aipom","Ambipom","Kricketot","Munchlax","Snorlax","Palafin","Wailmer","Wailord","Lanturn","Trumbeak","Toucannon","Skuntank","Zigzagoon","Linoone","Obstagoon","Starly","Pidove"]))


# ===== 4-week gap fill (nightly 2026-10-27): 11-24 Tue MEDIUM =====
board("2026-11-24","gen1","Medium",[
  ("FIRE",1,"type:fire",["Charmeleon","Ponyta"],"Charmeleon and Ponyta are the board's only Fire-types -- a flame-tailed lizard and a fiery-maned pony."),
  ("WATER",1,"type:water",["Seadra","Krabby","Shellder"],"Seadra, Krabby and Shellder are the board's only Water-types -- a spiny seahorse, a pincer-clacking crab and a tongue-lolling bivalve."),
  ("EGG",2,"sprite:egg",["Chansey"],"Look at Chansey's sprite -- a big egg sits in the pouch on its belly, which it hands out to hurt or tired people and Pokémon."),
  ("SPRINGS",2,"sprite:springs",["Hitmonlee"],"Hitmonlee's legs stretch and recoil like coiled springs -- the Pokédex says they extend to deliver kicks from long range."),
  ("SABRINA",3,"trainer:sabrina",["Mr. Mime","Venomoth"],"Saffron City Gym Leader Sabrina trains Mr. Mime and Venomoth (alongside Kadabra and Alakazam) in the Kanto games -- a psychic team."),
], exclude=ex("type:fire","type:water","trainer:sabrina",
              extra=["Kadabra","Alakazam","Abra","Exeggcute","Exeggutor","Hitmonchan","Kangaskhan","Chansey","Cloyster","Vulpix","Ninetales","Growlithe","Arcanine","Magmar","Flareon","Charmander","Charizard","Rapidash","Moltres","Hypno","Drowzee","Mew","Mewtwo","Jynx","Slowbro","Slowpoke","Starmie","Staryu","Butterfree","Parasect","Venonat","Machamp","Machoke","Machop","Mankey","Primeape","Poliwrath"]))
board("2026-11-24","mixed","Medium",[
  ("FIRE",1,"type:fire",["Darumaka","Delphox"],"Darumaka and Delphox are the board's only Fire-types -- a round, snowman-like daruma doll and a fire-wielding fox mage (Delphox is Fire/Psychic)."),
  ("FAIRY",1,"type:fairy",["Swirlix","Spritzee"],"Swirlix and Spritzee are the board's only Fairy-types -- a cotton-candy puff and a perfume-scented little songbird."),
  ("CLOUD",2,"sprite:cloud",["Landorus","Thundurus"],"Look at the sprites -- Landorus and Thundurus both trail a billowing cloud in place of legs, like the other Forces of Nature."),
  ("PEARL",2,"sprite:pearl",["Clamperl"],"Clamperl is a blue bivalve with a pearl inside its shell -- it's said to sometimes form a rare Pink or White pearl."),
  ("CROC",3,"arch:crocodile",["Totodile","Sandile"],"Totodile is a big-jawed baby crocodile and Sandile a desert crocodile that hides under the sand with only its eyes showing -- both are crocodilians."),
], exclude=ex("type:fire","type:fairy","arch:crocodile","arch:alligator","sprite:pearl",
              extra=["Tornadus","Enamorus","Altaria","Swablu","Drifblim","Drifloon","Gorebyss","Huntail","Shellder","Cloyster","Krookodile","Krokorok","Feraligatr","Croconaw","Reuniclus","Vanilluxe","Vanillish","Cryogonal","Quilava","Typhlosion","Braixen","Fennekin","Emboar","Darmanitan","Torkoal","Cacturne","Hippowdon","Sandslash","Gastrodon","Mudkip","Sylveon","Kirlia","Togekiss","Togepi","Clefairy","Jigglypuff","Clefable","Wigglytuff","Gardevoir","Mimikyu","Whimsicott","Comfey","Cutiefly"]))


# ===== 4-week gap fill (nightly 2026-10-28): 11-25 Wed CHALLENGING =====
board("2026-11-25","gen1","Challenging",[
  ("PSYCHIC",1,"type:psychic",["Hypno","Mewtwo","Abra"],"Hypno, Mewtwo and Abra are the board's only Psychic-types -- a pendulum-swinging hypnotist, a genetically engineered powerhouse and a sleepy teleporter."),
  ("RHINO",3,"arch:rhino",["Rhyhorn"],"Rhyhorn is the Spikes Pokémon, based on a rhinoceros -- a heavily armoured charger with a drill-like horn on its nose."),
  ("BIRD",3,"arch:bird",["Pidgey","Spearow"],"Pidgey is a small tan songbird and Spearow a fierce little sparrow-like bird -- both are ordinary real-world-style birds."),
  ("SERPENT",3,"arch:serpent",["Ekans","Dragonair"],"Ekans is based on a cobra and Dragonair on a Chinese serpent-dragon -- both are long, scaled, limbless serpents."),
  ("BLADES",2,"sprite:scythe-arms",["Scyther"],"Look at the sprite -- Scyther's forearms are a pair of long, curved scythe blades, which it swings with lightning speed."),
], exclude=ex("type:psychic","arch:rhino","arch:serpent","arch:snake","arch:bird","sprite:scythe-arms",
              extra=["Rhydon","Arbok","Gyarados","Onix","Dratini","Dragonite","Pinsir","Kabutops","Mew","Kangaskhan","Seel","Gastly","Haunter","Gengar","Kadabra","Alakazam","Drowzee","Starmie","Slowbro","Slowpoke","Exeggutor","Exeggcute","Magneton","Electrode","Golem","Graveler","Snorlax","Farfetch'd","Doduo","Dodrio","Zapdos","Moltres","Articuno","Pidgeotto","Pidgeot","Fearow","Aerodactyl","Charizard","Butterfree"]))
board("2026-11-25","mixed","Challenging",[
  ("FIGHTING",1,"type:fighting",["Falinks","Kubfu"],"Falinks and Kubfu are the board's only Fighting-types -- a six-trooper phalanx and a kung-fu bear cub training for its Urshifu evolution."),
  ("SPIDER",3,"arch:spider",["Joltik","Tarountula","Araquanid"],"Joltik clings to bigger Pokémon to sap their static, Tarountula is a little yarn-ball tarantula and Araquanid a water-bubble-helmeted spider -- all three are spiders."),
  ("SHARK",3,"arch:shark",["Gible","Frigibax"],"Gible is the Land Shark Pokémon and Frigibax the Ice Fin Pokémon -- both are small dragons with shark fins and jaws."),
  ("LION",3,"arch:lion",["Pyroar"],"Pyroar is the Royal Pokémon, based on a lion -- the male's flaming mane is its pride."),
  ("DRUM",2,"sprite:log-drum",["Rillaboom"],"Look at the sprite -- Rillaboom is a gorilla drummer, carrying a big log drum whose beats it uses to command its forest."),
], exclude=ex("type:fighting","arch:spider","arch:arachnid","arch:shark","arch:lion","sprite:log-drum",
              extra=["Ariados","Spinarak","Galvantula","Dewpider","Spidops","Sharpedo","Carvanha","Garchomp","Baxcalibur","Gabite","Grookey","Thwackey","Litleo","Solgaleo","Urshifu","Dracovish","Arctovish","Surskit","Masquerain"]))


# ===== catch-up gap fill (nightly 2026-11-06): 11-26 Thu HARD =====
board("2026-11-26","gen1","Hard",[
  ("DAMP",5,"ability:damp",["Golduck","Poliwag","Poliwhirl"],"All three have the Ability Damp, which stops anyone on the field from using self-destructing moves like Explosion."),
  ("PACHYDERM",4,"arch:pachyderm",["Nidoking","Nidoqueen"],"Nidoking and Nidoqueen are the armoured, thick-skinned royals of the Nidoran line -- big, tough-hided beasts in the mould of the pachyderms (rhinos and elephants)."),
  ("TAPIR",3,"arch:tapir",["Drowzee"],"Drowzee is based on a tapir, and on the baku, the Japanese dream-eating tapir spirit -- hence its trunk-like snout and its taste for dreams."),
  ("CRAB",3,"arch:crab",["Kingler"],"Kingler is the Pincer Pokémon, a crab with one huge, crushing claw."),
  ("FOX",3,"arch:fox",["Eevee","Ninetales"],"Eevee has a fox's big ears, bushy tail and fluffy ruff, and Ninetales is the legendary nine-tailed fox -- inspired by the kitsune of Japanese folklore. Both are fox-based."),  # QA 2026-11-14: Kadabra-as-fox too much of a stretch -> Ninetales
], exclude=ex("ability:damp","arch:pachyderm","arch:tapir","arch:crab","arch:fox",
              extra=["Psyduck","Poliwrath","Parasect","Paras","Politoed","Raichu","Cubone","Rhyhorn","Rhydon","Goldeen","Nidoran♀","Nidorina","Nidoran♂","Nidorino","Hypno","Krabby","Abra","Kadabra","Alakazam","Vulpix","Jolteon","Flareon","Vaporeon","Growlithe","Arcanine","Pikachu","Electabuzz","Tauros","Mew","Mewtwo","Ponyta"]))
board("2026-11-26","mixed","Hard",[
  ("RAPTOR",4,"arch:raptor",["Staravia","Rufflet"],"Staravia (a starling-eagle hybrid) and Rufflet (the Eaglet Pokémon) are both birds of prey -- raptors."),
  ("TRACE",5,"ability:trace",["Porygon2","Ralts","Gardevoir"],"All three have the Ability Trace, which copies the Ability of the opposing Pokémon the moment they enter battle."),
  ("SCORPION",3,"arch:scorpion",["Gligar","Skorupi"],"Gligar is a flying scorpion with a stinging tail, and Skorupi the Scorpion Pokémon with its poison-tipped pincers -- both are scorpions."),
  ("PENGUIN",3,"arch:penguin",["Piplup"],"Piplup is the Penguin Pokémon, a proud little emperor penguin."),
  ("ZEBRA",3,"arch:zebra",["Blitzle"],"Blitzle is based on a zebra -- a black mane and a striped, lightning-charged coat."),
], exclude=ex("ability:trace","arch:raptor","arch:scorpion","arch:penguin","arch:zebra","arch:bird",
              extra=["Kirlia","Gallade","Porygon","Porygon-Z","Prinplup","Empoleon","Zebstrika","Staraptor","Starly","Braviary","Talonflame","Fletchinder","Fletchling","Skarmory","Gliscor","Drapion","Eiscue","Hawlucha","Pidgeot","Fearow","Honchkrow","Decidueye","Corviknight","Mandibuzz","Vullaby","Swellow","Unfezant","Xatu"]))

# ===== catch-up gap fill (nightly 2026-11-06): 11-27 Fri HARD =====
board("2026-11-27","gen1","Hard",[
  ("OWN-TEMPO",5,"ability:own-tempo",["Slowpoke","Lickitung"],"Both have the Ability Own Tempo, which makes them immune to confusion."),
  ("SIMIAN",4,"arch:primate",["Mankey","Machop"],"Simians are monkeys and apes -- Mankey is a pig-nosed monkey and Machop a strong, ape-like fighter."),
  ("GRUB",3,"arch:caterpillar",["Caterpie","Weedle"],"Caterpie and Weedle are the two bug-larva Pokémon of Kanto -- a green caterpillar and a hairy stinging one, both grubs."),
  ("FELINE",3,"arch:feline",["Meowth","Mew"],"Meowth is a house cat with a lucky-charm coin on its forehead, and Mew a playful, floating kitten -- both are cat-like."),
  ("ARMADILLO",3,"arch:armadillo",["Sandshrew"],"Sandshrew is based on a pangolin or armadillo, curling into a hard-shelled ball when threatened."),
], exclude=ex("ability:own-tempo","arch:primate","arch:caterpillar","arch:feline","arch:armadillo","arch:pangolin",
              extra=["Slowbro","Slowking","Primeape","Machoke","Machamp","Metapod","Kakuna","Butterfree","Beedrill","Persian","Sandslash","Mewtwo","Eevee","Jolteon","Flareon","Vaporeon","Cubone","Marowak","Golduck","Psyduck","Snorlax","Kangaskhan","Clefairy","Hitmonchan","Hitmonlee","Venonat","Paras","Parasect","Tauros","Vulpix","Ninetales","Growlithe","Arcanine"]))
# moved 2026-11-27 -> 2026-12-19 (owner QA 2026-11-14: "needs to move to brutal")
board("2026-12-19","mixed","Brutal",[
  ("TANGLED-FEET",5,"ability:tangled-feet",["Spinda","Chatot","Flamigo"],"All three have the Ability Tangled Feet, which raises their evasion while they are confused."),
  ("WOODLOUSE",4,"arch:isopod",["Golisopod"],"Golisopod is based on an isopod (a giant pill-bug/sea slater) -- the crustacean cousin of the woodlouse."),
  ("PARLIAMENT",3,"arch:owl",["Hoothoot","Rowlet"],"A group of owls is called a parliament -- Hoothoot is a classic owl standing on one foot, and Rowlet a round little owl chick."),
  ("BOAR",3,"arch:boar",["Swinub","Oinkologne"],"Swinub is a tiny wild-boar piglet and Oinkologne a bigger, scent-spraying pig -- both are swine/boar-based."),
  ("DROMEDARY",3,"arch:camelid",["Numel"],"Numel is based on a camel, and its hump holds volcanic magma instead of water."),
], exclude=ex("ability:tangled-feet","arch:isopod","arch:owl","arch:boar","arch:camelid","arch:pig",
              extra=["Mr. Rime","Mr. Mime","Noctowl","Dartrix","Decidueye","Mamoswine","Piloswine","Camerupt","Wimpod","Pignite","Emboar","Tepig","Bouffalant","Miltank","Tauros","Wooloo","Lechonk","Mudsdale","Stantler","Wyrdeer","Girafarig","Hoppip","Natu","Xatu","Delibird","Farigiraf","Dodrio","Swanna","Ducklett","Kricketune","Slither Wing"]))


# ===== gap fill (nightly 2026-11-14 run 3): 11-28 Sat BRUTAL =====
board("2026-11-28","gen1","Brutal",[
  ("TRADE",5,"evo:trade",["Kadabra","Machoke","Graveler"],"Kadabra, Machoke and Graveler only evolve when they're traded to another player -- into Alakazam, Machamp and Golem."),
  ("ERIKA",3,"trainer:erika",["Vileplume","Weepinbell","Tangela"],"Celadon City Gym Leader Erika, the nature-loving Grass specialist, uses Vileplume and Tangela in Red and Blue, and Weepinbell in Pokémon Yellow."),
  ("POISON",1,"type:poison",["Vileplume","Weepinbell","Venonat"],"Weepinbell and Vileplume are Grass/Poison and Venonat is Bug/Poison -- the board's only Poison-types."),
  # QA 2026-11-14 (owner): Gengar removed -- it evolves from a trade, so it muddied the TRADE clue.
  # Replaced with Venonat (another Poison); HYPNOSIS dropped (Poliwrath stays covered by STONE).
  ("STONE",5,"evo:stone",["Vileplume","Poliwrath","Arcanine"],"Each was evolved with an evolution stone: Vileplume from Gloom with a Leaf Stone, Poliwrath from Poliwhirl with a Water Stone, and Arcanine from Growlithe with a Fire Stone."),
], exclude=["Gengar","Gastly","Haunter","Drowzee","Hypno","Poliwag","Poliwhirl","Exeggcute","Exeggutor","Victreebel","Gloom","Golem","Alakazam","Machamp",
            "Ninetales","Clefable","Wigglytuff","Nidoqueen","Nidoking","Starmie","Cloyster","Raichu","Vaporeon","Jolteon","Flareon","Geodude","Onix","Growlithe","Seaking"],
  hints={"Kadabra":("SPOON",2,"Kadabra always grips a silver spoon, which amplifies the psychic alpha waves it gives off."),
         "Machoke":("MOVERS",3,"Machoke loves heavy work -- the Pokédex says it is often hired to help people move house."),
         "Graveler":("ROLLING",3,"Graveler is a living boulder with four stubby arms that rolls down mountain paths, eating rocks as it goes."),
         "Vileplume":("PETALS",2,"Vileplume carries some of the largest petals in the world, which scatter clouds of toxic pollen."),
         "Weepinbell":("HOOK",2,"Weepinbell hangs from branches by the hook on its head, with a wide mouth for swallowing bugs."),
         "Tangela":("BOOTS",2,"Tangela's body is hidden under a mass of blue vines -- only its eyes and little red boots poke out."),
         "Venonat":("RADAR",2,"Venonat's two big red eyes are actually clusters of countless tiny eyes that act like radar, letting it spot prey in total darkness."),
         "Poliwrath":("SWIRL",2,"Poliwrath has its family's tell-tale swirl on its belly -- now on a muscular, swimming-champion body."),
         "Arcanine":("MANE",2,"Arcanine's thick, flowing mane and tiger stripes make it look like a regal Chinese guardian lion.")})
board("2026-11-28","mixed","Brutal",[
  ("SHINOBI",4,"job:ninja",["Greninja","Ninjask","Accelgor"],"Shinobi is the Japanese word for a ninja, and all three are styled as ninja: Greninja is the Ninja Pokémon, hurling shuriken made of water; Ninjask moves so fast it seems to vanish; and Accelgor wears a ninja's mask and wraps."),
  ("KNIGHT",3,"job:knight",["Escavalier","Sirfetch'd","Gallade"],"Each is a knight: Escavalier is the Cavalry Pokémon, jousting with lance arms in borrowed armour; Sirfetch'd carries a leek lance and shield like a chivalrous warrior; and Gallade is the Blade Pokémon, a courteous swordsman sworn to protect."),
  ("SWAP",5,"evo:swap-trade",["Accelgor","Escavalier"],"These two evolve by being traded FOR EACH OTHER: Karrablast steals Shelmet's shell and becomes the armoured Escavalier, while the freed Shelmet sheds its shell and becomes the speedy Accelgor."),
  ("SHARPNESS",5,"ability:sharpness",["Gallade","Veluza","Kleavor"],"Gallade, Veluza and Kleavor can have the Ability Sharpness, which powers up their slicing moves (like Psycho Cut, Aqua Cutter and Stone Axe) by 50%."),
  ("TONGUE",2,"sprite:tongue",["Greninja","Heatmor"],"Look at the sprites: Greninja wears its long pink tongue wrapped round its neck like a scarf, and Heatmor's long tongue flicks out of its snout like a flame."),
], exclude=["Froakie","Frogadier","Nincada","Shedinja","Shelmet","Karrablast","Dragapult","Drakloak","Dreepy","Bisharp","Kingambit","Pawniard","Aegislash","Doublade","Honedge",
            "Corviknight","Corvisquire","Rookidee","Zacian","Zamazenta","Cobalion","Terrakion","Virizion","Keldeo","Samurott","Dewott","Oshawott","Ceruledge","Armarouge","Lucario",
            "Farfetch'd","Gardevoir","Kirlia","Ralts","Kartana","Lickitung","Lickilicky","Shellder","Haunter","Kecleon","Banette","Gengar","Alakazam","Machamp","Golem","Politoed","Slowking","Steelix","Scizor","Kingdra","Porygon2","Rhyperior","Electivire","Magmortar","Porygon-Z","Dusknoir","Milotic","Huntail","Gorebyss","Gigalith","Conkeldurr","Aromatisse","Slurpuff","Trevenant","Gourgeist","Hawlucha","Sneasel","Weavile","Zoroark","Bastiodon","Durant","Electrike","Trapinch","Klinklang","Corphish"],
  hints={"Greninja":("SHURIKEN",3,"Greninja hurls throwing stars made of compressed water -- its signature move is Water Shuriken."),
         "Ninjask":("FAST",3,"Ninjask is one of the fastest Pokémon of all -- it moves so quickly it seems invisible, and you can hear its cry but not see it."),
         "Accelgor":("WRAPS",2,"Accelgor's body is bound in mummy-like wraps to stop it drying out, with a mask like a ninja's."),
         "Escavalier":("LANCE",2,"Escavalier charges with two lance-shaped arms, wearing the shell it took from Shelmet as armour."),
         "Sirfetch'd":("LEEK",2,"Sirfetch'd wields a giant leek as a lance and a leek leaf as a shield."),
         "Gallade":("ELBOWS",2,"Gallade extends sharp swords from its elbows to fight."),
         "Veluza":("FISH",3,"Veluza is a sleek, sword-shaped fish that sheds its own flesh to sharpen its mind."),
         "Kleavor":("AXE",2,"Kleavor's arms are heavy stone axes, chipped from the rock it lives on."),
         "Heatmor":("CHIMNEY",2,"Heatmor's tail has a hole like a chimney, sucking in air to fuel the fire on its tongue.")})

# ===== 11-29 Sun : EVIL =====
board("2026-11-29","gen1","Evil",[
  ("FIRST",4,"lore:firsts",["Bulbasaur","Rhydon","Porygon"],"Three famous firsts: Bulbasaur is #001 in the National Pokédex, Rhydon was the very first Pokémon ever designed, and Porygon is the first man-made Pokémon, built from computer code."),
  ("TRI-ATTACK",4,"move:tri-attack",["Dodrio","Porygon"],"Both learn the move Tri Attack as they level up -- fitting for three-headed Dodrio, and for angular Porygon, which fires its triangle of fire, ice and electricity."),
  ("HP",5,"stat:hp",["Snorlax","Wigglytuff","Vaporeon"],"These three have the highest base HP on the board -- Snorlax 160, Wigglytuff 140 and Vaporeon 130 -- built to soak up hits."),
  ("BRUNO",4,"trainer:bruno",["Hitmonchan","Machamp"],"Bruno, the fighting master of the Kanto Elite Four, battles with Hitmonchan and Machamp (alongside two Onix and Hitmonlee)."),
  ("ASH",3,"trainer:ash",["Bulbasaur","Snorlax"],"Both joined Ash Ketchum's team in the anime: his loyal Bulbasaur from Cerulean's hidden village, and the big, sleepy Snorlax he caught in the Orange Islands."),
], exclude=["Chansey","Lapras","Jigglypuff","Doduo","Dugtrio","Magnemite","Magneton","Pikachu","Mew","Mewtwo","Charmander","Squirtle","Onix","Hitmonlee",
            "Charizard","Kingler","Krabby","Muk","Tauros","Butterfree","Pidgeotto","Pidgeot","Caterpie","Metapod","Primeape","Ivysaur","Venusaur","Kangaskhan","Machop","Machoke","Diglett","Mankey"],
  hints={"Bulbasaur":("SEED",2,"Bulbasaur carries a plant seed on its back from birth, and it grows bigger as Bulbasaur does."),
         "Rhydon":("HORN",2,"Rhydon has a drill-like horn on its snout, strong enough to shatter boulders."),
         "Porygon":("DIGITAL",3,"Porygon is made entirely of computer code, and can travel through cyberspace."),
         "Dodrio":("HEADS",2,"Dodrio has three heads -- the Pokédex says one feels joy, one sorrow and one anger."),
         "Snorlax":("SLEEPY",3,"Snorlax spends its days eating and sleeping, often blocking roads while it naps."),
         "Wigglytuff":("BALLOON",2,"Wigglytuff's body is so soft and stretchy that it can inflate like a balloon."),
         "Vaporeon":("FINS",2,"Vaporeon has a mermaid-like tail fin and frilled fins around its head."),
         "Rapidash":("MANE",2,"Rapidash gallops at 150 mph with its fiery mane streaming behind it."),
         "Machamp":("FOUR",2,"Machamp's four muscular arms can throw 500 punches a second.")})
board("2026-11-29","mixed","Evil",[
  ("MOMOTARO",4,"lore:momotaro",["Okidogi","Munkidori","Fezandipiti"],"In the Japanese folk tale of Momotarō, the peach boy is joined by a dog, a monkey and a pheasant -- the Loyal Three Okidogi, Munkidori and Fezandipiti are those companions, recast in Kitakami's legend as Ogerpon's foes."),
  ("FRISK",5,"ability:frisk",["Munkidori","Furret"],"Both can have the Ability Frisk, which lets them peek at the opposing Pokémon's held item the moment they enter battle."),
  ("TECHNICIAN",5,"ability:technician",["Fezandipiti","Cinccino","Kricketune"],"All three can have the Ability Technician, which powers up their weaker moves (60 power or less) by 50%."),
  ("MUSICIAN",3,"job:musician",["Kricketune","Meloetta","Primarina"],"All three are musicians: Kricketune plays its arms like a violin, Meloetta is the Melody Pokémon whose songs move people's hearts, and Primarina is a pop-diva soloist who sings to shape its water balloons."),
  ("GENDERLESS",5,"gender:genderless",["Meloetta","Golett"],"Neither has a gender -- Meloetta is a mythical Pokémon, and Golett is an ancient clay automaton built by a lost civilisation. Every other Pokémon here can be male or female."),
], exclude=sorted(set(["Ogerpon","Rillaboom","Grookey","Thwackey","Brionne","Popplio","Jigglypuff","Wigglytuff","Exploud","Loudred","Whismur","Kricketot",
            "Chatot","Chimecho","Chingling","Kommo-o","Toxel","Toxtricity","Maschiff","Mabosstiff","Meowth","Persian","Mr. Mime","Scyther","Scizor","Smeargle","Hitmontop","Breloom","Roserade","Ambipom",
            "Mime Jr.","Minccino","Marshadow","Clobbopus","Grapploct","Maushold","Aipom","Mankey","Primeape","Infernape","Chimchar","Monferno","Pansage","Pansear","Panpour",
            "Simisage","Simisear","Simipour","Passimian","Oranguru","Sentret","Yanma","Stantler","Shuppet","Banette","Duskull","Dusclops","Yanmega","Dusknoir","Gothita",
            "Gothorita","Gothitelle","Phantump","Trevenant","Pumpkaboo","Gourgeist","Noibat","Noivern","Orbeetle","Impidimp","Morgrem","Grimmsnarl","Wyrdeer","Flittle","Espathra",
            "Golurk","Kingler","Yamper","Boltund","Houndstone","Greavard","Rockruff","Lycanroc","Mightyena","Poochyena","Shiftry","Nuzleaf","Lillipup","Herdier","Stoutland","Growlithe","Arcanine","Snubbull","Granbull","Furfrou","Electrike","Manectric"]+[n for n,r in FACTS.items() if r["gender"]=="genderless"])-{"Meloetta","Golett"}),
  hints={"Okidogi":("COLLAR",2,"Okidogi wears a spiky, glowing toxic chain round its neck like a collar."),
         "Munkidori":("MONKEY",3,"Munkidori is a small, fluffy monkey that uses its toxic chain to fill foes with dread."),
         "Fezandipiti":("PHEASANT",3,"Fezandipiti is a gorgeous pheasant whose bright feathers and toxic chain charm everyone around it."),
         "Furret":("LONG",2,"Furret's body is so long and thin that it can slip into burrows other Pokémon can't follow it into."),
         "Cinccino":("SCARF",2,"Cinccino's white fur wraps round its body like a fluffy scarf, coated in an oil that repels dust."),
         "Kricketune":("VIOLIN",2,"Kricketune's arms are shaped like violin bows, and it plays its body to make melodies."),
         "Meloetta":("SONG",3,"Meloetta is the Melody Pokémon -- its singing can move hearts and even change its own form."),
         "Primarina":("SIREN",3,"Primarina is a sea-lion siren -- its singing controls the water balloons it uses in battle."),
         "Golett":("CLAY",2,"Golett is made of clay, an ancient automaton said to be built to protect people and Pokémon.")})

# ===== 11-30 Mon : EASY =====
board("2026-11-30","gen1","Easy",[
  ("GRASS",1,"type:grass",["Ivysaur","Bellsprout","Exeggcute"],"Ivysaur, Bellsprout and Exeggcute are the board's only Grass-types -- a budding seed-dinosaur, a bell-headed flycatcher plant and a clutch of six seeds."),
  ("ELECTRIC",1,"type:electric",["Pikachu","Jolteon"],"Pikachu and Jolteon are the board's only Electric-types -- the electric mouse mascot and Eevee's spiky, crackling Thunder Stone evolution."),
  ("ROCK",1,"type:rock",["Omanyte","Geodude"],"Omanyte (Rock/Water) and Geodude (Rock/Ground) are the board's only Rock-types -- a fossil ammonite and a living boulder."),
  ("GEM",2,"sprite:gem",["Starmie","Persian"],"Look at the sprites: Starmie has a glittering red jewel at its core, and Persian a red gem set in its forehead."),
], exclude=["Staryu","Meowth"],
  hints={"Ivysaur":("BUD",2,"Ivysaur has a big pink flower bud on its back that's about to bloom."),
         "Bellsprout":("THIN",2,"Bellsprout has a skinny, stalk-thin body topped by a bell-shaped head."),
         "Exeggcute":("SIX",2,"Exeggcute is a cluster of six egg-like seeds that talk to each other by telepathy."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in the red pouches on its cheeks."),
         "Jolteon":("NEEDLES",2,"Jolteon's fur bristles into sharp, needle-like spikes when it's charged up."),
         "Omanyte":("SPIRAL",2,"Omanyte hides its soft body in a spiral shell -- it's revived from a fossil."),
         "Geodude":("BOULDER",2,"Geodude is a round boulder with two strong arms and no legs."),
         "Starmie":("SPIN",3,"Starmie spins its star-shaped body like a propeller to swim through the sea."),
         "Persian":("ELEGANT",3,"Persian is a sleek, elegant cat -- proud, fussy and famously hard to tame.")})
board("2026-11-30","mixed","Easy",[
  ("DARK",1,"type:dark",["Sneasel","Nickit","Umbreon"],"Sneasel (Dark/Ice), Nickit and Umbreon are the board's only Dark-types -- a sly claw-thief, a sneaky fox cub and the moonlight eeveelution."),
  ("FLYING",1,"type:flying",["Hoppip","Swablu"],"Hoppip (Grass/Flying) and Swablu (Normal/Flying) are the board's only Flying-types -- a dandelion puff that drifts on the breeze and a little bird with cotton-cloud wings."),
  ("DRAGON",1,"type:dragon",["Axew","Dreepy"],"Axew and Dreepy (Dragon/Ghost) are the board's only Dragon-types -- a tusked little dragon and the ghost of an ancient one."),
  ("CANDLE",2,"object:candle",["Litwick"],"Litwick is a living candle -- its flame glows by burning the life energy of anyone it lures close."),
  ("ICE-CREAM",2,"food:ice-cream",["Vanillite"],"Vanillite is a scoop of soft-serve ice cream on an icicle cone, said to have formed from snow."),
], exclude=["Lampent","Chandelure","Vanillish","Vanilluxe","Alcremie","Milcery","Swirlix","Slurpuff","Sinistea","Polteageist"],
  hints={"Sneasel":("CLAWS",2,"Sneasel has long, hooked claws for climbing trees and snatching eggs from nests."),
         "Nickit":("TAIL",2,"Nickit sweeps away its own footprints with its big, bushy tail."),
         "Umbreon":("RINGS",2,"Umbreon's black fur is marked with yellow rings that glow in the dark."),
         "Hoppip":("LEAVES",2,"Hoppip floats on the wind using the three round leaves on its head."),
         "Swablu":("COTTON",2,"Swablu's wings are like fluffy tufts of cotton -- it loves to perch on people's heads."),
         "Axew":("TUSKS",2,"Axew's tusks grow back sharper and stronger every time they break."),
         "Dreepy":("SPIRIT",3,"Dreepy is the restless spirit of a dragon that lived in the sea long ago."),
         "Litwick":("FLAME",2,"Litwick's head flame burns brighter when it absorbs life energy."),
         "Vanillite":("SCOOP",2,"Vanillite looks like a little scoop of soft-serve on an icicle base.")})

# ===== 12-01 Tue : MEDIUM =====
# moved 2026-12-01 -> 2026-12-16 (owner QA 2026-11-14: "move to a next challenging day")
board("2026-12-16","gen1","Challenging",[
  ("GROUND",1,"type:ground",["Cubone","Diglett"],"Cubone and Diglett are the board's only Ground-types -- a lonely bone-wielder and a little mole that never leaves the soil."),
  ("ICE",1,"type:ice",["Dewgong","Articuno"],"Dewgong (Water/Ice) and Articuno (Ice/Flying) are the board's only Ice-types."),
  ("MISTY",3,"trainer:misty",["Psyduck","Goldeen","Horsea","Staryu"],"Misty, Cerulean City's Water-type Gym Leader, travelled with Psyduck, Goldeen, Horsea and Staryu in the anime -- and battles with Staryu in the games."),
  ("SINGER",3,"job:singer",["Jigglypuff"],"Jigglypuff is the board's singer -- its lullaby sends everyone to sleep, and in the anime it gets furious when its audience dozes off."),
  ("UNICORN",2,"sprite:single-horn",["Dewgong","Goldeen"],"Look at the sprites: like a unicorn, each has a single horn -- a small white one on Dewgong's forehead, and a long, sharp one on Goldeen's head."),
], exclude=["Starmie","Poliwag","Poliwhirl","Poliwrath","Gyarados","Seaking","Wigglytuff","Lapras","Clefairy","Clefable","Chansey","Jynx",
            "Rhyhorn","Rhydon","Nidoking","Nidorino","Nidoran♂","Rapidash","Ponyta","Tauros","Weedle","Marowak","Dugtrio","Seel"],
  hints={"Cubone":("SKULL",2,"Cubone wears the skull of its late mother as a helmet."),
         "Diglett":("SOIL",3,"Diglett lives underground and only ever pokes its head up out of the soil."),
         "Dewgong":("BLUBBER",3,"Dewgong's thick blubber keeps it warm in freezing seas."),
         "Articuno":("BIRD",3,"Articuno is a legendary bird of ice whose wing-beats chill the air and make it snow."),
         "Psyduck":("HEADACHE",3,"Psyduck always has a headache -- when it gets bad enough, it unleashes psychic powers."),
         "Goldeen":("FINS",2,"Goldeen's flowing fins look like a ball gown -- it's called the Water Queen."),
         "Horsea":("INK",3,"Horsea squirts ink from its snout to escape predators."),
         "Staryu":("CORE",2,"Staryu's red core glows -- it can regrow any lost limb as long as the core survives."),
         "Jigglypuff":("LULLABY",3,"Jigglypuff sings a soothing lullaby that sends anyone who hears it to sleep.")})
board("2026-12-01","mixed","Medium",[
  ("STEEL",1,"type:steel",["Tinkatink","Varoom","Klefki"],"Tinkatink (Fairy/Steel), Varoom (Steel/Poison) and Klefki (Steel/Fairy) are the board's only Steel-types."),
  ("BUG",1,"type:bug",["Nymble","Dewpider"],"Nymble and Dewpider (Water/Bug) are the board's only Bug-types -- a hopping grasshopper and a little diving spider."),
  ("NURSE",3,"job:nurse",["Audino","Blissey"],"Both are Pokémon Center nurses: Audino assists Nurse Joy in Unova, and Blissey (Chansey's evolution) works alongside her in Johto and beyond."),
  ("POKEBALL",2,"object:pokeball",["Foongus","Amoonguss"],"Look at their caps: Foongus and Amoonguss are mushrooms patterned like Poké Balls -- a disguise they use to lure Pokémon and trainers close."),
], exclude=["Voltorb","Electrode","Chansey","Happiny","Comfey","Alomomola","Indeedee","Tinkatuff","Tinkaton","Revavroom"],
  hints={"Tinkatink":("HAMMER",2,"Tinkatink swings a little hammer it forged itself from scrap metal."),
         "Varoom":("ENGINE",2,"Varoom is a living car engine -- it revs its exhaust pipes to scare off foes."),
         "Klefki":("KEYS",2,"Klefki is a little key ring that collects keys and never lets go of one it likes."),
         "Nymble":("HOPPER",3,"Nymble is a little grasshopper that springs on its prey with its powerful hind legs."),
         "Dewpider":("HELMET",2,"Dewpider wears a helmet-like bubble of water on its head so it can breathe when it comes up on land."),
         "Audino":("EARS",2,"Audino's curly ear-feelers can listen to a heartbeat to check how someone is feeling."),
         "Blissey":("EGG",2,"Blissey carries a precious egg in its belly pouch, which it shares with the sick."),
         "Foongus":("DECOY",3,"Foongus's Poké Ball-patterned cap is a decoy -- anyone who reaches for it gets a puff of poison spores."),
         "Amoonguss":("SPORES",3,"Amoonguss waves its Poké Ball-patterned arm-caps to lure prey, then blasts them with spores.")})

# ===== 12-02 Wed : CHALLENGING =====
board("2026-12-02","gen1","Challenging",[
  ("FAIRY",1,"type:fairy",["Clefable","Mr. Mime"],"Clefable and Mr. Mime (Psychic/Fairy) are the board's only Fairy-types."),
  ("SHELL",2,"sprite:shell",["Cloyster","Blastoise","Omastar","Kabuto"],"Look at the sprites: each lives in a hard shell -- Cloyster's spiky clam, Blastoise's cannon-fitted turtle shell, and the fossil shells of Omastar and Kabuto."),
  ("PUNCH",4,"move:elemental-punch",["Jynx","Electabuzz","Magmar"],"Each learns its own elemental punch as it levels up: Jynx gets Ice Punch, Electabuzz Thunder Punch and Magmar Fire Punch."),
], exclude=["Shellder","Slowbro","Slowpoke","Kabutops","Omanyte","Squirtle","Wartortle","Krabby","Kingler","Lapras","Metapod","Kakuna","Dewgong",
            "Hitmonchan","Hitmonlee","Machop","Machoke","Machamp","Primeape","Mankey","Poliwrath"],
  hints={"Clefable":("MOON",3,"Clefable lives on quiet mountains and is said to dance in the moonlight."),
         "Mr. Mime":("WALLS",3,"Mr. Mime mimes invisible walls so convincingly that they become real barriers."),
         "Cloyster":("SPIKES",2,"Cloyster's shell is covered in spikes and is said to be harder than diamond."),
         "Blastoise":("CANNONS",2,"Blastoise fires powerful jets of water from the cannons on its shell."),
         "Omastar":("FOSSIL",3,"Omastar is an ancient fossil Pokémon -- its shell grew so heavy that it could no longer hunt, and it died out."),
         "Kabuto":("EYES",2,"Kabuto peers out with glowing eyes from under its domed fossil shell."),
         "Jynx":("LIPS",2,"Jynx has big, pouting lips -- and sways as if dancing when it walks."),
         "Electabuzz":("STRIPES",2,"Electabuzz has tiger-like black stripes on its yellow body."),
         "Magmar":("FIREBALL",2,"Magmar's body is wreathed in flames, like a walking fireball.")})
board("2026-12-02","mixed","Challenging",[
  ("GHOST",1,"type:ghost",["Mimikyu","Phantump","Dhelmise"],"Mimikyu (Ghost/Fairy), Phantump (Ghost/Grass) and Dhelmise (Ghost/Grass) are the board's only Ghost-types."),
  ("TREE",2,"object:tree",["Phantump","Sudowoodo"],"Both look like trees: Phantump is a spirit living in an old tree stump, and Sudowoodo disguises itself as a tree to avoid being attacked."),
  # QA 2026-11-14 (owner): merged BREAD x1 + FRUIT x2 into FOOD x3.
  ("FOOD",3,"food:food",["Applin","Smoliv","Dachsbun"],"A snack plate: Applin is a tiny dragon living inside a real apple, Smoliv grows a fresh olive on its head, and Dachsbun is a dog baked like bread, with fur like a golden crust."),
  ("COURIER",3,"job:delivery",["Pelipper","Delibird"],"Both make deliveries: Pelipper carries mail and small Pokémon in its huge bill (it runs the post in Pokémon Mystery Dungeon), and Delibird carries food in its tail to share, attacking with Present."),
], exclude=["Trevenant","Exeggutor","Tropius","Bonsly","Torterra","Grotle","Abomasnow","Snover","Brambleghast","Bramblin","Arboliva","Dolliv","Smoliv","Seedot","Nuzleaf","Shiftry",
            "Flapple","Appletun","Dipplin","Hydrapple","Cherubi","Cherrim","Bounsweet","Steenee","Tsareena","Exeggcute","Wingull","Corviknight","Corvisquire","Rookidee","Fidough","Sinistea","Polteageist","Gourgeist","Pumpkaboo"],
  hints={"Mimikyu":("SHEET",2,"Mimikyu hides under a homemade Pikachu-costume sheet -- no one has seen what's underneath."),
         "Phantump":("TWIGS",2,"Phantump is a lost spirit possessing an old tree stump, with little twigs for horns."),
         "Dhelmise":("ANCHOR",2,"Dhelmise is a ghostly seaweed clinging to a ship's anchor, which it swings at foes."),
         "Sudowoodo":("FAKE",3,"Sudowoodo pretends to be a tree -- but it's really a Rock-type that hates water."),
         "Applin":("WORM",3,"Applin is a tiny dragon living inside an apple, and it hardly ever comes out."),
         "Smoliv":("OIL",3,"Smoliv squirts a bitter-tasting oil from its head to drive off attackers."),
         "Pelipper":("BEAK",2,"Pelipper carries smaller Pokémon and eggs around in its huge, pouch-like beak."),
         "Delibird":("PRESENT",3,"Delibird carries food in its bag-like tail and shares it -- its signature move is Present."),
         "Dachsbun":("DOUGH",3,"Dachsbun's fur is the colour of a golden crust, and its body smells like freshly baked dough.")})

# ===== 12-03 Thu : HARD =====
board("2026-12-03","gen1","Hard",[
  ("GIOVANNI",3,"trainer:giovanni",["Kangaskhan","Dugtrio"],"Giovanni -- Viridian City's Gym Leader and secretly the boss of Team Rocket -- battles with Kangaskhan and Dugtrio (plus Persian, Rhyhorn, Rhydon and the Nido king and queen)."),
  ("MOTHER",4,"lore:mother",["Kangaskhan","Marowak"],"Both are famous mothers: Kangaskhan raises its baby in its belly pouch, and the ghost haunting Lavender Town's Pokémon Tower is a Marowak -- Cubone's mother, whose skull Cubone wears."),
  ("THREE",2,"sprite:three",["Dugtrio","Exeggutor","Magneton"],"Look at the sprites: Dugtrio is three Diglett, Exeggutor has three coconut heads, and Magneton is three Magnemite joined together."),
  ("ALOLA",4,"form:alola",["Dugtrio","Exeggutor","Marowak"],"All three have Alolan forms: Dugtrio grows golden metal hair, Exeggutor becomes a towering Grass/Dragon palm tree, and Marowak a Fire/Ghost fire-dancer."),
  ("BIRD",3,"arch:bird",["Pidgeotto","Fearow","Zapdos","Moltres"],"Pidgeotto, Fearow, Zapdos and Moltres are all birds -- a hawk-like hunter, a long-beaked brute, and two of Kanto's three legendary birds."),
], exclude=["Persian","Rhyhorn","Rhydon","Nidoking","Nidoqueen","Nidorino","Cubone","Chansey","Dodrio","Doduo","Magnemite","Weezing","Diglett",
            "Rattata","Raticate","Raichu","Sandshrew","Sandslash","Vulpix","Ninetales","Meowth","Geodude","Graveler","Golem","Grimer","Muk","Exeggcute",
            "Pidgey","Pidgeot","Spearow","Farfetch'd","Articuno","Aerodactyl","Zubat","Golbat"],
  hints={"Kangaskhan":("POUCH",2,"Kangaskhan raises its baby in a pouch on its belly."),
         "Marowak":("CLUB",2,"Marowak wields a thick bone like a club."),
         "Dugtrio":("TUNNELS",3,"Dugtrio digs tunnels as deep as 60 miles underground."),
         "Exeggutor":("PALM",2,"Exeggutor is a walking palm tree with three coconut-like heads."),
         "Magneton":("SCREWS",2,"Magneton is three Magnemite linked together, each with screws on its sides."),
         "Pidgeotto":("TALONS",2,"Pidgeotto grips its prey in sharp talons and carries it miles back to its nest."),
         "Fearow":("BEAK",2,"Fearow has a long, thin beak for plucking prey from water and soil."),
         "Zapdos":("THUNDER",3,"Zapdos is the legendary bird of thunder, said to grow stronger when struck by lightning."),
         "Moltres":("PHOENIX",3,"Moltres is the legendary bird of fire -- a phoenix whose wings blaze with flame.")})
board("2026-12-03","mixed","Hard",[
  ("SPACE",4,"lore:space",["Beheeyem","Minior","Solrock"],"All three come from outer space: Beheeyem is a 'grey alien' said to have arrived by UFO, Minior forms in the ozone layer and falls as a meteor, and Solrock is said to have fallen to Earth from space."),
  ("WITCH",3,"job:witch",["Mismagius","Hatterene"],"Both are witches: Mismagius is shaped like a witch's pointed hat and robe and chants curses, and Hatterene is the Silent Pokémon, a forest witch in a wide-brimmed hat."),
  ("LEVITATE",5,"ability:levitate",["Mismagius","Solrock"],"Mismagius and Solrock both have the Ability Levitate, which lets them float in the air and makes them immune to Ground-type moves."),
  ("CAKE",3,"food:cake",["Alcremie","Slurpuff"],"Both are desserts: Alcremie is a decorated cream cake, and Slurpuff a fluffy whipped-cream treat that works with pâtissiers thanks to its amazing nose."),
  ("CROWN",2,"sprite:crown",["Slowking","Kingambit"],"Look at the sprites: both wear a crown -- Slowking the spiral Shellder crown that made it a genius, and Kingambit the golden crown-blade of a general that commands an army of Bisharp."),
], exclude=sorted(set(["Deoxys","Elgyem","Clefairy","Clefable","Cleffa","Lunatone","Celesteela","Necrozma","Rayquaza","Jirachi","Cosmog","Cosmoem","Solgaleo","Lunala","Palkia","Dialga","Arceus","Hoopa",
            "Staryu","Starmie","Nihilego","Buzzwole","Pheromosa","Xurkitree","Kartana","Guzzlord","Poipole","Naganadel","Stakataka","Blacephalon",
            "Murkrow","Honchkrow","Misdreavus","Hattrem","Hatenna","Alakazam","Delphox","Braixen","Gothitelle",
            "Milcery","Swirlix","Vanillite","Vanillish","Vanilluxe","Dachsbun","Fidough","Sinistea","Polteageist",
            "Calyrex","Empoleon","Prinplup","Pyroar","Bisharp","Pawniard","Slowbro","Slowpoke","Nidoking","Kingdra"]+[n for n,r in FACTS.items() if "Levitate" in r["abilities"]])-{"Mismagius","Solrock"}),
  hints={"Beheeyem":("UFO",3,"Beheeyem looks like a classic grey alien and is said to have arrived in a UFO."),
         "Minior":("METEOR",3,"Minior forms in the ozone layer and falls as a meteor -- its shell cracks to reveal a coloured core."),
         "Solrock":("SUN",2,"Solrock is a sun-shaped rock that gains power from sunlight."),
         "Mismagius":("ROBE",2,"Mismagius's body looks like a witch's robe topped with a pointed hat, and it chants spells that cause headaches."),
         "Hatterene":("HAIR",2,"Hatterene lashes out with the long, claw-like tendril of hair on its head."),
         "Alcremie":("BERRY",2,"Alcremie decorates its whipped-cream body with berries and sweets."),
         "Slurpuff":("SNIFF",3,"Slurpuff's sense of smell is millions of times better than a human's -- pastry chefs use it to sniff out flavours."),
         "Slowking":("THINKER",3,"Ever since a Shellder bit its head, Slowking has become a genius thinker."),
         "Kingambit":("COMMANDER",3,"Kingambit is the general of a Bisharp army -- it only joins the fight when its troops are in trouble.")})

# ===== 12-04 Fri : HARD =====
board("2026-12-04","gen1","Hard",[
  ("AGATHA",4,"trainer:agatha",["Arbok","Haunter","Golbat"],"Agatha, the ghost-loving veteran of the Kanto Elite Four (and Professor Oak's old rival), battles with Arbok, Haunter and Golbat -- plus two Gengar."),
  ("SPEED",5,"stat:speed",["Electrode","Aerodactyl","Alakazam"],"These are the board's speed demons -- the only ones with base Speed of 120 or more: Electrode (150), Aerodactyl (130) and Alakazam (120)."),
  ("SPOON",2,"sprite:spoon",["Kadabra","Alakazam"],"Look at the sprites: Kadabra holds a silver spoon, and Alakazam one in each hand -- the spoons amplify their psychic power."),
  ("DELICACY",3,"food:delicacy",["Slowpoke","Farfetch'd"],"Both are said to be tasty: Slowpoke tails are sold as a delicacy (they grow back), and Farfetch'd was hunted close to extinction -- its Japanese name comes from a saying about a duck arriving with its own leek."),
], exclude=["Ekans","Meowth","Koffing","Weezing","Victreebel","Gastly","Gengar","Zubat","Snorlax","Jynx","Slowbro","Abra",
            "Mewtwo","Jolteon","Dugtrio","Starmie","Persian","Tauros","Raichu","Dodrio","Scyther","Rapidash","Electabuzz","Pidgeot","Zapdos","Voltorb","Tentacruel","Ninetales","Mew","Fearow","Charizard"],
  hints={"Arbok":("HOOD",2,"Arbok spreads a hood marked with a scary face pattern to frighten off foes."),
         "Golbat":("FANGS",2,"Golbat's huge mouth is lined with sharp fangs, and it can drain a lot of blood in one go."),
         "Haunter":("HANDS",2,"Haunter's floating, disembodied hands can pass through walls."),
         "Electrode":("BALL",2,"Electrode looks like a giant Poké Ball, and explodes at the slightest shock."),
         "Aerodactyl":("AMBER",3,"Aerodactyl was revived from ancient DNA preserved in a piece of old amber."),
         "Alakazam":("GENIUS",3,"Alakazam's huge brain gives it an IQ of around 5,000 -- it never forgets anything."),
         "Kadabra":("STAR",2,"Kadabra has a red star on its forehead and wavy lines across its belly."),
         "Slowpoke":("DOZY",3,"Slowpoke is so dozy it takes five seconds to notice it's been hurt."),
         "Farfetch'd":("LEEK",2,"Farfetch'd always carries a stalk of leek, which it uses as a sword.")})
board("2026-12-04","mixed","Hard",[
  ("YOKAI",5,"myth:yokai",["Froslass","Shiftry","Lombre"],"Each is based on a yōkai, a spirit of Japanese folklore: Froslass on the yuki-onna snow woman who freezes travellers, Shiftry on the long-nosed, fan-wielding tengu, and Lombre on the river-dwelling kappa."),
  ("CHLOROPHYLL",5,"ability:chlorophyll",["Shiftry","Whimsicott","Deerling"],"Shiftry, Whimsicott and Deerling can have the Ability Chlorophyll, which doubles their Speed in harsh sunlight."),
  ("SWORDSMAN",3,"job:swordsman",["Samurott","Ceruledge"],"Both are sword-fighters: Samurott draws the seamitar blades from its shell armour in a flash, and Ceruledge burns with the grudge of a fallen sword-wielder, its arms ending in blades of ghostly fire."),
  ("BELL",2,"object:bell",["Chimecho","Bronzong"],"Look at them: Chimecho is a wind chime, and Bronzong a great bronze temple bell."),
], exclude=sorted(set(["Ninetales","Vulpix","Golduck","Psyduck","Lotad","Ludicolo","Musharna","Munna","Drowzee","Hypno","Nuzleaf","Seedot","Zorua","Zoroark","Snorunt","Glalie",
            "Ogerpon","Spiritomb","Gallade","Aegislash","Doublade","Honedge","Kartana","Kingambit","Bisharp","Pawniard","Dewott","Oshawott","Escavalier","Sirfetch'd","Zacian",
            "Cobalion","Terrakion","Virizion","Keldeo","Farfetch'd","Scyther","Kleavor","Armarouge","Chingling","Bronzor","Weepinbell"]+[n for n,r in FACTS.items() if "Chlorophyll" in r["abilities"]])-{"Shiftry","Whimsicott","Deerling"}),
  hints={"Froslass":("KIMONO",2,"Froslass looks like a snow-white woman in a kimono, with an icy hair ornament."),
         "Shiftry":("FANS",2,"Shiftry's hands are big leaf fans that whip up gale-force winds."),
         "Lombre":("LILY",2,"Lombre wears a lily pad on its head like a hat."),
         "Whimsicott":("FLUFF",2,"Whimsicott's body is a big puff of fluff, which it uses to slip through gaps like the wind."),
         "Deerling":("SEASONS",3,"Deerling's coat changes colour and scent with the seasons."),
         "Samurott":("ARMOUR",2,"Samurott wears shell armour and draws its seamitar blades from it to fight."),
         "Ceruledge":("BLADES",2,"Ceruledge's arms end in blades of blue spirit-fire."),
         "Chimecho":("WIND",3,"Chimecho rides the wind like a wind chime, ringing out with cries."),
         "Bronzong":("RAIN",3,"Bronzong was once worshipped as a bringer of rain, and dug up from ancient tombs.")})

# ===== 12-05 Sat : BRUTAL =====
board("2026-12-05","gen1","Brutal",[
  ("ATTACK",5,"stat:attack",["Kingler","Machamp","Pinsir","Dragonite"],"These four hit hardest: Dragonite (134), Kingler and Machamp (130 each) and Pinsir (125) have the highest base Attack on the board."),
  ("LIFEGUARD",3,"job:lifeguard",["Dragonite","Lapras"],"Both rescue people at sea: Dragonite is said to guide shipwrecked sailors safely to land, and Lapras happily ferries people across the water on its back."),
  ("BAKU",5,"myth:baku",["Drowzee","Hypno"],"Drowzee and Hypno are based on the baku, a dream-eating spirit of Japanese folklore with a tapir's snout -- both feed on the dreams of sleeping people."),
  ("FRIENDSHIP",5,"evo:friendship",["Chansey","Eevee"],"Both evolve through friendship: a Chansey with a strong bond to its trainer becomes Blissey, and a devoted Eevee becomes Espeon by day or Umbreon by night."),
  ("WATER",1,"type:water",["Kingler","Lapras"],"Kingler and Lapras (Water/Ice) are the board's only Water-types."),
], exclude=["Rhydon","Flareon","Gyarados","Hitmonlee","Golem","Kabutops","Snorlax","Scyther","Mewtwo","Dodrio","Arcanine","Victreebel","Primeape","Muk","Krabby","Hitmonchan",
            "Golbat","Zubat","Pikachu","Raichu","Clefairy","Clefable","Jigglypuff","Wigglytuff","Machop","Machoke","Dratini","Dragonair","Tentacruel"],
  hints={"Kingler":("CLAW",2,"Kingler's one giant claw has 10,000 horsepower of crushing force."),
         "Machamp":("FOUR",2,"Machamp's four muscular arms can throw 500 punches a second."),
         "Pinsir":("HORNS",2,"Pinsir grips its foes between the two huge spiked horns on its head."),
         "Dragonite":("GENTLE",3,"Dragonite is a gentle, kind-hearted dragon that can circle the globe in just 16 hours."),
         "Lapras":("FERRY",3,"Lapras loves to ferry people across the sea on its back."),
         "Drowzee":("DREAMS",3,"Drowzee eats the dreams of sleeping people -- it especially likes fun ones."),
         "Hypno":("PENDULUM",2,"Hypno swings a pendulum to lull its targets into a hypnotic sleep."),
         "Chansey":("EGG",2,"Chansey carries a nutritious egg in its belly pouch, which it shares with the injured."),
         "Eevee":("EIGHT",3,"Eevee can evolve into eight different Pokémon -- more than any other.")})
board("2026-12-05","mixed","Brutal",[
  ("FEMALE",5,"gender:female",["Salazzle","Tsareena","Vespiquen","Mandibuzz"],"Every Salazzle, Tsareena, Vespiquen and Mandibuzz is female -- these species have no males at all."),
  ("KICK",3,"trait:kick",["Tsareena","Mienshao","Hitmontop"],"All three are famous kickers: Tsareena's signature move is Trop Kick, Mienshao lashes out with lightning-fast martial-arts kicks, and Hitmontop spins on its head like a top, kicking as it whirls."),
  ("BONES",2,"sprite:bones",["Mandibuzz","Houndoom"],"Look at the sprites: Mandibuzz wraps itself in bones like a harness, and Houndoom wears bone-like bands across its back and legs."),
  ("UNNERVE",5,"ability:unnerve",["Vespiquen","Houndoom"],"Vespiquen and Houndoom can have the Ability Unnerve, which makes the opposing Pokémon too nervous to eat their held Berries."),
  ("REGENERATOR",5,"ability:regenerator",["Mienshao","Toxapex","Tangrowth"],"Mienshao, Toxapex and Tangrowth can have the Ability Regenerator, which restores a third of their HP whenever they switch out."),
], exclude=sorted(set(["Hitmonlee","Hitmonchan","Tyrogue","Lopunny","Lokix","Nymble","Pheromosa","Blaziken","Combusken","Cinderace","Raboot","Scorbunny","Sawk","Mienfoo","Buneary","Hawlucha","Quaquaval","Medicham","Kubfu",
            "Cubone","Marowak","Houndour","Vullaby","Lucario"]
            +[n for n,r in FACTS.items() if r["gender"]=="female-only" or "Unnerve" in r["abilities"] or "Regenerator" in r["abilities"]])
            -{"Salazzle","Tsareena","Vespiquen","Mandibuzz","Mienshao","Toxapex","Tangrowth","Houndoom"}),
  hints={"Salazzle":("LIZARD",3,"Salazzle is a slinky poison lizard that lures foes with a sweet-smelling toxic gas."),
         "Tsareena":("LEGS",2,"Tsareena's long, elegant legs deliver its famous Trop Kick."),
         "Vespiquen":("HIVE",2,"Vespiquen's abdomen is a honeycomb hive where its grubs live."),
         "Mandibuzz":("VULTURE",3,"Mandibuzz is a vulture that dresses itself in bones it has collected."),
         "Mienshao":("WHIPS",2,"Mienshao's long arm fur works like whips in battle."),
         "Hitmontop":("WHIRL",3,"Hitmontop spins on the horn on its head like a top, lashing out with kicks as it whirls."),
         "Houndoom":("HORNS",2,"Houndoom has curved horns -- the bigger and backward-sweeping they are, the higher it ranks in its pack."),
         "Toxapex":("DOME",2,"Toxapex hides inside a dome made of its own poisonous, spiky legs."),
         "Tangrowth":("VINES",2,"Tangrowth is a huge tangle of vines that grow back as fast as they're torn off.")})

# ===== 12-06 Sun : EVIL =====
# moved 2026-12-06 -> 2026-12-23 (owner QA 2026-11-14: MOON-STONE -> MOON + "move to a next available challenging day")
board("2026-12-23","gen1","Challenging",[
  ("TRANSFORM",4,"move:transform",["Ditto","Mew"],"Both can use Transform to become an exact copy of their opponent -- it's the only move Ditto knows, and Mew learns it from the very start."),
  ("SPECIAL",5,"stat:special",["Mewtwo","Gengar"],"These two have the highest Special stat on the board (Mewtwo 154, Gengar 130) -- the Gen I stat that powered both special attack and special defence."),
  ("DEFENSE",5,"stat:defense",["Onix","Golem"],"Onix (160) and Golem (130) have the highest base Defense on the board -- living fortresses of solid rock."),
  # QA 2026-11-14 (owner): clue word simplified from MOON-STONE to MOON.
  ("MOON",5,"evo:moon-stone",["Nidorina","Nidorino","Clefairy"],"All three evolve when exposed to a Moon Stone: Nidorina into Nidoqueen, Nidorino into Nidoking, and Clefairy into Clefable."),
  ("PSYCHIC",1,"type:psychic",["Mew","Mewtwo"],"Mew and Mewtwo are the board's only Psychic-types."),
], exclude=["Alakazam","Exeggutor","Zapdos","Moltres","Articuno","Cloyster","Omastar","Graveler","Rhydon","Slowbro","Sandslash","Kabutops","Geodude",
            "Jigglypuff","Wigglytuff","Nidoqueen","Nidoking","Clefable","Nidoran♀","Nidoran♂"],
  hints={"Ditto":("BLOB",2,"Ditto is a pink blob that can rearrange its cells to copy anything it sees."),
         "Mew":("ANCESTOR",3,"Mew is said to carry the DNA of every Pokémon -- the ancestor of them all."),
         "Mewtwo":("CLONE",3,"Mewtwo was created by scientists from Mew's DNA."),
         "Gengar":("SHADOW",3,"Gengar lurks in the shadows and steals the warmth from anyone nearby."),
         "Onix":("SNAKE",3,"Onix is a giant snake of boulders that tunnels underground at high speed."),
         "Golem":("BOULDER",2,"Golem is a huge living boulder that sheds its shell once a year."),
         "Nidorina":("SPINES",2,"Nidorina folds down its poison spines when it relaxes with its friends."),
         "Nidorino":("HORN",2,"Nidorino's horn is harder than diamond and full of venom."),
         "Clefairy":("METRONOME",3,"Clefairy wags its finger to use Metronome -- a move that could be anything.")})
board("2026-12-06","mixed","Evil",[
  ("PUPPY",4,"genus:puppy",["Rockruff","Yamper","Fidough"],"All three are listed in the Pokédex as the Puppy Pokémon."),
  ("SUN",4,"genus:sun",["Espeon","Volcarona"],"Espeon and Volcarona are both the Sun Pokémon in the Pokédex -- Espeon draws power from sunlight, and Volcarona was worshipped as a stand-in for the sun when volcanic ash blotted it out."),
  ("FLAME-BODY",5,"ability:flame-body",["Volcarona","Coalossal"],"Volcarona and Coalossal can have the Ability Flame Body, which may burn any Pokémon that touches them."),
  ("FUTURE",4,"lore:future",["Xatu","Espeon","Delphox"],"All three can see what's coming: Xatu is said to watch the past with one eye and the future with the other, Espeon predicts its foe's moves from shifts in the air, and Delphox gazes into the flame on its stick to see the future."),
  ("GALAR",3,"region:galar",["Yamper","Coalossal","Cramorant"],"Yamper, Coalossal and Cramorant all debuted in the Galar region, in Pokémon Sword and Shield."),
], exclude=sorted(set(["Growlithe","Lillipup","Maschiff","Snubbull","Houndour","Poochyena","Electrike","Sunflora","Sunkern","Solrock","Solgaleo","Helioptile","Heliolisk","Castform",
            "Natu","Absol","Braixen","Fennekin","Gardevoir","Kirlia","Ralts","Celebi","Dialga","Jirachi","Arrokuda","Barraskewda",
            "Meowth","Ponyta","Rapidash","Slowpoke","Slowbro","Farfetch'd","Weezing","Mr. Mime","Corsola","Zigzagoon","Darumaka","Yamask","Stunfisk","Articuno","Zapdos","Moltres"]
            +[n for n,r in FACTS.items() if "Flame Body" in r["abilities"] or r["gen"]==8])-{"Volcarona","Coalossal","Yamper","Cramorant"}),
  hints={"Rockruff":("COLLAR",2,"Rockruff has a collar of rocks round its neck, which it rubs against others to show affection."),
         "Yamper":("CORGI",3,"Yamper is a corgi-like puppy that makes electricity in its tail when it runs."),
         "Fidough":("YEAST",3,"Fidough's body is made of dough, and the yeast in its breath helps make bread."),
         "Espeon":("GEM",2,"Espeon has a red gem on its forehead that glows when it uses its psychic power."),
         "Volcarona":("MOTH",3,"Volcarona is a great fiery moth whose wings scatter burning scales."),
         "Coalossal":("FURNACE",3,"Coalossal's body is a furnace of burning coal, hot enough to melt rock."),
         "Xatu":("TOTEM",3,"Xatu stands as still as a totem pole all day, gazing at the sun."),
         "Delphox":("WAND",2,"Delphox carries a burning twig like a wizard's wand."),
         "Cramorant":("GULP",3,"Cramorant gulps down whole fish -- and sometimes a surprised Pikachu -- without noticing.")})

# ===== 12-07 Mon : EASY =====
board("2026-12-07","gen1","Easy",[
  ("FIRE",1,"type:fire",["Charmander","Vulpix","Growlithe"],"Charmander, Vulpix and Growlithe are the board's only Fire-types."),
  ("POISON",1,"type:poison",["Ekans","Zubat","Bulbasaur"],"Ekans, Zubat (Poison/Flying) and Bulbasaur (Grass/Poison) are the board's only Poison-types."),
  ("PINK",1,"colour:pink",["Jigglypuff","Lickitung"],"Jigglypuff and Lickitung are the board's pink Pokémon -- a balloon-like singer and a long-tongued licker."),
  ("STARTER",1,"role:starter",["Charmander","Bulbasaur"],"Charmander and Bulbasaur are both Kanto starters, chosen in Professor Oak's lab at the start of Pokémon Red and Blue."),
  ("HORSESHOE",2,"sprite:horseshoe",["Magnemite"],"Magnemite floats along with a horseshoe magnet on each side of its round metal body."),
], exclude=["Squirtle","Wartortle","Blastoise","Ivysaur","Venusaur","Charmeleon","Charizard","Slowpoke","Slowbro","Chansey","Lickitung","Porygon","Exeggcute","Mew","Ditto",
            "Wigglytuff","Clefable","Clefairy","Mr. Mime","Jynx","Butterfree","Magneton","Pikachu","Eevee"],
  hints={"Charmander":("FLAME",2,"Charmander's tail flame shows how it's feeling -- it blazes when it's angry."),
         "Vulpix":("TAILS",2,"Vulpix is born with one white tail that splits into six curly red tails as it grows."),
         "Growlithe":("PUPPY",3,"Growlithe is the Puppy Pokémon -- loyal and brave, it barks to protect its territory."),
         "Ekans":("BACKWARDS",4,"Ekans is 'snake' spelt backwards."),
         "Zubat":("EYELESS",2,"Zubat has no eyes -- it finds its way using ultrasonic waves."),
         "Bulbasaur":("SEED",2,"Bulbasaur carries a plant seed on its back from the day it's born."),
         "Lickitung":("TONGUE",2,"Lickitung's tongue is twice as long as its body."),
         "Jigglypuff":("LULLABY",3,"Jigglypuff sings a soothing lullaby that sends anyone who hears it to sleep."),
         "Magnemite":("SCREWS",2,"Magnemite has a screw on each side of its body and floats using electromagnetism.")})
board("2026-12-07","mixed","Easy",[
  ("NORMAL",1,"type:normal",["Teddiursa","Skwovet","Zigzagoon"],"Teddiursa, Skwovet and Zigzagoon are the board's only Normal-types."),
  ("FIGHTING",1,"type:fighting",["Crabrawler","Hawlucha"],"Crabrawler and Hawlucha (Fighting/Flying) are the board's only Fighting-types."),
  ("LEGENDARY",1,"role:legendary",["Lugia","Ho-Oh"],"Lugia and Ho-Oh are legendary Pokémon -- the guardians of the sea and the sky, and the cover stars of Pokémon Silver and Gold."),
  ("AXOLOTL",3,"arch:axolotl",["Wooper"],"Wooper is based on an axolotl -- a pink Mexican salamander with feathery gills on its head."),
  ("SUSHI",3,"food:sushi",["Tatsugiri"],"Tatsugiri looks just like a piece of sushi -- its three forms mimic different toppings."),
], exclude=sorted(set(["Mudkip","Quagsire","Clodsire","Dondozo"]+[n for n,r in FACTS.items() if r["legendary"] or r["mythical"]])-{"Lugia","Ho-Oh"}),
  hints={"Teddiursa":("HONEY",3,"Teddiursa licks the honey that soaks into its paws -- the crescent on its forehead glows like the moon."),
         "Skwovet":("CHEEKS",2,"Skwovet stuffs berries into its huge cheeks so it always has a snack."),
         "Zigzagoon":("STRIPES",2,"Zigzagoon has zigzag stripes on its fur -- and walks in zigzags too."),
         "Crabrawler":("BOXER",3,"Crabrawler is a crab that punches like a boxer, aiming for the top of the tree it climbs."),
         "Hawlucha":("MASK",2,"Hawlucha wears a wrestler's mask and loves to show off its high-flying moves."),
         "Lugia":("SEA",3,"Lugia sleeps in a deep-sea trench -- a flap of its wings could cause a 40-day storm."),
         "Ho-Oh":("RAINBOW",3,"Ho-Oh's feathers shine in seven colours, leaving a rainbow wherever it flies."),
         "Wooper":("GILLS",2,"Wooper has feathery gills on its head."),
         "Tatsugiri":("SMALL",2,"Tatsugiri is a small, clever dragon that rides in Dondozo's mouth.")})

# ===== 12-08 Tue : MEDIUM =====
board("2026-12-08","gen1","Medium",[
  ("ELECTRIC",1,"type:electric",["Raichu","Jolteon"],"Raichu and Jolteon are the board's only Electric-types."),
  ("ROCK",1,"type:rock",["Rhyhorn","Geodude"],"Rhyhorn and Geodude (both Rock/Ground) are the board's only Rock-types."),
  ("LORELEI",3,"trainer:lorelei",["Dewgong","Cloyster","Slowbro"],"Lorelei, the Kanto Elite Four's Ice expert, battles with Dewgong, Cloyster and Slowbro (alongside Jynx and Lapras)."),
  ("BALLOON",4,"genus:balloon",["Wigglytuff"],"Wigglytuff is the Balloon Pokémon -- it can puff its soft, stretchy body up to a huge size."),
  ("MOLE",3,"arch:mole",["Diglett"],"Diglett is based on a mole -- it lives underground and only ever pokes its head out of the soil."),
], exclude=["Jynx","Lapras","Dugtrio","Jigglypuff","Koffing","Weezing","Shellder","Slowpoke"],
  hints={"Raichu":("TAIL",2,"Raichu's long, thin tail ends in a lightning-bolt tip and grounds its electricity."),
         "Jolteon":("NEEDLES",2,"Jolteon's fur bristles into sharp, needle-like spikes when it's charged up."),
         "Rhyhorn":("CHARGE",3,"Rhyhorn charges in a straight line, smashing through anything in its way."),
         "Geodude":("ARMS",2,"Geodude is a round rock with two strong arms -- and no legs."),
         "Dewgong":("BLUBBER",3,"Dewgong's thick blubber keeps it warm in freezing seas."),
         "Cloyster":("SPIKES",2,"Cloyster's shell is covered in spikes and is said to be harder than diamond."),
         "Slowbro":("SHELLDER",2,"Slowbro has a Shellder clamped onto its tail -- if it ever lets go, Slowbro turns back into Slowpoke."),
         "Wigglytuff":("PLUSH",2,"Wigglytuff's fur is so soft and fine that it feels like plush velvet."),
         "Diglett":("SOIL",3,"Diglett lives underground and only ever pokes its head up out of the soil.")})
board("2026-12-08","mixed","Medium",[
  ("DARK",1,"type:dark",["Zorua","Impidimp","Sableye"],"Zorua, Impidimp (Dark/Fairy) and Sableye (Dark/Ghost) are the board's only Dark-types."),
  ("DRAGON",1,"type:dragon",["Gible","Turtonator"],"Gible (Dragon/Ground) and Turtonator (Fire/Dragon) are the board's only Dragon-types."),
  ("PAINTER",3,"job:painter",["Smeargle"],"Smeargle is the Painter Pokémon -- it marks its territory by painting with the fluid from the brush-tip of its tail."),
  ("TAILOR",3,"job:tailor",["Leavanny"],"Leavanny is a tailor: it sews leaves together with sticky silk to make clothes for little Sewaddle."),
  ("MOUSTACHE",2,"sprite:moustache",["Whiscash","Stoutland"],"Look at the sprites: Whiscash has long catfish whiskers like a drooping moustache, and Stoutland a big, shaggy moustache of fur."),
], exclude=["Kricketune","Mr. Rime","Alakazam","Kadabra","Barboach","Mienshao","Mienfoo","Herdier","Lillipup","Emboar","Gumshoos","Grafaiai","Sewaddle","Swadloon"],
  hints={"Zorua":("ILLUSION",3,"Zorua tricks people by taking on the form of others with its illusions."),
         "Impidimp":("PRANK",3,"Impidimp loves mischief -- it sneaks into homes to steal people's energy."),
         "Sableye":("GEMS",2,"Sableye's eyes are sparkling gemstones -- it eats gems it digs up in caves."),
         "Gible":("JAWS",2,"Gible's huge jaws make up most of its body -- it ambushes prey from its cave."),
         "Turtonator":("SPIKES",2,"Turtonator's shell is covered in spikes that explode when touched."),
         "Smeargle":("BRUSH",2,"Smeargle's tail ends in a brush dripping with paint."),
         "Leavanny":("SEWING",3,"Leavanny is a master of sewing -- it stitches leaves together using the sharp cutters on its arms."),
         "Whiscash":("QUAKE",3,"Whiscash can sense earthquakes coming -- and is said to cause them when it thrashes."),
         "Stoutland":("CAPE",2,"Stoutland's thick fur drapes over its back like a warm cape.")})

# ===== 12-09 Wed : CHALLENGING =====
board("2026-12-09","gen1","Challenging",[
  ("GRASS",1,"type:grass",["Tangela","Exeggcute","Ivysaur"],"Tangela, Exeggcute (Grass/Psychic) and Ivysaur (Grass/Poison) are the board's only Grass-types."),
  ("KOGA",3,"trainer:koga",["Venomoth","Muk"],"Koga, the ninja master of Fuchsia City's Gym (and later the Elite Four), battles with poisonous Venomoth and Muk."),
  ("JELLYFISH",3,"arch:jellyfish",["Tentacool","Tentacruel"],"Tentacool and Tentacruel are the Jellyfish Pokémon -- they drift through the sea and sting with venomous tentacles."),
  ("ROADBLOCK",4,"lore:roadblock",["Snorlax"],"Snorlax famously blocks the road in Kanto -- you need the Poké Flute to wake it before you can get past on Routes 12 and 16."),
  ("SKULL",2,"sprite:skull",["Cubone"],"Look at the sprite: Cubone wears a skull as a helmet -- said to be the skull of its late mother."),
], exclude=["Koffing","Weezing","Venonat","Golbat","Zubat","Grimer","Marowak","Parasect"],
  hints={"Exeggcute":("SIX",2,"Exeggcute is a cluster of six egg-like seeds that talk to each other by telepathy."),
         "Ivysaur":("BUD",2,"Ivysaur has a big pink flower bud on its back that's about to bloom."),
         "Tangela":("VINES",2,"Tangela's whole body is hidden under a tangle of blue vines."),
         "Venomoth":("POWDER",3,"Venomoth's wings shed a powder that can paralyse or poison anyone it touches."),
         "Muk":("SLUDGE",2,"Muk is a heap of toxic sludge -- even its footprints are poisonous."),
         "Tentacool":("ORBS",2,"Tentacool's clear body has two red, crystal-like orbs that absorb sunlight."),
         "Tentacruel":("EIGHTY",3,"Tentacruel has 80 tentacles that it can stretch and shrink at will."),
         "Snorlax":("SLEEPY",3,"Snorlax spends its days eating and sleeping."),
         "Cubone":("CLUB",2,"Cubone wields a bone like a club.")})
board("2026-12-09","mixed","Challenging",[
  ("FLYING",1,"type:flying",["Wattrel","Starly","Rookidee"],"Wattrel (Electric/Flying), Starly (Normal/Flying) and Rookidee are the board's only Flying-types."),
  ("SHOVEL",2,"object:shovel",["Sandygast","Palossand"],"Look at the sprites: both have a toy shovel stuck in them -- Sandygast and Palossand are haunted sandcastles that drain the life from anyone who touches them."),
  ("SWEETS",3,"food:candy",["Swirlix"],"Swirlix is a ball of cotton candy -- it eats nothing but sweets, so its fur is sugary and sticky."),
  # QA 2026-11-14 (owner unsure about BUTLER) -> SERVANT; QA 2026-11-16 (still not obvious enough for Indeedee):
  # nightly 2026-11-29 swapped Indeedee out for Timburr under the plainer job clue BUILDER.
  ("BUILDER",3,"job:builder",["Timburr"],"Timburr is the Muscular Pokémon and a born construction worker: the Pokédex says it always carries squared logs to help out with construction, and its evolutions graduate to steel girders and concrete pillars."),
  ("RIVALS",4,"lore:rivals",["Zangoose","Seviper"],"Zangoose and Seviper are famous rivals -- the Pokédex says they have been bitter enemies since ancient times and fight on sight."),
], exclude=["Slurpuff","Alcremie","Milcery","Vanillite","Vanillish","Vanilluxe","Mr. Mime","Mime Jr.","Mr. Rime",
            "Heatmor","Durant","Electabuzz","Magmar","Electivire","Magmortar","Throh","Sawk","Tornadus","Thundurus",
            "Gurdurr","Conkeldurr","Bidoof","Bibarel","Tinkatink","Tinkatuff","Tinkaton","Drilbur","Excadrill","Machop","Machoke","Machamp","Golett","Golurk","Indeedee","Groudon","Kyogre","Dialga","Palkia","Xerneas","Yveltal","Scyther","Pinsir"],
  hints={"Wattrel":("SEABIRD",3,"Wattrel is a seabird that stores electricity in its wings and rides storm winds."),
         "Starly":("FLOCK",3,"Starly gather in huge flocks -- alone they're weak, but together their wingbeats are fierce."),
         "Rookidee":("BOLD",3,"Rookidee is a tiny bird that bravely picks fights with much bigger foes."),
         "Sandygast":("MOUND",2,"Sandygast is a little mound of haunted sand that grows by draining the life of anyone who touches it."),
         "Palossand":("TOWER",2,"Palossand is a towering sand castle that pulls in people who play nearby."),
         "Swirlix":("SUGAR",3,"Swirlix eats so many sweets that its fur is like sticky spun sugar."),
         "Timburr":("PLANK",2,"Timburr swings the square wooden beam it always carries as easily as a club."),
         "Zangoose":("CLAWS",2,"Zangoose's razor-sharp claws are its main weapon against Seviper."),
         "Seviper":("BLADE",2,"Seviper's tail ends in a poisonous blade, which it sharpens on rocks.")})

# ===== 12-10 Thu : HARD =====
# moved 2026-12-10 -> 2026-12-01 (owner QA 2026-11-14: "next available medium or challenging, including open spots")
board("2026-12-01","gen1","Medium",[
  ("SABRINA",3,"trainer:sabrina",["Mr. Mime","Alakazam"],"Sabrina, Saffron City's psychic Gym Leader, battles with Mr. Mime and Alakazam (plus Kadabra and Venomoth)."),
  ("SELF-DESTRUCT",4,"move:self-destruct",["Electrode","Graveler"],"Both learn Self-Destruct as they level up -- Electrode and Graveler will blow themselves up to take a foe down with them."),
  ("KITSUNE",5,"myth:kitsune",["Ninetales"],"Ninetales is based on the kitsune, the many-tailed fox spirit of Japanese folklore said to live for a thousand years."),
  ("BRUNO",3,"trainer:bruno",["Hitmonlee"],"Bruno, the martial-arts master of the Kanto Elite Four, battles with Hitmonlee (plus Hitmonchan, two Onix and Machamp)."),
  ("HORN",2,"sprite:horn",["Seaking","Nidoking","Rapidash"],"Look at the sprites: Seaking has a long, sharp horn on its forehead, Nidoking a big, poisonous horn, and Rapidash a single unicorn-like horn."),
], exclude=["Kadabra","Venomoth","Abra","Geodude","Golem","Voltorb","Koffing","Weezing","Machamp","Onix","Vulpix","Hitmonchan","Ponyta",
            "Nidorino","Nidoran♂","Rhyhorn","Rhydon","Goldeen","Dewgong","Seel","Weedle","Tauros","Pinsir","Horsea"],
  hints={"Mr. Mime":("WALLS",3,"Mr. Mime mimes invisible walls so convincingly that they become real barriers."),
         "Alakazam":("SPOONS",2,"Alakazam holds a silver spoon in each hand to focus its psychic power."),
         "Electrode":("BALL",2,"Electrode looks like a giant Poké Ball, and explodes at the slightest shock."),
         "Graveler":("BOULDER",2,"Graveler is a living boulder with four stubby arms that rolls down mountain paths."),
         "Ninetales":("CURSE",4,"Grab one of Ninetales' nine tails and, legend says, you'll be cursed for a thousand years."),
         "Hitmonlee":("LEGS",2,"Hitmonlee's legs stretch out like springs to deliver kicks from a distance."),
         "Rapidash":("MANE",2,"Rapidash gallops at 150 mph with its fiery mane streaming behind it."),
         "Seaking":("GOLDFISH",3,"Seaking is the Goldfish Pokémon -- in autumn the males' bodies turn a deeper red."),
         "Nidoking":("TAIL",2,"Nidoking's thick, powerful tail can snap a telephone pole in two.")})
board("2026-12-10","mixed","Hard",[
  ("EGYPT",4,"myth:egypt",["Cofagrigus","Sigilyph"],"Both draw on ancient Egypt: Cofagrigus is a golden sarcophagus like a pharaoh's coffin, and Sigilyph is modelled on the bird-shaped guardian symbols of an ancient civilisation."),
  ("VOLCANO",4,"place:volcano",["Heatran","Magcargo","Camerupt"],"All three are tied to volcanoes: Heatran lives in volcanic caves and has magma for blood, Magcargo is a snail of cooling magma, and Camerupt has volcanoes on its back that erupt when it's angry."),
  ("CANNON",2,"object:cannon",["Clawitzer","Octillery"],"Look at them: Clawitzer's huge claw is a cannon that fires blasts of water, and Octillery's snout is a cannon that shoots ink and Octazooka blasts."),
  ("SLEUTH",3,"job:detective",["Gumshoos"],"Gumshoos is modelled on a sleuth -- 'gumshoe' is slang for one -- and it patiently stakes out its prey's trail until it slips up."),
  ("PEPPER",3,"food:pepper",["Scovillain"],"Scovillain is a living chilli pepper -- its name comes from the Scoville scale that measures how spicy peppers are."),
], exclude=["Yamask","Runerigus","Lucario","Riolu","Unown","Baltoy","Claydol","Volcanion","Volcarona","Larvesta","Slugma","Numel","Groudon","Torkoal","Coalossal","Carkol","Rolycoly",
            "Entei","Moltres","Magmar","Magby","Magmortar","Turtonator","Salandit","Salazzle","Charcadet","Clauncher","Remoraid","Blastoise","Pikachu","Yungoos","Capsakid"],
  hints={"Cofagrigus":("GOLD",2,"Cofagrigus is a golden coffin that swallows grave-robbers whole."),
         "Sigilyph":("GUARDIAN",3,"Sigilyph is said to have guarded an ancient city, and it never strays from its patrol route."),
         "Heatran":("LAVA",3,"Heatran lives in volcanic caves, and its blood boils like lava."),
         "Magcargo":("SNAIL",3,"Magcargo is a snail of molten magma -- its brittle shell is cooled lava."),
         "Camerupt":("HUMPS",2,"Camerupt's two humps are little volcanoes that erupt every ten years or so."),
         "Clawitzer":("PINCER",2,"Clawitzer fires blasts of water from its oversized pincer."),
         "Octillery":("INK",3,"Octillery squirts ink into its foe's face and then escapes."),
         "Gumshoos":("PATIENT",3,"Gumshoos waits patiently on a stakeout until its prey finally slips up."),
         "Scovillain":("SPICY",3,"Scovillain's two heads are a spicy red pepper and a mild green one.")})

# ===== 12-11 Fri : HARD =====
board("2026-12-11","gen1","Hard",[
  ("SURGE",3,"trainer:surge",["Voltorb","Pikachu","Electabuzz"],"Lt. Surge, Vermilion City's 'Lightning American' Gym Leader, battles with Voltorb and Pikachu in Red and Blue, and with Electabuzz in Gold and Silver."),
  ("THUNDERBIRD",5,"myth:thunderbird",["Zapdos"],"Zapdos is inspired by the Thunderbird, a giant bird of Native American legend whose wingbeats make thunder."),
  ("DRAGON-RAGE",4,"move:dragon-rage",["Gyarados"],"Gyarados learns Dragon Rage as it levels up -- fitting its fierce, dragon-like look, even though it's a Water/Flying-type."),
  ("FOSSIL",3,"lore:fossil",["Kabutops","Omastar","Aerodactyl"],"All three are fossil Pokémon, revived on Cinnabar Island: Kabutops from the Dome Fossil, Omastar from the Helix Fossil, and Aerodactyl from Old Amber."),
  ("BLADES",2,"sprite:scythes",["Kabutops","Scyther"],"Look at the sprites: Kabutops and Scyther both have long, curved scythe blades for arms."),
], exclude=["Raichu","Electrode","Magneton","Magnemite","Dratini","Dragonair","Dragonite","Charmander","Charmeleon","Charizard","Horsea","Seadra","Magikarp","Kabuto","Omanyte","Pinsir"],
  hints={"Voltorb":("POKEBALL",2,"Voltorb looks just like a Poké Ball -- it was first seen at a Poké Ball factory."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in the red pouches on its cheeks."),
         "Electabuzz":("STRIPES",2,"Electabuzz has tiger-like black stripes on its yellow body."),
         "Zapdos":("LIGHTNING",3,"Zapdos lives in thunderclouds and grows stronger when struck by lightning."),
         "Gyarados":("RAMPAGE",3,"Once Gyarados starts a rampage, it won't stop until everything around it is destroyed."),
         "Kabutops":("SWIMMER",3,"Kabutops was a sleek ancient swimmer that hunted in the sea before it took to land."),
         "Scyther":("NINJA",3,"Scyther moves with ninja-like speed -- so fast it seems to blur."),
         "Omastar":("SPIRAL",2,"Omastar's heavy spiral shell is what eventually made it go extinct."),
         "Aerodactyl":("AMBER",3,"Aerodactyl was revived from ancient DNA preserved in a piece of old amber.")})
board("2026-12-11","mixed","Hard",[
  ("SOUNDPROOF",5,"ability:soundproof",["Bouffalant","Exploud","Bastiodon","Kommo-o","Abomasnow"],"Bouffalant, Exploud, Bastiodon, Kommo-o and Abomasnow can have the Ability Soundproof, which makes them immune to sound-based moves like Hyper Voice and Perish Song."),
  ("GENIE",5,"myth:genie",["Hoopa"],"Hoopa is based on the genie (djinn) of Arabian legend -- like a genie from a lamp it grants wishes, and its golden rings open portals that can summon anything."),
  ("TRASH",3,"object:trash",["Trubbish"],"Trubbish is a bag of rubbish brought to life -- it was born when a bin bag full of chemical waste reacted."),
  ("DAIRY",3,"food:dairy",["Miltank"],"Miltank is the Milk Cow Pokémon -- its nutritious Moomoo Milk is famous for healing."),
  ("SPEAKERS",2,"sprite:speakers",["Exploud","Noivern"],"Look at the sprites: Exploud's body is studded with loudspeaker-like pipes, and Noivern's huge ears are speakers that blast ultrasonic waves."),
], exclude=sorted(set(["Tornadus","Thundurus","Landorus","Enamorus","Grimer","Muk","Garbodor","Alcremie","Milcery","Loudred","Whismur","Noibat"]
            +[n for n,r in FACTS.items() if "Soundproof" in r["abilities"]])-{"Bouffalant","Exploud","Bastiodon","Kommo-o","Abomasnow"}),
  hints={"Bouffalant":("AFRO",2,"Bouffalant's huge afro of fur cushions the blow when it headbutts."),
         "Exploud":("SHOUT",3,"Exploud's roar can be heard more than six miles away."),
         "Bastiodon":("SHIELD",2,"Bastiodon's face is a big, flat shield that no frontal attack can break."),
         "Kommo-o":("SCALES",2,"Kommo-o clashes the scales on its tail and arms to intimidate its foes."),
         "Hoopa":("RINGS",2,"Hoopa's golden rings open portals that can pull in things from far away."),
         "Trubbish":("BAG",2,"Trubbish is a living rubbish bag, born from chemical waste."),
         "Abomasnow":("YETI",3,"Abomasnow is a yeti-like 'Frost Tree' Pokémon that hides in the swirling blizzards of snowy mountains."),
         "Miltank":("UDDER",2,"Miltank has a big pink udder -- it gives milk packed with nutrients."),
         "Noivern":("EARS",2,"Noivern's huge ears can emit ultrasonic waves strong enough to crush a boulder.")})

# ===== 12-12 Sat : BRUTAL =====
board("2026-12-12","gen1","Brutal",[
  ("HP",5,"stat:hp",["Chansey","Lapras","Vaporeon"],"These three have the highest base HP on the board: Chansey (a whopping 250), Lapras and Vaporeon (130 each)."),
  ("LAVENDER",4,"place:lavender",["Gastly","Marowak"],"Both haunt Lavender Town's Pokémon Tower in Red and Blue: wild Gastly drift through its floors, and the restless ghost blocking the top is a Marowak -- Cubone's mother."),
  ("SING",4,"move:sing",["Chansey","Lapras","Clefairy"],"All three learn the move Sing as they level up, lulling their foes to sleep with a song."),
  ("BLAINE",3,"trainer:blaine",["Ponyta","Magmar"],"Blaine, the quiz-loving Fire Gym Leader of Cinnabar Island, battles with Ponyta in Red and Blue and with Magmar in Gold and Silver."),
  ("OSTRICH",3,"arch:ostrich",["Doduo"],"Doduo is based on an ostrich -- a flightless two-headed bird that sprints at up to 60 mph."),
], exclude=["Snorlax","Wigglytuff","Jigglypuff","Clefable","Cubone","Haunter","Gengar","Growlithe","Arcanine","Rapidash","Ninetales","Vulpix","Dodrio","Mewtwo"],
  hints={"Chansey":("EGG",2,"Chansey carries a nutritious egg in its belly pouch, which it shares with the injured."),
         "Lapras":("FERRY",3,"Lapras loves to ferry people across the sea on its back."),
         "Vaporeon":("FINS",2,"Vaporeon has a mermaid-like tail fin and frilled fins around its head."),
         "Gastly":("CLOUD",2,"Gastly's body is a thin cloud of poison gas that can envelop a foe."),
         "Marowak":("CLUB",2,"Marowak wields a thick bone like a club."),
         "Clefairy":("MOON",3,"Clefairy is said to dance in the moonlight on quiet mountain tops."),
         "Ponyta":("MANE",2,"Ponyta's mane and tail are made of flickering flames."),
         "Magmar":("FIREBALL",2,"Magmar's body is wreathed in flames, like a walking fireball."),
         "Doduo":("HEADS",2,"Doduo has two heads -- one sleeps while the other keeps watch.")})
board("2026-12-12","mixed","Brutal",[
  ("FOX",4,"genus:fox",["Fennekin","Thievul"],"Fennekin and Thievul are both listed in the Pokédex as the Fox Pokémon."),
  ("EMOTION",4,"genus:emotion",["Kirlia","Mesprit"],"Kirlia and Mesprit are both the Emotion Pokémon in the Pokédex -- Kirlia senses its trainer's feelings, and Mesprit is the lake guardian said to have taught people joy and sorrow."),
  ("LEVITATE",5,"ability:levitate",["Mesprit","Flygon","Tynamo"],"Mesprit, Flygon and Tynamo have the Ability Levitate, which lets them float above the ground and makes them immune to Ground-type moves."),
  ("KALOS",3,"region:kalos",["Fennekin","Goodra","Aurorus","Tyrantrum"],"Fennekin, Goodra, Aurorus and Tyrantrum all debuted in the Kalos region, in Pokémon X and Y."),
  ("GREEN",1,"colour:green",["Flygon","Kirlia"],"Flygon and Kirlia are the board's green Pokémon -- a desert dragon with a green body and wings, and a graceful dancer with a bob of green hair."),
], exclude=sorted(set(["Vulpix","Ninetales","Braixen","Delphox","Nickit","Zorua","Zoroark","Eevee","Indeedee","Ralts","Gardevoir","Gallade","Uxie","Azelf",
            "Roselia","Treecko","Grovyle","Sceptile","Rayquaza","Scyther","Caterpie","Bulbasaur","Ivysaur","Venusaur","Chikorita","Bayleef","Meganium","Turtwig","Grotle","Torterra",
            "Snivy","Servine","Serperior","Rowlet","Grookey","Thwackey","Rillaboom","Sprigatito","Floragato","Breloom","Cacnea","Leafeon","Tropius","Celebi","Shaymin","Virizion","Zygarde",
            "Tangrowth","Vibrava","Trapinch","Larvitar","Politoed","Kecleon","Petilil","Lilligant","Oddish","Gloom","Bellsprout","Weepinbell","Victreebel"]
            +[n for n,r in FACTS.items() if "Levitate" in r["abilities"] or r["gen"]==6])-{"Fennekin","Goodra","Aurorus","Tyrantrum","Mesprit","Flygon","Tynamo"}),
  hints={"Fennekin":("EARS",2,"Fennekin vents heat from its big, fluffy ears."),
         "Thievul":("SNEAK",3,"Thievul sneaks into other Pokémon's nests to steal their food."),
         "Kirlia":("DANCE",3,"Kirlia dances gracefully when its trainer is happy."),
         "Mesprit":("GEM",2,"Mesprit has a red gem on its forehead and two long tails."),
         "Flygon":("DESERT",3,"Flygon hides inside the sandstorms it whips up in the desert."),
         "Tynamo":("EEL",3,"Tynamo is a tiny electric eel -- alone it's weak, but in a school its shocks are fearsome."),
         "Goodra":("SLIME",2,"Goodra's body is coated in a thick slime that softens blows."),
         "Aurorus":("SAILS",2,"Aurorus's diamond-shaped crystal sails glitter like an aurora."),
         "Tyrantrum":("JAWS",2,"Tyrantrum's huge jaws could crunch through a car.")})

# ===== 4-week gap fill (nightly 2026-11-16): 11-27 mixed HARD + 12-06 gen1 EVIL =====
board("2026-11-27","mixed","Hard",[
  ("IRON-FIST",5,"ability:Iron Fist",["Golurk","Conkeldurr","Infernape"],"Golurk, Conkeldurr and Infernape all share the Ability Iron Fist, which powers up punching moves such as Mach Punch and Hammer Arm by 20%."),
  ("DOLL",3,"based:doll",["Banette","Baltoy"],"Both are living dolls -- Banette is the Marionette Pokémon, an abandoned plush doll reanimated by a grudge, and Baltoy is the Clay Doll Pokémon, modelled on ancient dogū clay figurines."),
  ("WEASEL",3,"arch:weasel",["Buizel"],"Buizel is the Sea Weasel Pokémon -- a sleek swimming weasel that inflates the flotation sac around its neck like a life ring."),
  ("CAVE",4,"habitat:cave",["Noibat","Carbink","Sableye"],"All three are cave dwellers -- Noibat roosts in pitch-black caverns and hunts with ultrasonic waves, Carbink is born from intense heat and pressure deep underground, and Sableye lurks in dark caves gnawing on gems with its sharp teeth."),
], exclude=ex("ability:Iron Fist","arch:weasel","arch:mustelid","arch:bat","arch:chiropteran",
  extra=["Shuppet","Mimikyu","Jynx","Smoochum","Golett","Claydol","Mr. Mime","Mime Jr.","Yamask","Cofagrigus","Runerigus",
         "Furret","Sentret","Linoone","Zigzagoon","Obstagoon","Mienfoo","Mienshao","Sneasler","Weavile","Sneasel",
         "Onix","Steelix","Geodude","Graveler","Golem","Diglett","Dugtrio","Mawile","Roggenrola","Boldore","Gigalith",
         "Druddigon","Deino","Zweilous","Hydreigon","Gible","Gabite","Garchomp","Axew","Fraxure","Haxorus","Dwebble","Crustle","Floatzel",
         "Lunatone","Solrock","Cubone","Marowak","Paras","Parasect","Durant","Heatmor","Diancie","Carkol","Rolycoly","Coalossal",
         "Hitmontop","Hawlucha","Spinda","Spinarak","Ariados","Wobbuffet","Drifblim","Drifloon","Qwilfish",
         "Machop","Machoke","Machamp","Tyrogue","Hitmonlee","Haunter","Gastly","Gengar","Throh","Sawk",
         "Hakamo-o","Jangmo-o","Kommo-o","Gothita","Gothorita","Gothitelle","Glimmet","Glimmora","Milcery","Fennekin","Minccino","Cinccino","Popplio","Zeraora","Latios","Latias","Regice","Regirock","Registeel","Regidrago","Regieleki","Regigigas","Vigoroth","Slaking","Slakoth",
         "Clobbopus","Grapploct","Patrat","Watchog","Furfrou","Revavroom","Miraidon","Koraidon","Chi-Yu","Chien-Pao","Ting-Lu","Wo-Chien","Type: Null","Silvally","Golisopod","Crabominable","Fidough","Dachsbun","Reshiram","Zekrom","Dedenne","Pichu","Emolga","Togedemaru","Pawmi","Pawmo","Pawmot","Espurr","Meowstic","Drilbur","Excadrill","Dragapult","Dreepy","Drakloak"]),
  hints={"Golurk":("ROCKET",3,"Golurk tucks in its limbs and fires rocket jets from its arms to fly."),
         "Conkeldurr":("PILLARS",2,"Conkeldurr carries two concrete pillars and swings them as weapons."),
         "Infernape":("GYMNAST",3,"Infernape fights like a gymnast, tumbling and striking with all four limbs."),
         "Banette":("GRUDGE",3,"Banette was a discarded doll that came back to life, driven by a grudge against the child who threw it away."),
         "Baltoy":("SPIN",2,"Baltoy balances and spins on its single foot like a top -- it even sleeps spinning."),
         "Buizel":("COLLAR",2,"Buizel inflates the collar-like flotation sac around its neck to bob on the water."),
         "Sableye":("GEMSTONES",2,"Sableye's eyes are glittering gemstones -- it gnaws on rocks and gems deep underground."),
         "Noibat":("EARS",2,"Noibat's huge ears blast out ultrasonic waves strong enough to make a grown adult dizzy."),
         "Carbink":("JEWEL",2,"Carbink is the Jewel Pokémon -- glittering gems sprout from its grey body.")})

board("2026-12-06","gen1","Evil",[
  ("MOUSE",4,"genus:mouse",["Rattata","Sandshrew"],"A Pokédex trick: Rattata and Sandshrew are both officially classified as the 'Mouse Pokémon' -- Sandshrew included, despite its armoured hide."),
  ("SPECIAL",5,"stat:special",["Mewtwo","Gengar","Articuno"],"In the original Red & Blue there was a single 'Special' stat -- Mewtwo (154), Gengar (130) and Articuno (125) have three of the highest Special stats in all of Gen I."),
  ("DOPPELGANGER",5,"myth:doppelganger",["Gengar","Ditto","Mewtwo"],"Each is a double: Gengar's name derives from 'doppelgänger' and it loves to pose as its victim's shadow, Ditto transforms into a perfect copy of any opponent, and Mewtwo is Mew's laboratory-made duplicate."),
  ("MINERAL",5,"egg:mineral",["Onix","Porygon","Golem"],"A breeding secret: Onix, Porygon and Golem all belong to the Mineral Egg Group."),
  ("DIGGER",3,"lore:burrower",["Onix","Sandshrew"],"Both are burrowers -- Onix tunnels through the ground at 50 mph, and Sandshrew digs deep burrows in dry terrain to live in."),
], exclude=ex("genus:mouse",
  extra=["Pikachu","Raichu","Sandslash","Raticate","Alakazam","Exeggutor","Slowbro","Zapdos","Moltres","Chansey","Jynx","Hypno","Starmie","Lapras","Vaporeon","Mew",
         "Geodude","Graveler","Magnemite","Magneton","Voltorb","Electrode","Diglett","Dugtrio","Cubone","Marowak","Kabuto","Kabutops","Omanyte","Omastar",
         "Haunter","Gastly","Abra","Kadabra","Rhyhorn","Rhydon","Nidoran♀","Nidoran♂",
         "Jolteon","Flareon","Tentacruel","Victreebel","Vileplume","Venusaur","Magmar","Gyarados","Dragonite","Mr. Mime","Dewgong","Seel","Cloyster",
         "Krabby","Kingler","Aerodactyl","Golbat","Zubat","Arbok","Ekans","Parasect","Paras"]),
  hints={"Rattata":("FANGS",2,"Rattata's big front fangs never stop growing -- it gnaws on anything to wear them down."),
         "Golem":("BOULDER",2,"Golem's body is a ball of rock -- it rolls down mountainsides like a living boulder."),
         "Sandshrew":("CURL",2,"Sandshrew curls into a tight ball to protect itself from attackers."),
         "Mewtwo":("CLONE",4,"Mewtwo was cloned from Mew's DNA by scientists -- and engineered to be the strongest Pokémon."),
         "Gengar":("SHADOW",3,"Gengar hides in darkness and loves to pretend to be your own shadow."),
         "Articuno":("FROST",2,"Articuno is the legendary bird of ice -- freezing air trails from its wings."),
         "Ditto":("COPY",3,"Ditto rearranges its cells to copy anything it sees."),
         "Onix":("TUNNEL",3,"Onix burrows through the earth at 50 mph, leaving tunnels behind it."),
         "Porygon":("DIGITAL",3,"Porygon is made of computer code -- the first artificial Pokémon, able to live in cyberspace.")})

# ===== 4-week gap fill (nightly 2026-11-29) =====
PARADOX = [n for n,r in FACTS.items() if r["genus"]=="Paradox Pokémon"]
def egg(*eggs): return [n for n,r in FACTS.items() if set(eggs)&set(r["egg"])]
def genus(*gs): return [n for n,r in FACTS.items() if r["genus"] in gs]

# ===== 12-10 Thu : HARD (gen1; mixed already live) =====
board("2026-12-10","gen1","Hard",[
  ("ROCKET",3,"trainer:team-rocket",["Meowth","Victreebel"],"Both belong to Team Rocket's bumbling trio in the anime: Meowth is Jessie and James's talking partner, and James's Victreebel was famous for greeting him by swallowing his head."),
  ("SHELLFISH",4,"genus:shellfish",["Blastoise","Kabuto"],"A Pokédex category trick: Blastoise and Kabuto are both officially the 'Shellfish Pokémon' -- a turtle with water cannons and an ancient horseshoe-crab fossil."),
  ("FLOWER",2,"sprite:flower",["Venusaur","Gloom"],"Look at the sprites: Venusaur carries a huge pink flower on its back, and Gloom wears a big red-orange flower on its head -- both are based on the rafflesia, the world's biggest bloom."),
  ("TELEPORT",4,"move:teleport",["Abra"],"Abra famously knows only one move when you catch it -- Teleport -- and uses it to vanish the moment it senses danger, even while asleep."),
  ("TEMPER",3,"lore:anger",["Primeape","Tauros"],"Both are notorious hotheads: the Pokédex says Primeape flies into a rage at the slightest thing and won't stop chasing you, and Tauros is a wild bull that charges furiously while whipping itself with its three tails."),
], exclude=sorted(set(ex("trainer:Giovanni","trainer:James","trainer:Jessie","trainer:Team Rocket",
    extra=["Arbok","Ekans","Koffing","Weezing","Persian","Lickitung","Rhyhorn","Rhydon","Nidoqueen","Nidoking","Dugtrio","Kangaskhan",
           "Kabutops","Squirtle","Wartortle","Shellder","Cloyster","Omanyte","Omastar","Krabby","Kingler","Slowbro",
           "Bulbasaur","Ivysaur","Oddish","Vileplume","Bellsprout","Weepinbell","Exeggutor","Tangela",
           "Kadabra","Alakazam","Mew","Mewtwo","Mr. Mime","Drowzee","Hypno","Jynx","Slowpoke",
           "Mankey","Gyarados","Ponyta","Rapidash","Nidorino","Marowak","Cubone","Machamp"]))),
  hints={"Meowth":("COIN",2,"Meowth has a gold coin on its forehead and loves anything round and shiny."),
         "Victreebel":("VINE",2,"Victreebel lures prey with the long vine on its head, then swallows them whole."),
         "Blastoise":("SPOUTS",2,"Blastoise has two water spouts poking out of its shell that fire high-pressure jets."),
         "Kabuto":("DOME",3,"Kabuto is revived from the Dome Fossil -- an ancient shelled sea creature."),
         "Venusaur":("PETALS",2,"Venusaur's back flower opens wide to soak up sunlight."),
         "Gloom":("DROOL",3,"Gloom drools a sticky nectar that smells unbearably foul."),
         "Abra":("NAPS",3,"Abra sleeps for 18 hours a day -- and can still teleport away in its sleep."),
         "Tauros":("TAILS",2,"Tauros has three long tails it lashes like whips."),
         "Primeape":("FURY",3,"Primeape is always furious, and gets even angrier if you look at it.")})

# ===== 12-13 Sun : EVIL =====
board("2026-12-13","gen1","Evil",[
  ("DRILL",4,"genus:drill",["Rhydon","Nidoqueen","Nidoking"],"A Pokédex category trick: Rhydon, Nidoqueen and Nidoking are all officially classified as the 'Drill Pokémon' -- three armoured, horned brutes."),
  ("MONSTER",5,"egg:monster",["Nidoking","Rhydon","Kangaskhan","Wartortle"],"A breeding secret: Nidoking, Rhydon, Kangaskhan and Wartortle all sit in the Monster Egg Group, the games' family of big, reptile-or-beast-shaped Pokémon. (Nidoqueen can't breed at all, so she's left out.)"),
  ("HARDEN",4,"move:harden",["Metapod","Kakuna"],"Metapod and Kakuna can do nothing but Harden -- the anime even staged a whole standoff where Ash's Metapod and a Samurai's Kakuna just Hardened at each other."),
  ("LONGEVITY",3,"lore:longevity",["Wartortle","Ninetales"],"Both are symbols of long life in the Pokédex: Wartortle's furry tail 'is a symbol of its longevity', and Ninetales is said to live for a thousand years."),
  ("PHOENIX",5,"myth:phoenix",["Moltres"],"Moltres is the legendary firebird -- a phoenix that is said to bring spring when it appears and to heal itself by bathing in lava."),
], exclude=sorted(set(egg("monster")+genus("Drill Pokémon","Poison Pin Pokémon","Flame Pokémon")+[
    "Rhyhorn","Beedrill","Diglett","Dugtrio","Sandshrew","Sandslash","Goldeen","Seaking","Gengar","Gyarados","Dragonite","Aerodactyl",
    "Caterpie","Weedle","Krabby","Kingler","Staryu","Starmie","Grimer","Muk","Onix","Shellder","Cloyster","Kabuto","Kabutops","Omanyte","Omastar","Geodude","Graveler","Golem",
    "Vulpix","Mew","Alakazam","Chansey","Clefairy","Clefable","Articuno","Zapdos","Charizard","Flareon","Fearow","Pidgeot","Ponyta","Rapidash","Magmar","Arcanine","Growlithe","Butterfree","Venomoth","Paras","Parasect"])),
  hints={"Rhydon":("HORN",2,"Rhydon's spinning horn can bore through solid rock."),
         "Nidoqueen":("ARMOUR",2,"Nidoqueen's body is covered in hard, needle-like scales that work like armour."),
         "Nidoking":("THRASH",3,"Nidoking's thick tail can snap a telephone pole like a twig."),
         "Kangaskhan":("JOEY",3,"Kangaskhan raises its baby in its belly pouch, like a kangaroo."),
         "Wartortle":("EARS",2,"Wartortle has big furry ears and a fluffy white tail."),
         "Metapod":("SHELL",2,"Metapod is a green chrysalis with a steel-hard shell, waiting to become Butterfree."),
         "Kakuna":("COCOON",2,"Kakuna is a yellow cocoon that hangs motionless until it becomes Beedrill."),
         "Ninetales":("FOX",3,"Ninetales is a stunning golden fox with nine flowing tails."),
         "Moltres":("FLAMES",2,"Moltres's wings are made of blazing flames.")})
board("2026-12-13","mixed","Evil",[
  ("PARADOX",4,"genus:paradox",["Great Tusk","Iron Moth","Scream Tail"],"All three are Paradox Pokémon from Scarlet & Violet: Great Tusk and Scream Tail are ancient-past versions of Donphan and Jigglypuff, while Iron Moth is a robotic future Volcarona."),
  ("PACHYDERM",4,"arch:pachyderm",["Great Tusk","Copperajah"],"Both are thick-skinned elephants: Great Tusk is a prehistoric, mammoth-like Donphan, and Copperajah is a huge copper elephant whose trunk can knock down mountains."),
  ("HEAVY-METAL",5,"ability:Heavy Metal",["Copperajah","Aron","Bronzor"],"Copperajah, Aron and Bronzor can all have the Ability Heavy Metal, which doubles the Pokémon's weight -- making it harder to toss around and boosting moves like Heavy Slam."),
  ("MARNIE",4,"trainer:Marnie",["Morpeko","Grimmsnarl","Scrafty"],"All three are on Marnie's team in Pokémon Sword & Shield: her partner Morpeko rides on her shoulder, Grimmsnarl is her Gigantamax ace, and Scrafty is one of her Dark-type regulars."),
  ("FAIRY",1,"type:fairy",["Scream Tail","Grimmsnarl"],"Scream Tail (Fairy/Psychic) and Grimmsnarl (Dark/Fairy) are the board's only Fairy-types -- the one easy anchor on an Evil board."),
], exclude=sorted(set(PARADOX+ex("arch:pachyderm","arch:elephant","arch:mammoth","ability:Heavy Metal","trainer:Marnie",
    extra=["Phanpy","Donphan","Cufant","Rhyhorn","Rhydon","Rhyperior","Hippopotas","Hippowdon","Mamoswine","Piloswine","Swinub","Nidoking","Nidoqueen",
           "Liepard","Purrloin","Toxicroak","Croagunk","Scraggy","Impidimp","Morgrem","Jigglypuff","Igglybuff","Wigglytuff","Volcarona","Larvesta","Amoonguss","Misdreavus","Delibird",
           "Lairon","Aggron","Bronzong","Duraludon","Archaludon","Registeel","Steelix","Tinkaton","Genesect","Frosmoth","Snom","Meltan","Melmetal","Dustox","Venomoth","Mothim"]))-{"Great Tusk","Iron Moth","Scream Tail","Copperajah","Aron","Bronzor","Morpeko","Grimmsnarl","Scrafty"}),
  hints={"Great Tusk":("IVORY",2,"Great Tusk is a hairy, prehistoric beast with two enormous ivory tusks."),
         "Iron Moth":("ROBOT",3,"Iron Moth looks like a robotic moth from the far future."),
         "Scream Tail":("PINK",2,"Scream Tail is a fluffy pink ancient creature with a long, wild tail."),
         "Copperajah":("TRUNK",2,"Copperajah's mighty trunk can lift and fling enormous loads."),
         "Aron":("ARMOUR",2,"Aron is covered in steel armour and munches on iron ore -- even railway tracks."),
         "Bronzor":("DISC",2,"Bronzor is a round bronze disc with patterns like an ancient mirror."),
         "Morpeko":("HUNGRY",3,"Morpeko switches to its angry Hangry Mode when it gets too hungry."),
         "Grimmsnarl":("HAIR",2,"Grimmsnarl wraps its long hair around its body like muscles."),
         "Scrafty":("HOODIE",2,"Scrafty pulls its baggy, shed skin up like a pair of trousers and a hood.")})
def colour2(c): return [n for n,r in FACTS.items() if r["color_secondary"]==c or r["color_primary"]==c]

# ===== 12-14 Mon : EASY =====
board("2026-12-14","gen1","Easy",[
  ("WATER",1,"type:water",["Poliwag","Seaking"],"Poliwag and Seaking are the board's Water-types -- a swirly tadpole and a horned goldfish."),
  ("BUG",1,"type:bug",["Beedrill","Paras","Pinsir"],"Beedrill, Paras and Pinsir are the board's Bug-types -- a giant wasp, a little bug with mushrooms on its back and a stag beetle with huge pincers."),
  ("PSYCHIC",1,"type:psychic",["Kadabra","Drowzee","Mr. Mime"],"Kadabra, Drowzee and Mr. Mime are the board's Psychic-types -- a spoon-bender, a dream-eating tapir and a mime who builds invisible walls."),
  ("CAT",3,"arch:cat",["Persian"],"Persian is the Classy Cat Pokémon -- a sleek, elegant feline with a red gem set in its forehead."),
], exclude=["Meowth","Mew","Mewtwo","Abra","Alakazam","Hypno","Jynx","Slowpoke","Slowbro","Starmie","Exeggcute","Exeggutor","Eevee","Jolteon","Flareon","Vaporeon",
            "Caterpie","Metapod","Weedle","Kakuna","Butterfree","Parasect","Venonat","Venomoth","Scyther","Goldeen","Poliwhirl","Poliwrath"],
  hints={"Poliwag":("BELLY",2,"Poliwag's belly has a black-and-white spiral -- it's actually its see-through skin showing its insides."),
         "Seaking":("GOLDFISH",3,"Seaking looks like a fancy goldfish with a big horn on its head."),
         "Beedrill":("BARBS",2,"Beedrill has three venomous stingers -- one on each arm and one on its tail."),
         "Paras":("MUSHROOMS",2,"Paras has two red mushrooms growing on its back."),
         "Pinsir":("HORNS",2,"Pinsir grips its prey between the two huge, spiky horns on its head."),
         "Kadabra":("SPOON",2,"Kadabra holds a silver spoon that amplifies its psychic waves."),
         "Drowzee":("DREAMS",3,"Drowzee eats people's dreams while they sleep."),
         "Mr. Mime":("GLOVES",2,"Mr. Mime has big round hands like a mime's gloves."),
         "Persian":("JEWEL",2,"Persian has a shining red jewel in the middle of its forehead.")})
board("2026-12-14","mixed","Easy",[
  ("GHOST",1,"type:ghost",["Duskull","Misdreavus","Honedge"],"Duskull, Misdreavus and Honedge are the board's Ghost-types -- a floating skull-faced spirit, a shrieking little ghost and a haunted sword."),
  ("STEEL",1,"type:steel",["Honedge","Skarmory","Pawniard"],"Honedge, Skarmory and Pawniard are the board's Steel-types -- a sword, an armoured bird and a bladed chess pawn. Honedge counts for Ghost too!"),
  ("YELLOW",1,"colour:yellow",["Chingling","Sunkern","Combee"],"Chingling, Sunkern and Combee are the board's yellow Pokémon -- a little bell, a sunflower seed and a trio of honeycomb bees."),
  ("BEAR",3,"arch:bear",["Pancham"],"Pancham is a little panda cub -- the Playful Pokémon, who chews a leaf and scowls to look tough."),
], exclude=sorted(set(colour2("yellow")+ex("arch:bear","arch:panda",extra=["Teddiursa","Ursaring","Ursaluna","Cubchoo","Beartic","Pangoro","Kubfu","Urshifu","Bewear","Stufful","Spinda","Snorlax","Munchlax","Komala","Swablu","Altaria","Xurkitree"]))),
  hints={"Duskull":("MASK",2,"Duskull's face looks like a skull mask with a single red eye peering through."),
         "Misdreavus":("SHRIEK",3,"Misdreavus loves to frighten people by shrieking and sobbing in the night."),
         "Honedge":("SWORD",2,"Honedge is a haunted sword with a blue tassel and a single eye."),
         "Skarmory":("RAZOR",2,"Skarmory is an armoured bird with razor-sharp steel wings."),
         "Pawniard":("CHESS",3,"Pawniard is based on a pawn from chess, with blades all over its body."),
         "Chingling":("BELL",2,"Chingling is shaped like a little bell and rings as it hops along."),
         "Sunkern":("SEED",2,"Sunkern is a little sunflower seed that drops from the sky."),
         "Combee":("HIVE",3,"Combee is three little bees stuck together, always busy gathering honey for their hive."),
         "Pancham":("LEAF",2,"Pancham always has a leaf in its mouth.")})

# ===== 12-15 Tue : MEDIUM =====
board("2026-12-15","gen1","Medium",[
  ("FIRE",1,"type:fire",["Charmeleon","Arcanine","Flareon","Rapidash"],"Charmeleon, Arcanine, Flareon and Rapidash are the board's Fire-types -- a flame-tailed lizard, a majestic dog, a fluffy Eeveelution and a galloping fire horse."),
  ("POISON",1,"type:poison",["Venonat","Nidorino","Golbat"],"Venonat, Nidorino and Golbat are the board's Poison-types -- a fuzzy bug with big red eyes, a spiky horned rabbit and a big-mouthed bat."),
  ("DUCK",3,"arch:duck",["Farfetch'd"],"Farfetch'd is a wild duck -- the Wild Duck Pokémon -- that carries a leek stalk everywhere and fights with it like a sword."),
  ("SPIRAL",2,"sprite:swirl",["Poliwhirl"],"Look at the sprite: Poliwhirl has a big black-and-white spiral on its belly -- staring at it is said to make you sleepy."),
], exclude=sorted(set(["Psyduck","Golduck","Poliwag","Poliwrath","Pidgey","Pidgeotto","Pidgeot","Doduo","Dodrio","Spearow","Fearow","Zubat","Venomoth","Hypno","Drowzee","Abra","Kadabra","Alakazam","Seaking","Goldeen","Omanyte","Omastar","Shellder","Cloyster"])),
  hints={"Charmeleon":("CLAWS",2,"Charmeleon slashes with sharp claws and has a flame burning on its tail."),
         "Arcanine":("MANE",2,"Arcanine has a big fluffy mane and orange fur with black stripes."),
         "Flareon":("FLUFFY",2,"Flareon has a huge fluffy collar of fur and a bushy tail."),
         "Rapidash":("HORSE",3,"Rapidash is a horse with a blazing mane and a single horn."),
         "Venonat":("EYES",2,"Venonat has huge red compound eyes that work like radar."),
         "Nidorino":("HORN",2,"Nidorino has a big poisonous horn on its forehead."),
         "Golbat":("FANGS",2,"Golbat has a huge mouth full of fangs for draining blood."),
         "Farfetch'd":("LEEK",2,"Farfetch'd always carries a leek, which it uses like a sword."),
         "Poliwhirl":("FROG",3,"Poliwhirl is a grown-up tadpole that can live on land or in water.")})
board("2026-12-15","mixed","Medium",[
  ("PINK",1,"colour:pink",["Corsola","Hoppip","Skitty"],"Corsola, Hoppip and Skitty are the board's pink Pokémon -- a living coral, a floating cottonweed and a playful kitten."),
  ("FIGHTING",1,"type:fighting",["Mienfoo","Makuhita","Riolu"],"Mienfoo, Makuhita and Riolu are the board's Fighting-types -- a kung-fu weasel, a young sumo wrestler and the pup that grows into Lucario."),
  ("NUT",3,"food:acorn",["Seedot"],"Seedot is a living acorn -- it hangs from tree branches looking exactly like a nut, and loves to startle Pokémon that peck at it."),
  ("ANCHOR",3,"object:anchor",["Dhelmise"],"Dhelmise is a ship's anchor tangled in seaweed -- the seaweed is the actual Pokémon, which swings the anchor at its prey."),
  ("REEF",4,"habitat:reef",["Corsola","Mareanie"],"Both live on coral reefs: Corsola's branches form whole reefs in warm southern seas, and Mareanie roams the seabed eating those very branches."),
], exclude=sorted(set(colour2("pink")+["Toxapex","Luvdisc","Alomomola","Cursola","Clauncher","Clawitzer","Mantyke","Mantine","Bruxish","Pyukumuku","Wishiwashi","Clamperl","Pincurchin","Remoraid","Octillery","Staryu","Starmie","Finneon","Lumineon",
            "Nuzleaf","Shiftry","Skwovet","Greedent","Pachirisu","Treecko","Applin","Phantump","Wailmer","Wailord","Delcatty","Skiploom","Jumpluff","Cherubi","Cherrim","Seedot","Shroomish","Foongus","Carracosta","Tirtouga"])-{"Corsola","Hoppip","Skitty","Seedot"}),
  hints={"Corsola":("WARM",3,"Corsola lives in warm, shallow seas, and the branches on its back grow back if they snap off."),
         "Hoppip":("FLOATS",2,"Hoppip is so light it floats on the wind, steering with the leaves on its head."),
         "Skitty":("TAIL",2,"Skitty loves to chase its own tail until it gets dizzy."),
         "Mienfoo":("KUNGFU",3,"Mienfoo is a weasel that has mastered kung fu, striking in a flurry of blows."),
         "Makuhita":("SUMO",3,"Makuhita is a young sumo wrestler that trains by slapping trees."),
         "Riolu":("AURA",3,"Riolu can sense the aura of people and Pokémon around it."),
         "Seedot":("BRANCH",2,"Seedot hangs from a tree branch by the stalk on its head."),
         "Dhelmise":("KELP",2,"Dhelmise is a clump of green kelp-like seaweed attached to an anchor."),
         "Mareanie":("SPIKES",2,"Mareanie has poisonous spikes on its head that it stabs into prey.")})

# ===== 12-16 Wed : CHALLENGING (mixed; gen1 already live) =====
board("2026-12-16","mixed","Challenging",[
  ("DRAGON",1,"type:dragon",["Goomy","Jangmo-o","Noibat","Applin"],"Goomy, Jangmo-o, Noibat and Applin are the board's Dragon-types -- yes, even little Applin, a dragon hiding inside an apple."),
  ("FRUIT",3,"food:fruit",["Tropius","Bounsweet","Applin"],"Three fruity Pokémon: Tropius grows bunches of delicious bananas around its neck, Bounsweet is a sweet-smelling round berry, and Applin lives inside an apple."),
  ("RIBBONS",2,"sprite:ribbons",["Sylveon"],"Look at the sprite: Sylveon trails long pink-and-blue ribbon-like feelers, which it wraps around its trainer's arm to sense their feelings."),
  ("BOSS",4,"genus:big-boss",["Honchkrow"],"A Pokédex category: Honchkrow is officially the 'Big Boss Pokémon' -- a mob-boss crow in a fedora-like crest that commands flocks of Murkrow."),
  ("SNOOZE",3,"lore:asleep",["Komala"],"Komala never wakes up: the Pokédex says it is born asleep and dies asleep, spending its whole life dozing while hugging its log -- it even battles in its sleep."),
], exclude=sorted(set(["Tsareena","Steenee","Exeggcute","Exeggutor","Cherubi","Cherrim","Flapple","Appletun","Dipplin","Hydrapple","Lotad","Lombre","Ludicolo","Pumpkaboo","Gourgeist","Seedot","Shuckle","Smoliv","Dolliv","Arboliva","Comfey",
    "Eevee","Vaporeon","Jolteon","Flareon","Espeon","Umbreon","Leafeon","Glaceon","Kirlia","Gardevoir","Lopunny","Furfrou",
    "Murkrow","Kingambit","Bisharp","Persian","Krookodile","Slaking","Mismagius","Hatterene",
    "Pecharunt","Greedent","Skwovet","Uxie","Mesprit","Azelf","Snorlax","Munchlax","Slakoth","Slaking","Teddiursa","Bewear","Stufful","Spinda","Drowzee","Hypno","Cubchoo"])),
  hints={"Goomy":("SLIMY",2,"Goomy is a tiny, slimy dragon coated in a slippery membrane."),
         "Jangmo-o":("SCALES",2,"Jangmo-o's scales clang together like a warning before it fights."),
         "Noibat":("EARS",2,"Noibat's huge ears fire out sound waves strong enough to stun a grown man."),
         "Applin":("CORE",3,"Applin is a tiny dragon that hides deep in the core of an apple."),
         "Tropius":("BANANAS",2,"Tropius grows bunches of tasty bananas around its neck."),
         "Bounsweet":("BERRY",3,"Bounsweet is a round, sweet-smelling berry that lures in hungry Pokémon."),
         "Sylveon":("FEELERS",2,"Sylveon's ribbon-like feelers can sense what others are feeling."),
         "Honchkrow":("FEDORA",2,"Honchkrow's head crest looks just like a gangster's fedora hat."),
         "Komala":("LOG",2,"Komala sleeps all day hugging a log it never lets go of.")})

# ===== 12-17 Thu : HARD =====
board("2026-12-17","gen1","Hard",[
  ("POWER-PLANT",4,"place:power-plant",["Zapdos","Electrode"],"Both lurk in Kanto's abandoned Power Plant in Red & Blue: Zapdos roosts at the very end, and Electrode disguise themselves as item Poké Balls to ambush trainers."),
  ("ASH",3,"trainer:ash",["Butterfree","Charizard","Pidgeot"],"All three belonged to Ash in the anime: his very first catch (Caterpie, which became Butterfree), the disobedient Charizard, and Pidgeot -- all three were released or left behind at some point."),
  ("LEECH-SEED",4,"move:leech-seed",["Ivysaur","Exeggcute"],"In Red & Blue only Bulbasaur's family and Exeggcute learn Leech Seed by levelling up -- the move plants a seed that drains the foe's HP every turn."),
  ("SERPENT",3,"arch:serpent",["Gyarados","Dragonair"],"Two great sea serpents: Gyarados is a furious water serpent that evolved from Magikarp, and Dragonair is a graceful serpent said to control the weather."),
  ("FEATHERS",2,"sprite:feathers",["Pidgeot","Zapdos"],"Look at the sprites: Pidgeot's long plume of head feathers and Zapdos's spiky, jagged plumage are the board's only feathers."),
], exclude=sorted(set(["Pikachu","Raichu","Magnemite","Magneton","Voltorb","Electabuzz","Grimer","Muk","Jolteon",
    "Caterpie","Metapod","Pidgey","Pidgeotto","Bulbasaur","Venusaur","Charmander","Charmeleon","Squirtle","Krabby","Kingler","Primeape","Tauros","Lapras","Snorlax","Haunter","Exeggutor",
    "Ekans","Arbok","Dratini","Dragonite","Onix","Seadra","Magikarp",
    "Spearow","Fearow","Doduo","Dodrio","Farfetch'd","Articuno","Moltres","Aerodactyl"])),
  hints={"Zapdos":("THUNDER",3,"Zapdos is the legendary bird of lightning -- it appears from thunderclouds."),
         "Electrode":("BALL",2,"Electrode looks just like a giant Poké Ball turned upside down."),
         "Butterfree":("SCALES",2,"Butterfree's wings are coated in toxic powdery scales."),
         "Charizard":("WINGS",2,"Charizard flies on big orange-and-teal wings and breathes fire."),
         "Pidgeot":("CREST",2,"Pidgeot has a long, colourful crest of feathers on its head."),
         "Ivysaur":("BUD",2,"Ivysaur has a big pink bud on its back that's about to bloom."),
         "Exeggcute":("SEEDS",3,"Exeggcute looks like eggs, but they are really seeds."),
         "Gyarados":("FURY",3,"Gyarados is famous for its furious temper -- it destroys everything around it."),
         "Dragonair":("ORBS",2,"Dragonair has crystal orbs on its neck and tail.")})
board("2026-12-17","mixed","Hard",[
  ("GUITAR",3,"music:guitar",["Toxtricity"],"Toxtricity is a punk rocker: it plays the rows of spikes on its chest like an electric guitar, strumming out loud electric riffs."),
  ("SPORE",4,"move:spore",["Breloom"],"Breloom's signature trick is Spore, a move that never misses at putting the target to sleep -- it then pummels them with its stretchy arms."),
  ("NIGHT",5,"evo:night",["Weavile","Gliscor","Amaura"],"They all evolve at night: Sneasel becomes Weavile while holding a Razor Claw, Gligar becomes Gliscor while holding a Razor Fang, and Amaura grows into Aurorus only if it levels up at night."),
  ("DESERT",3,"habitat:desert",["Cacturne","Hippowdon","Trapinch"],"All three are desert dwellers: Cacturne roams arid deserts, Hippowdon blasts sand from its body, and Trapinch digs pit traps in the dunes waiting for prey to fall in."),
  ("SOLDIER",3,"job:soldier",["Falinks"],"Falinks is a squad of six soldiers -- five troopers and a brass leader -- that march in formation and obey their leader's commands."),
], exclude=sorted(set(ex("trainer:Kabu",extra=[
    "Toxel","Kricketot","Kricketune","Rillaboom","Noivern","Noibat","Exploud","Chatot","Primarina","Meloetta","Jigglypuff",
    "Cacnea","Bramblin","Brambleghast","Maractus","Sandaconda","Silicobra","Krookodile","Krokorok","Sandile","Flygon","Vibrava","Helioptile","Heliolisk","Sigilyph","Hippopotas","Dwebble","Crustle","Larvitar","Sandshrew","Sandslash",
    "Numel","Camerupt","Gible","Gabite","Garchomp","Dugtrio","Diglett","Baltoy","Claydol","Yamask","Cofagrigus","Darumaka","Darmanitan","Larvesta","Volcarona","Scraggy","Scrafty",
    "Hoothoot","Noctowl","Murkrow","Honchkrow","Misdreavus","Mismagius","Lampent","Chandelure","Doublade","Aegislash","Lunatone","Cresselia","Darkrai","Chingling","Chimecho","Lycanroc","Rockruff","Aurorus","Sneasel","Gligar","Eevee",
    "Umbreon","Sneasler","Cosmog","Cosmoem","Lunala","Solgaleo","Thievul","Nickit","Fomantis","Lurantis","Kommo-o","Hakamo-o","Paras","Parasect","Shroomish","Foongus","Amoonguss","Brute Bonnet","Toedscool","Toedscruel","Morelull","Shiinotic","Durant","Vespiquen","Combee","Pawniard","Bisharp","Kingambit","Sirfetch'd","Escavalier"]))),
  hints={"Toxtricity":("PUNK",3,"Toxtricity is a punk-rock Pokémon with a spiky mohawk."),
         "Cacturne":("NEEDLES",2,"Cacturne is a walking cactus covered in sharp needles."),
         "Weavile":("CLAWS",2,"Weavile carves secret signs into trees with its sharp claws."),
         "Gliscor":("FANGS",2,"Gliscor hangs upside down from branches and swoops down with its fangs bared."),
         "Amaura":("FROZEN",3,"Amaura was revived from a fossil -- it lived in an ancient, frozen land."),
         "Breloom":("JABS",3,"Breloom throws lightning-fast punches with its stretchy arms."),
         "Hippowdon":("SAND",2,"Hippowdon blasts huge clouds of sand from the vents on its body."),
         "Trapinch":("JAWS",2,"Trapinch has an enormous head and powerful jaws that never let go."),
         "Falinks":("FORMATION",3,"Falinks march in formation behind their leader.")})

# ===== 12-18 Fri : HARD =====
board("2026-12-18","gen1","Hard",[
  ("PRIZE",4,"place:game-corner",["Porygon","Dratini"],"Both are Celadon Game Corner prizes in Red & Blue -- you had to win thousands of coins on the slot machines to swap for a Porygon or a Dratini."),
  ("SPEED",5,"stat:speed",["Jolteon","Aerodactyl","Dugtrio"],"The board's three fastest Pokémon: Jolteon and Aerodactyl both have a base Speed of 130, and Dugtrio 120 -- it can tunnel at 60 mph."),
  ("SNAKE",3,"arch:snake",["Ekans","Arbok","Dratini"],"Three snakes: Ekans and Arbok are cobras (their names are 'snake' and 'kobra' backwards), and Dratini is a long, serpentine baby dragon that sheds its skin as it grows."),
  ("BURROW",3,"lore:burrow",["Dugtrio","Sandslash"],"Both live underground: Dugtrio are mole-like triplets that tunnel up to 60 miles below the surface, and Sandslash burrows into dry sand and curls up to protect itself."),
  ("MUSHROOM",2,"sprite:mushroom",["Parasect"],"Look at the sprite: Parasect is almost entirely a giant red mushroom -- the fungus has taken over the bug underneath and controls it."),
], exclude=sorted(set([n for n in GEN1 if FACTS[n]["base"]["speed"]>=110]+["Abra","Clefairy","Nidorina","Nidorino","Scyther","Pinsir","Dragonair","Dragonite",
    "Onix","Gyarados","Seadra","Diglett","Sandshrew","Rhyhorn","Rhydon","Paras","Vileplume","Gloom","Oddish"])-{"Jolteon","Aerodactyl","Dugtrio"}),
  hints={"Porygon":("DIGITAL",3,"Porygon is a man-made Pokémon built from computer code."),
         "Dratini":("SHEDS",3,"Dratini keeps shedding its skin as it grows longer."),
         "Jolteon":("SPIKY",2,"Jolteon's fur stands up in sharp, electrified spikes."),
         "Aerodactyl":("AMBER",3,"Aerodactyl was revived from DNA found in a piece of old amber."),
         "Dugtrio":("MOLES",2,"Dugtrio is three little moles poking out of the ground."),
         "Ekans":("COILS",2,"Ekans coils up to rest and strikes quickly."),
         "Arbok":("HOOD",2,"Arbok's hood has a scary face pattern to frighten enemies."),
         "Sandslash":("SPINES",2,"Sandslash's back is covered in sharp spines."),
         "Parasect":("FUNGUS",3,"Parasect is a bug that has been taken over by the fungus on its back.")})
board("2026-12-18","mixed","Hard",[
  ("MALE",5,"gender:male",["Throh","Mothim","Braviary"],"A Pokédex secret: Throh, Mothim and Braviary are always male -- you will never find a female of any of them."),
  ("KAHILI",4,"trainer:Kahili",["Braviary","Toucannon"],"Both fly for Kahili, the golf-loving Flying-type Elite Four member in Pokémon Sun & Moon -- Toucannon is her ace and Braviary joins her in Ultra Sun & Moon."),
  ("ARCHER",3,"job:archer",["Decidueye"],"Decidueye is a hooded archer owl: it plucks arrow-quills from its wings and fires them with pinpoint accuracy."),
  ("FLEECE",2,"sprite:wool",["Mareep","Wooloo"],"Look at the sprites: Mareep and Wooloo are both covered in a big, fluffy white fleece -- Mareep's even stores static electricity."),
  ("PIG",3,"arch:pig",["Spoink","Lechonk"],"Two little pigs: Spoink is a bouncing pig balancing a pearl on its head, and Lechonk is a grey piglet that sniffs out food."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gender"]=="male-only"]+["Skarmory","Crobat","Oricorio","Pikipek","Trumbeak","Rufflet",
    "Rowlet","Dartrix","Flaaffy","Ampharos","Dubwool","Swablu","Altaria","Cottonee","Whimsicott","Bouffalant","Eldegoss","Gossifleur","Furfrou",
    "Grumpig","Oinkologne","Tepig","Pignite","Emboar","Swinub","Piloswine","Mamoswine","Mankey","Primeape","Annihilape","Sawk"])-{"Throh","Mothim","Braviary"}),
  hints={"Throh":("JUDO",3,"Throh is a judo master that throws foes much bigger than itself."),
         "Mothim":("NECTAR",3,"Mothim flutters at night stealing nectar from Combee's hives."),
         "Braviary":("EAGLE",3,"Braviary is a brave, battle-scarred eagle."),
         "Toucannon":("BEAK",2,"Toucannon's huge beak heats up and fires seeds like bullets."),
         "Decidueye":("HOOD",2,"Decidueye wears a leafy hood over its head."),
         "Mareep":("STATIC",3,"Mareep's fluffy coat builds up static electricity."),
         "Wooloo":("FLUFFY",2,"Wooloo is so fluffy it can roll down hills without getting hurt."),
         "Spoink":("BOUNCE",3,"Spoink bounces on its springy tail -- if it stops, its heart stops."),
         "Lechonk":("SNOUT",2,"Lechonk uses its sensitive snout to sniff out food.")})

# ===== 12-19 Sat : BRUTAL (gen1; mixed already live) =====
board("2026-12-19","gen1","Brutal",[
  ("FIRE-STONE",5,"evo:fire-stone",["Vulpix","Growlithe","Eevee"],"A Fire Stone evolves all three: Vulpix becomes Ninetales, Growlithe becomes Arcanine, and Eevee becomes Flareon."),
  ("THUNDER-STONE",5,"evo:thunder-stone",["Pikachu","Eevee"],"A Thunder Stone evolves both: Pikachu into Raichu and Eevee into Jolteon. Eevee is the double -- it reacts to both stones!"),
  ("MOUSE",4,"genus:mouse",["Pikachu","Rattata"],"A Pokédex category: Pikachu and Rattata are both officially the 'Mouse Pokémon'."),
  ("NORMAL",1,"type:normal",["Eevee","Rattata","Lickitung","Pidgey"],"Eevee, Rattata, Lickitung and Pidgey are the board's Normal-types -- one of two easy anchors on a Brutal board."),
  ("PURPLE",1,"colour:purple",["Rattata","Nidoran♂","Zubat"],"Rattata, Nidoran♂ and Zubat are the board's purple Pokémon -- a gnawing rat, a spiky little poison rabbit and a blue-and-purple cave bat."),
], exclude=sorted(set(["Ninetales","Arcanine","Flareon","Raichu","Jolteon","Vaporeon","Gloom","Weepinbell","Exeggcute","Poliwhirl","Shellder","Staryu","Nidorina","Nidorino","Clefairy","Jigglypuff",
    "Raticate","Sandshrew","Sandslash","Nidorino","Nidoking","Golbat"]+colour2("purple"))-{"Rattata","Nidoran♂","Zubat"}),
  hints={"Vulpix":("SIX",3,"Vulpix is born with one white tail that splits into six as it grows."),
         "Growlithe":("LOYAL",3,"Growlithe is fiercely loyal and will bark to protect its trainer."),
         "Nidoking":("TAIL",2,"Nidoking's thick tail can snap a telephone pole like a twig."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in its red cheek pouches."),
         "Rattata":("TEETH",2,"Rattata's front teeth never stop growing, so it gnaws on everything."),
         "Nidoran♂":("EARS",2,"Nidoran♂ has huge ears that it twitches to listen for danger."),
         "Lickitung":("TONGUE",2,"Lickitung's tongue is twice as long as its body."),
         "Pidgey":("BIRD",3,"Pidgey is a gentle little bird that kicks up sand to blind enemies."),
         "Zubat":("EYELESS",3,"Zubat has no eyes -- it flies through dark caves using ultrasonic waves.")})

# ===== 12-20 Sun : EVIL =====
board("2026-12-20","gen1","Evil",[
  ("TRADE",5,"evo:trade",["Kadabra","Haunter","Graveler"],"All three only evolve when you trade them to another player: Kadabra into Alakazam, Haunter into Gengar and Graveler into Golem."),
  ("CURSE",4,"lore:curse",["Haunter","Ninetales"],"Both lay curses in the Pokédex: grab one of Ninetales' tails and it will curse you for a thousand years, while Haunter's ghostly lick leaves its victim shivering under a curse until the end."),
  ("HUMAN-LIKE",5,"egg:humanshape",["Kadabra","Hypno","Electabuzz","Mr. Mime"],"A breeding secret: Kadabra, Hypno, Electabuzz and Mr. Mime all belong to the Human-Like Egg Group -- the games' family for Pokémon built on a human-shaped body."),
  ("SURGE",3,"trainer:surge",["Raichu","Electabuzz"],"Both fight for Lt. Surge, Vermilion City's 'Lightning American' Gym Leader: Raichu is his ace in Red & Blue, and Electabuzz joins his team when you rematch him in Gold & Silver."),
  ("ALOLA",4,"region:alola-form",["Raichu","Graveler","Persian","Ninetales"],"All four got a new regional form in Pokémon Sun & Moon: Alolan Raichu surfs on its tail, Alolan Graveler is studded with magnetic crystals, Alolan Persian is a haughty round-faced cat, and Alolan Ninetales is an icy Ice/Fairy fox."),
], exclude=sorted(set(["Machoke","Gastly","Gengar","Cubone","Marowak","Vulpix","Mewtwo","Mew","Drowzee","Poliwag","Poliwhirl","Poliwrath","Exeggcute","Exeggutor",
    "Abra","Alakazam","Machop","Machamp","Hitmonlee","Hitmonchan","Jynx","Magmar","Voltorb","Electrode","Magnemite","Magneton",
    "Rattata","Raticate","Sandshrew","Sandslash","Vulpix","Diglett","Dugtrio","Meowth","Geodude","Golem","Grimer","Muk","Marowak","Pikachu"])),
  hints={"Kadabra":("SPOON",2,"Kadabra holds a silver spoon that amplifies its psychic waves."),
         "Haunter":("TONGUE",2,"Haunter licks its victims with a gaseous tongue that makes them shiver."),
         "Graveler":("BOULDER",2,"Graveler rolls down mountain paths like a boulder."),
         "Hypno":("PENDULUM",2,"Hypno carries a pendulum on a string to hypnotise people."),
         "Electabuzz":("STRIPES",2,"Electabuzz has yellow fur with black, lightning-like stripes."),
         "Raichu":("TAIL",2,"Raichu's long, thin tail acts as an earth wire for its electricity."),
         "Persian":("JEWEL",2,"Persian has a shining red jewel in the middle of its forehead."),
         "Ninetales":("GOLDEN",2,"Ninetales has a gorgeous golden coat and many flowing tails."),
         "Mr. Mime":("BARRIER",3,"Mr. Mime builds invisible barriers in the air with its fingertips.")})
board("2026-12-20","mixed","Evil",[
  ("GUARDIAN",4,"lore:guardian",["Tapu Koko","Tapu Lele","Tapu Bulu"],"All three are guardian deities of the Alola islands -- Tapu Koko protects Melemele, Tapu Lele guards Akala and Tapu Bulu watches over Ula'ula."),
  ("PSYCHIC-SURGE",5,"ability:Psychic Surge",["Tapu Lele","Indeedee"],"Both can have the Ability Psychic Surge, which turns the battlefield into Psychic Terrain the moment they enter -- boosting Psychic moves and blocking priority attacks."),
  ("GRASSY-SURGE",5,"ability:Grassy Surge",["Tapu Bulu","Rillaboom"],"Both can have the Ability Grassy Surge, which covers the battlefield in Grassy Terrain when they enter, healing grounded Pokémon a little each turn."),
  ("GALAR",3,"region:galar",["Indeedee","Arrokuda","Eiscue","Rillaboom","Clobbopus"],"All five debuted in the Galar region, in Pokémon Sword & Shield -- a butler-like psychic, a spear-nosed barracuda, an ice-cube-headed penguin, the drumming Grass starter and a punchy little octopus."),
  ("CEPHALOPOD",4,"arch:cephalopod",["Clobbopus","Inkay"],"Both are cephalopods: Clobbopus is an octopus that punches with its tentacles, and Inkay is a squid that flashes hypnotic lights."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["region"]=="Galar"]+[n for n,r in FACTS.items() if r["genus"]=="Land Spirit Pokémon"]+[
    "Weezing","Octillery","Remoraid","Malamar","Grapploct","Omanyte","Omastar","Uxie","Mesprit","Azelf","Kubfu","Urshifu","Cosmog","Cosmoem","Solgaleo","Lunala","Necrozma","Magearna","Marshadow","Zeraora"])
  -{"Indeedee","Arrokuda","Eiscue","Rillaboom","Clobbopus","Tapu Koko","Tapu Lele","Tapu Bulu"}),
  hints={"Tapu Koko":("ROOSTER",3,"Tapu Koko's shell-like armour is crested like a rooster, and it loves to fight."),
         "Tapu Lele":("BUTTERFLY",3,"Tapu Lele flutters about like a butterfly, scattering healing scales."),
         "Tapu Bulu":("HORNS",2,"Tapu Bulu has huge bull-like horns on its shell."),
         "Indeedee":("ANTENNAE",2,"Indeedee senses feelings through the antenna-like horns on its head."),
         "Rillaboom":("DRUM",2,"Rillaboom beats a drum made from a tree stump."),
         "Arrokuda":("SPEAR",2,"Arrokuda's jaw is shaped like a spear, which it uses to strike prey."),
         "Eiscue":("ICECUBE",2,"Eiscue keeps its head inside a block of ice like an ice cube."),
         "Clobbopus":("TENTACLES",2,"Clobbopus throws punches with its tentacles."),
         "Inkay":("SQUID",3,"Inkay is a little squid that flips upside down to attack.")})

# ===== 12-21 Mon : EASY =====
board("2026-12-21","gen1","Easy",[
  ("GRASS",1,"type:grass",["Oddish","Bellsprout","Tangela","Bulbasaur"],"Oddish, Bellsprout, Tangela and Bulbasaur are the board's Grass-types -- a walking weed, a bell-shaped flower, a tangle of vines and the very first Pokémon in the Pokédex."),
  ("ROCK",1,"type:rock",["Omanyte","Rhyhorn"],"Omanyte and Rhyhorn are the board's Rock-types -- an ancient spiral-shelled fossil and a charging rocky rhino."),
  ("FLYING",1,"type:flying",["Spearow","Doduo"],"Spearow and Doduo are the board's Flying-types -- a scrappy little sparrow and a two-headed running bird."),
  ("LIZARD",3,"arch:lizard",["Charmander"],"Charmander is the Lizard Pokémon -- a little fire lizard whose tail flame shows how healthy it is."),
], exclude=["Charmeleon","Charizard","Krabby","Kingler","Kabuto","Kabutops","Paras","Parasect","Pinsir","Shellder","Cloyster","Omastar","Rhydon","Fearow","Dodrio","Pidgey","Pidgeotto","Pidgeot","Gloom","Vileplume","Weepinbell","Victreebel","Ivysaur","Venusaur","Exeggcute","Exeggutor"],
  hints={"Oddish":("WEED",3,"Oddish looks like a walking weed with leaves sprouting from its head."),
         "Bellsprout":("STALK",2,"Bellsprout has a thin stalk-like body topped with a bell-shaped head."),
         "Tangela":("VINES",2,"Tangela is completely hidden under a mass of blue vines."),
         "Bulbasaur":("SEED",2,"Bulbasaur was born with a plant seed on its back."),
         "Omanyte":("SPIRAL",2,"Omanyte has a spiral shell, like an ancient ammonite."),
         "Rhyhorn":("RHINO",3,"Rhyhorn charges like a rocky rhino and forgets why it started running."),
         "Spearow":("PECK",3,"Spearow is a short-tempered little bird that pecks at anything."),
         "Doduo":("HEADS",2,"Doduo has two heads that think as a pair."),
         "Charmander":("TAILFLAME",2,"Charmander has a flame burning on the tip of its tail.")})
board("2026-12-21","mixed","Easy",[
  ("DARK",1,"type:dark",["Purrloin","Nickit","Deino"],"Purrloin, Nickit and Deino are the board's Dark-types -- a sly kitten, a sneaky fox and a blind little dragon."),
  ("FAIRY",1,"type:fairy",["Snubbull","Togepi"],"Snubbull and Togepi are the board's Fairy-types -- a grumpy-looking bulldog and a baby still in its eggshell."),
  ("GREEN",1,"colour:green",["Snivy","Larvitar","Budew"],"Snivy, Larvitar and Budew are the board's green Pokémon -- a proud little grass snake, a rock-eating baby kaiju and a little flower bud."),
  ("FROG",3,"arch:frog",["Croagunk"],"Croagunk is based on a poison dart frog -- it puffs up the poison sacs in its cheeks and croaks to scare enemies."),
], exclude=sorted(set(colour2("green")+["Froakie","Toxicroak","Frogadier","Greninja","Politoed","Poliwag","Poliwhirl","Poliwrath","Seismitoad","Palpitoad","Tympole","Bulbasaur","Ivysaur","Venusaur","Quaxly","Ferrothorn","Ferroseed","Skiddo","Gogoat"])-{"Snivy","Larvitar","Budew"}),
  hints={"Purrloin":("CUTE",3,"Purrloin acts cute to trick people, then steals their things."),
         "Nickit":("THIEF",3,"Nickit is a sneaky little fox that steals food."),
         "Deino":("BLIND",3,"Deino can't see, so it bites anything that moves."),
         "Snubbull":("UNDERBITE",2,"Snubbull has a big underbite with fangs poking up."),
         "Togepi":("EGGSHELL",2,"Togepi still wears the bottom half of its eggshell."),
         "Snivy":("REGAL",3,"Snivy is a proud, regal little grass snake."),
         "Larvitar":("SOIL",3,"Larvitar is born deep underground and eats soil to grow."),
         "Budew":("SPRING",3,"Budew's closed flower bud only opens when spring arrives."),
         "Croagunk":("CHEEKS",2,"Croagunk inflates the poison sacs in its cheeks and croaks.")})

# ===== 12-22 Tue : MEDIUM =====
board("2026-12-22","gen1","Medium",[
  ("WATER",1,"type:water",["Tentacool","Krabby","Golduck","Goldeen"],"Tentacool, Krabby, Golduck and Goldeen are the board's Water-types -- a jellyfish, a river crab, a sleek blue duck and a goldfish."),
  ("ELECTRIC",1,"type:electric",["Magnemite","Voltorb"],"Magnemite and Voltorb are the board's Electric-types -- a floating magnet and a living Poké Ball."),
  ("SKULL",2,"sprite:skull",["Cubone","Marowak"],"Look at the sprites: Cubone and Marowak both wear a bone-white skull as a helmet -- Cubone's is said to be its mother's."),
  ("POWDER",3,"lore:powder",["Venomoth"],"Venomoth's wings are covered in dust-like scales -- the Pokédex says their colour shows which poison powder it will scatter when it flaps them."),
], exclude=["Butterfree","Paras","Parasect","Venonat","Vileplume","Gloom","Oddish","Beedrill","Tentacruel","Kingler","Psyduck","Seaking","Magneton","Electrode","Pikachu","Raichu","Jolteon","Electabuzz","Zapdos","Gengar","Haunter","Gastly","Kabuto","Kabutops","Aerodactyl","Mewtwo","Mew"],
  hints={"Tentacool":("CRYSTALS",2,"Tentacool has two red crystals on its head that soak up sunlight."),
         "Krabby":("PINCERS",2,"Krabby has two big pincers that grow back if they break off."),
         "Golduck":("GEM",2,"Golduck has a shining red gem on its forehead."),
         "Goldeen":("FINS",2,"Goldeen has long, flowing fins like a ball gown."),
         "Magnemite":("SCREWS",2,"Magnemite is a floating steel ball held together with screws and a magnet on each side."),
         "Voltorb":("BALL",2,"Voltorb looks just like a Poké Ball -- and explodes if you touch it."),
         "Cubone":("TEARS",3,"Cubone is the Lonely Pokémon -- it cries for its mother when the moon is full."),
         "Marowak":("CLUB",2,"Marowak swings a bone like a club."),
         "Venomoth":("WINGS",2,"Venomoth flaps its big purple wings to scatter poisonous scales.")})
board("2026-12-22","mixed","Medium",[
  ("BUG",1,"type:bug",["Sewaddle","Nincada","Dwebble"],"Sewaddle, Nincada and Dwebble are the board's Bug-types -- a leaf-wrapped caterpillar, a burrowing cicada nymph and a hermit crab living in a rock."),
  ("STEEL",1,"type:steel",["Klink","Mawile"],"Klink and Mawile are the board's Steel-types -- a pair of interlocking gears and a deceiver with steel jaws on its head."),
  ("JAWS",2,"sprite:jaws",["Mawile","Carvanha"],"Look at the sprites: Mawile's back-of-the-head horns form a giant pair of steel jaws, and Carvanha is a piranha that's practically all teeth."),
  ("DOG",3,"arch:dog",["Lillipup","Maschiff","Greavard"],"Three dogs: Lillipup is a fluffy terrier-like puppy, Maschiff a stocky mastiff, and Greavard a ghostly little dog with a candle on its head."),
], exclude=["Ninjask","Shedinja","Leavanny","Swadloon","Crustle","Durant","Klang","Klinklang","Sharpedo","Trapinch","Mega Mawile",
            "Herdier","Stoutland","Mabosstiff","Houndstone","Growlithe","Arcanine","Rockruff","Lycanroc","Yamper","Boltund","Electrike","Manectric","Snubbull","Granbull","Poochyena","Mightyena","Houndour","Houndoom","Fidough","Dachsbun","Zacian","Zamazenta","Furfrou","Smeargle","Riolu","Lucario","Okidogi","Vulpix","Ninetales","Fennekin","Braixen","Delphox","Nickit","Thievul","Zorua","Zoroark","Eevee"],
  hints={"Sewaddle":("HOOD",2,"Sewaddle wears a hood it sewed together from leaves."),
         "Nincada":("BURROWS",3,"Nincada lives in underground burrows for years, feeding on tree roots."),
         "Dwebble":("HERMIT",3,"Dwebble is a hermit crab that carves a rock into a home to carry around."),
         "Klink":("GEARS",2,"Klink is made of two gears that turn together."),
         "Mawile":("DECEIVER",3,"Mawile tricks foes with its cute face, then bites with the jaws on its head."),
         "Carvanha":("TEETH",2,"Carvanha's fangs are sharp enough to bite through a boat's hull."),
         "Lillipup":("TERRIER",3,"Lillipup is a brave little terrier-like puppy."),
         "Maschiff":("STOCKY",2,"Maschiff is a stocky, wrinkly-faced guard dog that protects its trainer."),
         "Greavard":("WAX",2,"Greavard has a little wax candle burning on top of its head.")})

# ===== 12-23 Wed : CHALLENGING (mixed; gen1 already live) =====
board("2026-12-23","mixed","Challenging",[
  ("GHOST",1,"type:ghost",["Shuppet","Drifloon","Sinistea"],"Shuppet, Drifloon and Sinistea are the board's Ghost-types -- a puppet that feeds on grudges, a balloon made of spirits and a haunted cup of tea."),
  ("MONKEY",3,"arch:monkey",["Aipom","Panpour","Chimchar"],"Three monkeys: Aipom swings around with a hand on the end of its tail, Panpour is a water monkey with a splashy tuft, and Chimchar is a mischievous fire chimp."),
  ("PARROT",3,"arch:parrot",["Squawkabilly"],"Squawkabilly is a loud, gang-forming parrot -- it squawks, it squabbles and it travels in noisy flocks."),
  ("IONO",4,"trainer:Iono",["Bellibolt","Luxray"],"Both battle for Iono, the streamer and Electric-type Gym Leader of Levincia in Pokémon Scarlet & Violet."),
], exclude=["Ambipom","Pansage","Pansear","Simisage","Simisear","Simipour","Monferno","Infernape","Mankey","Primeape","Annihilape","Grookey","Thwackey","Rillaboom","Oranguru","Passimian","Darumaka","Darmanitan",
            "Chatot","Oricorio","Toucannon","Trumbeak","Pikipek","Wattrel","Kilowattrel","Mismagius","Shinx","Luxio","Tadbulb","Banette","Polteageist","Drifblim"],
  hints={"Shuppet":("GRUDGES",3,"Shuppet feeds on feelings of jealousy and grudges."),
         "Drifloon":("WIND",3,"Drifloon drifts on the wind and is said to carry off children who hold its string."),
         "Sinistea":("CUP",2,"Sinistea lives inside an old, cracked cup."),
         "Aipom":("TAILHAND",2,"Aipom's tail ends in a hand it uses better than its real hands."),
         "Panpour":("SPLASH",2,"Panpour stores water in its head tuft and sprays it from its tail."),
         "Chimchar":("RUMP",2,"Chimchar's rump is always on fire -- not even rain puts it out."),
         "Squawkabilly":("GANG",3,"Squawkabilly flocks together in loud, noisy gangs."),
         "Bellibolt":("FROG",3,"Bellibolt is a round, electric frog with bulging eyes."),
         "Luxray":("SIGHT",3,"Luxray's eyes can see right through walls.")})
def abil(a): return [n for n,r in FACTS.items() if a in r["abilities"]]

# ===== 12-24 Thu : HARD (Christmas Eve holiday board, holiday_boards.md) =====
board("2026-12-24","gen1","Hard",[
  ("SANTA",4,"anime:santa",["Jynx"],"Merry Christmas Eve! In the anime episode 'Holiday Hi-Jynx', a Jynx turns out to be one of Santa Claus's helpers at the North Pole -- Ash and friends help it get home in time for Christmas."),
  ("GIFT",4,"lore:gift",["Lapras","Eevee"],"Christmas Eve is for presents -- and in Red & Blue both are handed to you as gifts: a grateful Silph Co. worker gives you Lapras, and Eevee is waiting as a gift Poké Ball on the top floor of the Celadon Mansion."),
  ("CAROL",3,"music:singing",["Jigglypuff","Lapras"],"Carol singers on Christmas Eve: Jigglypuff sings a lullaby so soothing that anyone who hears it falls asleep, and Lapras loves to sing a beautiful, haunting song as it ferries people across the sea."),
  ("ASLEEP",3,"lore:asleep",["Snorlax","Abra"],"Fast asleep waiting for Santa: Snorlax does little but eat and sleep, and Abra sleeps a whopping 18 hours a day."),
  ("HORN",2,"sprite:horn",["Seel","Dewgong","Nidoking","Lapras"],"Look at the sprites: Seel and Dewgong each have a single white horn on their heads (Seel uses it to bash through polar ice), Nidoking sports a huge poisonous one, and Lapras has a small horn on its forehead."),
], exclude=sorted(set(["Pinsir","Kabutops","Onix","Squirtle","Vaporeon","Jolteon","Flareon","Bulbasaur","Charmander","Ivysaur","Venusaur","Charmeleon","Charizard","Wartortle","Blastoise","Hitmonlee","Hitmonchan","Magikarp","Omanyte","Kabuto","Aerodactyl","Pikachu",
    "Clefairy","Clefable","Wigglytuff","Chansey","Drowzee","Hypno","Kadabra","Alakazam","Slowpoke","Slowbro","Munchlax",
    "Nidoking","Nidorino","Nidoran♂","Nidoran♀","Nidoqueen","Rhyhorn","Rhydon","Seaking","Goldeen","Rapidash","Ponyta","Tauros","Weedle","Beedrill","Kingler","Cloyster","Shellder","Articuno"])),
  hints={"Jynx":("LIPS",2,"Jynx has big pouting lips and long golden hair, and sways as if dancing."),
         "Nidoking":("TAIL",2,"Nidoking's thick tail can snap a telephone pole like a twig."),
         "Lapras":("FERRY",3,"Lapras loves to ferry people across the sea on its back."),
         "Eevee":("COLLAR",2,"Eevee has a fluffy, cream-coloured collar of fur around its neck."),
         "Jigglypuff":("LULLABY",3,"Jigglypuff's lullaby puts anyone who hears it to sleep."),
         "Snorlax":("BELLY",2,"Snorlax has a huge round belly -- kids love to nap on it."),
         "Abra":("TELEPORTS",3,"Abra teleports away to escape danger, even while asleep."),
         "Seel":("FLIPPERS",2,"Seel swims through icy seas with its flippers."),
         "Dewgong":("WHITE",2,"Dewgong is a sleek, snow-white sea mammal.")})
board("2026-12-24","mixed","Hard",[
  ("CLAUS",4,"lore:santa",["Delibird"],"Merry Christmas Eve! Delibird, the Delivery Pokémon, is Pokémon's own Santa: a red-and-white bird that carries food in its tail-sack and hands it out to people lost in the snowy mountains."),
  ("ANTLERS",2,"sprite:antlers",["Sawsbuck","Wyrdeer"],"Look at the sprites: Sawsbuck and Wyrdeer both carry grand antlers -- the board's reindeer-team for Santa's sleigh."),
  ("LIGHTS",3,"lore:glow",["Volbeat","Illumise","Chinchou"],"Twinkling fairy lights: Volbeat and Illumise are fireflies that light up the night sky in glowing patterns, and Chinchou's antennae shine like a pair of lanterns."),
  ("SNOWFLAKE",3,"object:snowflake",["Cryogonal"],"Cryogonal is a living snowflake -- a hexagonal ice crystal born inside snow clouds, using chains of ice to catch its prey."),
  ("SNOW-WARNING",5,"ability:Snow Warning",["Vanilluxe","Aurorus"],"Vanilluxe and Aurorus share the Ability Snow Warning, which summons a snowstorm the moment they enter battle -- a white Christmas, guaranteed."),
], exclude=sorted(set(abil("Snow Warning")+abil("Illuminate")+["Iron Bundle","Wyrdeer","Deerling","Xerneas","Lanturn","Lampent","Chandelure","Litwick","Morelull","Shiinotic","Lumineon","Finneon","Ampharos","Flaaffy","Mareep","Tynamo","Glaceon","Snom","Frosmoth","Vanillite","Vanillish","Abomasnow","Snover","Amaura","Stantler"])-{"Aurorus","Vanilluxe","Volbeat","Illumise","Chinchou"}),
  hints={"Delibird":("SACK",2,"Delibird carries its food rolled up in a sack-like tail."),
         "Wyrdeer":("ELK",3,"Wyrdeer is a huge elk-like Pokémon with a flowing beard."),
         "Sawsbuck":("SEASONS",3,"Sawsbuck's coat and antlers change with the seasons."),
         "Volbeat":("FIREFLY",3,"Volbeat is a firefly whose tail glows to draw shapes in the night sky."),
         "Illumise":("PERFUME",3,"Illumise gives off a sweet perfume that leads Volbeat in glowing patterns."),
         "Chinchou":("ANTENNAE",2,"Chinchou's antennae glow brightly in the deep, dark sea."),
         "Cryogonal":("CHAINS",2,"Cryogonal catches its prey with chains made of ice crystals."),
         "Aurorus":("SAILS",2,"Aurorus has diamond-shaped crystal sails that glitter like an aurora."),
         "Vanilluxe":("TWINHEADS",2,"Vanilluxe looks like a double ice-cream cone with two heads.")})

# ===== 12-25 Fri : HARD (Christmas Day holiday board, holiday_boards.md) =====
board("2026-12-25","gen1","Hard",[
  ("DECORATION",3,"object:decoration",["Exeggutor","Electrode","Staryu"],"Happy Christmas! Deck the halls: Exeggutor is the tree, Electrode is a big round bauble, and Staryu is the star on top."),
  ("GENEROUS",3,"lore:generous",["Chansey"],"Chansey has the true Christmas spirit: the Pokédex says this kindly Pokémon shares its nutritious eggs with anyone who is hurt or hungry."),
  ("WATER-STONE",5,"evo:water-stone",["Staryu","Shellder","Poliwhirl"],"Three Pokémon waiting for a Water Stone in their stocking: it evolves Staryu into Starmie, Shellder into Cloyster and Poliwhirl into Poliwrath."),
  ("DINNER",3,"food:dinner",["Farfetch'd","Slowpoke"],"Christmas dinner, Pokémon-style: the Pokédex says Farfetch'd were once hunted almost to extinction because they're so tasty (and carry their own leek!), and Slowpoke tails are a famous delicacy."),
  ("BLIZZARD",4,"move:blizzard",["Articuno"],"Articuno, the legendary bird of ice, learns Blizzard by levelling up in Red & Blue -- a snowstorm attack fit for Christmas Day."),
], exclude=sorted(set(["Voltorb","Starmie","Exeggcute","Tangela","Krabby","Kingler","Cloyster","Slowbro","Magikarp","Doduo","Dodrio","Spearow","Psyduck","Eevee","Vaporeon","Poliwag","Poliwrath","Dewgong","Jynx","Lapras","Seel","Moltres","Zapdos","Clefairy","Clefable","Snorlax"])),
  hints={"Exeggutor":("PALM",2,"Exeggutor looks just like a walking palm tree with coconut heads."),
         "Electrode":("ROUND",2,"Electrode is a big, round ball that's red on top and white underneath."),
         "Staryu":("CORE",3,"Staryu's red core glows and it can regrow lost limbs."),
         "Chansey":("NURSE",3,"Chansey helps out as a nurse, sharing its eggs with the sick."),
         "Shellder":("TONGUE",2,"Shellder sticks its tongue out between its two shells."),
         "Poliwhirl":("SPIRAL",2,"Poliwhirl has a hypnotic spiral pattern on its belly."),
         "Farfetch'd":("LEEK",2,"Farfetch'd always carries a leek stalk."),
         "Slowpoke":("DOPEY",3,"Slowpoke is famously slow and dopey."),
         "Articuno":("FROST",3,"Articuno is said to bring snow and frost wherever it flies.")})
board("2026-12-25","mixed","Hard",[
  ("ROBIN",4,"genus:tiny-robin",["Fletchling"],"Happy Christmas! Like the robin on a Christmas card, Fletchling is officially the 'Tiny Robin Pokémon' -- a cheerful red-breasted bird that sings beautifully."),
  ("TREE",3,"genus:tree",["Trevenant","Snover"],"O Christmas tree! Trevenant is officially the Elder Tree Pokémon (a haunted old tree that controls the forest with its roots), and Snover is the Frosted Tree Pokémon -- a little snow-covered fir that comes down from the mountains in winter."),
  ("TOYS",3,"lore:toys",["Teddiursa","Stufful"],"Toys under the tree: Teddiursa is a little teddy bear come to life (its name even starts with 'teddy'), and Stufful looks just like a pink plush bear, with a name that comes from 'stuffed' toy. Careful, though -- the Pokédex says Stufful's flailing arms and legs could knock a pro wrestler sprawling."),
  ("WREATH",2,"sprite:wreath",["Comfey"],"Look at the sprite: Comfey carries a ring of flowers it has woven together -- a little Christmas wreath."),
  ("DESSERT",3,"food:dessert",["Alcremie","Appletun","Swirlix"],"Christmas pudding time: Alcremie is a swirl of whipped cream, Appletun is like a sweet apple pie with a nectar coating, and Swirlix is a ball of fluffy candyfloss."),
], exclude=sorted(set(abil("Frisk")+["Fletchinder","Talonflame","Pikipek","Starly","Rookidee","Corviknight","Ursaring","Ursaluna","Cubchoo","Beartic","Pancham","Pangoro","Bewear","Banette","Snorlax","Munchlax","Komala",
    "Florges","Floette","Flabébé","Shaymin","Lilligant","Bellossom","Slurpuff","Milcery","Dipplin","Hydrapple","Flapple","Applin","Tsareena","Bounsweet","Steenee","Dachsbun","Fidough","Smoliv","Dolliv","Arboliva","Cherubi","Cherrim","Vanillite","Vanillish","Vanilluxe","Polteageist","Sinistea","Sudowoodo","Abomasnow","Phantump","Spoink","Mimikyu","Gothita"])-{"Trevenant","Snover"}),
  hints={"Fletchling":("CHIRPS",3,"Fletchling sings a beautiful song but turns fierce if anything enters its territory."),
         "Trevenant":("ROOTS",2,"Trevenant controls other trees using its roots like nerves."),
         "Stufful":("PLUSH",2,"Stufful looks like a soft pink plush bear -- but it hates being cuddled by strangers."),
         "Snover":("SNOWY",3,"Snover lives on snowy mountains and comes down to lower ground when winter arrives."),
         "Teddiursa":("HONEY",3,"Teddiursa licks its paws, which are soaked in honey."),
         "Comfey":("FLOWERS",2,"Comfey picks flowers and weaves them into a garland."),
         "Alcremie":("WHIPPED",2,"Alcremie is made of sweet whipped cream."),
         "Appletun":("NECTAR",2,"Appletun's back is covered in a sweet, sticky nectar."),
         "Swirlix":("CANDYFLOSS",2,"Swirlix's fur is like sticky candyfloss.")})

# ===== 12-26 Sat : BRUTAL (Boxing Day holiday board, holiday_boards.md) =====
board("2026-12-26","gen1","Brutal",[
  ("FISTICUFFS",4,"move:punch",["Hitmonchan","Kangaskhan","Magmar"],"Happy Boxing Day! Time for fisticuffs: in Red & Blue all three learn a punching move by levelling up: Hitmonchan throws Comet, Fire, Ice and Thunder Punches, Kangaskhan uses Comet Punch and Mega Punch, and Magmar learns Fire Punch."),
  ("KARATE-CHOP",4,"move:karate-chop",["Mankey","Primeape"],"Both learn Karate Chop in Red & Blue -- the martial-arts move that's especially likely to land a critical hit."),
  ("ATTACK",5,"stat:attack",["Machamp","Hitmonlee"],"The board's two hardest hitters: Machamp has a huge base Attack of 130 and Hitmonlee 120 -- the heavyweights of this Boxing Day bout."),
  ("GLOVES",2,"sprite:gloves",["Hitmonchan","Mr. Mime"],"Look at the sprites: Hitmonchan wears a pair of red boxing gloves, and Mr. Mime has big round mime's gloves -- perfect for a Boxing Day panto."),
  ("FIRE",1,"type:fire",["Magmar","Ponyta"],"Magmar and Ponyta are the board's Fire-types -- warming the ring on a cold Boxing Day."),
], exclude=sorted(set([n for n in GEN1 if FACTS[n]["base"]["attack"]>=105]+["Electabuzz","Jynx","Machop","Machoke","Poliwhirl","Poliwrath","Clefairy","Clefable"])-{"Machamp","Hitmonlee","Hitmonchan","Primeape"}),
  hints={"Hitmonchan":("BOXER",3,"Hitmonchan is a boxer that throws punches faster than a bullet train."),
         "Kangaskhan":("JOEY",3,"Kangaskhan raises its baby in its belly pouch, like a kangaroo."),
         "Magmar":("VOLCANO",3,"Magmar is born in the craters of volcanoes."),
         "Primeape":("FURY",3,"Primeape flies into a rage at the slightest thing and won't stop chasing you."),
         "Mankey":("PIG",3,"Mankey is a pig-nosed monkey with a terrible temper."),
         "Machamp":("ARMS",2,"Machamp has four muscular arms."),
         "Hitmonlee":("KICKS",3,"Hitmonlee's legs stretch out like springs to deliver huge kicks."),
         "Mr. Mime":("PANTO",3,"Mr. Mime is a natural performer -- straight out of a Boxing Day panto."),
         "Ponyta":("HOOVES",2,"Ponyta's hooves are harder than diamond.")})
board("2026-12-26","mixed","Brutal",[
  ("IRON-FIST",5,"ability:Iron Fist",["Pangoro","Crabominable","Pawmot"],"Happy Boxing Day! Pangoro, Crabominable and Pawmot can all have the Ability Iron Fist, which powers up punching moves by 20%."),
  ("BEA",4,"trainer:Bea",["Pangoro","Hitmontop","Sirfetch'd"],"All three fight for Bea, the Fighting-type Gym Leader of Stow-on-Side in Pokémon Sword -- a karate champion through and through."),
  ("PINCERS",2,"sprite:pincers",["Crabrawler","Crabominable"],"Look at the sprites: Crabrawler (literally the 'Boxing Pokémon') and Crabominable both have huge pincers they use like boxing gloves."),
  ("STRIKER",4,"genus:striker",["Cinderace"],"A Pokédex category: Cinderace is officially the 'Striker Pokémon' -- it juggles a fireball like a footballer, perfect for a Boxing Day match."),
  ("HORSE",3,"arch:horse",["Mudsdale","Keldeo"],"Boxing Day at the races: Mudsdale is a powerful draft horse, and Keldeo is a young colt -- the Colt Pokémon."),
], exclude=sorted(set(abil("Iron Fist")+["Machamp","Grapploct","Falinks","Pancham","Clobbopus",
    "Kingler","Krabby","Crawdaunt","Corphish","Clawitzer","Clauncher","Pinsir","Scizor","Gligar","Gliscor","Skorupi","Drapion","Dwebble","Crustle","Kabutops","Klawf",
    "Scorbunny","Raboot","Ponyta","Rapidash","Mudbray","Zebstrika","Blitzle","Glastrier","Spectrier","Cobalion","Terrakion","Virizion","Sawsbuck","Gogoat","Tauros","Bouffalant","Wyrdeer","Stantler"])-{"Pangoro","Crabominable","Pawmot"}),
  hints={"Pangoro":("LEAF",2,"Pangoro chews a leaf and leads a gang of Pancham."),
         "Crabominable":("FURRY",2,"Crabominable is a furry crab that climbed all the way to snowy mountaintops."),
         "Pawmot":("CHEEKS",2,"Pawmot charges its electric cheek pouches and fights with lightning-fast punches."),
         "Hitmontop":("HANDSTAND",3,"Hitmontop spins on its head like a top while kicking."),
         "Sirfetch'd":("LEEK",2,"Sirfetch'd carries a giant leek like a lance, and a leaf like a shield."),
         "Crabrawler":("BOXING",3,"Crabrawler is the Boxing Pokémon -- it punches to win the top spot."),
         "Cinderace":("FIREBALL",2,"Cinderace kicks a fiery ball made from a pebble."),
         "Mudsdale":("CLAY",2,"Mudsdale's legs are coated in clay that makes its kicks hit like trucks."),
         "Keldeo":("COLT",3,"Keldeo is a young colt with a single horn.")})

# ===== 12-27 Sun : EVIL =====
board("2026-12-27","gen1","Evil",[
  ("LEAF-STONE",5,"evo:leaf-stone",["Gloom","Weepinbell","Exeggcute"],"A Leaf Stone evolves all three: Gloom into Vileplume, Weepinbell into Victreebel and Exeggcute into Exeggutor."),
  ("RAZOR-LEAF",4,"move:razor-leaf",["Weepinbell","Ivysaur"],"In Red & Blue both learn Razor Leaf by levelling up -- Bellsprout's family and Bulbasaur's family are the only ones that do."),
  ("SPIKE-CANNON",4,"move:spike-cannon",["Cloyster","Omastar"],"Cloyster and Omastar both learn Spike Cannon by levelling up in Red & Blue -- a volley of sharp spikes fired two to five times."),
  ("FOSSIL",4,"role:fossil",["Omastar","Kabuto"],"Both come from fossils revived at the Cinnabar Lab: Kabuto from the Dome Fossil, and Omastar evolves from Omanyte, revived from the Helix Fossil."),
  ("BLAINE",3,"trainer:blaine",["Rapidash","Growlithe"],"Both are on the team of Blaine, the quiz-loving Fire Gym Leader of Cinnabar Island in Red & Blue."),
], exclude=sorted(set(["Vileplume","Victreebel","Exeggutor","Oddish","Bellsprout","Eevee","Leafeon","Bulbasaur","Venusaur","Shellder","Omanyte","Kabutops","Aerodactyl","Arcanine","Ponyta","Magmar","Ninetales","Vulpix"])),
  hints={"Gloom":("DROOL",3,"Gloom drools a sticky nectar that smells horribly foul."),
         "Weepinbell":("HOOK",2,"Weepinbell hangs from branches using the hook on its rear."),
         "Exeggcute":("SEEDS",3,"Exeggcute looks like a cluster of eggs, but they're really seeds."),
         "Ivysaur":("BUD",2,"Ivysaur has a big pink bud on its back that's about to bloom."),
         "Cloyster":("ARMOUR",2,"Cloyster's shell is so hard that even a bomb can't crack it."),
         "Omastar":("TENTACLES",2,"Omastar grabs prey with its tentacles inside its heavy spiral shell."),
         "Kabuto":("DOME",3,"Kabuto is revived from the Dome Fossil."),
         "Rapidash":("GALLOP",3,"Rapidash gallops at up to 150 mph with its mane ablaze."),
         "Growlithe":("PUPPY",3,"Growlithe is the Puppy Pokémon, a fiercely loyal little fire dog.")})
board("2026-12-27","mixed","Evil",[
  ("HP",5,"stat:hp",["Wailord","Blissey"],"The board's two biggest HP pools: Blissey has a gigantic base HP of 255 -- the highest of any Pokémon -- and Wailord 170."),
  ("WALLACE",4,"trainer:Wallace",["Wailord","Milotic","Ludicolo"],"All three are on the team of Wallace, the Water-type Champion of Hoenn in Pokémon Emerald -- Milotic is his elegant ace."),
  ("CYNTHIA",3,"trainer:Cynthia",["Milotic","Spiritomb","Lucario","Togekiss"],"All four battle for Cynthia, the Sinnoh Champion in Pokémon Platinum -- she famously leads with Spiritomb."),
  ("MEGA",5,"role:mega",["Lucario","Altaria","Audino"],"All three can Mega Evolve: Mega Lucario's aura spikes grow, Mega Altaria turns into a fluffy Fairy, and Mega Audino gets frilly ear-ribbons."),
  ("HEALER",5,"ability:Healer",["Audino","Blissey"],"Audino and Blissey share the Ability Healer, which sometimes cures an ally's status problem at the end of each turn -- fitting for two Pokémon Centre nurses."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["base"]["hp"]>=110]+[n for n,r in FACTS.items() if "mega" in r.get("role",[])]+abil("Healer")+[
    "Tentacruel","Whiscash","Gyarados","Luvdisc","Sealeo","Seaking","Starmie","Roserade","Gastrodon","Garchomp","Feebas","Chansey","Happiny","Riolu"])-{"Wailord","Blissey","Lucario","Altaria","Audino"}),
  hints={"Wailord":("WHALE",2,"Wailord is an enormous whale -- one of the biggest Pokémon of all."),
         "Blissey":("EGG",2,"Blissey carries a precious egg that makes anyone who eats it happy."),
         "Milotic":("SCALES",2,"Milotic's rainbow scales are said to be the most beautiful of any Pokémon."),
         "Ludicolo":("DANCES",3,"Ludicolo's lily-pad head looks like a sombrero, and it dances to happy music."),
         "Spiritomb":("KEYSTONE",3,"Spiritomb is bound to an odd keystone holding 108 spirits."),
         "Lucario":("AURA",3,"Lucario can sense and control the aura of all living things."),
         "Togekiss":("BLESSINGS",3,"Togekiss shares blessings with people who respect one another."),
         "Altaria":("CLOUDS",2,"Altaria's cottony wings look like fluffy clouds."),
         "Audino":("EARS",2,"Audino listens to heartbeats with the feelers on its ears.")})

# ===== 12-31 Thu : HARD (New Year's Eve holiday board, holiday_boards.md) =====
board("2026-12-31","gen1","Hard",[
  ("MINERAL",5,"egg:mineral",["Voltorb","Golem"],"Happy New Year's Eve! Two living fireworks -- Voltorb and Golem are both famous for exploding -- and a breeding secret links them: both belong to the Mineral Egg Group."),
  ("BUBBLE",4,"move:bubble",["Wartortle","Kingler","Horsea"],"Break out the bubbly: in Red & Blue Wartortle, Kingler and Horsea all learn the move Bubble by levelling up."),
  ("NOCTURNAL",3,"lore:nocturnal",["Oddish","Meowth","Venonat"],"Three night owls ready for midnight: the Pokédex says Oddish wanders at night scattering seeds, Meowth prowls the streets after dark, and Venonat is drawn to bright lights at night."),
  ("PENDULUM",2,"sprite:pendulum",["Hypno"],"Look at the sprite: Hypno swings a pendulum on a string -- tick-tock, counting down to midnight."),
], exclude=sorted(set(egg("mineral")+["Squirtle","Blastoise","Krabby","Seadra","Zubat","Golbat","Gastly","Haunter","Gengar","Venomoth","Clefairy","Clefable","Drowzee","Persian","Gloom","Vileplume","Koffing","Weezing"])-{"Voltorb","Golem"}),
  hints={"Voltorb":("BALL",2,"Voltorb looks just like a Poké Ball -- and explodes if touched."),
         "Golem":("BOULDER",2,"Golem is a huge living boulder that rolls down mountains."),
         "Wartortle":("EARS",2,"Wartortle has big furry ears and a fluffy white tail."),
         "Kingler":("CLAW",2,"Kingler has one enormous claw."),
         "Horsea":("INK",3,"Horsea squirts ink to escape from bigger foes."),
         "Oddish":("WEED",3,"Oddish looks like a walking weed with leaves on its head."),
         "Meowth":("COIN",2,"Meowth has a gold coin on its forehead."),
         "Venonat":("EYES",2,"Venonat has big red compound eyes."),
         "Hypno":("YELLOW",2,"Hypno is a tall yellow Pokémon with a white ruff.")})
board("2026-12-31","mixed","Hard",[
  ("MIDNIGHT",4,"form:midnight",["Lycanroc"],"Happy New Year's Eve! Lycanroc has a Midnight Form -- a red, bipedal wolf that evolves from Rockruff only at night."),
  ("EXPLOSION",4,"move:explosion",["Forretress","Minior"],"Fireworks at midnight: Forretress and Minior both learn Explosion by levelling up -- Forretress hurls shell fragments, and Minior is a meteor that bursts in the sky."),
  ("CLOCK",3,"lore:timekeeper",["Hoothoot"],"Hoothoot is a living clock: the Pokédex says it has an internal organ that senses the Earth's rotation, letting it hoot at exactly the same time every day -- perfect for the countdown."),
  ("BELLS",2,"sprite:bell",["Chimecho","Bronzong"],"Ring in the New Year: Chimecho is a wind chime and Bronzong is a great bronze temple bell."),
  ("BUBBLY",3,"lore:bubbles",["Popplio","Dewpider","Froakie"],"Pop the bubbly: Popplio blows balloons of water from its nose, Dewpider lives inside a water bubble on its head, and Froakie wraps itself in a collar of foamy bubbles."),
], exclude=sorted(set(["Rockruff","Lunala","Darkrai","Umbreon","Lunatone","Cresselia","Noctowl","Misdreavus","Mismagius","Murkrow","Honchkrow","Sableye",
    "Pineco","Claydol","Baltoy","Gigalith","Boldore","Roggenrola","Garbodor","Trubbish","Solrock","Electrode","Voltorb","Geodude","Graveler","Golem","Koffing","Weezing","Glalie","Magcargo","Drifblim",
    "Dialga","Celebi","Nickit","Thievul","Klink","Klang","Klinklang","Cosmog","Cosmoem","Magnemite","Magneton","Magnezone","Vaporeon","Chingling","Bronzor","Brionne","Primarina","Araquanid","Frogadier","Greninja","Kingler","Krabby","Corphish","Crawdaunt"])),
  hints={"Lycanroc":("WOLF",3,"Lycanroc is a rocky wolf with a sharp mane of stone."),
         "Forretress":("SHELL",2,"Forretress hides inside a hard steel shell."),
         "Minior":("METEOR",3,"Minior is a little meteor that falls from the upper atmosphere."),
         "Hoothoot":("OWL",3,"Hoothoot is a little owl that always stands on one foot."),
         "Chimecho":("WIND",3,"Chimecho rides the wind and rings like a wind chime."),
         "Bronzong":("TEMPLE",3,"Bronzong is a huge bell that was dug up from ancient temple ruins."),
         "Popplio":("NOSE",2,"Popplio blows a water balloon from its nose."),
         "Dewpider":("DOME",2,"Dewpider carries a dome of water on its head like a diving helmet."),
         "Froakie":("FOAM",2,"Froakie's chest and back give off a foamy collar.")})

# ===== 01-01 Fri : HARD (New Year's Day holiday board, holiday_boards.md) =====
board("2027-01-01","gen1","Hard",[
  ("FIRST",4,"trivia:first",["Bulbasaur","Rhydon","Mew"],"Happy New Year -- a day of firsts! Bulbasaur is #001 in the National Pokédex, Rhydon was the very first Pokémon ever designed, and Mew is said to be the ancestor of all Pokémon -- the first of them all."),
  ("EARLY-BIRD",5,"ability:Early Bird",["Doduo","Dodrio","Kangaskhan"],"New Year's resolution: get up early! Doduo, Dodrio and Kangaskhan share the Ability Early Bird, which lets them wake up from sleep twice as fast."),
  ("DIET",3,"food:diet",["Snorlax"],"The classic resolution: Snorlax needs to go on a diet -- the Pokédex says it eats nearly 900 pounds of food every day before falling asleep."),
  ("WORKOUT",3,"lore:fitness",["Machop","Poliwrath"],"Time to hit the gym: Machop trains its muscles in every style of martial arts, and Poliwrath is a champion swimmer that easily overtakes the best human swimmers."),
], exclude=sorted(set(abil("Early Bird")+["Ivysaur","Venusaur","Rhyhorn","Mewtwo","Munchlax","Lickitung","Grimer","Muk","Kadabra","Abra","Mewtwo","Machoke","Machamp","Poliwhirl","Poliwag","Hitmonlee","Hitmonchan","Primeape","Mankey"])-{"Doduo","Dodrio","Kangaskhan"}),
  hints={"Bulbasaur":("SEED",2,"Bulbasaur was born with a plant seed on its back."),
         "Rhydon":("HORN",2,"Rhydon's horn spins like a drill and can shatter boulders."),
         "Doduo":("TWIN",2,"Doduo has two heads that think as one."),
         "Dodrio":("TRIPLE",2,"Dodrio has three heads -- one each for joy, sorrow and anger."),
         "Kangaskhan":("JOEY",3,"Kangaskhan raises its baby in its belly pouch."),
         "Snorlax":("NAPS",3,"Snorlax naps all day and only wakes up to eat."),
         "Mew":("INVISIBLE",3,"Mew can make itself invisible at will, so it goes unnoticed even when it gets close to people."),
         "Machop":("MUSCLES",2,"Machop's whole body is made of muscle."),
         "Poliwrath":("SWIMMER",3,"Poliwrath is a powerful swimmer.")})
board("2027-01-01","mixed","Hard",[
  ("BABY",3,"role:baby",["Elekid","Bonsly","Mantyke","Munchlax"],"Happy New Year -- a fresh start! Elekid, Bonsly, Mantyke and Munchlax are all baby Pokémon, hatched from Eggs before evolving into Electabuzz, Sudowoodo, Mantine and Snorlax."),
  ("GLUTTONY",5,"ability:Gluttony",["Munchlax","Swalot"],"After the festive feasting: Munchlax and Swalot share the Ability Gluttony, which makes them eat their held Berry early, as soon as their HP drops to half."),
  ("TIDY",3,"lore:tidy",["Cinccino","Swablu"],"New Year's resolution: keep the house tidy! The Pokédex says Cinccino won't tolerate even a speck of dust (it coats its nest in oil to keep dust out), and Swablu loves to make things clean -- it polishes anything dirty with its cotton-like wings."),
  ("MUSCLES",2,"sprite:muscles",["Buzzwole","Conkeldurr"],"Look at the sprites: Buzzwole and Conkeldurr are both bulging with muscles -- the New Year's gym resolution, achieved."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["baby"] or "baby" in r["role"]]+abil("Gluttony")+["Piplup","Prinplup","Empoleon","Lopunny","Mamoswine","Swinub","Piloswine","Togekiss","Togepi","Quilava","Cyndaquil","Ambipom","Aipom",
    "Machop","Machoke","Machamp","Hariyama","Makuhita","Timburr","Gurdurr","Bewear","Throh","Sawk","Hawlucha","Hitmonchan","Primeape","Pheromosa","Electabuzz","Sudowoodo","Mantine","Snorlax","Morpeko","Crabominable","Crabrawler","Garbodor","Trubbish","Minccino","Altaria"])-{"Elekid","Bonsly","Mantyke","Munchlax","Swalot","Cinccino","Swablu"}),
  hints={"Elekid":("PLUG",2,"Elekid has two plug-like horns on its head."),
         "Bonsly":("WEEPS",3,"Bonsly weeps to keep its body moist in dry places."),
         "Mantyke":("KITE",3,"Mantyke glides through the sea like a kite."),
         "Munchlax":("APPETITE",3,"Munchlax has a huge appetite and hides food in its fur."),
         "Swalot":("GULPS",3,"Swalot gulps things down whole with its huge mouth."),
         "Cinccino":("OIL",3,"Cinccino's body is coated in a special oil that helps it deflect attacks."),
         "Swablu":("COTTON",2,"Swablu's wings are as light and fluffy as cotton clouds."),
         "Buzzwole":("MOSQUITO",3,"Buzzwole is like a giant, muscle-bound mosquito."),
         "Conkeldurr":("PILLARS",2,"Conkeldurr swings two concrete pillars like walking sticks.")})

# ===== 12-28 Mon : EASY =====
board("2026-12-28","gen1","Easy",[
  ("GROUND",1,"type:ground",["Diglett","Sandslash","Cubone"],"Diglett, Sandslash and Cubone are the board's Ground-types -- a little burrower poking out of the earth, a spiky desert digger and the lonely bone-wielder."),
  ("NORMAL",1,"type:normal",["Tauros","Persian","Lickitung"],"Tauros, Persian and Lickitung are the board's Normal-types -- a wild bull, an elegant cat and a pink licker with a huge tongue."),
  ("PINK",1,"colour:pink",["Clefable","Slowbro","Lickitung"],"Clefable, Slowbro and Lickitung are the board's pink Pokémon -- a moon fairy, a dozy pink hippo-like Pokémon with a Shellder on its tail, and Lickitung (which is also Normal)."),
  ("FOX",3,"arch:fox",["Vulpix"],"Vulpix is based on a fox -- in particular the kitsune of Japanese folklore, which grows more tails as it ages (Vulpix starts with six)."),
], exclude=sorted(set(colour2("pink")+["Ninetales","Jigglypuff","Wigglytuff","Chansey","Mr. Mime","Slowpoke","Porygon","Exeggcute","Clefairy","Mew","Ditto","Starmie","Venomoth","Shellder","Dugtrio","Marowak","Sandshrew"])-{"Clefable","Slowbro","Lickitung"}),
  hints={"Diglett":("MOLE",3,"Diglett is a mole-like Pokémon that lives about a metre underground."),
         "Sandslash":("SPINES",2,"Sandslash's back is covered in sharp spines that it curls up behind."),
         "Cubone":("HELMET",2,"Cubone wears its mother's skull like a helmet."),
         "Tauros":("BULL",3,"Tauros is a wild bull that charges at anything in its way."),
         "Persian":("JEWEL",2,"Persian has a red jewel set in its forehead."),
         "Lickitung":("TONGUE",2,"Lickitung's tongue is twice as long as its body."),
         "Clefable":("HEARING",3,"Clefable's ears are so sharp it can hear a pin drop half a mile away."),
         "Slowbro":("DOZY",3,"Slowbro is famously dozy -- it barely notices the Shellder biting its tail."),
         "Vulpix":("CURLS",2,"Vulpix has six curled tails that split from one as it grows.")})
board("2026-12-28","mixed","Easy",[
  ("ICE",1,"type:ice",["Glalie","Glaceon","Spheal"],"Glalie, Glaceon and Spheal are the board's Ice-types -- a floating icy face, Eevee's frosty evolution and a round little seal that rolls across the ice."),
  ("POISON",1,"type:poison",["Roselia","Skuntank"],"Roselia and Skuntank are the board's Poison-types -- the thorny rose Pokémon and a stinky skunk."),
  ("FIGHTING",1,"type:fighting",["Tyrogue","Gurdurr"],"Tyrogue and Gurdurr are the board's Fighting-types -- a pint-sized brawler and a muscly builder who carries a steel girder."),
  ("CHEERLEADER",3,"role:cheerleader",["Plusle","Minun"],"Plusle and Minun are the Pokédex's cheerleaders -- Plusle 'always acts as a cheerleader for its partners', and Minun loves to cheer its partner on, making pom-pom sparks."),
], exclude=["Pachirisu","Emolga","Dedenne","Togedemaru","Morpeko","Oricorio","Pikachu","Raichu","Pichu","Minccino","Cinccino","Volbeat","Illumise","Vanillite","Vanillish","Vanilluxe","Snorunt","Froslass","Sealeo","Walrein","Eevee","Budew","Roserade","Stunky","Hitmonlee","Hitmonchan","Hitmontop","Timburr","Conkeldurr","Kirlia","Jigglypuff"],
  hints={"Glalie":("HORNS",2,"Glalie's icy face has two big horns."),
         "Glaceon":("EEVEE",1,"Glaceon is one of Eevee's evolutions."),
         "Spheal":("ROLLING",3,"Spheal's body is so round it rolls around rather than walking."),
         "Roselia":("BOUQUET",2,"Roselia holds a flower in each hand like a little bouquet."),
         "Skuntank":("STINK",3,"Skuntank sprays a foul-smelling liquid from its tail."),
         "Tyrogue":("TRAINING",3,"Tyrogue is always training and gets back up every time it loses."),
         "Gurdurr":("GIRDER",2,"Gurdurr carries a steel girder around to train its muscles."),
         "Plusle":("POSITIVE",3,"Plusle is marked with red plus signs -- the positive half of the pair."),
         "Minun":("NEGATIVE",3,"Minun is marked with blue minus signs -- the negative half of the pair.")})

# ===== 12-29 Tue : MEDIUM =====
board("2026-12-29","gen1","Medium",[
  ("ROCK",1,"type:rock",["Geodude","Aerodactyl","Kabutops"],"Geodude, Aerodactyl and Kabutops are the board's Rock-types -- a boulder with arms, a fossil pterosaur brought back to life and a fossil hunter with scythes for arms."),
  ("FLYING",1,"type:flying",["Aerodactyl","Fearow","Scyther"],"Aerodactyl, Fearow and Scyther are the board's Flying-types -- an ancient winged reptile, a long-beaked bird of prey and a mantis that can fly short distances (Aerodactyl is also Rock)."),
  ("BLADES",2,"sprite:blades",["Scyther","Kabutops"],"Look at the arms: Scyther and Kabutops both have curved scythe blades instead of hands -- Scyther slashes with them, Kabutops uses them to catch prey."),
  ("STRIPES",2,"sprite:stripes",["Arcanine","Beedrill"],"Look at the sprites: Arcanine's orange coat has bold black tiger-stripes, and Beedrill's abdomen is striped yellow and black like a wasp."),
  ("MISTY",3,"trainer:misty",["Starmie","Psyduck"],"Both belong to Misty, Cerulean City's Gym Leader: Starmie is her ace in the games, and her Psyduck famously popped out of its Poké Ball at the worst moments in the anime."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==1 and "water" in r["types"]]+["Staryu","Goldeen","Horsea","Gyarados","Togepi","Sandslash","Sandshrew","Pinsir","Kingler","Parasect","Electabuzz","Growlithe","Raichu","Pikachu","Weedle","Kakuna","Venomoth","Venonat","Kabuto","Omanyte","Ponyta","Rapidash","Persian","Mankey","Ninetales","Ekans","Arbok"])-{"Starmie","Psyduck","Kabutops"}),
  hints={"Geodude":("BOULDER",2,"Geodude is a round boulder with two muscly arms -- hikers often step on it by mistake."),
         "Aerodactyl":("AMBER",3,"Aerodactyl was brought back to life from genetic material found in a piece of ancient amber."),
         "Kabutops":("SICKLES",2,"Kabutops's arms end in sharp, sickle-shaped blades."),
         "Fearow":("BEAK",2,"Fearow has a long, thin beak for plucking prey from soil and water."),
         "Scyther":("INSECT",3,"Scyther is a sword-armed insect whose speed makes it look like there are several of it."),
         "Starmie":("CORE",2,"Starmie's red core glows in seven colours -- some call it the gem of the sea."),
         "Psyduck":("DAZED",3,"Psyduck always looks dazed because it is troubled by a constant headache -- when it gets bad, it unleashes mysterious psychic powers."),
         "Arcanine":("MAJESTIC",3,"Arcanine's Pokédex praises its majestic, regal beauty -- it can run 10,000 km in a single day."),
         "Beedrill":("STINGERS",2,"Beedrill has three poisonous stingers -- one on each forelimb and one on its tail.")})
board("2026-12-29","mixed","Medium",[
  ("DRAGON",1,"type:dragon",["Goomy","Gible"],"Goomy and Gible are the board's Dragon-types -- a squishy slime that's said to be the weakest Dragon of all, and a little land-shark that lives in sun-baked caves."),
  ("DARK",1,"type:dark",["Umbreon","Scrafty"],"Umbreon and Scrafty are the board's Dark-types -- Eevee's moonlight evolution and a hoodlum lizard that holds up its baggy skin like trousers."),
  ("CIRCLES",2,"sprite:circles",["Umbreon","Ursaring"],"Look at the markings: Umbreon has glowing yellow circles on its ears, tail, legs and forehead, and Ursaring has a big golden circle on its chest."),
  ("PETALS",2,"sprite:flowers",["Bellossom","Florges"],"Look at the petals: Bellossom wears big red flowers on its head and a skirt of leafy petals, and Florges is crowned with a ring of flower petals it tends in its garden."),
  ("WIZARD",3,"role:wizard",["Delphox","Mismagius"],"Two wizards: Delphox is a fox-sorcerer who reads the future in the flames at the tip of its wand, and Mismagius wears a witch's-hat-shaped head and chants spells like incantations."),
], exclude=sorted(set(["Alakazam","Kadabra","Abra","Braixen","Fennekin","Hatenna","Hattrem","Hatterene","Misdreavus","Murkrow","Honchkrow","Gothita","Gothorita","Gothitelle","Grimmsnarl","Impidimp","Morgrem","Banette","Shuppet","Pumpkaboo","Gourgeist","Drifblim","Drifloon","Indeedee","Espurr","Meowstic","Sigilyph","Necrozma","Magearna",
    "Teddiursa","Ursaluna","Xatu","Natu","Yanma","Yanmega","Magnemite","Munna","Musharna","Golduck","Solgaleo","Magneton","Voltorb","Electrode","Octillery","Seaking","Cradily","Lileep","Chinchou","Lanturn","Klinklang","Klang","Klink","Shedinja","Bellibolt","Dottler","Koffing","Arboliva","Flaaffy","Mareep","Ampharos","Marill","Azumarill","Flutter Mane","Spinda","Minior","Unown","Lunatone","Solrock","Shuckle","Espeon","Eevee","Mew","Sylveon","Chingling","Chimecho","Cosmog","Cosmoem",
    "Oddish","Gloom","Vileplume","Flabébé","Floette","Comfey","Roselia","Budew","Roserade","Lilligant","Petilil","Shaymin","Gossifleur","Eldegoss","Sunflora","Sunkern","Meganium","Chikorita","Cherrim","Cherubi","Bayleef","Jumpluff","Hoppip","Skiploom","Tangrowth","Venusaur","Ivysaur","Bulbasaur","Leafeon","Celebi","Tropius","Sewaddle","Hisuian Lilligant","Bellsprout","Weepinbell","Victreebel","Fomantis","Lurantis","Bounsweet","Tsareena","Rowlet","Breloom","Shiinotic","Morelull"])-{"Bellossom","Florges"}),
  hints={"Goomy":("SLIME",2,"Goomy's soft body is coated in slippery slime that helps blows slide off."),
         "Gible":("SHARK",3,"Gible is a land-shark that lives in caves warmed by geothermal heat."),
         "Umbreon":("MOONLIGHT",3,"Umbreon is the form Eevee takes when it evolves under the moon's light."),
         "Scrafty":("HOODLUM",3,"Scrafty is the Hoodlum Pokémon -- it lifts its baggy, rubbery skin like a pair of trousers."),
         "Ursaring":("BEAR",3,"Ursaring is a huge bear that can sniff out food buried deep underground."),
         "Bellossom":("DANCER",3,"Bellossom gathers in groups and performs a sun-worshipping dance."),
         "Florges":("GARDEN",3,"Florges tends huge flower gardens -- castle owners once invited it to make their grounds beautiful."),
         "Delphox":("WAND",2,"Delphox carries a flaming twig like a magic wand."),
         "Mismagius":("CHANTS",3,"Mismagius chants spells that can cause headaches or terrifying visions -- or, sometimes, bring happiness.")})

# ===== 12-30 Wed : CHALLENGING =====
board("2026-12-30","gen1","Challenging",[
  ("ELECTRIC",1,"type:electric",["Jolteon","Magnemite"],"Jolteon and Magnemite are the board's Electric-types -- Eevee's spiky Thunder Stone evolution and a floating magnet that feeds on electricity."),
  ("ANTENNAE",2,"sprite:antennae",["Dragonite","Butterfree","Venomoth"],"Look at the tops of their heads: Dragonite has two thin feelers sprouting from its brow, and Butterfree and Venomoth both have long insect antennae."),
  ("LANCE",3,"trainer:lance",["Gyarados","Dragonite"],"Lance, the dragon-master Champion of the Elite Four, leads with Gyarados and saves his Dragonite for last in Red and Blue."),
  ("BROCK",3,"trainer:brock",["Onix","Zubat"],"Brock's partners in the anime: Onix, his giant rock snake from the Pewter Gym, and the Zubat he caught on the road that later evolved into Golbat and Crobat."),
  ("SPLASH",4,"move:splash",["Magikarp"],"Splash is Magikarp's famous move -- it just flops about and 'nothing happens!' In Gen I, no other Pokémon could learn it."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==1 and ("bug" in r["types"] or "rock" in r["types"])]+["Dragonair","Dratini","Aerodactyl","Charizard","Charmeleon","Charmander","Vulpix","Ninetales","Golbat","Seaking","Goldeen","Nidoking","Nidoqueen","Nidoran♂","Nidorino","Psyduck","Golduck","Raichu","Pikachu","Pidgeotto","Pidgeot"])-{"Onix","Butterfree","Venomoth"}),
  hints={"Gyarados":("RAMPAGE",3,"Gyarados is infamous for its violent temper -- once it goes on a rampage it can burn down whole cities."),
         "Dragonite":("RESCUER",3,"Dragonite is a kind-hearted Pokémon said to guide foundering ships and drowning people safely to land."),
         "Magikarp":("FLOP",3,"Magikarp is famously the weakest Pokémon -- all it can do is flop around helplessly."),
         "Butterfree":("NECTAR",3,"Butterfree collects nectar from flowers every day, sniffing it out from miles away with the fine hairs on its antennae."),
         "Venomoth":("SCALES",3,"Venomoth's wings are covered in dust-like scales -- different colours carry different poisons."),
         "Jolteon":("NEEDLES",2,"Jolteon's fur bristles into a coat of sharp needles when it is charged up."),
         "Magnemite":("SCREWS",2,"Magnemite is a round steel ball with a single eye, two magnets on its sides and screws sticking out of its body."),
         "Onix":("BOULDERS",2,"Onix's body is a long chain of grey boulders -- it burrows through the ground at 80 km/h."),
         "Zubat":("BLIND",3,"Zubat has no eyes at all -- it finds its way in the dark by bouncing ultrasonic waves off things.")})
board("2026-12-30","mixed","Challenging",[
  ("WATER",1,"type:water",["Mudkip","Corphish"],"Mudkip and Corphish are the board's Water-types -- Hoenn's mud-fish starter and a hardy crayfish that can live in the dirtiest water."),
  ("SWORD",2,"object:sword",["Aegislash","Gallade"],"Two swordsmen: Aegislash literally is a sword with a shield, and Gallade fights with long blades that extend from its elbows."),
  ("WRESTLER",3,"role:wrestler",["Incineroar","Hawlucha","Hariyama"],"Three wrestlers: Incineroar is a villainous 'heel' pro-wrestler tiger, Hawlucha is a masked luchador, and Hariyama is a sumo wrestler with huge slapping palms."),
  ("BIRD",3,"arch:bird",["Xatu","Hawlucha"],"Both are birds: Xatu is a totem-pole-like bird that stands staring at the sun all day, and Hawlucha is a small hawk that fights like a wrestler."),
  ("MYSTIC",4,"genus:mystic",["Xatu","Flygon"],"Xatu and Flygon share a Pokédex category: both are officially 'the Mystic Pokémon'."),
], exclude=sorted(set([n for n,r in FACTS.items() if any(t in r["types"] for t in ("fighting","flying","psychic"))]+[n for n,r in FACTS.items() if any(a in ("bird","penguin","duck","owl","parrot","eagle","hawk","chicken","swan","pelican","seagull","flamingo") for a in r.get("arch",[]))]+
    ["Litten","Torracat","Honedge","Doublade","Scyther","Scizor","Kleavor","Kabutops","Samurott","Dewott","Oshawott","Ceruledge","Escavalier","Pawniard","Bisharp","Kingambit","Sirfetch'd","Farfetch'd","Cobalion","Terrakion","Virizion","Keldeo","Zacian","Kartana","Leavanny","Lurantis","Absol","Sneasel","Weavile","Ralts","Kirlia","Gardevoir","Natu","Trapinch","Vibrava","Mismagius","Piplup","Prinplup","Empoleon","Torchic","Combusken","Blaziken","Psyduck","Golduck","Ducklett","Swanna","Cramorant","Eiscue","Wingull","Pelipper","Delibird","Quaxly","Quaxwell","Quaquaval","Doduo","Dodrio","Flamigo","Chatot","Squawkabilly","Rowlet","Dartrix","Decidueye","Snorlax","Machoke","Swampert","Marshtomp","Crawdaunt","Dracozolt","Arctozolt","Zarude","Gimmighoul","Gholdengo","Grovyle","Sceptile","Treecko"])-{"Xatu","Hawlucha","Gallade","Hariyama","Incineroar","Aegislash","Flygon"}),
  hints={"Mudkip":("FIN",2,"Mudkip's big head fin works like a radar, sensing movement in the water and air around it."),
         "Corphish":("CRAWDAD",3,"Corphish is based on a crawdad (crayfish) -- originally a foreign species released into the wild, it's so hardy it thrives in filthy water."),
         "Incineroar":("HEEL",3,"Incineroar is based on a 'heel' -- the villain of pro-wrestling -- and its belt of fire ignites as it finishes off foes."),
         "Hawlucha":("MASKED",2,"Hawlucha's face markings look just like a Mexican luchador's wrestling mask."),
         "Hariyama":("SUMO",3,"Hariyama is a sumo wrestler -- its palm thrusts are strong enough to send a truck flying."),
         "Aegislash":("SHIELD",2,"Aegislash is a sword that carries its own shield -- it switches between the two stances in battle."),
         "Gallade":("COURTESY",3,"Gallade's Pokédex calls it a master of courtesy and swordsmanship that fights with blades from its elbows."),
         "Xatu":("TOTEM",3,"Xatu looks like a carved totem pole and stands motionless all day, staring at the sun."),
         "Flygon":("DESERT",3,"Flygon is known as 'the Desert Spirit' -- the beat of its wings whips up sandstorms that hide it from view.")})

# ===== 2027-01-02 Sat : BRUTAL (nightly 2026-12-05) =====
board("2027-01-02","gen1","Brutal",[
  ("LORELEI",3,"trainer:Lorelei",["Dewgong","Cloyster","Jynx","Lapras"],"Lorelei, the ice queen of the Kanto Elite Four, sends out Dewgong, Cloyster, Slowbro, Jynx and Lapras in Red & Blue -- every one of her team except Slowbro is a blue here."),
  ("DRILL",4,"genus:drill",["Nidoqueen","Nidoking"],"A Pokédex category: Nidoqueen and Nidoking are both officially the 'Drill Pokémon' -- a nod to the horns they use to bore into opponents (Rhydon, the third Drill Pokémon, is kept off this board)."),
  ("LADIES",5,"gender:female",["Nidoqueen","Jynx","Chansey"],"Nidoqueen, Jynx and Chansey are all-female species -- you'll never find a male one in the wild or hatch one from an Egg."),
  ("GENTS",5,"gender:male",["Nidoking","Hitmonlee"],"The flip side of LADIES: Nidoking and Hitmonlee are all-male species -- every one ever caught is male."),
  ("SHELL",2,"sprite:shell",["Cloyster","Lapras","Omanyte"],"Look at the sprites: Cloyster is a spiky bivalve shell, Lapras carries a knobbly shell on its back, and Omanyte peeks out of a coiled ammonite shell."),
], exclude=sorted(set(genus("Drill Pokémon")+["Slowbro","Slowpoke","Beedrill","Diglett","Dugtrio","Fearow","Spearow","Dodrio","Doduo","Rhyhorn",
    "Nidoran♀","Nidorina","Kangaskhan","Nidoran♂","Nidorino","Hitmonchan","Tauros","Seel",
    "Squirtle","Wartortle","Blastoise","Shellder","Omastar","Kabuto","Kabutops","Krabby","Kingler","Turtwig"])-{"Nidoqueen","Nidoking"}),
  hints={"Dewgong":("SEAL",3,"Dewgong is a sleek white seal that loves bitterly cold seas."),
         "Cloyster":("SPIKES",2,"Cloyster's shell bristles with sharp spikes that it fires in volleys."),
         "Jynx":("LIPS",2,"Jynx has big, pouty red lips."),
         "Lapras":("FERRY",3,"Lapras loves to ferry people across the sea on its back."),
         "Nidoqueen":("SCALES",2,"Nidoqueen's body is covered in hard, needle-like scales."),
         "Nidoking":("TAIL",3,"Nidoking's thick, powerful tail can smash and constrict its foes."),
         "Chansey":("NURSE",3,"Chansey helps out as a nurse in Pokémon Centers."),
         "Hitmonlee":("KICKS",3,"Hitmonlee's legs stretch out like springs to deliver huge kicks."),
         "Omanyte":("SPIRAL",2,"Omanyte's shell is a coiled spiral, like an ancient ammonite.")})
board("2027-01-02","mixed","Brutal",[
  ("MASCOT",4,"boxart:mascot",["Lugia","Kyogre","Yveltal"],"Each is a version mascot, staring out from its game's box: Lugia on Pokémon Silver (and SoulSilver), Kyogre on Pokémon Sapphire, and Yveltal on Pokémon Y."),
  ("PRESSURE",5,"ability:Pressure",["Lugia","Absol","Vespiquen"],"Lugia, Absol and Vespiquen all have the Ability Pressure, which makes an opponent's moves use up 2 PP instead of 1 -- grinding foes down."),
  ("BAKU",5,"myth:baku",["Munna","Drowzee"],"Both come from the baku, a tapir-like spirit of Japanese folklore that devours nightmares: Munna eats dreams and puffs out pink mist, and Drowzee sneaks up to eat your dreams through your nose."),
  ("UNOVA",3,"region:unova",["Zorua","Krookodile","Munna"],"Zorua, Krookodile and Munna all debuted in Pokémon Black & White, set in the Unova region -- they're the only Generation V Pokémon on this board."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["legendary"] or r["mythical"]]+abil("Pressure")+[n for n,r in FACTS.items() if r["gen"]==5]+
    ["Pikachu","Eevee","Charizard","Venusaur","Blastoise","Hypno","Musharna","Zoroark","Sandile","Krokorok"])-{"Lugia","Kyogre","Yveltal","Absol","Vespiquen","Zorua","Krookodile","Munna"}),
  hints={"Lugia":("DIVER",3,"Lugia is the Diving Pokémon -- it rests in trenches deep under the sea."),
         "Kyogre":("RAIN",3,"Kyogre summons heavy rain and is said to have expanded the seas."),
         "Yveltal":("COCOON",3,"When its life nears its end, Yveltal wraps itself into a dark cocoon."),
         "Absol":("DISASTER",3,"Absol is the Disaster Pokémon -- it appears when a calamity is coming."),
         "Vespiquen":("HIVE",3,"Vespiquen's abdomen is a honeycomb hive where it raises its grubs."),
         "Munna":("MIST",3,"When Munna eats a pleasant dream, it gives off a pink mist."),
         "Drowzee":("PILLOW",3,"Drowzee lurks by your pillow to eat your dreams."),
         "Zorua":("ILLUSION",3,"Zorua tricks people by taking on the appearance of others."),
         "Krookodile":("SUNGLASSES",2,"The black markings around Krookodile's eyes look like sunglasses.")})

# ===== 2027-01-03 Sun : EVIL (nightly 2026-12-06) =====
def _pre(method):
    """Species whose NEXT evolution happens by `method` (e.g. friendship, trade)."""
    fam = {}
    for n, r in FACTS.items(): fam.setdefault(r["family"], []).append(n)
    out = set()
    for n, r in FACTS.items():
        if any(FACTS[m]["stage"] == r["stage"] + 1 and FACTS[m]["evo"] == method for m in fam[r["family"]]): out.add(n)
    return out
board("2027-01-03","gen1","Evil",[
  ("AGATHA",3,"trainer:agatha",["Gengar","Golbat","Haunter","Arbok"],"Agatha, the ghost-loving veteran of the Kanto Elite Four (and Professor Oak's old rival), sends out Gengar, Golbat, Haunter, Arbok and a second Gengar in Red & Blue -- every species on her team is a blue here."),
  ("TRADE",5,"evo:trade",["Haunter","Kadabra","Machoke"],"In Red & Blue these three only evolve when traded to another player: Haunter becomes Gengar, Kadabra becomes Alakazam and Machoke becomes Machamp (Graveler, the fourth, is kept off this board)."),
  ("HUMAN-LIKE",5,"egg:humanlike",["Kadabra","Machoke","Mr. Mime"],"Kadabra, Machoke and Mr. Mime all belong to the Human-Like Egg Group -- the breeding group for Pokémon that stand and move much like people do."),
  ("SPECIAL",5,"stat:special",["Gengar","Kadabra"],"In Red & Blue a single Special stat powered both special attack and defence: Gengar's is 130 and Kadabra's 120 -- the two highest on this board (Haunter is close behind on 115)."),
  ("MOUSE",4,"genus:mouse",["Pikachu","Sandshrew"],"A Pokédex category: Pikachu and Sandshrew are both officially the 'Mouse Pokémon' -- an electric mouse and a burrowing desert mouse that curls into a ball."),
], exclude=sorted(set([n for n in GEN1 if "humanshape" in FACTS[n]["egg"]]+genus("Mouse Pokémon")+
    [n for n in GEN1 if max(FACTS[n]["base"]["special-attack"],FACTS[n]["base"]["special-defense"])>=100]+
    [n for n in GEN1 if n in _pre("trade")]+
    ["Graveler","Golem","Slowpoke","Slowbro","Gastly","Tentacruel","Hypno","Alakazam","Machamp","Raichu","Sandslash","Rattata","Raticate","Koffing","Weezing","Zubat","Ekans","Lorelei"])
    -{"Gengar","Golbat","Haunter","Arbok","Kadabra","Machoke","Mr. Mime","Pikachu","Sandshrew"}),
  hints={"Gengar":("GRIN",2,"Gengar wears a wide, menacing grin as it lurks in the shadows."),
         "Golbat":("FANGS",2,"Golbat's huge mouth is lined with sharp fangs for draining its prey."),
         "Haunter":("TONGUE",2,"Haunter licks its victims with its long, ghostly tongue, leaving them shaking."),
         "Arbok":("HOOD",2,"Arbok flares the scary face-pattern on its hood to frighten foes."),
         "Kadabra":("SPOON",2,"Kadabra holds a silver spoon that amplifies its psychic power."),
         "Machoke":("BELT",2,"Machoke wears a power-save belt to keep its huge strength in check."),
         "Mr. Mime":("BARRIER",3,"Mr. Mime is the Barrier Pokémon -- it mimes invisible walls into existence."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in the red pouches on its cheeks."),
         "Sandshrew":("BURROW",3,"Sandshrew burrows deep underground in dry places far from water.")})
board("2027-01-03","mixed","Evil",[
  ("SHINOBI",4,"job:ninja",["Greninja","Ninjask","Accelgor"],"Shinobi is the Japanese word for a ninja: Greninja and Ninjask are both officially the 'Ninja Pokémon', and Accelgor is a ninja-styled slug that wraps its body in membranes like a ninja's mask and moves too quickly to follow."),
  ("BUG",1,"type:bug",["Ninjask","Accelgor","Snom"],"Ninjask (Bug/Flying), Accelgor (pure Bug) and Snom (Ice/Bug) are the board's Bug-types."),
  ("INFILTRATOR",5,"ability:Infiltrator",["Ninjask","Litwick","Cottonee","Seviper"],"Ninjask, Litwick, Cottonee and Seviper can all have the Ability Infiltrator, which lets their moves slip straight past an opponent's Reflect, Light Screen, Safeguard and Substitute."),
  ("FRIENDSHIP",5,"evo:friendship",["Riolu","Snom","Woobat"],"All three evolve through high friendship with their trainer: Riolu into Lucario (during the day), Snom into Frosmoth (at night) and Woobat into Swoobat."),
  ("LIGHTWEIGHT",5,"stat:weight",["Cottonee","Woobat","Litwick","Snom"],"The four lightest Pokémon on the board: Cottonee weighs just 0.6 kg, Woobat 2.1 kg, Litwick 3.1 kg and Snom 3.8 kg -- everything else is over 10 kg."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["weight"]<100]+abil("Infiltrator")+list(_pre("friendship"))+genus("Ninja Pokémon")+
    ["Froakie","Frogadier","Nincada","Shedinja","Shelmet","Sneasel","Weavile","Zorua","Zoroark","Golisopod","Decidueye","Mienfoo","Mienshao","Kecleon",
     "Lucario","Frosmoth","Swoobat","Whimsicott","Lampent","Chandelure","Zangoose"])
    -{"Greninja","Ninjask","Accelgor","Litwick","Cottonee","Seviper","Riolu","Snom","Woobat"}),
  hints={"Greninja":("SCARF",2,"Greninja wraps its long tongue around its neck like a scarf."),
         "Ninjask":("INVISIBLE",3,"Ninjask moves so fast that it's said to be invisible -- you only hear its cry."),
         "Accelgor":("MEMBRANE",3,"Accelgor wraps itself in many layers of thin membrane so it doesn't dry out."),
         "Litwick":("CANDLE",2,"Litwick is a little candle whose flame drains the life force of anyone it guides."),
         "Cottonee":("FLUFF",2,"Cottonee is a ball of cotton fluff that floats on the wind."),
         "Seviper":("BLADE",2,"Seviper sharpens the blade on the tip of its tail and coats it in poison."),
         "Riolu":("AURA",3,"Riolu reads others' feelings through their aura, the waves every living thing gives off."),
         "Snom":("FROST",3,"Snom eats the frost that builds up on the ground."),
         "Woobat":("NOSE",2,"Woobat's heart-shaped nose gives off ultrasonic waves.")})

# ===== 2027-01-04 Mon : EASY (nightly 2026-12-07) =====
board("2027-01-04","gen1","Easy",[
  ("FIRE",1,"type:fire",["Charizard","Ponyta","Flareon"],"Charizard, Ponyta and Flareon are the board's Fire-types -- the flame-tailed dragon-like starter, a pony with a blazing mane and Eevee's fiery evolution."),
  ("GRASS",1,"type:grass",["Victreebel","Tangela","Gloom"],"Victreebel, Tangela and Gloom are the board's Grass-types -- a pitcher-plant flycatcher, a ball of blue vines and a drooling, smelly weed."),
  ("PSYCHIC",1,"type:psychic",["Slowbro","Abra"],"Slowbro and Abra are the board's Psychic-types -- the dozy Water/Psychic with a Shellder on its tail, and the sleepy little teleporter."),
  ("SEAL",3,"arch:seal",["Seel"],"Seel is based on a seal -- a white sea lion-like Pokémon with a little horn, which loves swimming in icy water."),
], exclude=["Dewgong","Eevee","Charmander","Charmeleon","Slowpoke","Oddish","Vileplume","Bellossom","Bellsprout","Weepinbell","Kadabra","Alakazam","Lapras"],
  hints={"Charizard":("WINGS",2,"Charizard soars through the sky on its huge wings, looking for strong opponents."),
         "Ponyta":("HOOVES",2,"Ponyta's hooves are ten times harder than diamonds."),
         "Flareon":("FLUFFY",2,"Flareon has a big fluffy mane and tail, and stores fire in a flame sac inside its body."),
         "Victreebel":("PITCHER",3,"Victreebel is based on a pitcher plant -- it lures prey in with a sweet aroma, then swallows them whole."),
         "Tangela":("VINES",2,"Tangela's whole body is hidden inside a tangle of blue vines."),
         "Gloom":("DROOL",2,"Gloom drools a sticky nectar that smells absolutely horrible."),
         "Slowbro":("TAIL",2,"Slowbro has a Shellder clamped onto its tail."),
         "Abra":("SLEEPY",3,"Abra sleeps 18 hours a day, and teleports away even while asleep."),
         "Seel":("HORN",2,"Seel has a small horn on its forehead that it uses to break through ice.")})
board("2027-01-04","mixed","Easy",[
  ("GHOST",1,"type:ghost",["Frillish","Polteageist","Dusclops"],"Frillish, Polteageist and Dusclops are the board's Ghost-types -- a jellyfish phantom, a haunted teapot and a one-eyed mummy-like spirit."),
  ("STEEL",1,"type:steel",["Durant","Mawile","Klefki"],"Durant, Mawile and Klefki are the board's Steel-types -- an armoured ant, a Pokémon with giant steel jaws on the back of its head, and a living key ring."),
  ("FAIRY",1,"type:fairy",["Granbull","Ribombee","Mawile","Klefki"],"Granbull, Ribombee, Mawile and Klefki are the board's Fairy-types -- a bulldog with big fangs, a tiny pollen-collecting bee-fly, and Mawile and Klefki (which are both also Steel)."),
  ("SQUID",3,"arch:squid",["Inkay"],"Inkay is based on a squid -- it even evolves into Malamar when you turn your game upside down, like a squid flipping over."),
], exclude=["Malamar","Snubbull","Cutiefly","Onix","Steelix","Duskull","Dusknoir","Jellicent","Sinistea"],
  hints={"Frillish":("TENTACLES",2,"Frillish wraps its veil-like tentacles around prey and drags it down to the depths."),
         "Polteageist":("BREW",2,"Polteageist pours its ghostly tea for others -- drinking it saps their energy."),
         "Dusclops":("MUMMY",2,"Dusclops' body is hollow and wrapped up like a mummy's bandages."),
         "Klefki":("KEYS",2,"Klefki collects keys it likes and jangles them on its ring to scare off attackers."),
         "Durant":("COLONY",3,"Durant live in colonies and work together to defend their nest."),
         "Mawile":("DECEIVER",3,"Mawile is the Deceiver Pokémon -- it lures foes with its cute face, then chomps with its huge jaws."),
         "Granbull":("JOWLS",2,"Granbull has a heavy jaw with big jowls and fangs."),
         "Ribombee":("PUFFS",2,"Ribombee rolls flower pollen into little puffs that it uses in battle."),
         "Inkay":("FLASHING",3,"Inkay flashes the lights on its body to confuse and drive away enemies.")})

# ===== 2027-01-05 Tue : MEDIUM (nightly 2026-12-08) =====
board("2027-01-05","gen1","Medium",[
  ("NORMAL",1,"type:normal",["Raticate","Fearow","Persian"],"Raticate, Fearow and Persian are the board's Normal-types -- a big-toothed rat, a long-beaked bird (Normal/Flying) and the classy cat."),
  ("FINS",2,"sprite:fins",["Seaking","Vaporeon"],"Seaking has big, flowing koi-like fins, and Vaporeon has a fin-shaped frill on its head and a mermaid-style tail fin."),
  ("GROUND",1,"type:ground",["Marowak","Dugtrio"],"Marowak and Dugtrio are the board's Ground-types -- the bone-wielding Pokémon and Diglett's three-headed evolution."),
  ("BOXER",3,"job:boxer",["Hitmonchan"],"Hitmonchan is the boxer of Pokémon -- it wears boxing gloves and fires off punches faster than a professional boxer's."),
  ("JEWEL",2,"sprite:gem",["Persian","Starmie"],"Persian has a red jewel set in its forehead, and Starmie's glittering red core has earned it the nickname 'the gem of the sea'."),
], exclude=["Goldeen","Magikarp","Gyarados","Horsea","Seadra","Dewgong","Seel","Lapras","Dratini","Dragonair","Dragonite","Staryu","Meowth","Eevee",
            "Hitmonlee","Machop","Machoke","Machamp","Mankey","Primeape","Poliwrath","Mr. Mime","Cubone","Magneton"],
  hints={"Raticate":("INCISORS",2,"Raticate's sturdy front teeth never stop growing, so it gnaws on hard things to whittle them down."),
         "Fearow":("TIRELESS",3,"Fearow's huge, magnificent wings let it stay aloft for ages without ever needing to land and rest."),
         "Persian":("CLASSY",3,"Persian is the Classy Cat Pokémon -- its sleek fur has many admirers, but its fickle meanness makes it hard to raise."),
         "Seaking":("UPSTREAM",3,"In the autumn spawning season, Seaking can be seen swimming powerfully up rivers and creeks."),
         "Vaporeon":("MELT",3,"Vaporeon's cells are so like water molecules that it melts into water and becomes invisible."),
         "Starmie":("SEVEN",3,"Starmie's central core shines in seven colours."),
         "Hitmonchan":("GLOVES",2,"Hitmonchan wears bright red boxing gloves on its fists."),
         "Marowak":("CLUB",2,"Marowak wields the bone it carries as a club, and can throw it like a boomerang."),
         "Dugtrio":("TREMORS",3,"Dugtrio is a team of Diglett triplets that triggers huge earthquakes by burrowing 100 km underground.")})
board("2027-01-05","mixed","Medium",[
  ("CAMOUFLAGE",3,"trait:camouflage",["Kecleon","Sobble"],"Both hide by changing colour: Kecleon is a chameleon that alters its body colour to blend into its surroundings, and when Sobble gets wet its skin changes colour so it turns invisible."),
  ("POISON",1,"type:poison",["Gulpin","Shroodle","Venipede"],"Gulpin, Shroodle and Venipede are the board's Poison-types -- an all-stomach blob, a graffiti-painting mouse (Poison/Normal) and a centipede (Bug/Poison)."),
  ("BEAVER",3,"arch:beaver",["Bibarel"],"Bibarel is a beaver -- it gnaws on trees with its big front teeth and builds dams across rivers, just like the real animal."),
  ("ICE",1,"type:ice",["Cubchoo","Bergmite"],"Cubchoo and Bergmite are the board's Ice-types -- a little polar bear cub with a runny nose, and a chunk of living iceberg."),
  ("LANTERN",2,"sprite:lantern",["Lampent"],"Lampent's body is literally an old-fashioned hanging lantern with a ghostly flame burning inside."),
], exclude=["Bidoof","Ditto","Zorua","Zoroark","Mimikyu","Sudowoodo","Bonsly","Drizzile","Inteleon","Treecko","Grovyle","Sceptile","Charmander","Helioptile","Heliolisk","Salandit","Salazzle",
            "Litwick","Chandelure","Chinchou","Lanturn","Ampharos","Morelull","Shiinotic","Volbeat","Illumise","Beartic","Avalugg","Swalot","Grafaiai","Whirlipede","Scolipede",
            "Smeargle","Toxel","Toxtricity"],
  hints={"Kecleon":("ZIGZAG",2,"Kecleon has a red zigzag stripe across its belly -- the one part of its body that never changes colour."),
         "Sobble":("TEARS",2,"When Sobble cries, its tears are as potent as 100 onions, making everyone around it cry too."),
         "Gulpin":("STOMACH",3,"Gulpin is almost all stomach -- its heart and brain are tiny, and it can swallow nearly anything whole."),
         "Shroodle":("GRAFFITI",3,"Shroodle dips its tail in toxic fluid and paints marks on trees and walls to claim its territory."),
         "Venipede":("FEELERS",2,"Venipede senses what is going on around it with the feelers on its head and tail."),
         "Bibarel":("DAMS",3,"Bibarel builds dams from mud and tree bark it gnaws off, damming rivers to make its nest."),
         "Cubchoo":("SNIFFLES",2,"Cubchoo's nose is always running -- its snot is the source of its icy moves."),
         "Bergmite":("ARMOUR",3,"Bergmite blocks attacks with the ice that covers its body, and repairs any cracks with cold air."),
         "Lampent":("OMEN",3,"Lampent appears just before someone's passing, lurking in cities while pretending to be an ordinary lamp.")})

# ===== 2027-01-06 Wed : CHALLENGING (nightly 2026-12-09) =====
board("2027-01-06","gen1","Challenging",[
  ("TINY",4,"genus:tiny",["Squirtle","Pidgey","Spearow"],"A Pokédex-category clue: Squirtle is officially the 'Tiny Turtle Pokémon', and Pidgey and Spearow are both the 'Tiny Bird Pokémon' -- the only three Gen I species whose category starts with 'Tiny'."),
  ("CURLS",2,"sprite:curl",["Clefairy","Jigglypuff","Vulpix","Squirtle"],"Look at the sprites: Clefairy and Jigglypuff each have a curly tuft on their foreheads, Vulpix has a curly fringe and curled tails, and Squirtle's tail curls round into a spiral."),
  ("LEGENDARY",1,"role:legendary",["Zapdos","Moltres"],"Zapdos and Moltres are two of Kanto's legendary birds -- the electric bird of the Power Plant and the fire bird of Victory Road (in Red & Blue)."),
  ("POLICE",3,"job:police",["Growlithe"],"In the anime, nearly every Officer Jenny works with a Growlithe as her police partner -- its loyalty and keen nose make it the perfect police dog."),
], exclude=["Articuno","Mewtwo","Mew","Arcanine","Dragonite","Dratini","Dragonair","Pidgeotto","Pidgeot","Fearow","Wartortle","Blastoise",
            "Wigglytuff","Clefable","Ninetales","Poliwag","Poliwhirl","Poliwrath","Omanyte","Omastar","Horsea","Seadra","Ekans","Arbok",
            "Lickitung","Tangela","Butterfree","Weepinbell","Jynx","Gengar","Diglett","Slowbro","Caterpie","Weedle","Pikachu","Rattata","Farfetch'd","Doduo"],
  hints={"Clefairy":("MOONLIGHT",3,"Clefairy are said to gather and dance in the moonlight on nights with a full moon."),
         "Jigglypuff":("LULLABY",3,"Jigglypuff's soothing song is a lullaby that sends everyone who hears it to sleep."),
         "Vulpix":("SIX",2,"Vulpix is born with one white tail that splits into six as it grows."),
         "Squirtle":("SUNGLASSES",3,"In the anime, the Squirtle Squad's leader wears a pair of cool pointed sunglasses."),
         "Pidgey":("DOCILE",3,"Pidgey is very docile -- rather than fight back, it flaps its wings to kick up blinding sand."),
         "Spearow":("FLAPPING",3,"Spearow has short wings, so it has to flap them very fast to stay in the air."),
         "Zapdos":("THUNDERCLOUDS",3,"Zapdos is said to appear from thunderclouds, and it gains power when struck by lightning."),
         "Moltres":("PHOENIX",3,"Moltres is the flame bird of legend -- a phoenix whose blazing wings herald the coming of spring."),
         "Growlithe":("LOYAL",3,"Growlithe is fiercely loyal and will bark at any foe to protect its trainer.")})
board("2027-01-06","mixed","Challenging",[
  ("FUNGI",3,"arch:fungus",["Morelull","Amoonguss","Toedscool"],"All three are mushrooms: Morelull is a glowing little toadstool, Amoonguss has Poké Ball-patterned mushroom caps, and Toedscool is a mushroom that looks like a jellyfish (it was inspired by a sea-dwelling fungus legend)."),
  ("GLOW",3,"trait:glow",["Morelull","Lanturn"],"Both give off their own light: Morelull scatters spores that flicker and glow in the dark, and Lanturn's bright antenna light shines up to the surface from the deep sea."),
  ("COIN",2,"sprite:coin",["Gholdengo","Perrserker"],"Both wear coins: Gholdengo's whole body is built from 1,000 gold coins, and Perrserker has a battered coin set in its forehead like an old helmet badge."),
  ("ROCK",1,"type:rock",["Nosepass","Shuckle"],"Nosepass and Shuckle are the board's Rock-types -- the compass-nosed moai statue and the berry-hoarding Bug/Rock that hides inside its shell."),
  ("DEPTHS",4,"place:deepsea",["Lanturn","Kingdra"],"Both live far down in the deep sea: Lanturn's light can be seen from the surface even from over three miles down, and Kingdra sleeps on the ocean floor, stirring up whirlpools when it yawns."),
], exclude=sorted(set([n for n,r in FACTS.items() if "water" in r["types"] or "dragon" in r["types"]]+
    ["Paras","Parasect","Shroomish","Breloom","Foongus","Shiinotic","Brute Bonnet","Toedscruel","Litwick","Lampent","Chandelure","Volbeat","Illumise",
     "Ampharos","Flaaffy","Mareep","Umbreon","Xurkitree","Tynamo","Eelektrik","Eelektross","Tadbulb","Bellibolt","Glimmet","Glimmora","Minior","Solrock","Lunatone",
     "Jirachi","Cosmog","Meowth","Persian","Gimmighoul","Kingambit","Bisharp","Sableye","Carbink","Diancie","Electrode","Voltorb","Magnezone","Lucario","Dhelmise","Elgyem","Beheeyem","Regieleki","Zeraora","Grapploct","Clobbopus","Regigigas","Regice","Registeel","Regirock","Overqwil","Xerneas","Duskull","Dusclops","Dusknoir","Ledian","Ledyba","Shinx","Luxio","Luxray","Golett","Golurk","Cosmoem","Necrozma","Bronzor","Bronzong","Magearna","Musharna","Munna"])
    -{"Lanturn","Kingdra"}),
  hints={"Morelull":("SLUMBER",3,"Morelull's flickering spores lull anyone who looks at them into a deep slumber."),
         "Amoonguss":("POKEBALL",2,"Amoonguss's mushroom caps are patterned like Poké Balls to lure in prey."),
         "Toedscool":("JELLYFISH",3,"Toedscool looks just like a jellyfish, but it's actually a mushroom-like Pokémon that lives on land."),
         "Lanturn":("BEACON",3,"Lanturn's light is so bright it shines like a beacon from the dark ocean depths."),
         "Gholdengo":("SURFBOARD",2,"Gholdengo rides on a surfboard of coins."),
         "Perrserker":("WARRIOR",3,"Perrserker is modelled on a Viking warrior -- its thick head fur looks like a horned helmet."),
         "Nosepass":("NORTH",3,"Nosepass's magnetic nose always points north, like a compass needle."),
         "Shuckle":("JUICE",3,"Shuckle stores berries inside its shell, where they slowly ferment into a sweet juice."),
         "Kingdra":("YAWN",3,"When Kingdra yawns on the sea floor, it stirs up whirlpools at the surface.")})

# ===== 2027-01-07 Thu : HARD (nightly 2026-12-10) =====
board("2027-01-07","gen1","Hard",[
  ("VIRIDIAN",4,"place:viridian-forest",["Caterpie","Kakuna"],"A place clue: in Pokémon Red & Blue, Caterpie and Kakuna are two of the bugs you meet in Viridian Forest -- the very first forest of the journey, between Viridian City and Pewter City."),
  ("ASH",3,"trainer:ash",["Caterpie","Pidgeot","Krabby"],"All three belonged to Ash in the anime: Caterpie was the first Pokémon he ever caught (in Viridian Forest!), his Pidgeotto evolved into Pidgeot, and his Krabby later evolved into Kingler at the Indigo League."),
  ("GENDER",5,"gender:split",["Nidoran♀","Nidoran♂"],"Nidoran is the only Pokémon split into two separate species by gender: Nidoran♀ is always female and Nidoran♂ is always male, with the ♀ and ♂ symbols right there in their names."),
  ("POLLEN",3,"lore:pollen",["Vileplume"],"Vileplume's Pokédex entry: 'The larger its petals, the more toxic pollen it contains' -- it scatters clouds of allergy-causing pollen from the huge flower on its head."),
  ("SNAKE",3,"arch:snake",["Ekans","Dratini"],"Both are snake-like: Ekans is a snake (its name is 'snake' spelled backwards), and Dratini is a long, slender, snake-shaped dragon that was once thought to be a mirage."),
], exclude=["Metapod","Weedle","Beedrill","Pikachu","Raichu","Pidgey","Pidgeotto","Rattata","Raticate","Spearow","Fearow","Mankey","Primeape",
            "Rhyhorn","Rhydon","Dugtrio","Diglett","Persian","Onix","Giovanni",
            "Butterfree","Bulbasaur","Ivysaur","Venusaur","Charmander","Charmeleon","Charizard","Squirtle","Wartortle","Blastoise","Kingler","Muk","Tauros","Lapras","Snorlax","Haunter",
            "Nidorina","Nidorino","Nidoqueen","Nidoking","Chansey","Jynx","Kangaskhan","Hitmonlee","Hitmonchan",
            "Magnemite","Magneton","Voltorb","Electrode","Ditto","Articuno","Zapdos","Moltres","Mewtwo","Mew","Porygon","Staryu","Starmie",
            "Oddish","Gloom","Paras","Parasect","Venonat","Venomoth","Exeggcute","Exeggutor","Tangela","Bellsprout","Weepinbell","Victreebel",
            "Arbok","Dragonair","Dragonite","Gyarados","Seadra","Horsea"],
  hints={"Caterpie":("ANTENNA",2,"Caterpie has a red antenna-like feeler on its head that releases a terrible stench to drive enemies away."),
         "Kakuna":("MOTIONLESS",3,"Kakuna stays almost completely motionless -- all it can do is harden its shell and wait to evolve into Beedrill."),
         "Pidgeot":("TALONS",2,"Pidgeot's large talons are feared as wicked weapons, and its Pokédex says it flies at Mach 2."),
         "Krabby":("PINCERS",2,"Krabby has two big pincers -- if it loses one, it simply grows back."),
         "Nidoran♀":("BARBS",2,"Nidoran♀ is small, but the venomous barbs on its body make it dangerous; the female's horn is smaller than the male's."),
         "Nidoran♂":("EARS",2,"Nidoran♂ stiffens its huge ears to sense danger, and its horn secretes a powerful poison."),
         "Vileplume":("PETALS",2,"Vileplume has the largest petals of any flower in the world, and they're toxic."),
         "Ekans":("FANGS",2,"Ekans has sharp, venomous fangs -- and it can swallow eggs whole by unhinging its jaw."),
         "Dratini":("SHEDS",3,"Dratini constantly grows, so it sheds its skin over and over, hiding behind a waterfall while it does.")})
board("2027-01-07","mixed","Hard",[
  ("ROYAL",4,"genus:royal",["Slowking","Pyroar","Tyrunt"],"A Pokédex-category clue: Slowking and Pyroar are both officially the 'Royal Pokémon', and Tyrunt is the 'Royal Heir Pokémon' -- a baby T. rex, the tyrant 'king' of the dinosaurs."),
  ("LEVITATE",5,"ability:Levitate",["Latios","Rotom","Vikavolt"],"Latios, Rotom and Vikavolt share the Ability Levitate, which lets them float above the ground so Ground-type moves can't touch them."),
  ("VOCALIST",3,"music:singer",["Primarina","Meloetta"],"Both are singers: Primarina is the 'Soloist Pokémon' that controls water balloons with its singing voice, and Meloetta is the 'Melody Pokémon' whose Aria Forme song can sway the hearts of everyone who hears it."),
  ("BREAD",3,"food:bread",["Dachsbun"],"Dachsbun is a dachshund that looks like a freshly baked loaf -- its Pokédex says its body gives off the pleasant aroma of baked bread."),
], exclude=sorted(set(abil("Levitate")+[n for n,r in FACTS.items() if "fish" in r["arch"]]+["Slowpoke","Slowbro","Litleo","Tyrantrum","Aegislash","Doublade","Honedge","Kingambit","Bisharp","Kingler","Krabby","Nidoking","Nidoqueen","Empoleon",
    "Tsareena","Vespiquen","Kingdra","Mewtwo","Mew","Grubbin","Charjabug","Dondozo","Shellder","Cloyster","Clamperl","Octillery","Remoraid",
    "Jigglypuff","Wigglytuff","Igglybuff","Chatot","Kricketune","Kricketot","Lapras","Altaria","Swablu","Whismur","Loudred","Exploud","Noivern","Noibat",
    "Toxtricity","Toxel","Rillaboom","Popplio","Brionne","Chimecho","Chingling","Bellossom","Oricorio","Ludicolo","Banette","Shuppet"]
    +["Fidough","Slurpuff","Swirlix","Alcremie","Milcery","Snorlax","Munchlax"])
    -{"Latios","Rotom","Vikavolt"}),
  hints={"Slowking":("CROWN",2,"Slowking wears a Shellder on its head like a crown, and the Shellder's poison has made it a genius."),
         "Pyroar":("MANE",2,"The male Pyroar has a huge, fiery mane -- the bigger the flames, the higher its status in the pride."),
         "Tyrunt":("TANTRUM",3,"Tyrunt throws a tantrum when it doesn't get its way, and its jaws can crunch up a car."),
         "Latios":("JET",3,"Latios tucks in its arms and flies faster than a jet plane."),
         "Rotom":("APPLIANCES",3,"Rotom can slip inside electrical appliances -- a fridge, a washing machine, a fan -- and take control of them."),
         "Vikavolt":("STAG",3,"Vikavolt is a stag beetle that fires powerful electric beams from its big jaws."),
         "Primarina":("BALLOONS",2,"Primarina sings to control the water balloons it creates, and uses them to attack."),
         "Meloetta":("MUSIC",3,"Meloetta's melodies are said to sway the emotions of everyone who hears them."),
         "Dachsbun":("AROMA",3,"Dachsbun's body gives off a toasty aroma that helps wheat grow, so farming villages treasure it.")})

# ===== 2027-01-08 Fri : HARD (nightly 2026-12-11) =====
board("2027-01-08","gen1","Hard",[
  ("TRANSFORM",4,"move:transform",["Ditto","Mew"],"A famous-move clue: in the original Red & Blue, Ditto and Mew are the only two Pokémon that can learn Transform -- it's Ditto's one and only move, and Mew picks it up at level 10, copying the foe's look, moves and stats."),
  ("ARTIFICIAL",3,"lore:artificial",["Porygon","Mewtwo"],"Both were made by people: Porygon's Pokédex calls it 'a Pokémon that consists entirely of programming code', built with cutting-edge science, and Mewtwo 'was created by a scientist after years of horrific gene splicing and DNA engineering experiments'."),
  ("SHELLFISH",4,"genus:shellfish",["Blastoise","Kabuto"],"A Pokédex-category clue: Blastoise and Kabuto are both officially the 'Shellfish Pokémon' -- a surprise for a giant cannon-backed turtle, but that really is Blastoise's category (Kabutops shares it too, which is why it's not on the board)."),
  ("GIOVANNI",3,"trainer:giovanni",["Rhyhorn","Kangaskhan"],"Team Rocket's boss Giovanni sends out Rhyhorn and Kangaskhan when you battle him in the Rocket Hideout and again at Silph Co. in Pokémon Red & Blue -- and Rhyhorn returns once more in his Viridian City Gym team."),
  ("BALLOON",2,"object:balloon",["Wigglytuff"],"Wigglytuff is officially the 'Balloon Pokémon': its body is so stretchy that it can inflate itself, puffing up like a balloon when it breathes in deeply."),
], exclude=["Eevee","Metapod","Kakuna","Magikarp","Magnemite","Magneton","Voltorb","Electrode","Omanyte","Omastar","Kabutops","Aerodactyl",
            "Grimer","Muk","Koffing","Weezing","Shellder","Cloyster","Krabby","Kingler","Squirtle","Wartortle","Slowbro","Staryu","Starmie","Lapras",
            "Nidoqueen","Nidoking","Nidorino","Nidorina","Dugtrio","Diglett","Persian","Meowth","Rhydon","Onix","Ekans","Arbok",
            "Jigglypuff","Clefairy","Clefable","Gastly","Articuno","Zapdos","Moltres"],
  hints={"Ditto":("COPYCAT",3,"Ditto rearranges its cells to copy anything it sees -- though a poorly copied Ditto can keep its own dotty face."),
         "Mew":("MIRAGE",3,"Mew is so rare that many experts still believe it to be a mirage -- only a few people worldwide have ever seen it."),
         "Porygon":("CYBERSPACE",3,"Porygon can convert itself into digital data and move freely around cyberspace."),
         "Mewtwo":("SPLICING",3,"Mewtwo was created through years of gene splicing, using the DNA of Mew."),
         "Blastoise":("CANNONS",2,"Blastoise has two water cannons sticking out of its shell, powerful enough to punch through steel."),
         "Kabuto":("DOME",3,"Kabuto is brought back to life from the Dome Fossil found in Mt. Moon."),
         "Rhyhorn":("TRAILER",3,"Rhyhorn's bones are a thousand times harder than ours -- it can easily send a trailer flying with one charge."),
         "Kangaskhan":("POUCH",2,"Kangaskhan raises its baby in the pouch on its belly, and never lets it out of its sight."),
         "Wigglytuff":("SILKY",2,"Wigglytuff's fur is so fine and silky that anyone who strokes it finds it hard to stop.")})
board("2027-01-08","mixed","Hard",[
  ("MUSKETEERS",4,"fiction:musketeers",["Cobalion","Terrakion","Virizion"],"Cobalion, Terrakion and Virizion are the Swords of Justice, modelled on Alexandre Dumas' The Three Musketeers (Athos, Porthos and Aramis) -- with Keldeo, who isn't on the board, as their young d'Artagnan."),
  ("TENGU",5,"myth:tengu",["Shiftry"],"Shiftry is based on the tengu, a long-nosed mountain goblin of Japanese folklore -- just like the tengu, it carries leaf fans that can whip up hurricane-force winds."),
  ("SPEAKERS",3,"music:speakers",["Exploud","Noivern"],"Both are built like sound systems: Exploud's body is dotted with speaker-like holes that blast its howl for miles, and Noivern's huge ears look like loudspeakers that pump out ultrasonic waves."),
  ("PALDEA",3,"region:paldea",["Tinkaton","Cetitan","Clodsire"],"Tinkaton, Cetitan and Clodsire are the board's only Pokémon from Paldea, the Spain-and-Portugal-inspired region of Pokémon Scarlet & Violet (Generation IX)."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==9]
    +["Keldeo","Gallade","Aegislash","Doublade","Honedge","Sirfetch'd","Escavalier","Bisharp","Zacian","Zamazenta","Samurott","Kleavor","Lucario","Cobalion",
      "Nuzleaf","Seedot","Hawlucha","Honchkrow","Hariyama","Ludicolo",
      "Loudred","Whismur","Noibat","Toxtricity","Toxel","Kricketune","Kricketot","Jigglypuff","Wigglytuff","Igglybuff","Meloetta","Primarina","Brionne","Popplio",
      "Chatot","Rillaboom","Thwackey","Grookey","Chimecho","Chingling","Bronzong","Bronzor","Altaria","Swablu","Lapras","Kommo-o","Hakamo-o","Jangmo-o","Rotom","Magnezone"])
    -{"Tinkaton","Cetitan","Clodsire","Cobalion"}),
  hints={"Cobalion":("LEADER",3,"Cobalion is the calm leader of its trio, said to have protected Pokémon from people who hurt them."),
         "Terrakion":("FORTRESS",3,"Legend says Terrakion smashed through a fortress wall with its charge to rescue Pokémon caught up in a war."),
         "Virizion":("NIMBLE",3,"Virizion is so nimble and graceful that its foes can't keep track of its movements."),
         "Shiftry":("FANS",2,"Shiftry holds a leafy fan in each hand, and can whip up gusts strong enough to blow houses away."),
         "Exploud":("HOWL",3,"Exploud's howl is so loud it can be heard over six miles away."),
         "Noivern":("ULTRASONIC",3,"Noivern's ears emit ultrasonic waves powerful enough to crush huge boulders."),
         "Tinkaton":("HAMMER",2,"Tinkaton swings a huge hammer it builds from scrap metal -- and it's fond of smashing Corviknight with it."),
         "Cetitan":("BLUBBER",3,"Cetitan wanders snowy areas, protected from the cold by powerful muscles and a thick layer of fat."),
         "Clodsire":("SPINES",2,"When threatened, Clodsire raises the poisonous spines along its back.")})

# ===== 2027-01-09 Sat : BRUTAL (nightly 2026-12-12) =====
board("2027-01-09","gen1","Brutal",[
  ("YOKAI",5,"myth:yokai",["Ninetales","Golduck","Drowzee"],"Each is built on a yokai, a creature from Japanese folklore: Ninetales is the kitsune, the nine-tailed fox said to live a thousand years; Golduck's Red & Blue Pokédex says it 'is often mistaken for the Japanese monster, Kappa'; and Drowzee is the baku, the tapir-like spirit that eats dreams."),
  ("HYPNOSIS",4,"move:hypnosis",["Drowzee","Poliwag","Exeggcute"],"A famous-move clue: in the original Red & Blue, Hypnosis could only be learned by four evolution lines -- Drowzee, Poliwag, Exeggcute and Gastly. Drowzee and Exeggcute start with it, and Poliwag learns it at level 16 (Gastly's line is kept off this board)."),
  ("VICEGRIP",4,"move:vicegrip",["Pinsir","Kingler"],"A famous-move clue: ViceGrip (spelled as one word in the original games, now 'Vise Grip') clamps the foe in a pair of huge pincers. In Red & Blue only Pinsir and the Krabby line can learn it -- Pinsir starts with it, and Krabby picks it up at level 20."),
  ("BRUNO",3,"trainer:Bruno",["Onix","Machamp"],"Bruno of the Kanto Elite Four sends out two Onix, Hitmonchan, Hitmonlee and his ace Machamp in Red & Blue -- Onix and Machamp are the two on this board."),
  ("WATER",1,"type:water",["Golduck","Poliwag","Kingler"],"Golduck, Poliwag and Kingler are the board's only Water-type Pokémon."),
], exclude=sorted(set(["Vulpix","Psyduck","Hypno","Jynx","Gastly","Haunter","Gengar","Lickitung","Electabuzz","Magmar","Arcanine","Growlithe",
    "Cubone","Marowak","Farfetch'd","Mr. Mime","Raichu","Pikachu","Slowpoke","Slowbro","Clefairy","Clefable","Kangaskhan",
    "Poliwhirl","Poliwrath","Exeggutor","Jigglypuff","Wigglytuff","Abra","Kadabra","Alakazam",
    "Krabby","Scyther","Kabutops",
    "Hitmonchan","Hitmonlee","Machop","Machoke","Mankey","Primeape","Meowth","Persian","Dragonair","Dratini","Dragonite"])),
  hints={"Ninetales":("MILLENNIUM",3,"Ninetales is said to live for a thousand years, and each of its nine tails holds a different mystic power."),
         "Golduck":("SWIMMER",3,"Golduck is a superb swimmer -- its Pokédex says it's often seen swimming elegantly by the shores of lakes."),
         "Drowzee":("DREAMS",3,"Drowzee puts people to sleep and eats their dreams -- it particularly likes the taste of fun ones."),
         "Poliwag":("SWIRL",2,"Poliwag has a big swirl on its belly -- it's actually its intestines showing through its thin skin."),
         "Exeggcute":("SEEDS",3,"Exeggcute looks like a clutch of eggs, but its Pokédex says they're really seeds."),
         "Pinsir":("STAG",3,"Pinsir is a stag beetle: it grips prey in its huge pincer-horns and won't let go until they're torn apart."),
         "Kingler":("CLAW",2,"Kingler has one enormous claw, with a crushing force of 10,000 horsepower."),
         "Onix":("BOULDERS",2,"Onix is a giant chain of boulders that tunnels underground at 50 mph."),
         "Machamp":("ARMS",2,"Machamp has four muscular arms and can throw 500 punches in two seconds.")})
board("2027-01-09","mixed","Brutal",[
  ("MOMOTARO",5,"myth:momotaro",["Okidogi","Munkidori","Fezandipiti"],"Okidogi (a dog), Munkidori (a monkey) and Fezandipiti (a pheasant) are the Loyal Three of Pokémon Scarlet & Violet's Teal Mask, based on the dog, monkey and pheasant who help Momotarō, the Peach Boy of Japanese folklore, defeat the ogres."),
  ("BRUTAL",4,"genus:brutal",["Sharpedo","Hydreigon"],"Happy Brutal Saturday! A Pokédex-category clue: Sharpedo and Hydreigon are the only two Pokémon officially called the 'Brutal Pokémon'."),
  ("SHINY-STONE",5,"evo:shiny-stone",["Togetic","Minccino","Floette"],"An evolution-method clue: Togetic, Minccino and Floette all evolve when exposed to a Shiny Stone, into Togekiss, Cinccino and Florges."),
  ("IRIS",3,"trainer:Iris",["Hydreigon","Haxorus"],"Iris, the dragon-loving Champion of Pokémon Black 2 & White 2, leads with Hydreigon and closes with her ace Haxorus -- the two members of her team on this board (Druddigon, Archeops, Aggron and Lapras are kept off it)."),
  ("WINGS",2,"sprite:wings",["Togetic","Fezandipiti","Hydreigon"],"Look at the sprites: Togetic has a pair of little white wings, Fezandipiti spreads a pheasant's wings, and Hydreigon has six ragged black wings along its back -- the only three winged Pokémon on the board."),
], exclude=sorted(set(["Pecharunt","Ogerpon","Unfezant","Tranquill","Pidove",
    "Togepi","Togekiss","Roselia","Roserade","Budew","Cinccino","Flabébé","Florges"]
    +[n for n,r in FACTS.items() if any(a in r["arch"] for a in ["dog","canine","monkey","primate","pheasant","bird","bat","insect","dragon"])]
    +[n for n,r in FACTS.items() if set(r["types"])&{"flying","bug","dragon"} or any("wing" in t for t in r["sprite"])]
    +["Druddigon","Archeops","Archen","Aggron","Lapras","Axew","Fraxure","Excadrill","Emolga","Dragonite","Ribombee","Cutiefly","Volbeat","Illumise","Arctozolt","Dracozolt"])
    -{"Okidogi","Munkidori","Fezandipiti","Togetic","Hydreigon","Haxorus"}),
  hints={"Okidogi":("HOUND",3,"Okidogi is a hulking, dog-like Pokémon whose toxic chain pumps poison into its muscles, making them balloon in size."),
         "Munkidori":("MONKEY",3,"Munkidori is a small monkey-like Pokémon that uses psychic power and the toxic chain around its neck to confuse foes."),
         "Fezandipiti":("PHEASANT",3,"Fezandipiti is a pheasant-like Pokémon with beautiful plumage that charms people with its scent."),
         "Sharpedo":("BULLY",3,"Sharpedo is known as 'the bully of the sea' -- it can tear through iron with its fangs."),
         "Hydreigon":("HEADS",2,"Hydreigon has three heads -- the two on the ends of its arms have no brains."),
         "Togetic":("HAPPINESS",3,"Togetic is the Happiness Pokémon -- it's said to bring happiness to kind-hearted people."),
         "Minccino":("TIDY",3,"Minccino loves cleanliness and uses its tail like a broom to sweep away dust."),
         "Floette":("BLOSSOM",2,"Floette holds a single flower blossom and tends to flower beds."),
         "Haxorus":("TUSKS",2,"Haxorus's huge axe-like tusks are sharp enough to slice through steel girders without chipping.")})

# ===== 2027-01-10 Sun : EVIL (nightly 2026-12-13) =====
board("2027-01-10","gen1","Evil",[
  ("DEFENSE",5,"stat:defense",["Shellder","Graveler","Sandslash"],"The three highest Defense stats on this board: Graveler (115), Sandslash (110) and Shellder (100) -- a boulder, a spiky armoured shell and a clam that clamps shut. Every other tile is well under 90."),
  ("PARENT",5,"baby:parent",["Electabuzz","Magmar","Jynx"],"Each is the grown-up form of a baby Pokémon added in Gold & Silver: Elekid evolves into Electabuzz, Magby into Magmar and Smoochum into Jynx. The three babies hatch only from eggs."),
  ("REGROW",4,"lore:regrow",["Staryu","Slowpoke"],"Both can regrow lost body parts: Red & Blue's Pokédex says Staryu 'can effortlessly regenerate any appendage it loses in battle', and Slowpoke's tail grows back after it is cut off -- the reason Team Rocket harvests the tails in Slowpoke Well."),
  ("MOUNTAIN",3,"place:mountain",["Graveler","Magmar"],"Both live high in the mountains: Graveler travels by rolling down mountain paths (it doesn't mind if bits break off), and Magmar is found in the craters of volcanoes, healing its wounds by dipping them in lava."),
  ("OBLIVIOUS",5,"ability:Oblivious",["Slowpoke","Jynx","Lickitung"],"Slowpoke, Jynx and Lickitung can all have the Ability Oblivious, which makes them immune to being infatuated (Attract) or taunted -- they simply don't notice."),
], exclude=sorted(set([n for n in GEN1 if FACTS[n]["base"]["defense"]>=90]+abil("Oblivious")+
    ["Pikachu","Raichu","Clefairy","Clefable","Jigglypuff","Wigglytuff","Hitmonlee","Hitmonchan","Chansey","Mr. Mime","Snorlax",
     "Starmie","Slowbro","Tangela","Exeggutor","Exeggcute","Ditto","Paras","Parasect","Cloyster","Sandshrew","Geodude","Golem",
     "Onix","Moltres","Zubat","Golbat","Machop","Machoke","Machamp","Charmander","Charmeleon","Charizard","Ponyta","Rapidash","Aerodactyl","Rhyhorn","Rhydon"]+[n for n in GEN1 if FACTS[n]["habitat"]=="mountain"])
    -{"Shellder","Graveler","Sandslash","Electabuzz","Magmar","Jynx","Staryu","Slowpoke","Lickitung"}),
  hints={"Shellder":("CLAM",3,"Shellder is a clam -- it clamps its two-part shell shut to protect the soft body inside."),
         "Graveler":("ROCKS",3,"Graveler feeds on rocks -- it can munch through a tonne of them a day."),
         "Sandslash":("SPIKES",2,"Sandslash's back is covered in sharp spikes; it curls into a spiky ball to protect itself."),
         "Electabuzz":("STRIPES",2,"Electabuzz has yellow fur with bold black tiger stripes."),
         "Magmar":("FLAMES",2,"Magmar's body is wreathed in flickering orange flames."),
         "Jynx":("LIPS",2,"Jynx has huge pouting red lips."),
         "Staryu":("GEM",2,"Staryu has a glowing red gem at its centre -- its core."),
         "Slowpoke":("DOPEY",3,"Slowpoke is the Dopey Pokémon -- it takes it five seconds to notice when its tail is bitten."),
         "Lickitung":("TONGUE",2,"Lickitung's enormous tongue is twice as long as its body.")})
board("2027-01-10","mixed","Evil",[
  ("SPACE",4,"lore:space",["Beheeyem","Solrock","Deoxys"],"All three come from outer space: Solrock is a 'new species said to have fallen from space' (the Meteorite Pokémon), Deoxys formed when a space virus's DNA was mutated by a laser, and Beheeyem is a classic grey alien whose pre-evolution Elgyem is linked to a UFO crash in the desert."),
  ("KNIGHT",3,"job:knight",["Sirfetch'd","Escavalier"],"Both are armoured knights: Sirfetch'd jousts with its leek as a lance and a leaf as its shield, while Escavalier (the Cavalry Pokémon) charges with two lances for arms inside a suit of armour."),
  ("PUPPY",4,"genus:puppy",["Rockruff","Yamper","Fidough"],"A Pokédex category: Rockruff, Yamper and Fidough are all officially the 'Puppy Pokémon' -- a rock-collared pup, an electric corgi and a puppy made of bread dough."),
  ("SLOW",5,"stat:speed-low",["Escavalier","Yamper","Beheeyem"],"The three lowest Speed stats on the board: Escavalier (20), Yamper (26) and Beheeyem (40). Every other tile has a base Speed of 60 or more."),
  ("TELEPATHY",5,"ability:Telepathy",["Beheeyem","Oranguru"],"Beheeyem and Oranguru can both have the Ability Telepathy, which lets them read their allies' minds and dodge their attacks in double battles."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["base"]["speed"]<58]+abil("Telepathy")+genus("Puppy Pokémon")+
    ["Elgyem","Lunatone","Clefairy","Clefable","Cleffa","Minior","Cosmog","Cosmoem","Solgaleo","Lunala","Necrozma","Jirachi","Rayquaza","Staryu","Starmie","Kyurem",
     "Nihilego","Buzzwole","Pheromosa","Xurkitree","Celesteela","Kartana","Guzzlord","Poipole","Naganadel","Stakataka","Blacephalon",
     "Magnemite","Magneton","Magnezone","Blipbug","Dottler","Orbeetle","Sigilyph","Meltan","Melmetal","Beldum","Metang","Metagross",
     "Gallade","Pawniard","Bisharp","Kingambit","Golisopod","Wimpod","Ceruledge","Armarouge","Charcadet","Cobalion","Terrakion","Virizion","Keldeo",
     "Honedge","Doublade","Aegislash","Zacian","Zamazenta","Chesnaught","Samurott","Dewott","Kleavor","Falinks","Farfetch'd","Karrablast","Corviknight",
     "Lillipup","Herdier","Stoutland","Growlithe","Arcanine","Snubbull","Granbull","Poochyena","Mightyena","Houndour","Houndoom","Electrike","Manectric",
     "Lycanroc","Boltund","Dachsbun","Maschiff","Mabosstiff","Greavard","Houndstone","Furfrou","Riolu","Lucario","Smeargle","Eevee","Entei","Okidogi"])
    -{"Beheeyem","Solrock","Deoxys","Sirfetch'd","Escavalier","Rockruff","Yamper","Fidough","Oranguru"}),
  hints={"Beheeyem":("FINGERS",2,"Beheeyem flashes the red, yellow and green lights on its three fingers to communicate."),
         "Solrock":("SUN",2,"Solrock is shaped like the sun, with a ring of fiery rock points around its face."),
         "Deoxys":("DNA",3,"Deoxys is the DNA Pokémon -- the crystalline organ in its chest is its brain."),
         "Sirfetch'd":("LEEK",2,"Sirfetch'd carries a huge leek as a lance -- when the leek withers, it retires from battle."),
         "Escavalier":("LANCES",2,"Escavalier's arms end in two sharp lances that it uses to charge."),
         "Rockruff":("PEBBLES",2,"Rockruff has a collar of rocks around its neck."),
         "Yamper":("CORGI",3,"Yamper is a corgi-like pup that generates electricity from its tail as it runs."),
         "Fidough":("YEAST",3,"The yeast in Fidough's breath makes things ferment around it -- it's a puppy made of dough."),
         "Oranguru":("SAGE",3,"Oranguru is the Sage Pokémon -- a wise orangutan that gives orders to other Pokémon with its fan.")})

# ===== 2027-01-11 Mon : EASY (nightly 2026-12-14) =====
board("2027-01-11","gen1","Easy",[
  ("ELECTRIC",1,"type:electric",["Raichu","Voltorb","Jolteon"],"Raichu, Voltorb and Jolteon are the board's Electric-types -- Pikachu's evolution with its lightning-bolt tail, the living Poké Ball that explodes at a touch, and Eevee's spiky Thunder Stone evolution."),
  ("BUG",1,"type:bug",["Beedrill","Venomoth","Paras"],"Beedrill, Venomoth and Paras are the board's Bug-types -- a wasp with stingers on its arms, a moth that scatters poisonous scales, and a little bug carrying mushrooms on its back."),
  ("FIGHTING",1,"type:fighting",["Primeape"],"Primeape is the board's only Fighting-type -- the Pig Monkey Pokémon, so short-tempered that it chases anyone who makes eye contact with it."),
  ("FISH",3,"arch:fish",["Magikarp","Goldeen"],"Both are fish: Magikarp is based on a carp (famous for doing nothing but Splash), and Goldeen is based on a goldfish -- it's even nicknamed the 'water queen' for its elegant fins."),
], exclude=["Seaking","Horsea","Seadra","Gyarados","Tentacool","Tentacruel","Golduck","Psyduck","Dewgong","Seel","Lapras"],
  hints={"Raichu":("TAIL",2,"Raichu's long thin tail ends in a lightning-bolt tip that grounds its electricity."),
         "Voltorb":("BALL",2,"Voltorb looks exactly like a red-and-white Poké Ball -- it was first seen at a Poké Ball factory."),
         "Jolteon":("SPIKY",2,"Jolteon's fur bristles into sharp spikes when it's charged with electricity."),
         "Beedrill":("STINGERS",2,"Beedrill has three huge poison stingers -- one on each forearm and one on its rear."),
         "Venomoth":("WINGS",2,"Venomoth's wings are covered in dust-like scales that scatter poison when it flaps them."),
         "Paras":("MUSHROOMS",2,"Paras has two red mushrooms called tochukaso growing on its back."),
         "Primeape":("ANGRY",3,"Primeape is always furious -- it won't stop chasing an enemy until it catches it."),
         "Magikarp":("WHISKERS",2,"Magikarp has long whiskers and a big gaping mouth -- it's famously weak and just splashes about."),
         "Goldeen":("HORN",2,"Goldeen has a single sharp horn on its forehead that it uses to fight.")})
board("2027-01-11","mixed","Easy",[
  ("DRAGON",1,"type:dragon",["Gible","Axew","Altaria"],"Gible, Axew and Altaria are the board's Dragon-types -- a land-shark (Dragon/Ground) that lurks in warm caves, a little dragon with tusks like axe blades, and a cloud-winged songbird (Dragon/Flying)."),
  ("FLYING",1,"type:flying",["Altaria","Hoothoot","Rookidee"],"Altaria, Hoothoot and Rookidee are the board's Flying-types -- the cotton-winged dragon bird, the owl that stands on one foot to keep time, and Galar's tiny, brave crow."),
  ("DARK",1,"type:dark",["Umbreon","Sneasel","Purrloin"],"Umbreon, Sneasel and Purrloin are the board's Dark-types -- Eevee's moonlit evolution, a sly clawed Dark/Ice weasel, and the cat that steals things just for fun."),
  ("MOON",3,"lore:moon",["Umbreon","Lunatone"],"Both are tied to the moon: Umbreon's Pokédex says 'when exposed to the moon's aura, the rings on its body glow faintly' (it evolves at night), and Lunatone is a crescent-moon-shaped rock that grows most active on the night of a full moon."),
], exclude=["Clefairy","Clefable","Cleffa","Munna","Musharna","Lunala","Cosmog","Cosmoem","Cresselia","Solrock","Minior","Noctowl","Espeon","Darkrai","Jirachi","Deoxys","Staryu","Starmie"],
  hints={"Gible":("JAWS",2,"Gible's mouth is enormous for its size -- it lunges out of cave holes to chomp on passing prey."),
         "Axew":("TUSKS",2,"Axew has a pair of sharp tusks on its face; it bites into berries to keep them sharp."),
         "Altaria":("CLOUDS",2,"Altaria's fluffy wings look like cotton clouds, and it hums beautifully as it flies."),
         "Hoothoot":("OWL",3,"Hoothoot is an owl -- it stands on one foot and hoots at exactly the same time every day."),
         "Rookidee":("CROW",3,"Rookidee is a tiny crow (it evolves into the huge raven Corviknight) and bravely picks fights with bigger foes."),
         "Umbreon":("RINGS",2,"Umbreon is black with bright yellow rings that glow in the dark."),
         "Sneasel":("CLAWS",2,"Sneasel has long hooked claws on its hands -- it uses them to climb trees and raid nests."),
         "Purrloin":("THIEF",3,"Purrloin steals things from people just for fun, then acts cute so it gets forgiven."),
         "Lunatone":("CRESCENT",2,"Lunatone is a floating rock shaped like a crescent moon with a single red eye.")})

# ===== 2027-01-12 Tue : MEDIUM (nightly 2026-12-15) =====
board("2027-01-12","gen1","Medium",[
  ("NURSE",3,"job:nurse",["Chansey"],"Chansey is the classic nurse Pokémon -- it works alongside Nurse Joy in Pokémon Centers in the anime, and its Pokédex says it shares its nutritious eggs with injured people and Pokémon."),
  ("FIRE",1,"type:fire",["Charmeleon","Rapidash"],"Charmeleon and Rapidash are the board's Fire-types -- Charmander's hot-headed evolution with a flaming tail, and the galloping horse with a mane of fire."),
  ("MUSCLES",2,"sprite:muscles",["Machoke","Poliwrath"],"Both sprites are visibly ripped: Machoke's bulging muscles never tire (it wears a belt to keep its power in check), and Poliwrath has huge, muscular arms -- its Pokédex calls it a tireless swimmer with an extremely strong body."),
  ("GRASS",1,"type:grass",["Venusaur","Weepinbell"],"Venusaur and Weepinbell are the board's Grass-types -- the giant flower-backed starter and the bell-shaped flycatcher plant (both are also Poison)."),
  ("BEAK",2,"sprite:beak",["Farfetch'd","Doduo"],"Both have a big, obvious beak: Farfetch'd is a wild duck with a broad bill (and its trusty leek), and Doduo has two heads, each with its own long pointed beak."),
], exclude=["Pidgey","Pidgeotto","Pidgeot","Spearow","Fearow","Dodrio","Psyduck","Golduck","Articuno","Zapdos","Moltres","Omanyte","Omastar","Aerodactyl",
            "Machop","Machamp","Hitmonlee","Hitmonchan","Mankey","Primeape","Poliwag","Poliwhirl","Electabuzz","Magmar","Kangaskhan",
            "Clefairy","Clefable","Jigglypuff","Wigglytuff","Grimer","Muk","Koffing","Weezing","Magneton"],
  hints={"Chansey":("EGG",2,"Chansey carries a round egg in the pouch on its belly -- it's the Egg Pokémon."),
         "Charmeleon":("CLAWS",2,"Charmeleon has sharp claws that it slashes foes with -- its Pokédex says it's merciless in battle."),
         "Rapidash":("GALLOP",3,"Rapidash can gallop at up to 240 km/h, its fiery mane streaming behind it."),
         "Machoke":("STRENGTH",3,"Machoke's strength is so great that it wears a power-save belt to hold it in check -- it can lift a dump truck."),
         "Poliwrath":("SWIRL",2,"Poliwrath has a spiral pattern on its belly, just like Poliwag."),
         "Venusaur":("BLOOM",2,"Venusaur carries a huge flower on its back that blooms when it soaks up sunlight."),
         "Weepinbell":("HOOK",2,"Weepinbell has a hooked vine on its head that it uses to snag prey."),
         "Farfetch'd":("LEEK",2,"Farfetch'd always carries a leek stalk, which it wields like a sword."),
         "Doduo":("TWINS",3,"Doduo is two birds in one -- its two heads share a body, and they are said to think and feel slightly differently.")})
board("2027-01-12","mixed","Medium",[
  ("DANCER",3,"job:dancer",["Oricorio","Bellossom"],"Both dance: Oricorio is literally the Dancing Pokémon (its style changes with the nectar it drinks), and the Pokédex says Bellossom gather and dance together in a ritual said to summon the sun."),
  ("PSYCHIC",1,"type:psychic",["Espurr","Hatenna","Bronzor"],"Espurr, Hatenna and Bronzor are the board's Psychic-types -- the blank-staring kitten that hides its psychic power, the tiny witch-hat that senses emotions, and the bronze mirror (Steel/Psychic)."),
  ("STEEL",1,"type:steel",["Bronzor","Cufant","Ferroseed"],"Bronzor, Cufant and Ferroseed are the board's Steel-types -- a living bronze mirror, a copper-hided baby elephant, and a spiky iron seed (Grass/Steel)."),
  ("TRUNK",2,"sprite:trunk",["Cufant","Phanpy"],"Both are little elephants with an obvious trunk: Cufant uses its trunk to dig up copper, and Phanpy sprays water with its long nose to play with friends."),
  ("PEARL",2,"object:pearl",["Clamperl"],"Clamperl is a clam with a big round pearl inside its shell -- its Pokédex says it makes just one pearl in its whole life, and the pearl is said to boost psychic power."),
], exclude=["Donphan","Copperajah","Sudowoodo","Bonsly","Trevenant","Phantump","Tropius","Torterra","Grotle","Snorlax",
            "Hitmontop","Lilligant","Petilil","Ludicolo","Lombre","Spinda","Flamigo","Medicham","Meditite","Quaxwell","Quaquaval","Meloetta","Primarina","Kricketune",
            "Spoink","Grumpig","Shellder","Cloyster","Huntail","Gorebyss","Persian","Carbink","Diancie","Oddish","Gloom","Vileplume"],
  hints={"Oricorio":("NECTAR",3,"Oricorio changes style and type depending on which flower's nectar it drinks."),
         "Bellossom":("SUNSHINE",3,"Bellossom's leaves spin when it soaks up plenty of sunlight, and it's said to dance to call the sun."),
         "Espurr":("STARE",2,"Espurr has a blank, wide-eyed stare -- its ear flaps hide psychic power so strong it has to keep it sealed."),
         "Hatenna":("EMOTIONS",3,"Hatenna senses the feelings of others with the feeler on its head, and avoids anyone with strong emotions."),
         "Bronzor":("RELIC",3,"Bronzor is based on an ancient bronze mirror found buried in old tombs -- the pattern on its back was once believed to hold mysterious power."),
         "Cufant":("HAULER",3,"Cufant can haul loads of up to five tonnes, and digs up metal with its trunk to strengthen its body."),
         "Ferroseed":("THORNS",2,"Ferroseed is covered in sharp iron spikes and fires them at anything that comes near."),
         "Phanpy":("EARS",2,"Phanpy has big, flapping ears, and it's tiny enough to carry on your back."),
         "Clamperl":("BIVALVE",3,"Clamperl is a bivalve -- a two-part shell that snaps shut around its precious pearl.")})

# ===== 2027-01-13 Wed : CHALLENGING (nightly 2026-12-16) =====
board("2027-01-13","gen1","Challenging",[
  ("POISON",1,"type:poison",["Gastly","Tentacool"],"Gastly and Tentacool are the board's Poison-types -- a ball of toxic gas and a drifting jellyfish with stinging tentacles."),
  ("SPIRAL",2,"sprite:spiral",["Omanyte","Poliwhirl"],"Look at the sprites: Omanyte lives inside a coiled spiral shell (it's an ancient ammonite), and Poliwhirl has a hypnotic spiral swirling across its belly."),
  ("MISTY",3,"trainer:misty",["Psyduck","Horsea","Poliwhirl"],"All three belonged to Misty in the anime: her accident-prone Psyduck kept popping out of its Poké Ball, she raised a little Horsea, and her Poliwag evolved into Poliwhirl."),
  ("SPEED",5,"stat:speed",["Tauros","Scyther"],"A stat clue: Tauros (base Speed 110) and Scyther (105) are the two fastest Pokémon on this board -- a charging bull and a mantis whose blades are a blur."),
  ("COCONUT",3,"food:coconut",["Exeggutor"],"Exeggutor is a walking palm tree, and the three heads hanging from its top look just like coconuts."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==1 and r["base"]["speed"]>=90]+
    ["Poliwag","Poliwrath","Omastar","Kabuto","Kabutops","Staryu","Starmie","Goldeen","Seaking","Gyarados","Seadra","Exeggcute","Haunter","Gengar","Tentacruel",
     "Magikarp","Psyduck","Golduck","Pinsir","Hypno","Drowzee","Rapidash","Ponyta","Kangaskhan"])-{"Tauros","Scyther","Psyduck"}),
  hints={"Gastly":("HAZE",2,"Gastly is a black ball wrapped in a thin purple haze of poisonous gas."),
         "Tentacool":("JELLYFISH",3,"Tentacool is a jellyfish whose body is almost entirely water."),
         "Omanyte":("AMMONITE",3,"Omanyte is an ancient ammonite, brought back to life from a Helix Fossil."),
         "Poliwhirl":("GLOVES",2,"Poliwhirl's hands look like a pair of big white gloves."),
         "Psyduck":("HEADACHE",3,"Psyduck suffers from constant headaches -- when they get bad, it unleashes strange psychic powers."),
         "Horsea":("INK",3,"If Horsea senses danger, it sprays a cloud of dense black ink from its mouth and escapes."),
         "Tauros":("BULL",3,"Tauros is a wild bull that whips itself with its three tails to fire itself up."),
         "Scyther":("BLADES",2,"Scyther's arms end in razor-sharp blades that it swings faster than the eye can follow."),
         "Exeggutor":("PALM",2,"Exeggutor looks just like a walking palm tree.")})
board("2027-01-13","mixed","Challenging",[
  ("ICE",1,"type:ice",["Walrein","Eiscue","Snorunt"],"Walrein, Eiscue and Snorunt are the board's Ice-types -- a tusked polar walrus, a penguin with an ice-cube head, and a little snow child in a straw-like hood."),
  ("TUSKS",2,"sprite:tusks",["Walrein","Donphan"],"Look at the sprites: Walrein has two enormous white tusks (strong enough to shatter icebergs), and Donphan sports a pair of tusks either side of its trunk."),
  ("WITCH",3,"job:witch",["Mismagius","Hatterene"],"Two witches: Mismagius has a pointed witch's hat and its cries sound like magic incantations, and Hatterene's tall, pointed head of hair-like tendrils is modelled on a witch's hat."),
  ("SUSHI",3,"food:sushi",["Tatsugiri"],"Tatsugiri looks just like a piece of nigiri sushi -- a little fish lying on a pad of rice -- and it uses that tasty look to lure in prey."),
  ("MUSTELID",4,"arch:mustelid",["Buizel","Furret"],"A technical animal group: mustelids are the weasel family (weasels, ferrets, otters, badgers). Buizel is the Sea Weasel Pokémon, and Furret is based on a ferret."),
], exclude=sorted(set([n for n,r in FACTS.items() if any(a in r["arch"] for a in ("mustelid","fish","octopus","squid","shellfish","crab","eel","weasel","otter","mongoose","ferret","pachyderm","elephant","walrus"))
                       or any("tusk" in s for s in r["sprite"]) or any("witch" in s or "hat" in s for s in r["sprite"])]+
    ["Floatzel","Sentret","Sneasel","Weavile","Mienfoo","Mienshao","Zangoose","Linoone","Zigzagoon","Obstagoon","Oshawott","Dewott","Samurott","Watchog","Patrat",
     "Murkrow","Honchkrow","Misdreavus","Delphox","Braixen","Fennekin","Hatenna","Hattrem","Gothita","Gothorita","Gothitelle","Grimmsnarl","Pumpkaboo","Gourgeist",
     "Dondozo","Mamoswine","Piloswine","Swinub","Spheal","Sealeo","Phanpy","Haxorus","Fraxure","Axew","Great Tusk","Copperajah","Cufant","Wailord","Wailmer","Remoraid","Octillery","Inkay","Malamar"])
    -{"Buizel","Furret","Walrein","Donphan","Mismagius","Hatterene","Tatsugiri","Eiscue","Snorunt"}),
  hints={"Eiscue":("PENGUIN",3,"Eiscue is a penguin that keeps its heat-sensitive head cool inside a block of ice."),
         "Snorunt":("CLOAK",2,"Snorunt looks like a little child wrapped in a pointed, straw-like cloak."),
         "Walrein":("BLUBBER",3,"Walrein's thick layer of blubber shrugs off attacks and keeps out the polar cold."),
         "Donphan":("ROLLS",3,"Donphan curls itself into a ball and rolls at its foes at high speed."),
         "Mismagius":("SPELLS",3,"Mismagius casts spells -- its cries sound like incantations that can bring on terrible headaches."),
         "Hatterene":("SILENT",3,"Hatterene is the Silent Pokémon -- if you're too noisy around it, it attacks with the claws on its tendrils."),
         "Tatsugiri":("BAIT",3,"Tatsugiri pretends to be a tasty snack to lure prey -- and it teams up with the huge Dondozo to hunt."),
         "Buizel":("FLOAT",3,"Buizel inflates the flotation sac around its neck to keep its head above water."),
         "Furret":("STRIPES",2,"Furret's long, slender body is ringed with cream-coloured stripes.")})

# ===== 2027-01-14 Thu : HARD (nightly 2026-12-17) =====
board("2027-01-14","gen1","Hard",[
  ("SUPERSONIC",4,"move:supersonic",["Zubat","Tentacruel","Magnemite","Aerodactyl"],"A famous-move clue: in Pokémon Red & Blue, Zubat (level 10), Tentacruel (from the start), Magnemite (level 29) and Aerodactyl (level 33) all learn Supersonic by levelling up -- the ultrasonic screech that leaves the target confused. They're the only Pokémon on this board that do."),
  ("LANCE",3,"trainer:lance",["Dragonair","Aerodactyl"],"Lance, the dragon master of the Kanto Elite Four, sends out two Dragonair and an Aerodactyl (plus Gyarados and Dragonite, who aren't on the board) when you challenge him in Pokémon Red & Blue."),
  ("KOMAINU",5,"myth:komainu",["Arcanine"],"A myth clue: Arcanine is based on the komainu (and the Okinawan shisa) -- the lion-dog statues that guard the gates of Japanese shrines. Fittingly, its official Pokédex category is the 'Legendary Pokémon'."),
  ("ZOMBIE",3,"lore:zombie",["Parasect"],"Parasect is a zombie bug: its Pokédex says the mushroom on its back has taken over the host bug and controls it -- a nod to the real cordyceps 'zombie fungus' that hijacks insects."),
  ("WHISKERS",2,"sprite:whiskers",["Meowth","Rattata"],"Look at the sprites: Meowth has long cat whiskers either side of its face, and Rattata has a set of twitchy rat whiskers by its nose."),
], exclude=["Golbat","Tentacool","Magneton","Goldeen","Seaking","Shellder","Cloyster","Butterfree","Venonat","Venomoth","Voltorb","Electrode",
            "Lapras","Seel","Dewgong","Horsea","Seadra","Doduo","Dodrio","Krabby","Kingler","Pidgeot","Pidgeotto","Fearow",
            "Gyarados","Dragonite","Dratini","Charizard","Growlithe","Vulpix","Ninetales","Drowzee","Hypno",
            "Paras","Gastly","Haunter","Gengar","Cubone","Marowak","Grimer","Muk","Koffing","Weezing",
            "Raticate","Persian","Abra","Kadabra","Alakazam","Magikarp","Golduck","Psyduck","Sandshrew","Sandslash","Kabuto","Kabutops","Omanyte","Omastar"],
  hints={"Zubat":("EYELESS",2,"Zubat has no eyes at all -- it finds its way through pitch-dark caves by bouncing ultrasonic cries off its surroundings."),
         "Tentacruel":("JELLYFISH",3,"Tentacruel is a giant jellyfish whose 80 tentacles can stretch and shrink at will to ensnare prey."),
         "Magnemite":("SCREWS",2,"Magnemite is a floating metal ball with a single eye, a U-shaped magnet on each side and screws sticking out of its body."),
         "Aerodactyl":("AMBER",3,"Aerodactyl was brought back to life from Old Amber -- ancient tree sap that preserved its genetic material."),
         "Dragonair":("ORBS",2,"Dragonair has crystal orbs on its neck and tail, said to let it control the weather."),
         "Arcanine":("MANE",2,"Arcanine has a shaggy cream-coloured mane and tail, and black stripes across its orange coat."),
         "Parasect":("SPORES",3,"Parasect scatters toxic spores from the huge mushroom on its back -- the mushroom, not the bug, is in charge."),
         "Meowth":("CHARM",2,"Meowth wears a gold coin charm on its forehead and loves collecting anything shiny."),
         "Rattata":("FANGS",2,"Rattata's front fangs never stop growing, so it gnaws on anything hard to keep them short.")})
board("2027-01-14","mixed","Hard",[
  ("STRONG-JAW",5,"ability:Strong Jaw",["Tyrantrum","Boltund","Drednaw"],"Tyrantrum, Boltund and Drednaw share the Ability Strong Jaw, which powers up biting moves (Crunch, Fire Fang, Jaw Lock...) by 50% -- a T. rex, a sprinting dog and a snapping turtle, all with a serious bite."),
  ("RUINOUS",4,"genus:ruinous",["Chi-Yu","Wo-Chien"],"A Pokédex-category clue: Chi-Yu and Wo-Chien are both officially the 'Ruinous Pokémon' -- two of Paldea's four Treasures of Ruin, born from cursed jade beads (Chi-Yu) and grudge-filled wooden tablets (Wo-Chien)."),
  ("STEVEN",3,"trainer:steven",["Skarmory","Claydol","Armaldo"],"Steven Stone, the Hoenn Champion in Pokémon Ruby & Sapphire, battles with Skarmory, Claydol and Armaldo (alongside Aggron, Cradily and Metagross, who aren't on the board)."),
  ("FOSSIL",3,"lore:fossil",["Tyrantrum","Armaldo","Tirtouga"],"All three are revived from fossils: Tyrantrum's line from the Jaw Fossil, Armaldo's line (Anorith) from the Claw Fossil, and Tirtouga from the Cover Fossil."),
], exclude=sorted(set(abil("Strong Jaw")+genus("Paradox Pokémon")+["Tyrunt","Carvanha","Sharpedo","Mawile","Totodile","Croconaw","Feraligatr","Sandile","Krokorok","Krookodile","Snubbull","Granbull","Trapinch","Gyarados","Chewtle","Yamper",
      "Ting-Lu","Chien-Pao","Spiritomb","Cofagrigus","Yamask","Runerigus","Unown","Bronzor","Bronzong","Baltoy","Sigilyph","Relicanth","Golett","Golurk","Regirock","Regice","Registeel","Sinistea","Polteageist",
      "Aggron","Lairon","Aron","Cradily","Lileep","Metagross","Metang","Beldum","Carbink","Anorith",
      "Omanyte","Omastar","Kabuto","Kabutops","Aerodactyl","Cranidos","Rampardos","Shieldon","Bastiodon","Carracosta","Archen","Archeops","Amaura","Aurorus","Dracozolt","Arctozolt","Dracovish","Arctovish","Genesect",
      "Squirtle","Wartortle","Blastoise","Turtwig","Grotle","Torterra","Torkoal","Shuckle","Turtonator","Corviknight","Corvisquire",
      "Barraskewda","Arrokuda","Basculin","Basculegion","Durant","Lapras","Whiscash","Dreepy","Drakloak","Dragapult","Miraidon","Koraidon","Hippopotas","Hippowdon","Gimmighoul","Gholdengo","Lycanroc","Rockruff","Parasect","Tentacruel","Fuecoco","Crocalor","Skeledirge","Pecharunt","Okidogi","Munkidori","Fezandipiti","Dondozo","Poochyena","Mightyena","Gible","Gabite","Garchomp","Larvitar","Pupitar","Tyranitar","Regidrago","Regieleki"])
    -{"Tyrantrum","Boltund","Drednaw","Armaldo"}),
  hints={"Tyrantrum":("REX",3,"Tyrantrum is based on Tyrannosaurus rex -- its Pokédex says it ruled the ancient world with jaws that could crunch a car."),
         "Boltund":("NONSTOP",3,"Boltund channels electricity into its legs and can run nonstop for three full days."),
         "Drednaw":("SNAPPING",3,"Drednaw is based on the alligator snapping turtle, and its jaws can snap through iron bars."),
         "Chi-Yu":("LAVA",3,"Chi-Yu controls flames hotter than 3,000°C and swims casually through the sea of lava it makes by melting rock."),
         "Wo-Chien":("TABLETS",3,"Wo-Chien was formed from the grudge of a person punished for writing the king's evil deeds on wooden tablets -- it wears them like a shell, clad in dead leaves."),
         "Skarmory":("BLADES",2,"Skarmory's steel wings are razor-sharp -- people once made swords from the feathers it sheds."),
         "Claydol":("FIGURINE",3,"Claydol is based on a dogū, an ancient Japanese clay figurine -- its Pokédex says it was made from mud by people long ago."),
         "Armaldo":("PLATES",2,"Armaldo is the Plate Pokémon -- its body is covered in tough armour plates, and it snags prey with two long, hooked claws."),
         "Tirtouga":("DIVER",3,"Tirtouga, restored from a fossil, could dive to depths beyond half a mile to hunt on the ancient seabed.")})

# ===== 2027-01-15 Fri : HARD (nightly 2026-12-18) =====
board("2027-01-15","gen1","Hard",[
  ("ASH",3,"trainer:ash",["Charmander","Butterfree","Pidgeotto"],"All three travelled with Ash in the anime: the Charmander he rescued from a rainstorm after its trainer abandoned it, the Caterpie he caught in Viridian Forest that grew into Butterfree, and the Pidgeotto he caught in the very same episode."),
  ("HEAVY",5,"stat:weight",["Golem","Gyarados","Dragonite"],"A stat clue: Golem (300 kg), Gyarados (235 kg) and Dragonite (210 kg) are the three heaviest Pokémon on this board -- everything else here weighs under 100 kg."),
  ("PIPER",5,"myth:pied-piper",["Hypno"],"A folklore clue: Hypno echoes the Pied Piper of Hamelin, who lured a town's children away with his music. Hypno lures with a swinging pendulum instead -- its Pokédex even tells of an incident where it took away a child it had hypnotized."),
  ("ANTENNAE",2,"sprite:antennae",["Butterfree","Venonat","Dragonite"],"Look at the sprites: Butterfree has two long, curled antennae, Venonat has a pair of antennae poking out of its fuzzy head, and Dragonite has two thin antennae sprouting from its forehead."),
  ("TUNNEL",3,"lore:digger",["Diglett"],"Diglett (the Mole Pokémon) spends its whole life tunnelling just beneath the surface, only ever poking its head up out of the soil -- farmers love it, because the ground it tunnels through is left perfectly tilled."),
], exclude=sorted(set(ex("trainer:Ash","sprite:antennae","arch:mole")+[n for n,r in FACTS.items() if r["gen"]==1 and r["weight"]>=1000]+
    ["Pikachu","Raichu","Bulbasaur","Squirtle","Charmeleon","Charizard","Caterpie","Metapod","Pidgeot","Pidgey","Krabby","Kingler","Mankey","Primeape","Muk","Tauros","Lapras","Snorlax","Haunter",
     "Weedle","Kakuna","Beedrill","Venomoth","Scyther","Electabuzz","Paras","Parasect","Pinsir","Dugtrio","Sandshrew","Sandslash",
     "Rattata","Raticate","Drowzee","Jigglypuff","Wigglytuff","Mr. Mime","Jynx","Kadabra","Abra","Alakazam","Exeggcute","Clefairy","Clefable",
     "Grimer","Koffing","Weezing","Magneton","Dratini","Dragonair","Magikarp","Ekans","Arbok"])-{"Charmander","Butterfree","Pidgeotto","Golem","Gyarados","Dragonite","Hypno","Venonat","Diglett"}),
  hints={"Charmander":("LIZARD",2,"Charmander is a small orange lizard with a flame on the tip of its tail -- the flame shows how healthy it is."),
         "Butterfree":("HONEY",3,"Butterfree gathers honey from flowers every day, carrying it home on the fine hairs of its legs."),
         "Pidgeotto":("TALONS",2,"Pidgeotto snatches its prey with its sharp talons and carries it off, sometimes from miles away."),
         "Golem":("MEGATON",3,"Golem is the Megaton Pokémon -- a living boulder so hard that dynamite blasts barely scratch it."),
         "Gyarados":("RAMPAGE",3,"Gyarados is infamous for its rampages: once it starts, it won't stop until everything around it is destroyed."),
         "Dragonite":("SAILORS",3,"Dragonite is said to guide shipwrecked sailors safely back to shore."),
         "Hypno":("PENDULUM",2,"Hypno always carries a pendulum, which it swings to hypnotize anyone who looks at it."),
         "Venonat":("FUZZ",2,"Venonat is covered in thick, fuzzy hair, with big red eyes that are really clusters of tiny eyes."),
         "Diglett":("BURROW",2,"Diglett lives in burrows just under the ground, tilling the soil as it tunnels.")})
board("2027-01-15","mixed","Hard",[
  ("WRESTLER",3,"job:wrestler",["Hawlucha","Incineroar","Hariyama"],"All three are wrestlers: Hawlucha is a masked lucha libre high-flyer, Incineroar is modelled on a pro-wrestling villain (it's literally the Heel Pokémon), and Hariyama is a sumo wrestler whose open-palm slaps can send a truck flying."),
  ("TRADE",5,"evo:trade",["Boldore","Phantump","Spritzee"],"An evolution-method clue: Boldore (into Gigalith), Phantump (into Trevenant) and Spritzee (into Aromatisse, while holding a Sachet) only evolve when they're traded to another player. Nothing else on this board does."),
  ("CETACEAN",4,"arch:cetacean",["Wailord","Palafin"],"A technical animal group: cetaceans are the whales, dolphins and porpoises. Wailord is a colossal blue whale (the Float Whale Pokémon), and Palafin is a dolphin that turns into a superhero."),
  ("MASK",2,"sprite:mask",["Hawlucha","Ogerpon"],"Both wear a mask: Hawlucha's face is a bright lucha libre wrestling mask, and Ogerpon wears one of four ogre masks (the Teal Mask by default) that change its type and power."),
], exclude=sorted(set(ex("arch:cetacean","arch:whale","arch:dolphin")+
    ["Kadabra","Machoke","Graveler","Haunter","Poliwhirl","Slowpoke","Onix","Scyther","Seadra","Porygon","Porygon2","Rhydon","Electabuzz","Magmar","Dusclops","Clamperl","Feebas",
     "Gurdurr","Karrablast","Shelmet","Swirlix","Pumpkaboo","Roggenrola","Gigalith","Trevenant","Aromatisse","Timburr","Conkeldurr",
     "Wailmer","Cetoddle","Cetitan","Finizen","Dondozo","Kyogre","Seel","Dewgong","Popplio","Brionne","Primarina","Spheal","Sealeo","Walrein","Lapras","Mantine","Mantyke","Lumineon","Finneon","Bruxish",
     "Makuhita","Litten","Torracat","Machop","Machamp","Hitmonlee","Hitmonchan","Hitmontop","Tyrogue","Throh","Sawk","Mienfoo","Mienshao","Medicham","Meditite","Tepig","Pignite","Emboar",
     "Crabrawler","Crabominable","Bewear","Stufful","Passimian","Hakamo-o","Kommo-o","Jangmo-o","Urshifu","Kubfu","Annihilape","Primeape","Mankey","Grapploct","Clobbopus","Toxicroak","Croagunk","Lucario","Riolu","Pangoro","Pancham","Quaquaval","Falinks","Sirfetch'd","Infernape","Monferno","Chimchar",
     "Yamask","Cofagrigus","Runerigus","Sableye","Zigzagoon","Linoone","Obstagoon","Purrloin","Liepard","Nickit","Thievul","Sandile","Krokorok","Krookodile","Zorua","Zoroark","Masquerain","Surskit","Grimmsnarl","Morgrem","Impidimp",
     "Mimikyu","Mr. Mime","Mime Jr.","Mr. Rime","Duskull","Dusknoir","Shuppet","Banette","Sigilyph","Meowstic","Grafaiai","Shroodle","Ninjask","Accelgor","Greninja","Frogadier","Froakie","Pikachu","Teddiursa","Spinda","Lokix","Inteleon",
     "Grimer","Muk","Koffing","Weezing","Magneton","Gourgeist"])
    -{"Hawlucha","Incineroar","Hariyama","Boldore","Phantump","Spritzee","Wailord","Palafin","Ogerpon"}),
  hints={"Hawlucha":("ACROBAT",2,"Hawlucha leaps from high places and finishes foes with flashy aerial moves -- it's small, but it can keep up with far bigger bruisers."),
         "Incineroar":("STRIPES",2,"Incineroar is a burly, two-legged tiger with black stripes and a belt of flames around its waist."),
         "Hariyama":("SUMO",2,"Hariyama is a sumo wrestler -- its body looks soft, but it's a solid mass of muscle."),
         "Boldore":("CRYSTALS",2,"Boldore has glowing orange crystals jutting from its body -- they shine when it overflows with power."),
         "Phantump":("LOST",3,"Phantump are said to be the spirits of children who got lost in the forest, living inside old tree stumps."),
         "Spritzee":("PERFUME",2,"Spritzee gives off a fragrance -- in the past, noblewomen kept them to scent the air instead of wearing perfume."),
         "Wailord":("ENORMOUS",2,"Wailord is enormous -- at over 14 metres long it's one of the biggest Pokémon ever found."),
         "Palafin":("TRANSFORM",3,"When a friend is in danger, Palafin transforms into its muscular Hero Form."),
         "Ogerpon":("FESTIVAL",3,"Ogerpon is the masked ogre at the heart of Kitakami's Festival of Masks.")})

# ===== 2027-01-16 Sat : BRUTAL (nightly 2026-12-19) =====
board("2027-01-16","gen1","Brutal",[
  ("UNDISCOVERED",5,"egg:undiscovered",["Nidorina","Articuno"],"A breeding clue: Nidorina and Articuno are in the Undiscovered Egg Group, so neither can ever produce an Egg. For the legendary bird Articuno that's expected, but Nidorina is a famous oddity -- its pre-evolution Nidoran♀ breeds happily, yet once it evolves it can't."),
  ("FLOWER",4,"genus:flower",["Vileplume","Bellsprout"],"A Pokédex-category clue: Vileplume and Bellsprout are the only two Gen I Pokémon officially called the 'Flower Pokémon' -- though only Vileplume actually wears a giant bloom; Bellsprout's 'flower' is its bell-shaped head."),
  ("ERIKA",3,"trainer:erika",["Vileplume","Tangela"],"Erika, the flower-loving Gym Leader of Celadon City, battles with Victreebel, Tangela and Vileplume in Red & Blue -- Tangela and Vileplume are the two on this board."),
  ("SEAFOAM",4,"place:seafoam",["Articuno","Seel"],"A place clue: in Red & Blue the legendary Articuno waits in the icy depths of the Seafoam Islands, and Seel is one of the wild Pokémon that swims in their freezing caves."),
  ("ROCK",1,"type:rock",["Omastar","Kabutops","Rhydon"],"Omastar, Kabutops and Rhydon are the board's only Rock-type Pokémon -- two fossils revived on Cinnabar Island and the Drill Pokémon."),
], exclude=sorted(set(["Nidoqueen","Nidoran♀","Nidoran♂","Nidorino","Nidoking","Mewtwo","Mew","Zapdos","Moltres","Ditto",
    "Oddish","Gloom","Weepinbell","Victreebel","Bulbasaur","Ivysaur","Venusaur","Exeggcute","Exeggutor","Paras","Parasect",
    "Zubat","Golbat","Psyduck","Golduck","Slowpoke","Slowbro","Dewgong","Shellder","Cloyster","Horsea","Seadra","Krabby","Kingler",
    "Staryu","Starmie","Goldeen","Seaking","Magikarp","Gyarados","Tentacool","Tentacruel","Poliwag","Poliwhirl","Poliwrath","Lapras","Jynx",
    "Vaporeon","Omanyte","Kabuto","Squirtle","Wartortle","Blastoise","Rhyhorn","Aerodactyl",
    "Grimer","Muk","Koffing","Weezing","Magneton"])
    -{"Nidorina","Articuno","Vileplume","Bellsprout","Tangela","Seel","Omastar","Kabutops","Rhydon"}),
  hints={"Nidorina":("BURROW",3,"When Nidorina rests deep in its burrow, its spines always retract -- proof that it's relaxed."),
         "Articuno":("FREEZE",3,"Articuno is the Freeze Pokémon -- a legendary bird that freezes the moisture in the air to make snow as it flies."),
         "Vileplume":("PETALS",2,"Vileplume has huge petals -- the bigger they are, the more toxic pollen they hold."),
         "Bellsprout":("ROOTS",2,"Bellsprout soaks up moisture through its root-like feet, and snaps up bugs with its bell-shaped head."),
         "Tangela":("VINES",2,"Tangela is hidden under a tangled mass of blue vines that never stop growing."),
         "Seel":("FLIPPERS",2,"Seel is a white sea lion that loves icy water -- it swims with its flippers and bashes through ice with the hard horn on its head."),
         "Omastar":("TENTACLES",2,"Omastar is an ancient Pokémon with a heavy spiral shell and grasping tentacles; its shell grew so big it could barely move."),
         "Kabutops":("SCYTHES",2,"Kabutops is an ancient Pokémon that slashes its prey with the sharp, scythe-like blades of its arms."),
         "Rhydon":("LAVA",3,"Protected by an armour-like hide, Rhydon is said to be able to live in molten lava of 3,600 degrees.")})
board("2027-01-16","mixed","Brutal",[
  ("GOLEM",5,"myth:golem",["Regirock","Regice","Registeel"],"Regirock, Regice and Registeel are modelled on the golem of Jewish folklore -- a body of clay or stone brought to life by sacred writing. Fittingly, their Hoenn chambers can only be opened by solving puzzles written in Braille."),
  ("DROWSING",4,"genus:drowsing",["Musharna","Komala"],"A Pokédex-category clue: Musharna and Komala are both officially the 'Drowsing Pokémon' -- Musharna floats about half-asleep puffing out dream mist, and Komala spends its whole life asleep, hugging its log."),
  ("MOUNT",4,"genus:mount",["Gogoat","Cyclizar"],"A Pokédex-category clue: Gogoat and Cyclizar are both the 'Mount Pokémon' -- people in Kalos ride Gogoat through the mountains, and Paldeans have ridden Cyclizar since ancient times. (Gogoat's pre-evolution Skiddo, also a Mount Pokémon, is kept off the board.)"),
  ("GHOST",1,"type:ghost",["Dragapult","Aegislash"],"Dragapult (Dragon/Ghost) and Aegislash (Steel/Ghost) are the board's only Ghost-type Pokémon."),
  ("KALOS",3,"region:kalos",["Gogoat","Aegislash"],"Gogoat and Aegislash both debuted in Pokémon X & Y, set in the France-inspired Kalos region -- they're the only Kalos Pokémon on this board."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==6]+
    ["Regigigas","Regieleki","Regidrago","Golett","Golurk","Claydol","Baltoy","Stonjourner","Bronzor","Bronzong","Nosepass","Probopass",
     "Munna","Snorlax","Munchlax","Drowzee","Hypno","Slakoth","Vigoroth","Slaking","Darkrai","Cresselia","Spinda","Jigglypuff","Wigglytuff","Igglybuff","Slowpoke","Swalot",
     "Lapras","Ponyta","Rapidash","Mudbray","Mudsdale","Tauros","Stoutland","Charizard","Machamp","Sharpedo","Mantine","Arcanine","Wyrdeer","Basculegion","Braviary",
     "Koraidon","Miraidon","Dodrio","Rhyhorn","Rhydon","Mamoswine","Wailord","Gyarados","Ursaluna","Sneasler","Dragonite","Corviknight","Lugia",
     "Haxorus","Seismitoad","Rhyperior","Dreepy","Drakloak","Calyrex","Glastrier","Spectrier","Grimer","Muk","Koffing","Weezing","Magneton","Gourgeist"])
    -{"Regirock","Regice","Registeel","Musharna","Komala","Gogoat","Cyclizar","Dragapult","Aegislash"}),
  hints={"Regirock":("STONES",2,"Regirock's body is made entirely of stones -- when it's damaged, it searches for rocks to repair itself."),
         "Regice":("GLACIER",3,"Regice's body was made during an ice age -- its deep-frozen body can't be melted, even by fire."),
         "Registeel":("METAL",2,"Registeel's body is made of a strange metal harder than anything on Earth, yet it can stretch and shrink."),
         "Musharna":("DREAMS",3,"Musharna puffs dream mist from the mark on its forehead -- the mist changes colour depending on the dreams it ate."),
         "Komala":("LOG",2,"Komala clings to a log its parents gave it, and never lets go -- even while it's fast asleep."),
         "Gogoat":("HORNS",2,"Gogoat herds settle who leads them with clashing horns, and riders can sense its feelings through them."),
         "Cyclizar":("MOTORBIKE",3,"Cyclizar folds its front legs and races along like a motorbike -- people have ridden it since ancient times."),
         "Dragapult":("MISSILES",2,"Dragapult carries Dreepy in the holes in its horns and launches them like missiles at supersonic speed."),
         "Aegislash":("SHIELD",2,"Aegislash is a ghostly sword that hides behind its shield, switching between Shield and Blade Forme in battle.")})

# ===== 2027-01-17 Sun : EVIL (nightly 2026-12-20) =====
board("2027-01-17","gen1","Evil",[
  ("SABRINA",3,"trainer:sabrina",["Alakazam","Mr. Mime","Venomoth"],"In Red & Blue, Saffron City's psychic Gym Leader Sabrina battles with Kadabra, Mr. Mime, Venomoth and Alakazam. Kadabra is kept off this board, so it's the other three."),
  ("MALE",5,"gender:male",["Hitmonchan","Nidoking"],"Hitmonchan and Nidoking are male-only species -- every one ever found is male. Nidoking is the male half of the split Nidoran line, and Hitmonchan comes from the all-male Tyrogue family."),
  ("MOON-STONE",5,"evo:moon-stone",["Clefairy","Jigglypuff"],"Both evolve when touched by a Moon Stone -- the rare stone found deep inside Mt. Moon: Clefairy becomes Clefable and Jigglypuff becomes Wigglytuff."),
  ("EXPLOSION",4,"move:explosion",["Electrode","Geodude"],"The classic self-destructers: Electrode is the Pokémon most famous for Explosion (it blows up at the slightest shock), and wild Geodude in Mt. Moon and Rock Tunnel are notorious for blowing themselves up with Self-Destruct and Explosion."),
  ("SOUNDPROOF",5,"ability:Soundproof",["Mr. Mime","Electrode"],"Mr. Mime and Electrode share the Ability Soundproof, which makes them immune to sound-based moves like Sing, Growl, Roar and Hyper Voice."),
], exclude=sorted(set(abil("Soundproof")+[n for n in GEN1 if FACTS[n]["gender"]=="male-only"]+
    ["Abra","Kadabra","Haunter","Gastly","Gengar","Hypno","Drowzee","Voltorb","Graveler","Golem","Onix","Koffing","Weezing","Mew","Snorlax",
     "Shellder","Cloyster","Exeggcute","Exeggutor","Nidorina","Nidoqueen","Nidorino","Clefable","Wigglytuff","Nidoran♀","Nidoran♂","Chansey","Lapras"])
    -{"Alakazam","Mr. Mime","Venomoth","Hitmonchan","Nidoking","Clefairy","Jigglypuff","Electrode","Geodude"}),
  hints={"Alakazam":("SPOONS",2,"Alakazam holds a bent spoon in each hand to focus its psychic power."),
         "Mr. Mime":("BARRIER",3,"Mr. Mime is the Barrier Pokémon -- it mimes invisible walls into existence with its fingertips."),
         "Venomoth":("DUSTY",2,"Venomoth's wings are covered in dust-like scales that scatter poison when it flutters."),
         "Hitmonchan":("GLOVES",2,"Hitmonchan wears what look like red boxing gloves and punches faster than the eye can follow."),
         "Nidoking":("HORN",2,"Nidoking has a huge, poisonous horn on its forehead."),
         "Clefairy":("CURL",2,"Clefairy has a little curl of hair on its forehead."),
         "Jigglypuff":("LULLABY",3,"Jigglypuff sings a lullaby that sends everyone who hears it to sleep."),
         "Electrode":("POKEBALL",2,"Electrode looks like a giant upside-down Poké Ball."),
         "Geodude":("BOULDER",2,"Geodude is a round boulder with two muscly arms.")})
board("2027-01-17","mixed","Evil",[
  ("PHOENIX",5,"myth:phoenix",["Ho-Oh","Moltres"],"Both are modelled on the phoenix, the mythical fire bird reborn from its own ashes: Ho-Oh is based on the fenghuang (the Chinese phoenix) and famously revived the three Burned Tower beasts, while Moltres is the classic Western phoenix with wings of flame."),
  ("RABBIT",3,"arch:rabbit",["Azumarill","Diggersby","Lopunny"],"All three are rabbits: Azumarill is officially the 'Aqua Rabbit Pokémon', Lopunny is the 'Rabbit Pokémon', and Diggersby is a burly rabbit that digs with its huge ears."),
  ("MAGICIAN",5,"ability:Magician",["Hoopa","Klefki"],"Hoopa and Klefki share the Ability Magician, which steals the target's held item when their move hits. It's Hoopa's only Ability -- fitting for the genie-like Mischief Pokémon -- and Klefki's hidden one."),
  ("HOARD",4,"lore:hoard",["Klefki","Greedent","Gimmighoul"],"All three hoard treasure: Klefki collects keys and never lets go of one it likes, Greedent crams berries into its tail and cheeks (the Pokédex calls it the Greedy Pokémon), and Gimmighoul guards a treasure chest and gathers coins."),
  ("HP",5,"stat:hp",["Greedent","Ho-Oh","Azumarill"],"The three highest HP stats on this board: Greedent (120), Ho-Oh (106) and Azumarill (100). Every other tile has a base HP of 90 or less."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["base"]["hp"]>=86]+abil("Magician")+genus("Rabbit Pokémon","Aqua Rabbit Pokémon")+abil("Cheek Pouch")+
    ["Buneary","Scorbunny","Raboot","Cinderace","Bunnelby","Marill","Azurill","Nidoran♀","Nidoran♂","Nidorina","Nidorino","Wigglytuff","Pikachu",
     "Talonflame","Fletchinder","Fletchling","Articuno","Zapdos","Lugia","Volcarona","Larvesta","Oricorio","Pidgeot","Charizard","Torchic","Combusken","Blaziken",
     "Entei","Raikou","Suicune","Alakazam","Kadabra","Abra","Mismagius","Misdreavus","Meowscarada","Floragato","Sprigatito","Mr. Mime","Mime Jr.","Mr. Rime",
     "Hatterene","Hattrem","Hatenna","Zoroark","Zorua","Delphox","Braixen","Fennekin","Gholdengo","Skwovet","Meowth","Persian","Perrserker","Murkrow","Honchkrow",
     "Sableye","Teddiursa","Ursaring","Combee","Vespiquen","Carbink","Diancie","Pachirisu","Sneasel","Weavile","Kecleon","Stantler"])
    -{"Ho-Oh","Moltres","Azumarill","Diggersby","Lopunny","Hoopa","Klefki","Greedent","Gimmighoul"}),
  hints={"Ho-Oh":("RAINBOW",3,"Ho-Oh is the Rainbow Pokémon -- its feathers shine in seven colours and a rainbow forms in its wake."),
         "Moltres":("FLAMES",2,"Moltres' wings and tail are made of blazing flames."),
         "Azumarill":("TAIL",2,"Azumarill has a round, bouncy, ball-shaped tail that floats."),
         "Diggersby":("SHOVELS",3,"Diggersby's huge ears work like shovels -- strong enough to lift a boulder."),
         "Lopunny":("FLUFF",2,"Lopunny has thick, fluffy cream-coloured fur on its ears and legs."),
         "Hoopa":("RINGS",2,"Hoopa carries golden rings that can warp space and summon things through them."),
         "Klefki":("KEYS",3,"Klefki is the Key Ring Pokémon -- it jingles its collection of keys at attackers."),
         "Greedent":("SQUIRREL",3,"Greedent is a big, greedy squirrel."),
         "Gimmighoul":("CHEST",3,"Gimmighoul hides inside a treasure chest -- or roams about carrying a single coin.")})

# ===== 2027-01-18 Mon : EASY (nightly 2026-12-21) =====
board("2027-01-18","gen1","Easy",[
  ("WATER",1,"type:water",["Squirtle","Krabby","Seaking"],"Squirtle, Krabby and Seaking are the board's Water-types -- the tiny turtle starter that squirts water from its mouth, the river crab with big pincers, and the horned goldfish that swims upstream in autumn."),
  ("GROUND",1,"type:ground",["Sandshrew","Cubone","Dugtrio"],"Sandshrew, Cubone and Dugtrio are the board's Ground-types -- the desert mouse that curls into a ball, the lonely Pokémon that wears its mother's skull, and the three-headed mole that burrows underground."),
  ("NORMAL",1,"type:normal",["Pidgey","Fearow"],"Pidgey and Fearow are the board's Normal-types (both Normal/Flying) -- the gentle little bird that kicks up sand to hide, and Spearow's big evolution with its long, sharp beak."),
  ("MASCOT",3,"lore:mascot",["Pikachu"],"Pikachu is the face of the whole Pokémon franchise -- Ash's partner in the anime and the series' official mascot since the 1990s."),
], exclude=["Raichu","Clefairy","Clefable","Jigglypuff","Eevee","Meowth","Psyduck","Togepi","Nidoran♀","Nidoran♂","Diglett","Marowak","Sandslash","Rattata","Raticate","Snorlax","Spearow","Rhyhorn","Rhydon","Onix","Geodude","Graveler","Golem","Kingler","Goldeen","Blastoise","Wartortle","Munchlax","Nidorino","Nidoking","Paras","Parasect","Rapidash","Ponyta","Metapod","Kakuna","Shellder","Cloyster"],
  hints={"Squirtle":("SHELL",2,"Squirtle has a round brown shell -- it withdraws into it, then sprays water back at its foe."),
         "Krabby":("PINCERS",2,"Krabby has two big red pincers it uses to grip and balance."),
         "Seaking":("HORN",2,"Seaking has a sharp horn on its forehead -- it uses it to bore nests into river stones."),
         "Sandshrew":("BALL",2,"Sandshrew curls itself up into a tight, spiny ball to protect itself."),
         "Cubone":("SKULL",2,"Cubone wears the skull of its late mother as a helmet."),
         "Dugtrio":("MOLE",3,"Dugtrio is a mole-like Pokémon -- three heads that pop up out of the ground together."),
         "Pidgey":("GUST",3,"Pidgey flaps its wings to kick up a gust of sand, blinding its foe -- Gust is one of the first moves it learns."),
         "Fearow":("BILL",2,"Fearow has a very long, thin, pointed bill that it uses to pluck prey out of water and soil."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in the red pouches on its cheeks.")})
board("2027-01-18","mixed","Easy",[
  ("FAIRY",1,"type:fairy",["Sylveon","Dedenne","Mimikyu"],"Sylveon, Dedenne and Mimikyu are the board's Fairy-types -- Eevee's ribbon-feelered evolution, the antenna-whiskered electric rodent (Electric/Fairy), and the lonely ghost hiding under a Pikachu costume (Ghost/Fairy)."),
  ("STARTER",1,"role:starter",["Chikorita","Piplup","Fuecoco"],"All three are first-partner (starter) Pokémon you choose at the start of an adventure: Chikorita in Johto (Gold & Silver), Piplup in Sinnoh (Diamond & Pearl), and Fuecoco in Paldea (Scarlet & Violet)."),
  ("LEGENDARY",1,"role:legendary",["Groudon","Lugia"],"Groudon and Lugia are both Legendary Pokémon -- Groudon, said to have raised the continents, was the cover star of Ruby, and Lugia, the guardian of the seas, was the cover star of Silver."),
  ("CANDLE",2,"object:candle",["Litwick"],"Litwick looks just like a little wax candle, with a purple flame burning on top of its head -- the Pokédex warns it lures people in, pretending to be a guiding light."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["legendary"] or r["mythical"] or any(x.startswith("starter") for x in r.get("role",[]))]+
    ["Lampent","Chandelure","Sizzlipede","Centiskorch","Charcadet","Ceruledge","Armarouge","Volcarona","Larvesta","Magcargo","Slugma","Ponyta","Rapidash","Cyndaquil","Numel",
     "Pikachu","Pichu","Mimikyu","Grubbin","Togepi","Togetic","Togekiss","Bayleef","Meganium","Prinplup","Empoleon","Crocalor","Skeledirge","Turtonator","Binacle","Barbaracle","Arctovish","Dracovish","Sharpedo","Carvanha","Walrein","Spheal","Sealeo","Pyukumuku","Wailmer","Wailord","Mantine","Kyogre","Corsola","Lanturn","Chinchou","Tentacruel","Lapras","Dhelmise","Relicanth","Huntail","Gorebyss","Clamperl","Hoppip","Skiploom","Jumpluff","Seedot","Nuzleaf","Shiftry","Leavanny","Sewaddle","Swadloon","Naganadel","Poipole","Nihilego","Buzzwole","Pheromosa","Xurkitree","Celesteela","Kartana","Guzzlord","Stakataka","Blacephalon","Eelektrik","Eelektross","Tynamo"])
    -{"Chikorita","Piplup","Fuecoco","Groudon","Lugia"}),
  hints={"Sylveon":("RIBBONS",2,"Sylveon has ribbon-like feelers that it wraps around its Trainer's arm to soothe them."),
         "Dedenne":("WHISKERS",2,"Dedenne uses its long antenna-like whiskers to send and receive electrical signals."),
         "Mimikyu":("DISGUISE",3,"Mimikyu hides under a homemade Pikachu disguise -- nobody knows what it looks like underneath."),
         "Chikorita":("LEAF",2,"Chikorita has a big leaf on top of its head that gives off a sweet aroma."),
         "Piplup":("PENGUIN",3,"Piplup is a little penguin -- very proud, and it hates accepting food from people."),
         "Fuecoco":("REPTILE",3,"Fuecoco is a laid-back fire crocodile with a tiny flame on its head."),
         "Groudon":("CONTINENTS",3,"Groudon's Pokédex says it expanded the land by raising up continents."),
         "Lugia":("SEAS",3,"Lugia is the 'guardian of the seas', said to sleep in a deep-sea trench."),
         "Litwick":("WAX",2,"Litwick's body is made of wax, and its flame burns brighter as it absorbs life energy.")})

# ===== 2027-01-19 Tue : MEDIUM (nightly 2026-12-22) =====
board("2027-01-19","gen1","Medium",[
  ("BUG",1,"type:bug",["Caterpie","Weedle","Pinsir"],"Caterpie, Weedle and Pinsir are the board's Bug-types -- the little green caterpillar, the hairy grub with a poison stinger on its head, and the stag beetle with huge spiky horns."),
  ("FIGHTING",1,"type:fighting",["Machop","Mankey"],"Machop and Mankey are the board's Fighting-types -- Machop trains by lifting Gravelers like weights, and Mankey flies into a rage at the slightest thing."),
  ("TONGUE",2,"sprite:tongue",["Lickitung","Haunter"],"Look at the mouths: Lickitung's sticky tongue is around twice as long as its body, and Haunter's hangs out of its grin -- the Pokédex says being licked by it leaves you shaking until you faint."),
  ("FERRY",3,"lore:ferry",["Lapras"],"Lapras is Pokémon's living ferry: it's the Transport Pokémon, a gentle soul that loves carrying people across the water on its back."),
  ("DIGITAL",3,"lore:digital",["Porygon"],"Porygon is the Virtual Pokémon -- the first made entirely out of programming code, so it can slip into a computer and move around in cyberspace."),
], exclude=["Gastly","Gengar","Ekans","Arbok","Growlithe","Arcanine","Slowpoke","Slowbro","Shellder","Cloyster","Dragonite","Dragonair","Victreebel","Weepinbell","Bellsprout","Blastoise","Wartortle","Squirtle","Gyarados","Pidgeot","Tentacruel","Magnemite","Magneton","Voltorb","Electrode","Mewtwo","Ditto","Hitmonlee","Hitmonchan","Machoke","Machamp","Primeape","Poliwrath","Kabutops","Kabuto","Meowth","Charizard","Dodrio","Rapidash","Tauros"],
  hints={"Caterpie":("LEAVES",3,"Caterpie has a huge appetite -- it munches through leaves bigger than its own body."),
         "Weedle":("STINGER",2,"Weedle has a sharp, poisonous stinger on top of its head."),
         "Pinsir":("BEETLE",3,"Pinsir is a big stag beetle that grips its prey between its two spiky horns."),
         "Machop":("GYM",3,"Machop never stops working out -- it lifts Gravelers to build up its muscles."),
         "Mankey":("TANTRUM",3,"Mankey is a furry little ape that can throw a violent tantrum at any moment."),
         "Lickitung":("SLOBBER",3,"Lickitung licks everything it meets, leaving it covered in sticky slobber."),
         "Haunter":("SPOOKY",3,"Haunter is a ghost that can slip through walls and lurks in the dark."),
         "Lapras":("PLESIOSAUR",3,"Lapras looks like a plesiosaur, the long-necked sea reptile, with a shell on its back."),
         "Porygon":("BLOCKY",2,"Porygon's body is built from flat, blocky polygons, like an early 3D computer model.")})
board("2027-01-19","mixed","Medium",[
  ("ELECTRIC",1,"type:electric",["Blitzle","Emolga"],"Blitzle and Emolga are the board's Electric-types -- the zebra foal whose mane flashes with stored lightning, and the flying squirrel that glides from tree to tree, zapping as it goes."),
  ("DRAGON",1,"type:dragon",["Frigibax","Noibat"],"Frigibax and Noibat are the board's Dragon-types -- Frigibax is a chilly little Dragon/Ice Pokémon with an icy fin on its back, and Noibat is a Flying/Dragon bat with speaker-like ears."),
  ("COTTON",2,"sprite:cotton",["Swablu","Jumpluff","Eldegoss"],"Look for the white fluff: Swablu (the Cotton Bird Pokémon) has wings like cotton clouds, Jumpluff (the Cottonweed Pokémon) drifts on the wind with its cotton puffs, and Eldegoss (the Cotton Bloom Pokémon) has a big cotton hairdo full of seeds."),
  ("HONEY",3,"lore:honey",["Teddiursa","Combee"],"Both are mad about honey: Combee spends all day gathering it for its hive, and Teddiursa's paws are always soaked in honey, which it loves to lick."),
], exclude=sorted(set([n for n,r in FACTS.items() if any(w in json.dumps(r).lower() for w in("honey","cotton","fluffy","dragon"))]+
    ["Vespiquen","Ursaring","Ursaluna","Heracross","Beedrill","Burmy","Wormadam","Mothim","Beautifly","Dustox","Butterfree","Cutiefly","Ribombee","Cherubi","Cherrim","Munchlax","Snorlax","Pachirisu","Aipom","Ambipom",
     "Mareep","Flaaffy","Ampharos","Wooloo","Dubwool","Altaria","Whimsicott","Cottonee","Gossifleur","Hoppip","Skiploom","Castform","Cinccino","Swirlix","Slurpuff","Snom","Frosmoth","Volcarona","Furfrou","Alcremie","Shaymin","Sylveon","Cubchoo","Beartic","Pancham","Pangoro",
     "Gyarados","Charizard","Charmeleon","Aerodactyl","Bagon","Shelgon","Lugia","Tropius","Arctozolt","Dracozolt","Feebas","Milotic","Archeops","Archen","Avalugg","Bergmite","Sceptile","Meganium","Bayleef","Togekiss","Lunatone","Solrock"])
    -{"Swablu","Jumpluff","Eldegoss","Teddiursa","Combee","Blitzle","Emolga","Frigibax","Noibat"}),
  hints={"Blitzle":("ZEBRA",3,"Blitzle is a young zebra with a lightning-bolt mane."),
         "Emolga":("GLIDER",3,"Emolga is a flying squirrel -- it glides on the cape-like membranes under its arms."),
         "Frigibax":("CHILLY",3,"Frigibax soaks up heat through its dorsal fin and turns it into ice energy."),
         "Noibat":("EARS",2,"Noibat has enormous round ears that give off ultrasonic waves."),
         "Swablu":("CLOUDS",2,"Swablu's wings look like two fluffy white clouds."),
         "Jumpluff":("BREEZE",3,"Jumpluff rides the seasonal winds around the world, scattering its cotton spores."),
         "Eldegoss":("SEEDS",3,"Eldegoss's cotton fluff is full of nutritious seeds that it spreads on the wind."),
         "Teddiursa":("CRESCENT",2,"Teddiursa has a crescent-moon marking on its forehead."),
         "Combee":("HIVE",3,"Combee works in a big colony, bringing everything back to its hive for its queen.")})

# ===== 2027-01-20 Wed : CHALLENGING (nightly 2026-12-23) =====
board("2027-01-20","gen1","Challenging",[
  ("PSYCHIC",1,"type:psychic",["Kadabra","Slowbro","Starmie"],"Kadabra, Slowbro and Starmie are the board's Psychic-types -- Kadabra focuses its powers through a spoon, while Slowbro and Starmie are both part Water and part Psychic."),
  ("JEWEL",2,"sprite:jewel",["Starmie","Golduck"],"Look for the red gem: Golduck wears one on its forehead, and Starmie has a big, many-sided one -- its core -- right in the middle of its body."),
  ("TEAM-ROCKET",3,"trainer:team-rocket",["Arbok","Victreebel"],"Prepare for trouble! In the anime, Arbok is Jessie's loyal cobra, and Victreebel is the plant that keeps chomping on James's head."),
  ("RACE",3,"lore:race",["Ponyta","Dodrio"],"Two of Kanto's great runners. They go head-to-head in the anime's big Pokémon race, where Ash rides a Ponyta against a rival on a Dodrio -- and Ponyta evolves just in time to win."),
  ("MERMAID",3,"lore:mermaid",["Vaporeon"],"Vaporeon has a fish-like tail and fins, and its Pokédex entry says its long tail is often mistaken for a mermaid's."),
], exclude=sorted(set([n for n in GEN1 if any(("Rocket" in t or "Giovanni" in t) for t in FACTS[n]["trainer"])]+
    ["Pikachu","Meowth","Koffing","Weezing","Ekans","Weepinbell","Bellsprout","Lickitung","Growlithe","Arcanine","Magikarp","Gyarados","Nidoking","Nidoqueen","Nidorina","Nidorino",
     "Rhydon","Rhyhorn","Kangaskhan","Golem","Raticate","Rattata","Zubat","Golbat","Grimer","Muk","Machop","Machamp","Machoke","Kingler","Cloyster","Dugtrio","Diglett","Onix","Pinsir",
     "Persian","Staryu","Tentacool","Tentacruel","Dragonair","Dratini","Clefairy","Porygon","Psyduck","Ditto","Hitmonlee",
     "Rapidash","Doduo","Tauros","Jolteon","Electrode","Voltorb","Scyther","Sandslash","Eevee","Pidgeot",
     "Seel","Dewgong","Lapras","Goldeen","Seaking","Horsea","Seadra"])),
  hints={"Kadabra":("SPOON",2,"Kadabra holds a silver spoon, which boosts its psychic powers."),
         "Slowbro":("SHELL",2,"Slowbro has a big spiral shell clamped onto its tail."),
         "Starmie":("POINTS",2,"Starmie is a purple star with ten points -- two five-armed stars stacked together."),
         "Golduck":("WEBBED",2,"Golduck has webbed hands and feet, which make it a superb swimmer."),
         "Arbok":("HOOD",2,"Arbok is a cobra with a scary face pattern on its wide hood."),
         "Victreebel":("PITCHER",3,"Victreebel is a giant pitcher plant that lures prey into its mouth with a sweet scent."),
         "Ponyta":("HOOVES",2,"Ponyta's hooves are said to be harder than diamond."),
         "Dodrio":("HEADS",2,"Dodrio has three heads -- while one sleeps, the others can keep watch."),
         "Vaporeon":("EEVEELUTION",3,"Vaporeon is one of Eevee's evolutions -- the one you get with a Water Stone.")})
board("2027-01-20","mixed","Challenging",[
  ("GRASS",1,"type:grass",["Rillaboom","Lilligant"],"Rillaboom and Lilligant are the board's Grass-types -- Galar's big gorilla with a leafy mane, and the elegant Flowering Pokémon with a bloom on its head."),
  ("MOHAWK",2,"sprite:mohawk",["Toxtricity","Scrafty"],"Check out the hair: Toxtricity has a spiky punk mohawk, and Scrafty has a tall red one -- its Pokédex entry says the one with the biggest crest gets to lead the gang."),
  ("BAND",3,"lore:band",["Rillaboom","Toxtricity","Kricketune"],"Put them together and you've got a band: Rillaboom pounds a tree-stump drum, Toxtricity strums its chest like an electric guitar, and Kricketune plays its knife-like arms like a violin."),
  ("LUSAMINE",3,"trainer:lusamine",["Lilligant","Bewear","Clefable"],"All three are on the team of Lusamine, the Ultra Beast-obsessed president of the Aether Foundation in Pokémon Sun and Moon -- her love of all things pretty and cuddly shows in her choices."),
  ("SPIDER",3,"arch:spider",["Galvantula","Araquanid"],"Both are based on spiders: Galvantula is a furry electric tarantula, and Araquanid is a diving bell spider, which really does carry a bubble of air underwater."),
], exclude=sorted(set([n for n,r in FACTS.items() if "spider" in r["arch"] or any("mohawk" in s for s in r["sprite"])]+
    ["Milotic","Mismagius","Nihilego","Absol",
     "Spinarak","Ariados","Joltik","Dewpider","Tarountula","Spidops","Surskit","Masquerain","Orbeetle",
     "Scraggy","Toxel","Loudred","Grimmsnarl","Blitzle","Zebstrika","Flamigo","Quaquaval","Pawmot","Staraptor","Blaziken","Hawlucha","Pawniard","Bisharp","Kingambit","Infernape","Salandit",
     "Thwackey","Grookey","Kricketot","Exploud","Whismur","Noivern","Noibat","Chimecho","Chingling","Bronzong","Chatot","Meloetta","Jigglypuff","Wigglytuff","Igglybuff",
     "Primarina","Popplio","Brionne","Obstagoon","Skeledirge","Volbeat","Illumise","Oricorio","Lapras","Altaria","Poliwrath","Hitmontop","Zeraora","Marowak","Perrserker","Politoed","Poliwhirl","Sylveon","Tatsugiri",
     "Clefairy","Vibrava","Flygon","Squawkabilly","Kommo-o","Hakamo-o","Jangmo-o","Stufful","Swalot","Mabosstiff"])-{"Toxtricity","Scrafty","Galvantula","Araquanid"}),
  hints={"Rillaboom":("DRUMMER",3,"Rillaboom drums on its tree stump to control the power of its roots."),
         "Lilligant":("PETALS",2,"Lilligant has a big red-orange flower on top of its head."),
         "Toxtricity":("PUNK",3,"Toxtricity is the Punk Pokémon -- bad attitude and all."),
         "Scrafty":("HOODLUM",3,"Scrafty is the Hoodlum Pokémon -- it hangs around in a gang and headbutts trespassers."),
         "Kricketune":("MOUSTACHE",2,"Kricketune looks as if it has a long, curly moustache."),
         "Bewear":("HUG",3,"Bewear loves to hug its friends -- with enough strength to crush their bones."),
         "Clefable":("LUNAR",3,"Clefable is a shy fairy, said to come out to quiet lakes on moonlit nights."),
         "Galvantula":("WEBS",3,"Galvantula traps its prey in electrically charged webs."),
         "Araquanid":("HELMET",2,"Araquanid wears a big bubble of water over its head like a diver's helmet.")})

# ===== 2027-01-21 Thu : HARD (nightly 2026-12-24) =====
board("2027-01-21","gen1","Hard",[
  ("COCOON",2,"sprite:cocoon",["Metapod","Kakuna"],"Two bugs mid-transformation: Metapod is a hard green chrysalis on its way to becoming Butterfree, and Kakuna is a yellow one on its way to Beedrill. The Pokédex calls both of them the Cocoon Pokémon."),
  ("VEGGIE",3,"food:vegetable",["Oddish","Farfetch'd"],"Salad time: Oddish looks like a radish or turnip with its leafy top poking out of the soil, and Farfetch'd never goes anywhere without its leek."),
  ("SHADOW",3,"lore:shadow",["Gengar"],"Gengar is the Shadow Pokémon. Its Pokédex entry says that under a full moon it likes to mimic people's shadows and laugh at their fright."),
  ("CASINO",4,"place:casino",["Abra","Dratini"],"Both are prizes at Celadon City's Rocket Game Corner in Pokémon Red and Blue -- win enough coins on the slot machines and you can swap them for an Abra or a Dratini."),
  ("ATTACK",5,"stat:attack",["Flareon","Hitmonlee"],"These two have the highest Attack stats on the board: a surprising 130 for fluffy little Flareon, and 120 for the Kicking Pokémon, Hitmonlee."),
], exclude=sorted(set([n for n in GEN1 if FACTS[n]["base"]["attack"]>=95]+
    ["Gastly","Haunter","Clefairy","Clefable","Nidorina","Nidorino","Porygon","Vulpix","Wigglytuff","Jigglypuff","Meowth","Persian","Voltorb","Electrode","Kadabra","Alakazam","Dragonair",
     "Bulbasaur","Ivysaur","Venusaur","Gloom","Vileplume","Bellsprout","Weepinbell","Tangela","Paras","Parasect","Exeggcute","Exeggutor",
     "Koffing","Weezing","Grimer","Muk","Ditto","Caterpie","Weedle","Butterfree","Beedrill","Hitmonchan","Jolteon","Vaporeon","Eevee","Onix","Ekans","Arbok"])),
  hints={"Metapod":("CHRYSALIS",3,"Metapod is a butterfly chrysalis -- soft inside its shell while it waits to evolve."),
         "Kakuna":("PUPA",3,"Kakuna is a wasp pupa that can barely move while it gets ready to evolve."),
         "Oddish":("TURNIP",2,"Oddish looks like a round blue turnip with leaves sprouting from its head."),
         "Farfetch'd":("ONION",2,"Farfetch'd carries a leek, also known as a spring onion, which it uses as a weapon -- and an emergency snack."),
         "Gengar":("GRIN",2,"Gengar always has a huge, toothy grin."),
         "Abra":("TELEPORT",3,"Abra senses danger even while asleep and teleports away -- which makes it very hard to catch."),
         "Dratini":("SERPENT",3,"Dratini is a small sea serpent that keeps shedding its skin as it grows."),
         "Flareon":("EEVEELUTION",3,"Flareon is what Eevee becomes when you use a Fire Stone."),
         "Hitmonlee":("KICKER",3,"Hitmonlee's springy legs stretch out to deliver powerful kicks.")})
board("2027-01-21","mixed","Hard",[
  ("DRINK",3,"object:drink",["Sinistea","Poltchageist"],"Fancy a cuppa? Sinistea is a ghost living in a cup of cold black tea, and Poltchageist is a ghostly matcha green tea that lives in a tea caddy."),
  ("JASMINE",3,"trainer:jasmine",["Ampharos","Steelix"],"Both belong with Jasmine, Olivine City's gym leader: Steelix is her star partner, and Ampharos is Amphy, the sick lighthouse Pokémon she refuses to leave until you bring its medicine."),
  ("TOTEM",4,"place:totem",["Wishiwashi","Lurantis","Salazzle"],"All three are Totem Pokémon, the giant bosses of Alola's island trials in Pokémon Sun and Moon: Wishiwashi in Lana's, Salazzle in Kiawe's and Lurantis in Mallow's."),
  ("WEAKEST",5,"stat:lowest-total",["Wishiwashi","Sunkern","Blipbug"],"Add up all their base stats and these are the three lowest totals of any Pokémon: Wishiwashi has 175 in its Solo Form, with Sunkern and Blipbug just above on 180."),
], exclude=sorted(set([n for n,r in FACTS.items() if sum(r["base"].values())<330 or "steel" in r["types"] or r["baby"] or any("jasmine" in t.lower() for t in r["trainer"])]+
    ["Raticate","Gumshoos","Marowak","Araquanid","Vikavolt","Togedemaru","Mimikyu","Ribombee","Kommo-o","Natu","Xatu","Sigilyph","Trevenant","Torterra",
     "Polteageist","Sinistcha","Miltank","Ludicolo","Spinda","Alcremie","Milcery","Shuckle","Golbat","Crobat","Tsareena","Steenee","Bounsweet","Vanillite","Vanillish","Vanilluxe","Appletun","Flapple","Dipplin","Hydrapple",
     "Magnemite","Magneton","Flaaffy","Mareep","Onix","Magikarp","Feebas","Sunflora","Unown","Ditto","Smeargle","Luvdisc","Delibird","Lanturn","Raikou","Decidueye","Bulbasaur","Ivysaur","Venusaur"])),
  hints={"Sinistea":("CUP",2,"Sinistea lives inside a chipped teacup."),
         "Poltchageist":("CADDY",3,"Poltchageist lives in a tea caddy, and its body is made of matcha, the powdered green tea."),
         "Ampharos":("LIGHTHOUSE",3,"Ampharos's tail shines so brightly that it can guide ships home."),
         "Steelix":("GIRDERS",2,"Steelix is a colossal metal snake, its body like a chain of steel segments."),
         "Wishiwashi":("SCHOOL",3,"Wishiwashi gather in a huge school that takes the shape of one giant fish."),
         "Lurantis":("ORCHID",2,"Lurantis is a flower that looks just like a pink orchid mantis."),
         "Salazzle":("LIZARD",3,"Salazzle is a sleek black lizard that gives off toxic gas."),
         "Sunkern":("SEED",2,"Sunkern is a sunflower seed with two little leaves on top."),
         "Blipbug":("LARVA",3,"Blipbug is a tiny larva that grows up to become the ladybird Orbeetle.")})

# ===== 2027-01-22 Fri : HARD (nightly 2026-12-25) =====
board("2027-01-22","gen1","Hard",[
  ("STRIPES",2,"sprite:stripes",["Electabuzz","Arcanine"],"Both wear bold black stripes: Electabuzz has jagged, lightning-like ones across its yellow fur, and Arcanine has tiger-style ones on its orange coat."),
  ("GALAR",3,"region:galar",["Zapdos","Meowth"],"Both were reinvented for the Galar region in Sword and Shield: Galarian Zapdos is a flightless, fast-running Fighting-type, and Galarian Meowth is a scruffy, bearded Steel-type that evolves into Perrserker."),
  ("FLUTE",3,"object:flute",["Snorlax"],"In Pokémon Red and Blue a sleeping Snorlax blocks the road, and the only way to wake it is to play the Poké Flute."),
  ("SAFARI",4,"place:safari",["Scyther","Rhyhorn","Kangaskhan"],"All three can be found in Fuchsia City's Safari Zone in Pokémon Red -- where you can't battle, only throw bait, rocks and Safari Balls and hope they don't run away."),
  ("FIRE-STONE",5,"evo:fire-stone",["Arcanine","Ninetales"],"Both only exist thanks to a Fire Stone: use one on Growlithe to get Arcanine, or on Vulpix to get Ninetales."),
], exclude=sorted(set([n for n in GEN1 if "fire" in FACTS[n]["types"]]+
    ["Nidoran♀","Nidoran♂","Nidorina","Nidorino","Nidoqueen","Nidoking","Exeggcute","Exeggutor","Paras","Parasect","Venonat","Venomoth","Doduo","Dodrio","Pinsir","Chansey","Tauros",
     "Magikarp","Goldeen","Seaking","Poliwag","Poliwhirl","Poliwrath","Psyduck","Golduck","Slowpoke","Slowbro","Krabby","Kingler","Dratini","Dragonair","Dragonite","Cubone","Marowak","Lickitung","Tangela","Eevee","Gyarados",
     "Farfetch'd","Weezing","Koffing","Mr. Mime","Articuno","Moltres","Persian","Pikachu","Raichu","Beedrill","Weedle","Ekans","Arbok","Raticate","Rattata","Sandslash","Sandshrew","Tentacruel","Butterfree","Wartortle",
     "Jigglypuff","Wigglytuff","Clefairy","Clefable","Caterpie","Omanyte","Kabuto","Diglett","Dugtrio"])),
  hints={"Electabuzz":("PYLON",3,"Electabuzz loves strong electricity and often turns up near power plants, where it can cause blackouts."),
         "Arcanine":("HOUND",3,"Arcanine is a huge, majestic hound, said to run 10,000 km in a single day and night."),
         "Zapdos":("THUNDERBIRD",3,"Zapdos is a legendary thunderbird that drops lightning bolts from the storm clouds."),
         "Meowth":("COIN",2,"Meowth has a gold coin on its forehead, and it loves collecting shiny things."),
         "Snorlax":("NAP",3,"Snorlax does little except eat and sleep -- it isn't satisfied until it has eaten around 400 kg of food."),
         "Scyther":("MANTIS",3,"Scyther is based on a praying mantis, with huge blades for arms."),
         "Rhyhorn":("CHARGE",3,"Once Rhyhorn starts charging it can't easily stop -- it just smashes through whatever's in the way."),
         "Kangaskhan":("POUCH",2,"Kangaskhan carries its baby in the pouch on its belly."),
         "Ninetales":("FOX",3,"Ninetales is a graceful golden fox with nine long tails.")})
board("2027-01-22","mixed","Hard",[
  ("MOUSTACHE",2,"sprite:moustache",["Stoutland","Probopass"],"Two of the finest moustaches in the Pokédex: Stoutland's is long, cream and droopy, while Probopass's bushy black one is made of iron filings stuck on by magnetism."),
  ("SEASONING",3,"food:seasoning",["Garganacl","Scovillain"],"Salt and pepper! Garganacl is the Rock Salt Pokémon, which sprinkles healing salt on injured Pokémon, and Scovillain is the Spicy Pepper Pokémon, named after the Scoville scale that measures how hot a chilli is."),
  ("SPLASH",4,"move:splash",["Feebas","Spoink","Cosmog"],"All three can learn Splash, the famously useless move where the user just bounces about and nothing happens -- a good match for a floppy fish, a pig on a spring and a helpless little cloud of gas."),
  ("PRANKSTER",5,"ability:Prankster",["Sableye","Whimsicott"],"Both can have the Prankster Ability, which gives their status moves extra priority -- so they usually get their mischief in before the opponent can move."),
], exclude=sorted(set([n for n,r in FACTS.items() if "Prankster" in r["abilities"] or "water" in r["types"] or r["family"] in("Clefairy","Hoppip","Wobbuffet","Buneary","Bounsweet")
     or any(k in s for s in r["sprite"] for k in("mustache","whisker","beard"))]+
    ["Grumpig","Mimikyu","Delibird","Nacli","Naclstack","Capsakid","Smoliv","Dolliv","Arboliva","Farfetch'd","Sirfetch'd","Tropius","Maractus","Roserade","Bellossom","Parasect","Foongus","Amoonguss",
     "Alakazam","Mr. Rime","Mr. Mime","Hariyama","Volcanion","Pyukumuku","Mightyena","Squawkabilly","Gholdengo","Granbull","Snubbull","Braviary","Bouffalant","Herdier","Lillipup","Magnezone","Nosepass","Regirock",
     "Cosmoem","Solgaleo","Lunala","Zorua","Zoroark","Hoopa","Gengar","Haunter","Impidimp","Orthworm","Drampa","Camerupt","Numel","Abomasnow","Mabosstiff","Conkeldurr","Hippowdon","Cyclizar","Appletun","Applin","Flapple","Dipplin","Honchkrow","Revavroom"])
    -{"Stoutland","Probopass","Garganacl","Scovillain","Feebas","Spoink","Cosmog","Sableye","Whimsicott"}),
  hints={"Stoutland":("TERRIER",3,"Stoutland is a big shaggy terrier that rescues people stranded in mountains and at sea."),
         "Probopass":("MAGNET",3,"Probopass is the Compass Pokémon: its body gives off a powerful magnetic field."),
         "Garganacl":("BLOCKS",2,"Garganacl is a hulking figure stacked up from chunky blocks of rock salt."),
         "Scovillain":("SPICE",3,"Scovillain is a two-headed chilli plant -- the red head breathes fire."),
         "Feebas":("SHABBY",3,"Feebas is a shabby-looking fish that most people ignore, until it evolves into the beautiful Milotic."),
         "Spoink":("BOUNCE",3,"Spoink bounces on its springy tail all day long -- the shock of each bounce keeps its heart beating."),
         "Cosmog":("NEBULA",3,"Cosmog is a baby cloud of gas that looks like a tiny starry nebula, and Lillie carries it about in her bag."),
         "Sableye":("CAVES",3,"Sableye lives deep in caves, where it eats rocks and gemstones -- which is how its eyes turned into gems."),
         "Whimsicott":("WIND",3,"Whimsicott rides on whirlwinds and slips into houses to make mischief, leaving fluff behind.")})

# ===== 2027-01-23 Sat : BRUTAL (nightly 2026-12-26) =====
board("2027-01-23","gen1","Brutal",[
  ("BILL",4,"trainer:bill",["Eevee","Nidorino","Kabuto"],"All about Bill, the PokéManiac who built the PC storage system: he's the one with an Eevee to give away in the original games, a teleporter accident turns him into a Nidorino in Let's Go, and in the anime he gets stuck inside a Kabuto costume."),
  ("TAIL-WHIP",4,"move:tail-whip",["Eevee","Wartortle","Vulpix"],"All three learn Tail Whip, a cute wag of the tail that makes the opponent drop its guard and lowers its Defense. Wartortle's big fluffy tail and Vulpix's six curly ones are ideal for it."),
  ("EXCLUSIVE",4,"game:version-exclusive",["Vulpix","Growlithe","Gloom"],"Each can only be found in one version of the original games: Growlithe and Gloom are in Pokémon Red but not Blue, and Vulpix is in Blue but not Red. To get them all, you had to trade with a friend."),
  ("HORN",2,"sprite:horn",["Nidorino","Dewgong"],"Look at their foreheads: Nidorino has a sharp, venomous horn, and Dewgong has a short white one that it uses to smash through thick ice."),
  ("VAMPIRE",3,"lore:vampire",["Golbat"],"Golbat is a bloodsucking bat: its Pokédex entries say it bites with four sharp fangs and can drink so much blood in one go that it becomes too heavy to fly properly."),
], exclude=sorted(set(
    # version exclusives (Red / Blue)
    ["Ekans","Arbok","Oddish","Vileplume","Mankey","Primeape","Arcanine","Scyther","Electabuzz","Sandshrew","Sandslash","Ninetales","Meowth","Persian","Bellsprout","Weepinbell","Victreebel","Magmar","Pinsir","Mew",
    # learn Tail Whip
     "Squirtle","Blastoise","Rattata","Raticate","Nidoran♀","Nidorina","Nidoqueen","Pikachu","Raichu","Psyduck","Golduck","Cubone","Marowak","Rhyhorn","Rhydon","Kangaskhan","Goldeen","Seaking",
     "Vaporeon","Jolteon","Flareon","Tauros","Ponyta","Rapidash","Slowpoke","Slowbro","Lickitung","Clefairy","Chansey","Ditto",
    # horns / Bill / bills / vampires
     "Nidoran♂","Nidoking","Seel","Weedle","Beedrill","Charmeleon","Charizard","Onix","Dragonair","Dragonite","Lapras","Cloyster","Venonat","Venomoth","Butterfree","Caterpie","Exeggutor","Aerodactyl","Gyarados",
     "Clefable","Porygon","Abra","Moltres","Zapdos","Articuno","Farfetch'd","Doduo","Dodrio","Pidgey","Pidgeotto","Pidgeot","Spearow","Fearow","Zubat","Gengar","Haunter","Gastly","Jynx","Omanyte","Omastar","Kabutops"])),
  hints={"Eevee":("SCRUFF",2,"Eevee has a big, fluffy cream collar of fur around its neck."),
         "Nidorino":("VENOM",3,"Nidorino's horn is packed with poison, which it injects on impact."),
         "Kabuto":("ANCIENT",3,"Kabuto is an ancient sea creature brought back to life from the Dome Fossil."),
         "Wartortle":("TERRAPIN",3,"Wartortle is a turtle with furry ears and tail, and it's said to live for thousands of years."),
         "Vulpix":("SIX",2,"Vulpix has six beautiful curled tails -- it's born with just one, which splits as it grows."),
         "Growlithe":("PUPPY",3,"Growlithe is the Puppy Pokémon: brave, loyal, and always ready to bark at intruders."),
         "Gloom":("DROOL",2,"Gloom always seems to be drooling, but it's really a sticky nectar that it uses to attract prey."),
         "Dewgong":("BLUBBER",3,"Dewgong is a sleek white sea lion that's happiest in freezing water."),
         "Golbat":("FANGS",2,"Golbat's enormous mouth is armed with sharp fangs.")})
board("2027-01-23","mixed","Brutal",[
  ("SUN",4,"lore:sun",["Espeon","Volcarona","Solgaleo"],"Espeon and Volcarona are both called the Sun Pokémon in the Pokédex -- Volcarona is even said to have stood in for the sun when volcanic ash darkened the sky -- and Solgaleo, the Sunne Pokémon, is known as the beast that devours the sun."),
  ("QUIVER-DANCE",4,"move:quiver-dance",["Volcarona","Frosmoth","Masquerain"],"All three winged bugs learn Quiver Dance, a beautiful, mystic dance that boosts Special Attack, Special Defense and Speed all at once."),
  ("FRIENDSHIP",5,"evo:friendship",["Espeon","Crobat","Frosmoth"],"You only get these by being kind: Golbat becomes Crobat when it's happy enough with its Trainer, Eevee becomes Espeon in the daytime, and Snom becomes Frosmoth at night."),
  ("CYRUS",3,"trainer:cyrus",["Honchkrow","Crobat","Weavile"],"All three belong to Cyrus, the cold-hearted boss of Team Galactic in Pokémon Diamond, Pearl and Platinum, who wants to create a new world without emotion."),
  ("HAT",2,"sprite:headwear",["Honchkrow","Ludicolo"],"Both look dressed for the occasion: Honchkrow's crest is shaped like a gangster's fedora, and Ludicolo's giant lily pad sits on its head like a sombrero."),
], exclude=sorted(set([n for n,r in FACTS.items() if "bug" in r["types"] or r["evo"]=="friendship" or any(k in s for s in r["sprite"] for k in("hat","cap","sombrero","crown","helmet","hood"))]+
    ["Solrock","Lunatone","Lunala","Cosmog","Cosmoem","Cherrim","Cherubi","Sunkern","Helioptile","Heliolisk","Groudon","Koraidon","Turtonator","Castform","Bellossom","Vileplume","Torkoal","Ninetales","Ho-Oh","Necrozma","Tropius","Blacephalon",
     "Smeargle","Bouffalant","Banette","Eiscue","Petilil","Hydrapple",
     "Golbat","Zubat","Eevee","Riolu","Munchlax","Budew","Buneary","Woobat","Chansey","Happiny","Togepi","Pichu","Cleffa","Igglybuff","Azurill","Chingling","Type: Null","Meowth","Azumarill","Roserade","Togekiss","Raichu","Clefable","Wigglytuff",
     "Gyarados","Magikarp","Houndoom","Houndour","Murkrow","Sneasel","Sneasler","Darkrai","Dialga","Palkia","Giratina","Rotom","Uxie","Mesprit","Azelf",
     "Delphox","Gallade","Decidueye","Rowlet","Dartrix","Quaquaval","Quaxly","Quaxwell","Mr. Rime","Hoopa","Snover","Abomasnow","Cinccino","Conkeldurr","Hatenna","Hattrem","Shiftry","Amoonguss","Parasect","Gholdengo","Carnivine","Cofagrigus","Smoliv","Dolliv",
     "Steenee","Politoed","Steelix","Bombirdier","Applin","Flapple","Appletun","Dipplin","Sinistcha","Poltchageist","Slowbro","Marowak","Cubone","Chatot","Squawkabilly","Mandibuzz","Vullaby","Ogerpon","Comfey","Bisharp","Pawniard","Falinks","Perrserker","Spiritomb"])
    -{"Espeon","Volcarona","Solgaleo","Frosmoth","Masquerain","Crobat","Honchkrow","Weavile","Ludicolo"}),
  hints={"Espeon":("FORKED",2,"Espeon has a long tail that splits into a fork, which quivers when it predicts its opponent's next move."),
         "Volcarona":("EMBERS",3,"Volcarona is a giant fiery moth that scatters burning embers from its wings."),
         "Solgaleo":("LION",3,"Solgaleo is a mighty white lion with a blazing mane, and the mascot of Pokémon Sun."),
         "Frosmoth":("ICY",3,"Frosmoth is a snow-white moth that sprinkles freezing scales like falling snow."),
         "Masquerain":("GLARE",2,"Masquerain's antennae look like a pair of big angry eyes, which scare off its enemies."),
         "Crobat":("NOISELESS",3,"Crobat's four wings let it fly so quietly that you won't hear it coming."),
         "Honchkrow":("BOSS",3,"Honchkrow is the Big Boss Pokémon, a crow that sends its Murkrow gang out to find food."),
         "Weavile":("CLAWS",2,"Weavile is the Sharp Claw Pokémon -- it carves patterns into ice and trees to signal to its pack."),
         "Ludicolo":("FESTIVE",3,"Ludicolo can't help leaping up and dancing when it hears cheerful, festive music.")})

# ===== 2027-01-24 Sun : EVIL (nightly 2026-12-27) =====
board("2027-01-24","gen1","Evil",[
  ("GIOVANNI",3,"trainer:giovanni",["Persian","Nidoqueen","Onix"],"All three fight for Giovanni, the boss of Team Rocket, in the original games: he sends out Onix in the Celadon hideout, Nidoqueen at Silph Co. and in his Viridian Gym, and Persian is his famous pampered pet, joining his team in Pokémon Yellow."),
  ("DEFENSE",5,"stat:defense",["Cloyster","Onix","Sandslash","Marowak"],"The four toughest shells, scales and skulls on the board: Cloyster (180) and Onix (160) have two of the highest base Defense stats of all the original 151, and Sandslash and Marowak both have a sturdy 110."),
  ("MOUSE",4,"genus:mouse",["Raticate","Raichu","Sandslash"],"The Pokédex officially files all three as the 'Mouse Pokémon'. That's no surprise for Raichu, but Raticate looks more like a rat and Sandslash is covered in spines!"),
  ("MONARCH",4,"lore:monarch",["Nidoqueen","Jynx"],"Two queens: one is there in Nidoqueen's name, while Jynx's Pokédex entry in Pokémon Sword says that in certain parts of Galar it was once feared and worshipped as the Queen of Ice."),
  ("LIGHTNING-ROD",5,"ability:Lightning Rod",["Raichu","Marowak"],"Both can have the Lightning Rod Ability, which draws in Electric-type moves and turns them into a Special Attack boost. For Raichu it's a rare Hidden Ability; for Marowak, think of that bone held up in a storm."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==1 and (r["base"]["defense"]>=90 or "electric" in r["types"] or "Lightning Rod" in r["abilities"])]+
    ["Rattata","Sandshrew","Nidoran♀","Nidoran♂","Nidorino","Nidorina","Nidoking","Diglett","Dugtrio","Kangaskhan","Meowth","Machamp","Hypno","Beedrill","Golbat","Arbok",
     "Butterfree","Dragonair","Gyarados","Exeggutor","Ninetales","Arcanine","Lapras","Dewgong","Wartortle","Squirtle","Venusaur","Metapod","Kakuna","Chansey","Clefable","Ekans"])),
  hints={"Persian":("FELINE",3,"Persian is the Classy Cat Pokémon -- a sleek, elegant cat with a red jewel on its forehead."),
         "Nidoqueen":("MOTHER",3,"Nidoqueen is fiercely protective of its young, and will use its scaly body to seal the entrance to its burrow."),
         "Onix":("BOULDER",2,"Onix is a giant snake made from a long chain of boulders."),
         "Cloyster":("PEARL",2,"The big black pearl in the middle of Cloyster's shell is actually its face."),
         "Raticate":("GNAW",3,"Raticate's front teeth never stop growing, so it has to gnaw on hard things to wear them down."),
         "Raichu":("ZAP",3,"Raichu can release 100,000 volts -- enough to knock out a much bigger Pokémon."),
         "Sandslash":("SPINES",2,"Sandslash's back is covered in sharp spines, and it curls into a prickly ball to protect itself."),
         "Jynx":("KISS",3,"Jynx's signature move is Lovely Kiss, which puts its target to sleep."),
         "Marowak":("BONE",2,"Marowak always carries a bone, which it uses as a club and can throw like a boomerang.")})
board("2027-01-24","mixed","Evil",[
  ("NIGHT",5,"evo:night",["Gliscor","Obstagoon","Aurorus"],"You have to stay up late for these: Gligar (holding a Razor Fang), Galarian Linoone and Amaura will only evolve into Gliscor, Obstagoon and Aurorus at night."),
  ("PIERS",4,"trainer:piers",["Obstagoon","Malamar","Skuntank"],"All three are on the team of Piers, the moody rock-star Gym Leader of Spikemuth in Pokémon Sword and Shield, who specialises in Dark types and refuses to use Dynamax."),
  ("CONTRARY",5,"ability:Contrary",["Malamar","Serperior","Shuckle"],"All three can have the Contrary Ability, which flips stat changes upside down: anything that should lower their stats raises them instead, and vice versa. That's why Serperior loves Leaf Storm -- it gets stronger every time."),
  ("STENCH",4,"lore:stench",["Skuntank","Garbodor"],"Hold your nose! Skuntank sprays a foul fluid from the tip of its tail, and Garbodor is a walking heap of rubbish that belches poisonous gas. Fittingly, both can also have an Ability called Stench, which can make opponents flinch."),
  ("UNOVA",3,"region:unova",["Serperior","Garbodor","Excadrill"],"All three first appeared in the Unova region, in Pokémon Black and White: Serperior is the final form of the Grass starter Snivy, Garbodor grew out of the big cities' rubbish, and Excadrill tunnels under the ground."),
], exclude=sorted(set([n for n,r in FACTS.items() if r["gen"]==5 or "poison" in r["types"] or "dark" in r["types"] or "ghost" in r["types"] or "Contrary" in r["abilities"] or "Stench" in r["abilities"]
      or any("moon" in x.lower() or "night" in x.lower() for x in r["lore"]+[r["genus"]])]+
    ["Gligar","Linoone","Zigzagoon","Amaura","Lycanroc","Rockruff","Chimecho","Chingling","Budew","Riolu","Lucario","Frosmoth","Snom","Ursaluna","Ursaring","Teddiursa","Tyrantrum","Tyrunt","Hoothoot","Noctowl","Lunala","Lunatone","Cresselia",
     "Clefairy","Clefable","Cosmoem","Solgaleo","Espeon","Sylveon","Eevee","Leafeon","Glaceon","Volbeat","Illumise","Sneasel","Toucannon","Gumshoos","Yungoos","Raticate","Marowak","Mothim","Ledian","Ledyba","Rattata","Cubone","Musharna","Oricorio","Kricketune",
     "Lechonk","Oinkologne","Veluza","Swinub","Goodra","Sliggoo","Bonsly","Sudowoodo","Farfetch'd","Sirfetch'd","Mr. Rime","Runerigus","Perrserker","Cursola","Dudunsparce","Rillaboom","Diglett","Dugtrio","Seviper","Ekans","Lickitung","Lickilicky","Slugma","Magcargo"])
    -{"Gliscor","Obstagoon","Aurorus","Malamar","Skuntank","Serperior","Shuckle","Garbodor","Excadrill"}),
  hints={"Gliscor":("PINCERS",2,"Gliscor is a bat-like scorpion that swoops in silently and grabs its prey with big pincers."),
         "Obstagoon":("BADGER",3,"Obstagoon is a badger dressed like a glam-rock star, black-and-white face paint and all."),
         "Aurorus":("SAILS",2,"Aurorus is a gentle, long-necked dinosaur with shimmering sails down its neck that glow like the northern lights."),
         "Malamar":("SQUID",3,"Malamar is an upside-down squid that hypnotises others with its flashing lights."),
         "Skuntank":("SPRAY",3,"Skuntank can spray its vile-smelling fluid more than 50 metres."),
         "Serperior":("SNAKE",3,"Serperior is a proud, elegant snake that can stop opponents in their tracks with just a glare."),
         "Shuckle":("JUICE",3,"Shuckle stores berries inside its shell, where they slowly turn into a delicious juice."),
         "Garbodor":("RUBBISH",2,"Garbodor is made of rubbish spilling out of a split bin bag."),
         "Excadrill":("MOLE",3,"Excadrill is a mole with steel claws that lock together into a tunnelling machine.")})

# ===== 01-25 Mon : EASY (nightly 2026-12-28) =====
board("2027-01-25","gen1","Easy",[
  ("FIRE",1,"type:fire",["Charmander","Magmar","Moltres"],"Charmander, Magmar and Moltres are the board's Fire-types -- the Kanto starter whose tail flame shows how it's feeling, the duck-billed Spitfire Pokémon, and the Legendary bird with blazing wings (Fire/Flying)."),
  ("POISON",1,"type:poison",["Ekans","Tentacool","Nidoran♀"],"Ekans, Tentacool and Nidoran♀ are the board's Poison-types -- the purple snake whose name is 'snake' backwards, the drifting jellyfish with venomous stingers (Water/Poison), and the little blue Poison Pin Pokémon."),
  ("ROCK",1,"type:rock",["Graveler","Omanyte"],"Graveler and Omanyte are the board's Rock-types -- a four-armed boulder that tumbles down mountain slopes (Rock/Ground), and an ancient spiral-shelled sea creature brought back from a Helix Fossil (Rock/Water)."),
  ("CLOWN",3,"job:clown",["Mr. Mime"],"Mr. Mime looks like a circus clown, with its rosy cheeks, big white gloves and tufts of blue hair -- and it performs like a mime artist, making invisible walls out of thin air."),
], exclude=["Jynx","Hypno","Drowzee","Onix","Hitmonchan","Voltorb","Electrode","Rhyhorn","Gyarados","Dragonite","Charizard","Rapidash","Diglett","Dugtrio","Sandshrew","Eevee","Farfetch'd","Psyduck","Golduck"],
  hints={"Charmander":("LIZARD",3,"Charmander is the Lizard Pokémon -- a little orange lizard with a flame on the tip of its tail."),
         "Magmar":("DUCK",2,"Magmar's wide, flat mouth looks just like a duck's bill."),
         "Moltres":("PHOENIX",3,"Moltres is based on the phoenix, the mythical firebird -- its Pokédex says it heals itself by dipping its body in volcanic magma."),
         "Ekans":("SNAKE",3,"Ekans is a snake -- just spell its name backwards!"),
         "Tentacool":("JELLYFISH",3,"Tentacool is the Jellyfish Pokémon -- it drifts in the shallows and stings anything that touches it."),
         "Nidoran♀":("RABBIT",3,"With its big ears and buck teeth, Nidoran♀ looks a lot like a little rabbit -- one with poisonous spines."),
         "Graveler":("ROLLING",3,"Graveler gets around by rolling down mountain slopes, crushing anything in its path."),
         "Omanyte":("FOSSIL",3,"Omanyte is brought back to life from the Helix Fossil found in Mt. Moon."),
         "Mr. Mime":("GLOVES",2,"Mr. Mime has big white hands that look just like a performer's gloves.")})
board("2027-01-25","mixed","Easy",[
  ("ICE",1,"type:ice",["Cetoddle","Swinub","Bergmite"],"Cetoddle, Swinub and Bergmite are the board's Ice-types -- Paldea's little walking whale, a shaggy piglet that roots about in the snow (Ice/Ground), and a chunk of living ice from Kalos."),
  ("STEEL",1,"type:steel",["Beldum","Varoom"],"Beldum and Varoom are the board's Steel-types -- a floating iron claw that moves by magnetism (Steel/Psychic), and a living car engine from Paldea (Steel/Poison)."),
  ("DARK",1,"type:dark",["Houndour","Zorua","Sandile"],"Houndour, Zorua and Sandile are the board's Dark-types -- the fire-breathing hound that hunts in packs (Dark/Fire), the trickster fox that disguises itself as others, and the desert crocodile that hides in the sand (Ground/Dark)."),
  ("WHALE",3,"arch:whale",["Wailmer","Cetoddle"],"Both are whales: Wailmer is the Ball Whale Pokémon, which bounces about on beaches after filling up with seawater, and Cetoddle is the Terra Whale Pokémon, which left the sea behind to live on land."),
], exclude=["Wailord","Cetitan","Kyogre","Palafin","Finizen","Lapras","Mantine","Mantyke","Relicanth","Dewgong","Seel","Sharpedo","Ditto","Mew","Magnemite","Rotom","Articuno","Gengar","Haunter","Gastly","Golurk","Golett","Claydol","Baltoy","Registeel","Umbreon","Porygon","Fennekin","Braixen","Delphox","Vulpix","Ninetales","Thievul","Eevee","Marill","Azumarill","Jigglypuff","Wigglytuff","Voltorb","Electrode","Whimsicott","Cottonee","Reuniclus","Duosion","Solosis","Togekiss","Togetic","Togepi","Iron Treads","Iron Bundle","Iron Hands","Iron Jugulis","Iron Moth","Iron Thorns","Iron Valiant","Iron Leaves","Iron Boulder","Iron Crown","Oranguru","Primeape","Mankey","Trapinch","Hippopotas","Hippowdon","Cacnea","Maractus","Sandshrew","Sandslash","Sandygast","Silicobra","Flygon","Vibrava","Lechonk","Oinkologne","Spoink","Grumpig","Tepig","Pignite","Emboar"],
  hints={"Cetoddle":("TERRA",4,"Cetoddle is the Terra Whale Pokémon, and 'terra' means land: the Pokédex says its kind left the ocean long ago to live on land -- it now walks about on Paldea's snowy Glaseado Mountain."),
         "Swinub":("PIG",2,"Swinub is the Pig Pokémon -- it sniffs out food with its snout pressed to the ground."),
         "Bergmite":("GLACIER",3,"Bergmite are found in cold mountains, and they evolve into Avalugg, which looks like a walking slab of glacier."),
         "Beldum":("MAGNETISM",3,"The Pokédex says Beldum has magnetism instead of blood -- it uses it to float and to talk to others of its kind."),
         "Varoom":("ENGINE",2,"Varoom looks like a car engine, and its name sounds like one revving up."),
         "Houndour":("PACK",3,"Houndour hunt as a pack, barking to one another to corner their prey."),
         "Zorua":("FOX",3,"Zorua is the Tricky Fox Pokémon -- it uses illusions to take on other shapes."),
         "Sandile":("DESERT",3,"Sandile is the Desert Croc Pokémon -- it lies buried in the sand with only its eyes and nose showing."),
         "Wailmer":("BALL",2,"Wailmer is as round as a beach ball, and it bounces on the shore like one too.")})

# ===== 01-26 Tue : MEDIUM (nightly 2026-12-29) =====
board("2027-01-26","gen1","Medium",[
  ("FLYING",1,"type:flying",["Charizard","Pidgeot","Zubat"],"Charizard, Pidgeot and Zubat are the board's Flying-types -- the winged final form of Charmander (Fire/Flying), the swift bird with the long, flowing crest (Normal/Flying), and the eyeless bat of every Kanto cave (Poison/Flying)."),
  ("PINK",1,"colour:pink",["Slowpoke","Exeggcute"],"Both are pink all over: Slowpoke, the dozy riverside daydreamer, and Exeggcute, a huddle of six pink seeds that everyone mistakes for eggs."),
  ("SURGE",3,"trainer:surge",["Voltorb","Pikachu"],"Lt. Surge, the 'Lightning American' who runs the Vermilion City Gym, sends out Voltorb and Pikachu before his ace Raichu in Pokémon Red and Blue."),
  ("SICKLES",2,"sprite:sickles",["Kabutops"],"Look at the ends of Kabutops's arms: instead of hands it has two big, curved blades, just like a pair of sickles. The Pokédex says it used them to slice up its prey."),
  ("BELT",2,"sprite:belt",["Machamp"],"Machamp wears a gold championship-style belt around its waist, like a prize-winning wrestler."),
], exclude=["Omastar","Omanyte","Raichu","Electabuzz","Magnemite","Magneton","Electrode","Jolteon","Zapdos","Machop","Machoke","Hitmonchan","Hitmonlee","Poliwrath","Scyther","Pinsir","Krabby","Kingler","Sandslash","Paras","Parasect","Kabuto","Dewgong","Porygon","Mew","Mewtwo","Ivysaur","Venusaur","Mr. Mime","Jynx","Hypno","Drowzee","Kangaskhan","Seaking","Staryu","Nidorina","Nidorino","Eevee","Ditto","Rhydon","Beedrill","Farfetch'd","Dratini","Venomoth"],
  hints={"Charizard":("BLAZE",3,"Charizard's fire is said to burn so hot that it can melt boulders."),
         "Pidgeot":("BIRD",3,"Pidgeot is the Bird Pokémon -- a big bird of prey that can fly at twice the speed of sound."),
         "Zubat":("CAVE",3,"Zubat live in dark caves, finding their way with ultrasonic cries because they have no eyes."),
         "Slowpoke":("DOPEY",3,"Slowpoke is the Dopey Pokémon -- it's so slow-witted that it takes five seconds to notice pain."),
         "Exeggcute":("SIX",2,"Exeggcute is a group of six -- count the little faces in the cluster."),
         "Voltorb":("BALL",2,"Voltorb looks just like a Poké Ball, which is how it tricks passing trainers."),
         "Pikachu":("CHEEKS",2,"Pikachu stores electricity in the pouches in its round red cheeks."),
         "Kabutops":("FOSSIL",3,"Kabutops evolves from Kabuto, which is brought back to life from the Dome Fossil."),
         "Machamp":("FOUR",2,"Machamp has four muscular arms, and can throw 1,000 punches in just two seconds.")})
board("2027-01-26","mixed","Medium",[
  ("GHOST",1,"type:ghost",["Drifloon","Sandygast"],"Drifloon and Sandygast are the board's Ghost-types -- a balloon said to be formed from wandering spirits (Ghost/Flying), and a haunted sandcastle (Ghost/Ground)."),
  ("GROUND",1,"type:ground",["Sandygast","Mudbray"],"Sandygast and Mudbray are the board's Ground-types -- the haunted sandcastle (Ghost/Ground), and the sturdy little donkey that loves playing in the mud."),
  ("PAINTER",3,"job:painter",["Smeargle","Grafaiai"],"Both make art: Smeargle is the Painter Pokémon and uses its tail as a brush, while Grafaiai paints patterns on trees with its fingers, using its own colourful, poisonous saliva."),
  ("CAKE",3,"food:cake",["Alcremie","Slurpuff"],"Both look good enough to eat: Alcremie is topped with swirls of whipped cream and a sweet decoration, and Slurpuff is a fluffy, frosted treat whose keen nose helps pastry chefs at work."),
  ("MUSHROOM",2,"object:mushroom",["Foongus","Morelull"],"Both look like mushrooms: Foongus is a toadstool with a Poké Ball pattern on its cap that lures people in, and Morelull is a cluster of little glowing mushrooms from Alola's forests."),
], exclude=["Crustle","Paras","Parasect","Breloom","Shroomish","Shiinotic","Amoonguss","Toedscool","Toedscruel","Vileplume","Brute Bonnet","Hatenna","Exeggutor","Voltorb","Electrode","Woobat","Swoobat","Sylveon","Floette","Florges","Enamorus","Smoochum","Gardevoir","Ralts","Kirlia","Spritzee","Aromatisse","Pikachu","Raichu","Lickitung","Tsareena","Togepi","Hatterene","Applin","Flapple","Appletun","Dipplin","Hydrapple","Vanillite","Vanillish","Vanilluxe","Swirlix","Milcery","Dachsbun","Fidough","Cherubi","Cherrim","Bounsweet","Steenee","Munchlax","Miltank","Toxtricity","Meloetta","Delibird","Audino","Blissey","Chansey","Happiny","Corphish","Espeon","Zoroark","Zorua","Darkrai","Ditto","Mr. Mime","Mr. Rime","Mime Jr.","Obstagoon","Zigzagoon","Wigglytuff","Ledyba","Ledian","Sudowoodo","Onix","Castform","Absol","Gothitelle","Cresselia","Cosmog","Cosmoem"],
  hints={"Drifloon":("STRINGS",2,"Drifloon is the Balloon Pokémon -- the Pokédex warns that children who hold on to its strings may be carried away."),
         "Sandygast":("BEACH",3,"Sandygast is a sandcastle you'll find on the beach, complete with a little toy shovel stuck on top."),
         "Mudbray":("DONKEY",3,"Mudbray is the Donkey Pokémon -- it can carry loads up to 50 times its own weight."),
         "Smeargle":("SKETCH",4,"Sketch is Smeargle's signature move, which lets it copy another Pokémon's move for good."),
         "Grafaiai":("LEMUR",3,"Grafaiai is based on the aye-aye, a wide-eyed lemur with very long fingers."),
         "Alcremie":("SWEETS",3,"Alcremie is the Cream Pokémon -- it evolves from Milcery when it's given a Sweet to wear, such as a strawberry, and its cream gets richer the happier it feels."),
         "Slurpuff":("SNIFF",3,"Slurpuff's sense of smell is said to be 100 million times better than a human's."),
         "Foongus":("DISGUISE",3,"Foongus's cap is a dead ringer for a Poké Ball -- it uses it to lure people close, then puffs out poisonous spores."),
         "Morelull":("GLOW",3,"Morelull scatters flickering, glowing spores at night that make anyone who sees them sleepy.")})

# ===== 01-27 Wed : CHALLENGING (nightly 2026-12-30) =====
board("2027-01-27","gen1","Challenging",[
  ("WATER",1,"type:water",["Seadra","Staryu","Shellder"],"Seadra, Staryu and Shellder are the board's Water-types -- the spiny seahorse, the starfish with a glowing red core, and the clam that's always sticking its tongue out."),
  ("RODEO",3,"theme:rodeo",["Tauros","Rapidash"],"A rodeo is all about bulls and horses: Tauros is the Wild Bull Pokémon, always itching to charge, and Rapidash is the fiery horse that gallops at around 150 miles per hour."),
  ("DRILL-PECK",4,"move:drill-peck",["Spearow","Doduo"],"Spearow and Doduo both learn Drill Peck as they level up in Pokémon Red and Blue -- a strong Flying-type move in which the bird spins its beak like a drill."),
  ("EGG",2,"object:egg",["Chansey"],"Look at Chansey's tummy: it carries a single white egg in its pouch. The Pokédex says the eggs it lays are delicious and packed with nutrition, and it shares them with injured Pokémon."),
  ("DREAMS",3,"lore:dreams",["Drowzee"],"Drowzee puts people to sleep and then eats their dreams -- the Pokédex says it can tell what you're dreaming about by wiggling its nose. It's based on the baku, the dream-eating tapir of Japanese folklore."),
], exclude=["Fearow","Dodrio","Zapdos","Articuno","Moltres","Farfetch'd","Pidgey","Pidgeotto","Pidgeot","Exeggcute","Exeggutor","Kangaskhan","Hypno","Gengar","Haunter","Gastly","Jynx","Mew","Mewtwo","Ponyta","Rhyhorn","Rhydon","Clefairy","Clefable","Jigglypuff","Wigglytuff","Snorlax","Ditto","Aerodactyl","Dratini","Dragonair","Eevee","Beedrill","Nidoqueen","Nidoking","Voltorb","Electrode","Arcanine","Lickitung"],
  hints={"Seadra":("SPINES",2,"Seadra bristles with sharp spines -- the Pokédex warns that touching its fins can leave you numb."),
         "Staryu":("CORE",2,"Staryu has a red core in its middle, which the Pokédex says flashes at night."),
         "Shellder":("CLAM",3,"Shellder is the Bivalve Pokémon -- a clam that clamps its two hard halves shut to protect itself."),
         "Tauros":("TAILS",2,"Tauros has three tails, and whips itself with them to get fired up before it charges."),
         "Rapidash":("GALLOP",3,"Rapidash loves to run, and its fiery mane streams out behind it as it gallops."),
         "Spearow":("LOUD",3,"Spearow has a very loud cry -- the Pokédex says it can be heard over half a mile away."),
         "Doduo":("TWIN",2,"Doduo is the Twin Bird Pokémon -- it has two heads on one round body."),
         "Chansey":("NURSE",3,"Chansey helps Nurse Joy look after patients at Pokémon Centers in the anime."),
         "Drowzee":("TRUNK",2,"Drowzee has a short, bendy trunk like a tapir's.")})
board("2027-01-27","mixed","Challenging",[
  ("DRAGON",1,"type:dragon",["Duraludon","Dialga","Salamence"],"Duraludon, Dialga and Salamence are the board's Dragon-types -- the walking metal skyscraper (Steel/Dragon), the legendary cover star of Pokémon Diamond (Steel/Dragon), and the red-winged final form of Bagon (Dragon/Flying)."),
  ("RAIHAN",3,"trainer:raihan",["Duraludon","Torkoal","Sandaconda"],"Raihan is the selfie-loving Gym Leader of Hammerlocke in Pokémon Sword and Shield. Duraludon is his ace, Sandaconda whips up sandstorms in his Gym battle, and Torkoal brings the sunshine in the Champion Cup."),
  ("TURTLE",3,"arch:turtle",["Torkoal","Torterra"],"Both are giant turtles or tortoises: Torkoal burns coal inside its shell and puffs out smoke, while Torterra carries a whole tree on its back."),
  ("TIME",4,"lore:time",["Dialga","Celebi"],"Both are masters of time: Sinnoh legend says time began to flow when Dialga was born, and Celebi is the Time Travel Pokémon, which wanders between the past and the future."),
  ("HEART",2,"shape:heart",["Luvdisc","Alomomola"],"Both pink fish are shaped like a heart: Luvdisc is a simple love-heart with a face, and Alomomola is a bigger, curvier one with long fins."),
], exclude=["Turtonator","Drednaw","Chewtle","Squirtle","Wartortle","Blastoise","Shuckle","Tirtouga","Carracosta","Turtwig","Grotle","Terapagos","Flygon","Goodra","Gigalith","Vibrava","Trapinch","Ninetales","Vulpix","Pelipper","Xatu","Natu","Espeon","Arceus","Unown","Hoopa","Woobat","Swoobat","Enamorus","Sylveon","Gardevoir","Smoochum","Jynx","Florges","Floette","Flabébé","Pikachu","Wobbuffet","Wynaut","Cherubi","Cherrim","Audino","Spritzee","Aromatisse","Togekiss","Togetic","Togepi","Ampharos","Xerneas","Yveltal","Solgaleo","Lunala","Gyarados","Charizard","Charmeleon","Aerodactyl","Bagon","Silicobra","Dusknoir","Dusclops","Porygon","Porygon2","Porygon-Z","Iron Treads","Iron Bundle","Iron Hands","Iron Jugulis","Iron Moth","Iron Thorns","Iron Valiant","Iron Leaves","Iron Boulder","Iron Crown","Great Tusk","Scream Tail","Brute Bonnet","Flutter Mane","Slither Wing","Sandy Shocks","Roaring Moon","Walking Wake","Gouging Fire","Raging Bolt","Koraidon","Miraidon","Eldegoss","Lickitung","Comfey","Mew","Illumise","Volbeat","Revavroom","Varoom","Burmy","Weezing","Koffing","Blissey","Chansey","Happiny","Dudunsparce","Dunsparce","Stakataka","Bruxish","Volcanion","Magmortar","Mantine","Emolga"],
  hints={"Duraludon":("SKYSCRAPER",3,"Duraludon looks like a metal tower block, and its Gigantamax form is an enormous skyscraper."),
         "Dialga":("MASCOT",3,"Dialga is the mascot on the cover of Pokémon Diamond, and has a big diamond set in its chest."),
         "Salamence":("WINGS",3,"The Pokédex says Salamence longed to fly for so long as a Bagon that its body changed and it finally sprouted wings."),
         "Torkoal":("SMOKE",3,"Torkoal burns coal inside its body and blows smoke out of its nostrils."),
         "Sandaconda":("SNAKE",3,"Sandaconda is the Sand Snake Pokémon -- it coils up its body and blasts sand out of its nose."),
         "Torterra":("TREE",2,"Torterra has a tree growing on its back, and small Pokémon sometimes make their nests there."),
         "Celebi":("FOREST",3,"Celebi is a guardian of the forest -- plants flourish wherever it has been."),
         "Luvdisc":("COUPLES",3,"Luvdisc is the Rendezvous Pokémon -- it's said that couples who find one are blessed with everlasting love."),
         "Alomomola":("CARING",4,"Alomomola is the Caring Pokémon -- it hugs injured Pokémon in its fins and heals them with its special slime.")})

# ===== 2027-01-28 Thu : HARD (nightly 2026-12-31) =====
board("2027-01-28","gen1","Hard",[
  ("SPOTS",2,"sprite:spots",["Vileplume","Venusaur"],"Look at the flowers they carry: Vileplume's enormous red petals and Venusaur's big pink ones are both dotted with pale spots."),
  ("COVER",3,"games:cover",["Venusaur","Blastoise"],"Both were cover stars of the very first games: Venusaur fronted Pokémon Green in Japan (and later LeafGreen), while Blastoise was on the front of Pokémon Blue."),
  ("STING",3,"trait:sting",["Beedrill","Tentacruel"],"Don't touch! Beedrill has poisonous stingers on its forelegs and tail, and Tentacruel is a jellyfish that traps its prey in a net of 80 stinging tentacles."),
  ("CERULEAN-CAVE",4,"place:cerulean-cave",["Mewtwo","Ditto","Wigglytuff"],"All three live in Cerulean Cave, the dungeon that only opens once you've become Champion in Red and Blue. Wild Ditto and Wigglytuff roam its floors, and Mewtwo waits at the very bottom."),
  ("GENDERLESS",5,"gender:genderless",["Mewtwo","Ditto","Mew"],"None of these three has a gender in the games. Mew and Mewtwo can't breed at all, while Ditto famously makes up for it by pairing with almost anything."),
], exclude=sorted((set([n for n in GEN1 if FACTS[n]["gender"]=="genderless" or "water" in FACTS[n]["types"]])|
   {"Golbat","Zubat","Hypno","Drowzee","Dodrio","Doduo","Venomoth","Venonat","Arbok","Ekans","Sandslash","Sandshrew","Kadabra","Alakazam","Abra","Parasect","Paras","Raichu","Pikachu","Rhydon","Rhyhorn","Marowak","Cubone",
    "Chansey","Gloom","Oddish","Weepinbell","Bellsprout","Victreebel","Lickitung","Graveler","Geodude","Golem","Machoke","Primeape","Jigglypuff","Clefairy","Clefable",
    "Charizard","Charmeleon","Charmander","Ivysaur","Bulbasaur","Eevee","Nidoran♀","Nidoran♂","Nidorina","Nidorino","Nidoqueen","Nidoking","Weedle","Kakuna","Caterpie","Butterfree","Exeggutor","Jynx"})
   -{"Mewtwo","Ditto","Mew","Blastoise","Tentacruel","Wigglytuff"}),
  hints={"Vileplume":("PARASOL",3,"Vileplume's petals are the largest in the world, sitting on its head like a parasol and shaking out clouds of toxic pollen."),
         "Venusaur":("GRASS",1,"Venusaur is a Grass-type (Grass/Poison), and the final form of the very first Pokémon in the Pokédex."),
         "Blastoise":("TURTLE",3,"Blastoise is a giant turtle with a pair of water cannons sticking out of its shell."),
         "Beedrill":("BUG",1,"Beedrill is a Bug-type (Bug/Poison) that attacks in angry swarms."),
         "Tentacruel":("JELLYFISH",3,"Tentacruel is a huge jellyfish. The red gems on its head glow before it blasts out sound waves."),
         "Mewtwo":("CLONE",3,"Mewtwo was created by scientists tinkering with the genes of a legendary Pokémon."),
         "Ditto":("BLOB",2,"Ditto is a shapeless pink-purple blob with a tiny, simple smiley face."),
         "Wigglytuff":("BUNNY",3,"Wigglytuff is a pink balloon bunny with long ears and incredibly soft fur."),
         "Mew":("DNA",4,"Mew is said to carry the DNA of every single Pokémon, which is why it can learn every TM in the original games.")})
board("2027-01-28","mixed","Hard",[
  ("PENGUIN",3,"arch:penguin",["Empoleon","Eiscue"],"Two penguins: Empoleon is a regal emperor penguin whose beak forms a trident-shaped crown, and Eiscue is a penguin that keeps its head cool inside a big block of ice."),
  ("SPORTS",3,"job:sports",["Passimian","Crabrawler"],"Passimian troops play like a rugby team, passing berries around as if they were balls, and Crabrawler is the Boxing Pokémon, guarding its face with its pincers while it waits to throw a punch."),
  ("HISUI",4,"region:hisui",["Ursaluna","Kleavor","Overqwil"],"All three are new evolutions from Hisui, the ancient version of Sinnoh in Legends: Arceus. Ursaluna evolves from Ursaring, Kleavor from Scyther and Overqwil from Hisuian Qwilfish."),
  ("GUTS",5,"ability:guts",["Ursaluna","Swellow","Heracross"],"All three can have the Guts Ability, which boosts their Attack by 50% whenever they're burned, poisoned or suffering another status problem."),
], exclude=sorted((set([n for n,r in FACTS.items() if "Guts" in r["abilities"] or "fighting" in r["types"] or "penguin" in r["arch"] or r["legendary"] or r["mythical"]])|
   {"Piplup","Prinplup","Iron Bundle","Delibird","Quaxly","Quaxwell","Cramorant","Wingull","Pelipper","Swanna","Ducklett",
    "Growlithe","Arcanine","Voltorb","Electrode","Typhlosion","Quilava","Cyndaquil","Qwilfish","Sneasel","Weavile","Samurott","Dewott","Oshawott","Lilligant","Petilil","Zorua","Zoroark","Braviary","Rufflet","Goomy","Sliggoo","Goodra",
    "Bergmite","Avalugg","Dartrix","Rowlet","Decidueye","Basculin","Basculegion","Sneasler","Wyrdeer","Stantler","Scyther","Scizor","Ursaring","Teddiursa",
    "Cinderace","Raboot","Scorbunny","Oranguru","Rapidash","Ponyta","Zebstrika","Cyclizar","Incineroar","Electivire","Arrokuda","Barraskewda","Kingler","Krabby","Zeraora"})
   -{"Empoleon","Eiscue","Passimian","Crabrawler","Ursaluna","Kleavor","Overqwil","Swellow","Heracross"}),
  hints={"Empoleon":("STEEL",1,"Empoleon is a Steel-type (Water/Steel), and the final form of the Sinnoh starter Piplup."),
         "Eiscue":("CUBE",2,"Eiscue's head is hidden inside a big cube of ice with a face on it."),
         "Passimian":("LEMUR",3,"Passimian is a lemur that lives in a troop of 20 or so, all following one boss."),
         "Crabrawler":("PINCERS",2,"Crabrawler has big, round pincers held up in front of its face like fists."),
         "Ursaluna":("BEAR",3,"Ursaluna is a huge bear with a full-moon mark on its forehead, which finds buried items with its nose."),
         "Kleavor":("AXES",2,"Kleavor has heavy stone axes for arms, chipped into shape through years of battles."),
         "Overqwil":("SPINY",2,"Overqwil is a dark, spiny pufferfish covered in long poisonous spikes."),
         "Swellow":("BIRD",3,"Swellow is a sleek blue bird based on a swallow, which circles high up and then dives at its prey."),
         "Heracross":("BEETLE",3,"Heracross is a rhinoceros beetle that can fling away things 100 times its own weight with its horn.")})

# ===== 2027-01-29 Fri : HARD (nightly 2027-01-01) =====
board("2027-01-29","gen1","Hard",[
  ("MIGRAINE",4,"lore:headache",["Psyduck","Kadabra"],"Psyduck suffers from constant headaches, and unleashes strange psychic powers when they get really bad. Kadabra hands them out instead: the Pokédex says it gives off special alpha waves that make anyone standing nearby get a headache."),
  ("TRADE",5,"evo:trade",["Kadabra","Gengar","Golem"],"You need a friend for these. Kadabra only evolves (into Alakazam) when it's traded, and the usual way to get a Gengar or a Golem is to trade a Haunter or a Graveler."),
  ("LORELEI",3,"trainer:lorelei",["Lapras","Slowbro"],"Lorelei is the glasses-wearing Ice specialist who is first up in the Elite Four in Red and Blue. Lapras is her strongest Pokémon, and Slowbro is the surprise non-Ice member of her team."),
  ("THREE",2,"sprite:three",["Dodrio","Dugtrio","Exeggutor"],"Count the heads: Dodrio has three on long necks, Dugtrio is three moles popping out of the ground together, and Exeggutor is a walking palm tree with three grinning faces."),
], exclude=["Jynx","Dewgong","Cloyster","Seel","Shellder","Articuno","Slowpoke",
    "Alakazam","Abra","Machamp","Machoke","Machop","Graveler","Geodude","Haunter","Gastly","Onix","Scyther","Seadra","Porygon","Poliwhirl","Poliwag","Electabuzz","Magmar","Rhydon",
    "Farfetch'd","Mr. Mime","Lickitung","Golduck","Hypno","Drowzee","Mewtwo",
    "Magneton","Exeggcute","Diglett","Doduo","Zapdos","Moltres","Weezing"],
  hints={"Psyduck":("CONFUSED",3,"Psyduck always looks baffled, clutching its head with both hands."),
         "Kadabra":("SPOON",2,"Kadabra holds a silver spoon, which it uses to strengthen its psychic powers."),
         "Gengar":("GHOST",1,"Gengar is a Ghost-type (Ghost/Poison) that hides in the shadows with a wide grin."),
         "Golem":("BOULDER",2,"Golem's body is a huge round boulder, with a head and limbs sticking out."),
         "Lapras":("FERRY",3,"Lapras loves carrying people across the sea on its back, like a gentle ferry."),
         "Slowbro":("SHELL",2,"Slowbro has a spiral shell with a face clamped onto the end of its tail."),
         "Dodrio":("BIRD",3,"Dodrio is a big running bird that can barely fly but sprints at up to 40 mph."),
         "Dugtrio":("BURROW",3,"Dugtrio is a team of moles that can dig more than 60 miles underground."),
         "Exeggutor":("PALM",2,"Exeggutor looks like a palm tree with legs, and it's known as the Walking Jungle.")})
board("2027-01-29","mixed","Hard",[
  ("SPEED",5,"stat:speed",["Ninjask","Deoxys"],"Two of the fastest Pokémon ever: Ninjask has a base Speed of 160 and moves so quickly it can seem invisible, while Deoxys has 150 -- or a blistering 180 in its Speed Forme."),
  ("SPACE",3,"theme:space",["Deoxys","Beheeyem","Palkia"],"Deoxys is a space virus that fell to Earth on a meteorite, Beheeyem is modelled on the big-headed aliens of UFO stories, and Palkia is the legendary Pokémon said to rule over space itself."),
  ("KNIGHT",3,"job:knight",["Escavalier","Sirfetch'd"],"Both are armed like medieval knights. Escavalier wears a suit of armour and carries two lances, while the noble Sirfetch'd fights with a leek for a lance and a thick leaf for a shield."),
  ("PEARL",4,"lore:pearl",["Palkia","Grumpig"],"Palkia is the cover star of Pokémon Pearl and has a big round pearl set in each shoulder, while Grumpig uses the black pearls on its body to boost its psychic powers."),
  ("CLOUD",2,"object:cloud",["Altaria","Castform"],"Altaria's fluffy white wings look just like cotton-wool clouds, and little grey Castform has a wispy cloud for a body, changing its shape with the weather."),
], exclude=sorted((set([n for n,r in FACTS.items() if r["base"]["speed"]>=115 or r["legendary"] or r["mythical"]])|
   {"Ceruledge","Armarouge","Charcadet","Aegislash","Doublade","Honedge","Gallade","Bisharp","Pawniard","Kingambit","Falinks","Golurk","Golett","Samurott","Dewott","Karrablast","Shelmet","Farfetch'd",
    "Nihilego","Buzzwole","Pheromosa","Xurkitree","Celesteela","Kartana","Guzzlord","Poipole","Naganadel","Stakataka","Blacephalon",
    "Golduck","Persian","Espeon","Unown","Elgyem","Starmie","Staryu","Clefairy","Clefable","Cleffa","Orbeetle","Dottler","Lunatone","Solrock","Minior","Claydol","Baltoy","Sigilyph","Porygon-Z","Kricketune","Metagross","Metang","Beldum","Reuniclus","Duosion","Solosis","Inkay","Malamar",
    "Shellder","Cloyster","Clamperl","Gorebyss","Huntail","Spoink","Milotic","Primarina","Dragonair","Dratini",
    "Swablu","Drifblim","Drifloon","Whimsicott","Cottonee","Pelipper","Wingull","Kilowattrel","Wattrel","Koffing","Weezing","Gastly","Haunter","Mareep","Flaaffy","Wooloo","Dubwool","Jumpluff","Skiploom","Hoppip","Eldegoss","Gossifleur","Vanillite","Vanillish","Vanilluxe","Togekiss","Torkoal","Coalossal","Noivern","Gyarados","Goodra","Aurorus","Amaura","Dragonite","Cinccino","Frosmoth","Snom","Slurpuff","Swirlix","Swanna","Yanma","Nincada","Shedinja"})
   -{"Ninjask","Deoxys","Beheeyem","Escavalier","Sirfetch'd","Palkia","Grumpig","Altaria","Castform"}),
  hints={"Ninjask":("CICADA",3,"Ninjask is a cicada, and its cry is so loud and constant that listening to it gives people headaches."),
         "Deoxys":("DNA",3,"Deoxys is named after deoxyribonucleic acid, better known as DNA, and its arms even twist like a double helix."),
         "Beheeyem":("BUTTONS",2,"Beheeyem has three coloured lights on the end of each arm, like the buttons on a control panel."),
         "Escavalier":("STEEL",1,"Escavalier is a Steel-type (Bug/Steel) wearing the shell it took from a Shelmet."),
         "Sirfetch'd":("LEEK",2,"Sirfetch'd carries an enormous leek, and retires from battle when it finally withers."),
         "Palkia":("SINNOH",3,"Palkia is one of the legendary dragons of the Sinnoh region, alongside Dialga and Giratina."),
         "Grumpig":("DANCER",3,"Grumpig is a dancing pig that uses odd steps to put its foes under its control."),
         "Altaria":("HUMMING",4,"Altaria is the Humming Pokémon, which sings in a beautiful soprano voice as it flies."),
         "Castform":("WEATHER",3,"Castform is the Weather Pokémon: its Forecast Ability changes its form and type in sun, rain and snow.")})

# ===== 2027-01-30 to 2027-02-27: assembled from clue_bank.py on 2027-01-01 =====
board('2027-01-30','gen1','Brutal',[
  ('BUG',1,'type:bug',['Pinsir', 'Paras', 'Venonat'],
   'Pinsir, Paras and Venonat are all Bug-types – Paras is part Grass too.'),
  ('SHELL',2,'sprite:shell',['Omastar', 'Wartortle'],
   "Look for the hard shell. Omastar's shell grew so heavy it could hardly hunt, while Wartortle hides in its turtle shell."),
  ('LANCE',4,'trainer:lance',['Dragonite', 'Aerodactyl'],
   "Dragonite and Aerodactyl are both on the team of Lance, the dragon master of Kanto's Elite Four."),
  ('METRONOME',4,'move:metronome',['Clefairy', 'Snorlax'],
   'Clefairy and Snorlax can both learn Metronome by levelling up – the user waggles a finger and almost any move in the game could come out.'),
  ('HEAVYWEIGHT',5,'stat:weight',['Dragonite', 'Snorlax'],
   'These are the two heaviest Pokémon on the board: Snorlax (460 kg) and Dragonite (210 kg).'),
], hints={'Dragonite':('RESCUER', 3, 'Dragonite is a kind-hearted Pokémon said to guide foundering ships and drowning people safely to land.'),
  'Clefairy':('MOONLIGHT', 3, 'Clefairy are said to gather and dance in the moonlight on nights with a full moon.'),
  'Snorlax':('SLEEPY', 3, 'Snorlax spends its days eating and sleeping.'),
  'Pinsir':('HORNS', 2, 'Pinsir grips its foes between the two huge spiked horns on its head.'),
  'Paras':('MUSHROOMS', 2, 'Paras has two red mushrooms growing on its back.'),
  'Omastar':('SPIRAL', 2, "Omastar's heavy spiral shell is what eventually made it go extinct."),
  'Wartortle':('EARS', 2, 'Wartortle has big furry ears and a fluffy white tail.'),
  'Aerodactyl':('AMBER', 3, 'Aerodactyl was revived from ancient DNA preserved in a piece of old amber.'),
  'Venonat':('EYES', 2, 'Venonat has huge red compound eyes that work like radar.')},
  neutrals=['Charmeleon', 'Flareon', 'Geodude', 'Grimer', 'Haunter', 'Hitmonchan', 'Jynx', 'Kadabra', 'Lickitung', 'Magneton', 'Mewtwo', 'Raticate', 'Rhydon', 'Slowpoke', 'Venusaur', 'Weezing'])
board('2027-01-30','mixed','Brutal',[
  ('HOENN',3,'region:hoenn',['Mawile', 'Cacturne', 'Sharpedo', 'Volbeat'],
   'Mawile, Cacturne, Sharpedo and Volbeat all come from the Hoenn region, first seen in Pokémon Ruby and Sapphire.'),
  ('DESERT',3,'place:desert',['Cacturne', 'Hippowdon'],
   'At home in the hot, dry desert. Cacturne hunts lost travellers after dark, while Hippowdon blows sand from the holes in its body.'),
  ('OPAL',4,'trainer:opal',['Mawile', 'Togekiss'],
   "Mawile and Togekiss are both on the team of Opal, Galar's 88-year-old Fairy-type gym leader."),
  ('GUILLOTINE',4,'move:guillotine',['Vikavolt', 'Axew'],
   'Vikavolt and Axew can both learn Guillotine by levelling up – a pincer attack that knocks out its target in one hit, if it lands.'),
  ('SPEED-BOOST',5,'ability:speed-boost',['Sharpedo', 'Venipede'],
   'Sharpedo and Venipede can both have the Ability Speed Boost, which makes them faster every turn.'),
], hints={'Mawile':('DECEIVER', 3, 'Mawile is the Deceiver Pokémon -- it lures foes with its cute face, then chomps with its huge jaws.'),
  'Cacturne':('NEEDLES', 2, 'Cacturne is a walking cactus covered in sharp needles.'),
  'Sharpedo':('BULLY', 3, "Sharpedo is known as 'the bully of the sea' -- it can tear through iron with its fangs."),
  'Venipede':('FEELERS', 2, 'Venipede senses what is going on around it with the feelers on its head and tail.'),
  'Volbeat':('FIREFLY', 3, 'Volbeat is a firefly whose tail glows to draw shapes in the night sky.'),
  'Vikavolt':('STAG', 3, 'Vikavolt is a stag beetle that fires powerful electric beams from its big jaws.'),
  'Axew':('TUSKS', 2, "Axew's tusks grow back sharper and stronger every time they break."),
  'Togekiss':('BLESSINGS', 3, 'Togekiss shares blessings with people who respect one another.'),
  'Hippowdon':('SAND', 2, 'Hippowdon blasts huge clouds of sand from the vents on its body.')},
  neutrals=['Cetitan', 'Cherrim', 'Cranidos', 'Ditto', 'Lanturn', 'Pheromosa', 'Poliwrath', 'Quaxly', 'Sawsbuck', 'Shieldon', "Sirfetch'd", 'Solosis', 'Torracat', 'Turtonator', 'Wormadam', 'Zamazenta'])
board('2027-01-31','gen1','Evil',[
  ('SERPENT',3,'arch:serpent',['Gyarados', 'Dratini'],
   'Long, legless and straight out of a sea legend. Gyarados is a furious sea monster, while Dratini sheds its skin as it grows.'),
  ('VIRIDIAN',4,'place:viridian',['Metapod', 'Kakuna'],
   'Metapod and Kakuna both live in Viridian Forest, the first maze in Pokémon Red and Blue.'),
  ('THRASH',4,'move:thrash',['Nidoking', 'Gyarados'],
   'Nidoking and Gyarados can both learn Thrash by levelling up – a wild tantrum that leaves the user confused.'),
  ('ROYALTY',4,'name:royalty',['Nidoking', 'Seaking', 'Kingler'],
   "There's a king or a queen hiding in every name: Nidoking, Seaking and Kingler."),
  ('WATER-STONE',5,'evo:water-stone',['Poliwrath', 'Starmie'],
   'You need a Water Stone to get Poliwrath and Starmie.'),
], hints={'Nidoking':('TAIL', 3, "Nidoking's thick, powerful tail can smash and constrict its foes."),
  'Gyarados':('RAMPAGE', 3, 'Gyarados is infamous for its violent temper -- once it goes on a rampage it can burn down whole cities.'),
  'Metapod':('CHRYSALIS', 3, 'Metapod is a butterfly chrysalis -- soft inside its shell while it waits to evolve.'),
  'Poliwrath':('SWIRL', 2, "Poliwrath has its family's tell-tale swirl on its belly -- now on a muscular, swimming-champion body."),
  'Dratini':('SHEDS', 3, 'Dratini constantly grows, so it sheds its skin over and over, hiding behind a waterfall while it does.'),
  'Seaking':('GOLDFISH', 3, 'Seaking looks like a fancy goldfish with a big horn on its head.'),
  'Starmie':('CORE', 2, "Starmie's red core glows in seven colours -- some call it the gem of the sea."),
  'Kingler':('CLAW', 2, "Kingler's one giant claw has 10,000 horsepower of crushing force."),
  'Kakuna':('PUPA', 3, 'Kakuna is a wasp pupa that can barely move while it gets ready to evolve.')},
  neutrals=['Charmeleon', 'Ditto', 'Electabuzz', 'Exeggutor', 'Geodude', 'Gloom', 'Grimer', 'Machoke', 'Magmar', 'Magnemite', 'Mewtwo', 'Victreebel', 'Voltorb', 'Wigglytuff', 'Zapdos', 'Zubat'])
board('2027-01-31','mixed','Evil',[
  ('SINNOH',3,'region:sinnoh',['Vespiquen', 'Bronzong', 'Kricketune', 'Froslass'],
   'Vespiquen, Bronzong, Kricketune and Froslass all come from the Sinnoh region, first seen in Pokémon Diamond and Pearl.'),
  ('SING',4,'move:sing',['Kricketune', 'Minccino', 'Eldegoss'],
   'Kricketune, Minccino and Eldegoss can all learn Sing by levelling up – a lullaby that sends opponents to sleep.'),
  ('POPPY',4,'trainer:poppy',['Tinkaton', 'Bronzong'],
   "Tinkaton and Bronzong are both on the team of Poppy, the tiny Steel-type member of Paldea's Elite Four."),
  ('ROBIN-HOOD',4,'lore:robin',['Decidueye'],
   'Decidueye wears a green leafy hood and fires its feathers like arrows, just like the legendary archer.'),
  ('FEMALE',5,'gender:female',['Vespiquen', 'Tinkaton', 'Froslass', 'Tsareena'],
   'There are no male ones: Vespiquen, Tinkaton, Froslass and Tsareena are always female.'),
], hints={'Vespiquen':('HIVE', 2, "Vespiquen's abdomen is a honeycomb hive where its grubs live."),
  'Tinkaton':('HAMMER', 2, "Tinkaton swings a huge hammer it builds from scrap metal -- and it's fond of smashing Corviknight with it."),
  'Bronzong':('RAIN', 3, 'Bronzong was once worshipped as a bringer of rain, and dug up from ancient tombs.'),
  'Kricketune':('VIOLIN', 2, "Kricketune's arms are shaped like violin bows, and it plays its body to make melodies."),
  'Froslass':('KIMONO', 2, 'Froslass looks like a snow-white woman in a kimono, with an icy hair ornament.'),
  'Minccino':('TIDY', 3, 'Minccino loves cleanliness and uses its tail like a broom to sweep away dust.'),
  'Eldegoss':('SEEDS', 3, "Eldegoss's cotton fluff is full of nutritious seeds that it spreads on the wind."),
  'Tsareena':('LEGS', 2, "Tsareena's long, elegant legs deliver its famous Trop Kick."),
  'Decidueye':('HOOD', 2, 'Decidueye wears a leafy hood over its head.')},
  neutrals=['Capsakid', 'Carracosta', 'Dracozolt', 'Drampa', 'Gastly', 'Hypno', 'Kakuna', 'Lechonk', 'Meowscarada', 'Rayquaza', 'Throh', 'Toxapex', 'Volcanion', 'Whirlipede', 'Zigzagoon', 'Zygarde'])
board('2027-02-01','gen1','Easy',[
  ('BLUE',1,'colour:blue',['Vaporeon', 'Horsea', 'Poliwhirl'],
   'Vaporeon, Horsea and Poliwhirl are all blue.'),
  ('ELECTRIC',1,'type:electric',['Jolteon', 'Raichu', 'Zapdos'],
   'Jolteon, Raichu and Zapdos are all Electric-types – Zapdos is part Flying too.'),
  ('EEVEELUTION',1,'group:eevee',['Jolteon', 'Vaporeon'],
   'Jolteon and Vaporeon are both evolutions of Eevee, each made with a different stone.'),
  ('WIZARD',3,'job:wizard',['Alakazam'],
   "Alakazam's name comes straight from a magic spell."),
  ('BROCK',3,'trainer:brock',['Onix', 'Geodude'],
   "They've both been on Brock's team. Onix is his star partner at Pewter Gym, while Geodude is the first one he sends out."),
], hints={'Jolteon':('NEEDLES', 2, "Jolteon's fur bristles into sharp, needle-like spikes when it's charged up."),
  'Vaporeon':('MELT', 3, "Vaporeon's cells are so like water molecules that it melts into water and becomes invisible."),
  'Onix':('BOULDERS', 2, "Onix's body is a long chain of grey boulders -- it burrows through the ground at 80 km/h."),
  'Horsea':('INK', 3, 'Horsea squirts ink from its snout to escape predators.'),
  'Raichu':('TAIL', 2, "Raichu's long, thin tail ends in a lightning-bolt tip and grounds its electricity."),
  'Poliwhirl':('GLOVES', 2, "Poliwhirl's hands look like a pair of big white gloves."),
  'Alakazam':('SPOONS', 2, 'Alakazam holds a bent spoon in each hand to focus its psychic power.'),
  'Zapdos':('THUNDER', 3, 'Zapdos is the legendary bird of thunder, said to grow stronger when struck by lightning.'),
  'Geodude':('BOULDER', 2, 'Geodude is a round boulder with two strong arms and no legs.')},
  neutrals=['Caterpie', 'Fearow', 'Hitmonlee', 'Kangaskhan', 'Kingler', 'Koffing', 'Magmar', 'Mankey', 'Nidorino', 'Paras', 'Pidgeot', 'Pinsir', 'Psyduck', 'Seaking', 'Tauros', 'Wigglytuff'])
board('2027-02-01','mixed','Easy',[
  ('LEGENDARY',1,'group:legendary',['Okidogi', 'Fezandipiti', 'Tapu Bulu'],
   'Okidogi, Fezandipiti and Tapu Bulu are all Legendary Pokémon.'),
  ('FAIRY',1,'type:fairy',['Fezandipiti', 'Tapu Bulu', 'Granbull'],
   'Fezandipiti, Tapu Bulu and Granbull are all Fairy-types – Fezandipiti is part Poison too.'),
  ('FIGHTING',1,'type:fighting',['Okidogi', 'Infernape', 'Throh'],
   'Okidogi, Infernape and Throh are all Fighting-types – Okidogi is part Poison too.'),
  ('BELL',2,'object:bell',['Chimecho'],
   'Chimecho is a wind chime.'),
  ('SNAKE',3,'arch:snake',['Seviper', 'Snivy'],
   'Seviper sharpens its bladed tail on rocks, while Snivy is the calm little Grass Snake Pokémon.'),
], hints={'Okidogi':('COLLAR', 2, 'Okidogi wears a spiky, glowing toxic chain round its neck like a collar.'),
  'Fezandipiti':('PHEASANT', 3, 'Fezandipiti is a pheasant-like Pokémon with beautiful plumage that charms people with its scent.'),
  'Tapu Bulu':('HORNS', 2, 'Tapu Bulu has huge bull-like horns on its shell.'),
  'Granbull':('JOWLS', 2, 'Granbull has a heavy jaw with big jowls and fangs.'),
  'Infernape':('GYMNAST', 3, 'Infernape fights like a gymnast, tumbling and striking with all four limbs.'),
  'Throh':('JUDO', 3, 'Throh is a judo master that throws foes much bigger than itself.'),
  'Chimecho':('WIND', 3, 'Chimecho rides the wind and rings like a wind chime.'),
  'Seviper':('BLADE', 2, 'Seviper sharpens the blade on the tip of its tail and coats it in poison.'),
  'Snivy':('REGAL', 3, 'Snivy is a proud, regal little grass snake.')},
  neutrals=['Arctozolt', 'Butterfree', 'Ceruledge', 'Deino', 'Dhelmise', 'Dodrio', 'Gible', 'Gumshoos', 'Joltik', 'Jynx', 'Orbeetle', 'Sawsbuck', 'Skuntank', 'Spewpa', 'Swablu', 'Tranquill'])
board('2027-02-02','gen1','Medium',[
  ('STARTER',1,'group:starter',['Bulbasaur', 'Squirtle'],
   'Bulbasaur and Squirtle are first-partner Pokémon: Professor Oak lets you pick one to start your adventure.'),
  ('GRASS',1,'type:grass',['Bulbasaur', 'Tangela', 'Weepinbell'],
   'Bulbasaur, Tangela and Weepinbell are all Grass-types – Bulbasaur is part Poison too.'),
  ('BLADES',2,'sprite:blades',['Scyther', 'Kabutops'],
   'Scyther has blades for arms, while Kabutops slashes prey with its sharp sickles.'),
  ('POKEBALL',2,'object:pokeball',['Electrode', 'Voltorb'],
   'Electrode and Voltorb look just like a Poké Ball – which is why so many people reach for one and get a shock.'),
  ('KICKER',3,'job:kicker',['Hitmonlee'],
   "Hitmonlee's legs stretch like springs so that it can kick opponents from a distance."),
], hints={'Bulbasaur':('SEED', 2, 'Bulbasaur was born with a plant seed on its back.'),
  'Tangela':('BOOTS', 2, "Tangela's body is hidden under a mass of blue vines -- only its eyes and little red boots poke out."),
  'Squirtle':('SUNGLASSES', 3, "In the anime, the Squirtle Squad's leader wears a pair of cool pointed sunglasses."),
  'Hitmonlee':('KICKS', 3, "Hitmonlee's legs stretch out like springs to deliver huge kicks."),
  'Scyther':('NINJA', 3, 'Scyther moves with ninja-like speed -- so fast it seems to blur.'),
  'Kabutops':('FOSSIL', 3, 'Kabutops evolves from Kabuto, which is brought back to life from the Dome Fossil.'),
  'Electrode':('ROUND', 2, "Electrode is a big, round ball that's red on top and white underneath."),
  'Voltorb':('BALL', 2, 'Voltorb looks just like a Poké Ball -- and explodes if touched.'),
  'Weepinbell':('HOOK', 2, 'Weepinbell has a hooked vine on its head that it uses to snag prey.')},
  neutrals=['Aerodactyl', 'Clefable', 'Dugtrio', 'Ekans', 'Electabuzz', 'Golbat', 'Jynx', 'Magmar', 'Marowak', 'Moltres', 'Raichu', 'Raticate', 'Rhyhorn', 'Tentacruel', 'Venomoth', 'Weezing'])
board('2027-02-02','mixed','Medium',[
  ('STEEL',1,'type:steel',['Probopass', 'Bastiodon', 'Pawniard'],
   'Probopass, Bastiodon and Pawniard are all Steel-types – Probopass is part Rock too.'),
  ('ROCK',1,'type:rock',['Probopass', 'Bastiodon', 'Garganacl'],
   'Probopass, Bastiodon and Garganacl are all Rock-types – Probopass is part Steel too.'),
  ('CANNON',2,'sprite:cannon',['Clawitzer', 'Octillery'],
   "Clawitzer's huge claw fires water like a cannonball, while Octillery blasts ink from a mouth shaped like a cannon."),
  ('MUMMY',3,'myth:mummy',['Cofagrigus'],
   "Cofagrigus is a golden Egyptian coffin with a mummy's ghost inside, and it swallows tomb robbers."),
  ('CHEERLEADER',3,'job:cheerleader',['Minun', 'Plusle'],
   'Minun and Plusle wave sparks like pom-poms to cheer on their friends.'),
], hints={'Probopass':('MAGNET', 3, 'Probopass is the Compass Pokémon: its body gives off a powerful magnetic field.'),
  'Bastiodon':('SHIELD', 2, "Bastiodon's face is a big, flat shield that no frontal attack can break."),
  'Pawniard':('CHESS', 3, 'Pawniard is based on a pawn from chess, with blades all over its body.'),
  'Garganacl':('BLOCKS', 2, 'Garganacl is a hulking figure stacked up from chunky blocks of rock salt.'),
  'Cofagrigus':('GOLD', 2, 'Cofagrigus is a golden coffin that swallows grave-robbers whole.'),
  'Clawitzer':('PINCER', 2, 'Clawitzer fires blasts of water from its oversized pincer.'),
  'Minun':('NEGATIVE', 3, 'Minun is marked with blue minus signs -- the negative half of the pair.'),
  'Octillery':('INK', 3, "Octillery squirts ink into its foe's face and then escapes."),
  'Plusle':('POSITIVE', 3, 'Plusle is marked with red plus signs -- the positive half of the pair.')},
  neutrals=['Araquanid', 'Audino', 'Brambleghast', 'Braviary', 'Capsakid', 'Combusken', 'Dragonair', 'Drampa', 'Emboar', 'Guzzlord', 'Kyogre', 'Nidoking', 'Rabsca', 'Snivy', 'Trubbish', 'Victini'])
board('2027-02-03','gen1','Challenging',[
  ('FIRE',1,'type:fire',['Flareon', 'Charmeleon', 'Arcanine'],
   'Flareon, Charmeleon and Arcanine are all Fire-types.'),
  ('SKULL',2,'sprite:skull',['Cubone', 'Marowak'],
   "Cubone and Marowak wear a skull as a helmet. It belonged to Cubone's mother, according to the Pokédex."),
  ('OPERA',3,'job:opera',['Jynx'],
   'Jynx sways and sings like an opera star, in a language nobody understands.'),
  ('MISTY',3,'trainer:misty',['Staryu', 'Goldeen'],
   "They've both been on Misty's team. Staryu helps her defend Cerulean Gym, while Goldeen is one of her first partners in the anime."),
  ('MINIMIZE',4,'move:minimize',['Staryu', 'Muk'],
   'Staryu and Muk can both learn Minimize by levelling up – they shrink themselves to become much harder to hit.'),
], hints={'Staryu':('GEM', 2, 'Staryu has a glowing red gem at its centre -- its core.'),
  'Cubone':('TEARS', 3, 'Cubone is the Lonely Pokémon -- it cries for its mother when the moon is full.'),
  'Flareon':('FLUFFY', 2, 'Flareon has a big fluffy mane and tail, and stores fire in a flame sac inside its body.'),
  'Charmeleon':('CLAWS', 2, "Charmeleon has sharp claws that it slashes foes with -- its Pokédex says it's merciless in battle."),
  'Arcanine':('MANE', 2, 'Arcanine has a big fluffy mane and orange fur with black stripes.'),
  'Muk':('SLUDGE', 2, 'Muk is a heap of toxic sludge -- even its footprints are poisonous.'),
  'Marowak':('CLUB', 2, 'Marowak swings a bone like a club.'),
  'Goldeen':('HORN', 2, 'Goldeen has a single sharp horn on its forehead that it uses to fight.'),
  'Jynx':('LIPS', 2, 'Jynx has big, pouting lips -- and sways as if dancing when it walks.')},
  neutrals=['Dragonite', 'Drowzee', 'Dugtrio', 'Exeggutor', "Farfetch'd", 'Geodude', 'Ivysaur', 'Kangaskhan', 'Magnemite', 'Meowth', 'Paras', 'Rattata', 'Snorlax', 'Tauros', 'Venomoth', 'Victreebel'])
board('2027-02-03','mixed','Challenging',[
  ('ICE',1,'type:ice',['Delibird', 'Glalie', 'Amaura'],
   'Delibird, Glalie and Amaura are all Ice-types – Delibird is part Flying too.'),
  ('SWORD',2,'object:sword',['Ceruledge', 'Aegislash'],
   'Ceruledge has fiery ghost swords for arms, while Aegislash is a sword that carries its own shield.'),
  ('JOHTO',3,'region:johto',['Delibird', 'Aipom', 'Bellossom'],
   'Delibird, Aipom and Bellossom all come from the Johto region, first seen in Pokémon Gold and Silver.'),
  ('SINGER',3,'job:singer',['Primarina', 'Meloetta'],
   "Primarina controls water balloons with its singing voice, while Meloetta's songs can control how people feel."),
], hints={'Delibird':('SACK', 2, 'Delibird carries its food rolled up in a sack-like tail.'),
  'Aipom':('TAILHAND', 2, "Aipom's tail ends in a hand it uses better than its real hands."),
  'Bellossom':('SUNSHINE', 3, "Bellossom's leaves spin when it soaks up plenty of sunlight, and it's said to dance to call the sun."),
  'Primarina':('SIREN', 3, 'Primarina is a sea-lion siren -- its singing controls the water balloons it uses in battle.'),
  'Glalie':('HORNS', 2, "Glalie's icy face has two big horns."),
  'Ceruledge':('BLADES', 2, "Ceruledge's arms end in blades of blue spirit-fire."),
  'Amaura':('FROZEN', 3, 'Amaura was revived from a fossil -- it lived in an ancient, frozen land.'),
  'Aegislash':('SHIELD', 2, 'Aegislash is a sword that carries its own shield -- it switches between the two stances in battle.'),
  'Meloetta':('SONG', 3, 'Meloetta is the Melody Pokémon -- its singing can move hearts and even change its own form.')},
  neutrals=['Buneary', 'Bunnelby', 'Cinderace', 'Cresselia', 'Dracozolt', 'Illumise', 'Lechonk', 'Lokix', 'Luxio', 'Nidorina', 'Overqwil', 'Pecharunt', 'Piplup', 'Pumpkaboo', 'Shuppet', 'Spearow'])
board('2027-02-04','gen1','Hard',[
  ('PETALS',2,'sprite:petals',['Vileplume', 'Venusaur'],
   'Vileplume has the biggest petals of any Pokémon, while Venusaur carries a huge flower on its back.'),
  ('BLAINE',3,'trainer:blaine',['Magmar', 'Rapidash'],
   'Magmar and Rapidash are both on the team of Blaine, the hot-headed quiz master who runs Cinnabar Gym.'),
  ('WASP',3,'arch:wasp',['Beedrill'],
   'Beedrill is a giant wasp with three stingers, and it attacks in swarms.'),
  ('DREAM-EATER',4,'move:dream-eater',['Mr. Mime', 'Hypno', 'Gastly'],
   'Mr. Mime, Hypno and Gastly can all learn Dream Eater by levelling up – a move that feeds on a sleeping target.'),
  ('WATERFALL',4,'lore:dragon-gate',['Magikarp'],
   'An old legend says that a carp that leaps up a waterfall turns into a dragon. Magikarp is the carp.'),
], hints={'Mr. Mime':('GLOVES', 2, "Mr. Mime has big round hands like a mime's gloves."),
  'Hypno':('YELLOW', 2, 'Hypno is a tall yellow Pokémon with a white ruff.'),
  'Beedrill':('STINGERS', 2, 'Beedrill has three huge poison stingers -- one on each forearm and one on its rear.'),
  'Vileplume':('PARASOL', 3, "Vileplume's petals are the largest in the world, sitting on its head like a parasol and shaking out clouds of toxic pollen."),
  'Gastly':('CLOUD', 2, "Gastly's body is a thin cloud of poison gas that can envelop a foe."),
  'Venusaur':('GRASS', 1, 'Venusaur is a Grass-type (Grass/Poison), and the final form of the very first Pokémon in the Pokédex.'),
  'Magmar':('FIREBALL', 2, "Magmar's body is wreathed in flames, like a walking fireball."),
  'Magikarp':('FLOP', 3, 'Magikarp is famously the weakest Pokémon -- all it can do is flop around helplessly.'),
  'Rapidash':('GALLOP', 3, 'Rapidash gallops at up to 150 mph with its mane ablaze.')},
  neutrals=['Chansey', 'Diglett', 'Electrode', 'Golem', 'Grimer', 'Kabutops', 'Krabby', 'Machamp', 'Magneton', 'Nidorina', 'Pidgeotto', 'Poliwag', 'Psyduck', 'Squirtle', 'Staryu', 'Vaporeon'])
board('2027-02-04','mixed','Hard',[
  ('RINGS',2,'sprite:rings',['Umbreon'],
   "Umbreon's glowing yellow rings light up at night."),
  ('FRUIT',3,'food:fruit',['Tropius', 'Bounsweet', 'Applin'],
   'Tropius grows bunches of bananas around its neck, Bounsweet smells so fruity that other Pokémon swallow it whole, and Applin lives inside an apple.'),
  ('SHINOBI',4,'job:ninja',['Accelgor', 'Greninja'],
   'Shinobi is another word for ninja. Accelgor spits poison and vanishes in a blur, while Greninja throws stars made of water.'),
  ('REGENERATOR',5,'ability:regenerator',['Mareanie', 'Mienshao', 'Corsola'],
   'Mareanie, Mienshao and Corsola can all have the Ability Regenerator, which heals a third of their HP whenever they switch out.'),
], hints={'Umbreon':('MOONLIGHT', 3, "Umbreon is the form Eevee takes when it evolves under the moon's light."),
  'Mareanie':('SPIKES', 2, 'Mareanie has poisonous spikes on its head that it stabs into prey.'),
  'Accelgor':('WRAPS', 2, "Accelgor's body is bound in mummy-like wraps to stop it drying out, with a mask like a ninja's."),
  'Mienshao':('WHIPS', 2, "Mienshao's long arm fur works like whips in battle."),
  'Greninja':('SCARF', 2, 'Greninja wraps its long tongue around its neck like a scarf.'),
  'Tropius':('BANANAS', 2, 'Tropius grows bunches of tasty bananas around its neck.'),
  'Bounsweet':('BERRY', 3, 'Bounsweet is a round, sweet-smelling berry that lures in hungry Pokémon.'),
  'Corsola':('WARM', 3, 'Corsola lives in warm, shallow seas, and the branches on its back grow back if they snap off.'),
  'Applin':('WORM', 3, 'Applin is a tiny dragon living inside an apple, and it hardly ever comes out.')},
  neutrals=['Ariados', 'Baltoy', 'Bewear', 'Blitzle', 'Cyndaquil', 'Fezandipiti', 'Krokorok', 'Lickilicky', 'Machoke', 'Mantyke', 'Octillery', 'Raichu', 'Rhyperior', 'Sinistea', 'Ursaluna', 'Uxie'])
board('2027-02-05','gen1','Hard',[
  ('WHISKERS',2,'sprite:whiskers',['Raticate', 'Meowth'],
   'Look for the long whiskers. Raticate uses its to keep its balance, while Meowth has two on each side.'),
  ('BOXER',3,'job:boxer',['Hitmonchan'],
   'Hitmonchan is the Punching Pokémon, and fights like a champion boxer.'),
  ('JELLYFISH',3,'arch:jellyfish',['Tentacool'],
   'Tentacool is almost all water, and drifts through shallow seas.'),
  ('GARY',4,'trainer:gary',['Blastoise', 'Nidoqueen'],
   "Blastoise and Nidoqueen were both on the team of Gary Oak, Ash's rival in the anime."),
  ('CONFUSE-RAY',4,'move:confuse-ray',['Haunter', 'Golbat', 'Vulpix'],
   'Haunter, Golbat and Vulpix can all learn Confuse Ray by levelling up – a spooky light that makes its target stumble about.'),
], hints={'Raticate':('GNAW', 3, "Raticate's front teeth never stop growing, so it has to gnaw on hard things to wear them down."),
  'Hitmonchan':('GLOVES', 2, 'Hitmonchan wears what look like red boxing gloves and punches faster than the eye can follow.'),
  'Blastoise':('CANNONS', 2, 'Blastoise has two water cannons sticking out of its shell, powerful enough to punch through steel.'),
  'Haunter':('SPOOKY', 3, 'Haunter is a ghost that can slip through walls and lurks in the dark.'),
  'Meowth':('COIN', 2, 'Meowth has a gold coin on its forehead and loves anything round and shiny.'),
  'Nidoqueen':('ARMOUR', 2, "Nidoqueen's body is covered in hard, needle-like scales that work like armour."),
  'Golbat':('FANGS', 2, "Golbat's huge mouth is lined with sharp fangs for draining its prey."),
  'Vulpix':('TAILS', 2, 'Vulpix is born with one white tail that splits into six curly red tails as it grows.'),
  'Tentacool':('CRYSTALS', 2, 'Tentacool has two red crystals on its head that soak up sunlight.')},
  neutrals=['Abra', 'Arbok', 'Bulbasaur', 'Dugtrio', 'Electabuzz', 'Flareon', 'Geodude', 'Jynx', 'Koffing', 'Metapod', 'Paras', 'Victreebel', 'Vileplume', 'Voltorb', 'Wigglytuff', 'Zapdos'])
board('2027-02-05','mixed','Hard',[
  ('ANCHOR',2,'object:anchor',['Dhelmise'],
   "Dhelmise is a clump of haunted seaweed that swings a rusty ship's anchor."),
  ('FOX',3,'arch:fox',['Fennekin', 'Nickit'],
   'Fennekin is a fennec fox that snacks on twigs, while Nickit is a sly little fox that steals food.'),
  ('SELF-DESTRUCT',4,'move:self-destruct',['Ferroseed', 'Vanilluxe', 'Baltoy'],
   'Ferroseed, Vanilluxe and Baltoy can all learn Self-Destruct by levelling up – a huge blast that knocks out the user too.'),
  ('INTIMIDATE',5,'ability:intimidate',['Hitmontop', 'Maschiff', 'Krookodile'],
   'Hitmontop, Maschiff and Krookodile can all have the Ability Intimidate, which scares opponents into losing some Attack as they enter battle.'),
], hints={'Hitmontop':('WHIRL', 3, 'Hitmontop spins on the horn on its head like a top, lashing out with kicks as it whirls.'),
  'Ferroseed':('THORNS', 2, 'Ferroseed is covered in sharp iron spikes and fires them at anything that comes near.'),
  'Maschiff':('STOCKY', 2, 'Maschiff is a stocky, wrinkly-faced guard dog that protects its trainer.'),
  'Vanilluxe':('TWINHEADS', 2, 'Vanilluxe looks like a double ice-cream cone with two heads.'),
  'Fennekin':('EARS', 2, 'Fennekin vents heat from its big, fluffy ears.'),
  'Baltoy':('SPIN', 2, 'Baltoy balances and spins on its single foot like a top -- it even sleeps spinning.'),
  'Krookodile':('SUNGLASSES', 2, "The black markings around Krookodile's eyes look like sunglasses."),
  'Dhelmise':('KELP', 2, 'Dhelmise is a clump of green kelp-like seaweed attached to an anchor.'),
  'Nickit':('TAIL', 2, 'Nickit sweeps away its own footprints with its big, bushy tail.')},
  neutrals=['Amaura', 'Blaziken', 'Blitzle', 'Cloyster', 'Corsola', 'Dragalge', 'Hippowdon', 'Kabutops', 'Metapod', 'Prinplup', 'Rellor', 'Shiinotic', 'Spewpa', 'Starly', 'Yanmega', 'Yveltal'])
board('2027-02-06','gen1','Brutal',[
  ('ZODIAC',4,'holiday:zodiac',['Rattata', 'Tauros', 'Ponyta'],
   'Happy Lunar New Year! They all stand for animals in the Chinese zodiac. Rattata is the rat, Tauros is the ox, and Ponyta is the horse.'),
  ('PURPLE',1,'colour:purple',['Nidoking', 'Rattata', 'Gengar'],
   'Nidoking, Rattata and Gengar are all purple.'),
  ('SPOON',2,'object:spoon',['Kadabra'],
   'Kadabra always holds a silver spoon.'),
  ('DRILL',4,'genus:drill',['Nidoking', 'Rhydon'],
   'The Pokédex calls them both the Drill Pokémon: Nidoking and Rhydon.'),
  ('MOON-STONE',5,'evo:moon-stone',['Nidoking', 'Clefable', 'Wigglytuff'],
   'You need a Moon Stone to get Nidoking, Clefable and Wigglytuff.'),
], hints={'Nidoking':('THRASH', 3, "Nidoking's thick tail can snap a telephone pole like a twig."),
  'Rattata':('FANGS', 2, "Rattata's front fangs never stop growing, so it gnaws on anything hard to keep them short."),
  'Tauros':('BULL', 3, 'Tauros is a wild bull that charges at anything in its way.'),
  'Ponyta':('HOOVES', 2, "Ponyta's hooves are ten times harder than diamonds."),
  'Kadabra':('STAR', 2, 'Kadabra has a red star on its forehead and wavy lines across its belly.'),
  'Rhydon':('HORN', 2, "Rhydon's spinning horn can bore through solid rock."),
  'Clefable':('MOON', 3, 'Clefable lives on quiet mountains and is said to dance in the moonlight.'),
  'Wigglytuff':('SILKY', 2, "Wigglytuff's fur is so fine and silky that anyone who strokes it finds it hard to stop."),
  'Gengar':('SHADOW', 3, 'Gengar lurks in the shadows and steals the warmth from anyone nearby.')},
  neutrals=['Caterpie', 'Charmeleon', 'Flareon', 'Graveler', 'Hitmonlee', 'Kabuto', 'Krabby', 'Magmar', 'Marowak', 'Moltres', 'Mr. Mime', 'Oddish', 'Pinsir', 'Victreebel', 'Voltorb', 'Zapdos'])
board('2027-02-06','mixed','Brutal',[
  ('FLEECE',2,'holiday:fleece',['Wooloo', 'Mareep'],
   "Happy Lunar New Year! 2027 is the Year of the Goat – or the Sheep, as the word in Chinese covers both. Wooloo's fleece is so thick it can roll down a hill unhurt, while Mareep's fleece crackles with static."),
  ('NORMAL',1,'type:normal',['Zigzagoon', 'Munchlax', 'Wooloo', 'Grafaiai'],
   'Zigzagoon, Munchlax, Wooloo and Grafaiai are all Normal-types – Grafaiai is part Poison too.'),
  ('BELLY-DRUM',4,'move:belly-drum',['Zigzagoon', 'Munchlax', 'Makuhita'],
   'Zigzagoon, Munchlax and Makuhita can all learn Belly Drum by levelling up – they give up half their HP to push their Attack as high as it will go.'),
  ('DIANTHA',4,'trainer:diantha',['Aurorus', 'Goodra'],
   'Aurorus and Goodra are both on the team of Diantha, the film star who is Champion of Kalos.'),
  ('POISON-TOUCH',5,'ability:poison-touch',['Grafaiai', 'Croagunk'],
   'Grafaiai and Croagunk can both have the Ability Poison Touch, which can poison a target just by touching it.'),
], hints={'Zigzagoon':('STRIPES', 2, 'Zigzagoon has zigzag stripes on its fur -- and walks in zigzags too.'),
  'Munchlax':('APPETITE', 3, 'Munchlax has a huge appetite and hides food in its fur.'),
  'Wooloo':('FLUFFY', 2, 'Wooloo is so fluffy it can roll down hills without getting hurt.'),
  'Grafaiai':('LEMUR', 3, 'Grafaiai is based on the aye-aye, a wide-eyed lemur with very long fingers.'),
  'Croagunk':('CHEEKS', 2, 'Croagunk inflates the poison sacs in its cheeks and croaks.'),
  'Mareep':('STATIC', 3, "Mareep's fluffy coat builds up static electricity."),
  'Aurorus':('SAILS', 2, 'Aurorus has diamond-shaped crystal sails that glitter like an aurora.'),
  'Goodra':('SLIME', 2, "Goodra's body is coated in a thick slime that softens blows."),
  'Makuhita':('SUMO', 3, 'Makuhita is a young sumo wrestler that trains by slapping trees.')},
  neutrals=['Arrokuda', 'Bombirdier', 'Chikorita', 'Decidueye', 'Frillish', 'Goldeen', 'Heatmor', 'Houndstone', 'Krookodile', 'Kubfu', 'Lycanroc', 'Metang', 'Ogerpon', 'Slowpoke', 'Tyranitar', 'Zapdos'])
board('2027-02-07','gen1','Evil',[
  ('RHINO',3,'arch:rhino',['Rhyhorn'],
   'Rhyhorn charges in a straight line and forgets why.'),
  ('SWORDS-DANCE',4,'move:swords-dance',['Victreebel', 'Kingler', "Farfetch'd", 'Pinsir'],
   "Victreebel, Kingler, Farfetch'd and Pinsir can all learn Swords Dance by levelling up – a fighting dance that sharply raises the user's Attack."),
  ('JAMES',4,'trainer:james',['Victreebel', 'Growlithe'],
   "They've both belonged to James of Team Rocket in the anime. Victreebel always tried to eat him, while Growlithe was his childhood pet, Growlie."),
  ('SPANISH',4,'name:spanish',['Moltres', 'Zapdos'],
   'Look at the ends of their names: Articuno, Zapdos and Moltres finish with uno, dos and tres – one, two, three in Spanish.'),
  ('LEAF-STONE',5,'evo:leaf-stone',['Victreebel', 'Exeggutor'],
   'You need a Leaf Stone to get Victreebel and Exeggutor.'),
], hints={'Victreebel':('VINE', 2, 'Victreebel lures prey with the long vine on its head, then swallows them whole.'),
  'Kingler':('CLAW', 2, 'Kingler has one enormous claw.'),
  'Growlithe':('LOYAL', 3, 'Growlithe is fiercely loyal and will bark to protect its trainer.'),
  'Rhyhorn':('CHARGE', 3, "Once Rhyhorn starts charging it can't easily stop -- it just smashes through whatever's in the way."),
  'Exeggutor':('PALM', 2, 'Exeggutor looks just like a walking palm tree.'),
  'Moltres':('PHOENIX', 3, 'Moltres is the flame bird of legend -- a phoenix whose blazing wings herald the coming of spring.'),
  'Zapdos':('THUNDER', 3, 'Zapdos is the legendary bird of thunder, said to grow stronger when struck by lightning.'),
  "Farfetch'd":('LEEK', 2, "Farfetch'd always carries a leek, which it uses like a sword."),
  'Pinsir':('BEETLE', 3, 'Pinsir is a big stag beetle that grips its prey between its two spiky horns.')},
  neutrals=['Alakazam', 'Clefairy', 'Dragonair', 'Gastly', 'Horsea', 'Hypno', 'Jolteon', 'Lapras', 'Magnemite', 'Pidgeot', 'Pikachu', 'Poliwrath', 'Rattata', 'Starmie', 'Venonat', 'Vulpix'])
board('2027-02-07','mixed','Evil',[
  ('MONKEY',3,'arch:monkey',['Chimchar', 'Panpour', 'Oranguru'],
   'Chimchar is a little chimp with a fiery bottom, Panpour stores water in its head-tuft, and Oranguru is a wise orangutan that lives in the treetops.'),
  ('DRAGON-DANCE',4,'move:dragon-dance',['Haxorus', 'Kommo-o'],
   'Haxorus and Kommo-o can both learn Dragon Dance by levelling up, a mystical dance that boosts Attack and Speed.'),
  ('STEVEN',4,'trainer:steven',['Skarmory', 'Armaldo'],
   'Skarmory and Armaldo are both on the team of Steven Stone, the rock-collecting Champion of Hoenn.'),
  ('MOXIE',5,'ability:moxie',['Honchkrow', 'Sandile'],
   'Honchkrow and Sandile can both have the Ability Moxie, which raises their Attack every time they knock something out.'),
  ('ATTACK',5,'stat:attack',['Haxorus', 'Armaldo', 'Honchkrow'],
   'These have the three highest Attack stats on the board: Haxorus (147), Armaldo (125) and Honchkrow (125).'),
], hints={'Skarmory':('RAZOR', 2, 'Skarmory is an armoured bird with razor-sharp steel wings.'),
  'Haxorus':('TUSKS', 2, "Haxorus's huge axe-like tusks are sharp enough to slice through steel girders without chipping."),
  'Armaldo':('PLATES', 2, 'Armaldo is the Plate Pokémon -- its body is covered in tough armour plates, and it snags prey with two long, hooked claws.'),
  'Honchkrow':('BOSS', 3, 'Honchkrow is the Big Boss Pokémon, a crow that sends its Murkrow gang out to find food.'),
  'Chimchar':('RUMP', 2, "Chimchar's rump is always on fire -- not even rain puts it out."),
  'Sandile':('DESERT', 3, 'Sandile is the Desert Croc Pokémon -- it lies buried in the sand with only its eyes and nose showing.'),
  'Kommo-o':('SCALES', 2, 'Kommo-o clashes the scales on its tail and arms to intimidate its foes.'),
  'Panpour':('SPLASH', 2, 'Panpour stores water in its head tuft and sprays it from its tail.'),
  'Oranguru':('SAGE', 3, 'Oranguru is the Sage Pokémon -- a wise orangutan that gives orders to other Pokémon with its fan.')},
  neutrals=['Cherubi', 'Drifloon', 'Exploud', 'Falinks', "Farfetch'd", 'Fearow', 'Fuecoco', 'Gastrodon', 'Glameow', 'Haunter', 'Illumise', 'Kangaskhan', 'Meowth', 'Noctowl', 'Sunflora', 'Treecko'])
board('2027-02-08','gen1','Easy',[
  ('PINK',1,'colour:pink',['Jigglypuff', 'Clefairy', 'Chansey'],
   'Jigglypuff, Clefairy and Chansey are all pink from head to toe.'),
  ('PSYCHIC',1,'type:psychic',['Starmie', 'Abra'],
   'Starmie and Abra are both Psychic-types – Starmie is part Water too.'),
  ('WATER',1,'type:water',['Starmie', 'Kabuto', 'Krabby'],
   'Starmie, Kabuto and Krabby are all Water-types – Starmie is part Psychic too.'),
  ('VAMPIRE',3,'lore:vampire',['Zubat'],
   'Zubat sleeps in dark caves and hunts at night.'),
  ('MOLE',3,'arch:mole',['Diglett'],
   'Diglett lives just under the ground, and nobody has seen its feet.'),
], hints={'Starmie':('SPIN', 3, 'Starmie spins its star-shaped body like a propeller to swim through the sea.'),
  'Kabuto':('EYES', 2, 'Kabuto peers out with glowing eyes from under its domed fossil shell.'),
  'Zubat':('BLIND', 3, 'Zubat has no eyes at all -- it finds its way in the dark by bouncing ultrasonic waves off things.'),
  'Diglett':('SOIL', 3, 'Diglett lives underground and only ever pokes its head up out of the soil.'),
  'Krabby':('PINCERS', 2, 'Krabby has two big pincers -- if it loses one, it simply grows back.'),
  'Jigglypuff':('LULLABY', 3, 'Jigglypuff sings a soothing lullaby that sends anyone who hears it to sleep.'),
  'Abra':('SLEEPY', 3, 'Abra sleeps 18 hours a day, and teleports away even while asleep.'),
  'Clefairy':('MOON', 3, 'Clefairy is said to dance in the moonlight on quiet mountain tops.'),
  'Chansey':('NURSE', 3, 'Chansey helps out as a nurse, sharing its eggs with the sick.')},
  neutrals=['Arcanine', 'Bulbasaur', 'Charmeleon', 'Dragonair', 'Electabuzz', 'Fearow', 'Flareon', 'Geodude', 'Gloom', 'Machop', 'Marowak', 'Pikachu', 'Rapidash', 'Vulpix', 'Weezing', 'Zapdos'])
board('2027-02-08','mixed','Easy',[
  ('DRAGON',1,'type:dragon',['Deino', 'Goomy', 'Turtonator'],
   'Deino, Goomy and Turtonator are all Dragon-types – Deino is part Dark too.'),
  ('DARK',1,'type:dark',['Overqwil', 'Deino', 'Skuntank'],
   'Overqwil, Deino and Skuntank are all Dark-types – Overqwil is part Poison too.'),
  ('POISON',1,'type:poison',['Overqwil', 'Skuntank', 'Shroodle'],
   'Overqwil, Skuntank and Shroodle are all Poison-types – Overqwil is part Dark too.'),
  ('PEPPER',3,'food:pepper',['Scovillain'],
   'Scovillain is the Spicy Pepper Pokémon, and its red head breathes fire hotter than any chilli.'),
  ('CATTLE',3,'arch:cattle',['Miltank', 'Bouffalant'],
   "Miltank is a dairy cow that's always full of milk, while Bouffalant is a buffalo with an enormous afro."),
], hints={'Overqwil':('SPINY', 2, 'Overqwil is a dark, spiny pufferfish covered in long poisonous spikes.'),
  'Deino':('BLIND', 3, "Deino can't see, so it bites anything that moves."),
  'Skuntank':('STINK', 3, 'Skuntank sprays a foul-smelling liquid from its tail.'),
  'Shroodle':('GRAFFITI', 3, 'Shroodle dips its tail in toxic fluid and paints marks on trees and walls to claim its territory.'),
  'Goomy':('SLIMY', 2, 'Goomy is a tiny, slimy dragon coated in a slippery membrane.'),
  'Turtonator':('SPIKES', 2, "Turtonator's shell is covered in spikes that explode when touched."),
  'Miltank':('UDDER', 2, 'Miltank has a big pink udder -- it gives milk packed with nutrients.'),
  'Bouffalant':('AFRO', 2, "Bouffalant's huge afro of fur cushions the blow when it headbutts."),
  'Scovillain':('SPICY', 3, "Scovillain's two heads are a spicy red pepper and a mild green one.")},
  neutrals=['Armarouge', 'Articuno', 'Bunnelby', 'Celebi', 'Golem', 'Iron Treads', 'Poltchageist', 'Relicanth', 'Shroomish', 'Simisage', 'Sudowoodo', 'Swinub', 'Toedscool', 'Trevenant', 'Vikavolt', 'Wurmple'])
board('2027-02-09','gen1','Medium',[
  ('FLIPPERS',2,'holiday:flippers',['Lapras', 'Seel'],
   'Flipping good for Pancake Day! Lapras paddles along with four flippers, while Seel claps its flippers together on the ice.'),
  ('GROUND',1,'type:ground',['Graveler', 'Dugtrio'],
   'Graveler and Dugtrio are both Ground-types – Graveler is part Rock too.'),
  ('ORANGE',1,'colour:orange',['Dragonite', 'Arcanine', 'Charmander'],
   'Dragonite, Arcanine and Charmander are all orange.'),
  ('GREEDY',3,'lore:diet',['Snorlax', 'Lickitung'],
   'Snorlax eats nearly 900 pounds of food a day, while Lickitung licks everything it finds to see how it tastes.'),
], hints={'Dragonite':('SAILORS', 3, 'Dragonite is said to guide shipwrecked sailors safely back to shore.'),
  'Graveler':('ROLLING', 3, 'Graveler gets around by rolling down mountain slopes, crushing anything in its path.'),
  'Dugtrio':('MOLE', 3, 'Dugtrio is a mole-like Pokémon -- three heads that pop up out of the ground together.'),
  'Snorlax':('SLEEPY', 3, 'Snorlax spends its days eating and sleeping.'),
  'Lickitung':('TONGUE', 2, "Lickitung's enormous tongue is twice as long as its body."),
  'Lapras':('FERRY', 3, 'Lapras loves carrying people across the sea on its back, like a gentle ferry.'),
  'Arcanine':('MAJESTIC', 3, "Arcanine's Pokédex praises its majestic, regal beauty -- it can run 10,000 km in a single day."),
  'Seel':('HORN', 2, 'Seel has a small horn on its forehead that it uses to break through ice.'),
  'Charmander':('LIZARD', 2, 'Charmander is a small orange lizard with a flame on the tip of its tail -- the flame shows how healthy it is.')},
  neutrals=['Aerodactyl', 'Bulbasaur', 'Clefable', 'Ditto', 'Gloom', 'Machamp', 'Mew', 'Nidorino', 'Pidgeot', 'Pinsir', 'Scyther', 'Spearow', 'Venonat', 'Voltorb', 'Zapdos', 'Zubat'])
board('2027-02-09','mixed','Medium',[
  ('SUGAR',3,'holiday:sugar',['Appletun', 'Alcremie'],
   "One of the best pancake toppings! Appletun's back tastes of sweet apple pastry, while Alcremie covers your pancake in whipped cream."),
  ('FLYING',1,'type:flying',['Wattrel', 'Emolga', 'Noivern'],
   'Wattrel, Emolga and Noivern are all Flying-types – Wattrel is part Electric too.'),
  ('ELECTRIC',1,'type:electric',['Wattrel', 'Emolga', 'Tynamo'],
   'Wattrel, Emolga and Tynamo are all Electric-types – Wattrel is part Flying too.'),
  ('SPEAKERS',2,'sprite:speakers',['Noivern', 'Exploud'],
   "Noivern's ears look just like loudspeakers, while Exploud blasts sound from tubes all over its body."),
  ('NURSE',3,'job:nurse',['Blissey', 'Audino'],
   'Blissey shares eggs that fill anyone who eats them with happiness, while Audino listens to heartbeats with its stethoscope-like feelers.'),
], hints={'Wattrel':('SEABIRD', 3, 'Wattrel is a seabird that stores electricity in its wings and rides storm winds.'),
  'Emolga':('GLIDER', 3, 'Emolga is a flying squirrel -- it glides on the cape-like membranes under its arms.'),
  'Noivern':('ULTRASONIC', 3, "Noivern's ears emit ultrasonic waves powerful enough to crush huge boulders."),
  'Tynamo':('EEL', 3, "Tynamo is a tiny electric eel -- alone it's weak, but in a school its shocks are fearsome."),
  'Blissey':('EGG', 2, 'Blissey carries a precious egg in its belly pouch, which it shares with the sick.'),
  'Appletun':('NECTAR', 2, "Appletun's back is covered in a sweet, sticky nectar."),
  'Alcremie':('WHIPPED', 2, 'Alcremie is made of sweet whipped cream.'),
  'Exploud':('HOWL', 3, "Exploud's howl is so loud it can be heard over six miles away."),
  'Audino':('EARS', 2, 'Audino listens to heartbeats with the feelers on its ears.')},
  neutrals=['Aipom', 'Alakazam', 'Arrokuda', 'Axew', 'Azelf', 'Blipbug', 'Hatterene', 'Honedge', 'Machoke', 'Manaphy', 'Ninetales', 'Panpour', 'Passimian', 'Poipole', 'Sawk', 'Sudowoodo'])
board('2027-02-10','gen1','Challenging',[
  ('GRASS',1,'type:grass',['Bulbasaur', 'Exeggcute', 'Bellsprout'],
   'Bulbasaur, Exeggcute and Bellsprout are all Grass-types – Bulbasaur is part Poison too.'),
  ('SPIRAL',2,'sprite:spiral',['Poliwhirl', 'Poliwrath'],
   'Look at the tummy – Poliwhirl and Poliwrath have a big swirl on the front.'),
  ('ASH',3,'trainer:ash',['Bulbasaur', 'Pikachu'],
   "Bulbasaur and Pikachu have both been on Ash's team in the anime."),
  ('SAFARI',3,'place:safari',['Exeggcute', 'Kangaskhan'],
   "You'll find Exeggcute and Kangaskhan in the Safari Zone in Pokémon Red and Blue, where you throw rocks and bait instead of battling."),
  ('TRANSFORM',4,'move:transform',['Mew', 'Ditto'],
   'Mew and Ditto are the only two Pokémon that learn Transform, which turns the user into a copy of its opponent.'),
], hints={'Bulbasaur':('SEED', 2, "Bulbasaur carries a plant seed on its back from the day it's born."),
  'Exeggcute':('SEEDS', 3, 'Exeggcute looks like eggs, but they are really seeds.'),
  'Mew':('ANCESTOR', 3, 'Mew is said to carry the DNA of every Pokémon -- the ancestor of them all.'),
  'Bellsprout':('ROOTS', 2, 'Bellsprout soaks up moisture through its root-like feet, and snaps up bugs with its bell-shaped head.'),
  'Poliwhirl':('GLOVES', 2, "Poliwhirl's hands look like a pair of big white gloves."),
  'Poliwrath':('SWIMMER', 3, 'Poliwrath is a powerful swimmer.'),
  'Pikachu':('CHEEKS', 2, 'Pikachu stores electricity in its red cheek pouches.'),
  'Ditto':('COPYCAT', 3, 'Ditto rearranges its cells to copy anything it sees -- though a poorly copied Ditto can keep its own dotty face.'),
  'Kangaskhan':('JOEY', 3, 'Kangaskhan raises its baby in its belly pouch.')},
  neutrals=['Abra', 'Electrode', 'Gastly', 'Golbat', 'Golduck', 'Gyarados', 'Horsea', 'Jynx', 'Kabutops', 'Machop', 'Magneton', 'Ninetales', 'Shellder', 'Starmie', 'Tentacruel', 'Weezing'])
board('2027-02-10','mixed','Challenging',[
  ('STEEL',1,'type:steel',['Kingambit', 'Perrserker', 'Bronzor'],
   'Kingambit, Perrserker and Bronzor are all Steel-types – Kingambit is part Dark too.'),
  ('ANTLERS',2,'sprite:antlers',['Sawsbuck'],
   "Sawsbuck's antlers change with the seasons."),
  ('BURGLAR',3,'job:burglar',['Thievul'],
   'Thievul secretly marks what it wants to steal, then follows the scent.'),
  ('PALDEA',3,'region:paldea',['Kingambit', 'Dachsbun', 'Greavard'],
   'Kingambit, Dachsbun and Greavard all come from the Paldea region, first seen in Pokémon Scarlet and Violet.'),
  ('WEATHER',3,'lore:weather',['Groudon', 'Kyogre'],
   'They change the weather. Groudon brings blazing sunshine, while Kyogre brings endless rain.'),
], hints={'Kingambit':('COMMANDER', 3, 'Kingambit is the general of a Bisharp army -- it only joins the fight when its troops are in trouble.'),
  'Dachsbun':('AROMA', 3, "Dachsbun's body gives off a toasty aroma that helps wheat grow, so farming villages treasure it."),
  'Groudon':('CONTINENTS', 3, "Groudon's Pokédex says it expanded the land by raising up continents."),
  'Perrserker':('WARRIOR', 3, 'Perrserker is modelled on a Viking warrior -- its thick head fur looks like a horned helmet.'),
  'Greavard':('WAX', 2, 'Greavard has a little wax candle burning on top of its head.'),
  'Bronzor':('DISC', 2, 'Bronzor is a round bronze disc with patterns like an ancient mirror.'),
  'Kyogre':('RAIN', 3, 'Kyogre summons heavy rain and is said to have expanded the seas.'),
  'Thievul':('SNEAK', 3, "Thievul sneaks into other Pokémon's nests to steal their food."),
  'Sawsbuck':('SEASONS', 3, "Sawsbuck's coat and antlers change with the seasons.")},
  neutrals=['Aipom', 'Araquanid', 'Arbok', 'Chimecho', 'Floatzel', 'Garchomp', 'Kirlia', 'Lombre', 'Marill', 'Nincada', 'Oshawott', 'Ponyta', 'Rockruff', 'Skrelp', 'Skuntank', 'Solosis'])
board('2027-02-11','gen1','Hard',[
  ('HEADS',2,'sprite:heads',['Dodrio'],
   'More than one head here. Dodrio has three.'),
  ('FISH',3,'arch:fish',['Magikarp', 'Seaking'],
   'Magikarp is a famously useless carp, while Seaking swims upriver in autumn to lay its eggs.'),
  ('BROCK',3,'trainer:brock',['Vulpix', 'Onix', 'Geodude'],
   "They've all been on Brock's team. Vulpix was given to him to look after in the anime, Onix is his star partner at Pewter Gym, and Geodude is the first one he sends out."),
  ('BACKWARDS',4,'name:backwards',['Ekans'],
   'Read their names backwards: Ekans spells snake, and Arbok spells kobra.'),
  ('PAY-DAY',4,'move:pay-day',['Persian', 'Meowth'],
   'Persian and Meowth can learn Pay Day, the move that scatters coins you get to keep after the battle.'),
], hints={'Magikarp':('FLOP', 3, 'Magikarp is famously the weakest Pokémon -- all it can do is flop around helplessly.'),
  'Seaking':('GOLDFISH', 3, "Seaking is the Goldfish Pokémon -- in autumn the males' bodies turn a deeper red."),
  'Ekans':('SNAKE', 3, 'Ekans is a snake -- just spell its name backwards!'),
  'Vulpix':('CURLS', 2, 'Vulpix has six curled tails that split from one as it grows.'),
  'Onix':('TUNNEL', 3, 'Onix burrows through the earth at 50 mph, leaving tunnels behind it.'),
  'Geodude':('BOULDER', 2, 'Geodude is a round boulder with two strong arms and no legs.'),
  'Dodrio':('BIRD', 3, 'Dodrio is a big running bird that can barely fly but sprints at up to 40 mph.'),
  'Persian':('ELEGANT', 3, 'Persian is a sleek, elegant cat -- proud, fussy and famously hard to tame.'),
  'Meowth':('COIN', 2, 'Meowth has a gold coin on its forehead.')},
  neutrals=['Arcanine', 'Bulbasaur', 'Caterpie', 'Grimer', 'Jynx', 'Kadabra', 'Kakuna', 'Mew', 'Mewtwo', 'Moltres', 'Mr. Mime', 'Nidorina', 'Parasect', 'Pinsir', 'Raichu', 'Venonat'])
board('2027-02-11','mixed','Hard',[
  ('AXE',2,'sprite:axe',['Kleavor'],
   'Kleavor has stone axes for arms.'),
  ('UNOVA',3,'region:unova',['Scrafty', 'Frillish', 'Terrakion'],
   'Scrafty, Frillish and Terrakion all come from the Unova region, first seen in Pokémon Black and White.'),
  ('PUNK',3,'job:punk',['Scrafty', 'Obstagoon'],
   'Scrafty runs a street gang, led by whoever has the biggest crest, while Obstagoon looks like a glam-rock star and taunts its enemies.'),
  ('TEAM-ROCKET',4,'trainer:rocket',['Frillish', 'Mimikyu'],
   "They've both joined Jessie, James and Meowth in the anime. Frillish fought for Jessie in Unova, while Mimikyu fought for Jessie in Alola, and hated Pikachu."),
  ('LEVITATE',5,'ability:levitate',['Mismagius', 'Duskull', 'Rotom'],
   'Mismagius, Duskull and Rotom can all have the Ability Levitate, which keeps them floating out of reach of Ground-type moves.'),
], hints={'Scrafty':('HOODLUM', 3, 'Scrafty is the Hoodlum Pokémon -- it lifts its baggy, rubbery skin like a pair of trousers.'),
  'Frillish':('TENTACLES', 2, 'Frillish wraps its veil-like tentacles around prey and drags it down to the depths.'),
  'Mismagius':('ROBE', 2, "Mismagius's body looks like a witch's robe topped with a pointed hat, and it chants spells that cause headaches."),
  'Duskull':('MASK', 2, "Duskull's face looks like a skull mask with a single red eye peering through."),
  'Mimikyu':('SHEET', 2, "Mimikyu hides under a homemade Pikachu-costume sheet -- no one has seen what's underneath."),
  'Terrakion':('FORTRESS', 3, 'Legend says Terrakion smashed through a fortress wall with its charge to rescue Pokémon caught up in a war.'),
  'Obstagoon':('BADGER', 3, 'Obstagoon is a badger dressed like a glam-rock star, black-and-white face paint and all.'),
  'Kleavor':('AXES', 2, 'Kleavor has heavy stone axes for arms, chipped into shape through years of battles.'),
  'Rotom':('APPLIANCES', 3, 'Rotom can slip inside electrical appliances -- a fridge, a washing machine, a fan -- and take control of them.')},
  neutrals=['Arrokuda', 'Brionne', 'Buneary', 'Burmy', 'Corsola', 'Darkrai', "Farfetch'd", 'Frigibax', 'Furfrou', 'Machoke', 'Pikipek', 'Salandit', 'Tapu Koko', 'Tinkatuff', 'Urshifu', 'Yamper'])
board('2027-02-12','gen1','Hard',[
  ('GEM',2,'sprite:gem',['Tentacruel', 'Golduck'],
   'Look for the red jewel. Tentacruel has one on each side of its head, while Golduck has one on its forehead.'),
  ('FOSSIL',3,'group:fossil',['Aerodactyl', 'Omastar'],
   'Aerodactyl and Omastar were both brought back to life from ancient fossils.'),
  ('SPACE',3,'lore:space',['Clefable'],
   'People think they came from outer space. Clefable is from a family said to have come from the Moon.'),
  ('DREAM-EATER',4,'move:dream-eater',['Drowzee', 'Gastly'],
   'Drowzee and Gastly can both learn Dream Eater by levelling up – a move that feeds on a sleeping target.'),
  ('ARMADILLO',4,'arch:armadillo',['Sandshrew', 'Sandslash'],
   "Sandshrew rolls into an armoured ball when it's scared, while Sandslash curls up so only its spines stick out."),
], hints={'Sandshrew':('CURL', 2, 'Sandshrew curls into a tight ball to protect itself from attackers.'),
  'Tentacruel':('JELLYFISH', 3, 'Tentacruel is a huge jellyfish. The red gems on its head glow before it blasts out sound waves.'),
  'Clefable':('MOON', 3, 'Clefable lives on quiet mountains and is said to dance in the moonlight.'),
  'Sandslash':('SPIKES', 2, "Sandslash's back is covered in sharp spikes; it curls into a spiky ball to protect itself."),
  'Drowzee':('DREAMS', 3, "Drowzee eats people's dreams while they sleep."),
  'Gastly':('CLOUD', 2, "Gastly's body is a thin cloud of poison gas that can envelop a foe."),
  'Golduck':('SWIMMER', 3, "Golduck is a superb swimmer -- its Pokédex says it's often seen swimming elegantly by the shores of lakes."),
  'Aerodactyl':('AMBER', 3, 'Aerodactyl was revived from ancient DNA preserved in a piece of old amber.'),
  'Omastar':('SPIRAL', 2, "Omastar's heavy spiral shell is what eventually made it go extinct.")},
  neutrals=['Articuno', 'Flareon', 'Gloom', 'Hitmonlee', 'Kakuna', 'Koffing', 'Lickitung', 'Machamp', 'Magikarp', 'Metapod', 'Muk', 'Nidorina', 'Rattata', 'Scyther', 'Squirtle', 'Zubat'])
board('2027-02-12','mixed','Hard',[
  ('MOUSTACHE',2,'sprite:moustache',['Stoutland'],
   'Stoutland has a magnificent shaggy one.'),
  ('DANCER',3,'job:dancer',['Oricorio', 'Ludicolo', 'Lilligant'],
   'Oricorio has a different dance for each island in Alola, Ludicolo starts dancing whenever it hears a cheerful tune, and Lilligant is as elegant as a ballroom dancer.'),
  ('MONEY',3,'object:money',['Gholdengo'],
   "Gholdengo's body is made of 1,000 gold coins."),
  ('MUSKETEER',4,'lore:musketeers',['Virizion', 'Cobalion'],
   "Virizion and Cobalion are based on The Three Musketeers, with little Keldeo as their apprentice, d'Artagnan."),
  ('GRUSHA',4,'trainer:grusha',['Frosmoth', 'Cetitan'],
   "Frosmoth and Cetitan are both on the team of Grusha, the former snowboarder who runs Paldea's Ice-type gym."),
], hints={'Virizion':('NIMBLE', 3, "Virizion is so nimble and graceful that its foes can't keep track of its movements."),
  'Cobalion':('LEADER', 3, 'Cobalion is the calm leader of its trio, said to have protected Pokémon from people who hurt them.'),
  'Oricorio':('NECTAR', 3, "Oricorio changes style and type depending on which flower's nectar it drinks."),
  'Gholdengo':('SURFBOARD', 2, 'Gholdengo rides on a surfboard of coins.'),
  'Frosmoth':('ICY', 3, 'Frosmoth is a snow-white moth that sprinkles freezing scales like falling snow.'),
  'Cetitan':('BLUBBER', 3, 'Cetitan wanders snowy areas, protected from the cold by powerful muscles and a thick layer of fat.'),
  'Ludicolo':('DANCES', 3, "Ludicolo's lily-pad head looks like a sombrero, and it dances to happy music."),
  'Stoutland':('CAPE', 2, "Stoutland's thick fur drapes over its back like a warm cape."),
  'Lilligant':('PETALS', 2, 'Lilligant has a big red-orange flower on top of its head.')},
  neutrals=['Araquanid', 'Bellibolt', 'Coalossal', 'Drowzee', 'Exeggcute', 'Flamigo', 'Flapple', 'Flittle', 'Hoothoot', 'Regidrago', 'Riolu', 'Sandaconda', 'Shroodle', 'Torterra', 'Tyrunt', 'Wugtrio'])
board('2027-02-13','gen1','Brutal',[
  ('BLUE',1,'colour:blue',['Wartortle', 'Articuno', 'Poliwag', 'Gyarados'],
   'Wartortle, Articuno, Poliwag and Gyarados are all blue.'),
  ('VOLCANO',3,'place:volcano',['Moltres', 'Magmar'],
   'Moltres dips itself in volcanic lava to heal its wounds, while Magmar is born in the mouths of volcanoes.'),
  ('WITHDRAW',4,'move:withdraw',['Wartortle', 'Slowbro'],
   'Wartortle and Slowbro can both learn Withdraw by levelling up – they pull back into their shells to raise their Defence.'),
  ('AGATHA',4,'trainer:agatha',['Arbok', 'Haunter'],
   "Arbok and Haunter are both on the team of Agatha, the elderly Ghost-type member of Kanto's Elite Four."),
  ('TALLEST',5,'stat:height',['Arbok', 'Gyarados'],
   'These are the two tallest or longest Pokémon on the board: Gyarados (6.5 m) and Arbok (3.5 m).'),
], hints={'Wartortle':('EARS', 2, 'Wartortle has big furry ears and a fluffy white tail.'),
  'Articuno':('BIRD', 3, 'Articuno is a legendary bird of ice whose wing-beats chill the air and make it snow.'),
  'Poliwag':('SWIRL', 2, "Poliwag has a big swirl on its belly -- it's actually its intestines showing through its thin skin."),
  'Arbok':('HOOD', 2, "Arbok's hood has a scary face pattern to frighten enemies."),
  'Moltres':('PHOENIX', 3, 'Moltres is the legendary bird of fire -- a phoenix whose wings blaze with flame.'),
  'Magmar':('FIREBALL', 2, "Magmar's body is wreathed in flames, like a walking fireball."),
  'Slowbro':('TAIL', 2, 'Slowbro has a Shellder clamped onto its tail.'),
  'Gyarados':('FURY', 3, 'Gyarados is famous for its furious temper -- it destroys everything around it.'),
  'Haunter':('HANDS', 2, "Haunter's floating, disembodied hands can pass through walls.")},
  neutrals=['Abra', 'Clefairy', 'Cubone', 'Doduo', 'Dugtrio', 'Eevee', 'Exeggcute', "Farfetch'd", 'Jigglypuff', 'Mankey', 'Persian', 'Pidgeotto', 'Pinsir', 'Raichu', 'Rattata', 'Tauros'])
board('2027-02-13','mixed','Brutal',[
  ('STARTER',1,'group:starter',['Froakie', 'Sobble', 'Mudkip'],
   'Froakie, Sobble and Mudkip are all first-partner Pokémon, the ones you can choose at the very start of a game.'),
  ('TREE',2,'sprite:tree',['Sudowoodo', 'Abomasnow'],
   "Sudowoodo pretends to be a tree, but it's really a rock, while Abomasnow looks like a snow-covered fir tree."),
  ('FLANNERY',4,'trainer:flannery',['Camerupt', 'Torkoal', 'Magcargo'],
   "Camerupt, Torkoal and Magcargo are all on the team of Flannery, Hoenn's hot-headed Fire-type gym leader."),
  ('PUPPET',4,'lore:puppet',['Banette'],
   'Banette is a thrown-away toy looking for the child who left it.'),
  ('DEFENCE',5,'stat:defense',['Sudowoodo', 'Torkoal', 'Magcargo'],
   'These have the three highest Defence stats on the board: Torkoal (140), Magcargo (120) and Sudowoodo (115).'),
], hints={'Sudowoodo':('FAKE', 3, "Sudowoodo pretends to be a tree -- but it's really a Rock-type that hates water."),
  'Froakie':('FOAM', 2, "Froakie's chest and back give off a foamy collar."),
  'Camerupt':('HUMPS', 2, "Camerupt's two humps are little volcanoes that erupt every ten years or so."),
  'Banette':('GRUDGE', 3, 'Banette was a discarded doll that came back to life, driven by a grudge against the child who threw it away.'),
  'Sobble':('TEARS', 2, 'When Sobble cries, its tears are as potent as 100 onions, making everyone around it cry too.'),
  'Torkoal':('SMOKE', 3, 'Torkoal burns coal inside its body and blows smoke out of its nostrils.'),
  'Magcargo':('SNAIL', 3, 'Magcargo is a snail of molten magma -- its brittle shell is cooled lava.'),
  'Abomasnow':('YETI', 3, "Abomasnow is a yeti-like 'Frost Tree' Pokémon that hides in the swirling blizzards of snowy mountains."),
  'Mudkip':('FIN', 2, "Mudkip's big head fin works like a radar, sensing movement in the water and air around it.")},
  neutrals=['Ambipom', 'Beautifly', 'Bombirdier', 'Heliolisk', 'Horsea', 'Lunatone', 'Meltan', 'Noivern', 'Pawmi', 'Roggenrola', 'Scyther', 'Skwovet', 'Slakoth', 'Togekiss', 'Tynamo', 'Weedle'])
board('2027-02-14','gen1','Evil',[
  ('COUPLE',4,'holiday:couple',['Nidoqueen', 'Nidoking'],
   "Happy Valentine's Day! Nidoqueen and Nidoking make the perfect couple: the king and queen of their family."),
  ('BIRD',3,'arch:bird',['Fearow', 'Pidgeot'],
   'Fearow can stay in the air all day, while Pidgeot can fly at twice the speed of sound.'),
  ('MOUSE',4,'genus:mouse',['Raichu', 'Raticate'],
   'The Pokédex files them both as the Mouse Pokémon: Raichu and Raticate.'),
  ('THRASH',4,'move:thrash',['Primeape', 'Marowak', 'Nidoking'],
   'Primeape, Marowak and Nidoking can all learn Thrash by levelling up – a wild tantrum that leaves the user confused.'),
  ('THUNDER-STONE',5,'evo:thunder-stone',['Raichu', 'Jolteon'],
   'Raichu and Jolteon only appear when you use a Thunder Stone: on Pikachu and Eevee.'),
], hints={'Raichu':('TAIL', 2, "Raichu's long, thin tail acts as an earth wire for its electricity."),
  'Primeape':('FURY', 3, "Primeape flies into a rage at the slightest thing and won't stop chasing you."),
  'Fearow':('BEAK', 2, 'Fearow has a long, thin beak for plucking prey from soil and water.'),
  'Pidgeot':('TALONS', 2, "Pidgeot's large talons are feared as wicked weapons, and its Pokédex says it flies at Mach 2."),
  'Raticate':('GNAW', 3, "Raticate's front teeth never stop growing, so it has to gnaw on hard things to wear them down."),
  'Marowak':('CLUB', 2, 'Marowak wields the bone it carries as a club, and can throw it like a boomerang.'),
  'Jolteon':('SPIKY', 2, "Jolteon's fur stands up in sharp, electrified spikes."),
  'Nidoqueen':('SCALES', 2, "Nidoqueen's body is covered in hard, needle-like scales."),
  'Nidoking':('HORN', 2, 'Nidoking has a huge, poisonous horn on its forehead.')},
  neutrals=['Bellsprout', 'Chansey', 'Charmeleon', 'Clefable', 'Exeggcute', 'Gengar', 'Grimer', 'Growlithe', 'Koffing', 'Mewtwo', 'Mr. Mime', 'Poliwrath', 'Seel', 'Slowbro', 'Tentacool', 'Weedle'])
board('2027-02-14','mixed','Evil',[
  ('HEART',4,'holiday:heart',['Woobat'],
   "Happy Valentine's Day! Look for the heart shape. Woobat leaves a heart-shaped mark wherever its nose touches."),
  ('CUTE-CHARM',5,'ability:cute-charm',['Skitty', 'Stufful'],
   'Skitty and Stufful can both have the Ability Cute Charm, which can make whoever touches them fall in love.'),
  ('HOENN',3,'region:hoenn',['Skitty', 'Breloom', 'Sableye', 'Pelipper'],
   'Skitty, Breloom, Sableye and Pelipper all come from the Hoenn region, first seen in Pokémon Ruby and Sapphire.'),
  ('SPORE',4,'move:spore',['Breloom', 'Amoonguss', 'Toedscool'],
   'Breloom, Amoonguss and Toedscool can learn Spore, which puts a target to sleep every single time.'),
  ('JEWELS',4,'lore:jewel',['Sableye', 'Carbink'],
   'Sableye eats gemstones, which is why its eyes are diamonds, while Carbink sleeps underground inside clusters of jewels.'),
], hints={'Skitty':('TAIL', 2, 'Skitty loves to chase its own tail until it gets dizzy.'),
  'Breloom':('JABS', 3, 'Breloom throws lightning-fast punches with its stretchy arms.'),
  'Sableye':('CAVES', 3, 'Sableye lives deep in caves, where it eats rocks and gemstones -- which is how its eyes turned into gems.'),
  'Pelipper':('BEAK', 2, 'Pelipper carries smaller Pokémon and eggs around in its huge, pouch-like beak.'),
  'Stufful':('PLUSH', 2, 'Stufful looks like a soft pink plush bear -- but it hates being cuddled by strangers.'),
  'Carbink':('JEWEL', 2, 'Carbink is the Jewel Pokémon -- glittering gems sprout from its grey body.'),
  'Amoonguss':('SPORES', 3, 'Amoonguss waves its Poké Ball-patterned arm-caps to lure prey, then blasts them with spores.'),
  'Woobat':('NOSE', 2, "Woobat's heart-shaped nose gives off ultrasonic waves."),
  'Toedscool':('JELLYFISH', 3, "Toedscool looks just like a jellyfish, but it's actually a mushroom-like Pokémon that lives on land.")},
  neutrals=['Cetoddle', 'Clauncher', 'Delphox', 'Drilbur', 'Druddigon', 'Empoleon', 'Frigibax', 'Growlithe', 'Inkay', 'Iron Moth', 'Jangmo-o', 'Phanpy', 'Scorbunny', 'Skrelp', 'Slowbro', 'Wooper'])
board('2027-02-15','gen1','Easy',[
  ('BROWN',1,'colour:brown',['Mankey', 'Hitmonlee', 'Exeggutor'],
   'Mankey, Hitmonlee and Exeggutor are all brown.'),
  ('FIGHTING',1,'type:fighting',['Mankey', 'Hitmonlee', 'Machoke'],
   'Mankey, Hitmonlee and Machoke are all Fighting-types.'),
  ('BUG',1,'type:bug',['Venonat', 'Beedrill', 'Paras'],
   'Venonat, Beedrill and Paras are all Bug-types – Venonat is part Poison too.'),
  ('PITCHER',3,'object:pitcher',['Weepinbell'],
   'Based on pitcher plants, which trap insects in a jug full of digestive juice. Weepinbell hangs from branches and sprays poison powder.'),
  ('COMPUTER',3,'lore:digital',['Porygon'],
   'Porygon is made entirely of computer code, and can travel through cyberspace.'),
], hints={'Mankey':('TANTRUM', 3, 'Mankey is a furry little ape that can throw a violent tantrum at any moment.'),
  'Hitmonlee':('KICKS', 3, "Hitmonlee's legs stretch out like springs to deliver huge kicks."),
  'Weepinbell':('HOOK', 2, 'Weepinbell hangs from branches by the hook on its head, with a wide mouth for swallowing bugs.'),
  'Exeggutor':('PALM', 2, 'Exeggutor looks just like a walking palm tree with coconut heads.'),
  'Venonat':('RADAR', 2, "Venonat's two big red eyes are actually clusters of countless tiny eyes that act like radar, letting it spot prey in total darkness."),
  'Beedrill':('STINGERS', 2, 'Beedrill has three huge poison stingers -- one on each forearm and one on its rear.'),
  'Machoke':('MOVERS', 3, 'Machoke loves heavy work -- the Pokédex says it is often hired to help people move house.'),
  'Porygon':('DIGITAL', 3, 'Porygon is made entirely of computer code, and can travel through cyberspace.'),
  'Paras':('MUSHROOMS', 2, 'Paras has two red mushrooms growing on its back.')},
  neutrals=['Bulbasaur', 'Dewgong', 'Dragonair', 'Electabuzz', 'Gengar', 'Golduck', 'Grimer', 'Jigglypuff', 'Krabby', 'Magikarp', 'Nidorino', 'Oddish', 'Pikachu', 'Poliwhirl', 'Starmie', 'Wartortle'])
board('2027-02-15','mixed','Easy',[
  ('GHOST',1,'type:ghost',['Ceruledge', 'Lampent', 'Spiritomb'],
   'Ceruledge, Lampent and Spiritomb are all Ghost-types – Ceruledge is part Fire too.'),
  ('FIRE',1,'type:fire',['Ceruledge', 'Lampent', 'Pyroar'],
   'Ceruledge, Lampent and Pyroar are all Fire-types – Ceruledge is part Ghost too.'),
  ('NORMAL',1,'type:normal',['Bibarel', 'Pyroar', 'Minccino'],
   'Bibarel, Pyroar and Minccino are all Normal-types – Bibarel is part Water too.'),
  ('BABY',3,'role:baby',['Riolu', 'Tyrogue', 'Elekid'],
   'Riolu, Tyrogue and Elekid are baby Pokémon – too young to have eggs of their own.'),
  ('SINNOH',3,'region:sinnoh',['Riolu', 'Bibarel', 'Spiritomb'],
   'Riolu, Bibarel and Spiritomb all come from the Sinnoh region, first seen in Pokémon Diamond and Pearl.'),
], hints={'Ceruledge':('BLADES', 2, "Ceruledge's arms end in blades of blue spirit-fire."),
  'Lampent':('OMEN', 3, "Lampent appears just before someone's passing, lurking in cities while pretending to be an ordinary lamp."),
  'Riolu':('AURA', 3, 'Riolu can sense the aura of people and Pokémon around it.'),
  'Bibarel':('DAMS', 3, 'Bibarel builds dams from mud and tree bark it gnaws off, damming rivers to make its nest.'),
  'Pyroar':('MANE', 2, 'The male Pyroar has a huge, fiery mane -- the bigger the flames, the higher its status in the pride.'),
  'Spiritomb':('KEYSTONE', 3, 'Spiritomb is bound to an odd keystone holding 108 spirits.'),
  'Minccino':('TIDY', 3, 'Minccino loves cleanliness and uses its tail like a broom to sweep away dust.'),
  'Tyrogue':('TRAINING', 3, 'Tyrogue is always training and gets back up every time it loses.'),
  'Elekid':('PLUG', 2, 'Elekid has two plug-like horns on its head.')},
  neutrals=['Absol', 'Archeops', 'Dragalge', 'Drilbur', 'Glastrier', 'Joltik', 'Landorus', 'Machamp', 'Metapod', 'Overqwil', 'Pawmi', 'Pineco', 'Shellder', 'Surskit', 'Swampert', 'Venonat'])
board('2027-02-16','gen1','Medium',[
  ('ICE',1,'type:ice',['Dewgong', 'Lapras'],
   'Dewgong and Lapras are both Ice-types – Dewgong is part Water too.'),
  ('PURPLE',1,'colour:purple',['Venomoth', 'Rattata'],
   'Venomoth and Rattata are both purple.'),
  ('MANE',2,'sprite:mane',['Arcanine', 'Ponyta'],
   "Look for the big mane. Arcanine has a shaggy cream one, like a guardian lion, while Ponyta's is made of fire."),
  ('SABRINA',3,'trainer:sabrina',['Venomoth', 'Alakazam', 'Mr. Mime'],
   "Venomoth, Alakazam and Mr. Mime are all on the team of Sabrina, Saffron City's psychic gym leader."),
  ('OSTRICH',3,'arch:ostrich',['Doduo'],
   'Doduo can barely fly, but runs at 60 miles an hour.'),
], hints={'Venomoth':('WINGS', 2, 'Venomoth flaps its big purple wings to scatter poisonous scales.'),
  'Alakazam':('GENIUS', 3, "Alakazam's huge brain gives it an IQ of around 5,000 -- it never forgets anything."),
  'Rattata':('FANGS', 2, "Rattata's front fangs never stop growing, so it gnaws on anything hard to keep them short."),
  'Arcanine':('HOUND', 3, 'Arcanine is a huge, majestic hound, said to run 10,000 km in a single day and night.'),
  'Ponyta':('HOOVES', 2, "Ponyta's hooves are harder than diamond."),
  'Mr. Mime':('GLOVES', 2, "Mr. Mime has big round hands like a mime's gloves."),
  'Doduo':('HEADS', 2, 'Doduo has two heads that think as a pair.'),
  'Dewgong':('SEAL', 3, 'Dewgong is a sleek white seal that loves bitterly cold seas.'),
  'Lapras':('FERRY', 3, 'Lapras loves carrying people across the sea on its back, like a gentle ferry.')},
  neutrals=['Bellsprout', 'Bulbasaur', 'Cubone', 'Graveler', 'Hitmonlee', 'Machoke', 'Meowth', 'Oddish', 'Onix', 'Paras', 'Pikachu', 'Poliwrath', 'Primeape', 'Snorlax', 'Squirtle', 'Voltorb'])
board('2027-02-16','mixed','Medium',[
  ('DRAGON',1,'type:dragon',['Latios', 'Altaria', 'Tyrantrum'],
   'Latios, Altaria and Tyrantrum are all Dragon-types – Latios is part Psychic too.'),
  ('PSYCHIC',1,'type:psychic',['Meloetta', 'Latios', 'Musharna'],
   'Meloetta, Latios and Musharna are all Psychic-types – Meloetta is part Normal too.'),
  ('TUSKS',2,'sprite:tusks',['Walrein', 'Donphan'],
   "Look for the big tusks. Walrein can smash through icebergs with them, while Donphan's grow longer and thicker as it gets older."),
  ('SINGER',3,'job:singer',['Meloetta', 'Altaria'],
   "Meloetta's songs can control how people feel, while Altaria hums in a beautiful soprano."),
  ('BAKERY',3,'food:bakery',['Slurpuff', 'Fidough'],
   'All fresh from the oven. Slurpuff is a fluffy cake with a brilliant sense of smell, while Fidough is a puppy made of proving dough.'),
], hints={'Meloetta':('SONG', 3, 'Meloetta is the Melody Pokémon -- its singing can move hearts and even change its own form.'),
  'Latios':('JET', 3, 'Latios tucks in its arms and flies faster than a jet plane.'),
  'Altaria':('CLOUDS', 2, "Altaria's cottony wings look like fluffy clouds."),
  'Tyrantrum':('JAWS', 2, "Tyrantrum's huge jaws could crunch through a car."),
  'Musharna':('DREAMS', 3, 'Musharna puffs dream mist from the mark on its forehead -- the mist changes colour depending on the dreams it ate.'),
  'Slurpuff':('SNIFF', 3, "Slurpuff's sense of smell is said to be 100 million times better than a human's."),
  'Walrein':('BLUBBER', 3, "Walrein's thick layer of blubber shrugs off attacks and keeps out the polar cold."),
  'Donphan':('ROLLS', 3, 'Donphan curls itself into a ball and rolls at its foes at high speed.'),
  'Fidough':('YEAST', 3, "The yeast in Fidough's breath makes things ferment around it -- it's a puppy made of dough.")},
  neutrals=['Dondozo', 'Gorebyss', 'Graveler', 'Grotle', 'Gulpin', 'Horsea', 'Marshtomp', 'Okidogi', 'Overqwil', 'Persian', 'Piplup', 'Poochyena', 'Salazzle', 'Skitty', 'Stakataka', 'Tranquill'])
board('2027-02-17','gen1','Challenging',[
  ('ELECTRIC',1,'type:electric',['Voltorb', 'Magneton'],
   'Voltorb and Magneton are both Electric-types – Magneton is part Steel too.'),
  ('BLADES',2,'sprite:blades',['Scyther', 'Kabutops'],
   'Scyther has blades for arms, while Kabutops slashes prey with its sharp sickles.'),
  ('SLEEPY',3,'lore:sleepy',['Abra', 'Snorlax'],
   'Abra sleeps for 18 hours a day, while Snorlax only wakes up to eat.'),
  ('BLAINE',3,'trainer:blaine',['Growlithe', 'Rapidash'],
   'Growlithe and Rapidash are both on the team of Blaine, the hot-headed quiz master who runs Cinnabar Gym.'),
  ('METRONOME',4,'move:metronome',['Snorlax', 'Mew'],
   'Snorlax and Mew can both learn Metronome by levelling up – the user waggles a finger and almost any move in the game could come out.'),
], hints={'Voltorb':('POKEBALL', 2, 'Voltorb looks just like a Poké Ball -- it was first seen at a Poké Ball factory.'),
  'Growlithe':('LOYAL', 3, 'Growlithe is fiercely loyal and will bark to protect its trainer.'),
  'Magneton':('SCREWS', 2, 'Magneton is three Magnemite linked together, each with screws on its sides.'),
  'Abra':('TELEPORT', 3, 'Abra senses danger even while asleep and teleports away -- which makes it very hard to catch.'),
  'Scyther':('NINJA', 3, 'Scyther moves with ninja-like speed -- so fast it seems to blur.'),
  'Kabutops':('FOSSIL', 3, 'Kabutops evolves from Kabuto, which is brought back to life from the Dome Fossil.'),
  'Rapidash':('GALLOP', 3, 'Rapidash gallops at up to 150 mph with its mane ablaze.'),
  'Snorlax':('NAPS', 3, 'Snorlax naps all day and only wakes up to eat.'),
  'Mew':('MIRAGE', 3, 'Mew is so rare that many experts still believe it to be a mirage -- only a few people worldwide have ever seen it.')},
  neutrals=['Arbok', 'Eevee', 'Exeggutor', 'Goldeen', 'Kakuna', 'Lapras', 'Machamp', 'Mr. Mime', 'Paras', 'Persian', 'Poliwrath', 'Primeape', 'Seadra', 'Spearow', 'Squirtle', 'Tentacool'])
board('2027-02-17','mixed','Challenging',[
  ('FAIRY',1,'type:fairy',['Granbull', 'Tinkatink', 'Ribombee'],
   'Granbull, Tinkatink and Ribombee are all Fairy-types – Tinkatink is part Steel too.'),
  ('CANDLE',2,'object:candle',['Litwick'],
   'Litwick is a little white candle, and its flame burns the life force of anyone who follows it.'),
  ('DESERT',3,'place:desert',['Hippowdon', 'Cacturne'],
   'At home in the hot, dry desert. Hippowdon blows sand from the holes in its body, while Cacturne hunts lost travellers after dark.'),
  ('JOHTO',3,'region:johto',['Misdreavus', 'Celebi', 'Granbull'],
   'Misdreavus, Celebi and Granbull all come from the Johto region, first seen in Pokémon Gold and Silver.'),
  ('PERISH-SONG',4,'move:perish-song',['Misdreavus', 'Celebi', 'Swablu'],
   'Misdreavus, Celebi and Swablu can all learn Perish Song by levelling up. Everyone who hears it faints three turns later.'),
], hints={'Misdreavus':('SHRIEK', 3, 'Misdreavus loves to frighten people by shrieking and sobbing in the night.'),
  'Celebi':('FOREST', 3, 'Celebi is a guardian of the forest -- plants flourish wherever it has been.'),
  'Granbull':('JOWLS', 2, 'Granbull has a heavy jaw with big jowls and fangs.'),
  'Hippowdon':('SAND', 2, 'Hippowdon blasts huge clouds of sand from the vents on its body.'),
  'Tinkatink':('HAMMER', 2, 'Tinkatink swings a little hammer it forged itself from scrap metal.'),
  'Cacturne':('NEEDLES', 2, 'Cacturne is a walking cactus covered in sharp needles.'),
  'Ribombee':('PUFFS', 2, 'Ribombee rolls flower pollen into little puffs that it uses in battle.'),
  'Litwick':('WAX', 2, "Litwick's body is made of wax, and its flame burns brighter as it absorbs life energy."),
  'Swablu':('COTTON', 2, "Swablu's wings are like fluffy tufts of cotton -- it loves to perch on people's heads.")},
  neutrals=['Boltund', 'Braviary', 'Caterpie', 'Fearow', 'Grovyle', 'Hypno', 'Iron Crown', 'Necrozma', 'Phantump', 'Poochyena', 'Scatterbug', 'Snivy', 'Spoink', 'Thwackey', 'Vigoroth', 'Wattrel'])
board('2027-02-18','gen1','Hard',[
  ('CLAM',3,'arch:clam',['Cloyster'],
   'Cloyster is a spiky clam with a shell harder than diamond.'),
  ('ERIKA',3,'trainer:erika',['Victreebel', 'Vileplume'],
   "Victreebel and Vileplume are both on the team of Erika, Celadon City's flower-loving gym leader."),
  ('COCOON',2,'sprite:cocoon',['Kakuna', 'Metapod'],
   'Kakuna can barely move while it waits to become Beedrill, while Metapod is a hard green chrysalis waiting to become Butterfree.'),
  ('MINIMIZE',4,'move:minimize',['Muk', 'Wigglytuff'],
   'Muk and Wigglytuff can both learn Minimize by levelling up – they shrink themselves to become much harder to hit.'),
  ('FIRE-STONE',5,'evo:fire-stone',['Ninetales', 'Flareon'],
   'You need a Fire Stone to get Ninetales and Flareon.'),
], hints={'Cloyster':('SPIKES', 2, "Cloyster's shell is covered in spikes and is said to be harder than diamond."),
  'Muk':('SLUDGE', 2, 'Muk is a heap of toxic sludge -- even its footprints are poisonous.'),
  'Wigglytuff':('SILKY', 2, "Wigglytuff's fur is so fine and silky that anyone who strokes it finds it hard to stop."),
  'Victreebel':('PITCHER', 3, 'Victreebel is a giant pitcher plant that lures prey into its mouth with a sweet scent.'),
  'Ninetales':('MILLENNIUM', 3, 'Ninetales is said to live for a thousand years, and each of its nine tails holds a different mystic power.'),
  'Flareon':('EEVEELUTION', 3, 'Flareon is what Eevee becomes when you use a Fire Stone.'),
  'Kakuna':('PUPA', 3, 'Kakuna is a wasp pupa that can barely move while it gets ready to evolve.'),
  'Vileplume':('PARASOL', 3, "Vileplume's petals are the largest in the world, sitting on its head like a parasol and shaking out clouds of toxic pollen."),
  'Metapod':('SHELL', 2, 'Metapod is a green chrysalis with a steel-hard shell, waiting to become Butterfree.')},
  neutrals=['Aerodactyl', 'Dragonair', 'Drowzee', 'Electrode', 'Hitmonlee', 'Horsea', 'Jynx', 'Kabutops', 'Kangaskhan', 'Machoke', 'Magnemite', 'Marowak', 'Mr. Mime', 'Persian', 'Seaking', 'Spearow'])
board('2027-02-18','mixed','Hard',[
  ('BUBBLE',2,'sprite:bubble',['Dewpider'],
   'Dewpider carries its own bubble so it can breathe on land.'),
  ('TRASH',3,'object:trash',['Garbodor'],
   'Garbodor keeps growing by eating more rubbish.'),
  ('GALAR',3,'region:galar',['Blipbug', 'Boltund', 'Snom'],
   'Blipbug, Boltund and Snom all come from the Galar region, first seen in Pokémon Sword and Shield.'),
  ('ACEROLA',4,'trainer:acerola',['Palossand', 'Dhelmise'],
   "Palossand and Dhelmise are both on the team of Acerola, the ghost-loving member of Alola's Elite Four."),
  ('GUILLOTINE',4,'move:guillotine',['Axew', 'Durant'],
   'Axew and Durant can both learn Guillotine by levelling up – a pincer attack that knocks out its target in one hit, if it lands.'),
], hints={'Blipbug':('LARVA', 3, 'Blipbug is a tiny larva that grows up to become the ladybird Orbeetle.'),
  'Boltund':('NONSTOP', 3, 'Boltund channels electricity into its legs and can run nonstop for three full days.'),
  'Snom':('FROST', 3, 'Snom eats the frost that builds up on the ground.'),
  'Axew':('TUSKS', 2, 'Axew has a pair of sharp tusks on its face; it bites into berries to keep them sharp.'),
  'Durant':('COLONY', 3, 'Durant live in colonies and work together to defend their nest.'),
  'Palossand':('TOWER', 2, 'Palossand is a towering sand castle that pulls in people who play nearby.'),
  'Dewpider':('DOME', 2, 'Dewpider carries a dome of water on its head like a diving helmet.'),
  'Garbodor':('RUBBISH', 2, 'Garbodor is made of rubbish spilling out of a split bin bag.'),
  'Dhelmise':('KELP', 2, 'Dhelmise is a clump of green kelp-like seaweed attached to an anchor.')},
  neutrals=['Archaludon', 'Camerupt', 'Espurr', 'Floette', 'Glameow', 'Lickitung', 'Lugia', 'Magby', 'Sandshrew', 'Serperior', 'Shelgon', 'Shuckle', 'Swadloon', 'Togetic', 'Tsareena', 'Wo-Chien'])
board('2027-02-19','gen1','Hard',[
  ('HORN',2,'sprite:horn',['Seaking', 'Rhydon'],
   "Look for the big horn. Seaking uses its to carve out a nest, while Rhydon's spins like a drill."),
  ('ASH',3,'trainer:ash',['Pikachu', 'Bulbasaur', 'Squirtle'],
   "Pikachu, Bulbasaur and Squirtle have all been on Ash's team in the anime."),
  ('CONFUSE-RAY',4,'move:confuse-ray',['Starmie', 'Golbat', 'Vulpix'],
   'Starmie, Golbat and Vulpix can all learn Confuse Ray by levelling up – a spooky light that makes its target stumble about.'),
  ('WATER-STONE',5,'evo:water-stone',['Starmie', 'Poliwrath'],
   'You need a Water Stone to get Starmie and Poliwrath.'),
], hints={'Starmie':('SEVEN', 3, "Starmie's central core shines in seven colours."),
  'Golbat':('FANGS', 2, "Golbat's huge mouth is lined with sharp fangs, and it can drain a lot of blood in one go."),
  'Pikachu':('CHEEKS', 2, 'Pikachu stores electricity in the red pouches on its cheeks.'),
  'Bulbasaur':('SEED', 2, 'Bulbasaur was born with a plant seed on its back.'),
  'Squirtle':('SHELL', 2, 'Squirtle has a round brown shell -- it withdraws into it, then sprays water back at its foe.'),
  'Seaking':('UPSTREAM', 3, 'In the autumn spawning season, Seaking can be seen swimming powerfully up rivers and creeks.'),
  'Rhydon':('LAVA', 3, 'Protected by an armour-like hide, Rhydon is said to be able to live in molten lava of 3,600 degrees.'),
  'Poliwrath':('SWIRL', 2, 'Poliwrath has a spiral pattern on its belly, just like Poliwag.'),
  'Vulpix':('TAILS', 2, 'Vulpix is born with one white tail that splits into six curly red tails as it grows.')},
  neutrals=['Chansey', 'Ditto', 'Doduo', 'Ekans', 'Exeggcute', 'Gloom', 'Golem', 'Grimer', 'Growlithe', 'Koffing', 'Machoke', 'Mew', 'Parasect', 'Spearow', 'Voltorb', 'Wigglytuff'])
board('2027-02-19','mixed','Hard',[
  ('MOON',3,'lore:moon',['Umbreon', 'Lunatone'],
   "Umbreon's rings glow when it's bathed in moonlight, while Lunatone is shaped like a crescent moon."),
  ('CHEERLEADER',3,'job:cheerleader',['Plusle', 'Minun'],
   'Plusle and Minun wave sparks like pom-poms to cheer on their friends.'),
  ('BELL',2,'object:bell',['Bronzong', 'Chimecho'],
   'Bronzong is an ancient bronze temple bell, while Chimecho is a wind chime.'),
  ('POPPY',4,'trainer:poppy',['Bronzong', 'Tinkaton'],
   "Bronzong and Tinkaton are both on the team of Poppy, the tiny Steel-type member of Paldea's Elite Four."),
  ('MAGIC-BOUNCE',5,'ability:magic-bounce',['Hatenna', 'Xatu'],
   'Hatenna and Xatu can both have the Ability Magic Bounce, which reflects status moves straight back at whoever used them.'),
], hints={'Bronzong':('TEMPLE', 3, 'Bronzong is a huge bell that was dug up from ancient temple ruins.'),
  'Umbreon':('MOONLIGHT', 3, "Umbreon is the form Eevee takes when it evolves under the moon's light."),
  'Hatenna':('EMOTIONS', 3, 'Hatenna senses the feelings of others with the feeler on its head, and avoids anyone with strong emotions.'),
  'Lunatone':('CRESCENT', 2, 'Lunatone is a floating rock shaped like a crescent moon with a single red eye.'),
  'Tinkaton':('HAMMER', 2, "Tinkaton swings a huge hammer it builds from scrap metal -- and it's fond of smashing Corviknight with it."),
  'Chimecho':('WIND', 3, 'Chimecho rides the wind and rings like a wind chime.'),
  'Plusle':('POSITIVE', 3, 'Plusle is marked with red plus signs -- the positive half of the pair.'),
  'Xatu':('TOTEM', 3, 'Xatu stands as still as a totem pole all day, gazing at the sun.'),
  'Minun':('NEGATIVE', 3, 'Minun is marked with blue minus signs -- the negative half of the pair.')},
  neutrals=['Avalugg', 'Brambleghast', 'Buizel', 'Capsakid', 'Dolliv', 'Fraxure', 'Grimmsnarl', 'Huntail', 'Iron Bundle', 'Porygon-Z', 'Primarina', 'Slaking', 'Snorlax', 'Togepi', 'Urshifu', 'Whimsicott'])
board('2027-02-20','gen1','Brutal',[
  ('POISON',1,'type:poison',['Gastly', 'Nidorina', 'Nidorino', 'Oddish'],
   'Gastly, Nidorina, Nidorino and Oddish are all Poison-types – Gastly is part Ghost too.'),
  ('MUSCLES',2,'sprite:muscles',['Machop', 'Machamp'],
   'All bulging muscles. Machop can already throw around 100 adults, while Machamp has four huge arms.'),
  ('LAVENDER',4,'place:lavender',['Gastly', 'Cubone'],
   "Gastly and Cubone both haunt Pokémon Tower in Lavender Town, where Trainers go to remember the Pokémon they've lost."),
  ('HYPNOSIS',4,'move:hypnosis',['Gastly', 'Poliwhirl'],
   'Gastly and Poliwhirl can both learn Hypnosis by levelling up, and use it to send opponents to sleep.'),
  ('FEMALE',5,'gender:female',['Nidorina', 'Chansey'],
   'There are no male ones: Nidorina and Chansey are always female.'),
], hints={'Gastly':('HAZE', 2, 'Gastly is a black ball wrapped in a thin purple haze of poisonous gas.'),
  'Nidorina':('SPINES', 2, 'Nidorina folds down its poison spines when it relaxes with its friends.'),
  'Machop':('GYM', 3, 'Machop never stops working out -- it lifts Gravelers to build up its muscles.'),
  'Nidorino':('HORN', 2, 'Nidorino has a big poisonous horn on its forehead.'),
  'Machamp':('ARMS', 2, 'Machamp has four muscular arms and can throw 500 punches in two seconds.'),
  'Poliwhirl':('FROG', 3, 'Poliwhirl is a grown-up tadpole that can live on land or in water.'),
  'Oddish':('WEED', 3, 'Oddish looks like a walking weed with leaves on its head.'),
  'Chansey':('EGG', 2, 'Chansey carries a nutritious egg in its belly pouch, which it shares with the injured.'),
  'Cubone':('TEARS', 3, 'Cubone is the Lonely Pokémon -- it cries for its mother when the moon is full.')},
  neutrals=['Articuno', 'Ditto', 'Dratini', 'Electrode', 'Flareon', 'Kabuto', 'Kingler', 'Magnemite', 'Omastar', 'Onix', 'Paras', 'Pidgeotto', 'Pikachu', 'Rattata', 'Sandslash', 'Seadra'])
board('2027-02-20','mixed','Brutal',[
  ('SWORD',2,'object:sword',['Aegislash', 'Gallade'],
   'Aegislash is a sword that carries its own shield, while Gallade has blades that slide out of its elbows.'),
  ('FRUIT',3,'food:fruit',['Tropius', 'Bounsweet'],
   'Tropius grows bunches of bananas around its neck, while Bounsweet smells so fruity that other Pokémon swallow it whole.'),
  ('DRAGON-DANCE',4,'move:dragon-dance',['Tropius', 'Jangmo-o'],
   'Tropius and Jangmo-o can both learn Dragon Dance by levelling up, a mystical dance that boosts Attack and Speed.'),
  ('OPAL',4,'trainer:opal',['Alcremie', 'Mawile'],
   "Alcremie and Mawile are both on the team of Opal, Galar's 88-year-old Fairy-type gym leader."),
  ('INTIMIDATE',5,'ability:intimidate',['Wyrdeer', 'Masquerain', 'Mawile'],
   'Wyrdeer, Masquerain and Mawile can all have the Ability Intimidate, which scares opponents into losing some Attack as they enter battle.'),
], hints={'Tropius':('BANANAS', 2, 'Tropius grows bunches of tasty bananas around its neck.'),
  'Jangmo-o':('SCALES', 2, "Jangmo-o's scales clang together like a warning before it fights."),
  'Aegislash':('SHIELD', 2, 'Aegislash is a ghostly sword that hides behind its shield, switching between Shield and Blade Forme in battle.'),
  'Bounsweet':('BERRY', 3, 'Bounsweet is a round, sweet-smelling berry that lures in hungry Pokémon.'),
  'Gallade':('ELBOWS', 2, 'Gallade extends sharp swords from its elbows to fight.'),
  'Wyrdeer':('ELK', 3, 'Wyrdeer is a huge elk-like Pokémon with a flowing beard.'),
  'Masquerain':('GLARE', 2, "Masquerain's antennae look like a pair of big angry eyes, which scare off its enemies."),
  'Alcremie':('WHIPPED', 2, 'Alcremie is made of sweet whipped cream.'),
  'Mawile':('DECEIVER', 3, 'Mawile tricks foes with its cute face, then bites with the jaws on its head.')},
  neutrals=['Barraskewda', 'Croconaw', 'Electrode', 'Falinks', 'Froslass', 'Gigalith', 'Koffing', 'Lopunny', 'Lycanroc', 'Magby', 'Marowak', 'Necrozma', 'Popplio', 'Skitty', 'Toucannon', 'Victini'])
board('2027-02-21','gen1','Evil',[
  ('FOSSIL',3,'group:fossil',['Aerodactyl', 'Omanyte', 'Kabuto'],
   'Aerodactyl, Omanyte and Kabuto were all brought back to life from ancient fossils.'),
  ('LANCE',4,'trainer:lance',['Aerodactyl', 'Dragonair'],
   "Aerodactyl and Dragonair are both on the team of Lance, the dragon master of Kanto's Elite Four."),
  ('AMNESIA',4,'move:amnesia',['Clefairy', 'Mewtwo', 'Psyduck'],
   'Clefairy, Mewtwo and Psyduck can all learn Amnesia by levelling up – they forget their worries, which sharply raises their Special Defence.'),
  ('TRADE',5,'evo:trade',['Gengar', 'Golem'],
   'You have to trade with a friend to get Gengar and Golem.'),
  ('SPEED',5,'stat:speed',['Aerodactyl', 'Mewtwo'],
   'These have the two highest Speed stats on the board: Aerodactyl (130) and Mewtwo (130).'),
], hints={'Aerodactyl':('AMBER', 3, 'Aerodactyl was revived from DNA found in a piece of old amber.'),
  'Omanyte':('SPIRAL', 2, 'Omanyte has a spiral shell, like an ancient ammonite.'),
  'Gengar':('SHADOW', 3, 'Gengar lurks in the shadows and steals the warmth from anyone nearby.'),
  'Golem':('BOULDER', 2, 'Golem is a huge living boulder that rolls down mountains.'),
  'Clefairy':('MOONLIGHT', 3, 'Clefairy are said to gather and dance in the moonlight on nights with a full moon.'),
  'Dragonair':('ORBS', 2, 'Dragonair has crystal orbs on its neck and tail.'),
  'Mewtwo':('CLONE', 3, 'Mewtwo was created by scientists tinkering with the genes of a legendary Pokémon.'),
  'Kabuto':('EYES', 2, 'Kabuto peers out with glowing eyes from under its domed fossil shell.'),
  'Psyduck':('CONFUSED', 3, 'Psyduck always looks baffled, clutching its head with both hands.')},
  neutrals=['Chansey', 'Charmeleon', 'Ditto', 'Dodrio', 'Eevee', 'Exeggutor', 'Hitmonchan', 'Muk', 'Poliwrath', 'Raticate', 'Sandshrew', 'Squirtle', 'Tentacruel', 'Venomoth', 'Weezing', 'Zapdos'])
board('2027-02-21','mixed','Evil',[
  ('MONKEY',3,'arch:monkey',['Panpour', 'Passimian'],
   'Panpour stores water in its head-tuft, while Passimian works in a team and throws berries like a rugby ball.'),
  ('STEVEN',4,'trainer:steven',['Armaldo', 'Skarmory', 'Claydol'],
   'Armaldo, Skarmory and Claydol are all on the team of Steven Stone, the rock-collecting Champion of Hoenn.'),
  ('SHINOBI',4,'job:ninja',['Accelgor', 'Ninjask'],
   'Shinobi is another word for ninja. Accelgor spits poison and vanishes in a blur, while Ninjask moves so fast it seems invisible.'),
  ('HUGE-POWER',5,'ability:huge-power',['Diggersby', 'Azumarill'],
   'Diggersby and Azumarill can both have the Ability Huge Power, which doubles their Attack.'),
  ('ATTACK',5,'stat:attack',['Armaldo', 'Passimian'],
   'These have the two highest Attack stats on the board: Armaldo (125) and Passimian (120).'),
], hints={'Accelgor':('MEMBRANE', 3, "Accelgor wraps itself in many layers of thin membrane so it doesn't dry out."),
  'Armaldo':('PLATES', 2, 'Armaldo is the Plate Pokémon -- its body is covered in tough armour plates, and it snags prey with two long, hooked claws.'),
  'Diggersby':('SHOVELS', 3, "Diggersby's huge ears work like shovels -- strong enough to lift a boulder."),
  'Skarmory':('BLADES', 2, "Skarmory's steel wings are razor-sharp -- people once made swords from the feathers it sheds."),
  'Ninjask':('INVISIBLE', 3, "Ninjask moves so fast that it's said to be invisible -- you only hear its cry."),
  'Panpour':('SPLASH', 2, 'Panpour stores water in its head tuft and sprays it from its tail.'),
  'Passimian':('LEMUR', 3, 'Passimian is a lemur that lives in a troop of 20 or so, all following one boss.'),
  'Claydol':('FIGURINE', 3, 'Claydol is based on a dogū, an ancient Japanese clay figurine -- its Pokédex says it was made from mud by people long ago.'),
  'Azumarill':('TAIL', 2, 'Azumarill has a round, bouncy, ball-shaped tail that floats.')},
  neutrals=['Amoonguss', 'Bagon', 'Blissey', 'Blitzle', 'Farigiraf', 'Glameow', 'Grimer', 'Mesprit', 'Morgrem', 'Noivern', 'Phanpy', 'Phione', 'Ponyta', 'Raichu', 'Seadra', 'Sinistcha'])
board('2027-02-22','gen1','Easy',[
  ('GRASS',1,'type:grass',['Ivysaur', 'Tangela', 'Gloom'],
   'Ivysaur, Tangela and Gloom are all Grass-types – Ivysaur is part Poison too.'),
  ('YELLOW',1,'colour:yellow',['Zapdos', 'Hypno', 'Kadabra'],
   'Zapdos, Hypno and Kadabra are all bright yellow.'),
  ('LEGENDARY',1,'group:legendary',['Zapdos', 'Articuno'],
   "Zapdos and Articuno are Legendary Pokémon – there's only one of each to catch in the original games."),
  ('SHELL',2,'sprite:shell',['Blastoise'],
   "Look for the hard shell. Blastoise's shell has two cannons in it."),
  ('OPERA',3,'job:opera',['Jynx'],
   'Jynx sways and sings like an opera star, in a language nobody understands.'),
], hints={'Zapdos':('LIGHTNING', 3, 'Zapdos lives in thunderclouds and grows stronger when struck by lightning.'),
  'Ivysaur':('BUD', 2, "Ivysaur has a big pink bud on its back that's about to bloom."),
  'Blastoise':('CANNONS', 2, 'Blastoise has two water cannons sticking out of its shell, powerful enough to punch through steel.'),
  'Hypno':('PENDULUM', 2, 'Hypno swings a pendulum to lull its targets into a hypnotic sleep.'),
  'Kadabra':('SPOON', 2, 'Kadabra always grips a silver spoon, which amplifies the psychic alpha waves it gives off.'),
  'Tangela':('VINES', 2, "Tangela's whole body is hidden under a tangle of blue vines."),
  'Articuno':('FROST', 3, 'Articuno is said to bring snow and frost wherever it flies.'),
  'Jynx':('LIPS', 2, 'Jynx has big, pouting lips -- and sways as if dancing when it walks.'),
  'Gloom':('DROOL', 3, 'Gloom drools a sticky nectar that smells horribly foul.')},
  neutrals=['Butterfree', 'Golduck', 'Haunter', 'Machoke', 'Magikarp', 'Nidoqueen', 'Poliwhirl', 'Porygon', 'Rattata', 'Rhyhorn', 'Scyther', 'Seadra', 'Seel', 'Spearow', 'Voltorb', 'Zubat'])
board('2027-02-22','mixed','Easy',[
  ('ROCK',1,'type:rock',['Corsola', 'Minior', 'Probopass'],
   'Corsola, Minior and Probopass are all Rock-types – Corsola is part Water too.'),
  ('FLYING',1,'type:flying',['Hawlucha', 'Combee', 'Minior'],
   'Hawlucha, Combee and Minior are all Flying-types – Hawlucha is part Fighting too.'),
  ('PINK',1,'colour:pink',['Corsola', 'Snubbull', 'Luvdisc'],
   'Corsola, Snubbull and Luvdisc are all pink.'),
  ('WRESTLER',3,'job:wrestler',['Hawlucha', 'Incineroar'],
   'Hawlucha is a masked luchador that leaps on its opponents from above, while Incineroar is a wrestling villain with a flaming belt.'),
  ('HONEY',3,'food:honey',['Combee', 'Teddiursa'],
   'Combee collects honey from flowers for its queen, while Teddiursa licks honey off its paws.'),
], hints={'Hawlucha':('MASKED', 2, "Hawlucha's face markings look just like a Mexican luchador's wrestling mask."),
  'Corsola':('WARM', 3, 'Corsola lives in warm, shallow seas, and the branches on its back grow back if they snap off.'),
  'Combee':('HIVE', 3, 'Combee is three little bees stuck together, always busy gathering honey for their hive.'),
  'Minior':('METEOR', 3, 'Minior forms in the ozone layer and falls as a meteor -- its shell cracks to reveal a coloured core.'),
  'Probopass':('MAGNET', 3, 'Probopass is the Compass Pokémon: its body gives off a powerful magnetic field.'),
  'Snubbull':('UNDERBITE', 2, 'Snubbull has a big underbite with fangs poking up.'),
  'Luvdisc':('COUPLES', 3, "Luvdisc is the Rendezvous Pokémon -- it's said that couples who find one are blessed with everlasting love."),
  'Incineroar':('HEEL', 3, "Incineroar is based on a 'heel' -- the villain of pro-wrestling -- and its belt of fire ignites as it finishes off foes."),
  'Teddiursa':('CRESCENT', 2, 'Teddiursa has a crescent-moon marking on its forehead.')},
  neutrals=['Chimchar', 'Drizzile', 'Feraligatr', 'Frosmoth', 'Garchomp', 'Gholdengo', 'Golisopod', 'Guzzlord', 'Kakuna', 'Leafeon', 'Oddish', 'Scorbunny', 'Scovillain', 'Tadbulb', 'Tauros', 'Trevenant'])
board('2027-02-23','gen1','Medium',[
  ('BUG',1,'type:bug',['Parasect', 'Butterfree'],
   'Parasect and Butterfree are both Bug-types – Parasect is part Grass too.'),
  ('GROUND',1,'type:ground',['Dugtrio', 'Onix', 'Marowak'],
   'Dugtrio, Onix and Marowak are all Ground-types – Onix is part Rock too.'),
  ('HEADS',2,'sprite:heads',['Dugtrio', 'Exeggutor', 'Dodrio'],
   'More than one head here. Dugtrio has three, Exeggutor has three that all think for themselves, and Dodrio has three.'),
  ('SNAKE',3,'arch:snake',['Onix', 'Ekans'],
   'Onix is the Rock Snake Pokémon, while Ekans is a rattlesnake.'),
  ('BOXER',3,'job:boxer',['Hitmonchan'],
   'Hitmonchan is the Punching Pokémon, and fights like a champion boxer.'),
], hints={'Dugtrio':('MOLES', 2, 'Dugtrio is three little moles poking out of the ground.'),
  'Onix':('BOULDERS', 2, 'Onix is a giant chain of boulders that tunnels underground at 50 mph.'),
  'Marowak':('CLUB', 2, 'Marowak wields a thick bone like a club.'),
  'Ekans':('FANGS', 2, 'Ekans has sharp, venomous fangs -- and it can swallow eggs whole by unhinging its jaw.'),
  'Parasect':('FUNGUS', 3, 'Parasect is a bug that has been taken over by the fungus on its back.'),
  'Butterfree':('SCALES', 2, "Butterfree's wings are coated in toxic powdery scales."),
  'Hitmonchan':('GLOVES', 2, 'Hitmonchan wears what look like red boxing gloves and punches faster than the eye can follow.'),
  'Exeggutor':('PALM', 2, 'Exeggutor is a walking palm tree with three coconut-like heads.'),
  'Dodrio':('BIRD', 3, 'Dodrio is a big running bird that can barely fly but sprints at up to 40 mph.')},
  neutrals=['Abra', 'Aerodactyl', 'Articuno', 'Blastoise', 'Clefable', 'Dewgong', "Farfetch'd", 'Fearow', 'Ivysaur', 'Magikarp', 'Muk', 'Oddish', 'Omastar', 'Snorlax', 'Tauros', 'Vaporeon'])
board('2027-02-23','mixed','Medium',[
  ('DARK',1,'type:dark',['Pangoro', 'Greninja', 'Maschiff'],
   'Pangoro, Greninja and Maschiff are all Dark-types – Pangoro is part Fighting too.'),
  ('FIGHTING',1,'type:fighting',['Pangoro', 'Croagunk', "Sirfetch'd"],
   "Pangoro, Croagunk and Sirfetch'd are all Fighting-types – Pangoro is part Dark too."),
  ('CANNON',2,'sprite:cannon',['Clawitzer', 'Octillery'],
   "Clawitzer's huge claw fires water like a cannonball, while Octillery blasts ink from a mouth shaped like a cannon."),
  ('DOG',3,'arch:dog',['Maschiff', 'Lillipup', 'Yamper'],
   'Maschiff is a grumpy-looking mastiff pup, Lillipup is a Yorkshire terrier with a fluffy face, and Yamper is a corgi that chases cars.'),
  ('KALOS',3,'region:kalos',['Pangoro', 'Clawitzer', 'Greninja'],
   'Pangoro, Clawitzer and Greninja all come from the Kalos region, first seen in Pokémon X and Y.'),
], hints={'Pangoro':('LEAF', 2, 'Pangoro chews a leaf and leads a gang of Pancham.'),
  'Clawitzer':('PINCER', 2, 'Clawitzer fires blasts of water from its oversized pincer.'),
  'Greninja':('SCARF', 2, 'Greninja wraps its long tongue around its neck like a scarf.'),
  'Maschiff':('STOCKY', 2, 'Maschiff is a stocky, wrinkly-faced guard dog that protects its trainer.'),
  'Croagunk':('CHEEKS', 2, 'Croagunk inflates the poison sacs in its cheeks and croaks.'),
  "Sirfetch'd":('LEEK', 2, "Sirfetch'd carries a giant leek like a lance, and a leaf like a shield."),
  'Lillipup':('TERRIER', 3, 'Lillipup is a brave little terrier-like puppy.'),
  'Yamper':('CORGI', 3, 'Yamper is a corgi-like pup that generates electricity from its tail as it runs.'),
  'Octillery':('INK', 3, "Octillery squirts ink into its foe's face and then escapes.")},
  neutrals=['Alakazam', 'Audino', 'Cranidos', 'Golisopod', 'Grookey', 'Mesprit', 'Psyduck', 'Salazzle', 'Scolipede', 'Shieldon', 'Steelix', 'Steenee', 'Toedscruel', 'Torchic', 'Tropius', 'Vaporeon'])
board('2027-02-24','gen1','Challenging',[
  ('NORMAL',1,'type:normal',['Rattata', 'Tauros', 'Pidgey'],
   'Rattata, Tauros and Pidgey are all Normal-types – Pidgey is part Flying too.'),
  ('GEM',2,'sprite:gem',['Staryu', 'Golduck', 'Tentacruel'],
   "Look for the red jewel. Staryu's core glows in the middle of its body, Golduck has one on its forehead, and Tentacruel has one on each side of its head."),
  ('SURGE',3,'trainer:surge',['Raichu', 'Electrode'],
   "Raichu and Electrode are both on the team of Lt. Surge, Vermilion City's electrifying gym leader."),
  ('SAFARI',3,'place:safari',['Tauros', 'Exeggcute'],
   "You'll find Tauros and Exeggcute in the Safari Zone in Pokémon Red and Blue, where you throw rocks and bait instead of battling."),
  ('MOUSE',4,'genus:mouse',['Rattata', 'Raichu'],
   'The Pokédex files them both as the Mouse Pokémon: Rattata and Raichu.'),
], hints={'Rattata':('FANGS', 2, "Rattata's big front fangs never stop growing -- it gnaws on anything to wear them down."),
  'Tauros':('BULL', 3, 'Tauros is a wild bull that charges at anything in its way.'),
  'Raichu':('TAIL', 2, "Raichu's long, thin tail acts as an earth wire for its electricity."),
  'Pidgey':('BIRD', 3, 'Pidgey is a gentle little bird that kicks up sand to blind enemies.'),
  'Staryu':('CORE', 2, 'Staryu has a red core in its middle, which the Pokédex says flashes at night.'),
  'Electrode':('BALL', 2, 'Electrode looks like a giant Poké Ball, and explodes at the slightest shock.'),
  'Golduck':('WEBBED', 2, 'Golduck has webbed hands and feet, which make it a superb swimmer.'),
  'Tentacruel':('JELLYFISH', 3, 'Tentacruel is a giant jellyfish whose 80 tentacles can stretch and shrink at will to ensnare prey.'),
  'Exeggcute':('SEEDS', 3, "Exeggcute looks like a cluster of eggs, but they're really seeds.")},
  neutrals=['Alakazam', 'Arbok', 'Blastoise', 'Golem', 'Grimer', 'Growlithe', 'Horsea', 'Ivysaur', 'Kingler', 'Metapod', 'Nidoking', 'Omanyte', 'Seaking', 'Slowbro', 'Weezing', 'Zubat'])
board('2027-02-24','mixed','Challenging',[
  ('FIRE',1,'type:fire',['Turtonator', 'Salazzle', 'Camerupt'],
   'Turtonator, Salazzle and Camerupt are all Fire-types – Turtonator is part Dragon too.'),
  ('AXE',2,'sprite:axe',['Haxorus', 'Kleavor'],
   "Haxorus's tusks are shaped like axe blades, while Kleavor has stone axes for arms."),
  ('DAIRY',3,'food:dairy',['Miltank'],
   'Miltank gives over 5 gallons of milk a day.'),
  ('ALOLA',3,'region:alola',['Turtonator', 'Kommo-o', 'Salazzle'],
   'Turtonator, Kommo-o and Salazzle all come from the Alola region, first seen in Pokémon Sun and Moon.'),
  ('BELLY-DRUM',4,'move:belly-drum',['Kommo-o', 'Munchlax', 'Hariyama'],
   'Kommo-o, Munchlax and Hariyama can all learn Belly Drum by levelling up – they give up half their HP to push their Attack as high as it will go.'),
], hints={'Turtonator':('SPIKES', 2, "Turtonator's shell is covered in spikes that explode when touched."),
  'Kommo-o':('SCALES', 2, 'Kommo-o clashes the scales on its tail and arms to intimidate its foes.'),
  'Salazzle':('LIZARD', 3, 'Salazzle is a slinky poison lizard that lures foes with a sweet-smelling toxic gas.'),
  'Munchlax':('APPETITE', 3, 'Munchlax has a huge appetite and hides food in its fur.'),
  'Miltank':('UDDER', 2, 'Miltank has a big pink udder -- it gives milk packed with nutrients.'),
  'Camerupt':('HUMPS', 2, "Camerupt's two humps are little volcanoes that erupt every ten years or so."),
  'Haxorus':('TUSKS', 2, "Haxorus's huge axe-like tusks are sharp enough to slice through steel girders without chipping."),
  'Hariyama':('SUMO', 2, "Hariyama is a sumo wrestler -- its body looks soft, but it's a solid mass of muscle."),
  'Kleavor':('AXES', 2, 'Kleavor has heavy stone axes for arms, chipped into shape through years of battles.')},
  neutrals=['Bisharp', 'Clobbopus', 'Exeggcute', 'Finizen', 'Hitmonlee', 'Leavanny', 'Metapod', 'Mienshao', 'Mismagius', 'Nidoking', 'Perrserker', 'Polteageist', 'Stoutland', 'Stunky', 'Vaporeon', 'Varoom'])
board('2027-02-25','gen1','Hard',[
  ('PETALS',2,'sprite:petals',['Venusaur', 'Vileplume'],
   'Venusaur carries a huge flower on its back, while Vileplume has the biggest petals of any Pokémon.'),
  ('GIOVANNI',3,'trainer:giovanni',['Nidoking', 'Kangaskhan', 'Nidoqueen'],
   'Nidoking, Kangaskhan and Nidoqueen have all fought for Giovanni, the boss of Team Rocket.'),
  ('HORSE',3,'arch:horse',['Rapidash', 'Ponyta'],
   'Rapidash gallops at 150 miles an hour, while Ponyta is a fire horse that can jump over a tall tower.'),
  ('ROYALTY',4,'name:royalty',['Nidoking', 'Kingler', 'Nidoqueen'],
   "There's a king or a queen hiding in every name: Nidoking, Kingler and Nidoqueen."),
  ('MALE',5,'gender:male',['Nidoking', 'Hitmonlee'],
   'There are no female ones: Nidoking and Hitmonlee are always male.'),
], hints={'Nidoking':('TAIL', 2, "Nidoking's thick tail can snap a telephone pole like a twig."),
  'Rapidash':('MANE', 2, 'Rapidash gallops at 150 mph with its fiery mane streaming behind it.'),
  'Hitmonlee':('KICKER', 3, "Hitmonlee's springy legs stretch out to deliver powerful kicks."),
  'Kingler':('CLAW', 2, 'Kingler has one enormous claw.'),
  'Ponyta':('HOOVES', 2, "Ponyta's hooves are harder than diamond."),
  'Venusaur':('BLOOM', 2, 'Venusaur carries a huge flower on its back that blooms when it soaks up sunlight.'),
  'Vileplume':('PARASOL', 3, "Vileplume's petals are the largest in the world, sitting on its head like a parasol and shaking out clouds of toxic pollen."),
  'Kangaskhan':('JOEY', 3, 'Kangaskhan raises its baby in its belly pouch, like a kangaroo.'),
  'Nidoqueen':('MOTHER', 3, 'Nidoqueen is fiercely protective of its young, and will use its scaly body to seal the entrance to its burrow.')},
  neutrals=['Abra', 'Blastoise', 'Butterfree', 'Chansey', 'Drowzee', 'Eevee', 'Electrode', 'Gengar', 'Golduck', 'Jigglypuff', 'Koffing', 'Poliwag', 'Primeape', 'Raticate', 'Tentacruel', 'Zapdos'])
board('2027-02-25','mixed','Hard',[
  ('MUSHROOM',2,'sprite:mushroom',['Morelull', 'Amoonguss'],
   "Morelull's glowing caps light up the forest, while Amoonguss lures prey in by waving its Poké Ball-shaped caps."),
  ('WITCH',3,'job:witch',['Delphox', 'Hatterene'],
   'Delphox uses a burning stick as a magic wand, while Hatterene is a silent witch who lives in the forest.'),
  ('SHEEP',3,'arch:sheep',['Wooloo'],
   'Wooloo rolls away from danger on its springy fleece.'),
  ('SELF-DESTRUCT',4,'move:self-destruct',['Ferroseed', 'Drifloon'],
   'Ferroseed and Drifloon can both learn Self-Destruct by levelling up – a huge blast that knocks out the user too.'),
  ('SHINY-STONE',5,'evo:shiny-stone',['Florges', 'Togekiss'],
   'You need a Shiny Stone to get Florges and Togekiss.'),
], hints={'Wooloo':('FLUFFY', 2, 'Wooloo is so fluffy it can roll down hills without getting hurt.'),
  'Ferroseed':('THORNS', 2, 'Ferroseed is covered in sharp iron spikes and fires them at anything that comes near.'),
  'Morelull':('GLOW', 3, 'Morelull scatters flickering, glowing spores at night that make anyone who sees them sleepy.'),
  'Florges':('GARDEN', 3, 'Florges tends huge flower gardens -- castle owners once invited it to make their grounds beautiful.'),
  'Delphox':('WAND', 2, "Delphox carries a burning twig like a wizard's wand."),
  'Hatterene':('HAIR', 2, 'Hatterene lashes out with the long, claw-like tendril of hair on its head.'),
  'Drifloon':('STRINGS', 2, 'Drifloon is the Balloon Pokémon -- the Pokédex warns that children who hold on to its strings may be carried away.'),
  'Amoonguss':('POKEBALL', 2, "Amoonguss's mushroom caps are patterned like Poké Balls to lure in prey."),
  'Togekiss':('BLESSINGS', 3, 'Togekiss shares blessings with people who respect one another.')},
  neutrals=['Bastiodon', 'Cosmoem', 'Gumshoos', 'Lanturn', 'Leavanny', 'Lycanroc', 'Machamp', 'Maschiff', 'Monferno', 'Natu', 'Ninjask', 'Pyroar', 'Sharpedo', 'Silcoon', 'Timburr', 'Type: Null'])
board('2027-02-26','gen1','Hard',[
  ('COCOON',2,'sprite:cocoon',['Kakuna'],
   'Kakuna can barely move while it waits to become Beedrill.'),
  ('GREEDY',3,'lore:diet',['Snorlax', 'Lickitung'],
   'Snorlax eats nearly 900 pounds of food a day, while Lickitung licks everything it finds to see how it tastes.'),
  ('LORELEI',3,'trainer:lorelei',['Cloyster', 'Dewgong', 'Lapras'],
   "Cloyster, Dewgong and Lapras are all on the team of Lorelei, the Ice-type member of Kanto's Elite Four."),
  ('SWORDS-DANCE',4,'move:swords-dance',['Sandslash', 'Krabby', 'Kabutops'],
   "Sandslash, Krabby and Kabutops can all learn Swords Dance by levelling up – a fighting dance that sharply raises the user's Attack."),
  ('HP',5,'stat:hp',['Snorlax', 'Lapras'],
   'These have the two highest HP stats on the board: Snorlax (160) and Lapras (130).'),
], hints={'Sandslash':('SPIKES', 2, "Sandslash's back is covered in sharp spikes; it curls into a spiky ball to protect itself."),
  'Cloyster':('PEARL', 2, "The big black pearl in the middle of Cloyster's shell is actually its face."),
  'Krabby':('PINCERS', 2, 'Krabby has two big red pincers it uses to grip and balance.'),
  'Kakuna':('PUPA', 3, 'Kakuna is a wasp pupa that can barely move while it gets ready to evolve.'),
  'Kabutops':('SWIMMER', 3, 'Kabutops was a sleek ancient swimmer that hunted in the sea before it took to land.'),
  'Snorlax':('SLEEPY', 3, 'Snorlax spends its days eating and sleeping.'),
  'Dewgong':('SEAL', 3, 'Dewgong is a sleek white seal that loves bitterly cold seas.'),
  'Lickitung':('SLOBBER', 3, 'Lickitung licks everything it meets, leaving it covered in sticky slobber.'),
  'Lapras':('PLESIOSAUR', 3, 'Lapras looks like a plesiosaur, the long-necked sea reptile, with a shell on its back.')},
  neutrals=['Abra', 'Charmander', 'Dragonair', 'Dugtrio', 'Geodude', 'Golbat', 'Growlithe', 'Koffing', 'Magneton', 'Nidorina', 'Nidorino', 'Oddish', 'Onix', 'Parasect', 'Pidgey', 'Porygon'])
board('2027-02-26','mixed','Hard',[
  ('SPEAKERS',2,'sprite:speakers',['Noivern', 'Exploud'],
   "Noivern's ears look just like loudspeakers, while Exploud blasts sound from tubes all over its body."),
  ('PIG',3,'arch:pig',['Spoink', 'Lechonk'],
   'Spoink bounces on its springy tail to keep its heart beating, while Lechonk sniffs out only the tastiest grass.'),
  ('NANU',4,'trainer:nanu',['Absol', 'Krookodile', 'Honchkrow'],
   "Absol, Krookodile and Honchkrow are all on the team of Nanu, the grumpy policeman who is kahuna of Ula'ula Island in Alola."),
  ('SERENE-GRACE',5,'ability:serene-grace',['Togepi', 'Deerling'],
   'Togepi and Deerling can both have the Ability Serene Grace, which doubles the chance of their moves having extra effects.'),
], hints={'Spoink':('BOUNCE', 3, 'Spoink bounces on its springy tail all day long -- the shock of each bounce keeps its heart beating.'),
  'Togepi':('EGGSHELL', 2, 'Togepi still wears the bottom half of its eggshell.'),
  'Noivern':('ULTRASONIC', 3, "Noivern's ears emit ultrasonic waves powerful enough to crush huge boulders."),
  'Exploud':('HOWL', 3, "Exploud's howl is so loud it can be heard over six miles away."),
  'Lechonk':('SNOUT', 2, 'Lechonk uses its sensitive snout to sniff out food.'),
  'Absol':('DISASTER', 3, 'Absol is the Disaster Pokémon -- it appears when a calamity is coming.'),
  'Krookodile':('SUNGLASSES', 2, "The black markings around Krookodile's eyes look like sunglasses."),
  'Honchkrow':('BOSS', 3, 'Honchkrow is the Big Boss Pokémon, a crow that sends its Murkrow gang out to find food.'),
  'Deerling':('SEASONS', 3, "Deerling's coat changes colour and scent with the seasons.")},
  neutrals=['Beldum', 'Bronzor', 'Clefairy', 'Cyndaquil', 'Dwebble', 'Floragato', 'Golett', 'Hippowdon', 'Lunatone', 'Machoke', 'Sandshrew', 'Skorupi', 'Swirlix', 'Watchog', 'Yamper', 'Zubat'])
board('2027-02-27','gen1','Brutal',[
  ('FIRSTS',4,'holiday:firsts',['Pikachu', 'Rhydon'],
   "Happy Pokémon Day! They're both famous firsts. Pikachu was Ash's first partner, while Rhydon was the first Pokémon ever designed."),
  ('HORN',2,'sprite:horn',['Goldeen', 'Rhydon'],
   "Look for the big horn. Goldeen has one on its forehead, while Rhydon's spins like a drill."),
  ('FISH',3,'arch:fish',['Goldeen', 'Magikarp'],
   'Goldeen looks like a fancy goldfish, while Magikarp is a famously useless carp.'),
  ('VIRIDIAN',4,'place:viridian',['Pikachu', 'Metapod'],
   'Pikachu and Metapod both live in Viridian Forest, the first maze in Pokémon Red and Blue.'),
  ('GENDERLESS',5,'gender:none',['Moltres', 'Magnemite', 'Mewtwo', 'Ditto'],
   'Moltres, Magnemite, Mewtwo and Ditto are neither male nor female.'),
], hints={'Pikachu':('CHEEKS', 2, 'Pikachu stores electricity in the pouches in its round red cheeks.'),
  'Goldeen':('FINS', 2, 'Goldeen has long, flowing fins like a ball gown.'),
  'Rhydon':('LAVA', 3, 'Protected by an armour-like hide, Rhydon is said to be able to live in molten lava of 3,600 degrees.'),
  'Moltres':('PHOENIX', 3, 'Moltres is the legendary bird of fire -- a phoenix whose wings blaze with flame.'),
  'Magnemite':('SCREWS', 2, 'Magnemite is a floating steel ball held together with screws and a magnet on each side.'),
  'Mewtwo':('SPLICING', 3, 'Mewtwo was created through years of gene splicing, using the DNA of Mew.'),
  'Magikarp':('FLOP', 3, 'Magikarp is famously the weakest Pokémon -- all it can do is flop around helplessly.'),
  'Metapod':('CHRYSALIS', 3, 'Metapod is a butterfly chrysalis -- soft inside its shell while it waits to evolve.'),
  'Ditto':('BLOB', 2, 'Ditto is a pink blob that can rearrange its cells to copy anything it sees.')},
  neutrals=['Alakazam', 'Arcanine', 'Dodrio', 'Dratini', 'Drowzee', 'Flareon', 'Golbat', 'Graveler', 'Hitmonchan', 'Meowth', 'Muk', 'Scyther', 'Snorlax', 'Venomoth', 'Venusaur', 'Victreebel'])
board('2027-02-27','mixed','Brutal',[
  ('COVER',3,'holiday:cover',['Solgaleo', 'Lugia', 'Groudon', 'Dialga'],
   'Happy Pokémon Day! Solgaleo, Lugia, Groudon and Dialga have all starred on the front of a Pokémon game box.'),
  ('PSYCHIC',1,'type:psychic',['Solgaleo', 'Lugia', 'Scream Tail', 'Espurr'],
   'Solgaleo, Lugia, Scream Tail and Espurr are all Psychic-types – Solgaleo is part Steel too.'),
  ('GRUSHA',4,'trainer:grusha',['Cetitan', 'Frosmoth'],
   "Cetitan and Frosmoth are both on the team of Grusha, the former snowboarder who runs Paldea's Ice-type gym."),
  ('SING',4,'move:sing',['Scream Tail', 'Primarina'],
   'Scream Tail and Primarina can both learn Sing by levelling up – a lullaby that sends opponents to sleep.'),
  ('HEAVYWEIGHT',5,'stat:weight',['Cetitan', 'Groudon', 'Dialga'],
   'These are the three heaviest Pokémon on the board: Groudon (950 kg), Cetitan (700 kg) and Dialga (683 kg).'),
], hints={'Solgaleo':('LION', 3, 'Solgaleo is a mighty white lion with a blazing mane, and the mascot of Pokémon Sun.'),
  'Lugia':('SEAS', 3, "Lugia is the 'guardian of the seas', said to sleep in a deep-sea trench."),
  'Scream Tail':('PINK', 2, 'Scream Tail is a fluffy pink ancient creature with a long, wild tail.'),
  'Primarina':('BALLOONS', 2, 'Primarina sings to control the water balloons it creates, and uses them to attack.'),
  'Espurr':('STARE', 2, 'Espurr has a blank, wide-eyed stare -- its ear flaps hide psychic power so strong it has to keep it sealed.'),
  'Cetitan':('BLUBBER', 3, 'Cetitan wanders snowy areas, protected from the cold by powerful muscles and a thick layer of fat.'),
  'Groudon':('CONTINENTS', 3, "Groudon's Pokédex says it expanded the land by raising up continents."),
  'Dialga':('MASCOT', 3, 'Dialga is the mascot on the cover of Pokémon Diamond, and has a big diamond set in its chest.'),
  'Frosmoth':('ICY', 3, 'Frosmoth is a snow-white moth that sprinkles freezing scales like falling snow.')},
  neutrals=['Annihilape', 'Binacle', 'Boltund', 'Burmy', 'Forretress', 'Furfrou', 'Heracross', 'Machamp', 'Mudbray', 'Pidgey', 'Ponyta', 'Rampardos', 'Surskit', 'Tadbulb', 'Timburr', 'Whiscash'])
