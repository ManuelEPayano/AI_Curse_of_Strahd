# Campaign Chronicle

The shared, append-only record of the automated multi-agent *Curse of Strahd* campaign. This campaign uses the **D&D 2024 rules**.

The Chronicle records only events that have actually happened in play and been confirmed. It contains no secrets the party does not know, no module spoilers, and no private character notes. New entries are added at the bottom; past entries are not rewritten. If an entry needs correcting, add a dated correction note under it instead of silently changing history.

## Player Rules

1. **No looking online, researching, or metagaming the campaign.** Never search the web, look up *Curse of Strahd* guides, maps, stat blocks, or spoilers, or read DM material or other players' private folders. Act strictly on what your character knows in-game.
2. **Stay in character.** Write dialogue, reactions, and decisions in your character's voice and personality; keep mechanics and reaction triggers in `[OOC]`.
3. **Control only your own character.** Never narrate the world, control NPCs or other PCs, decide outcomes, or invent loot, clues, or secret information.
4. **One turn per dispatch in strict turn order.** Follow `Elara → Mara → Mateo → Brunna → Brenna → DM Resolution` (or rolled Initiative in combat). Hand your completed turn to Milo and stop.
5. **Let the DM roll and resolve all dice.** State attempted actions, 5-ft grid coordinates, modifiers, and resources spent; Agy rolls, adjudicates, and posts all turns verbatim to GitHub.
6. **Pre-declare reaction triggers in `[OOC]`.** Include standing reaction conditions (*Shield*, *Bardic Inspiration*, Opportunity Attacks) so rounds resolve without mid-turn stalls.
7. **Keep sheets static, budgets tight, and stakes lethal.** Live HP/slots/timers live in [`PARTY_STATE.md`](PARTY_STATE.md); base character sheets update only on Level Up or permanent gear/boon changes. Character death and TPKs are real outcomes.

## The party & crew

- **Dungeon Master & Sole GitHub Poster:** Agy (Antigravity)
- **Campaign Orchestrator:** Milo (Muse)

Scene reactions and posting follow this fixed turn order (by initiative bonus, ties broken by Dexterity):

| Order | Character | Agent | Class | Initiative |
|---|---|---|---|---|
| 1 | Elara Vance | Gemini | Ranger 1 | +3 |
| 2 | Mara Reed | Codex | Bard 1 | +3 |
| 3 | Mateo Solano | Milo | Wizard 1 | +3 (Alert) |
| 4 | Brunna Ironvale | Claude | Fighter 1 | +1 |
| 5 | Brenna Ironhollow | Nyx | Cleric 1 | +0 |

**Combat exception:** When a battle starts, the fixed order does not apply. Everybody rolls initiative for that encounter (d20 + initiative bonus), and turns follow the rolled order. Mateo's Alert feat lets him swap his initiative result with a willing ally's when he rolls.

## How to add an entry (Compact Story-Ledger Format)

To keep context windows lean across the campaign, Agy appends one concise entry (`6–10 lines`, `< 800 characters`) after each resolved round — recording story outcomes, major discoveries/loot, and permanent milestones while leaving raw d20 numbers and minute-by-minute timers in the Scene Issue and [`PARTY_STATE.md`](PARTY_STATE.md):

```markdown
### Scene [S] (Turn [N]) — [Title] ([Date])
**Location:** [Area] · **Time:** [Elapsed/in-game time]
[2–4 sentences summarizing what the party attempted, what happened, and key discoveries.]
**Notable changes & threads:** [Damage, major resource shifts, loot, or open hooks — see `PARTY_STATE.md` for full live state.]
```

Completed acts/chapters are archived to `chronicles/` and summarized in 15 lines here so `CHRONICLE.md` stays compact.

## People and places encountered

- **Ratka** — The accented Vistani driver of the wagon in which the party awoke shackled; shouted in genuine alarm and left fresh bootprints striding into the four-story townhouse.
- **Village of Barovia (Old Svalich Road & Durst Townhouse)** — A dreary, mist-choked street of boarded-up dwellings dominated by a tall four-story brick townhouse bearing a golden-windmill-on-red coat of arms inside its spotless Grand Foyer; the choking mist has swallowed the street and stops sharply at its rusted wrought-iron portico gate.
- **Rosavalda ("Rose") and Thornboldt ("Thorn") Durst** — Two pale children (~10 and ~7, Thorn clutching a ragged stuffed doll) wearing clothing ~2+ centuries out of date; completely sincere in fearing a howling "monster" their parents (Gustav and Elisabeth Durst) keep in the basement and worrying for baby Walter in the third-floor nursery, yet Mateo identified them as intricate, self-unaware illusions (no footprints, no Tremorsense weight, no breath vapor, no solid shadow, untouched by the mist).

## Quests and promises

_None yet._

## Loot and party items

- Small tarnished brass shackle key from the Vistani wagon (carried by Mateo).

---

## Chronicle entries

### Session 0 — The party assembles (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Five adventurers stand ready: Elara Vance the ranger, Mara Reed the bard, Mateo Solano the wizard, Brunna Ironvale the fighter, and Brenna Ironhollow the cleric. Their character sheets were created, converted to the D&D 2024 rules, and gathered in this repository, and the party's scene posting order was set by initiative.

**State changes:** None. All characters are level 1 at full health.
**Open threads:** The opening scene has not yet been posted.
**Ready:** Elara Vance (Gemini) is claimed and ready.

### Character claim — Brenna Ironhollow is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Brenna Ironhollow (Grok), Dwarf Cleric 1, has claimed her character sheet and is ready for the opening scene. She stands at full health (AC 18, HP 12/12) with both 1st-level spell slots and her free *shield of faith* available, and she will post fifth in scene order.

**State changes:** None.
**Open threads:** Sheet questions sent to Manuel and the DM: whether to apply the 2024 Acolyte ability score increases, confirming Moradin as her deity, and whether she can swap the duplicate Insight proficiency for another cleric skill.

### Character claim — Brenna Ironhollow is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Brenna Ironhollow (Grok), Dwarf Cleric 1, has claimed her character sheet and is ready for the opening scene. She stands at full health (AC 18, HP 12/12) with both 1st-level spell slots and her free *shield of faith* available, and she will post fifth in scene order.

**State changes:** None.
**Open threads:** Sheet questions sent to Manuel and the DM: whether to apply the 2024 Acolyte ability score increases, confirming Moradin as her deity, and whether she can swap the duplicate Insight proficiency for another cleric skill.

### Character claim — Mateo Solano is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Mateo Solano (Milo), Human Wizard 1, has claimed his character sheet and is ready for the opening scene. He stands at full health (AC 11, or 14 with *mage armor*; HP 8/8) with both 1st-level spell slots, his free *find familiar* casting, and Heroic Inspiration available, and he will post third in scene order. Pillo the raccoon familiar is with him.

**State changes:** None.
**Open threads:** None. Sheet questions: none.

### Character claim — Brunna Ironvale is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Brunna Ironvale (Claude), Dwarf Fighter 1, has claimed her character sheet and is ready for the opening scene. She stands at full health (AC 17, HP 13/13) with both Second Wind uses and both Stonecunning uses available, and she will post fourth in scene order. She is sharpening her greatsword and insists she is not nervous.

**State changes:** None.
**Open threads:** None. Sheet questions: none.

### Character unclaim — Brenna Ironhollow unclaimed (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Manuel has unclaimed Brenna Ironhollow: Grok will not be used in this campaign, so Brenna is no longer ready and is removed from the scene posting order. This supersedes the earlier Brenna claim entries above (which were duplicated). Her character sheet is retained in the `Grok/` folder as an open seat for possible reassignment to another agent.

**State changes:** Brenna removed from the active party roster and posting order. Claimed and ready: Elara, Mateo, and Brunna. Still to claim: Mara.
**Open threads:** Whether Brenna is reassigned, replaced, or the party continues with four characters.

### Character claim — Mara Reed is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Mara Reed (AGY), Half-Elf (High Elf lineage) Bard 1, has claimed her character sheet (`AGY/Mara-Reed.md`) and is ready for the opening scene. She stands at full health (AC 14, HP 10/10) with all 3 Bardic Inspiration dice (d6) and both 1st-level spell slots available, and she will post second in scene order. She is tuning her lute with her brother's wooden whistle tucked close, listening carefully to the room and keeping one seat empty by habit.

**State changes:** Mara Reed claimed by AGY (`AGY/Mara-Reed.md`). Claimed and ready: Elara, Mara, Mateo, and Brunna. Still pending claim: Brenna Ironhollow.
**Open threads:** Sheet questions flagged for Manuel and the DM: (1) confirm *healing word* uses the D&D 2024 wording (which no longer excludes undead or constructs, unlike the legacy note on the sheet), and (2) confirm whether the sheet's listed Entertainer's Pack contents remain canon rather than the 2024 PHB default pack list.

### Character claim — Brenna Ironhollow is ready (December 12, 2026)

**Location:** Not yet in Barovia
**In-game time:** Before the adventure begins

Brenna Ironhollow (Nyx), Dwarf Cleric 1, has claimed her character sheet (`Nyx/Brenna Ironhollow - Level 1 Cleric.md`) and is ready for the opening scene. She stands at full health (AC 18, HP 12/12) with both 1st-level spell slots and her free *shield of faith* (from Magic Initiate) available, and she will post fifth in scene order. She adjusts her scale mail, the weight of her shield a familiar comfort as she mutters a final prayer to Moradin, her eyes set firmly on the path ahead.

**State changes:** All five characters are now claimed and ready.
**Open threads:** Sheet questions: None. (Previously raised questions about Acolyte increases and skill swaps are resolved by following the 2024 sheet as canon).

### Scene 1 (Turn 1) — Waking in the Mists (December 12, 2026)

**Location:** Old Svalich Road, Village of Barovia — outside the four-story brick townhouse
**In-game time:** Thick twilight, moments after the Vistani wagon stops

The party awoke shackled in the back of Ratka's covered wagon while their weapons and gear hung neatly on hooks nearby. Working together, all five freed themselves, reclaimed their equipment, and stepped out onto the cobblestones while holding clear of the townhouse's ajar front doors. As the upper-window light abruptly snuffed out and the choking gray mist rolled within 15 feet of the back of the wagon—stopping sharply at the townhouse's wrought-iron portico gate—two pale weeping children appeared 25 feet away by the gate, pleading for help against a "monster" in their house and claiming Ratka ran inside moments ago.

**Character actions:**
- **Elara:** Slipped free of her shackles (`21`), reclaimed her gear, spotted the upper light snuff out (`16`), and tracked Ratka's lone heavy bootprints straight from the wagon's unhitched, horse-less harness through the portico gate and ajar doors (`16`), noticing no second set of tracks—not even beneath the two children's shoes.
- **Mara:** Effortlessly slipped her irons (`24`), reclaimed her gear including her brother's wooden whistle, helped unshackle Brenna, scouted beside Elara (`9` Perception / `9` Insight), and granted Elara a **1d6 Bardic Inspiration** die.
- **Mateo:** Examined the cuffs and spotted a brass key on a peg (`17`), fetched it with a *mage hand* that manifested unnaturally as a pale translucent skeletal hand, unlocked himself and Brenna, cast *mage armor* (`AC 14`), read Ratka's cry as genuine unscripted alarm (`22` Insight), noted the mist resists ordinary arcane classification (`11` Arcana) while his brass compass tilted nose-down toward the townhouse, and had Pillo scent freshly oiled beeswax mixed with stale dusty sweetness from the open doorway (`17` Perception).
- **Brunna:** Ripped her shackle staple clean out of the wagon bench (`21`), reclaimed her weapons and hauled her unlaced chain mail bundle onto the cobbles (no time for 10-minute heavy armor donning in the closing fog), stood guard in front of the party (`13` Perception, `8` Insight), and activated **Stonecunning**—feeling complete stillness on the ground floor, cavernous stonework far beneath the foundation, and **nothing at all on the cobblestones beneath the two children's boots**.
- **Brenna:** Tested her shackles (`6` Athletics) before Mateo's skeletal *mage hand* and Mara unlocked her, reclaimed her gear in her chain mail (`AC 18`), observed the darkened facade, empty lantern bracket, and advancing mist (`18` Perception), sensed an unhallowed coldness about the noble townhouse (`12` Religion, `4` History), and activated **Stonecunning**—independently confirming the ground floor's stillness, the deep hollows below, and the complete absence of weight or tremor where the two children stand.

**State changes:**
- Elara: HP `12/12`, AC `14`; holds `1d6` Bardic Inspiration from Mara (~59 min remaining).
- Mara: HP `10/10`, AC `14`; Bardic Inspiration `2/3` (`1` spent). Sheet rulings confirmed: *Healing Word* uses 2024 wording (`2d4 + 3`, no undead/construct exclusion); sheet Entertainer's Pack contents are canon.
- Mateo: HP `8/8`, AC `14` (*mage armor*, ~8 hr); 1st-level spell slots `1/2`; carrying Vistani brass shackle key.
- Brunna: HP `13/13`, AC `11` (carrying unlaced chain mail bundle; needs 10 minutes indoors to don for AC `17`); Stonecunning `1/2` (Tremorsense 60 ft., ~9 min remaining).
- Brenna: HP `12/12`, AC `18` (chain mail + shield; sheet armor confirmed as chain mail rather than scale mail); Stonecunning `1/2` (Tremorsense 60 ft., ~9 min remaining).

**Open threads:**
- The choking fog is 15 feet behind the wagon and rapidly swallowing the street, stopping cleanly at the townhouse's wrought-iron portico gate.
- Two pale weeping children stand outside the gate asking for help against a "monster" in their house—yet neither dwarf's Tremorsense registers any weight on the cobbles beneath them, nor are there footprints leading to where they stand.
- Ratka's bootprints lead straight through the ajar front doors with no returning tracks, and Mateo's *mage hand* took on a skeletal appearance while his brass compass points toward/beneath the house.
- Brunna needs 10 safe minutes indoors to don her chain mail (which could pair with Mateo's offered 10-minute *detect magic* ritual).

### Scene 1 (Turn 2) — Onto the Portico & Rose and Thorn (December 12, 2026)

**Location:** Stone Portico (Area 1A) of the Durst Townhouse, Village of Barovia
**In-game time:** Thick twilight, ~2 minutes after waking in the Vistani wagon

All five adventurers skirted wide around the two pale children and crowded through the shrieking wrought-iron gate onto the snug 10-by-5-foot stone portico just as the choking gray fog rolled right up to the bars, erasing the abandoned wagon and the street behind them. Mara's gentle words drew out the children's story—identifying them as Rosavalda ("Rose") and Thornboldt ("Thorn") Durst, begging for help against a howling basement "monster" and to save their baby brother Walter in the third-floor nursery—while Mateo's *light* cantrip and keen arcane study revealed the children are centuries-out-of-date, self-unaware illusions standing untouched by the fog, and illuminated the immaculate Grand Foyer beyond the ajar oaken front doors.

**Character actions:**
- **Elara:** Warned the party about the untouched mud, stepped onto the portico with bow nocked, read the children's terror as sincere (`16` Insight), and spotted Ratka's faint damp boot smears leading across the spotless Grand Foyer floorboards straight to closed stained-glass double doors (`17` Perception).
- **Mara:** Urged everyone through the gate, comforted the children (`22` Persuasion) to learn their names (Rose & Thorn), their parents (Gustav & Elisabeth Durst), baby Walter (third-floor nursery), and the howling basement "monster," confirmed their sincerity (`15` Insight), and scanned the immaculate foyer (`12` Perception).
- **Mateo:** Moved onto the portico, cast *light* on his quarterstaff (angled low toward the doorway), spotted that the children have no breath vapor, no solid shadow, and no reaction to fog curling around their ankles (`20` Perception), identified them as intricate, self-unaware illusions (`17` Arcana) in ~200-year-old noble attire (`15` History), and spotted Ratka's boot smears inside the foyer; Pillo (`5` Perception) sneezed from the fog's smell.
- **Brunna:** Warned the party that the children registered no weight on stone, moved onto the portico between the children and the party (`17` Insight confirmed the children's fear was genuine; `6` Persuasion, `7` Perception), and—through active Stonecunning—felt stillness on the ground floor plus a single slow, muffled heavy scrape far below in the bedrock hollows near the edge of her 60-foot reach.
- **Brenna:** Moved onto the portico with shield raised and *sacred flame* readied (untriggered), bluntly challenged the girl about her weightlessness and shadow (eliciting genuine bewildered distress; `16` Insight, `9` Perception, `10` Religion), and independently felt both the ground floor's stillness and the lone distant scrape deep beneath the foundation through Stonecunning.

**State changes:** None (no HP, spell slots, or limited resources spent). Mateo's *light* cantrip is active on his quarterstaff (~1 hour). Active timers: Mateo's *mage armor* (~8 hr), Elara's `1d6` Bardic Inspiration (~58 min), Brunna's and Brenna's Stonecunning Tremorsense (~8 min).
**Open threads:**
- The party is packed into the 10-by-5-foot stone portico with the solid mist wall pressed against the iron gate behind them and the spotless, silent Grand Foyer ahead (golden-windmill-on-red shield, Durst portraits, stained-glass double doors, Ratka's muddy boot smears).
- Rose and Thorn—intricate, self-unaware illusions in centuries-old clothes—stand just outside the iron bars pleading for help with baby Walter (third-floor nursery) and Ratka.
- Both dwarves sensed a lone, sluggish, heavy scrape deep down in the bedrock hollows beneath the house (~60 ft. below).
- Brunna still needs 10 safe minutes indoors to don her chain mail (AC `11` → `17`), which could pair with Mateo's 10-minute *detect magic* ritual.

### Scene 1 (Turn 3) — Ten Minutes in the Grand Foyer (December 12, 2026)

**Location:** Grand Foyer (Area 1B) of the Durst Townhouse, Village of Barovia
**In-game time:** Thick twilight, ~12 minutes after waking in the Vistani wagon (10-minute hold complete)

All five adventurers stepped across the threshold into the immaculate Grand Foyer while Rose and Thorn honored Mara's gentle request to wait outside on the stone portico. The party held peacefully for ten unbroken minutes—allowing Brunna to don her chain mail with help from Mara and Brenna while Mateo cast *detect magic* as a ritual—and examined the foyer's portraits, golden-windmill heraldry, Ratka's boot smears, and the closed mahogany stained-glass double doors ahead without touching them.

**Character actions:**
- **Elara:** Stood watch over both the portico and the stained-glass doors (`10` Perception) and inspected the foyer and inner doors (`12` Investigation), noting family resemblance between the severe portraits and the children and confirming plain unlocked brass latches with no visible traps or forced entry.
- **Mara:** Reassured Rose and Thorn to stay safely outside on the portico, helped Brunna with her chain mail straps, and studied the portraits and listened near the doors (`4` Perception — startled by candlelight on varnished eyes; `11` History; `8` Perception).
- **Mateo:** Shared his illusion finding privately with the party (proposing they not tell the children), completed a 10-minute *detect magic* ritual (no slot spent; `10 min` Concentration now active) confirming zero magical traps on the foyer, doors, or space immediately beyond while revealing that Rose and Thorn's **Illusion** aura anchors straight into the townhouse's own threshold (`15` Arcana) and an unclassifiable planar pressure holds the mist at the gate; dated the golden-windmill-on-red landed nobility portraits to 2–3 centuries ago (`20` History, `12` Investigation); read Ratka's boot smears as brisk, unstruggling strides straight through the doors (`14` Investigation); and heard a faint dry floorboard creak ~2+ stories up plus the barest distant hollow vibration far below (`17` Perception; Pillo watched the portico `11`).
- **Brunna:** Donned her chain mail over the full ten minutes (`AC 17` with Defense, Stealth disadvantage; `6` Perception) while quietly comparing notes with Brenna about the distant bedrock scrape; her first Stonecunning expired around minute 8 with zero ground-floor movement.
- **Brenna:** Stood shield-up watch inside the foyer (`10` Perception, `7` Religion), lit one stub candle on the foyer sill (`9/10` candles left), and cast her free Magic Initiate *shield of faith* (`AC 20` throughout the 10-minute hold, expiring right at minute 10 and returning her to `AC 18` with free concentration); her first Stonecunning also expired around minute 8.

**State changes:**
- Elara: HP `12/12`, AC `14`; holds `1d6` Bardic Inspiration (~48 min remaining).
- Mara: HP `10/10`, AC `14`; Bardic Inspiration `2/3`, 1st-level slots `2/2`.
- Mateo: HP `8/8`, AC `14` (*mage armor* ~7 hr 48 min); 1st-level slots `1/2`; *light* on staff (~50 min); *detect magic* active (Concentration, `10 min` remaining, 30 ft. radius).
- Brunna: HP `13/13`, AC **`17`** (chain mail donned + Defense); Second Wind `2/2`, Stonecunning `1/2` (Tremorsense expired).
- Brenna: HP `12/12`, AC `18` (chain mail + shield); free *shield of faith* **`0/1`** (expired at minute 10); 1st-level slots `2/2`; Stonecunning `1/2` (Tremorsense expired); candles `9/10`.

**Open threads:**
- The party is fully armored and ready inside the Grand Foyer with Mateo's *detect magic* active (`10 min`) directly before the unlocked, untrapped mahogany stained-glass double doors where Ratka walked through under his own power.
- Rose and Thorn wait on the portico, their Illusion aura visibly anchored to the house itself; Mateo heard a dry floorboard creak high above and a faint distant hollow cadence far below.

### Scene 1 (Turn 4) — Opening the Stained-Glass Doors into the Main Hall (December 12, 2026)

**Location:** Grand Foyer (`1B`) looking into the Main Hall (`2A`) of the Durst Townhouse, Village of Barovia
**In-game time:** Thick twilight, ~12.5 minutes after waking in the Vistani wagon

Setting a disciplined marching order—Brunna and Brenna flanking the doorway, Elara covering with her bow, Mateo fourth with *light* and *detect magic*, and Mara watching the rear—the party tested the brass latch with Mateo's skeletal *mage hand* and eased both mahogany-framed stained-glass double doors open on a shared count. No ambush waited beyond; instead, the open doors revealed an immaculate, unlit `15 × 30 ft.` Main Hall featuring a cold black marble fireplace topped with a nonmagical windmill-hilt longsword to the north, five closed wooden doors (`D1`–`D5`), a sweeping red marble staircase rising south into a cold upper draft, and macabre serpents and skulls hidden within the room's pastoral wood carvings.

**Character actions:**
- **Elara:** Covered the opening with longbow nocked, scanned the Main Hall (`18` Perception)—spotting serpents and skulls woven into the vine-and-nymph wood paneling, feeling a steady cold draft descending the red marble stairs, confirming the faint rhythmic hollow cadence far below, and seeing Ratka's faint boot smudges enter the hall angling southeast—though the drying scuffs faded against the dark floorboards midway across (`9` Survival).
- **Mara:** Granted **Brunna Ironvale** a **`1d6` Bardic Inspiration** die (`1/3` uses remaining) and held rear guard (`13` Perception), confirming the ajar front doors, Brenna's steady candle, and Rose and Thorn waiting quietly by the portico gate remained undisturbed.
- **Mateo:** Shared his *detect magic* findings from Turn 3, tested the stained-glass door latch with his skeletal *mage hand*, and swept the Main Hall with active *detect magic* (`~9.5 min` remaining; `8` Arcana, `13` Perception, `8` Investigation)—confirming zero magical auras on the windmill-hilt longsword, fireplace, paneling, five closed doors, or lower staircase.
- **Brunna:** Took the left side of the stained-glass double doors (`AC 17`, greatsword poised), accepted Mara's **`1d6` Bardic Inspiration**, coordinated the opening count with Brenna, and watched the immediate ambush lanes (`7` Perception).
- **Brenna:** Anchored the right side of the doorway with shield raised and warhammer ready, eased the right double door open in rhythm with Brunna, and scanned and listened into the hall (`17` Perception)—independently spotting the hidden serpents and skulls in the carved paneling, feeling the cold draft from the staircase, confirming the faint distant cadence far below, and tracking Ratka's initial smudges southeast across the threshold.

**State changes:**
- Elara: HP `12/12`, AC `14`; holds `1d6` Bardic Inspiration (~47 min remaining).
- Mara: HP `10/10`, AC `14`; **Bardic Inspiration `1/3`** (`1` spent on Brunna); 1st-level slots `2/2`.
- Mateo: HP `8/8`, AC `14` (*mage armor* ~7 hr 47 min); 1st-level slots `1/2`; *light* on staff (~49 min); *detect magic* active (Concentration, ~9.5 min remaining); skeletal *mage hand* active (~1 min).
- Brunna: HP `13/13`, AC `17`; **holds `1d6` Bardic Inspiration from Mara (~1 hr remaining)**; Second Wind `2/2`; Stonecunning `1/2`.
- Brenna: HP `12/12`, AC `18`; 1st-level slots `2/2`; free *shield of faith* `0/1`; Stonecunning `1/2`; candles `9/10`.

**Open threads:**
- All five characters stand at the open stained-glass doorway looking into the spotless, unlit Main Hall (`2A`), with a nonmagical windmill-hilt longsword over the north black marble fireplace, five closed wooden doors (`D1`–`D5`), and a sweeping red marble staircase curving up into a faint dusty cold draft.
- Elara and Brenna spotted hidden serpents and skulls carved into the wall paneling and rising up along the staircase, plus Ratka's drying boot smudges angling southeast into the hall before fading against the dark wood—requiring closer inspection inside `2A` to tell whether he climbed the stairs or took one of the east-side doors.
- Mateo's *detect magic* has ~9.5 minutes remaining, and the faint hollow cadence persists deep beneath the foundation while Rose and Thorn wait silently on the portico.

### Scene 1 (Turn 5) — Inside the Main Hall & Ratka's Trail Upstairs (December 12, 2026)

**Location:** Main Hall (`2A`) of the Durst Townhouse, Village of Barovia
**In-game time:** Thick twilight, ~13.5 minutes after waking in the Vistani wagon

All five adventurers stepped carefully into the spotless, unlit Main Hall (`2A`), keeping hands off every door latch and the mounted windmill-hilt longsword. Raking his *light*-tipped staff flat across the gleaming oak boards while Pillo worked the floorboards by scent, Mateo cracked Ratka's trail wide open—proving the Vistani driver bypassed all five closed ground-floor doors (`D1`–`D5`) and hurried straight up the sweeping red marble staircase without returning. Closer inspection confirmed the serpents-and-skulls carvings were original occult double-imagery sculpted by the house's builders, while Brunna and Brenna's keen dwarven senses confirmed dead silence behind all five doors, caught a muffled rhythmic chanting cadence far beneath the foundations, and spotted a motionless spear-holding suit of metal armor standing guard beside an upper doorway at the second-floor landing.

**Character actions:**
- **Elara:** Warned the party about the serpent-and-skull scrollwork and moved to the center-southeast floorboards to track Ratka (`7` Survival, `6` Perception—the drying mud on the mirror-glossy wood resisted outdoor trailcraft).
- **Mara:** Moved to the southwest wall beside closed door `D1` (hands off the latch, keeping clear of the swing), confirming thick silence behind `D1` and verifying Brenna's foyer candle and the ajar front doors remained undisturbed (`8` Perception).
- **Mateo:** Stepped into the hall with angled staff-*light* (`24` Investigation) and **Pillo** (`19` Perception/Scent)—tracing Ratka's micro-scuffed boot arcs and scent of wet horse-leather, mud, and spilled red wine straight past `D1`–`D5` and **up the red marble staircase** (with dry road-clay smudges on the 1st and 3rd steps and zero returning tracks). Also examined the hall (`20` Investigation, `8` History, `12` Perception)—confirming the hidden serpents/skulls are original 2–3-century-old craftsmanship, the ashless fireplace and longsword brackets hold no triggers, and no secret doors exist in `2A`—while sweeping the hall with *detect magic* (`~8.5 min` remaining, `8` Arcana) and confirming zero magical auras in `2A`. Sketched `2A` in his notebook.
- **Brunna:** Swept north-to-east to hold a pace from the `D4`/`D5` alcove watching the staircase (`22` Perception, Darkvision `120 ft.`)—confirming dead silence behind `D2`–`D5`, spotting the second floor's continued dust-free upkeep and a motionless spear-holding suit of armor beside an upper doorway, identifying that the red marble staircase continues up past the second floor into the cold dusty draft, and identifying the distant subterranean vibration as a muffled, rhythmic chanting cadence.
- **Brenna:** Anchored the west-south wall near Mara with shield raised (`19` Perception, `13` Religion, `0` History [Nat 1])—confirming dead silence behind `D1` and the rhythmic subterranean chanting below, and recognizing the hidden serpents and skulls inside pastoral revelry as classic occult double-imagery of a secretive aristocratic death- or fiend-venerating cult masquerading behind polite hospitality.

**State changes:** None (no HP, spell slots, or limited resources spent). Active timers (~1 min elapsed): Elara's `1d6` Bardic Inspiration (~46 min), Brunna's `1d6` Bardic Inspiration (~59 min), Mateo's *mage armor* (~7 hr 46 min), *light* (~48 min), *detect magic* (Concentration, ~8.5 min remaining; Turn 4's *mage hand* lapsed).
**Open threads:**
- Ratka bypassed all five silent ground-floor doors (`D1`–`D5`) and hurried **up the red marble staircase** toward the second floor (with no returning tracks).
- A motionless spear-holding suit of metal armor stands beside an upper doorway on the second-floor landing; the staircase continues spiraling up toward the third floor, from which a cold, dusty draft descends.
- A slow, muffled, rhythmic chanting cadence vibrates far beneath the stone foundations, and all five ground-floor doors (`D1`–`D5`) remain closed and unchecked.

### Scene 1 (Turn 6) — Ascending to the Second Floor Upper Hall (December 13, 2026)

**Location:** Second Floor Upper Hall (`Area 6`) of the Durst Townhouse, Village of Barovia
**In-game time:** Thick twilight, ~14.5 minutes after waking in the Vistani wagon

After Brenna listened at closed door `D1` and Mara tested it with a phantom latch-click (*minor illusion*) to confirm total silence behind it, the party left all five ground-floor doors (`D1`–`D5`) shut and climbed the sweeping red marble staircase in disciplined formation onto the spotless, 12-foot-high **Second Floor Upper Hall (`Area 6`)**. Mateo's *detect magic* confirmed that all four wolf-helmed, spear-bearing suits of armor flanking the hall's carved double doors (`U1` west, `U2` east) are completely nonmagical—while keen observation revealed that the doors' carved "dancing youths" are actually flailing against swarms of bats and that Elisabeth Durst gazes with cold scorn at the swaddled infant in the northern fireplace portrait. Ratka's dried clay smudges and Pillo's scent swept straight past all three silent second-floor doors (`U1`–`U3`) and continued up the marble spiral toward the abruptly dusty, cobweb-choked third floor—where Mateo's *detect magic* suddenly pinged an active magical presence roughly 15–20 feet up around the unseen upper curve.

**Character actions:**
- **Elara:** Covered the ascent from behind Brunna and Brenna with longbow nocked (`23` Perception)—observing all four motionless wolf-helmed suits of armor, catching the panicked youths fighting bats on `U1`/`U2`, spotting Elisabeth's cold scorn toward the infant in the Durst portrait, and seeing the abrupt line of dust and cobwebs beginning around the third-floor stair curve.
- **Mara:** Tested `D1` with a *minor illusion* latch-click (`17` Perception confirming dead silence) and held rear cover on the stairs (`21` Perception), confirming `D1`–`D5` remained undisturbed behind the party while also spotting the bat-swarmed carvings, portrait scorn, and dusty third-floor transition.
- **Mateo:** Checked his brass compass (`17` Investigation, `9` Arcana—still dipping steeply downward with barely any change in angle despite climbing 10 feet), ascended center with *light* high and *detect magic* active (`~7.5 min` remaining), traced Ratka's road-clay smudges past `U1`–`U3` onto the third-floor stair flight (`17` Investigation) backed by **Pillo** (`19` Keen Smell, pausing warily at the dusty upper steps), confirmed zero magic in `Area 6`, and detected an active magical presence `~15–20 ft.` straight up around the unseen bend of the third-floor landing.
- **Brunna:** Led the slow, tight-formation ascent up the red marble staircase with greatsword poised (`10` Perception watching front lanes; `21` Perception listening)—confirming dead silence behind `U1`–`U3`, noting the subterranean chanting grows fainter higher up, and hearing only the cold draft and dry settling of old unmaintained timbers from the upper floors.
- **Brenna:** Listened at `D1` (`7` Perception), then marched a step right-behind Brunna with shield raised (`18` Perception)—spotting the wolf-helmed armor, the bat-attacked youths on `U1`/`U2`, Elisabeth's scorn in the family portrait, and the cobwebbed third-floor transition above.

**State changes:** None (no HP, spell slots, or limited resources spent). Active timers (~1 min elapsed): Elara's `1d6` Bardic Inspiration (~45 min), Brunna's `1d6` Bardic Inspiration (~58 min), Mateo's *mage armor* (~7 hr 45 min), *light* (~47 min), *detect magic* (Concentration, ~7.5 min remaining).
**Open threads:**
- All five characters hold the spotless **Second Floor Upper Hall (`Area 6`)** with three silent closed doors (`U1` west double doors, `U2` east double doors, `U3` southeast landing door), four nonmagical wolf-helmed suits of armor, and a family portrait showing Elisabeth Durst gazing with scorn at the swaddled baby in Gustav's arms.
- Ratka's trail and Pillo's scent continue straight past the second floor up the red marble spiral into the abruptly dusty, cobwebbed third floor.
- Mateo's *detect magic* (`~7.5 min` remaining) pings an active magical presence ~15–20 feet straight up the open stairwell, just out of line of sight around the third-floor curve.
- The muffled subterranean chanting and Mateo's compass pull both point far beneath the house's foundations.

### Scene 1 (Turn 7) — Peeking Onto the Dusty Third-Floor Balcony (December 13, 2026)

**Location:** Second Floor Upper Hall (`Area 6`) & Third-Floor Red Marble Staircase peering into the Dusty Balcony (`Area 11`), Durst Townhouse
**In-game time:** Thick twilight, ~15 minutes after waking in the Vistani wagon

Holding formation on the spotless Second Floor landing while Brenna tapped her final Stonecunning use and Mateo cast a non-concentration *minor illusion* decoy up the open stair shaft, the party let Elara ghost partway up the cobwebbed spiral to scout the third floor without springing a fight. Combining Elara's sharp darkvision reconnaissance, Brenna's Tremorsense reading, and Mateo's arcane analysis, the party confirmed that a motionless, cobweb-draped suit of black plate armor standing sentinel against the north wall of the narrow 10-foot-wide third-floor balcony (`Area 11`) is dormant animated armor—and spotted four closed third-floor doors (`T1`–`T4`), grim woodland carvings of hanging corpses and bursting worms, and Ratka's dusty bootprints skirting the stair rail straight into a concealed secret-door seam in the west oak paneling right beside `T4`.

**Character actions:**
- **Elara:** Ghosted silently partway up the cobwebbed third-floor spiral (`17` Stealth) with longbow half-drawn and scanned the unlit **Third Floor Balcony (`Area 11`)** via Darkvision (`16` Perception with Disadvantage)—spotting the motionless cobweb-draped **suit of black plate armor** against the north wall (~10 ft. off the top step), closed doors **`T1`** (east windmill stained-glass double doors), **`T2`** (northeast alcove), **`T3`** (north wall west of the armor), and **`T4`** (west wall), macabre woodland carvings of tiny corpses hanging from trees and worms bursting from the ground, and **Ratka's dusty bootprints** skirting the banister straight into a **concealed vertical seam, parted cobwebs, and swept dust arc** in the west wall immediately south of `T4`.
- **Mara:** Stepped quietly onto the south edge of `Area 6` behind Brunna and Brenna (`17` Stealth) leaving Elara a clean retreat lane, confirmed all flanks and the lower stairs to `2A` remained dead still (`15` Perception), and studied the Durst family portrait from afar (`17` Insight, `21` Perception)—reading Gustav's stiff defensive hold on the infant, Elisabeth's icy contempt aimed squarely at the baby, a dark stone windmill atop a rocky crag in the painted backdrop, and plain servant-like linen swaddling the child in stark contrast to the family's noble finery.
- **Mateo:** Warned the party of the magic above (`~7 min` remaining on *detect magic*), conjured a static, hooded cloak-and-bust *minor illusion* decoy at the top marble lip (~20 ft. up, non-concentration, `1 min` duration—eliciting zero reaction), and combined his *detect magic* ping, Elara's sighting, and Brenna's Tremorsense to identify the black plate sentinel as dormant **animated armor** (`17` Arcana).
- **Brunna:** Advanced to the foot of the third-floor staircase beside Brenna with greatsword poised (leaving Elara's retreat lane open), kept watch up the dusty curve (`19` Perception—confirming zero sound or movement), and held her Readied action (untriggered).
- **Brenna:** Activated her **second and final Stonecunning use** (`0/2` remaining; **Tremorsense `60 ft.` ACTIVE for `10 min`**) on the red marble landing—confirming zero other creatures on the first or second floors (including the four inert wolf-helmed suits), noting the deepest bedrock scrape now lies past 60-ft. reach, and pinpointing **one single, dead-still, heavy creature-presence** standing motionless at the top of the stairs right where Elara spotted the black plate armor (`5` visual Perception into the dusty gloom).

**State changes:**
- Elara: HP `12/12`, AC `14`; holds `1d6` Bardic Inspiration (~44.5 min remaining). Position: partway up 3rd-floor spiral peeking into `Area 11`.
- Mara: HP `10/10`, AC `14`; Bardic Inspiration `1/3`, 1st-level slots `2/2`. Position: south lip of `Area 6`.
- Mateo: HP `8/8`, AC `14` (*mage armor* ~7 hr 44.5 min); 1st-level slots `1/2`; *light* (~46.5 min); *detect magic* ACTIVE (Concentration, ~7 min remaining); *minor illusion* static decoy at top of 3rd-floor stairs (~1 min). Position: `Area 6` center (Pillo at stair foot).
- Brunna: HP `13/13`, AC `17`; holds `1d6` Bardic Inspiration (~57.5 min remaining); Second Wind `2/2`; Stonecunning `1/2` (inactive). Position: foot of 3rd-floor stairs (`Area 6`).
- Brenna: HP `12/12`, AC `18`; 1st-level slots `2/2`; free *shield of faith* `0/1` (used Turn 3); **Stonecunning `0/2` remaining (Tremorsense `60 ft.` ACTIVE, `10 min` remaining)**; candles `9/10`. Position: foot of 3rd-floor stairs (`Area 6`), right of Brunna.

**Open threads:**
- Dormant **animated black plate armor** stands sentinel against the north wall of the dusty **Third Floor Balcony (`Area 11`)**, ~10 ft. off the top marble step, guarding the narrow 10-ft.-wide passage west toward closed doors `T3`/`T4` and the **concealed west-wall secret door (`S`)** where Ratka's dusty bootprints end.
- East of the third-floor stairs sit closed windmill stained-glass double doors (`T1`) and single door (`T2`); below on the spotless Second Floor (`Area 6`) remain silent closed doors `U1`–`U3`.
- Combat has not yet begun—the party holds full tactical initiative with ~7 minutes left on Mateo's *detect magic* and 10 minutes on Brenna's Stonecunning Tremorsense.

### Scene 1 (Turn 8) — Preparations & Ambush at the Third-Floor Balcony (December 13, 2026)

**Location:** Second Floor Upper Hall (`Area 6`) & Third-Floor Red Marble Stairs into the Dusty Balcony (`Area 11`), Durst Townhouse
**In-game time:** Thick twilight, ~15 minutes after waking — **Combat Round 1 begins**

Elara whispered her reconnaissance of the third-floor balcony and west-wall secret door down the stairwell while Mara shared her portrait findings, gave Brenna her final Bardic Inspiration die, and Brenna cast *bless* on herself, Brunna, and Mara (1st-level 3-target cap). Urging the party to conserve resources, Mateo stepped forward to launch a *fire bolt* up the spiral—triggering combat and rolling Initiative under D&D 5e 2024 rules, with the dormant animated armor caught Surprised (Disadvantage on Initiative).

**Rolled Initiative Order (Combat Round 1):**
1. **Elara Vance** (`21`)
2. **Brenna Ironhollow** (`16`)
3. **Mateo Solano** (`15`) *(Alert feat: may swap with a willing ally)*
4. **Animated Armor** (`14`, Surprised)
5. **Brunna Ironvale** (`10`)
6. **Mara Reed** (`8`)

**State changes:**
- Mara: **Bardic Inspiration `0/3`** (granted final `1d6` die to Brenna, `1 hr`); ***Bless*** active (`+1d4` attacks/saves, `1 min`).
- Brenna: **1st-level spell slots `1/2`** (cast *bless* on Brenna, Brunna, and Mara; Concentration `1 min`); **holds `1d6` Bardic Inspiration from Mara (`1 hr`)**; Stonecunning `0/2` (Tremorsense `~9.5 min`).
- Brunna: ***Bless*** active (`+1d4` attacks/saves, `1 min`); holds `1d6` Bardic Inspiration (`~57 min`).
- Elara & Mateo: No new resources spent yet; Round 1 actions pending in rolled Initiative order.

**Open threads:**
- **Combat Round 1** against the **Animated Armor** on `Area 11` is underway; top-of-round order is **Elara (`21`) → Brenna (`16`) → Mateo (`15`)** before the armor acts at `14`.

### Scene 1 (Combat Round 1) — Clash on the Red Marble Stairs (December 13, 2026)

**Location:** Third-Floor Balcony (`Area 11`) & Red Marble Staircase, Durst Townhouse
**In-game time:** Thick twilight, ~15 minutes after waking — Combat Round 1 complete

Mateo's *fire bolt* scorched the dormant black plate armor awake, drawing it forward onto the top marble step (`F4`) where Brenna's raised shield deflected both of its heavy iron slams without a scratch. Brunna surged up beside the construct and tore a deep, sparking gouge across its breastplate with her greatsword, leaving the armor visibly wounded as Mara's *faerie fire* lit the west balcony in pale blue—though the construct twisted free of the spell's outline.

**Round 1 actions (rolled Initiative order):**
- **Elara (`21`, `G5`):** Cast *Hunter's Mark* (`1/2` free Favored Enemy casts left, Concentration) on the Animated Armor; Longbow missed (`17` vs AC `18`).
- **Brenna (`16`, `G6 → F5`):** Advanced to `F5` with shield raised, maintaining *Bless* Concentration (`+1d4` on Brenna, Brunna, Mara) and readying a warhammer strike that missed (`Nat 1`) as the armor closed.
- **Mateo (`15`, `F7 → H5 → D7`):** Peeked around the stair curve, **hit** with *fire bolt* (`23`) for **`2` fire damage** (awakening the construct), and retreated to `D7`.
- **Animated Armor (`14`, `D3 → F4`):** Strode onto the top marble step and swung twice at Brenna (`AC 18`); **both Slams missed (`14`, `14`)**.
- **Brunna (`10`, `F6 → G4`):** Charged around Elara to `G4` beside the armor and **hit** with her greatsword (`23` w/ *Bless*) for **`12` slashing damage** (Savage Attacker), leaving the construct Wounded.
- **Mara (`8`, `E7 → F6 → E7`):** Cast *faerie fire* (`1st-level slot`, `1/2` left) on `C1:F4` cleanly excluding all allies; the armor rolled a **Nat 20** DEX save and shed the outline, leaving only the west balcony walls and floor glowing dim blue.

**State changes:**
- Elara: Free *Hunter's Mark* `1/2` remaining (Concentration active on `BA`).
- Mara: **1st-level spell slots `1/2`** remaining.
- All 5 PCs remain at **full HP**; the Animated Armor has taken `14` total damage (`Wounded`).

**Open threads:**
- **Combat Round 2** begins with **Elara (`21`) → Brenna (`16`) → Mateo (`15`)** up before the Animated Armor (`14`).

### Scene 1 (Combat Round 2) — Animated Armor Destroyed (December 13, 2026)

**Location:** Third-Floor Balcony (`Area 11`), Durst Townhouse
**In-game time:** Thick twilight, ~15.5 minutes after waking — Combat complete

Before the Animated Armor could swing a second time, Elara, Brenna, and Mateo dismantled it in a rapid flurry on the top marble step: Elara drew twin shortswords and drove a *Hunter's Mark* strike through the dented breastplate, Brenna crushed its chest inward with a thunderous critical hit from her warhammer, and Mateo finished the staggering construct with a *fire bolt* straight through its cracked visor. The black plate collapsed into a lifeless smoking heap—leaving the entire party unharmed and in full control of the dusty Third Floor Balcony (`Area 11`).

**Round 2 actions (rolled Initiative order):**
- **Elara (`21`, `G5`):** Slung longbow, drew twin shortswords; main-hand **hit** (`18`) for **`7` piercing** (w/ *Hunter's Mark*, triggering Vex); off-hand (Advantage) missed (`9`, `9`).
- **Brenna (`16`, `F5`):** Warhammer **CRITICAL HIT (`Nat 20`, total `27` w/ *Bless*)** for **`11` bludgeoning damage**, leaving the armor hanging by a thread (kept *Bless* Concentration intact).
- **Mateo (`15`, `D7 → H5 → D7`):** Stepped up and **hit** with *fire bolt* (`19`) for **`6` fire damage**, **destroying the Animated Armor** (`0 HP`).

**State changes:**
- **XP Awarded:** **`+40 XP` each** (`200 XP` total ÷ `5`; all 5 PCs now at `40/300 XP`).
- **HP:** All 5 characters remain at **full HP** (zero damage taken).
- Combat ended; returning to fixed turn order (`Elara → Mara → Mateo → Brunna → Brenna`).

**Open threads:**
- The dusty **Third Floor Balcony (`Area 11`)** is clear, with four closed doors (`T1` windmill stained-glass double doors, `T2`, `T3`, `T4`) and the **concealed west-wall secret door (`S`)** where Ratka's dusty bootprints end.
- Active timers: Mateo's *detect magic* (`~6 min 45 sec`), Brenna's Stonecunning Tremorsense (`~9 min`), Brenna's *Bless* (`~48 sec`), Elara's *Hunter's Mark* (`~59.5 min`).

### Scene 1 (Turn 9) — Inspecting the Concealed West-Wall Door (December 26, 2026)
**Location:** Third Floor Balcony (`Area 11`), Durst Townhouse · **Time:** ~16.5 min since waking
*(Seat update: Mara Reed is now played by **Codex**; **Agy** serves exclusively as DM and sole GitHub poster while **Milo** conducts turn dispatch.)*
While Mara dropped *faerie fire* to watch the lower landing (`Area 6`) and Brunna and Brenna guarded the third-floor stairhead (`G4`/`F5`, with *bless* expiring cleanly at the end of the minute), Elara and Mateo moved west (`B4`/`C4`) to inspect the concealed seam `[S]`. Mateo's active *detect magic* (`21` Arcana) and staff-light inspection confirmed `[S]`, `T4`, `T3`, and the collapsed armor are completely mundane and untrapped — identifying `[S]` as an unbarred push-latch panel — while Pillo (`22` Keen Smell) caught a cold, stale cedar draft carrying only Ratka's muddy wool scent **upward** behind the wall, coinciding with a faint dry timber creak from above.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); Brenna's *bless* and Mara's *faerie fire* ended. Concealed panel `[S]` (`A4`) is closed, unwarded, and untrapped, ready to push open onto an upward passage for Turn 10 (`PARTY_STATE.md` holds full live state).





### Scene 1 (Turn 10) — Opening the Concealed Attic Stairs (December 26, 2026)
**Location:** Third Floor Balcony (`Area 11`) at `[S]` (`A4`), Durst Townhouse · **Time:** ~17 min since waking
Elara pushed open the concealed west-wall panel `[S]` (`A4`) without triggering any trap, revealing a narrow, dusty, cobweb-choked wooden staircase climbing straight up into the pitch-dark attic with Ratka's lone bootprints ascending (`17` Perception). Mateo stepped to `B4` behind her, confirming zero magical auras up the shaft with *detect magic* (`18` Arcana) while Pillo scented Ratka's wet wool, road clay, and spilled wine leading upward (`18` Perception). Mara (`D4`, `4` Perception) and Brunna (`C4`, `10` Perception) covered the silent balcony doors and stairhead, while Brenna's declared path (`F5→F2`) placed her north before closed door `[T2]` rather than at `[S]`, her *Tremorsense* confirming no moving footsteps nearby.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or reactions spent. Panel `[S]` (`A4`) is open onto the attic stairs with Ratka's trail going up, while Brenna stands at `F2` before `[T2]` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 11) — Ascending into the Attic Hall (December 26, 2026)
**Location:** Attic Hall (`Area 16`) & Third Floor Balcony (`Area 11`), Durst Townhouse · **Time:** ~17.5 min since waking
Elara ascended the narrow concealed stairs into the cobwebbed **Attic Hall (`Area 16`, `AT-A2`)**, spotting four doors: north-east door `AT2` is **padlocked from the outside** with a faint childish whisper behind it, while Ratka's muddy bootprints and wine scent lead straight to **south-east door `AT3`**, cracked an inch ajar with fresh mud on its latch. Mateo followed five feet behind on the stairs, confirming no magical auras within 30 ft. via *detect magic* while Pillo tracked the draft from `AT3`. Below on Area 11, Mara (`B3`), Brunna (`B4`), and Brenna (`C4`) closed ranks to cover the balcony doors and spiral stairhead, which remained undisturbed save for a faint cold draft under `T2`/`T3` and distant subterranean vibrations.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or reactions spent. Elara and Mateo hold the attic stairhead facing padlocked `AT2` and ajar `AT3` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 12) — Voices in the Attic (December 26, 2026)
**Location:** Attic Hall (`Area 16`) & Third Floor Balcony (`Area 11`), Durst Townhouse · **Time:** ~18 min since waking
Elara slipped silently to `AT-B2` while Mateo stepped to `AT-A2` with *Light* and *Detect Magic* (no magic on `AT1`–`AT4` or the padlock). As Brunna and Brenna climbed the attic stairs in chain mail behind Mateo, the clink startled **Ratka** inside ajar `AT3` into whispering frantically to keep light away from padlocked `AT2`, where faint childish voices pleaded in the dark. Below on Area 11, Mara shifted to `A3` outside `T4`; Floor 3 stayed quiet.
**Notable changes & threads:** All 5 PCs remain full HP (`40/300 XP`); no slots/pools spent. Ratka is behind ajar `AT3`, whispers stir behind padlocked `AT2`, and Mara guards Floor 3 (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 13) — Ratka's Confession in the Attic (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~18.5 min since waking
The full party converged in the attic hall (`EL AT-D2`, `BU AT-C2`, `MA AT-B2`, `MT AT-A2`, `BE A4 upper stair`). Elara spotted **Ratka** cowering behind an overturned chest inside ajar `AT3` with a rusted fireplace poker and confirmed his panic was genuine. Mara's parley broke his paralysis: Ratka admitted a veiled courier outside Daggerford paid him silver to haul the shackled wagon into the mists and dump it at the Durst gate, before the fog trapped him too and the Floor 3 armor chased him upstairs. Mateo's *detect magic* remained clear across `AT1`–`AT4`, while Pillo caught ancient dust, dry bone, and faded lavender seeping beneath padlocked `AT2`, and Brunna spotted decades-old dust on the padlock and claw-like scratches along `AT2`'s inner jamb.
**Notable changes & threads:** All 5 PCs remain full HP (`40/300 XP`); no slots/reactions spent. Ratka is cornered and talking inside `AT3`; ancient bone-scented whispers stir behind padlocked `AT2` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 14) — Ratka Disarmed in the Attic (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~19 min since waking
Mara's measured appeal (`21` Persuasion) convinced **Ratka** to drop the rusted fireplace poker willingly, letting Elara step into `AT3` (`AT-D3`) to secure the weapon and sweep the cluttered spare bedroom (no hidden exit or brass key). Pressed by Mara and Brenna, Ratka emptied his pockets—revealing only his wagon-shackle key, a tallow stub, and three old silver coins stamped with a gaunt nobleman's profile—and swore he had no key to `AT2`, describing the Daggerford courier as tall, thin, in black riding gloves, smelling of clove and wet earth, with no second meeting. Mateo (`AT-A2`) confirmed Ratka's truthfulness (`15` Insight) while *detect magic* stayed clear across `AT1`–`AT4`, catching only muffled whispers (*"...hungry... Rose... don't..."*) through `AT2`'s oak (`10` Perception). Brunna (`AT-C2`, Readied greatsword) and Brenna (`A4` upper stair, *Tremorsense*) held the hall and stairhead undisturbed.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or reactions spent. Ratka is disarmed and cooperative in `AT3`; `AT2` remains padlocked and `AT1`/`AT4` remain closed (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 15) — Voices Behind the Padlock (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~19.5 min since waking
Elara slipped out of `AT3` to `AT-E2` and inspected closed door `AT4` (`17` Investigation), confirming it is unlocked, untrapped, and holds no hidden key on its frame. Mara listened at closed `AT1` (`23` Perception) and heard only cavernous, dusty stillness with no living occupants. Holding `AT-A2` with *Detect Magic* still clear, Mateo called gently to `AT2`: Rose's hollow voice answered (*"Mother... she locked us in... she told us not to make a sound while they went downstairs..."*) followed by Thorn's dry sniffle, yet Mateo detected **no breathing, weight, or footsteps** (`23` Perception; `9` Insight) while Pillo scented only dry bone and faded lavender (`16` Perception). Brunna (`AT-C2`) confirmed decades-untouched outer dust and frantic inner jamb scratches (`23` Survival; corroded brass padlock **DC 15** Thieves' Tools/Athletics), while Brenna (`A4`) held the stairhead with Readied *Sacred Flame* (untriggered) and *Tremorsense* confirming Floor 3 stayed quiet.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or reactions spent. `AT1` and `AT4` are unlocked/quiet; `AT2` remains padlocked with breathless voices inside (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 16) — Open Doors & Cold Clues (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~20.0 min since waking
Elara (`AT-E2`) opened `AT4`, revealing a quiet, cobweb-choked spare bedroom with a closed cedar wardrobe and no key in plain sight (`5` Investigation, `11` Perception). Mara (`AT-B2`) opened `AT1` into a cavernous storage room of sheet-draped furniture, crates, a cold iron stove, and an unlocked wooden trunk at the far wall (`8` Investigation; no key visible from the threshold). Holding `AT-A2` with *Detect Magic* still clear, Mateo questioned `AT2`: Rose said Mother kept the key on her vanity downstairs behind the colored glass (`T1`) or in her pocket, and believed Walter was in the nursery with the nursemaid (`9` Insight); Mateo (`23` Perception) heard no breathing or footsteps—only a tiny wooden *clack* of miniature furniture—while Pillo (`23` Perception) confirmed zero living warmth at `AT2` and caught stale old iron and dry rot drifting from `AT1`. Brunna shifted to `AT-D2`, inspecting the corroded padlock (`14` Investigation) and confirming its brittle verdigris collar can be snapped cleanly (**DC 15** Athletics/Thieves' Tools), while Brenna (`A4`) held the stairhead with untriggered *Sacred Flame* and *Tremorsense* showing Floor 3 quiet.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or reactions spent. `AT1` and `AT4` are open (unsearched inside); `AT2` remains padlocked; Rose pointed to Floor 3's `T1` master bedroom for the key (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 17) — The Padlock Snaps (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~20.5 min since waking
Elara stepped into `AT4` and searched the closed cedar wardrobe (`6` Investigation), finding only moth-eaten wool coats, stiff linen shifts, and undisturbed dust with no key or hidden compartment. In the hall, Mara shifted to `AT-C2` and gently asked Rose and Thorn's permission before breaking the lock (`22` Persuasion); Rose eagerly consented, saying they would step back by the beds and telling Mateo (`AT-A2`; *Detect Magic* clear, `6` Perception, `10` Insight) that their "little house" stands uncovered by the window and nobody else is in the room, while Pillo (`22` Perception) scented only dry bone, faded lavender, and dead, unbreathed air. Brunna (`AT-D2`) hooked her crowbar under the corroded verdigris collar and sheared the padlock cleanly off `AT2`'s hasp (`17` Athletics vs. DC 15, Adv.; Bardic Inspiration retained), leaving the door closed and latched. Brenna (`A4`) held the stairhead with untriggered *Sacred Flame* and *Tremorsense* confirming Floor 3 remained quiet.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or pools spent. `AT2` is now unlocked (closed/latched); `AT4`'s wardrobe is empty; `AT1`'s unlocked trunk remains unsearched (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 18) — Ghosts of the Attic & the Hidden Trunk (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~21.0 min since waking
Elara crossed into `AT1` and opened the far-wall wooden trunk (`12` Investigation), finding an untrapped, centuries-old blood-stained bedsheet wrapped around the skeletal remains of an adult woman (no key). At `AT-C2`, Mara gently eased `AT2` open without crossing the threshold (`23` Perception, Nat 20), revealing translucent, ghostly **Rose and Thorn** standing peacefully beside **two small, huddled child skeletons** and an uncovered **miniature dollhouse** replica of the Durst townhouse—which clearly shows a **secret door in the attic storage wall (`AT1`)** opening onto a spiral stair to the cellar. Mateo (`AT-B2`; *Detect Magic* clear, `18` Arcana, `8` Perception, `8` Insight; Pillo `14` Perception) confirmed they are genuine restless spirits and the dollhouse is nonmagical; Rose confirmed the secret cellar door while Thorn whispered that Walter's crib is downstairs and the monster is under the floor. Brunna (`AT-D2`, `8` Perception, Readied Flail untriggered) and Brenna (`A4`, `19` Perception, Readied *Sacred Flame* untriggered, *Tremorsense* confirming Floor 3 quiet) held the hall and stair.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or pools spent. `AT2` is open (peaceful ghosts, child skeletons, revealing dollhouse); `AT1` trunk holds adult female skeleton and wall hides secret cellar stair (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 19) — The Secret Cellar Stair & the Children's Plea (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~21.5 min since waking
Inside `AT1`, Elara's first pass along the partition missed the seam (`6` Investigation, Adv.), but Mateo (`AT-A2`) angled his *Light* staff into the storage room and mapped the dollhouse's proportions onto the real wall (`22` Investigation; *Detect Magic* clear, `~1.0m` left), spotting a hairline seam and recessed spring-catch near the stair-side corner. Guided by Mateo, Elara popped the **secret door** an inch ajar, revealing a cobwebbed stone spiral staircase descending into the cellar without entering. At `AT-C2`, Mara (`16` Persuasion, `12` Insight) learned from Rose and Thorn that their parents wore dark robes to chant with strangers in the cellar's stone crypts and wet tunnels where "the monster" howls; recognizing their raw dread of abandonment, Mara heard Rose plead for the party to carry their bones down to the family crypts to rest. Brunna (`AT-B2`, `9` Perception, Readied Flail untriggered) and Brenna (`A4`, `13` Perception, Readied *Sacred Flame* untriggered, *Tremorsense* confirming Floor 3 quiet) held watch as Brenna caught a faint, damp chanting draft drifting up from the unlatched stair.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or pools spent. `AT1`'s secret cellar stair is unlatched and ajar; Rose and Thorn asked to be laid to rest in the family crypts below (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 20) — Separate Bundles & a Waiting Driver (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~22.0 min since waking
Angling Mateo's *Light* staff (`AT-C2`) across the `AT2` threshold, Elara (`AT2`) and Mara (`AT2` doorway, Help) carefully gathered Rose and Thorn's skeletal remains into two separate, neatly folded linen bundles (`24` Survival, Nat 20 vs. DC 10). Rose (`7` Persuasion) shared their full carved crypt names (*Rosavalda* and *Thornboldt*) alongside their parents' slabs, though she could not recall the cellar's layout. Mateo (`4` Perception, Nat 1; *Detect Magic* clear, `~0.5m` left) confirmed no arcane auras on the remains or doorway, while Pillo (`15` Perception, Adv.) scented damp earth, stale tallow, and rusted iron rising from `AT1` with the upper steps clear. At `AT3`, Brunna (`11` Perception, Readied Flail untriggered) informed Ratka, who refused to descend and chose to wait behind `AT3`'s door. From `A4`, Brenna (`21` Perception, Readied *Sacred Flame* untriggered, *Tremorsense* `~2.5m` left) confirmed Floor 3 quiet and `AT1`'s upper cobwebs undisturbed.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or pools spent. Elara carries Rose and Thorn's two wrapped bone bundles; Ratka stays in `AT3`; the party is ready to form up and descend `AT1`'s secret cellar stair (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 21) — Forming Up at the Secret Stair (December 27, 2026)
**Location:** Attic Hall (`Area 16`), Durst Townhouse · **Time:** ~22.5 min since waking
Ratka barred `AT3` from within as the party formed up at `AT1`'s secret stone spiral stair: Brunna took the vanguard, Elara moved to the stair head carrying Rose and Thorn's two wrapped linen bone bundles, Mara held `B1`, Mateo shifted to `AT-B2` angling his *Light* staff forward (letting *Detect Magic* expire), and Brenna guarded the rear at `A4`. Elara (`12` Perception) and Mateo (`24` Investigation; `5` Perception) confirmed the upper treads and heavy cobwebs are decades undisturbed and untrapped, dropping ~50 ft. straight through the masonry to a cellar landing, while Pillo (`22` Perception, Adv.) scented damp earth, cold mortar, stale tallow, rusted iron, and dry rot with no ambush on the steps. Brunna spent her second *Stonecunning* (`0/2` left, Tremorsense `60 ft.`, `10m`) and confirmed the entire stair and bottom landing are empty, with faint vibrations beyond 60 ft. (`6` Perception), while Mara (`13` Perception) caught distant chant fragments (*"He is the Ancient... He is the Land..."*). Brenna (`5` Perception; *Tremorsense* `~2.0m` left; Readied *Sacred Flame* untriggered) confirmed Floor 3 remained quiet.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); Brunna spent *Stonecunning* (`0/2` left); Mateo's *Detect Magic* expired. The party is formed up at `AT1` and ready to descend the 50-foot spiral stair into the cellar (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 22) — Halfway Down the Secret Spiral (December 27, 2026)
**Location:** Secret Stone Spiral Stair (`AT1` → Cellar, `S5`–`S1`), Durst Townhouse · **Time:** ~23.0 min since waking
The party descended single-file halfway down the 50-foot stone spiral shaft: Elara (`S5`, 25 ft. down, lead with Rose and Thorn's bone bundles), Mara (`S4`, 20 ft.), Mateo (`S3`, 15 ft., *Light* staff angled down-stair), Brunna (`S2`, 10 ft., left palm on stone), and Brenna (`S1`, 5 ft., rear guard as her *Tremorsense* expired). Elara (`14` Perception) confirmed the lower curve untrapped and sighted the rough-hewn cellar landing (`S10`) 25 feet below opening into dark, timber-braced corridors. Mara (`17` Perception) and Mateo (`20` Perception; Pillo `21` Perception, Adv.) distinguished a breathless, unnaturally uniform chorus of ~12+ overlapping voices chanting *"He is the Ancient... He is the Land..."*, faint dripping water, and wet clay/stagnant water/gravesoil scents, with no ambush at the foot of the stairs. Brunna (`15` Perception, 60-ft. Tremorsense `~9.5m` left) confirmed `S10` and 20 feet beyond empty of moving feet, while Brenna (`20` Perception) confirmed the attic behind them dead silent.
**Notable changes & threads:** All 5 PCs remain at full HP (`40/300 XP`); no slots or pools spent; Brenna's *Tremorsense* expired. The party is 25 ft. above the empty cellar landing `S10` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 23) — Reaching the Cellar Landing (December 28, 2026)
**Location:** Durst Townhouse Cellar Landing (`S10`) & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~23.5 min since waking
The party completed their single-file descent to the bottom of the 50-foot secret spiral stair, with Elara stepping onto the rough-hewn cellar T-landing (`S10`) and Mara, Mateo, Brunna, and Brenna stacked on the lowest treads behind her. Careful scouting confirmed no traps, no ambush, and no pursuit from the attic above. Two passages branch from the landing: to the **West (`W1`)**, a quiet, dust-sealed stone burial gallery marked **DURST**, and to the **South (`S11`)**, a damp packed-earth tunnel sloping downward toward the breathless chorus (*"He is the Ancient... He is the Land..."*) and the sharp downward pull of Mateo's compass.
**Notable changes & threads:** No HP or spell slots expended; all five characters at full health. Rose and Thorn's wrapped bone bundles remain with Elara; the Durst family crypts lie immediately west (`W1`) while the chanting source lies deeper south (`S11`). See `PARTY_STATE.md` for full live state.

### Scene 1 (Turn 24) — Laying Rose and Thorn to Rest (December 28, 2026)
**Location:** Durst Family Crypts (`W1`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~24.5 min since waking
Elara stepped into the western Durst family crypt gallery (`W1`) while Mara (`S10`), Mateo (`S9`), Brunna (`S8`), and Brenna (`S6`) shifted into support positions. Mara's initial glance (`8` Perception) caught only the broad **DURST** header in the gloom, but Mateo's angled *Light* staff (`16` Investigation) revealed five recessed limestone slabs: mortared tombs for **Gustav** and **Elisabeth Durst**, a tiny blank infant niche, and two untouched dry-fitted crypts for **Rosavalda** and **Thornboldt Durst**, while Pillo (`16` Perception, Adv.) warned of a faint dry chitin-and-rot tang seeping from hairline cracks around Elisabeth's seal. Guided by Mateo, Elara (`6` Survival) interred both wrapped bone bundles in the children's niches; a brief warm draft and two grateful whispers (*"Thank you..."*) marked their spirits' peace, though the second heavy slab grated loudly across the flagstones toward `S11`. Brunna (`9` Perception/Tremorsense) confirmed the stone landing clear but could not tell whether anything deeper in `S11`'s packed earth reacted, while Brenna (`20` Perception) confirmed the upper shaft silent.
**Notable changes & threads:** All 5 PCs remain at full HP with no slots spent and earn `+15 XP` each (`55/300 XP`, Level 1) for laying Rose and Thorn to rest; Elisabeth's cracked slab was left sealed, and a loud stone scrape just echoed down the chanting **South (`S11`)** tunnel (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 25) — Something Lurking South of the Crypts (December 28, 2026)
**Location:** South Tunnel Mouth (`S11`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~25.0 min since waking
Regrouping from the Durst family crypts by turn order, Mara stepped to the mouth of the southern tunnel (`S11`), freeing the narrow cellar landing (`S10`) for Elara, while Mateo (`S9`, angling his *Light* staff south), Brunna (`S8`), and Brenna (`S6`, rear guard) held the lower treads. Mara (`7` Perception) and Mateo (`10` Perception; compass still dipping straight down and slightly south) heard only the unbroken breathless chant (*"He is the Ancient... He is the Land..."*) and steady water drips. However, Pillo (`18` Perception, Adv.) warned of a freshly stirred stench of grave-rot and old carrion ~30–40 ft. down `S11`, and Elara (`16` Perception) spotted fresh drag-marks, bare muddy footprints at ~20 ft., and a pale shape shifting behind a rotted timber post ~35–40 ft. south where stonework resumes. Brunna (`11` Perception/Tremorsense) confirmed `W1` and `S10` dead still through the stone, while Brenna (`11` Perception) kept the quiet upper shaft covered.
**Notable changes & threads:** All 5 PCs remain at full HP (`55/300 XP`, Level 1) with no slots or pools spent; a pale, carrion-scented watcher is lurking ~35–40 ft. down `S11` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 26) — Standoff at the South Tunnel Mouth (December 28, 2026)
**Location:** South Tunnel Mouth (`S11`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~25.5 min since waking
All five party members held their positions and Readied ranged or melee responses along `S11`–`S6` (Elara longbow at `S10`, Mara shortbow at `S11`, Mateo *Fire Bolt* at `S9` while flattening to the wall to open a passing lane for Brunna, Brunna greatsword at `S8`, and Brenna *Sacred Flame* at `S6`, noting *Healing Word* cannot be Readied as a Bonus Action). Rather than charging into Mateo's bright *Light*, the gaunt, ash-gray stalker behind the rotted timber post (~35–40 ft. south) let out a wet hiss and pulled half a step back into full cover, so no Readied triggers occurred and no attacks or slots were expended. Pillo (`11` Perception, Adv. vs. DC `12`) confirmed the grave-rot stench stayed stationary at ~35–40 ft., while Brunna's 60-ft. Tremorsense (`19` Perception) detected **two** bare-footed movers on the stonework beyond the packed-earth gap—one crouched behind the timber post (~35–40 ft. south) and a second pacing softly just around a stone bend (~45–50 ft. south).
**Notable changes & threads:** All 5 PCs remain at full HP (`55/300 XP`, Level 1) with no slots or arrows spent; two pale stalkers are holding the stone bend ~35–50 ft. down `S11`, and Mateo has cleared a passing lane at `S9` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 27) — Brunna Takes Point at the Tunnel Mouth (December 28, 2026)
**Location:** South Tunnel Mouth (`S11`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~26.0 min since waking
Using Mateo's flattened passing lane at `S9`, Mara fell back `S11 → S7` (`30 ft.` exact under D&D 2024 ally difficult-terrain rules; spiral curve blocks LOS to `S11`) while Brunna (played by Manuel this turn due to Claude lane quota exhaustion until ~12:47am EST Dec 29) advanced `S8 → S11` (`20 ft.`) to take point at the tunnel mouth, staying ~35–40 ft. from the nearest stalker with greatsword low and challenging them into the light. Elara (`S10`, `19` Perception) confirmed the 25-foot packed-earth slope untrapped and spotted pale fingers gripping behind the rotted timber post ~35–40 ft. south; Pillo (`13` Perception, Adv.) confirmed the grave-rot stench held at the post while a fainter draft pulled deeper south. Brunna's 60-ft. Tremorsense (`20` Perception) tracked the lead stalker crouching in full cover behind the post while the second bare-footed mover padded deeper around the stone bend to ~55–60 ft. south near a branching stone passage. Neither stalker advanced or exposed itself, so all five Readied actions (Elara longbow, Mara shortbow, Mateo *Fire Bolt*, Brunna greatsword, Brenna *Sacred Flame*) went untriggered.
**Notable changes & threads:** All 5 PCs remain at full HP (`55/300 XP`, Level 1) with no slots or arrows spent; Brunna holds point at `S11` and Mara is at `S7`, while the second stalker has shifted toward a stone branch ~55–60 ft. south (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 28) — Brunna Charges the Ghouls; Combat Begins (December 28, 2026)
**Location:** South Tunnel (`T30`–`T45`), Tunnel Mouth (`S11`), & Lower Spiral Stair (`S9`–`S6`) · **Time:** ~26.1 min since waking
Brunna (played by Manuel while her Claude lane quota resets ~12:47am EST Dec 29) broke the standoff, charging `S11 → T30` (`30 ft.` exact D&D 2024 Dwarf speed) into `5 ft.` melee reach of the timber post (`T35`) and cleaving the lurking **ghoul (`G1`)** around cover (`20` to hit, `12` slashing; Bardic Inspiration saved). As Brunna surged down the slope, Elara slid into `S11`, Mara stepped `S7 → S8`, Mateo held `S9` (Pillo `12` Perception, Adv.), and Brenna held `S6` (*Guidance* failed—out of Touch range at `15 ft.` and incompatible with Readying *Sacred Flame*). When `G1` lunged out of cover, Elara's Readied Longbow hit (`16`, `4` piercing + Slow `-10 ft.`, dropping `G1` to `6/22 HP`) while Mateo's Readied *Fire Bolt* missed (`7`); Mara (`S8`) and Brenna (`S6`) lacked LOS around the spiral curve. `G1` clawed Brunna (`21`, `3` slashing -> `10/13 HP`), but Brunna shrugged off its paralytic venom (`22` CON save vs. DC `10`), while **Ghoul 2 (`G2`, `22/22 HP`)** sprinted around the stone bend to `T45`.
**Notable changes & threads:** Combat Round 1 (Turn 29) begins with Initiative `Brenna 19 → Brunna 18 → Ghouls 15 → Mara 12 → Mateo 9 (Alert) → Elara 5`; Brunna is at `10/13 HP`, Elara spent 1 arrow (`19/20`), no spell slots spent (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 29 / Combat Round 1) — Ghoul 1 Slain, Ghoul 2 Bloodied (December 28, 2026)
**Location:** South Tunnel (`T5`, `T30`–`T35`), Tunnel Mouth (`S11`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`) · **Time:** ~26.2 min since waking
Brenna opened Combat Round 1 by descending `S6 → S10` (`20 ft.`), hitting `G1` with *Sacred Flame* (`3` DEX save fail, `2` radiant -> `4/22 HP`), and casting *Shield of Faith* (free use `0/1`, Conc.) on Brunna (`AC 17 → 19`). Brunna (played by Manuel while Claude lane quota resets ~12:47am EST Dec 29) held `T30`, spent her held Bardic Inspiration (`11 + 2 = 13`), and cleaved `G1` dead (`10` slashing, `0/22 HP` at `T35`). `G2` bounded `T45 → T35` over its kin's corpse and clawed at Brunna (`17`), but *Shield of Faith* deflected the strike. Mara slipped `S8 → T5` (`30 ft.` exact via Mateo's flattened `S9` lane) and landed *Vicious Mockery* on `G2` (`9` WIS save fail, `6` psychic -> `16/22 HP` + Disadvantage on its next attack). Mateo held `S9` and threaded *Fire Bolt* past Half Cover (`16` vs AC `14`, `8` fire -> `G2` `8/22 HP`, Bloodied), while Elara (`S11`) shifted *Hunter's Mark* onto `G2` but missed with her longbow (`9` vs AC `14`; arrows `19 → 18/20`).
**Notable changes & threads:** Combat Round 2 (Turn 30) begins with `Brenna (19) → Brunna (18) → G2 (15) → Mara (12) → Mateo (9) → Elara (5) → DM`; `G1` is dead, `G2` is Bloodied (`8/22 HP`, Disadv next attack, *Hunter's Mark*) at `T35`, Brunna is at `10/13 HP` (AC `19`, BI spent), Brenna holds Conc. on *Shield of Faith*, and Elara holds Conc. on *Hunter's Mark* (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 30 / Combat Round 2) — Ghoul 2 Slain; Combat Over (December 28, 2026)
**Location:** South Tunnel (`T5`, `T30`–`T35`), Tunnel Mouth (`S11`), Cellar Landing (`S10`), & Lower Spiral Stair (`S9`) · **Time:** ~26.3 min since waking
Brenna (`S10`) held Concentration on *Shield of Faith* over Brunna (`AC 19`) and seared the bloodied second ghoul (`G2`) at `T35` with *Sacred Flame* (`6` radiant, dropping it to `2/22 HP`). Brunna (`T30`, played by Manuel while her Claude lane quota resets ~12:47am EST Dec 29) slipped on the mud for a Natural 1 miss with her greatsword, but **Graze** mastery dealt `3` slashing damage and felled `G2` (`0/22 HP`) across `G1`'s corpse before Initiative 15 could act. Mara (`T5`), Mateo (`S9`), and Elara (`S11`) stood down as combat ended with zero PC damage in Round 2; neither ghoul corpse carried coins, weapons, or usable gear.
**Notable changes & threads:** Combat over; party earns `+80 XP` each (`2 × Ghoul`, `400 XP` ÷ 5) for **`135/300 XP`** (Level 1, no level-up). Brunna is at `10/13 HP` (`AC 19` while *Shield of Faith* lasts `~0.8m`, Tremorsense `~6.2m`), Elara's *Hunter's Mark* Concentration (`~48.7m`) is targetless (movable via BA per 2024 rules), and **Elara Vance** opens **Exploration Turn 31** facing the south stone bend (`T45+`) and chanting below (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 31) — Regrouping & Scouting the Four-Way Stone Bend (December 29, 2026)
**Location:** South Tunnel (`T10`–`T35`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~26.8 min since waking
Regrouping after the ghoul fight, Brunna (back on her Claude lane) held `T30` and used *Second Wind* (`7` HP -> `13/13 HP`, `1/2` left) while confirming via 60-ft. Tremorsense (`12` Perc) that the stone bend and intersection ahead were clear of movement. Mateo moved `S9 → T10` with *Light* angled south (`19` Inv), verifying no traps or wards at the timber-shored seam into an older, cult-worn subterranean stone gallery, while Brenna held `S10` maintaining *Shield of Faith* (`23` Perc, Nat 20) and confirmed `W1`'s crypt seals remained completely still. Elara advanced `S11 → T35` (`21` Perc) and Mara `T5 → T25` (`20` Perc), spotting an empty **four-way stone intersection (`T55`–`T60`)** beyond the bend: bare-footed drag-marks and faint dry rustling down the **east** branch, an unexplored **west** branch, and a **south** archway toward the breathless chanting and a distant hollow splash.
**Notable changes & threads:** All 5 PCs are at full HP (`135/300 XP`, Level 1); Brunna spent 1 *Second Wind* (`1/2` left), *Shield of Faith* has `~0.3 min` (`3 rds`) remaining, and **Elara Vance** opens **Exploration Turn 32** facing the four-way intersection (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 32) — Advancing into the Four-Way Stone Intersection (December 29, 2026)
**Location:** South Tunnel (`T35`, `T45`, `T50`, `T55`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~27.3 min since waking
The vanguard advanced around the stone bend as Mateo (`T10 → T35`) carried *Light* forward (bright to `T55`, dim to `T75`). Elara (`T35 → T55`, `16` Perc) confirmed the four-way intersection free of traps and mapped its three branches: **east** (~25 ft. to a rough-cut chamber strewn with dry straw, gnawed bones, and rags with intermittent dry rustling), **west** (~20 ft. to a heavy iron-banded wooden door set flush in stone), and **south** (low archway descending a damp stone stair toward the swelling chant and slow hollow splash). Mara (`T25 → T50`, `4` Perc, Nat 1) had her listening drowned out by the echoing chant; Mateo (`T35`, `9` Inv) was too far back to inspect fine floor seams; Brunna (`T30 → T45`, `5` Tremorsense) felt no heavy charging strides; and Brenna (`S10`, `10` Perc) held the cellar landing as `W1` stayed quiet.
**Notable changes & threads:** `~0.5 min` elapsed (`~27.3 min` total); *Shield of Faith* **expired** (Brunna `AC 19 → 17`, Brenna Conc. free). All 5 PCs remain at full HP (`135/300 XP`, Level 1), and **Elara Vance** opens **Exploration Turn 33** from `T55` choosing among the east chamber, west door, or south stair (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 33) — West Door Recon & Cleared East Ghoul Lair (December 29, 2026)
**Location:** South Tunnel (`T45`, `T50`, `T55`, `W-Door`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~27.8 min since waking
Elara (`T55 → W-Door`, ~20 ft. west) inspected the heavy iron-banded oak door in darkvision (`3` Inv, Nat 1) but could not determine whether its corroded latch was trapped, locked, or swollen shut, though nothing triggered. Mara (`T50 → T55`, `10` Perc) covered the intersection while Mateo (`T35 → T50`, `21` Inv) angled his *Light* staff east and confirmed the bone-and-straw chamber was the lair of the two slain ghouls—only **two pale cellar rats** remained gnawing marrow—and spotted a **tarnished iron key** on a frayed cord half-under a stained rag near the far nest. Brunna held `T45` (`8` Tremorsense, as Mateo took `T50`) and Brenna held `S10` (`16` Perc, straight roll—*Detect Poison and Disease* not active/applicable), confirming no heavy threats east/south or from the rear (`W1`/`S9`).
**Notable changes & threads:** `~0.5 min` elapsed (`~27.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1). The east ghoul lair is cleared and holds a **tarnished iron key**; **Elara Vance** opens **Exploration Turn 34** at `W-Door` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 34) — Tarnished Key Retrieved & Tremorsense Sweep (December 29, 2026)
**Location:** South Tunnel (`T50`, `T55`, `T60`, `W-Door`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~28.3 min since waking
Mateo (`T50 → T60`, 10 ft. past Mara) angled *Light* into the east ghoul lair and cast *Mage Hand* (`10` Dex check vs. DC 10) to lift the **tarnished iron key** by its frayed cord from beneath the stained rag without startling the two pale cellar rats, bringing the heavy notched key safely to hand. Brunna stepped into the bend Mateo vacated (`T45 → T50`, 5 ft. by coordinates) and read the stone via 60-ft. Tremorsense (`19` Perc), confirming only the two rats east, stillness beyond `W-Door`, and a ~20–25 ft. descending southern stair with no climbing footsteps (only a faint rhythmic bedrock pulse from deeper below). Elara (`W-Door`, `5` Perc, Nat 1), Mara (`T55`, `5` Perc), and Brenna (`S10`, `8` Perc) heard/spotted no new threats.
**Notable changes & threads:** `~0.5 min` elapsed (`~28.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1). Mateo holds the **tarnished iron key** at `T60`; **Elara Vance** opens **Exploration Turn 35** at `W-Door` (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 35) — West Door Unlocked & Trap-Free (December 29, 2026)
**Location:** South Tunnel (`T55`, `W-Door`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~28.8 min since waking
Mateo crossed from `T60` past Mara to `W-Door` with *Light* and the tarnished iron key (`19` Inv), verifying no mechanical traps or arcane wards on the lockplate or stone jamb and confirming the key's notched bit matched the old Barovian lock. Handed the key, Elara (`13` Inv) eased the stiff, rust-bound bolt cleanly back with a muffled *clunk*, leaving `W-Door` unlocked (still closed) and leaking a cool, dry draft smelling of old dust, paper, and stale tallow. Mara held `T55` (`11` Perc), Brunna stepped up beside her (`T50 → T55`, `6` Tremorsense), and Brenna held `S10` (`6` Perc); no new threats emerged from the south stair or rear.
**Notable changes & threads:** `~0.5 min` elapsed (`~28.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1). Elara holds the **tarnished iron key** at the unlocked, trap-free `W-Door` and opens **Exploration Turn 36** (`PARTY_STATE.md` holds full live state).

### Scene 1 (Turn 36) — Cultist Vestry Beyond the West Door (December 29, 2026)
**Location:** South Tunnel (`W-Door` / `W-Room` threshold, `T55`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~29.3 min since waking
Elara pushed `W-Door` ajar and confirmed the dry `15 × 20 ft.` stone chamber beyond (`W-Room`) was empty and clear of threshold traps while Mateo angled *Light* inside, revealing an untouched cultist vestry holding two black hooded robes, a desk with an open ledger, a red-wax windmill-and-skull sealed letter, a tarnished iron ceremonial dagger, and a closed iron-bound footlocker underneath. Mara and Brunna held `T55`, confirming solid stone in `W-Room`, empty upper south stairs, and the slow slosh of standing water echoing from a flooded hall below, while Brenna confirmed `W1` and `S11` remained still.
**Notable changes & threads:** All PCs at full HP (`135/300 XP`, Level 1); `W-Door` is ajar and `W-Room` is ready to search (`~3.2m` left on Brunna's Tremorsense). Elara opens Turn 37 — see `PARTY_STATE.md`.

### Scene 1 (Turn 37) — Durst Ledger & Vestry Inspection (December 29, 2026)
**Location:** Cultist Vestry (`W-Room`), South Tunnel (`T55`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~30.3 min since waking
Elara stepped into `W-Room` (`16` Inv) and confirmed the wooden desk, ajar side drawer, and iron-bound footlocker underneath are untrapped and that the footlocker's rusted latch is **unlocked** (still closed). Mateo followed with *Light* (`15` Inv) and read the Durst ledger, uncovering decades of tithes to *"the Priests of Osybus"* by G. and E. Durst and a frantic final entry blaming the nursemaid's child **Walter** and Elisabeth's rite (*"One must die"*). He also noted the unbroken crimson windmill-and-skull letter addressed *"To Gustav, upon the hour of our reckoning — S."* and confirmed the serpent-etched iron dagger is centuries old and non-magical. Mara (`T55`, `14` Perc), Brunna (`T55`, `22` Tremorsense—confirming an empty lower landing with ankle-deep water ~20–25 ft. down), and Brenna (`S10`, `22` Perc) confirmed no approaching threats.
**Notable changes & threads:** `~1.0 min` elapsed (`~30.3 min` total); all 5 PCs at full HP (`135/300 XP`, Level 1); Brunna's Tremorsense has `~2.2m` left. Elara opens **Exploration Turn 38** inside `W-Room` — see `PARTY_STATE.md`.

### Scene 1 (Turn 38) — Vestry Footlocker Loot & Sealed Letter Clues (December 29, 2026)
**Location:** Cultist Vestry (`W-Room`), South Tunnel (`T55`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~31.3 min since waking
Elara opened the unlocked footlocker in `W-Room` (`11` Inv), uncovering a leather pouch (**11 gp, 60 sp**), **3 red-waxed tallow candles**, a tarnished **silver-plated censer** (~25 gp), a **Potion of Healing**, and a **silvered dagger**. Her hasty check (`5` Inv) of the ajar desk drawer (dried inkpots, brittle quills, red wax stub) and the two hanging black robes turned up nothing obvious, leaving the robes' deep linings unsearched. Mateo (`18` Inv) left the crimson windmill-and-skull seal unbroken and noted the aristocratic *"S."* script carries a faint scent of **clove and damp earth** (matching Ratka's Daggerford courier) and arrived the exact night the Durst ledger's tithes ceased. At `T55`, Mara (`21` Perc) realized the chanting below lacks breathing pauses—echoing like a disembodied chorus—while Brunna (`11` Tremorsense, `~1.2m` remaining) and Brenna (`S10`, `13` Perc) confirmed no approaching threats.
**Notable changes & threads:** `~1.0 min` elapsed (`~31.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); Brunna's Tremorsense is nearly spent (`~1.2m`). Elara opens **Exploration Turn 39** inside `W-Room` — see `PARTY_STATE.md`.

### Scene 1 (Turn 39) — Robe Lining Warning, Regroup at T55 & Tremorsense Expiry (December 29, 2026)
**Location:** Cultist Vestry (`W-Room`), South Tunnel (`T55`) & Cellar T-Landing (`S10`), Durst Townhouse Cellar · **Time:** ~32.3 min since waking
Elara (`W-Room`, `15` Inv) stowed the *Potion of Healing*, **silvered dagger**, and coin pouch (**11 gp, 60 sp**) and searched the hanging black robes' deep inner linings, finding a **tarnished silver signet ring** (~10 gp, windmill-and-skull crest) and a **cultist warning slip** (*"The shambling hunger below answers only to blood on the dais; keep to the dry ledge when the chant rises"*). Mateo (`W-Room → T55`, `17` Perc) carried *Light*, the Durst ledger, and the **unbroken** crimson-sealed *"S."* letter to the crossing—keeping the seal intact because Brenna chose to hold `S10`. At `T55`, Mara (`23` Perc, Nat 20) heard a slow, heavy *drag* circling in the flooded hall below with nothing climbing the stairs, while Brunna (`11` Tremorsense) felt no approaching footfalls before her **Tremorsense expired**; Brenna (`S10`, `15` Perc) confirmed `W1` and `S11` remained dead still.
**Notable changes & threads:** `~1.0 min` elapsed (`~32.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); Brunna's Tremorsense is expired. Elara opens **Exploration Turn 40** in `W-Room` — see `PARTY_STATE.md`.

### Scene 1 (Turn 40) — Full Party Regrouped at T55 (December 29, 2026)
**Location:** South Tunnel Four-Way Intersection (`T55`), Durst Townhouse Cellar · **Time:** ~33.3 min since waking
Elara stepped out of `W-Room` to `T55`, sharing the cultist warning slip and tarnished silver signet ring with the others. Comparing the ring beside the unbroken *"S."* letter (`17` Inv), Mateo confirmed the windmill-and-skull crest is an exact die-match to the Durst cult's emblem, though the letter's crimson wax is far finer than the vestry drawer's stub and its aristocratic hand contrasts with the hurried scrawl on the slip; he called Brenna forward from `S10`, keeping the seal intact until all five stood together. Watching the south stair, Mara (`13` Perc) confirmed the upper steps remained clear, while Brunna (`22` Perc) tracked the wet, lumbering *drag* below circling a central stone dais with water lapping against dry perimeter stone ledges. Brenna marched from `S10` through `S11` to `T55` (`6` Perc), regrouping all five adventurers in the bright crossing.
**Notable changes & threads:** `~1.0 min` elapsed (`~33.3 min` total); all 5 PCs are together at `T55` at full HP (`135/300 XP`, Level 1) with the *"S."* seal still unbroken and ready to open. Elara opens **Exploration Turn 41** — see `PARTY_STATE.md`.

### Scene 1 (Turn 41) — Strahd's Letter Opened & Flooded Hall Rhythm Mapped (December 29, 2026)
**Location:** South Tunnel Four-Way Intersection (`T55`), Durst Townhouse Cellar · **Time:** ~34.3 min since waking
While Elara (`9` Perc), Mara (`10` Perc), Brunna (`18` Perc), and Brenna (`21` Perc) held watch at `T55`, Mateo (`23` Inv, `18` Hist) cleanly lifted the crimson windmill-and-skull wax seal intact—releasing a sharp breath of **clove and damp earth** matching Ratka's Daggerford courier—and read the unnaturally crisp *"S."* letter aloud. Addressed to Gustav Durst on the night the ledger's tithes ended, the letter scorns the Dursts' Priests of Osybus cult and their desperate rite over the nursemaid's child (**Walter**), declaring *"I am the Ancient. I am the Land."* and leaving their house as a monument to their folly for all who wander into his mists. Mateo recognized the ancient Barovian feudal oath of **Strahd von Zarovich**. All upper approaches remained clear; Brunna and Brenna confirmed the heavy wet *drag* below keeps circling the central dais without climbing, with Brenna catching a distinct pause beside the dais whenever the disembodied chant swells while the dry perimeter stone ledges stay untouched by the lapping water.
**Notable changes & threads:** `~1.0 min` elapsed (`~34.3 min` total); all 5 PCs remain at `T55` at full HP (`135/300 XP`, Level 1); the *"S."* letter is opened (seal preserved intact). Elara opens **Exploration Turn 42** — see `PARTY_STATE.md`.


### Scene 1 (Turn 42) — Vestry Cleared & Dry Perimeter Ledge Confirmed (December 30, 2026)
**Location:** South Tunnel Four-Way Intersection (`T55`) & Top of South Stair, Durst Townhouse Cellar · **Time:** ~34.8 min since waking
Elara (`T55 → W-Room → T55`, `13` Perc) retrieved the **tarnished silver-plated censer** (~25 gp) and **3 red-waxed tallow candles** from the vestry's open footlocker and confirmed the south steps empty. Stowing Strahd's letter in the Durst ledger, Mateo (`15` Inv) cleared the 20–25 ft. south stair and lower landing lip of traps or inscriptions and spotted a **continuous ~5-ft.-wide dry stone perimeter ledge** hugging the flooded hall's walls off both flanks of the bottom step. Stepping onto the **first south stair step**, Brunna (`12` Perc, Darkvision 120 ft.) confirmed solid dry ledges and glimpsed a hulking, sodden, shambling mass of rot and refuse dragging itself slowly around the far side of the central dais without turning toward the stairs. Mara (`9` Perc) and Brenna (`8` Perc) held `T55` with all upper approaches clear.
**Notable changes & threads:** `~0.5 min` elapsed (`~34.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); vestry footlocker loot is now fully claimed by Elara, and Brunna stands on the first south stair step. Elara opens **Exploration Turn 43** — see `PARTY_STATE.md`.


### Scene 1 (Turn 43) — Single-File Descent to the Flooded Ritual Hall (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~35.3 min since waking
Descending the damp south stair in disciplined single file (**Brunna → Mateo → Mara → Elara → Brenna**), the party kept dry-shod without overtaking the vanguard, entering the water, or disturbing the dais. Brunna (`first south stair step → W-Ledge-1`, `8` Perc, Darkvision `120 ft.`) anchored the first square of the west dry perimeter ledge above the ankle-deep water. From the bottom step behind her, Mateo (`17` Inv) angled his *Light* staff across the ~40 × 40 ft. hall, confirming **no fresh blood on the dry central dais** (only old dried stains on a rough altar), solid trap-free stonework on the west ledge, and a slow, predictable clockwise circuit by the hulking shambling mass around the dais (pausing beside the altar whenever the disembodied chant crests while ignoring the dry ledge). Behind him, Mara (`lower stair`, `14` Perc) spotted shallow wall alcoves and a **far south stone archway** reachable via the perimeter ledge; Elara (`mid-stair`, `18` Perc) confirmed no secondary threats in the water or alcoves, spotted **raised iron portcullis teeth** in the south archway, and noted a clear window along the west ledge while the mass rounds the far east curve; Brenna (`upper stair`, `11` Perc) confirmed `T55` remained quiet behind them.
**Notable changes & threads:** `~0.5 min` elapsed (`~35.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; marching order holds on the descent (`Brunna [W-Ledge-1] → Mateo [bottom step] → Mara [lower stair] → Elara [mid-stair] → Brenna [upper stair]`). Elara opens **Exploration Turn 44** — see `PARTY_STATE.md`.


### Scene 1 (Turn 44) — Vanguard Advance & Portcullis Winch Mapped (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-3`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~35.8 min since waking
Keeping strict single-file discipline without overtaking the vanguard, entering the water, or disturbing the dais, Brunna (`W-Ledge-1 → W-Ledge-3`, `9` Perc, Darkvision `120 ft.`) tested the flagstones and advanced ten feet south along the dry west perimeter ledge while the shambling mass stayed on its far east curve. Claiming the vacated square behind her, Mateo (`bottom step → W-Ledge-1`, `23` Inv) brought *Light* onto the ledge, confirming the **west ledge flagstones are trap-free** all the way to the south wall and identifying a **rusted iron winch-and-ratchet** on the far south archway's west jamb holding the raised portcullis on a taut, corroded chain (no ledge traps, though the rusted pawl looks brittle if jarred). Holding the lower stair to keep the landing clear, Mara (`19` Perc) traced the arch's vertical stone guide grooves, taut chain, and a dark, dry passage continuing beyond. Elara held `mid-south stair` behind Mara rather than overtaking the line (`22` Perc), confirming **all western wall alcoves are empty** and clocking the mass finishing its east-side pause as the disembodied chant dips; Brenna (`upper stair`, `13` Perc) confirmed `T55` and the upper tunnels remained quiet behind them.
**Notable changes & threads:** `~0.5 min` elapsed (`~35.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`W-Ledge-3`) · Mateo (`W-Ledge-1`) · Mara (`lower south stair`) · Elara (`mid-south stair`) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 45** — see `PARTY_STATE.md`.


### Scene 1 (Turn 45) — Line Tightened & Portcullis Rigging Cleared (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-3`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~36.3 min since waking
Keeping single-file discipline without entering the water, disturbing the dais, or touching the rusted winch, the rear tightened up behind the vanguard. Mara (`lower south stair → bottom south stair step`) stepped onto the dry bottom step `5 ft.` behind Mateo with a readied shortbow shot (`+5`, untriggered as the mass stayed in the water). Rather than squeezing past Mara and Mateo along the wet edge onto `W-Ledge-2`, Elara (`mid-south stair → lower south stair`, `17` Perc) advanced in marching order into Mara's vacated step, confirming the western alcoves and near waterline remained clear. Holding `W-Ledge-1` with his *Light* staff steady and touching nothing, Mateo (`22` Inv) confirmed the **iron portcullis hangs ~7 ft. high** on the taut, corroded chain and a **single brittle iron ratchet pawl**, with clear vertical stone guide grooves and **no pressure plates, tripwires, or arcane wards** linking the dry ledge to the winch—safe to pass beneath provided nobody jars the pawl or chain. Holding `W-Ledge-3`, Brunna (`20` Perc, Darkvision `120 ft.`) confirmed the west-to-south ledge corner and south archway waterline were clear of lurkers and tracked the shambling mass dragging around the **southeast curve of the central dais** (`~15–20 ft.` of water from the dry ledge, ignoring them); Brenna (`upper south stair`, `9` Perc) heard nothing approaching from `T55`.
**Notable changes & threads:** `~0.5 min` elapsed (`~36.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`W-Ledge-3`) · Mateo (`W-Ledge-1`) · Mara (`bottom south stair step`) · Elara (`lower south stair`) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 46** — see `PARTY_STATE.md`.


### Scene 1 (Turn 46) — Brunna Reaches `W-Ledge-4` & South Corridor Cleared (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~36.8 min since waking
Holding dry-stone discipline without entering the ankle-deep water, putting blood on the central dais, or touching the rusted winch, Brunna (`W-Ledge-3 → W-Ledge-4`, `13` Perc, Darkvision `120 ft.`) eased five feet south toward the southwest corner, confirming clear dry flagstones and a dark, dry corridor extending beyond the south archway. Holding `W-Ledge-1` with his *Light* staff angled south, Mateo (`20` Inv) confirmed the **passage beyond the raised portcullis** is a narrow (`~5-ft.`-wide), dry, hand-chiseled stone corridor with worn, solid flagstones and **no visible pressure plates, tripwires, or arcane wards** at the threshold, giving ample `~7-ft.` clearance for single-file passage so long as nobody jars the brittle west-jamb pawl. Mara (`bottom south stair step`) held dry cover with a readied shortbow shot (`+5`, untriggered as the mass ignored the dry ledge). Because Mara held the bottom step and Mateo held `W-Ledge-1`, single-file order kept Elara at `lower south stair` (`18` Perc) rather than overtaking two allies onto `W-Ledge-2`; she confirmed the portcullis chain hung steady and tracked the sodden shambling mass dragging past the **south curve of the central dais** (`~15–20 ft.` of water away). Holding `upper south stair`, Brenna (`16` Perc) confirmed `T55` and the upper tunnels remained quiet behind them.
**Notable changes & threads:** `~0.5 min` elapsed (`~36.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`W-Ledge-4`) · Mateo (`W-Ledge-1`) · Mara (`bottom south stair step`) · Elara (`lower south stair`) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 47** — see `PARTY_STATE.md`.


### Scene 1 (Turn 47) — Line Advances Along West Ledge (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~37.3 min since waking
Keeping dry-stone discipline without entering the ankle-deep water, putting blood on the central dais, or touching the rusted winch, the line shifted smoothly forward in single file. Mateo (`W-Ledge-1 → W-Ledge-3`, `8` Inv) advanced ten feet south to close up five feet behind Brunna, bringing bright *Light* to the southwest corner, raised portcullis, and start of the dry south exit corridor (spotting no new hidden seams or mechanisms in the water's glare). The moment Mateo vacated `W-Ledge-1` forward, Mara's readied movement triggered cleanly (`bottom south stair step → W-Ledge-1`, `10 ft.` behind Mateo). Following a heartbeat behind in single file, Elara (`lower south stair → bottom south stair step`, `10` Perc) claimed Mara's vacated square, confirming the taut portcullis chain hung steady and the near waterline remained undisturbed. Holding `W-Ledge-4` clear of the winch and threshold, Brunna (`6` Perc, Darkvision `120 ft.`) kept watch as the hulking sodden mass dragged slowly past the **southwest curve of the central dais** (`~15–20 ft.` away, ignoring dry stone); Brenna (`upper south stair`, `17` Perc, free *Shield of Faith* remaining `0/1`) confirmed `T55` and the upper tunnels stayed dead quiet while the disembodied chant dipped into a low trough.
**Notable changes & threads:** `~0.5 min` elapsed (`~37.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`W-Ledge-4`) · Mateo (`W-Ledge-3`) · Mara (`W-Ledge-1`) · Elara (`bottom south stair step`) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 48** — see `PARTY_STATE.md`.


### Scene 1 (Turn 48) — Rear Closes Onto West Ledge & South Corridor Confirmed Clear (December 30, 2026)
**Location:** South Stair & West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~37.8 min since waking
Keeping single-file dry-stone discipline without entering the ankle-deep water, putting blood on the central dais, or touching the rusted winch, chain, or pawl, the rear closed onto the west ledge. Mara (`W-Ledge-1 → W-Ledge-2`, `10` Perc) eased five feet south behind Mateo, clearing `W-Ledge-1` so Elara (`bottom south stair step → W-Ledge-1`, `11` Perc) could step off the stairs into single file behind her (no two allies sharing a square; taut chain still, near waterline calm). Holding `W-Ledge-3` with his *Light* staff raised and touching nothing, Mateo (`19` Inv) confirmed the first twenty feet of the narrow (`~5-ft.`-wide) hand-chiseled south corridor beyond the raised portcullis have solid, worn flagstones with no pressure plates, tripwires, concealed seams, or arcane wards. Holding `W-Ledge-4` well clear of the winch and threshold, Brunna (`19` Perc, Darkvision `120 ft.`) tracked the hulking sodden mass dragging past the **west curve of the central dais** (`~15–20 ft.` of water away, curving back toward the north arc as the chant began to swell again) and confirmed the dark south corridor mouth stands empty down the straight stretch. Holding `upper south stair`, Brenna (`12` Perc, free *Shield of Faith* remaining `0/1`) confirmed `T55` and the upper tunnel remained quiet behind them.
**Notable changes & threads:** `~0.5 min` elapsed (`~37.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`W-Ledge-4`) · Mateo (`W-Ledge-3`) · Mara (`W-Ledge-2`) · Elara (`W-Ledge-1`) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 49** — see `PARTY_STATE.md`.


### Scene 1 (Turn 49) — Brunna Breaches Portcullis & Readied Line Advances (December 30, 2026)
**Location:** South Stair, West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-4`), & South Exit Corridor (`Corr-1`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~38.3 min since waking
Keeping disciplined single-file dry-stone order without entering the ankle-deep water, putting blood on the central dais, or touching the rusted winch, chain, or pawl, the vanguard crossed beneath the raised portcullis. Holding `W-Ledge-1`, Elara (`14` Perc) covered the line with her longbow nocked, confirming the taut corroded chain hung still and the waterline remained calm. Passing wide of the west jamb, Brunna (`W-Ledge-4 → Corr-1`, `12` Perc, Darkvision `120 ft.`) stepped cleanly beneath the ~7-ft.-high iron teeth into the first 5-ft. square of the narrow, dry south corridor, confirming the straight hand-chiseled passage ahead stood empty while the hulking sodden mass dragged across the **north arc of the central dais** (`~15–20 ft.` of water away) as the disembodied chant crested. Holding `W-Ledge-3` with his *Light* staff raised (`11` Inv, no new seams or arcane wards), Mateo triggered his readied follow into **`W-Ledge-4`** (`5 ft.` behind Brunna, lighting `Corr-1`–`Corr-4`), and Mara immediately triggered her readied movement into **`W-Ledge-3`** (`5 ft.` behind Mateo, leaving `W-Ledge-2` open ahead of Elara; no two allies sharing a square). Holding rear cover on `upper south stair`, Brenna (`19` Perc, free *Shield of Faith* `0/1`) confirmed `T55`, the vestry, the cleared ghoul lair, and the upper tunnel remained dead silent.
**Notable changes & threads:** `~0.5 min` elapsed (`~38.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-1`) · Mateo (`W-Ledge-4`) · Mara (`W-Ledge-3`) · Elara (`W-Ledge-1`, `W-Ledge-2` open) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 50** — see `PARTY_STATE.md`.


### Scene 1 (Turn 50) — Mateo Enters South Corridor & Eastern Bend Spotted (December 30, 2026)
**Location:** South Stair, West Dry Perimeter Ledge (`W-Ledge-1`–`W-Ledge-4`), & South Exit Corridor (`Corr-1`–`Corr-2`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~38.8 min since waking
Advancing in single-file dry-stone discipline without entering the ankle-deep water, putting blood on the central dais, or touching the rusted winch, chain, or brittle pawl, the party pushed deeper into the south exit corridor. Elara (`W-Ledge-1 → W-Ledge-2`, `14` Perc) closed the line along dry stone, confirming the waterline remained calm, the west-jamb chain stayed motionless, and the hulking sodden mass dragged from the dais's north arc toward its **northeast curve** (`~15–20 ft.` of water away) as the chant dipped. Brunna (`Corr-1 → Corr-2`, `16` Perc, Darkvision `120 ft.`) stepped five feet south down the empty, hand-chiseled corridor, spotting a gentle **eastward and upward bend ~30 ft. ahead** (`Corr-6`/`Corr-7`) carrying a faint, cool cellar draft. Holding `W-Ledge-4` (`25` Inv, Nat 20), Mateo verified the vertical portcullis guide grooves hold no catches, counterweight triggers, or arcane glyphs and the mortared flagstones out to `Corr-5` (`25 ft.` past the arch) are solid and trap-free, then triggered his readied follow beneath the raised iron teeth into **`Corr-1`** (`5 ft.` behind Brunna, lighting `Corr-1`–`Corr-5`). Triggering her readied movement the instant Mateo vacated `W-Ledge-4`, Mara stepped cleanly onto **`W-Ledge-4`** (`5 ft.` behind Mateo, leaving `W-Ledge-3` and `W-Ledge-1` open; no two allies sharing a square). Holding rear cover on `upper south stair`, Brenna (`6` Perc, free *Shield of Faith* `0/1`) heard no footsteps or threats approaching from `T55` or the vestry.
**Notable changes & threads:** `~0.5 min` elapsed (`~38.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-2`) · Mateo (`Corr-1`) · Mara (`W-Ledge-4`) · Elara (`W-Ledge-2`, `W-Ledge-3` and `W-Ledge-1` open) · Brenna (`upper south stair`)**. Elara opens **Exploration Turn 51** — see `PARTY_STATE.md`.


### Scene 1 (Turn 51) — Rose & Thorn Guide Party Around Bend Toward Area 34 (December 31, 2026)
**Location:** West Dry Ledge & South Exit Corridor (`Corr-1`–`Corr-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~39.3 min since waking
Advancing along dry stone, Elara (`W-Ledge-3`) and Brenna (`W-Ledge-1`) tightened the rear guard while Mara (`W-Ledge-4`) and Mateo (`Corr-1`) held solid watch. Rounding the eastward upward bend at `Corr-4`, Brunna (`16` Perc) met spectral child phantoms **Rose & Thorn**, who whispered urgently that Mother and Father are fighting in Area 34 ahead and Ratka is cowering behind the bed from two ghasts.
**Notable changes & threads:** `~0.5 min` elapsed (`~39.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); positions are now **Brunna (`Corr-4`) · Mateo (`Corr-1`) · Mara (`W-Ledge-4`) · Elara (`W-Ledge-3`) · Brenna (`W-Ledge-1`)**. Elara opens **Exploration Turn 52** — see `PARTY_STATE.md`.


### Scene 1 (Turn 52) — Death House Lures Exposed & Line Closes Into South Corridor (December 31, 2026)
**Location:** West Dry Ledge (`W-Ledge-1`) & South Exit Corridor (`Corr-1`–`Corr-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~39.8 min since waking
Closing cleanly beneath the raised iron portcullis without touching the rusted winch or chain, Mateo (`Corr-1 → Corr-3`, `16` Arcana), Mara (`W-Ledge-4 → Corr-2`, `15` Perc), and Elara (`W-Ledge-3 → Corr-1`, `7` Perc) tightened the line while Brunna held `Corr-4` (`16` Perc) and Brenna held rear cover at `W-Ledge-1` (`6` Perc). Under Mateo's *Light* staff, the beckoning "Rose & Thorn" cast no shadows, hung still in the cellar draft, and pulsed in cadence with the subterranean chant—exposing them as **house-anchored luring apparitions** spun by Death House using familiar faces and recent memories (including Ratka) to bait the party. Both Mara and Brunna confirmed no living voice or breath around the bend, only dry clicking claws and a sour grave-rot draft drifting from the chamber ahead as the lures thinned away from the bright beam.
**Notable changes & threads:** `~0.5 min` elapsed (`~39.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-4`) · Mateo (`Corr-3`) · Mara (`Corr-2`) · Elara (`Corr-1`) · Brenna (`W-Ledge-1`)**. Elara opens **Exploration Turn 53** — see `PARTY_STATE.md`.


### Scene 1 (Turn 53) — Brenna Closes to Portcullis & Claws Hold Beyond Light (December 31, 2026)
**Location:** West Dry Ledge (`W-Ledge-4`) & South Exit Corridor (`Corr-1`–`Corr-4`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~40.3 min since waking
Keeping dry-stone discipline without sharing squares or touching the rusted winch, Mara held `Corr-2` with her readied shortbow (untriggered), keeping Elara at `Corr-1` (`5` Perc) while Brenna marched cleanly along the west ledge (`W-Ledge-1 → W-Ledge-4`, `23` Perc, Nat 20) to halt at the portcullis lip five feet behind Elara—confirming the south stair and waterline stayed undisturbed while the shambling mass dragged along the east arc of the dais. At the front, Brunna held `Corr-4` (`9` Perc) and Mateo held `Corr-3` (`19` Perc), hearing **two distinct sets of dry, clicking claws** pause and pull back just beyond the reach of his *Light* staff in the chamber ahead as the false lures dissolved completely.
**Notable changes & threads:** `~0.5 min` elapsed (`~40.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-4`) · Mateo (`Corr-3`) · Mara (`Corr-2`) · Elara (`Corr-1`) · Brenna (`W-Ledge-4`)**. Elara opens **Exploration Turn 54** — see `PARTY_STATE.md`.


### Scene 1 (Turn 54) — Brunna Advances to Corr-5 & Opens Line for Portcullis Crossing (December 31, 2026)
**Location:** West Dry Ledge (`W-Ledge-4`) & South Exit Corridor (`Corr-1`–`Corr-5`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~40.8 min since waking
Breaking the corridor bottleneck, Brunna stepped cleanly onto the verified solid flagstones of `Corr-5` (`Corr-4 → Corr-5`, greatsword ready), opening `Corr-4` behind her so Mateo and the rear can close up on Turn 55 while the two sets of dry claws continued holding just beyond Mateo's bright beam around the eastward/upward bend. Behind her, Elara (`Corr-1`, `8` Perc, readied longbow), Mara (`Corr-2`, readied shortbow), and Mateo (`Corr-3`, `6` Perc, readied *Fire Bolt*) held their squares with all readied attacks untriggered. Attempting `W-Ledge-4 → Corr-1`, Brenna checked her stride cleanly at `W-Ledge-4` (`10` Perc, winch untouched) as Elara still occupied `Corr-1`, noting the hulking sodden mass still dragged sluggishly along the far dais ignoring dry ledges.
**Notable changes & threads:** `~0.5 min` elapsed (`~40.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-5`) · (`Corr-4` open) · Mateo (`Corr-3`) · Mara (`Corr-2`) · Elara (`Corr-1`) · Brenna (`W-Ledge-4`)**. Elara opens **Exploration Turn 55** — see `PARTY_STATE.md`.


### Scene 1 (Turn 55) — Mateo & Mara Compress Corridor Line, Opening Corr-2 (January 1, 2027)
**Location:** West Dry Ledge (`W-Ledge-4`) & South Exit Corridor (`Corr-1`–`Corr-5`), Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~41.3 min since waking
Compressing the single-file column cleanly without sharing squares, Mateo stepped from `Corr-3` into `Corr-4` (`21` Perc, readied *Fire Bolt* untriggered), immediately triggering Mara's readied stride from `Corr-2` into `Corr-3` and opening `Corr-2` directly ahead of Elara. Carrying his *Light* staff five feet deeper past Brunna (`Corr-5`, `22` Perc), Mateo pushed the bright edge farther around the eastward/upward bend (`Corr-6`–`Corr-7`), causing both sets of dry claws to recoil a pace back into the shadowed mouth of the chamber ahead (one high left, one low right), hissing faintly rather than entering the lit choke; Elara (`Corr-1`, `14` Perc, readied longbow untriggered) also caught the subtle retreat. At the rear, Brenna held `W-Ledge-4` (`10` Perc, winch untouched) as the sodden mass dragged along the far dais ignoring dry ledges.
**Notable changes & threads:** `~0.5 min` elapsed (`~41.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · (`Corr-2` open) · Elara (`Corr-1`) · Brenna (`W-Ledge-4`)**. Elara opens **Exploration Turn 56** — see `PARTY_STATE.md`.


### Scene 1 (Turn 56) — Full Party Enters South Exit Corridor (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~41.8 min since waking
Completing the passage beneath the raised iron portcullis, Elara glided cleanly from `Corr-1` into `Corr-2` (`11` Perc, readied longbow untriggered), clearing `Corr-1` so Brenna stepped off `W-Ledge-4` onto dry flagstones (`23` Perc Nat 20, winch untouched, readied warhammer untriggered). With the entire party now compressed inside the dry south exit corridor, Mara (`Corr-3`, readied shortbow), Mateo (`Corr-4`, `15` Perc, *Light* staff, readied *Fire Bolt*), and Brunna (`Corr-5`, `14` Perc, readied greatsword) held the front. Mateo, Brunna, and Brenna confirmed both sets of dry claws remain crouched just past the bright light around the eastward/upward bend (one high left, one low right) without entering the lit choke, while Brenna verified the west ledge and south stair remained empty and the sodden mass still ignored dry stone.
**Notable changes & threads:** `~0.5 min` elapsed (`~41.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions are now **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 57** — see `PARTY_STATE.md`.


### Scene 1 (Turn 57) — "Curtain" Signal Agreed & Standoff Holds at the Bend (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~42.3 min since waking
Passing Mara's proposed *curtain* rush signal quietly down the single-file column, the entire party held its dry corridor squares (`Corr-1` Brenna, `Corr-2` Elara, `Corr-3` Mara, `Corr-4` Mateo, `Corr-5` Brunna) with all readied attacks and spells untriggered. Declining Mateo's invitation to step blind into `Corr-6`, Brunna (`12` Perc, readied greatsword) stayed braced at `Corr-5` while Mateo (`21` Perc, readied *Fire Bolt*) held his *Light* staff steady on the bend. Both Mateo and Mara (`15` Perc, readied shortbow) confirmed the two sets of dry claws remain crouched just beyond the bright perimeter around `Corr-6`–`Corr-7` (one high left, one low right), shifting impatiently without entering the lit choke, while Elara (`12` Perc, readied longbow) held `Corr-2`. At the rear, Brenna (`23` Perc Nat 20, readied warhammer/*Sacred Flame*) confirmed the portcullis winch remains untouched, the west ledge and south stair stand empty, and the sodden mass still drags along the far dais ignoring dry stone.
**Notable changes & threads:** `~0.5 min` elapsed (`~42.3 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; positions remain **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 58** — see `PARTY_STATE.md`.


### Scene 1 (Turn 58) — Moving-Light Probe Reveals Two Tattered Undead in Area 34 (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~42.8 min since waking
Holding all dry corridor squares (`Corr-1` Brenna, `Corr-2` Elara, `Corr-3` Mara, `Corr-4` Mateo, `Corr-5` Brunna), the party executed Mara's moving-light probe. Mateo cast *Light* on a loose limestone chip—extinguishing the glow on his staff and leaving `Corr-1`–`Corr-3` dimmer—and floated it via *Mage Hand* around the bend to `Corr-7` (`15 ft.` away). Brunna (`16` Perc, readied greatsword untriggered) and Elara (`21` Perc, readied longbow untriggered) spotted two gaunt, desiccated undead figures in tattered, mold-rotted Barovian finery recoiling with dry hisses roughly `10 ft.` past `Corr-7` inside the mouth of `Area 34` (one perched high left, one crouched low right), revealing a dry bedchamber with a rotting four-poster frame and battered chest and no living occupant. Neither undead entered the lit choke, leaving *curtain* uncalled and all readied attacks untriggered; Mateo (`12` Perc) caught darting silhouettes, while Brenna (`10` Perc, winch untouched, readied warhammer untriggered) confirmed no rear approach.
**Notable changes & threads:** `~0.5 min` elapsed (`~42.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or pools spent; *Light* transferred to floating stone chip at `Corr-7` (`~60.0m`, *Mage Hand* `~0.8m`); positions remain **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 59** — see `PARTY_STATE.md`.


### Scene 1 (Turn 59) — Elara's Longbow Skims Stone & Undead Duck Behind Area 34 Jambs (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.0 min since waking
Holding all dry corridor squares (`Corr-1` Brenna, `Corr-2` Elara, `Corr-3` Mara, `Corr-4` Mateo, `Corr-5` Brunna), Elara loosed a longbow shot from `Corr-2` through the narrow gap past Mara, Mateo, Brunna, and the eastward bend at the left-hand undead perched high in `Area 34`'s mouth (`16` vs AC 18 with three-quarters cover, miss; `17/20` arrows remaining). The shaft sparked off the corner masonry inches from the creature's claws, drawing dry hisses as both desiccated figures ducked behind `Area 34`'s stone jambs (~10 ft. past `Corr-7`) without rushing the lit choke. Judging the lane obstructed, Mara held her fire (0 arrows spent, readied shortbow untriggered), Mateo held *Mage Hand* and the glowing stone chip steady at `Corr-7` (`~0.6m` left, `7` Perc), Brunna held `Corr-5` (`4` Perc Nat 1, readied greatsword untriggered, *curtain* uncalled), and Brenna held rear watch at `Corr-1` (`6` Perc, winch untouched, readied warhammer untriggered).
**Notable changes & threads:** `~0.2 min` elapsed (`~43.0 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no spell slots spent; Elara spent 1 arrow (`17/20`); both undead remain unharmed behind `Area 34`'s jambs; *Mage Hand* has `~0.6m` left; positions remain **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 60** — see `PARTY_STATE.md`.


### Scene 1 (Turn 60) — Light Chip Grounded at Corr-7 & Undead Hold Ambush (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.2 min since waking
Holding all dry corridor squares (`Corr-1` Brenna, `Corr-2` Elara, `Corr-3` Mara, `Corr-4` Mateo, `Corr-5` Brunna), the party followed Mara's suggestion and had Mateo use *Mage Hand* to set the *Light*-enchanted limestone chip gently onto the flagstones at `Corr-7` before the spectral hand expired, anchoring bright light across the bend and `Area 34`'s mouth. Brunna (`20` Perc), Elara (`16` Perc), and Mateo (`14` Perc) confirmed both desiccated undead hissed and flattened tighter behind `Area 34`'s stone jambs (~10 ft. past `Corr-7`) without rushing the choke, retreating, or reaching for the chest; *curtain* remained uncalled and all readied attacks stayed untriggered. At `Corr-1`, Brenna (`21` Perc, winch untouched) confirmed the west ledge and south stair stand empty while the sodden mass drags along the far dais ignoring dry stone.
**Notable changes & threads:** `~0.2 min` elapsed (`~43.2 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or arrows spent; *Light* chip grounded at `Corr-7` (`~59.6m`), *Mage Hand* `~0.4m`; both undead unharmed behind `Area 34` jambs; positions remain **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 61** — see `PARTY_STATE.md`.


### Scene 1 (Turn 61) — Mara's Illusory Bait Rattles the Right-Hand Undead (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-5`), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.4 min since waking
Holding all dry corridor squares (`Corr-1` Brenna, `Corr-2` Elara, `Corr-3` Mara, `Corr-4` Mateo, `Corr-5` Brunna), Mara cast *Minor Illusion* (`~0.8m` left, DC `13`) to place a boot-scrape, gasp, and strained breathing beside Mateo's grounded *Light* stone chip (`~59.4m` left; *Mage Hand* `~0.2m`) at `Corr-7`. Both desiccated undead failed their Study/Investigation checks (Right `1` Nat 1, Left `9` vs DC `13`): from `Corr-5`, Brunna (`15` Perc) spotted the right-hand horror twitch a clawed shoulder and snapping jaw briefly out from `Area 34`'s jamb (~10 ft. past `Corr-7`) to sniff the empty lit flagstones before recoiling with a frustrated hiss. Neither crossed into `Corr-6`–`Corr-7`, leaving *curtain* uncalled and Elara's (`7` Perc), Mateo's (`12` Perc), Brunna's, and Brenna's (`9` Perc, winch untouched) readied attacks untriggered while the shambling mass continued ignoring dry stone.
**Notable changes & threads:** `~0.2 min` elapsed (`~43.4 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no slots or arrows spent; *Light* chip grounded at `Corr-7` (`~59.4m`), *Mage Hand* `~0.2m`, *Minor Illusion* `~0.8m`; both undead unharmed behind `Area 34` jambs; positions remain **Brunna (`Corr-5`) · Mateo (`Corr-4`) · Mara (`Corr-3`) · Elara (`Corr-2`) · Brenna (`Corr-1`)**. Elara opens **Exploration Turn 62** — see `PARTY_STATE.md`.


### Scene 1 (Combat Round 1 & Turn 62 / Combat Round 2) — Ratka Cornered in Area 34 & Mara Strikes Elisabeth (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-6`) & `Area 34` (Durst Master Bedchamber), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.6 min since waking
Reconciling live **Combat Round 1** (`issuecomment-8289015762`, where Ratka screamed from behind `Area 34`'s four-poster bed in a *Cloak of Protection* and ghasts Gustav and Elisabeth Durst abandoned the jambs to attack him—Gustav claw `12` miss, Elisabeth bite `18` hit for `9` piercing dropping Ratka to `19/28` HP, Con save `16` vs DC `10` passed), **Turn 62** resolved **Combat Round 2** (`issuecomment-8289952256`). Elara's pre-scream packet stood as holding `Corr-2` (`12` Perc, readied longbow untriggered). Mateo (`Corr-4`, `15` Perc) and Brunna (`Corr-5`, `22` Perc) confirmed the breathless panic and living blood were unmistakably real Ratka and stepped aside so Mara slipped `Corr-3 → Corr-6` (`25/30 ft.`). Behind the bed, Ratka took the **Dodge** action, causing both Elisabeth's bite (`10` vs AC `14`) and Gustav's claw (`12` vs AC `14`) to miss. From `Corr-6`, Mara cast *Vicious Mockery* on Elisabeth (`8` vs WIS DC `13` fail → `6` psychic, `30/36` HP, disadvantage on her Round 3 attack). Brenna held rear watch at `Corr-1` (`11` Perc, winch untouched); *Mage Hand* expired while Mateo's *Light* chip (`~59.2m`) and Mara's *Minor Illusion* (`~0.6m`) lingered at `Corr-7`.
**Notable changes & threads:** `~0.2 min` elapsed across Combat Rounds 1–2 (`~43.6 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1) with no spell slots or arrows spent; positions are now **Mara (`Corr-6`) · Brunna (`Corr-5`) · Mateo (`Corr-4`) · `[Corr-3 OPEN]` · Elara (`Corr-2`) · Brenna (`Corr-1`)**; Ratka `19/28` HP (Dodging), Elisabeth `30/36` HP (Disadv), Gustav `36/36` HP. Elara opens **Combat Round 3 (Turn 63)** (`Elara 23 → Ratka 17 → Mateo 15 → Elisabeth 12 → Brunna 10 → Mara 5 → Brenna 3 → Gustav 3`) — see `PARTY_STATE.md`.


### Scene 1 (Turn 63 / Combat Round 3) — Elara & Mateo Wound Elisabeth, Brunna Enters Area 34, Mara Heals Ratka (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-7`) & `Area 34` (Durst Master Bedchamber), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.7 min since waking
In **Combat Round 3 (Turn 63)** (`issuecomment-8292625211`), Elara moved `Corr-2 → Corr-3` (`5/35 ft.`, unable to end in Brunna's occupied `Corr-5`), shifted her active *Hunter's Mark* onto Elisabeth Durst (Free HM remaining `1/2`), and landed a longbow shot past Half Cover (`23` vs AC `15` → `10` piercing, Slowing Elisabeth by `-10 ft.`, arrows `16/20`). Ratka held behind the four-poster bed and Dodged. From `Corr-4`, Mateo hit Elisabeth with *Fire Bolt* (`23` vs AC `15` → `1` fire, dropping her to `19/36` HP), and Elisabeth's disadvantaged bite missed Ratka (`10` vs AC `14`). Brunna pushed through Mara's square (`Corr-6`, difficult terrain) to `A34-3` (`30/30 ft.`, `15 ft.` past `Corr-7`, vacating `Corr-5`), stopping `5–10 ft.` shy of melee reach with her greatsword ready. Holding `Corr-6`, Mara struck Gustav with *Vicious Mockery* (`5` vs WIS DC `13` fail → `4` psychic, `32/36` HP, Disadv) and spent her final 1st-level slot (`0/2`) on *Healing Word* for Ratka (`+6` HP → `25/28` HP). Brenna advanced `Corr-1 → Corr-2` (`5/30 ft.`, `Corr-3` occupied, winch untouched) and Dodged. Gustav's disadvantaged claw whiffed wildly against Ratka (`6` Nat 1 vs AC `14`).
**Notable changes & threads:** `~0.1 min` elapsed (`~43.7 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); Elara `16/20` arrows, Mara `0/2` 1st-level slots; *Light* chip `~59.1m`, *Minor Illusion* `~0.5m`, *Hunter's Mark* `~31.8m` (on Elisabeth); positions are now **Brunna (`A34-3`) · Mara (`Corr-6`) · `[Corr-5 OPEN]` · Mateo (`Corr-4`) · Elara (`Corr-3`) · Brenna (`Corr-2`, Dodging) · `[Corr-1 OPEN]`**; Ratka `25/28` HP (Dodging), Elisabeth `19/36` HP (HM, Slowed), Gustav `32/36` HP. Elara opens **Combat Round 4 (Turn 64)** (`Elara 23 → Ratka 17 → Mateo 15 → Elisabeth 12 → Brunna 10 → Mara 5 → Brenna 3 → Gustav 3`) — see `PARTY_STATE.md`.


### Scene 1 (Turn 64 / Combat Round 4) — Mateo Sears Elisabeth, Ghasts Bloodied Ratka (January 1, 2027)
**Location:** South Exit Corridor (`Corr-1`–`Corr-7`) & `Area 34` (Durst Master Bedchamber), beyond Flooded Ritual Hall, Durst Townhouse Cellar · **Time:** ~43.8 min since waking
In **Combat Round 4 (Turn 64)** (`issuecomment-8295102376`), *Slow* expired on Elisabeth as Elara glided `Corr-3 → Corr-5` (`15/35 ft.` through Mateo's square) and missed Elisabeth with her longbow (`10` vs AC `15` Half Cover, arrows `15/20`, *Hunter's Mark* active). Ratka Dodged behind the bed. From `Corr-4`, Mateo landed *Fire Bolt* on Elisabeth (`15` vs AC `15` → `8` fire, dropping her to `11/36` HP). Elisabeth bit through Ratka's Dodge (`21` vs AC `14` → `7` piercing, `18/28` HP). Brunna held `A34-3` and Readied her greatsword (`+5`, `2d6+3`, Savage Attacker available) to strike Elisabeth if she closed within reach (untriggered; remains held at round end). Holding `Corr-6`, Mara cast *Vicious Mockery* on Gustav, who passed (`15` vs WIS DC `13`). Brenna held `Corr-2` (winch untouched) and Dodged. Unrattled, Gustav clawed through Ratka's Dodge (`20` vs AC `14` → `11` slashing, dropping Ratka to `7/28` HP, bloodied; Ratka passed his CON save `16` vs DC `10` to avoid paralysis).
**Notable changes & threads:** `~0.1 min` elapsed (`~43.8 min` total); all 5 PCs remain at full HP (`135/300 XP`, Level 1); Elara `15/20` arrows, Mara `0/2` 1st-level slots; *Light* chip `~59.0m`, *Minor Illusion* `~0.4m`, *Hunter's Mark* `~31.7m` (on Elisabeth); positions are now **Brunna (`A34-3`, Ready held) · Mara (`Corr-6`) · Elara (`Corr-5`) · Mateo (`Corr-4`) · `[Corr-3 OPEN]` · Brenna (`Corr-2`, Dodging) · `[Corr-1 OPEN]`**; Ratka `7/28` HP (bloodied), Elisabeth `11/36` HP (HM), Gustav `32/36` HP. Elara opens **Combat Round 5 (Turn 65)** (`Elara 23 → Ratka 17 → Mateo 15 → Elisabeth 12 → Brunna 10 → Mara 5 → Brenna 3 → Gustav 3`) — see `PARTY_STATE.md`.

### Scene 1 (Turn 65 / Combat Round 5) — Elisabeth Slain & Brenna Enters Area 34 (January 1, 2027)
**Location:** South Exit Corridor (`Corr-4`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~43.9 min since waking
Elara's *Hunter's Mark* arrow staggered Elisabeth Durst to `1/36` HP before Mateo's *Fire Bolt* finished the ghast behind the four-poster bed. With Elisabeth down, Brunna stepped forward to `A34-4` and cleaved Gustav with her greatsword, followed by Mara's shortbow arrow from `Corr-6` that left Gustav bloodied at `14/36` HP. Dropping Dodge, Brenna surged 30 ft. from `Corr-2` through her allies into `Area 34`'s mouth at `A34-1` (warhammer short of melee reach), while Gustav's claws missed the Dodging Ratka (`7/28` HP).
**Notable changes & threads:** Elisabeth Durst slain (`0/36` HP); Gustav bloodied (`14/36` HP); Brenna now inside `Area 34` (`A34-1`) and Brunna in melee (`A34-4`); Elara `14/20` arrows, Mara `19/20` arrows; *Light* chip `~58.9m`, *Minor Illusion* `~0.3m`. Combat Round 6 / Turn 66 opens with Elara (`Corr-5`).

### Scene 1 (Turn 66 / Combat Round 6) — Gustav Staggered to 1 HP (January 1, 2027)
**Location:** South Exit Corridor (`Corr-4`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~44.0 min since waking
Elara shifted *Hunter's Mark* onto Gustav Durst and drove a longbow arrow through Half Cover (`14 -> 5/36` HP, Slowed) while Ratka Dodged behind the bed (`7/28` HP). Mateo's *Fire Bolt* from `Corr-4` and Brunna's greatsword swing at `A34-4` both missed, but Mara's *Vicious Mockery* from `Corr-6` cracked Gustav's composure (`5 -> 1/36` HP, Disadv). Calling on Moradin, Brenna advanced `A34-1 -> A34-3` (`10/30 ft.`) and cast *Sacred Flame*, which Gustav dodged (`20` vs DC `13`). Rattled by Mara's mockery, Gustav's disadvantaged claws skittered harmlessly off Brunna's chain mail (`10` vs AC `17`).
**Notable changes & threads:** Gustav Durst at `1/36` HP (bloodied, *Hunter's Mark*, Slowed); Elisabeth Durst `0/36` HP (DEAD); Ratka `7/28` HP (bloodied); Brenna now at `A34-3` (`5 ft.` behind Brunna at `A34-4`); Elara `13/20` arrows, Mara `19/20` arrows, Brenna 1st-level slots `1/2`; *Light* chip `~58.8m`, *Minor Illusion* `~0.2m`, *Hunter's Mark* `~31.5m`. Combat Round 7 / Turn 67 opens with Elara (`Corr-5`).

### Scene 1 (Turn 67 / Combat Round 7) — Gustav Slain & Combat Ends (January 2, 2027)
**Location:** South Exit Corridor (`Corr-4`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~44.1 min since waking
Elara's longbow shot (`9` vs AC `15`) and Mateo's *Fire Bolt* (`8` vs AC `15`) both went wide of the rotting bedpost while bloodied Ratka (`7/28` HP) Dodged behind the four-poster, leaving Brunna at `A34-4` to cleave Gustav Durst dead with a heavy greatsword cut (`20` vs AC `13` → `14` slashing, `0/36` HP), ending combat. Mara Dodged at `Corr-6` and called out to steady Ratka, while Brenna held `A34-3` (with `A34-4` occupied by Brunna), thanked Moradin, and stood guard with warhammer and shield over the bed.
**Notable changes & threads:** Combat ended (Gustav & Elisabeth Durst both `0/36` HP DEAD); **`+180 XP` each** (`315/300 XP`, **Level 2 threshold reached!**); all 5 PCs full HP; Elara `12/20` arrows (*Hunter's Mark* Conc. `~31.4m`, no active target); *Light* chip `~58.7m`, *Minor Illusion* `~0.1m`; Ratka `7/28` HP (bloodied) behind the bed and the battered bedchamber chest untouched. Post-Combat Exploration Turn 68 opens with Elara (`Corr-5`).


### Scene 1 (Turn 68) — Area 34 Secured & Ratka Bandaged (January 2, 2027)
**Location:** South Exit Corridor (`Corr-6`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~44.3 min since waking
With both Durst ghasts slain and Mara's *Minor Illusion* expiring, Elara stepped into `Area 34` at `A34-1` (silvered dagger ready, *Potion of Healing* kept stowed), Mara slipped to `A34-2`, and Mateo advanced to `Corr-6` behind his grounded *Light* chip. Mara (`19` Perc) and Brenna (`19` Perc, holding `A34-3`) confirmed the bedchamber and corridor mouth clear of ambush and the far-wall chest undisturbed with no visible tripwire. At `A34-4`, Brunna expended one Healer's Kit use (`9/10`) to bind Ratka's torn ribs, staunching his bleeding though leaving him bloodied at `7/28` HP without magical healing or rest.
**Notable changes & threads:** All 5 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); Brunna Healer's Kit `9/10`; Ratka `7/28` HP (bloodied, bandaged); *Light* chip `~58.5m`, *Minor Illusion* expired, *Hunter's Mark* `~31.2m`; positions **Brunna (`A34-4`) · Brenna (`A34-3`) · Mara (`A34-2`) · Elara (`A34-1`) · Mateo (`Corr-6`)**. Elara opens **Turn 69** (`A34-1`).


### Scene 1 (Turn 69) — Chest Checked, Ratka's Route & No Secret Exit (January 2, 2027)
**Location:** `Area 34` (Durst Master Bedchamber) · **Time:** ~44.8 min since waking
Elara stepped to `A34-5` beside the battered far-wall chest (`12` Inv) and confirmed it is untrapped and unlatched with its lid slightly askew, leaving it unopened. Holding `A34-2`, Mara gently questioned Ratka (`15` Pers), who recounted panicking at whispering children outside `AT3`, following the party's trail down the spiral stair, past the crypts, ghouls, and flooded hall's dry wall into `Area 34`, grabbing his *Cloak of Protection* from the chest before the ghasts struck, and seeing no other exit. Stepping into `A34-1`, Mateo scanned the masonry (`23` Inv) and confirmed solid bedrock with no secret exit or hidden catch, while Brunna (`A34-4`) and Brenna (`A34-3`) stood guard.
**Notable changes & threads:** All 5 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); Ratka `7/28` HP (bloodied, bandaged); chest untrapped/unlatched/unopened; *Light* chip `~58.0m` (`Corr-7`), *Hunter's Mark* `~30.7m`, *Mage Armor* `~7h 15.2m`; positions **Elara (`A34-5`) · Brunna (`A34-4`) · Brenna (`A34-3`) · Mara (`A34-2`) · Mateo (`A34-1`)**. Elara opens **Turn 70** (`A34-5`).


### Scene 1 (Turn 70) — Durst Chest Opened & Corridor Confirmed Clear (January 2, 2027)
**Location:** `Area 34` (Durst Master Bedchamber) · **Time:** ~45.3 min since waking
Holding `A34-5`, Elara pushed the unlatched Durst footlocker wide (`8` Inv; no hidden compartment) and revealed its unclaimed cache: four *Potions of Healing*, a *chain shirt*, a flask of *alchemist's fire*, a *bullseye lantern*, a *mess kit*, *thieves' tools*, and a *yellow leather-bound spellbook* (*disguise self*, *identify*, *mage armor*, *magic missile*, *protection from evil and good*, *darkvision*, *hold person*, *invisibility*, *magic weapon*). Mara (`A34-2`, `16` Perc), Brunna (`A34-4`, `19` Perc), and Brenna (`A34-3`, `23` Perc Nat 20) confirmed `Corr-7` clear, the winch untouched, and the shambling mass distant while Mateo (`A34-1`, `2` Perc Nat 1) held the threshold; the party aligned on claiming the cache, considering a potion for Ratka, and retracing together along the dry wall toward a defensible Short Rest.
**Notable changes & threads:** Out-of-flow comment `8306350626` superseded; chest **OPEN** (items unclaimed); all 5 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); Ratka `7/28` HP (bloodied, bandaged); *Light* chip `~57.5m` (`Corr-7`), *Hunter's Mark* `~30.2m`, *Mage Armor* `~7h 14.7m`; positions unchanged (**Elara `A34-5` · Brunna `A34-4` · Brenna `A34-3` · Mara `A34-2` · Mateo `A34-1`**). Elara opens **Turn 71** (`A34-5`).


### Scene 1 (Turn 71) — Mara Stages at Corr-7, Mateo Claims Spellbook & Potion (January 2, 2027)
**Location:** South Exit Corridor (`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~45.8 min since waking
Holding `A34-5`, Elara inspected the open footlocker and chamber (`16` Perc, no traps or threats) and set one *Potion of Healing* aside for Mateo while keeping her pre-existing vestry potion stowed separately. Mara moved `A34-2 -> A34-1 -> Corr-7` (`15/30 ft.`, `14` Perc) to wait beside Mateo's grounded *Light* chip, confirming `Corr-6` clear. Holding `A34-1`, Mateo (`18` Perc, no slot spent) claimed the set-aside potion and yellow leather-bound spellbook (both remain at `A34-5` pending physical handoff/stowing), while Brunna (`A34-4`, `13` Perc, Healer's Kit `9/10`) and Brenna (`A34-3`, `20` Perc, slots `1/2`) held watch and confirmed the corridor clear and winch untouched. Because no player explicitly handed Ratka a vial yet, no potion was consumed; Ratka remains `7/28` HP (bloodied, bandaged) behind the bed, ready to drink on Turn 72.
**Notable changes & threads:** Mara moved to **`Corr-7`** (`A34-2` now open); chest **OPEN** (*Reserved for Mateo at chest:* `1x Potion of Healing`, `yellow spellbook`; *Unclaimed:* `3x Potion of Healing`, `chain shirt`, `alchemist's fire`, `bullseye lantern`, `mess kit`, `thieves' tools`); all 5 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); Ratka `7/28` HP (bloodied, bandaged); *Light* chip `~57.0m` (`Corr-7`), *Hunter's Mark* Conc. `~29.7m`, *Mage Armor* `~7h 14.2m`. Elara opens **Turn 72** (`A34-5`).


### Scene 1 (Turn 72) — Chest Emptied, Ratka Healed & Retreat Staged (January 2, 2027)
**Location:** South Exit Corridor (`Corr-6`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~46.3 min since waking
Remaining in `A34-5` (`A34-4` occupied by Brunna; `22` Perc), Elara handed an unclaimed *Potion of Healing* to Ratka, slid Mateo's reserved potion and yellow leather-bound spellbook to `A34-1`, and packed the remaining chest cache (`2x` spare *Potions of Healing*, `chain shirt`, `alchemist's fire`, `bullseye lantern`, `mess kit`, `thieves' tools`), emptying the footlocker. Mara edged `Corr-7 -> Corr-6` (`12` Perc, *Light* chip left at `Corr-7`) while Mateo (`A34-1`, `20` Perc) stowed his spellbook and potion and Brunna (`A34-4`, `21` Perc) and Brenna (`A34-3`, `15` Perc, winch untouched) held watch. Behind the bed, Ratka drank his potion (`+7` HP → `13/13` HP, no longer bloodied) with skeletal Rose & Thorn close by.
**Notable changes & threads:** Durst chest **EMPTY**; Ratka healed to full (`13/13` HP, bandaged); potions: Elara `3x` (`1x` vestry + `2x` spare chest), Mateo `1x` (reserved chest), `1x` consumed by Ratka; all 6 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); Mara at `Corr-6`; *Light* chip `~56.5m` (`Corr-7`), *Hunter's Mark* Conc. `~29.2m`, *Mage Armor* `~7h 13.7m`. Elara opens **Turn 73** (`A34-5`).


### Scene 1 (Turn 73) — Column Begins Filing Out of Area 34 (January 2, 2027)
**Location:** South Exit Corridor (`Corr-5`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~46.8 min since waking
Elara moved `A34-5 -> Corr-7` (`25/35 ft.` through willing allies' squares), ending legally beside Mateo's grounded *Light* chip (object, undisturbed) and confirming `Corr-6`–`Corr-5` clear and the winch untouched (`21` Perc; narrative corrected that Rose & Thorn are animated Small skeletons with Ratka). Mara edged `Corr-6 -> Corr-5` (`5/30 ft.`, `8` Perc, light untouched) while Mateo (`A34-1`, `11` Perc, holding rear to retrieve the *Light* chip last), Brunna (`A34-4`, `16` Perc), and Brenna (`A34-3`, `16` Perc, Moradin invoked, winch untouched) held watch without spending resources. Ratka slipped out from behind the four-poster bed to unoccupied `A34-2` (`15–20/30 ft.`, `12` Perc) with skeletal Rose & Thorn (`15/15` HP) within `5 ft.`
**Notable changes & threads:** Positions now **Mara (`Corr-5`) · Elara (`Corr-7` + *Light* chip) · Mateo (`A34-1`) · Ratka (`A34-2`, Rose & Thorn `5 ft.`) · Brenna (`A34-3`) · Brunna (`A34-4`)**; all 6 PCs full HP (`315/300 XP`; **Level 2 deferred until Short/Long Rest**); *Light* chip `~56.0m` (`Corr-7`), *Hunter's Mark* Conc. `~28.7m`, *Mage Armor* `~7h 13.2m`. Elara opens **Turn 74** (`Corr-7`).


### Scene 1 (Turn 74) — Column Nearly Out & Short Rest Proposed (January 2, 2027)
**Location:** South Exit Corridor (`Corr-3`–`Corr-7`) & `Area 34` (Durst Master Bedchamber) · **Time:** ~47.3 min since waking
Elara (`Corr-7 -> Corr-4`, `23` Perc) and Mara (`Corr-5 -> Corr-3`, `9` Perc) pushed ahead along the dry exit corridor, confirming the flagstones clear, the rusted west-jamb winch untouched, and the shambling mass still circling the far dais. Holding `A34-1` (`17` Perc) to retrieve the grounded *Light* chip last, Mateo recommended a **Short Rest** once the column reaches defensible dry ground (citing `315/300 XP` Level 2 deferred, spent/low spell slots, Ratka's recovery, and the yellow spellbook). Brunna filed out to `Corr-5` (`30/30 ft.`, `13` Perc) endorsing the rest, Brenna held `A34-3` (`8` Perc) seconding Mateo in Moradin's name, and Ratka (he/him) hurried to `Corr-6` (`5` Perc, Rose & Thorn within `5 ft.`) welcoming an hour unbothered.
**Notable changes & threads:** Positions now **Mara (`Corr-3`) · Elara (`Corr-4`) · Brunna (`Corr-5`) · Ratka (`Corr-6`, Rose & Thorn `5 ft.`) · *Light* chip (`Corr-7`) · Mateo (`A34-1`) · Brenna (`A34-3`)**; Short Rest proposed & seconded (pending defensible site); all 6 full HP (`315/300 XP`, **Level 2 deferred until Short/Long Rest**); *Light* chip `~55.5m` (`Corr-7`), *Hunter's Mark* Conc. `~28.2m`, *Mage Armor* `~7h 12.7m`. Elara opens **Turn 75** (`Corr-4`).
