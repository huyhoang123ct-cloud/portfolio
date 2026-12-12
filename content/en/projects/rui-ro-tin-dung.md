---
title: Consumer credit risk and loan approval cut-off
headline: Analysing 307,511 public loan applications to choose an approval rate that balances growth and defaults
slug: rui-ro-tin-dung
order: 0
group: ngan-hang
tag: Data analysis · Personal project
tag_style: bank
role: Data Analyst
period: 12/2026
scope: Personal project on the public Home Credit dataset (Kaggle), not Vietnamese data; profit figures are simulated; not deployed
result: Approve **75%** of applications: the default rate among approved applications is **4.60%**, versus 8.11% when approving all, on a test set of 92,221 applications.
cover: assets/img/covers/rui-ro-tin-dung.svg
cover_alt: Line of default rate by approval rate, with a marker at a 75% approval rate
tools: SQL (DuckDB) | Python (pandas, scikit-learn) | Power BI (DAX) | Mermaid
downloads: Data Analyst CV (PDF, Vietnamese)=files/CV_GiapHuyHoang_DA.pdf
ai: AI agents (Claude Code, Codex) wrote the SQL and Python and built dashboard pages 2–3 from work tickets; a separate agent recomputed the results independently to check them. I recomputed the key figures in Excel, set the analysis questions, approved each ticket and result, and built Power BI page 1 myself.
---
## Summary
- **Context.** A consumer finance company needs to know what share of loan applications to approve and which risk signals can be trusted.
- **Role.** Personal project: set the analysis questions, assigned work to AI agents, reviewed the results and chose the proposed approval rate.
- **Result.** Approving about 75% of applications (score cut-off 550) lowers the default rate among approved applications from 8.11% to 4.60% and blocks 57% of bad customers.

## Context
This project follows on from [Digital unsecured lending](du-an/vay-tin-chap-so/). There, the BA role designed the in-app loan process and left the approval cut-off as an assumption. Here, in a data analyst role, the cut-off is chosen from data.

The data is the Home Credit Default Risk dataset on Kaggle: 307,511 applications with known repayment outcomes and an 8.07% default rate. Customers are outside Vietnam and amounts are not in VND. "Default" follows Home Credit's definition, which differs from Vietnam's debt groups 3–5.

## Approach
**1. Data model.** Loaded 8 tables into DuckDB, checked keys, and built one row per application under a data contract.

**2. SQL.** 15 business questions using CTEs and window functions.

**3. Scorecard.** Logistic regression on binned variables. On the test set: AUC 0.75, Gini 0.50; the score distribution is stable across sets (PSI below 0.01).

**4. Cut-off choice.** Simulated profit at 11 approval rates × 13 assumption scenarios (base case: 20% interest, 8% cost of funds, 75% loss given default, 2% operating cost).

**5. Power BI.** A 3-page dashboard. I built page 1 myself; pages 2–3 and the visual design were built with an AI agent; I reconciled the dashboard figures against the SQL results.

## Evidence
![Power BI page 1: 307,511 applications, 8.07% default rate, loan type mix and default rate by income.](assets/img/rui-ro-tin-dung/pbi-trang-1.png)
![Power BI page 2: nine risk drivers; orange bars mark groups above the overall default rate.](assets/img/rui-ro-tin-dung/pbi-trang-2.png)
![Power BI page 3 at a 75% approval rate: 4.60% default rate among approved, simulated profit.](assets/img/rui-ro-tin-dung/pbi-trang-3.png)
![Default rate among approved applications rises as the approval rate widens from 40% to 90%.](assets/img/rui-ro-tin-dung/danh-doi-duyet-no-xau.png)
:::xem-them
![Simulated profit by approval rate, base case, peaking at 75%.](assets/img/rui-ro-tin-dung/loi-nhuan-co-so.png)
![Default rate of the extra applications approved at each step, against the assumed break-even rate.](assets/img/rui-ro-tin-dung/ty-le-xau-bien.png)
:::

## Results
- **Proposed cut-off.** Approve about 75%: simulated profit is about 40% higher than approving all (2.64 billion versus 1.88 billion currency units) and stays positive in 12 of 13 scenarios. The cost: 18,040 good customers (21.3%) are declined.
- **Behavioural signals.** Customers using over 70% of their card limit default at 15.59–18.95%, versus 5.61% for those not using it. Customers with more than half of past applications refused: 15.93%, versus 7.07%.
- **No credit history elsewhere.** These customers default at 10.12%, close to those with past late payments (10.41%), so they should not be treated as clean.
- **Checking AI work.** I designed the verification process: AI wrote the code, a separate agent recomputed the results independently (41 of 41 numbers matched), and I recomputed the key figures myself in Excel. The [log](https://github.com/huyhoang123ct-cloud/credit-risk-scorecard-home-credit/blob/main/docs/nhat-ky-kiem-chung-ai.md) records 8 real errors, such as `NTILE` splitting customers with the same income into two groups.
- **Limits.** Foreign data; the test split is by application ID, with no out-of-time check. Profit is simulated. Results are correlations, not causes. The code was written by AI; I read it and reviewed the results, and did not write it all myself.

Code, management report and verification log: [GitHub](https://github.com/huyhoang123ct-cloud/credit-risk-scorecard-home-credit).

## Lessons and next steps
- **Lesson.** Recomputing AI results a different way found errors that re-reading the code missed, such as a "top 10" query that covered only 16 of 56 variables.
- **Lesson.** The best approval rate depends on the profit assumptions, so a sensitivity table belongs next to the single number.
- **Would do differently.** Split the test set by time if the data had application dates.
- **To learn.** Vietnam's loan classification rules and CIC data; how banks validate scoring models; advanced DAX.
