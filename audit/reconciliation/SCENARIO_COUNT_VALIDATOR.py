"""Read-only documentary validator; does not execute functional tests."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "audit/reconciliation/MASTER_TEST_SCENARIO_REGISTRY.json"
FILES = ["P0_D2_SEMANTIC_CONSOLIDATED.json", "P0_MISSING_CRITERIA_REVIEW.json", "P0_CONTROL_TESTS.json"]

def validate():
    registry = json.loads(REG.read_text(encoding="utf-8"))
    expected = []
    for name in FILES:
        source = "implementation/remediation/" + name
        doc = json.loads((ROOT / source).read_text(encoding="utf-8"))
        for row in doc["rows"]:
            criterion = row.get("criterion_id") or row["id"]
            for polarity in ("positive", "negative"):
                if not row.get(polarity):
                    raise ValueError(f"Missing {polarity}: {criterion}")
                expected.append((criterion + ":" + polarity, criterion, source, polarity))
    actual = [(r["id"], r["criterion"], r["source"], r["polarity"]) for r in registry["entries"]]
    if Counter(actual) != Counter(expected) or len(set(r[0] for r in actual)) != len(actual):
        raise ValueError("Registry mismatch or duplicate scenario ID")
    counts = {"criteria": len(set(r[1] for r in actual)), "scenarios": len(actual), "executed": 0}
    if any(r["status"] != "NOT_TESTED" for r in registry["entries"]) or registry["counts"] != counts:
        raise ValueError("Unexpected documentary status or count")
    print(json.dumps(counts))
if __name__ == "__main__":
    validate()
