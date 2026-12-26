"""Render the phase index from Markdown ticket tables. Read-only by default."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATES = ("Blocked", "In progress", "In review", "Ready", "Backlog", "Done")


def render(root: Path) -> str:
    rows = []
    seen = set()
    completed = 0
    for folder in sorted((root / "phases").iterdir()):
        if not folder.is_dir():
            continue
        status = (folder / "status.md").read_text(encoding="utf-8")
        plan = (folder / "plan.md").read_text(encoding="utf-8")
        spec = (folder / "spec.md").read_text(encoding="utf-8")
        title = status.splitlines()[0][2:]
        tickets = {}
        for line in status.splitlines():
            if not line.startswith("| [MP-"):
                continue
            link, _, state, evidence = map(str.strip, line.strip("|").split("|"))
            ticket = link.split("]")[0][1:]
            if ticket in seen or state not in STATES:
                raise ValueError(f"{title} / {ticket}: duplicate ID or invalid state")
            if state in ("Blocked", "Done") and evidence in ("", "—"):
                raise ValueError(f"{ticket}: missing evidence or blocker")
            seen.add(ticket)
            tickets[ticket] = state
        planned = re.findall(r"^## (MP-\d+)$", plan, re.MULTILINE)
        checks = re.findall(r"^\| \[(MP-\d+)\]", spec, re.MULTILINE)
        if not tickets or list(tickets) != planned or planned != checks:
            raise ValueError(f"{title}: inconsistent tickets in status, plan and spec")
        done = list(tickets.values()).count("Done")
        completed += done
        phase = next(state for state in STATES if state in tickets.values())
        if phase == "Done" and "**Phase review** — Accepted" not in status:
            phase = "In review"
        focus = ", ".join(key for key, state in tickets.items() if state == phase)
        if phase in ("Backlog", "Done"):
            focus = "—"
        path = folder.relative_to(root).as_posix()
        rows.append(
            f"| [{title}]({path}/status.md) | {phase} | {done}/{len(tickets)} | {focus} "
            f"| [Spec]({path}/spec.md) · [Plan]({path}/plan.md) · [History]({path}/history.md) |"
        )
    return "\n".join(
        [
            "# Delivery phase snapshot",
            "",
            "[Live issue board](https://github.com/olivx/media-content-pilot/issues) · "
            "This offline summary reflects the last phase handoff.",
            "",
            f"**{completed}/{len(seen)} tickets done** across {len(rows)} phases. "
            "Counts track tickets. Release acceptance depends on the demonstration.",
            "",
            "[Product roadmap](roadmap.md) · [Current handoff](status.md) · "
            "[Update the snapshot](README.md)",
            "",
            "| Phase and tickets | State | Done | Focus | Records |",
            "|---|---|---|---|---|",
            *rows,
            "",
            "Generated from phase status files. See each specification for dependencies.",
            "",
        ]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update board.md")
    args = parser.parse_args()
    board = ROOT / "board.md"
    content = render(ROOT)
    if args.write:
        board.write_text(content, encoding="utf-8")
    elif not board.exists() or board.read_text(encoding="utf-8") != content:
        parser.error("Stale board. Run with --write after reviewing ticket changes.")
    else:
        print("Board matches the phase records.")
