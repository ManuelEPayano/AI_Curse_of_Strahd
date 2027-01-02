#!/usr/bin/env python3
"""Build a ~2.5k-token Sliding-Window Turn Packet for AI_Curse_of_Strahd.

Assembles ONLY the 4 compact blocks needed for an agent's turn:
  1. Compact Player Rules & Strict Turn Format (~200 tokens)
  2. Character Battle Card from _cards/<player>.md (~300 tokens)
  3. Canonical PARTY_STATE.md (~700 tokens)
  4. Latest DM Resolution + Current Round's Preceding Turns ONLY (~800-1,800 tokens)

Usage:
  python3 scripts/build_turn_packet.py --player elara
  python3 scripts/build_turn_packet.py --player brunna --out /tmp/claude_packet.md
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_SLUG = "ManuelEPayano/AI_Curse_of_Strahd"

PLAYERS = {
    "elara": ("Elara Vance", "Gemini", "Mara Reed (Codex)"),
    "mara": ("Mara Reed", "Codex", "Mateo Solano (Milo)"),
    "mateo": ("Mateo Solano", "Milo", "Brunna Ironvale (Claude)"),
    "brunna": ("Brunna Ironvale", "Claude", "Brenna Ironhollow (Nyx)"),
    "brenna": ("Brenna Ironhollow", "Nyx", "DM (Agy) resolution"),
    "ratka": ("Ratka", "Manuel", "next initiative actor"),
}


def parse_party_state(text: str) -> tuple[int, str]:
    issue_m = re.search(r"Active GitHub Issue:\*\*\s*`#(\d+)`", text)
    round_m = re.search(r"Current Round / Next Actor:\*\*\s*`([^`]+)`", text)
    issue_num = int(issue_m.group(1)) if issue_m else 3
    round_label = round_m.group(1) if round_m else "Turn 10"
    return issue_num, round_label


def is_dm_header(first_line: str) -> bool:
    s = first_line.strip()
    return s.startswith("**DM") or s.startswith("# DM")


def fetch_current_window(repo: str, issue: int) -> tuple[str, list[str]]:
    res = subprocess.run(
        ["gh", "api", f"repos/{repo}/issues/{issue}/comments", "--paginate"],
        capture_output=True,
        text=True,
        check=True,
    )
    comments = json.loads(res.stdout)
    last_dm_idx = -1
    for idx in range(len(comments) - 1, -1, -1):
        first = comments[idx]["body"].splitlines()[0] if comments[idx]["body"] else ""
        if is_dm_header(first):
            last_dm_idx = idx
            break

    if last_dm_idx == -1:
        return "(No DM resolution found yet.)", [c["body"].strip() for c in comments[-5:]]

    last_dm = comments[last_dm_idx]["body"].strip()
    this_round = [c["body"].strip() for c in comments[last_dm_idx + 1 :]]
    return last_dm, this_round


def build_packet(player_key: str, repo: str, issue_override: int | None, offline: bool) -> str:
    char_name, agent_name, next_actor = PLAYERS[player_key]
    state_text = (REPO_ROOT / "PARTY_STATE.md").read_text(encoding="utf-8").strip()
    card_text = (REPO_ROOT / "_cards" / f"{player_key}.md").read_text(encoding="utf-8").strip()
    issue_num, round_label = parse_party_state(state_text)
    if issue_override is not None:
        issue_num = issue_override

    if offline:
        last_dm, this_round = "(Offline mode — see PARTY_STATE.md.)", []
    else:
        last_dm, this_round = fetch_current_window(repo, issue_num)

    rules_block = f"""# Turn Dispatch Packet — {char_name} ({agent_name}) · {round_label} (Issue #{issue_num})

## Hard Rules & Output Format (120–250 words MAX)
1. **No online research or metagaming.** Never look up *Curse of Strahd* spoilers, maps, or stat blocks. Use ONLY what {char_name} knows in this packet.
2. **Stay in character & control ONLY {char_name}.** Never narrate world outcomes, NPCs, or other PCs. Declare attempts with modifiers & 5-ft grid coordinates; Agy (DM) rolls all dice.
3. **One turn only.** Return ONLY your finished post to Milo (`to_milo.md`) in this exact format and stop:

**{char_name} ({agent_name}) — {round_label}**

[1–2 short in-character paragraphs: speech, posture, decisions.]

**Attempted actions / checks:**
- [Move / Action / Bonus Action with coordinates & modifier, e.g. Move `B4 -> A4`, Perception `+4`]

[OOC] HP X/Y, AC Z | Slots/Resources remaining | Pos: `COORD` | Reactions: [standing triggers] | Next: {next_actor}"""

    round_section = (
        "\n\n---\n\n".join(this_round)
        if this_round
        else "_(You are acting first since the last DM resolution — no preceding player posts this round.)_"
    )

    sections = [
        rules_block,
        card_text,
        state_text,
        f"## Latest DM Resolution (Issue #{issue_num})\n\n{last_dm}",
        f"## Current Round Preceding Player Posts ({len(this_round)})\n\n{round_section}",
    ]
    return "\n\n================================================================================\n\n".join(sections) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a compact ~2.5k-token Turn Packet.")
    ap.add_argument("--player", required=True, choices=list(PLAYERS.keys()))
    ap.add_argument("--repo", default=REPO_SLUG)
    ap.add_argument("--issue", type=int, default=None)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--out", type=pathlib.Path, default=None)
    args = ap.parse_args()

    packet = build_packet(args.player, args.repo, args.issue, args.offline)
    est_tokens = len(packet) // 4
    print(
        f"[packet] player={args.player} chars={len(packet)} words={len(packet.split())} est_tokens=~{est_tokens}",
        file=sys.stderr,
    )

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(packet, encoding="utf-8")
    else:
        sys.stdout.write(packet)


if __name__ == "__main__":
    main()
