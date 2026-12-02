
# Naphthylene-Triangular-Prisms
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24731194.svg)](https://doi.org/10.5281/zenodo.24731194)

This repository contains the scripts and xyz-files relevant for the study of a series of triangular prismatic metal-organic cages (MOCs) from the subcomponent self-assembly of a geometrically flexible quadrilateral tetramine and increasingly large triamine building blocks.

**Reference:** H. Xu, P. C. P. Teeuwen, T. K. Ronson and J. R. Nitschke, *Heteroleptic Triangular Prisms from a Quadrilateral Subcomponent with Continuously Variable Geometry*, ChemRxiv, 2026 (under revision at *J. Am. Chem. Soc.*). DOI: [10.26434/chemrxiv.15006504/v2](https://doi.org/10.26434/chemrxiv.15006504/v2)

**Archived version of this repository:** Zenodo, DOI: [10.5281/zenodo.24731194](https://doi.org/10.5281/zenodo.24731194)

Watch this video to see how the flexible quadrilateral geometry of the tetramine subcomponent works:

[![Watch the video](https://img.youtube.com/vi/Om998bbISRY/0.jpg)](https://www.youtube.com/watch?v=Om998bbISRY)

## Research Overview
This project investigates the adaptive self-assembly of heteroleptic triangular prismatic cages using a conformationally flexible tetramine subcomponent (**A**) with rotary naphthyl arms. By pairing this adaptive tetramine with three triamines of increasing size (**B**, **C**, **D**), we successfully assembled three distinct triangular prismatic Zn<sub>6</sub>L<sub>3</sub>L'<sub>2</sub> cages with different cavity dimensions and guest-binding properties. The conformational flexibility of the tetramine enables it to adjust its quadrilateral geometry to match triamines of varying sizes, overcoming traditional size-matching constraints in heteroleptic self-assembly.

## Software Used
- [Python](https://www.python.org/) 3.12.8
- [RDKit](https://www.rdkit.org/) for molecular structure generation and manipulation
- [ORCA](https://www.faccts.de/orca/) v6.1.0 for DFT (PBE-D3, r<sup>2</sup>SCAN-3c) and GFN2-xTB calculations (through its XTB interface, with ALPB and SMD implicit solvation)
- [NumPy](https://numpy.org/) and [SciPy](https://scipy.org/) for numerical computations
- [Pandas](https://pandas.pydata.org/) for data handling
- [Matplotlib](https://matplotlib.org/) and [seaborn](https://seaborn.pydata.org/) for visualisation
- [ASE (Atomic Simulation Environment)](https://wiki.fysik.dtu.dk/ase/) for trajectory analysis
- [PRISMol](https://github.com/PaulaTeeuwen/PRISMol) v1.0.0 for point groups and Zn Δ/Λ configurations (DOI: [10.5281/zenodo.23516276](https://doi.org/10.5281/zenodo.23516276))

For installing these tools, refer to their respective documentation or package managers suitable for your system.

## Repository Structure
- `1_Create_Conformers_2DA/`: *C*<sub>2</sub>-symmetric conformer enumeration of tetramine **A** (two dihedral angles) and N–N distance plots
- `2_Calculate_DFT_SPE/`: PBE-D3/def2-TZVP single-point energies of these conformers (ORCA inputs and outputs, combined results and plots)
- `3_Create_Conformers_4DA/`: enumeration without symmetry constraints (four dihedral angles) and violin/scatter plots. `distances_5.csv` (1.9 GB) is too large for GitHub; the script that creates it is included.
- `4_Compare_Diastereomer_Energies/`: GFN2-xTB and r<sup>2</sup>SCAN-3c energies of the observed and predicted diastereomers of cage **2**
- `5_Thermochemistry_Tet_Cube_Prism/`: thermochemistry of the formation of prisms **1**–**3** from the homoleptic tetrahedra and pseudo cube (GFN2-xTB and r<sup>2</sup>SCAN-3c in acetonitrile); see its README

## Cages
The three triangular prismatic cages (**1**-**3**) were synthesised via subcomponent self-assembly:
- Cage **1**: Assembled from tetramine **A** + triamine **B** (smallest)
- Cage **2**: Assembled from tetramine **A** + triamine **C** (intermediate)
- Cage **3**: Assembled from tetramine **A** + triamine **D** (largest)

## Conformational Analysis

### 1. *C*<sub>2</sub>-Symmetric Conformer Enumeration
Based on previous knowledge that heteroleptic triangular prisms feature *C*<sub>2</sub>-symmetric ligands, an initial conformer search was performed with *C*<sub>2</sub> symmetry constraints.

**Method:**
- Dihedral angles DA1 and DA4, DA2 and DA3 constrained as identical pairs
- Each dihedral angle varied from -90° to 260° in 10° increments
- Total conformers: 36<sup>2</sup> = 1,296

**Computational Details:**
```
Input: SMILES string of tetramine A
Method: ETKDG (RDKit) for 3D structure generation
DFT level: PBE-D3/def2-TZVP with TightSCF convergence
Energy threshold: 100 kcal/mol above minimum
Conformers analysed: 811 (after filtering)
```

**Results:**
- Identified lowest energy conformer (#556: DA1 = DA2 = DA3 = DA4 = 60°)
- 811 conformers within 100 kcal mol<sup>-1</sup> of minimum energy
- Results visualised in scatter plots showing energy-geometry correlation

### 2. Non-*C*<sub>2</sub> Conformer Enumeration
Following discovery of non-*C*<sub>2</sub> conformations in cage **2**'s crystal structure, expanded conformational analysis was performed without symmetry constraints.

**Method:**
- All four dihedral angles (DA1-DA4) varied independently
- Each dihedral angle varied from 0° to 355° in 5° increments
- Total conformers: 72<sup>4</sup> = 26,873,856

**Computational Details:**
```
Method: Systematic dihedral angle enumeration
Increment: 5° per dihedral angle
N-N distance calculation: Direct from Cartesian coordinates
Output: distances_5.csv (2 GB file)
```

**Geometric Parameters:**
For each conformer, four N-N distances define the quadrilateral geometry:
- Distance **A**: N<sub>1</sub>-N<sub>2</sub> (long edge)
- Distance **B**: N<sub>2</sub>-N<sub>3</sub> (short edge)
- Distance **C**: N<sub>3</sub>-N<sub>4</sub> (long edge)
- Distance **D**: N<sub>4</sub>-N<sub>1</sub> (short edge)
- Average long edge: *l* = (**A** + **C**)/2
- Average short edge: *s* = (**B** + **D**)/2

**Results:**
- Visualised as violin plots showing N-N distance distributions
- Scatter plots showing *s* vs *l* reveal conformational landscape
- Identified wide range of accessible geometries (9.3-16.2 Å)

### 3. Conformer Analysis with Single-Crystal X-Ray Diffraction (SCXRD) structures
Analysis of tetramine **A** geometries observed in crystal structures of cages **1**-**3**:

**Cage 1:**
- All three tetramine units in portrait orientation
- Mean geometry: (10.62 ± 0.27) × (15.33 ± 0.13) Å
- More equilateral than default conformation
- Homochiral metal vertices (all Δ or all Λ), point group *D*<sub>3</sub>

**Cage 2:**
- Mixed orientations: two portrait, one landscape
- Heterochiral metal vertices (2:1 or 1:2 ratio of Λ:Δ), point group *C*<sub>2</sub>
- Landscape-oriented quadrilateral ligands: (15.92 ± 0.10) × (9.53 ± 0.13) Å
- Portrait-oriented quadrilateral ligands: (14.56 ± 0.22) × (12.12 ± 0.11, 10.43 ± 0.18) Å
- Most distorted prismatic geometry

**Cage 3:**
- All three tetramine units in landscape orientation
- Mean geometry: (15.92 ± 0.22) × (9.70 ± 0.50) Å
- Close to default conformation
- Homochiral metal vertices (all Δ or all Λ), point group *D*<sub>3</sub> for each of the three independent cages

The point groups were determined from the crystal structures (counterions and solvent removed) with PRISMol (outcome 2, realized topology). Cage **2** needs `--bond-scale 1.25`, as one of its Zn–N bonds is 2.32 Å. The optimised structures (folders 4 and 5) have the same point groups.

## Diastereomers of Cage 2
To understand why cage **2** crystallises as the observed diastereomer (two portrait and one landscape tetramines, heterochiral metal vertices), its energy was compared with two predicted homochiral diastereomers built from *C*<sub>2</sub>-symmetric tetramines (all-landscape and all-portrait). The structures were optimised with GFN2-xTB with ALPB(MeCN) and then with r<sup>2</sup>SCAN-3c in the gas phase (ORCA 6.1.0). Relative energies in kJ mol<sup>−1</sup>:

| Diastereomer | GFN2-xTB (MeCN) | r<sup>2</sup>SCAN-3c (gas) |
|---|---|---|
| Observed (β) | 0.0 | 0.0 |
| All-landscape (δ) | 91.7 | 157.1 |
| All-portrait (α) | 88.2 | 41.5 |

The observed diastereomer is the lowest in energy at both levels. Inputs and structures are in `4_Compare_Diastereomer_Energies/`.

## Thermochemistry of Prism Formation
The reactions Tet*n* + pseudo cube → 2 prisms (*n* = 1–3) are exergonic in acetonitrile at the r<sup>2</sup>SCAN-3c//GFN2-xTB level (Δ*G* = −69.9, −17.6 and −68.4 kJ mol<sup>−1</sup> for prisms **1**, **2** and **3**). Details, structures and data are in `5_Thermochemistry_Tet_Cube_Prism/`.
