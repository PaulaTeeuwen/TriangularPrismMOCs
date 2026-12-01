# r2SCAN-3c geometry optimisations (not used for the reported results)

Earlier r2SCAN-3c optimisations (ORCA 6.1.0, TightSCF, no frequencies) that finished.
They are **not** used for the reaction energies in this folder, which are based on the GFN2-xTB ALPB(MeCN) structures (`../GFN2_ALPB_MeCN/`) with r2SCAN-3c SMD(MeCN) single points.
The optimisations of the Cube and TP3, and the SMD(MeCN) optimisations of all species except Tet1, did not finish and are not included.

| Phase | Species | E (Eh) | Grid |
|---|---|---|---|
| gas | Tet1 | −14199.024254 | DefGrid2 |
| gas | Tet2 | −14901.842844 | DefGrid2 |
| gas | Tet3 | −16745.357560 | DefGrid2 |
| gas | TP1 | −23612.016882 | DefGrid2 |
| gas | TP2 | −23963.413709 | DefGrid2 |
| SMD(MeCN) | Tet1 | −14200.865231 | DefGrid3 |

Each `X.xyz` is the final geometry (energy on the comment line), and `X.inp` is the ORCA input.
The start files named in the inputs are not included.
All structures keep the connectivity, the six-coordinate Zn and the Δ/Λ handedness of every Zn of the corresponding GFN2-xTB structure.
The gas-phase TP2 is identical to `4_Compare_Diastereomer_Energies/final_structures/observed_beta_r2SCAN3c_gas.xyz`.

The energies are not comparable with the r2SCAN-3c single points in `../../results/`: most of these runs used DefGrid2 instead of DefGrid3, and most are in the gas phase.
