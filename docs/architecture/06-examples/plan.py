"""Read trusted sample recipes without running bots."""
from pathlib import Path
import yaml

TEMPLATES = Path(__file__).resolve().parents[1] / "04-templates"


def load(name):
    return yaml.safe_load((TEMPLATES / name).read_text(encoding="utf-8"))


def plan(recipe, count):
    if recipe["schema"] != 1 or count < 1:
        raise ValueError("Invalid schema or count")
    steps = {s["id"]: s for s in recipe["steps"]}
    if len(steps) != len(recipe["steps"]) or set(steps) & {"item", "input"}:
        raise ValueError("Duplicate or reserved identifier")
    deps = {name: set() for name in steps}
    for name, step in steps.items():
        if "each" in step and "collect" in step:
            raise ValueError(name)
        refs = list(step["bind"].values())
        refs.extend(step[k] for k in ("each", "collect") if k in step)
        for ref in refs:
            parent, field = ref.split(".", 1)
            if parent == "input":
                valid = field in recipe["inputs"]
            elif parent == "item":
                valid = "each" in step
            else:
                source = steps.get(parent, {})
                valid = field in source.get("emits", [])
                if "each" in source:
                    valid &= source["each"] == step.get("each", step.get("collect"))
                deps[name].add(parent)
            if not valid:
                raise ValueError(f"{name} cannot read {ref}")
    order = []
    while len(order) < len(deps):
        ready = [k for k in steps if k not in order and deps[k].issubset(order)]
        if not ready:
            raise ValueError("Dependency cycle")
        order.extend(ready)
    ancestors = {}
    for name in order:
        ancestors[name] = set(deps[name])
        for parent in deps[name]:
            ancestors[name].update(ancestors[parent])
        for target in steps[name].get("repair", {}).values():
            if target not in ancestors[name] or steps[target].get("each") != steps[name].get("each"):
                raise ValueError(f"Invalid repair in {name}")
    return [(name, count if "each" in steps[name] else 1) for name in order]


if __name__ == "__main__":
    for filename in ("video.yml", "catalog.yml"):
        tasks = plan(load(filename), 3)
        print(filename, sum(size for _, size in tasks), "tasks")
        for name, size in tasks:
            print(" ", name, size)
