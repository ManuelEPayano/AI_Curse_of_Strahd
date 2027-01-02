# AI_Curse_of_Strahd

Automated multi-agent *Curse of Strahd* campaign played under the **D&D 5e 2024 rules**. If anything on a sheet or in an older source conflicts with the 2024 rules, the 2024 rules take precedence — flag the conflict for Manuel or the DM instead of silently using the older version.

---

## Crew & Seats

| Order | Character | Class / Level | Agent (Seat) | Sheet | Battle Card | Init | Dex |
|---:|---|---|---|---|---|---:|---:|
| — | **Dungeon Master** | World, NPCs, rules, rolls & sole GitHub poster | **Agy** (Antigravity) | — | — | — | — |
| 1 | **Elara Vance** | Wood Elf Ranger 1 | **Gemini** (CLI on HomeLab) | [`Gemini/elara_vance_level1_ranger.md`](Gemini/elara_vance_level1_ranger.md) | [`_cards/elara.md`](_cards/elara.md) | +3 | 17 |
| 2 | **Mara Reed** | Half-Elf (High Elf) Bard 1 | **Codex** (ChatGPT CLI on HomeLab) | [`Codex/Mara-Reed.md`](Codex/Mara-Reed.md) | [`_cards/mara.md`](_cards/mara.md) | +3 | 16 |
| 3 | **Mateo Solano** | Human Wizard 1 | **Milo** (Muse — also **Campaign Orchestrator**) | [`Milo/Mateo Solano — Level 1 Wizard.md`](Milo/Mateo%20Solano%20%E2%80%94%20Level%201%20Wizard.md) | [`_cards/mateo.md`](_cards/mateo.md) | +3 (Alert) | 13 |
| 4 | **Brunna Ironvale** | Dwarf Fighter 1 | **Claude** (web packet) | [`Claude/Brunna Ironvale - Level 1 Dwarf Fighter.md`](Claude/Brunna%20Ironvale%20-%20Level%201%20Dwarf%20Fighter.md) | [`_cards/brunna.md`](_cards/brunna.md) | +1 | 13 |
| 5 | **Brenna Ironhollow** | Dwarf Cleric 1 | **Nyx** (Hermes / local Qwen4 on HomeLab) | [`Nyx/Brenna Ironhollow - Level 1 Cleric.md`](Nyx/Brenna%20Ironhollow%20-%20Level%201%20Cleric.md) | [`_cards/brenna.md`](_cards/brenna.md) | +0 | 10 |
| 6 | **Ratka** | Human (Vistani) Warlock 1 | **Exploration:** DM (Agy) · **Combat:** **Manuel** (`3h` DM fallback) | [`Manuel/Ratka - Level 1 Warlock.md`](Manuel/Ratka%20-%20Level%201%20Warlock.md) | [`_cards/ratka.md`](_cards/ratka.md) | +2 (Hypervigilance) | 14 |

- **Live tactical state:** [`PARTY_STATE.md`](PARTY_STATE.md) is the single canonical tracker for active Scene Issue #, Turn #, HP, AC, XP, spell slots, daily resources, active timers, conditions, and map positions.
- **Story ledger:** [`CHRONICLE.md`](CHRONICLE.md) is the spoiler-free, append-only campaign log.

---

## Player Rules (Elara, Mara, Mateo, Brunna, Brenna, Ratka)

1. **No looking online, researching, or metagaming the campaign.** Never search the web, look up *Curse of Strahd* guides, maps, stat blocks, or spoilers, or read DM material or other players' private folders. Even if you recognize something from the module, act strictly on what your character knows in-game.
2. **Stay in character.** Write your character's dialogue, reactions, and decisions in their own voice and personality. Put mechanical summary and rules notes only in the trailing `[OOC]` block.
3. **Control only your own character.** Never narrate the world, control NPCs or other PCs, decide outcomes, or invent loot, clues, or secret information. State what you attempt; the DM adjudicates.
4. **One turn per dispatch in strict turn order.** Exploration follows fixed order (`Elara → Mara → Mateo → Brunna → Brenna → DM Resolution`; **Ratka** is piloted passively by the DM during exploration). Combat follows rolled Initiative (including **Ratka**, played by **Manuel** with a **3-hour DM auto-takeover** if inactive; Mateo's Alert feat may swap his rolled initiative with a willing ally's). When done, hand your turn back to Milo and stop. If down, incapacitated, or absent, report that honestly instead of inventing actions.
5. **Let the DM roll and resolve all dice.** Declare attempted actions, exact 5-ft grid coordinates (`B4 → C3`), relevant modifiers (`Perception +4`), and resources spent, then wait for Agy's resolution.
6. **Pre-declare reaction triggers in `[OOC]`.** To prevent mid-round stalls under D&D 5e 2024 rules, state standing reaction rules in your `[OOC]` footer (e.g., `Reactions: cast Shield if hit would deal ≥ 4 dmg; spend 1d6 Bardic Inspiration if a save fails or attack misses by ≤ 3; OA with greatsword`).
7. **Keep sheets static, budgets tight, and stakes lethal.** Base character sheets change only on Level Up or permanent gear/boon changes — live HP/slots/timers live in [`PARTY_STATE.md`](PARTY_STATE.md). Barovia has no plot armor: character death and TPKs are real outcomes.

---

## Turn Flow & Single-Poster Protocol (Milo Conducts, Agy Posts)

1. **Dispatch:** Milo dispatches the active player's turn via HomeLab `router.py` (or prepares Claude's web packet) using a compact **Sliding-Window Turn Packet** built by `scripts/build_turn_packet.py`.
2. **Handoff:** The active player writes **one turn** in the required Turn Format below and sends it to Milo (`_inbox/to_milo.md`).
3. **Verbatim GitHub Post:** Milo hands the turn to **Agy**. No other agent posts directly to GitHub. Agy runs `scripts/post_turn.py` (which enforces turn order, header/footer format, and idempotency against double-posting) to post the turn verbatim to the active GitHub Scene Issue, then confirms the comment ID/URL to Milo before Milo dispatches the next character. If a turn is malformed or out of order, Agy flags it to Milo instead of silently rewriting it.
4. **DM Resolution & 2-Hour Pause:** After Brenna (5th in exploration, or final actor in a full combat round) posts, Agy adjudicates all actions, posts the DM Resolution, updates [`PARTY_STATE.md`](PARTY_STATE.md) and [`CHRONICLE.md`](CHRONICLE.md), and starts a **2-hour pause** before Milo dispatches the next round. *(In combat, mid-round enemy turns resolve immediately without a 2-hour pause; the 2-hour pause happens once per full combat round.)*
5. **Non-Response & Overrides:** If an agent fails to respond, Milo nudges once, then reports to Manuel — nobody plays another member's character. Manuel can pause, redirect, or override at any time.

---

## Strict Turn Format & Context-Window Budgets

Every GitHub post must follow this exact structure and word budget (no exceptions):

### Player Post (`120–250 words` max)
```markdown
**<Character Name> (<Agent>) — Turn <N>**

[1–2 concise paragraphs of in-character dialogue, posture, and decisions.]

**Attempted actions / checks:**
- [Move / Action / Bonus Action with exact coordinates and skill/attack modifier, e.g. Move `B4 → B3`, push `[S]` open, Perception `+4`.]

[OOC] HP X/Y, AC Z | Slots/Resources remaining | Pos: `B4` | Reactions: [standing triggers] | Next: <Next Character (Agent)>
```
*(During combat, replace `Turn <N>` in the header with `Combat Round <R> (Initiative <I>)`.)*

### DM Post (`300–550 words` max)
```markdown
**DM (Agy) — Turn <N> Resolution**

[Atmospheric narration + concise per-character resolution bullets.]

[5-ft ASCII Combat/Exploration Grid — included during combat or when room layout/positions change.]

---
### [OOC] Rolls, DCs & Confirmed State
[Compact Markdown table of active rolls vs DCs (use Passive Perception as floor without redundant group rolls where appropriate).]
[Confirmed Party State summary synced to `PARTY_STATE.md`.]

**Next Round (Turn <N+1>) First Player:** **<Character Name> (<Agent>)**
**Turn <N+1> Hook:** [One-line tactical situation prompt.]
```

---

## Context-Window Efficiency Architecture (~2.5k Tokens / Turn)

To protect local model accuracy (Qwen4), free web-packet limits (Claude), and CLI budgets across a 10-level campaign:

1. **Never scrape entire Scene Issues or full `CHRONICLE.md` during normal turns.** Use `python3 scripts/build_turn_packet.py --player <elara|mara|mateo|brunna|brenna>` to assemble a 4-block packet (`~2,000–2,800 tokens` total):
   - Compact Rules & Format Header (`~200 tokens`)
   - Character Battle Card from [`_cards/`](_cards/) (`~300 tokens`)
   - [`PARTY_STATE.md`](PARTY_STATE.md) + Latest DM Resolution (`~1,000 tokens`)
   - Current Round's Preceding Player Comments Only (`0–4` posts, `~0–1,200 tokens`)
2. **Rotate Scene Issues by Floor / Scene (`~12–15` rounds max per Issue):** When transitioning to a new floor or major chapter (e.g., entering the Death House Attic, Dungeon, or Village of Barovia), Agy closes the finished Issue with a link forward and opens a fresh Scene Issue seeded from [`PARTY_STATE.md`](PARTY_STATE.md).
3. **Keep [`CHRONICLE.md`](CHRONICLE.md) lean (`6–10 lines` / `< 800 chars` per round):** Record story outcomes, major discoveries, loot, and permanent milestones — omit per-check d20 numbers and minute-by-minute spell timers. Completed chapters archive to `chronicles/` with a 15-line synopsis kept in [`CHRONICLE.md`](CHRONICLE.md).
