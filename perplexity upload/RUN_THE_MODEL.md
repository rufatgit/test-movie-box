# Run MIBIA in Perplexity

## 1. Create/configure the Project

Perplexity now calls Spaces “Projects.” Create a Project named MIBIA. Add the source files listed in 00_READ_ME_FIRST.md. Copy MIBIA_Project_Instructions.txt into the Project instructions. Add Report_Template.md as a source if you want its section prompts available. Keep web research enabled for current film-specific evidence, but treat those results as live research, not historical dataset facts.

## 2. Verify the Project context before forecasting

Prompt:

> Read the MIBIA Project files. Summarize the forecast target, the equal-weight WCFM rule, the minimum comparable rules, and the five biggest data limitations. Cite the Project file and relevant source IDs. Then retrieve TEL-001 and TEL-002 from the historical CSV and resolve their Source_IDs against the Source Log. Do not forecast yet. If a field is missing or files cannot be read, say exactly which one.

Check titles, IDs, gross/net, and source references against the CSV/XLSX yourself. Fix upload/retrieval issues before continuing.

## 3. Submit the film brief

Complete Movie_Brief_Template.md. Use a release cutoff date/time if this is a replay. Do not enter guessed budgets or private information. Attach/paste the brief and prompt:

> Intake only. Extract the known fields, mark unknowns, and ask up to three decision-critical questions. Do not score comparables or forecast yet. Separate facts, estimates, and assumptions; cite current facts with dated links.

Answer the clarifying questions. Ask it to research missing current facts with dated reputable sources and report disagreements.

## 4. Freeze comparables and score evidence

Prompt:

> Propose 3–5 historical comparables for this target. For each, show its source IDs, reported opening metric/window/territory, confidence, compatibility issues, and why it is included or excluded. Then propose 0/25/50/75/100 fits for each common WCFM dimension and give a short evidence reason plus source ID for every score. Do not calculate yet. Do not treat blank fields as zero. Flag any score that lacks evidence.

You or a reviewer must accept/edit the comparables and every fit score. Numeric calculation requires at least 3 eligible films and 3 common evidenced dimensions. Record the approved rows in prototype/Comparable_Scoring_Template.csv and set Eligibility_Reviewed=yes only after manually checking metric/window/source.

## 5. Calculate outside Perplexity

Run the local calculator from the project root using the historical CSV, completed scoring CSV, and selected comma-separated Film_IDs. The exact command is in prototype/WCFM_Calculator_Guide.md. Save its output. The script does not check whether a cited source is truthful or whether your fit scores are good; that review is yours.

## 6. Draft the final report

Paste/attach the approved comparable table and calculator output, then prompt:

> Draft the report using Report_Template.md. Use the calculator outputs exactly; do not recompute or alter them. Show Conservative / Expected / Optimistic, with the low/high labels defined as observed comparable minimum/maximum, not confidence bounds. Include the equal-weight sensitivity and unweighted mean, source IDs/dates, confidence, at least five risks, missing inputs, and the disclaimer. Do not add a numeric uplift from popularity, budget, BookMyShow, trailer metrics, sentiment, competition, or marketing. If numeric eligibility fails, remove the numeric forecast and explain why.

Review all citations and arithmetic before sharing. Do not claim that Perplexity trained on the uploaded file. The LLM retrieves and explains; WCFM is a transparent weighted-comparable calculation.

## 7. Required demo checks

Run a missing-input prompt and confirm the model leaves the value unknown. Ask it to surface a conflict between sources and confirm it presents both rather than choosing one. Compare its reported table rows and source references with the uploaded files. Record actual observed results and evidence in prototype/Platform_Test_Log.csv. Do not mark the tests as passed just because the prompt requested good behavior.
