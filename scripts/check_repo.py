"""Checks that the docs still match the API and the repo. Standard library only, no API key.

    python scripts/check_repo.py            # local links and anchors, example prompts
    python scripts/check_repo.py --live     # also the README parameter tables against the live model list
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = {"magi-2.0-frames": "## Magi 2 parameters", "magi-2.0": "### Text-to-video"}


def anchor(heading):
    """The id GitHub gives a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def check_links(root):
    text = (root / "README.md").read_text(encoding="utf-8")
    prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)  # "# comment" in code is not a heading
    anchors = {anchor(h) for h in re.findall(r"^#{1,6} (.+)$", prose, re.M)}
    problems = []
    for target in re.findall(r"\]\(([^)\s]+)\)", prose) + re.findall(r'(?:src|href)="([^"]+)"', prose):
        if target.startswith("#"):
            if target[1:] not in anchors:
                problems.append(f"README.md: no heading for {target}")
        elif not re.match(r"[a-z]+:", target) and not (root / target.split("#")[0].split("?")[0]).exists():
            problems.append(f"README.md: missing file {target}")
    return problems


def example_prompts(root):
    """The café prompts are copied into three examples and the README; they must stay identical."""
    found = {}
    for name in ("examples/python.py", "examples/curl.sh", "examples/node.mjs"):
        text = (root / name).read_text(encoding="utf-8")
        for key in ("FRAME_PROMPT", "VIDEO_PROMPT"):
            match = re.search(rf'^(?:const )?{key} ?= ?"((?:[^"\\]|\\.)*)"', text, re.M)
            found.setdefault(key, {})[name] = match.group(1).replace('\\"', '"') if match else None
    return found


def check_prompts(root):
    readme = (root / "README.md").read_text(encoding="utf-8")
    problems = []
    for key, copies in example_prompts(root).items():
        values = set(copies.values())
        if None in values or len(values) != 1:
            problems.append(f"{key} differs between {', '.join(copies)}")
        elif values.pop() not in readme:
            problems.append(f"{key} in the examples is not the prompt shown in README.md")
    return problems


def table_rows(text, heading):
    """{input name: (required, range cell)} of the first table under `heading`."""
    start = text.find("\n" + heading)
    if start < 0:
        return {}
    rows = {}
    for line in text[start + 1:].splitlines()[1:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("| `") and len(cells) >= 4:
            rows[cells[0].strip("`")] = (cells[2] == "yes", cells[3])
        elif rows and not line.startswith("|"):
            break
    return rows


def compare(model, rows, inputs):
    """Differences between a README table and the API's input list for `model`."""
    live = {i["name"]: i for i in inputs}
    problems = [f"{model}: README does not list `{n}`" for n in live.keys() - rows.keys()]
    problems += [f"{model}: README lists `{n}`, which the API does not have" for n in rows.keys() - live.keys()]
    for name in live.keys() & rows.keys():
        required, cell = rows[name]
        spec = live[name]
        if required != spec["required"]:
            problems.append(f"{model}: `{name}` required should be {'yes' if spec['required'] else 'no'}")
        documented = cell.replace(",", "")
        if spec.get("max_length") and str(spec["max_length"]) not in documented:
            problems.append(f"{model}: `{name}` maximum length is now {spec['max_length']}")
        values = spec.get("values") or []
        if values and all(v.isdigit() for v in values):
            values = [min(values, key=int), max(values, key=int)]  # a range: check its ends
        missing = [v for v in values if f'"{v}"' not in cell]
        if missing:
            problems.append(f"{model}: `{name}` README is missing the values {', '.join(missing)}")
    return sorted(problems)


def check_live(root):
    readme = (root / "README.md").read_text(encoding="utf-8")
    problems = []
    for model, heading in MODELS.items():
        request = urllib.request.Request(f"https://api.imagine.art/v1/models/{model}",
                                         headers={"User-Agent": "magi-2-api-docs-check"})
        with urllib.request.urlopen(request, timeout=30) as response:
            inputs = json.load(response)["data"]["inputs"]
        problems += compare(model, table_rows(readme, heading), inputs)
    return problems


def main():
    problems = check_links(ROOT) + check_prompts(ROOT)
    if "--live" in sys.argv[1:]:
        problems += check_live(ROOT)
    print("\n".join(problems) or "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
