"""JoomBench: deterministic paired plans and descriptive summaries; no agent execution."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import re
import statistics
import sys

VERSION = 1
ARMS = ("baseline", "joomcraft")
GATES = ("static", "runtime", "browser", "acceptance", "security_review", "budget")
STATES = ("pass", "fail", "incomplete")
IDENTITY = ("model", "harness_revision", "environment_sha256", "skills_revision",
            "fixture_sha256", "evaluator_revision")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode("utf-8")).hexdigest()


def positive_int(value):
    return type(value) is int and value > 0


def make_plan(tasks, config, repeats, seed):
    if not positive_int(repeats) or repeats > 100 or type(seed) is not int:
        raise ValueError("repeats must be 1..100 and seed an integer")
    if not isinstance(config, dict) or set(config) != set(IDENTITY) | {"budget"}:
        raise ValueError("config must have exact identity fields and budget")
    for key in IDENTITY:
        value = config[key]
        if not isinstance(value, str) or not value.strip():
            raise ValueError("missing identity: " + key)
        if key.endswith("_sha256") and not re.fullmatch(r"[0-9a-f]{64}", value):
            raise ValueError("expected SHA-256: " + key)
    budget = config["budget"]
    if not isinstance(budget, dict) or set(budget) != {"max_tokens", "max_seconds", "max_tool_calls"} or not all(positive_int(v) for v in budget.values()):
        raise ValueError("budget requires positive integer max_tokens, max_seconds, max_tool_calls")
    if tasks.get("schema_version") != VERSION or not isinstance(tasks.get("tasks"), list) or not tasks["tasks"]:
        raise ValueError("invalid task catalog")
    seen = set()
    pairs = []
    rng = random.Random(seed)
    for task in tasks["tasks"]:
        task_id, prompt = task["id"], task["prompt"]
        if not isinstance(task_id, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", task_id) or task_id in seen:
            raise ValueError("invalid or duplicate task id")
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("empty task prompt")
        seen.add(task_id)
        first = rng.randrange(2)
        for trial in range(1, repeats + 1):
            order = list(ARMS if (first + trial - 1) % 2 == 0 else reversed(ARMS))
            pairs.append({"id": f"{task_id}:{trial}", "task": task_id, "trial": trial,
                          "prompt": prompt, "prompt_sha256": digest(prompt), "order": order})
    rng.shuffle(pairs)
    plan = {"schema_version": VERSION, "config": config, "repeats": repeats,
            "seed": seed, "task_catalog_sha256": digest(tasks), "pairs": pairs}
    return dict(plan, plan_id=digest(plan))


def summarize(plan, results):
    body = {k: v for k, v in plan.items() if k != "plan_id"}
    if plan.get("schema_version") != VERSION or plan.get("plan_id") != digest(body):
        raise ValueError("invalid plan hash or version")
    pairs = plan["pairs"]
    ids = {p["id"] for p in pairs}
    if not pairs or len(ids) != len(pairs):
        raise ValueError("empty or duplicate planned pairs")
    if results.get("schema_version") != VERSION or results.get("plan_id") != plan["plan_id"] or not isinstance(results.get("runs"), list):
        raise ValueError("results do not match plan")
    runs = {}
    for row in results["runs"]:
        key = (row["pair_id"], row["arm"])
        if key[0] not in ids or key[1] not in ARMS or key in runs:
            raise ValueError("unexpected or duplicate run")
        if not isinstance(row.get("artifact"), str) or not row["artifact"].strip():
            raise ValueError("run requires artifact/evidence reference")
        gates = row["gates"]
        if set(gates) != set(GATES):
            raise ValueError("exact gate set required")
        for gate in gates.values():
            if gate["status"] not in STATES or not isinstance(gate.get("evidence"), str) or not gate["evidence"].strip():
                raise ValueError("gate requires status and evidence")
        for metric in ("seconds", "tokens", "tool_calls"):
            v = row.get(metric)
            if v is not None and (type(v) not in (int, float) or not math.isfinite(v) or v < 0 or (metric in ("tokens", "tool_calls") and type(v) is not int)):
                raise ValueError("invalid metric: " + metric)
        states = {g["status"] for g in gates.values()}
        status = "fail" if "fail" in states else "incomplete" if "incomplete" in states else "pass"
        budget = plan["config"]["budget"]
        for metric in ("seconds", "tokens", "tool_calls"):
            if row.get(metric) is not None and row[metric] > budget["max_" + metric]:
                status = "fail"
        if any(row.get(metric) is None for metric in ("seconds", "tokens", "tool_calls")) and status == "pass":
            status = "incomplete"
        runs[key] = (status, row)
    counts = {a: {s: 0 for s in ("pass", "fail", "incomplete", "missing")} for a in ARMS}
    comparison = {k: 0 for k in ("both_pass", "baseline_only_pass", "joomcraft_only_pass", "neither_pass", "unresolved")}
    deltas = {"seconds": [], "tokens": [], "tool_calls": []}
    by_task = {}
    for pair in pairs:
        a, b = [runs.get((pair["id"], arm), ("missing", {})) for arm in ARMS]
        task = by_task.setdefault(pair["task"], {"pairs": 0, "baseline_pass": 0, "joomcraft_pass": 0})
        task["pairs"] += 1
        for arm, item in zip(ARMS, (a, b)):
            counts[arm][item[0]] += 1
            task[arm + "_pass"] += int(item[0] == "pass")
        if any(x[0] in ("missing", "incomplete") for x in (a, b)):
            comparison["unresolved"] += 1
        else:
            label = ("both_pass" if a[0] == b[0] == "pass" else "baseline_only_pass" if a[0] == "pass"
                     else "joomcraft_only_pass" if b[0] == "pass" else "neither_pass")
            comparison[label] += 1
        for metric in deltas:
            if a[0] in ("pass", "fail") and b[0] in ("pass", "fail") and a[1].get(metric) is not None and b[1].get(metric) is not None:
                deltas[metric].append(b[1][metric] - a[1][metric])
    n = len(pairs)
    return {"schema_version": VERSION, "plan_id": plan["plan_id"], "planned_pairs": n,
            "recorded_runs": len(runs), "planned_runs": n * 2, "counts": counts,
            "pass_rate": {a: counts[a]["pass"] / n for a in ARMS},
            "pass_rate_difference_pp": 100 * (counts["joomcraft"]["pass"] - counts["baseline"]["pass"]) / n,
            "paired_outcomes": comparison, "by_task": by_task,
            "paired_metric_differences": {k: {"n": len(v), "median_joomcraft_minus_baseline": statistics.median(v) if v else None} for k, v in deltas.items()},
            "complete": comparison["unresolved"] == 0, "descriptive_only": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--tasks", type=Path, default=Path(__file__).with_name("tasks.json"))
    p.add_argument("--config", type=Path, required=True)
    p.add_argument("--repeats", type=int, default=5)
    p.add_argument("--seed", type=int, default=42)
    s = sub.add_parser("summarize")
    s.add_argument("--plan", type=Path, required=True)
    s.add_argument("--results", type=Path, required=True)
    for cmd in (p, s):
        cmd.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = (make_plan(read(args.tasks), read(args.config), args.repeats, args.seed)
                  if args.command == "plan" else summarize(read(args.plan), read(args.results)))
        with args.out.open("x", encoding="utf-8") as stream:
            json.dump(report, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"JoomBench: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote {args.out}")
    return 0 if args.command == "plan" or report["complete"] else 2


if __name__ == "__main__":
    sys.exit(main())
