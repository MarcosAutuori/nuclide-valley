# ENSDF–LiveChart source comparison

## Scope

Inputs are the checked-in ENSDF-derived CSV (3,398 rows, archive dated 2026-12-07) and unmodified IAEA LiveChart CSV (3,386 rows; source extraction date 2023-10-18). The two datasets share ENSDF provenance, so this is a consistency and coverage audit, not independent experimental validation.

Run from the repository root:

```bash
python scripts/compare_sources.py
```

The script uses only the Python standard library and writes `data/validation/source_comparison.csv`. It does not edit source files. Join key: (Z, N); A = Z + N. Duplicate keys are rejected. The output contains one row per nuclide in the union, retains original values, qualifications and dates, and classifies review cases.

## Coverage

| Membership | Nuclides |
| --- | ---: |
| ENSDF | 3,398 |
| LiveChart | 3,386 |
| Shared | 3,365 |
| ENSDF only | 33 |
| LiveChart only | 21 |
| Union | 3,419 |

Of the 21 LiveChart-only rows, 20 have corresponding ADOPTED LEVELS headers explicitly marked UNOBSERVED or NOT OBSERVED in the ENSDF ZIP and were intentionally excluded during extraction. The remaining row is Rn-230, not found among the archived adopted-level headers. Neither this nor the ENSDF-only rows should automatically be considered new or confirmed nuclides.

## Shared half-life classifications

| ENSDF | LiveChart | Count |
| --- | --- | ---: |
| Numeric time | Numeric time | 2,898 |
| Stable | Stable | 243 |
| Energy width | Energy width | 32 |
| Missing | Missing | 165 |
| Unknown | Unknown | 1 |
| Missing | Numeric time | 18 |
| Numeric time | Missing | 5 |
| Numeric time | Stable | 1 |
| Energy width | Missing | 1 |
| Unit missing/unparsed | Numeric time | 1 |
| **Total** | | **3,365** |

The stable-versus-time discrepancy is Ge-76: ENSDF records 1.926E21 Y, while LiveChart labels it STABLE. Both yield zero height under the planned age-of-the-Universe threshold; the scientific classifications nevertheless differ.

## Time-value comparison

Only positive time-unit values are compared; energy widths are excluded even when LiveChart supplies a seconds value. LiveChart times are recomputed from its raw numerical value and unit using the same factors as ENSDF, including the Julian year (31,557,600 seconds). All 146 LiveChart year-unit values appear to use approximately 31,556,925.97 seconds per year, inferred from its raw and supplied seconds fields; harmonization avoids mistaking this convention difference for a physics discrepancy.

Among 2,898 numeric-time pairs, 2,772 have no qualifier in either source; 119 have matching nonempty qualifiers and seven have differing qualifiers. Bound or approximate values are flagged separately rather than judged against exact time values.

For the 2,772 unqualified pairs, define the ratio as max(T_ENSDF, T_LiveChart) / min(T_ENSDF, T_LiveChart):

| Result | Count |
| --- | ---: |
| Exactly equal after unit harmonization | 2,593 |
| Ratio <= 1.01 (includes equal values) | 2,665 |
| 1.01 < ratio <= 1.10 | 63 |
| Ratio > 1.10 | 44 |
| Ratio >= 2 (subset of the preceding row) | 6 |

Thresholds are diagnostic, not physical uncertainty tests. The comparison does not establish agreement within experimental uncertainties.

Largest unqualified time ratios:

| Nuclide | ENSDF | LiveChart | Ratio (approx.) |
| --- | --- | --- | ---: |
| Md-245 | 0.33 s | 0.90 ms | 366.67 |
| Bk-234 | 19 s | 140 s | 7.37 |
| Po-222 | 2 min | 550 s | 4.58 |
| Ra-202 | 3.8 ms | 16 ms | 4.21 |
| U-216 | 1.37 ms | 4.5 ms | 3.28 |
| Sm-166 | 0.396 s | 0.80 s | 2.02 |

These discrepancies require checking the underlying evaluations, state assignments and uncertainties. The Bk-234 ENSDF selected level is classified as an uncertain ground state. Do not automatically prefer a value based solely on its recency.

## Energy widths

LiveChart supplies a seconds value for all 32 records with energy units. The ENSDF extraction deliberately leaves seconds blank for widths. Neither source's width-derived time is used for the numeric time comparison; a separate documented physical treatment would be required if widths are included in the height model.

## Next steps

1. Investigate the 44 unqualified pairs whose ratios exceed 1.10, the seven differing qualifiers and the 26 differing shared status classifications, checking associated evaluations and state identities.
2. Review the 54 records present in only one processed source; distinguish explicitly unobserved nuclides from missing or newly evaluated records.
3. Decide how to handle missing times, energy widths, bounds and uncertain levels before building a unified dataset.
4. Compare decay modes and uncertainties in a later pass; neither has been independently validated here.
5. Only after these choices are documented, create the canonical data table used for Blender. No heights or canonical merged data are created in this audit.
