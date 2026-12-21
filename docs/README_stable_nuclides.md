# Stable Nuclides in Nuclide Valley

## Scope and classification

This document lists the **243 nuclides** explicitly classified as stable in the ENSDF dataset used by Nuclide Valley. They belong to **80 chemical elements**. The list is ordered by atomic number (Z), with mass numbers (A) in ascending order for each element.

- **Primary data:** NNDC Evaluated Nuclear Structure Data File (ENSDF), project archive `ensdf_261207.zip`, extracted into `ensdf_nuclides.csv`.
- **Cross-check:** IAEA LiveChart, project snapshot `livechart.csv`.
- **Selection criterion:** the ground-state record has `Half_life_status = stable` in the extracted ENSDF dataset. Stability is a source classification, not a claim that all possible decay modes have been excluded.
- **Visualization:** all and only these 243 nuclides have red plateaus and white labels in `nuclides_25.blend`.

The LiveChart snapshot lists 244 stable nuclides, including germanium-76 (76Ge). The more recent ENSDF evaluation (January 2024, compared with the December 1994 cutoff in LiveChart) assigns 76Ge a half-life of 1.926 × 10²¹ years. It is therefore excluded from this stable list, following the project rule of using the more recent source.

The zero-height cutoff (4.35 × 10¹⁷ s, the adopted age of the universe) is a separate geometric criterion. Nuclides with a numerical half-life or a lower bound at or above that cutoff may have zero height without being classified as stable. They are not colored red unless their source record explicitly indicates stability.

## Stable nuclides by element

| Atomic number (Z) | Element | Symbol | Stable mass numbers (A) | Count |
| ---: | --- | :---: | --- | ---: |
| 1 | Hydrogen | H | 1, 2 | 2 |
| 2 | Helium | He | 3, 4 | 2 |
| 3 | Lithium | Li | 6, 7 | 2 |
| 4 | Beryllium | Be | 9 | 1 |
| 5 | Boron | B | 10, 11 | 2 |
| 6 | Carbon | C | 12, 13 | 2 |
| 7 | Nitrogen | N | 14, 15 | 2 |
| 8 | Oxygen | O | 16, 17, 18 | 3 |
| 9 | Fluorine | F | 19 | 1 |
| 10 | Neon | Ne | 20, 21, 22 | 3 |
| 11 | Sodium | Na | 23 | 1 |
| 12 | Magnesium | Mg | 24, 25, 26 | 3 |
| 13 | Aluminium | Al | 27 | 1 |
| 14 | Silicon | Si | 28, 29, 30 | 3 |
| 15 | Phosphorus | P | 31 | 1 |
| 16 | Sulfur | S | 32, 33, 34, 36 | 4 |
| 17 | Chlorine | Cl | 35, 37 | 2 |
| 18 | Argon | Ar | 36, 38, 40 | 3 |
| 19 | Potassium | K | 39, 41 | 2 |
| 20 | Calcium | Ca | 40, 42, 43, 44, 46 | 5 |
| 21 | Scandium | Sc | 45 | 1 |
| 22 | Titanium | Ti | 46, 47, 48, 49, 50 | 5 |
| 23 | Vanadium | V | 51 | 1 |
| 24 | Chromium | Cr | 52, 53, 54 | 3 |
| 25 | Manganese | Mn | 55 | 1 |
| 26 | Iron | Fe | 54, 56, 57, 58 | 4 |
| 27 | Cobalt | Co | 59 | 1 |
| 28 | Nickel | Ni | 58, 60, 61, 62, 64 | 5 |
| 29 | Copper | Cu | 63, 65 | 2 |
| 30 | Zinc | Zn | 64, 66, 67, 68 | 4 |
| 31 | Gallium | Ga | 69, 71 | 2 |
| 32 | Germanium | Ge | 70, 72, 73, 74 | 4 |
| 33 | Arsenic | As | 75 | 1 |
| 34 | Selenium | Se | 74, 76, 77, 78, 80 | 5 |
| 35 | Bromine | Br | 79, 81 | 2 |
| 36 | Krypton | Kr | 78, 80, 82, 83, 84, 86 | 6 |
| 37 | Rubidium | Rb | 85 | 1 |
| 38 | Strontium | Sr | 84, 86, 87, 88 | 4 |
| 39 | Yttrium | Y | 89 | 1 |
| 40 | Zirconium | Zr | 90, 91, 92, 94 | 4 |
| 41 | Niobium | Nb | 93 | 1 |
| 42 | Molybdenum | Mo | 92, 94, 95, 96, 97, 98 | 6 |
| 44 | Ruthenium | Ru | 96, 98, 99, 100, 101, 102, 104 | 7 |
| 45 | Rhodium | Rh | 103 | 1 |
| 46 | Palladium | Pd | 102, 104, 105, 106, 108, 110 | 6 |
| 47 | Silver | Ag | 107, 109 | 2 |
| 48 | Cadmium | Cd | 106, 108, 110, 111, 112, 114 | 6 |
| 49 | Indium | In | 113 | 1 |
| 50 | Tin | Sn | 112, 114, 115, 116, 117, 118, 119, 120, 122, 124 | 10 |
| 51 | Antimony | Sb | 121, 123 | 2 |
| 52 | Tellurium | Te | 120, 122, 124, 125, 126 | 5 |
| 53 | Iodine | I | 127 | 1 |
| 54 | Xenon | Xe | 126, 128, 129, 130, 131, 132 | 6 |
| 55 | Caesium | Cs | 133 | 1 |
| 56 | Barium | Ba | 130, 134, 135, 136, 137, 138 | 6 |
| 57 | Lanthanum | La | 139 | 1 |
| 58 | Cerium | Ce | 136, 140 | 2 |
| 59 | Praseodymium | Pr | 141 | 1 |
| 60 | Neodymium | Nd | 142, 143, 145, 146, 148 | 5 |
| 62 | Samarium | Sm | 144, 149, 150, 152, 154 | 5 |
| 63 | Europium | Eu | 153 | 1 |
| 64 | Gadolinium | Gd | 154, 155, 156, 157, 158, 160 | 6 |
| 65 | Terbium | Tb | 159 | 1 |
| 66 | Dysprosium | Dy | 156, 158, 160, 161, 162, 163, 164 | 7 |
| 67 | Holmium | Ho | 165 | 1 |
| 68 | Erbium | Er | 162, 164, 166, 167, 168, 170 | 6 |
| 69 | Thulium | Tm | 169 | 1 |
| 70 | Ytterbium | Yb | 168, 170, 171, 172, 173, 174, 176 | 7 |
| 71 | Lutetium | Lu | 175 | 1 |
| 72 | Hafnium | Hf | 176, 177, 178, 179, 180 | 5 |
| 73 | Tantalum | Ta | 181 | 1 |
| 74 | Tungsten | W | 182, 184, 186 | 3 |
| 75 | Rhenium | Re | 185 | 1 |
| 76 | Osmium | Os | 187, 188, 189, 190, 192 | 5 |
| 77 | Iridium | Ir | 191, 193 | 2 |
| 78 | Platinum | Pt | 192, 194, 195, 196, 198 | 5 |
| 79 | Gold | Au | 197 | 1 |
| 80 | Mercury | Hg | 196, 198, 199, 200, 201, 202, 204 | 7 |
| 81 | Thallium | Tl | 203, 205 | 2 |
| 82 | Lead | Pb | 206, 207, 208 | 3 |
| | **Total** | | | **243** |

Technetium (Z = 43), promethium (Z = 61), and elements with Z > 82 have no nuclides classified as stable in this dataset.

## Age-of-the-universe cutoff and zero-height nuclides

The project adopts a fixed reference duration of **4.35 × 10¹⁷ seconds**, approximately **13.8 billion years**, as a geometric cutoff based on the age of the universe. It is not a criterion for nuclear stability. A nuclide whose numerical half-life or reported lower bound reaches or exceeds this duration is placed at height zero, even if its ENSDF record does not classify it as stable.

The verified Blender version contains 282 zero-height plateaus:

| Classification in project data | Number | Height | Plateau color | Label color |
| --- | ---: | ---: | --- | --- |
| Explicitly stable | 243 | 0 m | Red | White |
| Not explicitly stable; half-life or lower bound at or above the cutoff | 39 | 0 m | Neutral | Dark |
| **Total** | **282** | **0 m** | | |

Of the 39 non-red nuclides, 26 have numerical half-life entries without an explicit lower-bound operator; 13 have reported lower limits (8 strict and 5 inclusive). A lower limit does not establish that a decay has been observed. Neither the cutoff nor a lower-limit entry is equivalent to an explicit STABLE classification. The source records, including their inequality operators, are retained.

### Complete list of non-red zero-height nuclides

The table is sorted by mass number and then atomic number. Half-life entries and converted seconds are taken from the project ENSDF CSV. The notation `e` denotes a power of ten (for example, `1e19` = 10¹⁹). The operators `>` and `>=` indicate the original lower-bound qualifiers.

| Nuclide | A | Z | Half-life or lower bound (years) | Half-life or lower bound (s) |
| --- | ---: | ---: | ---: | ---: |
| 48Ca | 48 | 20 | 2.9E19 | 9.15170400e+26 |
| 50V | 50 | 23 | 2.65E+17 | 8.362764000e+24 |
| 50Cr | 50 | 24 | > 1.3E+18 | > 4.10248800e+25 |
| 70Zn | 70 | 30 | >= 3.8E18 | >= 1.199188800e+26 |
| 76Ge | 76 | 32 | 1.926E21 | 6.0779937600e+28 |
| 82Se | 82 | 34 | 9.6E+19 | 3.029529600e+27 |
| 87Rb | 87 | 37 | 4.97E+10 | 1.5684127200e+18 |
| 96Zr | 96 | 40 | 2.0E+19 | 6.31152000e+26 |
| 100Mo | 100 | 42 | 7.01E+18 | 2.2121877600e+26 |
| 113Cd | 113 | 48 | 8.04E15 | 2.5372310400e+23 |
| 115In | 115 | 49 | 4.41E+14 | 1.3916901600e+22 |
| 116Cd | 116 | 48 | 3.3E+19 | 1.041400800e+27 |
| 123Te | 123 | 52 | > 9.2E+16 | > 2.903299200e+24 |
| 124Xe | 124 | 54 | >= 1.6E+14 | >= 5.04921600e+21 |
| 128Te | 128 | 52 | 7.7E+24 | 2.429935200e+32 |
| 130Te | 130 | 52 | > 0.79E+21 | > 2.493050400e+28 |
| 132Ba | 132 | 56 | > 3.0E+21 | > 9.46728000e+28 |
| 134Xe | 134 | 54 | > 5.8E+22 | > 1.830340800e+30 |
| 136Xe | 136 | 54 | 2.165E21 | 6.8322204000e+28 |
| 138La | 138 | 57 | 1.03E+11 | 3.250432800e+18 |
| 138Ce | 138 | 58 | > 4.4E+16 | > 1.388534400e+24 |
| 142Ce | 142 | 58 | > 5E+16 | > 1.57788000e+24 |
| 144Nd | 144 | 60 | 2.29E+15 | 7.226690400e+22 |
| 147Sm | 147 | 62 | 1.073E11 | 3.3861304800e+18 |
| 148Sm | 148 | 62 | 6.5E15 | 2.051244000e+23 |
| 150Nd | 150 | 60 | 0.91E19 | 2.871741600e+26 |
| 151Eu | 151 | 63 | >= 1.7E+18 | >= 5.36479200e+25 |
| 152Gd | 152 | 64 | 1.08E14 | 3.408220800e+21 |
| 174Hf | 174 | 72 | 2.0E+15 | 6.31152000e+22 |
| 176Lu | 176 | 71 | 3.76E+10 | 1.1865657600e+18 |
| 180W | 180 | 74 | 1.8E18 | 5.68036800e+25 |
| 183W | 183 | 74 | >= 6.7E+20 | >= 2.114359200e+28 |
| 184Os | 184 | 76 | > 5.6E13 | > 1.767225600e+21 |
| 186Os | 186 | 76 | 2.0E+15 | 6.31152000e+22 |
| 187Re | 187 | 75 | 4.33E+10 | 1.3664440800e+18 |
| 190Pt | 190 | 78 | 4.97E11 | 1.5684127200e+19 |
| 204Pb | 204 | 82 | >= 1.4E+17 | >= 4.41806400e+24 |
| 209Bi | 209 | 83 | 2.01E19 | 6.343077600e+26 |
| 232Th | 232 | 90 | 1.40E10 | 4.418064000e+17 |

Thorium-232 (232Th), with a recorded half-life of 1.40 × 10¹⁰ years (4.418064 × 10¹⁷ s), is the closest of these 39 entries to the adopted cutoff.

## Sources

- [NNDC NuDat 3 / ENSDF](https://www.nndc.bnl.gov/nudat3/)
- [IAEA LiveChart of Nuclides](https://www-nds.iaea.org/relnsd/vcharthtml/VChartHTML.html)
- [IAEA LiveChart ground-state data endpoint](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all)

The project snapshots, rather than a new live query, were used for this validation.
