"""Write docs/data/<highway id>.csv: every 2 km piece's stage in every quarter, the same table as the page's Download CSV button.

    python tools/export_data.py

Reads the data already built into docs/index.html, so the files can never disagree with the page.
build_dashboard.py and render_pages.py run it after writing the pages."""
import csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
STAGES = ["No data", "Not started", "Clearing", "Earthwork", "Paved"]        # as the page names them
pretty = lambda q: q[:4] + " " + q[4:]

def export():
    page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    highways = json.loads(re.search(r"^const HIGHWAYS = (.*);$", page, re.M).group(1))
    out = ROOT / "docs/data"
    out.mkdir(exist_ok=True)
    for h in highways:
        if not h.get("segs"):
            continue
        P, names = h["periods"], {s["id"]: s["label"] for s in h["stretches"]}
        first = lambda row, k: next((pretty(P[i]) for i, (v, _) in enumerate(row) if v >= k), "")
        with open(out / f"{h['id']}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["piece", "stretch", "first earthwork", "first paved", "stage in " + pretty(P[-1])] + [pretty(q) for q in P])
            for s in h["segs"]:
                row = s["row"]
                w.writerow([s["label"], names.get(s["stretch"], s["stretch"]), first(row, 3), first(row, 4), STAGES[row[-1][0]]]
                           + [STAGES[v] + ("*" if carried else "") for v, carried in row])
        print(f"wrote docs/data/{h['id']}.csv ({len(h['segs'])} pieces)")

if __name__ == "__main__":
    export()
