# MIBIA WCFM Methodology v0.3 — equal-weight default

**Effective:** 2026-12-15. **Status:** Equal weighting is the selected project default. It is a transparent rule-based method, not a trained prediction model and has not been empirically validated.

## Forecast target

Estimate India theatrical opening-day gross in INR crore for a Telugu-origin film across its language versions. Treat the calendar release day as Day 1. Keep net separate. Record Day 0 previews separately; compare only records whose source defines a compatible window. When preview inclusion is unstated, retain the record only with a visible comparability flag and do not adjust the number.

## Evidence and inclusion

1. Prefer official/authorized disclosures or licensed data with explicit definitions; next use reputable trade reporting with attribution; use other sources as leads only.
2. Record source ID, publisher, page title, URL, publication/update date, retrieval date, observation date, exact wording, metric, territory, and limitations.
3. Keep conflicting values side by side. Do not average conflicts or silently choose the larger figure.
4. An archived secondary tracker estimate can qualify conditionally if territory, gross/net basis, opening window, and pre-cutoff availability are shown. Label it “secondary tracker estimate”; source confidence cannot exceed Moderate for the estimate itself.
5. Unknown is blank/unknown, never zero. A rounded display or threshold stays typed as such. Estimates and assumptions never become verified facts just because a numeric cell is present.

## Comparable selection and scoring

Select 3–5 comparable Telugu films before calculating. Record reasons for inclusion/exclusion. At least three usable comparables are required for a numeric WCFM; otherwise report qualitative scenarios only.

Use equal weights across the common evidenced criteria. If k criteria are common to the target and every selected comparable, each criterion has weight 1/k. The same criteria and weights must be used for every comparable in a run. Equal weighting is a transparent team choice, not an empirically learned claim that the criteria have equal predictive value.

The earlier proposed weights are retained only as an optional sensitivity analysis, not the primary forecast:

| Criterion | Legacy sensitivity weight |
|---|---:|
| Genre | 30% |
| Cast | 25% |
| Director | 15% |
| Franchise/remake | 15% |
| Release timing | 10% |
| Release scale | 5% |

These legacy values are team-set assumptions, not learned coefficients. If reported, label them as a sensitivity variant and apply them to the same common criteria and scores. Also show a simple unweighted mean of comparable grosses as a separate calculation-only baseline.

For each criterion, assign an anchored fit score of 0, 25, 50, 75, or 100 and state the evidence and reason. Use the same anchors for every comparable. A missing criterion is unavailable, not a zero match. For one forecast, use the same common set of evidenced criteria for the target and every included comparable, then renormalize those criterion weights to sum to 100. If fewer than three criteria are common across the set, do not calculate a numeric WCFM; report qualitative scenarios. Keep similarity fit separate from evidence confidence.

Criterion anchors:

- **Genre:** 100 same primary genre; 75 same broad genre with close subgenre; 50 one meaningful genre overlap; 25 weak adjacency; 0 no meaningful overlap.
- **Cast:** 100 same lead; 75 shared top-billed co-lead; 50 shared major cast or a documented comparable star tier; 25 weak cast-tier similarity supported by prior openings; 0 no match. Unsupported “star power” impressions are not scored.
- **Director:** 100 same director; 75 same documented repeat genre specialization; 50 similar documented prior-film opening tier; 25 limited evidence of similarity; 0 no evidenced fit.
- **Franchise/remake:** 100 same series/continuation; 75 official remake of the same source film or same narrative property; 50 other related franchise; 25 loose connection; 0 confirmed standalone. If relationship is unknown, mark unavailable.
- **Release timing:** 100 same weekday and same market-relevant holiday status; 75 one exact match; 50 same broad season/weekend type; 25 weakly similar; 0 clearly different. Only use dated market-specific holiday evidence.
- **Release scale:** 100 comparable sourced India screen/show scale within ±20%; 75 within 21–50%; 50 within 51–100%; 25 more than double/half; 0 clearly incomparable. Unknown or worldwide-only figures are unavailable, never India scale.

Scores must be locked before the outcome is revealed in a genuine holdout test. The current RRR case is not blind because the preparer has previously seen its result; label any run exploratory.

## Calculation and scenarios

For each comparable, calculate its similarity score `s_i` as the arithmetic mean of the fit scores for the common evidenced criteria. This is equal-weight similarity.

`Expected = Σ(s_i × comparable India opening-day gross_i) / Σ(s_i)`

Do not add subjective percentage uplifts for popularity, trailer response, BookMyShow interest, sentiment, marketing, budget, competition, or screens in v1. Show sourced information as context unless a future version defines and validates a numeric adjustment.

For 3–9 comparables, report the equal-similarity-weighted expected value and the observed comparable minimum–maximum as a scenario range. Do not call this a confidence interval. With at least 10 valid comparables, a later version may use 25th/75th percentiles after specifying the quantile method and weighted/unweighted choice.

## Sensitivity and validation

Primary result: equal weights across common evidenced criteria. When useful, sensitivity: legacy criterion weights from v0.2, plus an unweighted comparable mean. Report how the expected value/range changes and whether the recommendation changes. Do not retune weights after seeing holdout actuals.

For a true backtest, a person who has not seen the actual must seal it while another person freezes inputs, sources, comparables, scores, weights, and forecast. Because this condition was not met for RRR, an RRR replay is exploratory and cannot establish leakage-free predictive accuracy.

Use MAPE only when the sample and point forecast are pre-registered; report N, per-film errors, MAE, and a simple training-set median baseline. MAPE below 30% is an aspiration, not a guarantee or external standard. If reliable holdout records are insufficient, report the test as infeasible rather than making an accuracy claim.

## Inflation and budget treatment

Use nominal INR in v1; do not CPI-adjust the main forecast. An inflation sensitivity may be added later with an official, consistent index and a vintage available before the prediction cutoff. For the RRR cutoff, March 2022 CPI was published on 12 April 2022, after the 25 March release, so it is ineligible for a pre-release replay.

Budgets are context only and excluded from v1 WCFM scoring because comparable, consistent budget scopes are missing. Record reported amounts with exact attribution and scope. Move unsourced amounts out of the active numeric field into Budget Quarantine until supported.

## BookMyShow and engagement

BookMyShow “Interested” means stated interest, not a ticket purchase and not a booked ticket. A cutoff observation is the exact platform count one minute before first tickets became bookable; record the observed time and booking-open time. D-7 estimates are separate and must state raw platform wording, snapshot date, lag, and type. Never infer a ticket count from interest. No BMS number enters WCFM v1 because comparable timing is inconsistent.

## AI's added role and reporting

The LLM retrieves and summarizes cited evidence, flags conflicts/missing fields, applies the locked rubric, and formats an auditable report. The arithmetic is reproducible in a spreadsheet and does not require AI. Evaluate AI contribution separately through source traceability, conflict detection, missing-data behavior, and arithmetic agreement with an independent calculation. These show process quality, not predictive skill.

Always show source IDs, definitions, assumptions, calculations, confidence, limitations, and the required academic decision-support disclaimer. Gross is not profit or producer revenue.
