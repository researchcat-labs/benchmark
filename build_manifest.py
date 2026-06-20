import csv, json, os
ROOT=os.path.dirname(os.path.abspath(__file__))

def main():
    rows=list(csv.DictReader(open(os.path.join(ROOT,"catalog.csv"))))
    out=[]; missing=[]
    for r in rows:
        dd=r.get("dataset_dir","").strip()
        ref=r.get("reference_figure","").strip()
        has_ds = bool(dd) and os.path.isdir(os.path.join(ROOT,dd)) and any(os.scandir(os.path.join(ROOT,dd)))
        has_ref = bool(ref) and os.path.isfile(os.path.join(ROOT,ref))
        rec=dict(r); rec["has_dataset"]=has_ds; rec["has_reference"]=has_ref
        out.append(rec)
        if r["category"]=="statistical" and not has_ds: missing.append(f"{r['id']}: dataset")
        if r["category"]!="statistical" and not has_ref: missing.append(f"{r['id']}: reference")
    with open(os.path.join(ROOT,"manifest.jsonl"),"w") as f:
        for rec in out: f.write(json.dumps(rec,ensure_ascii=False)+"\n")
    todo_p=sum(1 for r in out if r.get("prompt_status")=="todo")
    todo_f=sum(1 for r in out if r.get("figure_status")=="todo")
    print(f"manifest.jsonl: {len(out)} items | prompts todo: {todo_p} | reference figures todo: {todo_f}")
    if missing:
        print("MISSING ASSETS:"); [print("  -",m) for m in missing]
    else:
        print("all expected assets present")

if __name__=="__main__": main()
