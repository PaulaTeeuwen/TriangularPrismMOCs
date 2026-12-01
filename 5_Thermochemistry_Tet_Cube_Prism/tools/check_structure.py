#!/usr/bin/env python3
"""Sanity-check a cage geometry, optionally against the structure it started from.

    python3 check_structure.py final.xyz                 # formula + Zn coordination
    python3 check_structure.py start.xyz final.xyz       # + bonds broken/formed, H migration

Exit code 0 = OK, 1 = problem found. Needs only numpy.
Catches the failure seen for TP2 (imine H migrating to an aryl C, Zn-N dissociation).
"""
import sys
from collections import Counter
import numpy as np

RCOV = {"H": 0.31, "C": 0.76, "N": 0.71, "Zn": 1.22}
EXPECTED = {  # Zn, C, H, N
    "Tet1": "C144 H108 N28 Zn4", "Tet2": "C168 H120 N24 Zn4", "Tet3": "C216 H144 N24 Zn4",
    "Cube": "C420 H276 N48 Zn8",
    "TP1": "C282 H192 N38 Zn6", "TP2": "C294 H198 N36 Zn6", "TP3": "C318 H210 N36 Zn6",
}


def read_xyz(fn):
    lines = open(fn).read().split("\n")
    n = int(lines[0])
    rows = [l.split() for l in lines[2:2 + n]]
    return [r[0] for r in rows], np.array([[float(v) for v in r[1:4]] for r in rows])


def analyse(s, X):
    D = np.linalg.norm(X[:, None] - X[None], axis=-1)
    heavy = [i for i, e in enumerate(s) if e != "H"]
    h_owner = {i: min(heavy, key=lambda j: D[i, j]) for i, e in enumerate(s) if e == "H"}
    zn = [i for i, e in enumerate(s) if e == "Zn"]
    zn_cn = {z: sum(1 for j in heavy if s[j] == "N" and D[z, j] < 2.6) for z in zn}
    bonds = set()
    for a, i in enumerate(heavy):
        for j in heavy[a + 1:]:
            if "Zn" not in (s[i], s[j]) and D[i, j] < 1.25 * (RCOV[s[i]] + RCOV[s[j]]):
                bonds.add((i, j))
    return h_owner, zn_cn, bonds


def formula(s):
    c = Counter(s)
    return " ".join(f"{e}{c[e]}" for e in sorted(c))


def main(args):
    ok = True
    s1, X1 = read_xyz(args[-1])
    f1 = formula(s1)
    match = [k for k, v in EXPECTED.items() if v == f1]
    print(f"  formula {f1}  ->  {', '.join(match) if match else 'UNKNOWN SPECIES'}")
    ok &= bool(match)
    h1, cn1, b1 = analyse(s1, X1)
    if any(v != 6 for v in cn1.values()):
        print(f"  PROBLEM: Zn coordination numbers {list(cn1.values())}")
        ok = False
    else:
        print(f"  all {len(cn1)} Zn six-coordinate")
    if len(args) == 2:
        s0, X0 = read_xyz(args[0])
        if s0 != s1:
            print("  PROBLEM: atom order/elements differ from start")
            return False
        h0, cn0, b0 = analyse(s0, X0)
        moved = {i: (h0[i], h1[i]) for i in h0 if h0[i] != h1[i]}
        cnt0, cnt1 = Counter(h0.values()), Counter(h1.values())
        changed = {k: (cnt0[k], cnt1[k]) for k in set(cnt0) | set(cnt1) if cnt0[k] != cnt1[k]}
        if changed:
            print(f"  PROBLEM: H count changed on atoms {changed} (H migration)")
            ok = False
        elif moved:
            print(f"  note: {len(moved)} H swapped labels between equivalent carbons (harmless)")
        if b0 != b1:
            print(f"  PROBLEM: {len(b0 - b1)} bonds broken, {len(b1 - b0)} formed")
            ok = False
        Y0, Y1 = X0 - X0.mean(0), X1 - X1.mean(0)
        U, _, Vt = np.linalg.svd(Y0.T @ Y1)
        R = U @ np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))]) @ Vt
        print(f"  RMSD start->final {np.sqrt(((Y0 @ R - Y1) ** 2).sum(1).mean()):.3f} A")
    print("  OK" if ok else "  ** FAILED **")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
