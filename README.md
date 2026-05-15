# Project Basket (Inflation Meter)

A personal inflation calculator that shows how India's official CPI applies to *your* household, based on how you actually spend.

## The idea

Official inflation reports a single number for everyone (3.48% in April 2026). Your real inflation depends on what *you* spend on. A household that buys gold sees a wildly different rate from one that doesn't, because Personal Care is inflating at 17.66% year-on-year. This app re-weights official CPI category inflation by your actual spending mix and shows the gap.

## How it works

1. Pick spending ranges across 12 categories (or enter exact amounts)
2. App computes a weighted-average inflation rate using your spending shares and the official April 2026 category-level inflation rates
3. Compares your rate to the official 3.48% headline, contextualises your household against HCES quintiles, and surfaces which category is driving the gap

## Data sources

- **CPI inflation rates and weights:** MoSPI CPI 2024 series (Base 2024=100), April 2026 press release dated 12 May 2026
- **Household positioning:** HCES 2022-23 MPCE fractiles, scaled by ~9% for 2023-24 trends, with ~4.4-person household and 65/35 rural/urban population weights

## Methodology check

Reconstructing the headline CPI from category weights × category inflation rates yields 3.45%, vs the official 3.48%. The 0.03 pp gap is within rounding tolerance, confirming the data is internally consistent.

## Known simplifications

- EMI is treated as housing expenditure (official CPI uses imputed rent for homeowners)
- Books are grouped with Education in the user form (COICOP 2018 classifies them separately)
- Personal Care is a broad COICOP division that includes jewelry, financial services, and life/general insurance, the 17.66% reading is gold-price-driven
- Quintile boundaries are scaled from HCES 2022-23 with a uniform uplift; the actual 2023-24 fractile growth was non-uniform but within ~10% of the uniform-uplift figures

## Stack

Streamlit, Python, hosted on Replit. Built with Replit Agent. All product decisions, data sourcing, methodology choices, and category design by me; implementation co-developed with the agent.

## Author

Jatin Chutani 
