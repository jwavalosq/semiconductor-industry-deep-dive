# Semiconductors: an industry deep dive, with AI data centers at the center

By Jesus Avalos, GitHub jwavalosq. This is a learning portfolio project, not investment advice. Nothing in this project tells you to buy or sell any stock.

## The question, and why it matters

I had just finished valuing Nvidia with a discounted cash flow, and the valuation kept pointing at the same fact: almost all of Nvidia's revenue now comes from AI data centers. So I asked the next question. What is the industry around that fact? How big is it, who does what in it, where is the money made, and what could break it?

It matters because a single company valuation is only as good as the industry story behind it. If you do not know that TSMC makes the chips, that ASML makes the only machines that can print them, and that three companies control almost all memory, you cannot judge whether Nvidia's numbers can last. This project is my answer to that question, built the same way I built the DCF: real numbers, named sources, and honest limits.

This is Project 03 from the finance reel: the industry deep dive. Project 02, the 10-slide Nvidia pitch deck, is a different project and is not built here.

## What I did

I worked in six notebooks, one chapter each, all in plain language:

1. How big the industry is, and how fast it is growing.
2. The value chain: design, fab, equipment, materials, packaging, and distribution.
3. The major players and where each one actually stands.
4. The economics: margins, capex, and where the money is made.
5. The AI data center deep dive, and the link to my Nvidia DCF.
6. Regulation, risks, and what would change my answer.

Every number in this project comes from a public source I name, with a date. The main sources are the Semiconductor Industry Association (SIA) and WSTS for market size, Gartner for vendor rankings and the data center market, TrendForce for foundry share, Counterpoint for memory shares, SEMI for equipment spending, and company filings for margins and capex. Nvidia's numbers come from its own 10-K filings, through my DCF project at github.com/jwavalosq/dcf-valuation-nvidia. I re-ran every notebook from a clean state, and every chart is rebuilt from small tidy CSVs in `data/processed/`.

## What I found

- **The industry had a record year in 2025.** Global semiconductor sales hit $791.7 billion, up 25.6 percent from $630.5 billion in 2024 (SIA, February 6, 2026). Sales grew 19.7 percent in 2024 and 25.6 percent in 2025, after a down year in 2023 at $526.9 billion.
- **Two product types did almost all of the growing.** Logic was $301.9 billion in 2025, up 39.9 percent, and memory was $223.1 billion, up 34.8 percent (SIA, February 6, 2026). Together they were 66.3 percent of the market. In 2024, on the WSTS category split, logic was $208.7 billion, memory $167.1 billion, analog $79.4 billion, micro $79.3 billion, optoelectronics $42.1 billion, discrete $31.5 billion, and sensors $18.7 billion, on a $626.9 billion total (WSTS, Fall 2024).
- **Nvidia became the largest vendor in 2024.** Gartner's final ranking puts Nvidia first at $76.7 billion, 11.7 percent share, up 120.1 percent, ahead of Samsung at $65.7 billion and Intel at $49.8 billion (Gartner, April 10, 2025). Intel grew only 0.8 percent.
- **The factory is more concentrated than the vendor list suggests.** TSMC held 69.9 percent of foundry revenue in 2025, at $122.5 billion, up from 64.4 percent in 2024. Samsung Foundry was a distant second at 7.2 percent (TrendForce, March 2026). ASML is the only company in the world that makes EUV lithography machines, a 100 percent share, with FY2024 revenue of 28.3 billion euros and a 51.3 percent gross margin.
- **The money sits with design and monopoly manufacturing.** Nvidia's gross margin was 71.1 percent in FY2026, Broadcom's 67.8 percent in FY2025, TSMC's 59.9 percent in FY2025, AMD's 49.5 percent, and Intel's 34.8 percent with a negative 4.2 percent operating margin in FY2025. TSMC spent $40.9 billion on capex in FY2025, about 33 percent of revenue, with 2026 guidance of $52 to $56 billion.
- **Memory is an oligopoly, and HBM is the AI bottleneck.** Three companies held 93 percent of DRAM revenue in Q3 2025: SK hynix 34 percent, Samsung 33 percent, Micron 26 percent. In high-bandwidth memory, SK hynix led with 57 percent, Samsung had 22 percent, and Micron had 21 percent (Counterpoint, Q3 2025).
- **Equipment spending follows the AI buildout.** Worldwide equipment billings were $135.1 billion in 2025, up 15 percent from $117.1 billion in 2024 (SEMI, April 7, 2026). China, Taiwan, and Korea together took 79 percent of that spending.
- **The AI data center is the core of the story.** Data center semiconductor revenue was $112 billion in 2024, up from $64.8 billion in 2023 (Gartner, February 2025). Nvidia's Data Center revenue was $193,737 million in FY2026, 89.7 percent of its $215,938 million total, up from $15,005 million and 55.6 percent in FY2023 (Nvidia 10-K, via my DCF project). Large cloud companies were $123.8 billion of that FY2026 Data Center revenue.
- **Governments are now part of the industry.** The US CHIPS and Science Act appropriated $52.7 billion in August 2022. US export controls on advanced chips and chipmaking equipment followed on October 7, 2022, and were tightened in October 2023. China announced a $47.5 billion domestic chip fund in May 2024.

The 2026 outlook deserves a warning. SIA said sales in 2026 are projected to reach roughly $1 trillion. That is a projection, not a result. I do not use it as a fact anywhere in this project.

## Who this helps

This helps anyone who wants to understand the chip industry without a finance background, and it helps me explain my Nvidia DCF to a recruiter or a hiring manager. The DCF says what Nvidia could be worth. This project says what world that valuation lives in: who makes the chips, who makes the machines, who holds the memory, and what governments are doing about all of it.

## How to run it

You need Python 3.12 and the packages in `requirements.txt`. From the project root:

```
pip install -r requirements.txt
python scripts/build_charts.py
python scripts/run_notebooks.py
```

`build_charts.py` rebuilds all 11 charts in `charts/` and copies them to `docs/charts/`. `run_notebooks.py` executes all six notebooks from a clean state and saves the outputs in place. Open `docs/index.html` in a browser for the story site, one chapter per notebook, with all charts.

## The honest limits, read this before you quote a number

- SIA and WSTS count sales. Gartner counts vendor revenue. Their totals are close but not identical, so I never mix them in one calculation.
- Gartner's vendor ranking is calendar 2024 and counts semiconductor revenue only. Company fiscal years end in different months, so a Gartner figure and a company 10-K figure for the "same" year can differ. I label each one.
- The company economics in notebook 04 cover different fiscal years: Nvidia FY2026, TSMC, Broadcom, Intel, and AMD FY2025, ASML FY2024. Nvidia's figures are cross-checked against the filed 10-K in my DCF project. The other five come from secondary summaries of their annual filings, and I flag that in PROVENANCE.md.
- I could not verify a clean public total for semiconductor materials, or a standalone 2024 revenue figure for Applied Materials, in this pass. I do not quote either number. Both gaps are listed in BUILD_REPORT.md.
- Forecasts are labeled as forecasts. The SIA projection of roughly $1 trillion in 2026 is not a fact, and no forecast in this project is presented as one.
- This is a learning portfolio project, not investment advice. It describes an industry. It does not recommend buying or selling any security.

## Files

- `README.md`: this file.
- `BUILD_REPORT.md`: exact inputs, sources, assumptions, verification, and gaps.
- `PROVENANCE.md`: every data source, with the date it was pulled and what it was used for.
- `notebooks/`: 01 to 06, executed, zero errors.
- `charts/`: 11 PNG charts, with copies in `docs/charts/`.
- `docs/index.html`: the story site, one chapter per notebook.
- `data/processed/`: 10 small tidy CSVs, each with a source and a year.
- `scripts/build_charts.py`: rebuilds every chart from the processed data.
- `scripts/run_notebooks.py`: re-executes every notebook from a clean state.
- `requirements.txt`: Python packages needed to run the project.
