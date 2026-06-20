import json, subprocess, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_manifest_generated_with_40_items_and_flags():
    subprocess.run(["python3","build_manifest.py"],cwd=ROOT,check=True)
    lines=[json.loads(l) for l in open(os.path.join(ROOT,"manifest.jsonl"))]
    assert len(lines)==40
    ids={r["id"] for r in lines}
    assert "stat-01-perovskite" in ids and "flow-13-perovskite-db-cycle" in ids
    for r in lines:
        if r["category"]=="statistical": assert r["has_dataset"] is True, r["id"]
        else: assert r["has_reference"] is True, r["id"]

if __name__=="__main__":
    test_manifest_generated_with_40_items_and_flags(); print("PASS")
