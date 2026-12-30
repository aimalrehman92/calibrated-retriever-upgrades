"""Check published contrasts using the included aggregate tables. No API calls."""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "results"

def rows(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def check(actual, expected):
    if not math.isclose(actual, expected, abs_tol=1e-8):
        raise ValueError(f"Expected {expected}, observed {actual}")

def main():
    retrieval = {r["Policy"]: r for r in rows("01_retrieval")}
    joint = retrieval["joint_logistic"]
    risk = float(joint["Any loss %"])
    check(risk, 100 * 55 / 1086)
    print(f"Joint risk {risk:.4f}% (target 5%)")
    contrasts = {r["Test"]: r for r in rows("02_primary_pp")}
    for test, value in [
        ("A", float(retrieval["depth10"]["Any loss %"]) - risk),
        ("B", float(joint["Utility %"]) - float(retrieval["calibrated_uniform"]["Utility %"])),
    ]:
        check(value, float(contrasts[test]["estimate"]))
        print(f"{test}: {value:.2f} pp")
    summary = rows("reader_summary")
    for num, name in enumerate(["gpt-5.4-mini-2026-03-17", "gpt-6-luna", "claude-sonnet-4-6"], 1):
        arms = {r["arm"]: r for r in summary if r["reader"] == name}
        loss = float(arms["always"]["harm_pct"]) - float(arms["joint_logistic"]["harm_pct"])
        result, = [r for r in rows(f"S{num:02}_intervals")
                   if r["model"] == "equal_mean" and r["metric"] == "primary_harm_reduction"]
        check(loss, 100 * float(result["estimate"]))
        lo, hi = (100 * float(result[k]) for k in ("low", "high"))
        print(f"{name}: {loss:.2f} pp [{lo:.2f}, {hi:.2f}]")
    print("Aggregate checks passed.")

if __name__ == "__main__":
    main()
