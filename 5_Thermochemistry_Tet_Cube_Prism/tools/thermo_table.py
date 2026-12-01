#!/usr/bin/env python3
"""Collect GFN2 thermochemistry + r2SCAN-3c single points and build the reaction tables
for  Tet_n + Cube -> 2 TP_n  (n = 1, 2, 3), following the JACS SI (Tables S2/S3):

  G_i(GFN2)      = E_i(GFN2) + dG_rrho,i(GFN2)
  G_i(DFT//GFN2) = E_i(DFT)  + dG_rrho,i(GFN2)      (same for H with H(T) = H - E_el)
  dX = 2 X(TP_n) - X(Tet_n) - X(Cube);  dG = dH - T dS

Run from the CSD3 folder:   python3 tools/thermo_table.py   (writes thermo_results.csv)
"""
import csv, os, re, sys

HARTREE2KCAL = 627.5095
STEP1, STEP2 = "1_GFN2_optfreq", "2_r2SCAN3c_SP"
SPECIES = ["Tet1", "Tet2", "Tet3", "Cube", "TP1", "TP2", "TP3"]
PHASES = ["gas", "MeCN"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PATTERNS = {
    "E_el": r"Electronic energy\s+\.\.\.\s+(-?\d+\.\d+)",
    "ZPE": r"Zero point energy\s+\.\.\.\s+(-?\d+\.\d+)",
    "H": r"Total [Ee]nthalpy\s+\.\.\.\s+(-?\d+\.\d+)",
    "TS": r"Final entropy term\s+\.\.\.\s+(-?\d+\.\d+)",
    "G": r"Final Gibbs free energy\s+\.\.\.\s+(-?\d+\.\d+)",
    "T": r"Temperature\s+\.\.\.\s+(\d+\.\d+)\s*K",
}


def last(pattern, text):
    m = re.findall(pattern, text)
    return float(m[-1]) if m else None


def read_step1(path):
    fn = os.path.join(path, "ORCA.out")
    if not os.path.exists(fn):
        return None, "no ORCA.out"
    t = open(fn, errors="replace").read()
    if "ORCA TERMINATED NORMALLY" not in t:
        return None, "not finished"
    d = {k: last(p, t) for k, p in PATTERNS.items()}
    if d["G"] is None:
        return None, "no thermochemistry"
    d["imag"] = [float(x) for x in re.findall(r"(-\d+\.\d+)\s*cm\*\*-1\s*\*\*\*imaginary mode", t)]
    d["converged"] = "HURRAY" in t
    return d, "ok"


def read_step2(path):
    fn = os.path.join(path, "ORCA.out")
    if not os.path.exists(fn):
        return None
    t = open(fn, errors="replace").read()
    if "ORCA TERMINATED NORMALLY" not in t:
        return None
    return last(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)


def main():
    rows, data = [], {}
    for ph in PHASES:
        print(f"\n=== {ph}: per-species values (Eh) ===")
        print(f"{'species':6s} {'E_GFN2':>14s} {'H(T)':>10s} {'TS':>10s} {'dG_rrho':>10s} {'E_DFT':>16s}  notes")
        for sp in SPECIES:
            d, status = read_step1(os.path.join(ROOT, ph, sp, STEP1))
            edft = read_step2(os.path.join(ROOT, ph, sp, STEP2))
            if d is None:
                print(f"{sp:6s}  -- step 1: {status}")
                continue
            d["HT"] = d["H"] - d["E_el"]          # thermal enthalpy correction (incl. ZPE)
            d["dGrrho"] = d["G"] - d["E_el"]
            d["E_DFT"] = edft
            data[(ph, sp)] = d
            notes = []
            if not d["converged"]:
                notes.append("OPT NOT CONVERGED")
            if d["imag"]:
                notes.append(f"{len(d['imag'])} imag: {', '.join(f'{x:.0f}' for x in d['imag'])} cm-1")
            if edft is None:
                notes.append("no DFT SP yet")
            print(f"{sp:6s} {d['E_el']:14.6f} {d['HT']:10.6f} {d['TS']:10.6f} {d['dGrrho']:10.6f} "
                  f"{edft if edft is not None else float('nan'):16.6f}  {'; '.join(notes)}")
            rows.append(dict(phase=ph, species=sp, E_GFN2=d["E_el"], HT=d["HT"], TS=d["TS"], dGrrho=d["dGrrho"],
                             E_DFT=edft, n_imag=len(d["imag"]), imag=" ".join(f"{x:.1f}" for x in d["imag"]),
                             opt_converged=d["converged"]))

    print("\n=== Reaction  Tet_n + Cube -> 2 TP_n  (kcal/mol, T = 298.15 K) ===")
    print(f"{'phase':5s} {'n':2s} {'method':16s} {'dE':>9s} {'ddH':>8s} {'dH':>9s} {'TdS':>9s} {'dG':>9s}")
    for ph in PHASES:
        for n in (1, 2, 3):
            sps = {"Tet": f"Tet{n}", "Cube": "Cube", "TP": f"TP{n}"}
            if not all((ph, s) in data for s in sps.values()):
                print(f"{ph:5s} {n:<2d} -- missing: {[s for s in sps.values() if (ph, s) not in data]}")
                continue
            dd = lambda key: (2 * data[(ph, sps['TP'])][key] - data[(ph, sps['Tet'])][key]
                              - data[(ph, 'Cube')][key]) * HARTREE2KCAL
            ddH, TdS = dd("HT"), dd("TS")
            for method, ekey in (("GFN2", "E_el"), ("r2SCAN-3c//GFN2", "E_DFT")):
                if any(data[(ph, s)][ekey] is None for s in sps.values()):
                    continue
                dE = dd(ekey)
                dH = dE + ddH
                dG = dH - TdS
                print(f"{ph:5s} {n:<2d} {method:16s} {dE:9.2f} {ddH:8.2f} {dH:9.2f} {TdS:9.2f} {dG:9.2f}")
                rows.append(dict(phase=ph, species=f"reaction{n}", method=method, dE=dE, ddH=ddH, dH=dH, TdS=TdS, dG=dG))

    out = os.path.join(ROOT, "thermo_results.csv")
    keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("phase", "species", "method"), k))
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    print(f"\nwritten {out}")
    print("Note: ORCA leaves imaginary modes out of the thermochemistry. Fix them (displace + re-opt) "
          "rather than trusting dG for species flagged above.")


if __name__ == "__main__":
    main()
