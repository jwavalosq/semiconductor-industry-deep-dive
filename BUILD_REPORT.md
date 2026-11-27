# Build report: semiconductor industry deep dive

Built November 27, 2026, locally only, at `~/workspace/semiconductor-industry-deep-dive/`. Not published to GitHub. Not posted anywhere. Jesus decides on publish after review.

## Exact inputs

All inputs are the 10 tidy CSVs in `data/processed/`. No large raw downloads are kept in this repo. Each CSV carries a source and a year in its own columns.

| File | Rows of data | Source vintage |
|---|---|---|
| `market_size_annual.csv` | 2023 to 2025 totals, SIA/WSTS and Gartner | SIA Feb 6 2026; Gartner Apr 10 2025; Gartner preliminary Jan 2026 for the 2025 Gartner figure |
| `segments_2024_wsts.csv` | 7 categories plus total, 2024 | WSTS Fall 2024 forecast table |
| `segments_2025_sia.csv` | Logic, memory, computed residual, total, 2025 | SIA Feb 6 2026 |
| `top_vendors_2024_gartner.csv` | Top 10 vendors plus total and others, 2024 | Gartner final results Apr 10 2025 |
| `foundry_share.csv` | TSMC 2024 and 2025, Samsung, SMIC, UMC, GlobalFoundries, top 10 total, 2025 | TrendForce via Focus Taiwan Mar 13 2026; TrendForce via Mark Lapidus Mar 2026 |
| `company_economics.csv` | 6 companies, latest reported fiscal year | See PROVENANCE.md; Nvidia cross-checked against filed 10-K |
| `nvidia_segments.csv` | FY2022 to FY2026 revenue by market | Nvidia 10-K filings via my DCF project |
| `equipment_spending.csv` | Worldwide billings 2024 and 2025, regional 2025 | SEMI Apr 7 2026 |
| `memory_shares_q3_2025.csv` | DRAM and HBM shares, Q3 2025 | Counterpoint Research Q3 2025 |
| `regions_2025_sia.csv` | Regional sales growth, 2025 | SIA Feb 6 2026 |

## Sources

Full source list, with pull dates and what each source was used for, is in PROVENANCE.md. The primary sources are: SIA press release February 6, 2026; Gartner press releases February 3, 2025 and April 10, 2025; WSTS Fall 2024 forecast table; TrendForce via Focus Taiwan March 13, 2026; SEMI press release April 7, 2026; Counterpoint Research Q3 2025 memory shares; CSIS timeline for US export controls and the CHIPS Act; Nvidia 10-K filings (SEC EDGAR) via my DCF project at github.com/jwavalosq/dcf-valuation-nvidia.

## Assumptions

- SIA/WSTS sales and Gartner vendor revenue are different measures. I report both, I never average them, and I never use one as the base for the other's growth rate.
- Shares in `segments_2024_wsts.csv` are my calculations from the WSTS dollar values (category divided by the 626.869 total). They round to 100.0 percent.
- The 2025 "all other categories combined" figure of $266.7 billion is a computed residual: 791.7 total minus 301.9 logic minus 223.1 memory. It is labeled as computed in the CSV and in notebook 01. It is not a reported category.
- The 2024 market growth of 19.7 percent is my calculation from 630.5 divided by 526.9. WSTS Fall 2024 put 2024 growth at 19.0 percent on its earlier 626.9 total. I report the SIA-based 19.7 percent and note the vintage difference.
- Company fiscal years differ. Nvidia is FY2026 (ended January 25, 2026). TSMC, Broadcom, Intel, and AMD are FY2025. ASML is FY2024, in euros. Margins are compared with that warning on the chart and in the text, not as if they were the same year.
- Gartner's 2025 worldwide total of $793 billion is a preliminary estimate from January 2026, not a final result. The SIA 2025 total of $791.7 billion is the reported full year result and is the headline I use.
- The WSTS Spring 2026 forecast, which put the 2026 market at $1.51 trillion with memory up about 250 percent, is not used in this project. It disagrees sharply with the SIA projection of roughly $1 trillion for 2026, and the gap itself shows how uncertain memory-driven forecasts are right now. I note the disagreement here instead of picking the bigger number.
- Nvidia's FY2026 cloud split ($123.8 billion from large cloud companies, $70.0 billion from AI cloud, industrial, and enterprise customers) comes from company disclosures as reported in October 2026. It is used once, in notebook 05, with that sourcing.

## Verification

Done November 27, 2026, before finishing:

- Re-ran every notebook from a clean state with `python scripts/run_notebooks.py`. All 6 executed with zero errors. No notebook output contains an error. Checked with a scan for error outputs: 0 found.
- Rebuilt all 11 charts with `python scripts/build_charts.py`. All 11 PNGs exist in `charts/` and copies exist in `docs/charts/`. Visually checked 2 charts (07 Nvidia Data Center, 08 equipment spending). Both render cleanly with correct values.
- Checked headline numbers against sources in the notebooks themselves with asserts: 2025 growth 25.6 percent, 2024 growth 19.7 percent, segment totals adding to 626.869 (2024) and 791.7 (2025), top 10 vendor total $385,346 million, TSMC foundry share 69.9 percent, Nvidia Data Center $193,737 million and total $215,938 million matching the DCF project CSV, Nvidia FY2026 gross margin 71.1 percent and operating margin 60.4 percent matching the filed 10-K income statement, TSMC capex intensity 33.3 percent, data center market growth 72.8 percent, equipment top 3 regions 79 percent of the total. All asserts passed.
- Grepped for the em dash character across all text files in the project. Result: 0 matches. See the verification section below.
- Listed every headline number with its source and year. That list is in the README under "What I found" and in PROVENANCE.md.

Em dash check: I searched every text file in the project (md, py, ipynb, html,
txt, csv) for the em dash character, U+2014, and counted the matches.
Result: 0 matches. The check was run with a literal-character grep, and the
same count was confirmed a second time after the final edit.

## Gaps and things I did not verify

- **Semiconductor materials total.** I could not find a clean, single-source public total for the materials step of the value chain in this pass. I describe the step qualitatively in notebook 02 and quote no dollar size. Do not add one without a source.
- **Applied Materials standalone revenue.** I could not verify a 2024 revenue figure for Applied Materials in this pass. I name the company as a major equipment maker and quote no revenue. Do not add one without a source.
- **Secondary summaries for five companies.** TSMC, Broadcom, Intel, AMD, and ASML economics in `company_economics.csv` come from secondary summaries of their annual filings, not from the filings themselves. TSMC's gross margin of 59.9 percent matches its annual report, and Nvidia's figures are cross-checked against the filed 10-K in notebook 04. Before citing the other five companies' margins in a new context, pull the filing and confirm.
- **Gartner 2025 total.** Preliminary only. Do not present $793 billion as a final result.
- **No forecast is presented as fact.** The SIA projection of roughly $1 trillion in 2026 and the WSTS Spring 2026 forecast of $1.51 trillion are both forecasts, and they disagree. Neither is used as a headline number.
- **Fiscal versus calendar years.** Nvidia's fiscal year ends in late January. Gartner's data center market total is calendar year. Comparing Nvidia's FY2026 Data Center revenue with Gartner's 2024 data center total mixes different twelve month periods. I note this in notebook 05 and I do not compute a market share from that mix.

## Rebuild

```
pip install -r requirements.txt
python scripts/build_charts.py
python scripts/run_notebooks.py
```

Charts were built with the project venv (Python 3.12, pandas 3.1.1, matplotlib 3.11.2). The system Python (pandas 2.1.4, matplotlib 3.6.3) also has the needed packages, but nbconvert and ipykernel were installed in the venv at `/tmp/semi-venv` because the system pip is blocked from upgrading a Debian-managed package. The venv is scratch space and is not part of the repo. Rebuilding on another machine only needs `requirements.txt`.
