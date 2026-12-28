
# Blinkit Delivery SLA Diagnostic

**BITSoM – Business Analytics with Gen & Agentic AI Capstone Project**

## 1. Project Overview

This project analyses why the 10-minute delivery promise is not consistently achieved in a synthetic quick-commerce dataset representing Blinkit operations across Mumbai and Bengaluru.

The analysis identifies delivery bottlenecks, tests whether observed differences are statistically meaningful, uses multiple linear regression to study delivery-time drivers, and recommends three operational improvements.

The dataset is entirely synthetic. It does not represent actual Blinkit orders, dark stores, riders or operational performance.

## 2. Business Questions

1. Can the order dataset be trusted after cleaning?
2. Which clusters, time bands and product categories experience the weakest delivery performance?
3. Which factors are associated with delivery time?
4. Which three operational improvements should management prioritise?
5. How can an AI-assisted insight assistant support evidence-based decisions?

## 3. Repository Structure

- `generate_data.py` – Generates the synthetic order dataset.
- `helpers.py` – Provides reusable data and statistical functions.
- `code/` – Contains the three analytical Python scripts.
- `outputs/` – Contains calculated results and CSV tables.
- `docs/` – Contains the KPI tree, data dictionary, findings, chart specifications and executive memo.
- `agent/` – Contains the AI assistant specification, grounding pack, recorded AI runs and verification log.

## 4. Installation and Execution

Python 3.9 or newer is required.

Install dependencies:

    pip install -r requirements.txt

Run all scripts from the repository root, in the following order:

    python3 generate_data.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

The generator creates `data/orders_raw.csv`. This folder is intentionally excluded from the repository because it can be regenerated.

## 5. Dataset Fingerprint

The generated dataset must match these reference values:

    orders_raw.csv rows = 9060
    sum of items = 37016
    sum of store_id = 59229

## 6. Data Cleaning Decisions

- Exact duplicate rows are removed because identical repeated records should not count as separate orders. The first occurrence is retained.
- Missing delivery times are counted and then dropped because the actual delivery duration cannot reliably be inferred.
- Impossible delivery times above 90 minutes are counted and replaced with the median of valid delivery-time observations.
- Impossible distances above 10 km are counted and replaced with the median of valid distance observations.
- Both replacement medians are calculated on the de-duplicated dataset before any impossible values are replaced.
- Cluster and category spellings are standardised so that inconsistent text does not create separate analytical groups.
- The on-time SLA is defined as `delivery_min <= 10`, meaning an order taking exactly 10 minutes qualifies.
- A separate strict KPI uses `delivery_min < 10` to show the effect of the boundary definition.

These rules are applied in the specified order.

## 7. Main Analytical Findings

The analysis identifies three major bottlenecks:

- Andheri – Evening
- Koramangala – Evening
- Whitefield – Lunch

The final regression model explains approximately 67.90% of the variation in delivery time.

The analysis also evaluates delivery-radius optimisation, evening rider capacity and improved Fruits & Vegetables picking.

All numerical findings are available in the relevant files under `outputs/`.

## 8. AI Assistance and Accountability

An AI assistant was used to support code drafting, debugging, explanations of Python and statistical concepts, and preparation of analytical documentation.

AI assistance was used across the data-cleaning, bottleneck-analysis, regression and documentation stages.

Two additional AI assistant runs were conducted for Part D: an unguided baseline run and a guided run using an agent specification and grounding pack.

The AI-generated outputs were checked against the project's calculated results. Unsupported statements and limitations were documented in `agent/verification_log.md`.

The submitted scripts were executed to generate the committed numerical outputs. Final responsibility for verifying the calculations, interpreting results and making recommendations remains with the student.

## 9. Important Limitations

- The dataset is synthetic and represents only four weeks.
- Statistical associations do not establish causation.
- Regression estimates are model-based and do not guarantee actual operational savings.
- The analysis does not include all possible factors, such as actual traffic conditions, weather or store-level capacity.
- Operational recommendations should be validated through controlled experiments before implementation.

## 10. Conclusion

The project demonstrates how data cleaning, KPI analysis, statistical testing, regression and AI governance can support operational decision-making.

The main recommendation is to address high-pressure delivery locations and time periods while monitoring customer coverage, service quality, rider safety and operational feasibility.
