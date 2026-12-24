# Nuclide Chart Coordinates

## Purpose

Nuclide Valley uses a three-dimensional topographic representation of nuclear stability based on nuclide half-lives. Its horizontal coordinate system differs from that of the conventional chart of nuclides. This document compares three planar coordinate conventions: the conventional Segrè chart, the representation used by Atkins and Jones, and the representation adopted by Nuclide Valley. It explains their mathematical relationships and the consequences for interpreting and constructing the valley.

## Coordinate Systems

A nuclide is identified by its proton number (`Z`) and neutron number (`N`). Its mass number (`A`) is the total number of nucleons:

```text
A = Z + N
```

The conventional chart arranges nuclides by neutron number and proton number. Atkins and Jones use proton number and mass number in their diagram of the uranium-238 decay series. Nuclide Valley uses the same two nuclear quantities as Atkins and Jones, but interchanges the axes.

| Coordinate | Conventional Segrè chart (N, Z) | Atkins & Jones (Z, A) | Nuclide Valley (A, Z) |
| --- | --- | --- | --- |
| Horizontal X | Neutron number (N) | Proton number (Z) | Mass number (A) |
| Horizontal Y | Proton number (Z) | Mass number (A) | Proton number (Z) |
| Vertical height | Not part of the basic chart | Not part of the diagram | Transformed nuclear half-life (H) |

In Blender, the vertical spatial Z-coordinate represents `H`, not the atomic number `Z`. The latter is stored along the spatial Y-axis.

The height in Nuclide Valley is a monotonically decreasing, normalized logarithmic transformation of half-life. Stable nuclides and half-lives at or above the project's upper time cutoff are represented at zero height. Shorter half-lives correspond to greater heights. The details of the height transformation and geometry-only substitutions are specified in the [main project README](../README.md).

## Mathematical Relationship

The conversion from the conventional chart to Nuclide Valley is a horizontal shear:

```text
(N, Z) -> (N + Z, Z) = (A, Z)
(A, Z) -> (A - Z, Z) = (N, Z)
```

This transformation is invertible and preserves the identity and nuclear composition of every nuclide. For equal unit spacing along both horizontal axes, it also preserves planar area. It does not, however, preserve Euclidean distances, angles, or the edge and corner adjacency of square grid cells when each chart is independently represented as a square lattice.

The conversion between the Atkins & Jones representation and Nuclide Valley is a transposition (an interchange of the two axes):

```text
(Z, A) -> (A, Z)
(A, Z) -> (Z, A)
(N, Z) -> (Z, N + Z) = (Z, A)
```

At equal unit scales, the transposition is a reflection across the line Y = X. Unlike the shear, it preserves Euclidean distances, angles and edge/corner adjacency. It changes the orientation of nuclear relationships without changing their geometry up to reflection. Published diagrams may use different axis scales, so the apparent angle on a printed page need not equal the angle in a unit-spaced grid.

Accordingly, the choice of coordinates affects the geometry of the reconstructed topographic surface, but does not change the underlying nuclear data or the height assigned to any individual nuclide.

## Nuclear Relationships

The direction of a relationship between nuclides depends on the coordinate system. The following table assumes that both axes increase to the right and upward, respectively, with equal unit spacing.

| Relationship | Invariant | Conventional (N, Z) | Atkins & Jones (Z, A) | Nuclide Valley (A, Z) |
| --- | --- | --- | --- | --- |
| Isotopes | Z | Horizontal | Vertical | Horizontal |
| Isotones | N | Vertical | Ascending diagonal (slope +1) | Ascending diagonal (slope +1) |
| Isobars | A | Descending diagonal (slope -1) | Horizontal | Vertical |
| Isodiaphers | N - Z = A - 2Z | Ascending diagonal (slope +1) | Ascending line (slope +2) | Ascending line (slope +1/2) |

The families are defined by their nuclear properties, not by geometric proximity. Members of any of these families need not occupy immediately adjacent cells.

### Example: carbon-14 and its surroundings

The three conventions arrange a local neighborhood of carbon-14 differently:

```text
Conventional chart (N, Z)       Nuclide Valley (A, Z)

       N = 7   8   9                  A = 13  14  15
Z = 7    14N  15N  16N         Z = 7     13N  14N  15N
Z = 6    13C  14C  15C         Z = 6     13C  14C  15C
Z = 5    12B  13B  14B         Z = 5     13B  14B  15B

Atkins & Jones (Z, A)

       Z = 5   6   7
A = 15   15B  15C  15N
A = 14   14B  14C  14N
A = 13   13B  13C  13N
```

The Atkins & Jones and Nuclide Valley grids contain the same nine nuclides; one is the transpose of the other. The conventional square neighborhood samples a different set of nuclides because the conversion is a shear.

Carbon-14 and nitrogen-14 are isobars. They occupy corner-adjacent positions in the conventional chart, horizontally edge-adjacent positions in Atkins and Jones, and vertically edge-adjacent positions in Nuclide Valley. Carbon-14 and nitrogen-15 are isotones: they are vertically edge-adjacent in the conventional chart and diagonally corner-adjacent in both mass-number-based representations.

## Radioactive Decay Directions

Changes in nuclear composition also produce different spatial displacements in the three coordinate systems.

| Decay mode | Conventional: (Delta N, Delta Z) | Atkins & Jones: (Delta Z, Delta A) | Nuclide Valley: (Delta A, Delta Z) |
| --- | --- | --- | --- |
| Beta minus | (-1, +1) | (+1, 0) | (0, +1) |
| Beta plus / electron capture | (+1, -1) | (-1, 0) | (0, -1) |
| Alpha | (-2, -2) | (-2, -4) | (-4, -2) |
| Neutron emission | (-1, 0) | (0, -1) | (-1, 0) |
| Proton emission | (0, -1) | (-1, -1) | (-1, -1) |

These are composition changes for the indicated individual transitions, not complete decay chains. In particular, beta decay and electron capture follow horizontal paths at constant A in the Atkins & Jones representation and vertical paths at constant A in Nuclide Valley, making isobaric decay sequences easier to follow.

## Geometric Adjacency and Mesh Construction

In Nuclide Valley, a grid cell is identified by the integer pair `(A, Z)`. For square cells with unit spacing:

- **Edge-adjacent nuclides:** their cells share an edge. One coordinate changes by one unit, and the other remains constant.
- **Corner-adjacent nuclides:** their cells share a corner only. Both coordinates change by one unit.
- **Immediate grid neighbors:** the union of edge-adjacent and corner-adjacent nuclides, giving up to eight neighbors for an occupied cell.

These definitions concern the horizontal footprints of the cells, regardless of their respective heights. A neighboring grid position is not necessarily occupied by a known nuclide, and geometric proximity does not by itself establish a nuclear decay relationship or a physical similarity in half-life.

The planar Euclidean distance between two grid positions depends on whether the neutron-number or mass-number convention is used:

```text
Conventional chart: d = sqrt((Delta N)^2 + (Delta Z)^2)
Atkins & Jones:     d = sqrt((Delta Z)^2 + (Delta A)^2)
Nuclide Valley:     d = sqrt((Delta A)^2 + (Delta Z)^2)
```

When constructing meshes, identifying neighbors, or interpolating missing geometry, the coordinate system must therefore be specified explicitly. A neighborhood defined in the conventional chart cannot be assumed to have the same geometry in Nuclide Valley.

## Rationale for the A-Z Representation

The adopted coordinate system offers several advantages for the project's scientific and educational objectives:

- The X-axis directly expresses the total number of nucleons.
- The Y-axis identifies the chemical element through its atomic number.
- Isobaric families occupy vertical columns, making comparisons at constant mass number straightforward.
- Beta transitions and electron capture are aligned with the Y-axis.
- The band associated with nuclear stability has a lower overall inclination relative to the X-axis than in the conventional chart at equal axis scales.

This representation is an alternative to the more widely used N-Z chart, not a replacement for it. The valley's horizontal geometry is a modeling convention; its slopes and distances are not intrinsic physical distances between nuclei or measures of nuclear binding energy.

## Academic Precedents and References

The use of mass number and proton number as the two planar coordinates is not unique to Nuclide Valley. It has established precedents in chemistry and nuclear physics teaching and research, in both axis orientations.

1. International Atomic Energy Agency (IAEA). [*Nuclear Medicine Physics: A Handbook for Teachers and Students*](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1617web-1294055.pdf), Section 4.1, Fig. 4.1. Describes the conventional chart with N on the horizontal axis and Z on the vertical axis.
2. Massachusetts Institute of Technology (MIT). [*22.02 Introduction to Applied Nuclear Physics*, Lecture 2](https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/ef98638cc4881c34aac80283cb1c0286_MIT22_02S12_lec02.pdf), Spring 2012, PDF page 4. Presents a chart of nuclides with A on the horizontal axis and Z on the vertical axis, matching the planar coordinates adopted here.
3. Essex, R. M., et al. [*New Determination of the 229Th Half-life*](https://www.osti.gov/servlets/purl/1497940), 2018 manuscript, Fig. 1. Uses the A-Z coordinate system to illustrate the radioactive decay scheme of thorium-229.
4. [*Consensus nomenclature rules for radiopharmaceutical chemistry — Setting the record straight*](https://www.sciencedirect.com/science/article/abs/pii/S0969805117303189), 2017. Defines the terminology for isotopes, isotones, isobars and isodiaphers.
5. Atkins, P. W., & Jones, L. *Princípios de Química* (Portuguese edition consulted), Chapter 17, Fig. 17.16, printed p. 713. The diagram of the uranium-238 decay series plots Z on the horizontal axis and A on the vertical axis. It therefore uses the same coordinate quantities as Nuclide Valley, in transposed order.
