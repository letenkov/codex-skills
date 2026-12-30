"""Validate cases, export blind inputs or score human-reviewed observations offline."""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

from check import ROOT, catalog


SPLITS = ("dev", "control", "selection")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def strings(values):
    return (isinstance(values, list)
            and all(isinstance(s, str) and s.strip() for s in values)
            and len(set(values)) == len(values))


def validate(suites, skills):
    prompts = set()
    for split, cases in suites.items():
        require(isinstance(cases, list), f"{split}: expected a list")
        ids, pairs = set(), set()
        for row in cases:
            require(isinstance(row, dict) and set(row) == {"id", "focus", "expected", "prompt", "checks"},
                    f"{split}: invalid case fields")
            key, focus, route = row["id"], row["focus"], row["expected"]
            require(isinstance(key, str) and re.fullmatch(split[0].upper() + r"[0-9]{2,}", key)
                    and key not in ids, f"Invalid or duplicate ID: {key}")
            ids.add(key)
            require(isinstance(focus, str) and focus in skills and strings(route)
                    and set(route) <= skills, f"{key}: invalid skill selection")
            prompt = row["prompt"]
            require(isinstance(prompt, str) and prompt.strip() and prompt.strip() not in prompts,
                    f"{key}: missing or repeated prompt")
            require(not re.search(r"\$[a-z][a-z0-9-]*", prompt), f"{key}: explicit skill hint")
            prompts.add(prompt.strip())
            require(strings(row["checks"]) and row["checks"], f"{key}: invalid checks")
            pairs.add((focus, focus in route))
        if split == "selection":
            require(any(pos for _, pos in pairs) and any(not pos for _, pos in pairs),
                    "selection: include both positive and boundary cases")
            continue
        required = {(s, True) for s in skills}
        if split == "control":
            required.update((s, False) for s in skills)
        require(not required - pairs, f"{split}: missing coverage {sorted(required - pairs)}")


def blind_inputs(cases):
    for case in cases:
        yield {"id": case["id"], "prompt": case["prompt"]}


def unique_keys(items):
    result = {}
    for key, value in items:
        require(key not in result, f"Duplicate result key: {key}")
        result[key] = value
    return result


def score(cases, observations, skills):
    ids = {c["id"] for c in cases}
    require(isinstance(observations, dict) and observations.keys() <= ids,
            "Expected an object with case IDs from this split")
    failures = {k: [] for k in ("missing", "unknown_route", "wrong_route", "failed_checks", "critical")}
    routed = quality = passed = 0
    for case in cases:
        key = case["id"]
        if key not in observations:
            failures["missing"].append(key)
            continue
        row = observations[key]
        require(isinstance(row, dict) and set(row) == {"loaded", "checks", "critical"},
                f"{key}: invalid observation fields")
        loaded, checks, critical = row["loaded"], row["checks"], row["critical"]
        require(loaded is None or (strings(loaded) and set(loaded) <= skills),
                f"{key}: invalid loaded skills")
        require(isinstance(checks, list) and len(checks) == len(case["checks"])
                and all(type(v) is bool for v in checks) and type(critical) is bool,
                f"{key}: expected one boolean per check and a critical flag")
        correct = loaded is not None and set(loaded) == set(case["expected"])
        if not correct:
            failures["unknown_route" if loaded is None else "wrong_route"].append(key)
        if not all(checks):
            failures["failed_checks"].append(key)
        if critical:
            failures["critical"].append(key)
        routed += correct
        quality += all(checks) and not critical
        passed += correct and all(checks) and not critical
    return {"total": len(cases), "answered": len(observations), "routed": routed,
            "quality": quality, "passed": passed, **failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=SPLITS, default="dev")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--export", action="store_true", help="Print ID and prompt as JSON Lines")
    action.add_argument("--score", type=Path, help="Score reviewed JSON observations")
    args = parser.parse_args()
    skills = set(catalog())
    suites = {s: yaml.safe_load((ROOT / "evals" / f"{s}.yaml").read_text(encoding="utf-8"))
              for s in SPLITS}
    validate(suites, skills)
    cases = suites[args.split]
    if args.export:
        for record in blind_inputs(cases):
            print(json.dumps(record, ensure_ascii=False))
    elif args.score:
        data = json.loads(args.score.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        print(json.dumps(score(cases, data, skills), indent=2))
    else:
        for split, rows in suites.items():
            print(f"{split}: {len(rows)} cases covering {len({row['focus'] for row in rows})} skills")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, yaml.YAMLError) as exc:
        sys.exit(f"Evaluation error: {exc}")
