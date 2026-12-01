We compared the energies of three diastereomers of cage **2**: the diastereomer observed in the crystal structure (β) and two predicted homochiral diastereomers, all-landscape (δ) and all-portrait (α).
Each structure was optimised with GFN2-xTB with ALPB(acetonitrile) and then with r2SCAN-3c in the gas phase (ORCA 6.1.0).
The all-portrait diastereomer was difficult to optimise at the GFN2-xTB level and needed constrained optimisations first.

Relative energies (kJ/mol), relative to the converged structure of the observed diastereomer:

| Diastereomer | GFN2-xTB (MeCN) | r2SCAN-3c (gas) |
|---|---|---|
| Observed (β) | 0.0 | 0.0 |
| All-landscape (δ) | 91.7 | 157.1 |
| All-portrait (α) | 88.2 | 41.5 |

Folders: `Xtal_*` = observed diastereomer, `alllandscape_*`, `allportrait_*`; `*_GFN2_ORCA` = GFN2-xTB step, `*_r2SCAN3c_ORCA` = r2SCAN-3c step.
The r2SCAN-3c files of the all-portrait diastereomer are not included in this folder.
