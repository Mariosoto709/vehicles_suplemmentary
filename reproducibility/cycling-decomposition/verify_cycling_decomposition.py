"""Read frozen E1 artifacts only; print a verification report or reconstructed CSV.

No project imports, optimization, geometric evaluation, certification, or writes.
Requires Python 3.10+ and ijson. Use python -B to avoid bytecode creation.
"""
import argparse
import csv
import hashlib
import json
import math
import sqlite3
import statistics
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import ijson

SEEDS = (101, 202, 303, 404, 505)
SELECTION = "docs/scientific-final/analysis/RESULTADOS_PRESUPUESTOS.csv"
SELECTION_SHA = "0fc7e6b02833a63b03306cf117eabfeea9998493ee86758e36c98901ae56f289"
FIELDS = ("case,size,area,mode,seed,premium_budget,C_cap,C_B,C_C,id_B,id_C,"
          "physical_B,physical_C,H_corridor_B,H_corridor_C,H_signal_B,H_signal_C,"
          "H_other_B,H_other_C,H_intersection_B,H_intersection_C,H_total_B,H_total_C,"
          "delta_corridor,delta_signal,delta_other,delta_intersection,delta_total,"
          "visits_B,visits_C,signal_visits_B,signal_visits_C,primary_component,"
          "source_COMPLETE,source_sha256").split(",")
TEXT = {"case", "area", "mode", "id_B", "id_C", "physical_B", "physical_C",
        "primary_component", "source_COMPLETE", "source_sha256"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read(path):
    with path.open(encoding="utf-8-sig") as f:
        return json.load(f)


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def locate(root, saved):
    """Rebase archived absolute paths on the explicitly supplied repository."""
    text = str(saved).replace("\\", "/")
    if "/pareto_project/" in text:
        text = text.split("/pareto_project/", 1)[1]
    path = (root / text).resolve()
    require(path.is_relative_to(root), f"Source outside supplied repository: {saved}")
    require(path.is_file(), f"Missing source: {path}")
    return path


def reconstruct(root):
    sources = {}
    errors = Counter()

    def record(path, expected=None):
        digest = sha(path)
        require(expected is None or digest == expected, f"SHA-256 mismatch: {path}")
        sources[path.relative_to(root).as_posix()] = digest
        return digest

    def agree(actual, expected, label):
        require(math.isfinite(actual) and math.isfinite(float(expected)), label)
        error = abs(actual - float(expected))
        errors[label.split(":")[0]] = max(errors[label.split(":")[0]], error)
        require(error <= 1e-8, f"Objective mismatch {label}: {actual} != {expected}")

    selection = root / SELECTION
    record(selection, SELECTION_SHA)
    chosen = [x for x in table(selection) if x["case"].endswith("-cycling")
              and x["strategy"] in ("B", "C") and float(x["premium_budget"]) == .05]
    expected_keys = {(f"N{n}-{a}-cycling", str(s), t) for n in (8, 20, 50)
                     for a in ("B04", "B08", "B10") for s in SEEDS for t in ("B", "C")}
    require(len(chosen) == 90 and {(x["case"], x["seed"], x["strategy"]) for x in chosen}
            == expected_keys, "Missing or duplicate official selections")
    sourcefile = root / "docs/scientific-final/source/FINAL_RESULTS_135.csv"
    inventoryfile = root / "docs/scientific-final/analysis/INVENTARIO_DEFINITIVO.csv"
    record(sourcefile); record(inventoryfile)
    completed = {(x["case"], x["seed"]): x for x in table(sourcefile)}
    inventory = {x["case"]: x for x in table(inventoryfile)}
    ratesdir = root / "outputs/arc/scientific-final-20261205/inputs/rates"
    files = {"corridors": ratesdir / "rate_bundle_corredores_cycling.json",
             "intersections": ratesdir / "rate_bundle_cruces_cycling.json",
             "groups": ratesdir / "cruces_fisicos.json"}
    hashes = {k: record(p) for k, p in files.items()}
    corridors = read(files["corridors"])
    intersections = read(files["intersections"])
    for bundle in (corridors, intersections):
        require(bundle["group"] == "cycling" and bundle["years"] == [2024, 2025],
                "Unexpected mode or historical period")
    rates = {u: x["mean"] for u, x in corridors["corridors"].items()}
    aliases = read(files["groups"])
    rho = {}
    for j, x in intersections["intersections"].items():
        p, value = aliases[j], x["mean"]
        require(value is not None and math.isfinite(value) and value >= 0,
                f"Missing/invalid intersection rate: {j}")
        require(p not in rho or rho[p] == value, f"Inconsistent member rates: {p}")
        rho[p] = value
    featurefile = root / "outputs/rates/cruces_fisicos_variables.csv"
    record(featurefile)
    delivery = root / "outputs/rates/delivery/rates-original.zip"
    with zipfile.ZipFile(delivery) as z:
        require(z.read("rates/cruces_fisicos_variables.csv") == featurefile.read_bytes(),
                "Physical-group features differ from original statistical delivery")
    signal = {x["unit"]: int(float(x["semaforo"])) for x in table(featurefile)}
    rows, needed, domains = {}, defaultdict(set), {}
    for selected in chosen:
        case, seed, strategy = selected["case"], selected["seed"], selected["strategy"]
        src = completed[case, seed]
        completefile = locate(root, src["source_COMPLETE"])
        record(completefile, src["source_sha256"])
        require(selected["source_sha256"] == src["source_sha256"], "Selection source mismatch")
        complete = read(completefile)
        identity = complete["cache_domain"]
        require(all(identity["files"][k] == v for k, v in hashes.items()), "Rate identity mismatch")
        require(case not in domains or domains[case] == identity, "Cross-seed domain mismatch")
        domains[case] = identity
        dbfile = locate(root, complete["cache"])
        with sqlite3.connect(dbfile.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
            require(json.loads(db.execute("SELECT payload FROM metadata WHERE id=1").fetchone()[0])
                    == identity, "Certificate-database domain mismatch")
            found = db.execute("SELECT row_json,certificate FROM solutions WHERE physical=?",
                               (selected["physical"],)).fetchone()
            require(found is not None, f"Missing physical solution: {selected['physical']}")
            row, receipt = map(json.loads, found)
        require(receipt["validated_solutions"] == 1 and row["feasible"], "Invalid stored receipt")
        visits = Counter()
        for tour in row["tours"]:
            require(tour["feasible"] and tour["continuations_valid"] and not tour.get("pending_visits"),
                    "Incomplete stored tour evidence")
            require(all(isinstance(n, int) and n >= 0 for n in tour["accepted_visits"].values()),
                    "Invalid accepted-visit multiplicity")
            visits.update(tour["accepted_visits"])
        require(all(p in rho and p in signal for p in visits), "Unknown visited physical group")
        paths = Counter(row["path_ids"])
        require(paths == Counter(p for t in row["tours"] for p in t["path_ids"]),
                "Tour/solution path-occurrence mismatch")
        nodal = sum(n * rho[p] for p, n in visits.items())
        flagged = sum(n * rho[p] for p, n in visits.items() if signal[p])
        agree(nodal, selected["intersection_H"], "intersection:selected")
        agree(nodal, row["historical_nodal"], "intersection:stored")
        agree(row["objectives"][0], selected["C"], "cost:selected")
        agree(row["objectives"][1], selected["H"], "stored_total:selected")
        rows[case, seed, strategy] = dict(selected=selected, row=row, paths=paths,
             signal=flagged, other=nodal-flagged, intersection=nodal,
             visits=sum(visits.values()), signal_visits=sum(n for p, n in visits.items() if signal[p]))
        needed[case].update(paths)
    for case in sorted(needed):
        item = inventory[case]
        manifestfile = locate(root, item["source"])
        record(manifestfile, item["source_sha256"])
        entry = read(manifestfile)["config"]["prepared"]["files"]["catalogue"]
        require(entry["sha256"] == domains[case]["files"]["catalogue"], "Catalogue identity mismatch")
        catalogue = locate(root, entry["path"])
        found = {}
        # A single streaming read both hashes and parses each large catalogue.
        class Reader:
            def __init__(self, stream):
                self.stream, self.digest = stream, hashlib.sha256()
            def read(self, n=-1):
                block = self.stream.read(n); self.digest.update(block); return block
        with catalogue.open("rb") as stream:
            wrapped = Reader(stream)
            for pid, path in ijson.kvitems(wrapped, "paths", use_float=True):
                if pid in needed[case]:
                    lengths = path["unit_lengths_m"]
                    require(all(u in rates and rates[u] is not None and math.isfinite(rates[u])
                                and rates[u] >= 0 and math.isfinite(m) and m >= 0
                                for u, m in lengths.items()), f"Missing/invalid corridor support: {pid}")
                    found[pid] = sum(m / 1000 * rates[u] for u, m in lengths.items())
        require(wrapped.digest.hexdigest() == entry["sha256"], f"Catalogue hash mismatch: {case}")
        sources[catalogue.relative_to(root).as_posix()] = entry["sha256"]
        require(set(found) == needed[case], f"Selected path absent from catalogue: {case}")
        for (domain, seed, strategy), r in rows.items():
            if domain != case:
                continue
            r["corridor"] = sum(n * found[p] for p, n in r["paths"].items())
            r["total"] = r["corridor"] + r["intersection"]
            agree(r["corridor"], r["selected"]["corridor_H"], "corridor:selected")
            agree(r["corridor"], r["row"]["historical_linear"], "corridor:stored")
            agree(r["total"], r["selected"]["H"], "total:selected")
        print(f"Verified {case}", file=sys.stderr, flush=True)
    output = []
    for case in sorted(needed, key=lambda x: (int(x.split('-')[0][1:]), x)):
        for seed in SEEDS:
            b, c = (rows[case, str(seed), s] for s in ("B", "C"))
            size, area, mode = case.split("-")
            x = dict(case=case, size=int(size[1:]), area=area, mode=mode, seed=seed,
                     premium_budget=.05, C_cap=float(b["selected"]["C_cap"]),
                     source_COMPLETE=completed[case, str(seed)]["source_COMPLETE"].replace("\\", "/"),
                     source_sha256=b["selected"]["source_sha256"])
            require(b["selected"]["C_cap"] == c["selected"]["C_cap"], "Paired cap mismatch")
            for s, r in (("B", b), ("C", c)):
                for f in ("C", "id", "physical"):
                    x[f+"_"+s] = float(r["selected"][f]) if f == "C" else r["selected"][f]
                for f in ("corridor", "signal", "other", "intersection", "total"):
                    x["H_"+f+"_"+s] = r[f]
                x["visits_"+s], x["signal_visits_"+s] = r["visits"], r["signal_visits"]
            for f in ("corridor", "signal", "other", "intersection", "total"):
                x["delta_"+f] = b[f]-c[f]
            agree(x["delta_total"], x["delta_corridor"]+x["delta_signal"]+x["delta_other"],
                  "paired:identity")
            x["primary_component"] = ("unchanged" if abs(x["delta_total"]) <= 1e-8 else
                  "intersection" if x["delta_intersection"] > x["delta_corridor"] else "corridor")
            output.append(x)
    means = {f: statistics.mean(x["delta_"+f] for x in output)
             for f in ("corridor", "signal", "other", "intersection", "total")}
    return output, dict(status="PASSED", paired_rows=45, selected_records=90,
           catalogues_checked=9, mismatches=[], maximum_absolute_errors=dict(errors),
           primary_counts=dict(Counter(x["primary_component"] for x in output)),
           mean_paired_differences=means, input_sha256=sources,
           qualification="Read-only accounting reconstruction; stored receipts inspected, no new certification")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("CYCLING_BC_5PCT.csv"))
    parser.add_argument("--emit-csv", action="store_true", help="Print reconstructed CSV instead of checking it")
    args = parser.parse_args()
    try:
        rows, report = reconstruct(args.repo.resolve())
        if args.emit_csv:
            writer = csv.DictWriter(sys.stdout, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader(); writer.writerows(rows)
        else:
            given = table(args.csv)
            require(len(given) == len(rows), "CSV row-count mismatch")
            for wanted, actual in zip(rows, given):
                require(set(actual) == set(FIELDS), "CSV schema mismatch")
                for field in FIELDS:
                    require(str(wanted[field]) == actual[field] if field in TEXT else
                            math.isfinite(float(actual[field])) and
                            abs(float(wanted[field])-float(actual[field])) <= 1e-10,
                            f"CSV mismatch: {wanted['case']}/{wanted['seed']}/{field}")
            report.update(csv_sha256=sha(args.csv), csv_verified=True)
            print(json.dumps(report, indent=2, allow_nan=False))
    except Exception as error:
        print(json.dumps(dict(status="FAILED", error=str(error))), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
