"""Demonstrate process-based inspection, content-based caching and the assembly gate."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from uuid import uuid4

HERE = Path(__file__).resolve().parent
BOT = "demo.inspect_caption@1"


def digest(value):
    encoded = json.dumps(value, sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()


def inspect(scene):
    duration = scene["duration_ms"]
    end = scene["caption_end_ms"]
    ok = 0 < end <= duration
    return {
        "item": scene["id"],
        "duration_ms": duration,
        "decision": "pass" if ok else "fail",
        "reasons": [] if ok else ["caption_drift"],
    }


def execute(scene, folder):
    key = digest([BOT, scene])
    target = folder / (key + ".json")
    if target.exists():
        saved = json.loads(target.read_text(encoding="utf-8"))
        if saved["key"] != key or digest(saved["report"]) != saved["checksum"]:
            raise ValueError("Inconsistent cache. Check " + str(target))
        return saved["report"], "reused"

    child = subprocess.run(
        [sys.executable, str(HERE / "demo.py"), "--child"],
        input=json.dumps(scene), capture_output=True, text=True, timeout=10,
    )
    if child.returncode:
        raise RuntimeError(child.stderr)
    report = json.loads(child.stdout)
    if report["item"] != scene["id"] or report["decision"] not in ("pass", "fail"):
        raise ValueError("Invalid manifest")
    record = {"key": key, "bot": BOT, "input": scene, "report": report,
              "checksum": digest(report)}
    temp = folder / (uuid4().hex + ".tmp")
    temp.write_text(json.dumps(record, indent=2), encoding="utf-8")
    temp.replace(target)
    return report, "executed"


def run(scenes, folder):
    if not scenes or len({s["id"] for s in scenes}) != len(scenes):
        raise ValueError("Provide scenes with unique IDs")
    folder.mkdir(parents=True, exist_ok=True)
    results = [execute(scene, folder) for scene in scenes]
    for report, source in results:
        print(report["item"], source, report["decision"], *report["reasons"])
    if any(r["decision"] != "pass" for r, _ in results):
        print("Assembly blocked")
        return 2
    print("Assembly cleared", sum(r["duration_ms"] for r, _ in results), "ms")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--child", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--fix", action="store_true")
    parser.add_argument("--state", type=Path, default=Path(".demo"))
    args = parser.parse_args()
    if args.child:
        print(json.dumps(inspect(json.load(sys.stdin))))
    else:
        items = json.loads((HERE / "scenes.json").read_text(encoding="utf-8"))
        if args.fix:
            for item in items:
                if item["id"] == "s02":
                    item["caption_end_ms"] = 4950
        sys.exit(run(items, args.state))
