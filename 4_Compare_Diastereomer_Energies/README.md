We compared the energies of three diastereomers of cage **2**: the diastereomer observed in the crystal structure (β) and two predicted homochiral diastereomers, all-landscape (δ) and all-portrait (α).
Each structure was optimised with GFN2-xTB with ALPB(acetonitrile) and then with r2SCAN-3c in the gas phase (ORCA 6.1.0, charge +12, singlet).
The all-portrait diastereomer was difficult to optimise at the GFN2-xTB level and needed constrained optimisations first. Its r2SCAN-3c structure was then re-optimised with GFN2-xTB ALPB(acetonitrile), which gave a minimum 28 kJ/mol lower than the first GFN2-xTB optimisation. This lower minimum is the one reported below.
Numerical frequencies (GFN2-xTB, ALPB(acetonitrile)) of all three GFN2-xTB structures show no imaginary modes. For the all-portrait diastereomer this was checked in a separate run (OPT + NUMFREQ) that changed the geometry by at most 0.003 Å and the energy by 0.004 kJ/mol. Its structure is the one in `final_structures/`.

Relative energies (kJ/mol), relative to the converged structure of the observed diastereomer:

| Diastereomer | Point group | GFN2-xTB (MeCN) | r2SCAN-3c (gas) |
|---|---|---|---|
| Observed (β) | *C*<sub>2</sub> | 0.0 | 0.0 |
| All-landscape (δ) | *D*<sub>3</sub> | 91.7 | 157.1 |
| All-portrait (α) | *D*<sub>3</sub> | 88.2 | 41.5 |

The point groups were determined with PRISMol v1.0 (P. C. P. Teeuwen, Zenodo, 2026, DOI: [10.5281/zenodo.23516276](https://doi.org/10.5281/zenodo.23516276)) (outcome 2, realized topology) for the start structures (crystal structure and MM3 models) and the GFN2-xTB and r2SCAN-3c structures, which all give the same point group. The crystal structure and the r2SCAN-3c structures need `--bond-scale 1.25`, as their Zn–N bonds reach 2.32–2.34 Å.

## Final structures
`final_structures/` contains the converged geometries these energies come from (total energy in E<sub>h</sub> on the comment line of each file) and the start structures.

| Diastereomer | Start | GFN2-xTB (MeCN) | E (E<sub>h</sub>) | r2SCAN-3c (gas) | E (E<sub>h</sub>) |
|---|---|---|---|---|---|
| Observed (β) | `start_observed_beta_crystal.xyz` | `observed_beta_GFN2_MeCN.xyz` | −836.054909 | `observed_beta_r2SCAN3c_gas.xyz` | −23963.413709 |
| All-landscape (δ) | `start_alllandscape_delta.xyz` | `alllandscape_delta_GFN2_MeCN.xyz` | −836.019999 | `alllandscape_delta_r2SCAN3c_gas.xyz` | −23963.353866 |
| All-portrait (α) | `start_allportrait_alpha.xyz` | `allportrait_alpha_GFN2_MeCN.xyz` | −836.021334 | `allportrait_alpha_r2SCAN3c_gas.xyz` | −23963.397904 |

All final structures have the same connectivity as their start structure, six-coordinate Zn and unchanged Δ/Λ handedness at every Zn (observed: 4 + 2, mixed; all-landscape and all-portrait: homochiral).
This can be checked with `../5_Thermochemistry_Tet_Cube_Prism/tools/check_structure.py` and `stereo_check.py`.

The first all-portrait GFN2-xTB minimum (the start of the r2SCAN-3c optimisation) lies 116.5 kJ/mol above the observed diastereomer and is not used in the table.

## Other folders
The `Xtal_*`, `alllandscape_*` and `allportrait_*` folders contain the ORCA inputs, job scripts, trajectories and intermediate geometries of the individual runs (`*_GFN2_ORCA` = GFN2-xTB step, `*_r2SCAN3c_ORCA` = r2SCAN-3c step).
Some of these are intermediate or unconverged geometries. For example, `allportrait_GFN2_ORCA/ORCA.xyz` is not the final all-portrait structure. Use `final_structures/` for the results.
