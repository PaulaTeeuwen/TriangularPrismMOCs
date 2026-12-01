# 5. Thermochemistry of prism formation

Are the heteroleptic triangular prisms **1**–**3** thermodynamically favoured over the corresponding homoleptic cages? For each triamine (B, C, D) we calculated

**Tet*n* + Cube → 2 TP*n***  (*n* = 1, 2, 3)

where Tet*n* is the homoleptic [Zn<sub>4</sub>L<sub>4</sub>]<sup>8+</sup> tetrahedron of the triamine, Cube is the [Zn<sub>8</sub>L'<sub>6</sub>]<sup>16+</sup> pseudo cube **6** of tetramine A, and TP*n* is the Zn<sub>6</sub>L<sub>2</sub>L'<sub>3</sub> prism. The reaction is balanced in atoms and charge, but moves the charge of a +8 and a +16 cage onto two +12 cages.

| File name | Compound | Charge | Start structure |
|---|---|---|---|
| Tet1 | tetrahedron of triamine B | +8 | crystal structure |
| Tet2 | tetrahedron **5** (triamine C) | +8 | crystal structure |
| Tet3 | tetrahedron of triamine D | +8 | MOCCA model (no crystal structure) |
| Cube | pseudo cube **6** | +16 | crystal structure |
| TP1 | prism **1** (A + B) | +12 | crystal structure |
| TP2 | prism **2** (A + C) | +12 | optimised observed diastereomer from `4_Compare_Diastereomer_Energies` |
| TP3 | prism **3** (A + D) | +12 | crystal structure |

Counterions and solvent were removed from all crystal structures.

## Method
The protocol follows the SI of Kurz *et al.*, *J. Am. Chem. Soc.* 2024, 146, 30958.
1. **GFN2-xTB optimisation and numerical frequencies.** ORCA 6.1.0 (XTB2, TightOpt), ALPB(acetonitrile), singlet. No imaginary modes were found. Thermal corrections at 298.15 K use Grimme's quasi-RRHO treatment.
2. **r<sup>2</sup>SCAN-3c single point.** SMD(acetonitrile), TightSCF, DefGrid3, on the step-1 geometry.

The two steps are combined as follows:

- *G*<sub>i</sub> = *E*<sub>i</sub> + δ*G*<sub>RRHO,i</sub>, with δ*G*<sub>RRHO</sub> = ZPVE + [*H*(*T*) − *H*(0)] − *TS* (GFN2-xTB)
- Δ*X* = 2*X*<sub>TP*n*</sub> − *X*<sub>Tet*n*</sub> − *X*<sub>Cube</sub>
- Δ*H* = Δ*E* + Δ*H*(*T*) and Δ*G* = Δ*H* − *T*Δ*S*

No standard-state correction is needed, as two molecules give two.

Every optimised structure keeps the connectivity, the six-coordinate Zn and the Δ/Λ handedness of all Zn centres of its start structure. Tet1–3, TP1 and TP3 are homochiral. The Cube (6 Δ + 2 Λ) and TP2 (4 Δ + 2 Λ) have mixed handedness, as in their crystal structures.

Point groups from PRISMol v1.0.0 (P. C. P. Teeuwen, Zenodo, 2026, DOI: [10.5281/zenodo.23516276](https://doi.org/10.5281/zenodo.23516276)), for the structures in `structures/GFN2_ALPB_MeCN/`: outcome 2 (realized topology) and outcome 4 (pure geometry):

| Species | Zn configuration | Outcome 2 | Outcome 4 |
|---|---|---|---|
| Tet1, Tet2, Tet3 | 4 Δ or 4 Λ | *T* | Tet1 *C*<sub>1</sub>, Tet2 *T*, Tet3 *D*<sub>2</sub> |
| Cube | 6 Δ + 2 Λ | *D*<sub>3</sub> | *C*<sub>1</sub> |
| TP1, TP3 | 6 Δ | *D*<sub>3</sub> | *C*<sub>1</sub> |
| TP2 | 4 Δ + 2 Λ | *C*<sub>2</sub> | *C*<sub>1</sub> |

ORCA assigns *C*<sub>1</sub> to every species, so all rotational symmetry numbers are 1. With σ = 12 for Tet2 (*T*) and σ = 4 for Tet3 (*D*<sub>2</sub>), Δ*G* would be 6.2 and 3.4 kJ mol<sup>−1</sup> more negative for *n* = 2 and 3.

Gas-phase values were also computed but are not reported. Because the reaction redistributes charge, they are dominated by electrostatic repulsion that the solvent screens.

## Results (acetonitrile, 298.15 K, kJ mol<sup>−1</sup>)

| *n* | Level | Δ*E* | Δ*H*(*T*) | Δ*H* | *T*Δ*S* | Δ*G* |
|---|---|---|---|---|---|---|
| 1 | GFN2-xTB | −4.2 | −4.3 | −8.5 | 13.2 | −21.7 |
| 1 | r<sup>2</sup>SCAN-3c//GFN2-xTB | −52.4 | −4.3 | −56.7 | 13.2 | **−69.9** |
| 2 | GFN2-xTB | 5.9 | 0.1 | 6.0 | 11.2 | −5.2 |
| 2 | r<sup>2</sup>SCAN-3c//GFN2-xTB | −6.5 | 0.1 | −6.4 | 11.2 | **−17.6** |
| 3 | GFN2-xTB | 28.0 | −1.4 | 26.7 | 4.0 | 22.7 |
| 3 | r<sup>2</sup>SCAN-3c//GFN2-xTB | −63.1 | −1.4 | −64.4 | 4.0 | **−68.4** |

All three prisms are favoured at the r<sup>2</sup>SCAN-3c level, and the reactions are driven by enthalpy. The weaker value for *n* = 2 coincides with TP2 being the only prism with mixed Zn handedness. GFN2-xTB alone even gets the sign wrong for *n* = 3.

## Contents

| Path | Contents |
|---|---|
| `structures/start/` | start geometries of step 1 (xyz) |
| `structures/GFN2_ALPB_MeCN/` | **final structures**: optimised GFN2-xTB ALPB(MeCN) geometries (no imaginary modes), used for the frequencies and the r<sup>2</sup>SCAN-3c single points. The comment line gives the compound and energy |
| `structures/r2SCAN3c_opt_not_used/` | r<sup>2</sup>SCAN-3c optimisations that finished (5 gas phase, Tet1 also in SMD(MeCN)), not used for the results; see its README |
| `inputs/` | ORCA inputs for both steps (charge line shown for a prism) |
| `results/species_MeCN_Eh.csv` | per-species *E*(GFN2-xTB), *H*(*T*), *TS*, δ*G*<sub>RRHO</sub> and *E*(r<sup>2</sup>SCAN-3c), in E<sub>h</sub> |
| `results/reaction_MeCN_kJmol.csv` | the table above |
| `results/orca_summaries/` | excerpts of each ORCA output: imaginary modes, thermochemistry block and single-point energy |
| `tools/check_structure.py` | checks formula, six-coordinate Zn, broken or formed bonds and H migration against the start structure |
| `tools/stereo_check.py` | Δ/Λ handedness of every Zn centre; checks it is unchanged |
| `tools/thermo_table.py` | collects the ORCA outputs of a `{gas,MeCN}/{species}/{1_GFN2_optfreq,2_r2SCAN3c_SP}` job tree and builds the tables (kcal mol<sup>−1</sup>) |

The full ORCA outputs, Hessians and wavefunction files (about 4 GB) are not included.
