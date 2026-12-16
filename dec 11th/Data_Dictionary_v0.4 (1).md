# MIBIA Data Dictionary v0.4

**Workbook:** `MIBIA_Telugu_Historical_Box_Office_Reference_Dataset_v1_0_FROZEN.xlsx`  
**Scope:** Telugu-origin films; India theatrical market; all language versions when stated. This version preserves the source workbook and adds traceability, confidence bands, budget quarantine, and decision documentation.

## Core rules

- Blank means unknown/unavailable, not zero.
- A comparison run uses one common evidenced set of criteria across the target and all selected comparables; do not score each film on different dimensions and compare the totals.
- Keep gross/net, India/worldwide, preview/Day 1, and ticket interest/tickets booked separate.
- Every reported value needs a source ID or is quarantined as unverified.
- A secondary report supports what that report said; it does not prove an audited actual.
- Preserve the publisher's raw wording and type for rounded displays and thresholds.

## Historical Films additions

| Field | Meaning | Validation / use |
|---|---|---|
| `Source_ID` (T) | Semicolon-separated source IDs supporting the row, including its opening-gross record. | IDs resolve to Source Log; no citation may be invented. |
| `BMS_Interest_Estimate_Raw_String` (AB) | Literal published display such as `770.2K` or `Over 1 million`. | Blank when no estimate; preserves rounded/threshold source text. |
| `BMS_Interest_Estimate_Value_Type` (AC) | Type and carry-forward note for the BMS estimate. | Lower bound, rounded display, or not available; never call a lower bound exact. |
| `Evidence_Confidence_Band` (AD) | Controlled summary of the descriptive confidence text in column V. | High, Moderate, Low, Mixed, Not rated. Keep column V for the field-specific explanation. |
| `Production_Budget_INR_Crore` (O) | Sourced reported budget amount when the source and scope are recorded. | Unsourced historical numeric entries are moved to Budget Quarantine; budget is not used in WCFM v1. |

## Source Log addition

| Field | Meaning | Validation / use |
|---|---|---|
| `Confidence_Band` (Q) | Controlled summary of descriptive Confidence text in column N. | High, Moderate, Low, Mixed, Not rated. Keep column N for detail; the band does not raise source quality. |

## New sheets

- **Budget Quarantine:** preserves prior unsourced budget numerics, original cell, reason, and evidence needed before re-entry. Not part of model inputs.
- **WCFM Decisions:** records v1 defaults for metric, evidence, scoring, sensitivity, scenarios, inflation, BMS, RRR leakage, and AI evaluation.
- **Corrections & Decisions:** records confirmed corrections, limitations retained, and remaining evidence work.

## Known source-log detail

Source IDs are unique. The original source sequence has an unused SRC-081 gap; it is deliberately not reused. The new budget sources are SRC-105–SRC-107. Do not renumber historical records.


## Dated BookMyShow observations and research tabs (v0.3)

The active workbook adds seven fields at the end of `Historical Films` (AE:AK):

| Field | Meaning | Validation / use |
|---|---|---|
| `BMS_PreRelease_Interest_Raw` | Literal reported BMS Interested display (for example `Over 1 million`). | Do not convert a threshold to an exact count; see lower-bound field. |
| `BMS_PreRelease_Interest_LowerBound` | Numeric value represented as a lower bound or reported count. | Not a booking count; confidence and caveat are adjacent. |
| `BMS_PreRelease_Observation_Date` | Date the cited source says the count was reported or observed. | Not necessarily a direct BMS snapshot timestamp; use source note. |
| `BMS_Days_Before_Release` | Calendar-day difference between release date and observation date. | Calculated as release date minus observation date; no time-of-day precision implied. |
| `BMS_PreRelease_Source_ID` | Source Log ID supporting this observation. | Must resolve to Source Log; undated leads stay blank in fields. |
| `BMS_PreRelease_Evidence_Confidence` | Confidence in the source-backed observation. | Weak social/community claims remain explicitly low or very low. |
| `BMS_PreRelease_Observation_Note` | Scope, exactness and limitations. | Blank date means no valid lag can be computed; blank count means not found, not zero. |

New sheet `BMS Pre-Release Data` provides a reviewer-friendly view of all 15 films. `BMS Research` keeps the earlier D-7 and strict pre-sale assessment separate. `Phase 3.3 Cross-check` provides film-by-film box-office checks.

For the date lag, `D-7` means a source observation seven calendar days before release, not a standardized exact time. Any input used by a model should be filtered by its evidence confidence and the chosen lag window. Do not mix `Interested` with tickets booked.


## Dataset v1.0 freeze additions

The frozen workbook adds `Assumption Records`, `Dataset Validation`, and `Dataset Freeze`. The frozen package includes `Historical_Films_Dataset_v1_0.csv`, the source log, BMS observation table, Phase 3.3 cross-check table, validation results, assumptions, and an external SHA-256 manifest. A freeze preserves a reviewable baseline; it does not certify unresolved or single-source estimates as verified.
