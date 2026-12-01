#!/usr/bin/env python3
"""Handedness of every tris(chelate) Zn centre, from the skew-line helicity of its chelate rings.

    python3 stereo_check.py cage.xyz               # per-Zn labels (+/-) and counts
    python3 stereo_check.py start.xyz other.xyz    # also: did any Zn invert? (same atom order required)
    python3 stereo_check.py start.xyz ensemble.xyz # multi-structure xyz (e.g. crest_conformers.xyz) is fine

'+' and '-' are the two hands; an enantiomer swaps all of them. Homochiral = all equal.
Exit code 1 if any structure differs from the first file.
"""
import sys
import numpy as np


def read_multi(fn):
    L = open(fn).read().split("\n"); i = 0; out = []
    while i < len(L) and L[i].strip():
        n = int(L[i]); rows = [l.split() for l in L[i + 2:i + 2 + n]]
        out.append(([r[0] for r in rows], np.array([[float(v) for v in r[1:4]] for r in rows])))
        i += n + 2
    return out


def chelates(s, X, z):
    D = np.linalg.norm(X - X[z], axis=1)
    Ns = [j for j in range(len(s)) if s[j] == "N" and D[j] < 2.6]
    heavy = np.array([e not in ("H", "Zn") for e in s])
    def nbrs(i):
        d = np.linalg.norm(X - X[i], axis=1)
        return set(np.where(heavy & (d < 1.7) & (d > 0.1))[0])
    pairs = []
    for a in range(len(Ns)):
        for b in range(a + 1, len(Ns)):
            i, j = Ns[a], Ns[b]
            if any(nbrs(c) & nbrs(j) for c in nbrs(i)) or nbrs(i) & nbrs(j):  # N-C-C-N bridge
                pairs.append((i, j))
    return Ns, pairs


def helicity(X, pairs):
    tot = 0.0
    for p in range(len(pairs)):
        for q in range(p + 1, len(pairs)):
            (a1, b1), (a2, b2) = pairs[p], pairs[q]
            u, v = X[b1] - X[a1], X[b2] - X[a2]
            d = (X[a2] + X[b2] - X[a1] - X[b1]) / 2
            tot += np.sign(np.dot(u, v) * np.dot(np.cross(u, v), d))
    return "+" if tot > 0 else "-"


def labels(s, X):
    out = []
    for z in [i for i, e in enumerate(s) if e == "Zn"]:
        Ns, pairs = chelates(s, X, z)
        out.append(helicity(X, pairs) if len(Ns) == 6 and len(pairs) == 3 else "?")
    return out


if __name__ == "__main__":
    ref = None; ok = True
    for fn in sys.argv[1:]:
        for k, (s, X) in enumerate(read_multi(fn)):
            lab = labels(s, X)
            tag = f"{fn}" + (f" #{k + 1}" if k else "")
            note = ""
            if ref is None:
                ref = lab
            elif lab != ref:
                note = "  ** CHANGED vs first **"; ok = False
            print(f"{''.join(lab)}  (+{lab.count('+')} -{lab.count('-')}{' ?' + str(lab.count('?')) if '?' in lab else ''})  {tag}{note}")
    sys.exit(0 if ok else 1)
