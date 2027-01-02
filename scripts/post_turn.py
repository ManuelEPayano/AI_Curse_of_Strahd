#!/usr/bin/env python3
"""Idempotent, turn-order-checked, verbatim GitHub poster for Agy (DM & sole poster).

Prevents duplicate posts (e.g. double DM resolutions), out-of-order turns, and
header/footer drift while posting the exact markdown file untouched.

Usage:
  python3 scripts/post_turn.py --file /path/to/turn.md
  python3 scripts/post_turn.py --file /path/to/turn.md --dry-run
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_SLUG = "ManuelEPayano/AI_Curse_of_Strahd"

EXPLORATION_ORDER = [
    "Elara Vance",
    "Mara Reed",
    "Mateo Solano",
    "Brunna Ironvale",
    "Brenna Ironhollow",
    "Ratka",
    "DM",
]

# Combat initiative order active during Turns 63-67 (inclusive):
# Elara (23) -> Mateo (15) -> Brunna (10) -> Mara (5) -> Brenna (3) -> DM
COMBAT_INITIATIVE_ORDER = [
    "Elara Vance",
    "Mateo Solano",
    "Brunna Ironvale",
    "Mara Reed",
    "Brenna Ironhollow",
    "DM",
]

PLAYER_HEADER_RE = re.compile(
    r"^\*\*(Elara Vance|Mara Reed|Mateo Solano|Brunna Ironvale|Brenna Ironhollow|Ratka) "
    r"\((Gemini|Codex|Milo|Claude|Nyx|Hermes/Nyx|Manuel|DM/Agy)\) — "
    r"(Turn (\d+)|Combat Round (\d+) \(Initiative (-?\d+)\))\*\*$"
)
DM_HEADER_RE = re.compile(
    r"^\*\*DM \(Agy\) — (Turn (\d+) Resolution|Combat Round (\d+).*)\*\*$"
)


def parse_active_issue() -> int:
    state_path = REPO_ROOT / "PARTY_STATE.md"
    if state_path.exists():
        m = re.search(r"Active GitHub Issue:\*\*\s*`#(\d+)`", state_path.read_text(encoding="utf-8"))
        if m:
            return int(m.group(1))
    return 3


def fetch_comments(repo: str, issue: int) -> list[dict]:
    res = subprocess.run(
        ["gh", "api", f"repos/{repo}/issues/{issue}/comments", "--paginate"],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


def classify_header(first_line: str) -> dict:
    pm = PLAYER_HEADER_RE.match(first_line.strip())
    if pm:
        return {
            "kind": "player",
            "actor": pm.group(1),
            "agent": pm.group(2),
            "mode": "exploration" if pm.group(4) else "combat",
            "turn": int(pm.group(4)) if pm.group(4) else int(pm.group(5)),
            "header": first_line.strip(),
        }
    dm = DM_HEADER_RE.match(first_line.strip())
    if dm:
        return {
            "kind": "dm",
            "actor": "DM",
            "agent": "Agy",
            "mode": "exploration" if dm.group(2) else "combat",
            "turn": int(dm.group(2)) if dm.group(2) else int(dm.group(3)),
            "header": first_line.strip(),
        }
    raise ValueError(
        f"Invalid first-line header: {first_line!r}. "
        "Expected '**<Character> (<Agent>) — Turn <N>**' or '**DM (Agy) — Turn <N> Resolution**'."
    )


def validate_turn(body: str, comments: list[dict], force: bool) -> dict:
    if not body.strip():
        raise ValueError("Turn file is empty.")
    lines = body.strip().splitlines()
    meta = classify_header(lines[0])
    words = len(body.split())
    meta["words"] = words

    if meta["kind"] == "player" and "[OOC]" not in body:
        raise ValueError("Player turn is missing required '[OOC]' footer block.")

    if not force:
        max_words = 350 if meta["kind"] == "player" else 750
        if words > max_words:
            raise ValueError(
                f"Post exceeds word budget ({words} words > {max_words} cap). "
                "Trim or pass --force if explicitly approved."
            )

    # Find comments since the last DM comment
    last_dm_idx = -1
    last_dm_turn = None
    for idx in range(len(comments) - 1, -1, -1):
        c_first = (comments[idx]["body"].strip().splitlines() or [""])[0].strip()
        if c_first.startswith("**DM") or c_first.startswith("# DM"):
            last_dm_idx = idx
            m = re.search(r"Turn (\d+)", c_first)
            if m:
                last_dm_turn = int(m.group(1))
            break

        # Also check exact duplicate header anywhere at tail
        if c_first == meta["header"]:
            raise RuntimeError(f"IDEMPOTENCY BLOCK: Header {meta['header']!r} is already posted!")

    if last_dm_idx != -1:
        last_dm_first = comments[last_dm_idx]["body"].strip().splitlines()[0].strip()
        if last_dm_first == meta["header"]:
            raise RuntimeError(
                f"IDEMPOTENCY BLOCK: DM header {meta['header']!r} is already the latest resolution (id={comments[last_dm_idx]['id']})!"
            )

    since_dm = comments[last_dm_idx + 1 :] if last_dm_idx != -1 else comments
    posted_actors_this_round = []
    for c in since_dm:
        c_first = (c["body"].strip().splitlines() or [""])[0].strip()
        if c_first == meta["header"]:
            raise RuntimeError(
                f"IDEMPOTENCY BLOCK: {meta['header']!r} is already posted (id={c['id']})!"
            )
        for name in EXPLORATION_ORDER[:-1]:
            if c_first.startswith(f"**{name} "):
                posted_actors_this_round.append(name)

    if not force and meta["mode"] == "exploration":
        if last_dm_turn is not None and meta["turn"] != last_dm_turn + 1:
            raise RuntimeError(
                f"TURN NUMBER MISMATCH: Last DM resolution was Turn {last_dm_turn}, "
                f"so expected Turn {last_dm_turn + 1}, got Turn {meta['turn']}."
            )
        active_order = COMBAT_INITIATIVE_ORDER if 63 <= meta["turn"] <= 67 else EXPLORATION_ORDER
        expected_idx = min(len(posted_actors_this_round), len(active_order) - 1)
        expected_actor = active_order[expected_idx]
        if meta["actor"] != expected_actor:
            raise RuntimeError(
                f"TURN ORDER BLOCK: Expected next actor {expected_actor!r} "
                f"(already posted this round: {posted_actors_this_round}), got {meta['actor']!r}."
            )

    return meta


def main() -> None:
    ap = argparse.ArgumentParser(description="Validate and post a turn verbatim to GitHub.")
    ap.add_argument("--file", required=True, type=pathlib.Path)
    ap.add_argument("--repo", default=REPO_SLUG)
    ap.add_argument("--issue", type=int, default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    body = args.file.read_text(encoding="utf-8")
    issue = args.issue if args.issue is not None else parse_active_issue()
    comments = fetch_comments(args.repo, issue)

    try:
        meta = validate_turn(body, comments, force=args.force)
    except (ValueError, RuntimeError) as exc:
        print(f"[REJECTED] {exc}", file=sys.stderr)
        sys.exit(2)

    if args.dry_run:
        print(json.dumps({"status": "dry_run_ok", "issue": issue, **meta}, indent=2))
        return

    res = subprocess.run(
        [
            "gh",
            "api",
            "-X",
            "POST",
            f"repos/{args.repo}/issues/{issue}/comments",
            "-F",
            f"body=@{args.file}",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    posted = json.loads(res.stdout)
    print(
        json.dumps(
            {
                "status": "posted",
                "issue": issue,
                "comment_id": posted["id"],
                "html_url": posted["html_url"],
                "created_at": posted["created_at"],
                **meta,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
