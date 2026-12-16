# Dataset v1.0 summary and limitations

**Freeze date:** 2026-12-12
**Rows:** 15 selected Telugu-origin films.
**Purpose:** Historical reference for the MIBIA WCFM prototype; not training data and not a representative census.

## Phase 3 status

- **3.3 Cross-verification:** screening pass completed for all 15 records. This does not mean 15 independent confirmations. See `Phase_3_3_Crosschecks.csv` for each film's status.
- **3.4 Clean and validate:** blank/missing, gross/net, territory, previews, BMS lower bounds and confidence labels were reviewed. Unresolved items stay visible.
- **3.5 Import dry run:** 5-row and full 15-row CSV round trip passed for IDs, headers, gross values and BMS lag fields. Excel styling/formulas do not transfer to CSV.
- **3.6 Summary/limitations:** this document.
- **3.7 Assumption records:** 14 assumptions/rules are in the workbook and CSV; ASM-013 needs reviewer confirmation.
- **3.8 Freeze:** `Dataset_v1_0_FROZEN.xlsx` plus CSV and SHA-256 manifest. Create v1.1 for changes.
- **3.9 Validation:** structural checks passed; 45 formulas remain. Recalculation in Excel/LibreOffice was not performed.

## BookMyShow

There are 11 dated pre-release count observations for 15 films. Dates are source-reported dates and lag is calendar days before release. They are BookMyShow “Interested” metrics, not tickets booked. “Over X” remains a lower bound. Devara and Kalki values are low/very-low confidence community leads and should not be used in a forecast without independent verification. TEL-013 and TEL-014 have undated mirror claims and therefore no dated count/lag in the structured fields. D-7 estimates are separate from these observations.

## Main limitations

1. Box-office records are predominantly secondary tracker estimates. Some have only one comparable source; some have conflicting or non-comparable reports.
2. Preview inclusion is unstated for many films. Gross/net, India/worldwide and Day 0/Day 1 must remain separate.
3. The 15-film set is small and selected; no accuracy or representativeness claim is supported.
4. Interest snapshots vary from 3 to 83 days before release; they are not a common-lag panel and must not be compared without controlling for lag.
5. The RRR replay is exploratory because the preparer has previously seen its actual opening result.
6. Production budgets are reported estimates; unsupported amounts remain in Budget Quarantine.
