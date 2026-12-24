# Nuclide Chart Coordinates

## Purpose

Nuclide Valley uses a three-dimensional topographic representation of nuclear stability based on nuclide half-lives. Several planar coordinate conventions are used to represent nuclides; Nuclide Valley adopts the mass number (A) and atomic number (Z) as its horizontal coordinates, respectively along the X- and Y-axes. This document compares four planar coordinate conventions: the original Segrè chart, the modern conventional chart, the representation used by Atkins and Jones, and the representation adopted by Nuclide Valley. It explains their mathematical relationships and the consequences for interpreting and constructing the valley.

## Historical Development

Emilio Segrè's historical chart places proton number (Z) on the horizontal axis and neutron number (N) on the vertical axis. An edition revised in May 1945 and redrafted in July 1946 survives as *Periodic Chart of the Atoms* (MDDC-184) [1]. The April 1948 revision, *Segrè Chart [Isotope Chart]* (AECD-2111), confirms this arrangement [2]. In its lower-left section, hydrogen-1, hydrogen-2 and hydrogen-3 occupy successive cells in the Z = 1 column, at N = 0, 1 and 2, respectively. The neutron number is read vertically; the mass number is constant along descending diagonals.

The historical arrangement is also described explicitly in Section 3.1 of *Neutron Physics*, a revision of I. Halpern's notes on Enrico Fermi's 1945 lectures [3]. That document explains why the chart was divided into interlocking segments: a single uninterrupted rectangular layout would contain extensive empty space.

According to the National Nuclear Data Center (NNDC), Gerhart Friedlander and Morris Perlman reversed Segrè's axis assignment in 1948, placing N horizontally and Z vertically in the chart that became known as the General Electric Chart of the Nuclides [4]. This orientation is widely used in modern nuclide charts. The term **modern conventional chart** is used below to distinguish it from Segrè's original historical orientation.

Atkins and Jones share the original Segrè chart's horizontal Z-axis, but use A rather than N vertically. This is a mathematical relationship between the two representations, not evidence that Atkins and Jones adopted their convention directly from Segrè.

## Coordinate Systems

The nuclear composition of a nuclide is specified by its proton number (`Z`) and neutron number (`N`). Its mass number (`A`) is the total number of nucleons. Nuclear isomers with the same Z and N require additional state information; the planar coordinate pair alone does not distinguish them.

```text
A = Z + N
```

Atkins and Jones use proton number and mass number in their nuclide chart and their diagram of the uranium-238 decay series. Nuclide Valley uses the same two nuclear quantities as Atkins and Jones, but interchanges the axes.

| Coordinate | Original Segrè (Z, N) | Modern conventional (N, Z) | Atkins & Jones (Z, A) | Nuclide Valley (A, Z) |
| --- | --- | --- | --- | --- |
| Planar X | Proton number (Z) | Neutron number (N) | Proton number (Z) | Mass number (A) |
| Planar Y | Neutron number (N) | Proton number (Z) | Mass number (A) | Proton number (Z) |
| Third spatial dimension | — | — | — | Transformed nuclear half-life (H) |

In Blender, the vertical spatial Z-coordinate represents `H`, not the atomic number `Z`. The latter is stored along the spatial Y-axis.

The height in Nuclide Valley is a monotonically decreasing, normalized logarithmic transformation of half-life. Stable nuclides and half-lives at or above the project's upper time cutoff are represented at zero height. Shorter half-lives correspond to greater heights. The details of the height transformation and geometry-only substitutions are specified in the [main project README](../README.md).

## Mathematical Relationships

The original Segrè chart and the modern conventional chart are transposes of one another:

```text
(Z, N) -> (N, Z)
(N, Z) -> (Z, N)
```

The conversion from original Segrè to Atkins and Jones is a vertical shear:

```text
(Z, N) -> (Z, N + Z) = (Z, A)
(Z, A) -> (Z, A - Z) = (Z, N)
```

The conversion from the modern conventional chart to Nuclide Valley is a horizontal shear:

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

The same reflection properties apply between the original Segrè and modern conventional charts. The original Segrè chart can also be converted directly to Nuclide Valley by `(Z, N) -> (Z + N, Z)`, combining a transposition and a horizontal shear. These coordinate transformations map the integer lattice bijectively onto itself and preserve its point density; the shears redefine which nuclides share edges or corners in a square-grid representation.

Accordingly, the choice of coordinates affects the geometry of the reconstructed topographic surface, but does not change the underlying nuclear data or the height assigned to any individual nuclide.

## Nuclear Relationships

The direction of a relationship between nuclides depends on the coordinate system. The following table assumes that both axes increase to the right and upward, respectively, with equal unit spacing.

| Relationship | Invariant | Original Segrè (Z, N) | Modern conventional (N, Z) | Atkins & Jones (Z, A) | Nuclide Valley (A, Z) |
| --- | --- | --- | --- | --- | --- |
| Isotopes | Z | Vertical | Horizontal | Vertical | Horizontal |
| Isotones | N | Horizontal | Vertical | Ascending diagonal (slope +1) | Ascending diagonal (slope +1) |
| Isobars | A | Descending diagonal (slope -1) | Descending diagonal (slope -1) | Horizontal | Vertical |
| Isodiaphers | N - Z = A - 2Z | Ascending diagonal (slope +1) | Ascending diagonal (slope +1) | Ascending line (slope +2) | Ascending line (slope +1/2) |

The families are defined by their nuclear properties, not by geometric proximity. Members of any of these families need not occupy immediately adjacent cells.

### Example: carbon-14 and its surroundings

The four conventions arrange a local neighborhood of carbon-14 differently:

```text
Modern conventional (N, Z)    Nuclide Valley (A, Z)

       N = 7   8   9                  A = 13  14  15
Z = 7    14N  15N  16N         Z = 7     13N  14N  15N
Z = 6    13C  14C  15C         Z = 6     13C  14C  15C
Z = 5    12B  13B  14B         Z = 5     13B  14B  15B

Original Segrè (Z, N)         Atkins & Jones (Z, A)

       Z = 5   6   7                  Z = 5   6   7
N = 9    14B  15C  16N         A = 15   15B  15C  15N
N = 8    13B  14C  15N         A = 14   14B  14C  14N
N = 7    12B  13C  14N         A = 13   13B  13C  13N
```

The original Segrè and modern conventional grids contain the same nine nuclides and are transposes of one another. The Atkins & Jones and Nuclide Valley grids are likewise transposes of one another. However, the neutron-number-based and mass-number-based square neighborhoods sample different sets of nuclides because their conversion involves a shear.

Carbon-14 and nitrogen-14 are isobars. They occupy corner-adjacent positions in both neutron-number-based charts, horizontally edge-adjacent positions in Atkins and Jones, and vertically edge-adjacent positions in Nuclide Valley. Carbon-14 and nitrogen-15 are isotones: they are horizontally edge-adjacent in original Segrè, vertically edge-adjacent in the modern conventional chart and diagonally corner-adjacent in both mass-number-based representations.

## Radioactive Decay Directions

Changes in nuclear composition also produce different spatial displacements in the four coordinate systems.

| Decay mode | Original Segrè: (Delta Z, Delta N) | Modern conventional: (Delta N, Delta Z) | Atkins & Jones: (Delta Z, Delta A) | Nuclide Valley: (Delta A, Delta Z) |
| --- | --- | --- | --- | --- |
| Beta minus | (+1, -1) | (-1, +1) | (+1, 0) | (0, +1) |
| Beta plus / electron capture | (-1, +1) | (+1, -1) | (-1, 0) | (0, -1) |
| Alpha | (-2, -2) | (-2, -2) | (-2, -4) | (-4, -2) |
| Neutron emission | (0, -1) | (-1, 0) | (0, -1) | (-1, 0) |
| Proton emission | (-1, 0) | (0, -1) | (-1, -1) | (-1, -1) |
| Gamma transition | (0, 0) | (0, 0) | (0, 0) | (0, 0) |

These are composition changes for the indicated individual transitions, not complete decay chains. Gamma transitions change nuclear energy state without changing Z, N or A, so they do not produce a displacement in any of the planar charts. In particular, beta decay and electron capture follow horizontal paths at constant A in the Atkins & Jones representation and vertical paths at constant A in Nuclide Valley, making isobaric decay sequences easier to follow.

## Geometric Adjacency and Mesh Construction

In Nuclide Valley, a grid cell is identified by the integer pair `(A, Z)`. For square cells with unit spacing:

- **Edge-adjacent nuclides:** their cells share an edge. One coordinate changes by one unit, and the other remains constant.
- **Corner-adjacent nuclides:** their cells share a corner only. Both coordinates change by one unit.
- **Immediate grid neighbors:** the union of edge-adjacent and corner-adjacent nuclides, giving up to eight neighbors for an occupied cell.

These definitions concern the horizontal footprints of the cells, regardless of their respective heights. A neighboring grid position is not necessarily occupied by a known nuclide, and geometric proximity does not by itself establish a nuclear decay relationship or a physical similarity in half-life.

The planar Euclidean distance between two grid positions depends on whether the neutron-number or mass-number convention is used:

```text
Original Segrè:         d = sqrt((Delta Z)^2 + (Delta N)^2)
Modern conventional:   d = sqrt((Delta N)^2 + (Delta Z)^2)
Atkins & Jones:        d = sqrt((Delta Z)^2 + (Delta A)^2)
Nuclide Valley:        d = sqrt((Delta A)^2 + (Delta Z)^2)
```

When constructing meshes, identifying neighbors, or interpolating missing geometry, the coordinate system must therefore be specified explicitly. A neighborhood defined in either neutron-number-based chart cannot be assumed to have the same geometry in Nuclide Valley.

## Rationale for the A-Z Representation

The adopted coordinate system offers several advantages for the project's scientific and educational objectives:

- The X-axis directly expresses the total number of nucleons.
- The Y-axis identifies the chemical element through its atomic number.
- Isobaric families occupy vertical columns, making comparisons at constant mass number straightforward.
- Beta transitions and electron capture are aligned with the Y-axis.
- The band associated with nuclear stability has a lower overall inclination relative to the X-axis than in the conventional chart at equal axis scales.

This representation is an alternative to the more widely used N-Z chart, not a replacement for it. The valley's horizontal geometry is a modeling convention; its slopes and distances are not intrinsic physical distances between nuclei or measures of nuclear binding energy.

## Historical Sources and Academic References

The use of mass number and proton number as the two planar coordinates is not unique to Nuclide Valley. It has established precedents in chemistry and nuclear physics teaching and research, in both axis orientations.

1. Segrè, E. [*Periodic Chart of the Atoms* (MDDC-184)](https://digital.library.unt.edu/ark:/67531/metadc1534460/). Revised May 15, 1945; redrafted July 3, 1946. University of North Texas Digital Library.
2. Segrè, E. [*Segrè Chart [Isotope Chart]* (AECD-2111)](https://digital.library.unt.edu/ark:/67531/metadc100789/). U.S. Atomic Energy Commission; revised April 1948. University of North Texas Digital Library.
3. [*Neutron Physics: A Revision of I. Halpern's Notes on E. Fermi's Lectures in 1945*](https://www.orau.org/health-physics-museum/files/library/neutronfermi.pdf), Section 3.1, Fig. 12. Historical explanation of Segrè's orientation and segmented layout.
4. National Nuclear Data Center (NNDC), Brookhaven National Laboratory. [*A Short History of Nuclear Data and Its Evaluation*](https://www.nndc.bnl.gov/content/evaluation.html). Describes Segrè's original axis assignment and the reversed orientation introduced by Friedlander and Perlman in 1948.
5. International Atomic Energy Agency (IAEA). [*Nuclear Medicine Physics: A Handbook for Teachers and Students*](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1617web-1294055.pdf), Section 4.1, Fig. 4.1. Describes the conventional chart with N on the horizontal axis and Z on the vertical axis.
6. Massachusetts Institute of Technology (MIT). [*22.02 Introduction to Applied Nuclear Physics*, Lecture 2](https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/ef98638cc4881c34aac80283cb1c0286_MIT22_02S12_lec02.pdf), Spring 2012, PDF page 4. Presents a chart of nuclides with A on the horizontal axis and Z on the vertical axis, matching the planar coordinates adopted here.
7. Essex, R. M., et al. [*New Determination of the 229Th Half-life*](https://www.osti.gov/servlets/purl/1497940), 2018 manuscript, Fig. 1. Uses the A-Z coordinate system to illustrate the radioactive decay scheme of thorium-229.
8. [*Consensus nomenclature rules for radiopharmaceutical chemistry — Setting the record straight*](https://www.sciencedirect.com/science/article/abs/pii/S0969805117303189), 2017. Defines the terminology for isotopes, isotones, isobars and isodiaphers.
9. Atkins, P. W., & Jones, L. *Princípios de Química* (Portuguese edition consulted), Chapter 17, Fig. 17.13 (printed p. 711) and Fig. 17.16 (printed p. 713). The nuclide chart and the uranium-238 decay-series diagram plot Z on the horizontal axis and A on the vertical axis. They therefore use the same coordinate quantities as Nuclide Valley, in transposed order.
