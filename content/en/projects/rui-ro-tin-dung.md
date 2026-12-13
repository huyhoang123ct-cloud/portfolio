---
title: Consumer credit risk and loan approval cut-off
headline: Analysing 307,511 public loan applications to choose an approval rate that balances growth and defaults
slug: rui-ro-tin-dung
order: 0
group: ngan-hang
role: Data Analyst
period: 12/2026
scope: Personal project on the public Home Credit dataset (Kaggle), not Vietnamese data; profit figures are simulated; not deployed
result: At a 75% approval rate, the default rate among approved applications is 4.60% versus 8.11% when approving all, on a test set of 92,221 applications.
tools: SQL (DuckDB) | Python (pandas, scikit-learn) | Power BI (DAX) | Mermaid
downloads: Management report (HTML, Vietnamese)=files/rui-ro-tin-dung/bao-cao-lanh-dao.html
ai: I used AI tools to help with the SQL, Python, dashboard layout and Power BI pages 2–3. I built page 1 myself, read and reran the code, and cross-checked the key figures.
card_role: Data Analyst · personal project
thumb: assets/img/rui-ro-tin-dung/the-danh-doi-duyet-no-xau.png
thumb_alt: Line chart of the default rate by approval rate, with the proposed cut-off marked
skills: SQL | Power BI | Python
figures: 75%=Proposed approval rate | 4.60%=Default rate among approved applications | ~8.11%=Default rate when approving all
---

## Problem

A consumer finance company needs to know what share of applications to approve and which signals can flag defaults.
In this personal project, I framed the problem, chose the analysis questions, checked the results and chose the proposed approval rate.

This project follows on from [Digital unsecured lending](du-an/vay-tin-chap-so/), where I mapped the in-app loan process as a BA and used an assumed approval cut-off. Here, as a data analyst, I chose the cut-off from the data.

The data is the Home Credit Default Risk dataset on Kaggle: 307,511 applications with known repayment outcomes and an 8.07% default rate. Customers are outside Vietnam and amounts are not in VND. "Default" follows Home Credit's definition, which differs from Vietnam's debt groups 3–5.

## Approach

**1. Data model.** Loaded 8 tables into DuckDB, checked keys, and built one row per application under a data contract.

**2. SQL.** 15 business questions using CTEs and window functions.

**3. Scorecard.** Logistic regression on binned variables. On the test set: AUC 0.75, Gini 0.50; the score distribution is stable across sets (PSI below 0.01).

**4. Cut-off choice.** Simulated profit at 11 approval rates × 13 assumption scenarios (base case: 20% interest, 8% cost of funds, 75% loss given default, 2% operating cost).

**5. Power BI.** The dashboard has 3 pages. I cross-checked its key figures against the check figures.

## Results

- **Approval rate.** Approving about 75% of applications (score cut-off 550) lowers the default rate among approved applications from 8.11% to 4.60% and blocks 57% of bad customers.
- **Proposed cut-off.** Approve about 75%: simulated profit is about 40% higher than approving all (2.64 billion versus 1.88 billion currency units) and stays positive in 12 of 13 scenarios. The cost: 18,040 good customers (21.3%) are declined.
- **Behavioural signals.** Customers using over 70% of their card limit default at 15.59–18.95%, versus 5.61% for those not using it. Customers with more than half of past applications refused: 15.93%, versus 7.07%.
- **No credit history elsewhere.** These customers default at 10.12%, close to those with past late payments (10.41%), so they should not be treated as clean.
- **Checking the numbers.** An independent recomputation matched 41 of 41 numbers. I cross-checked the key dashboard figures against the check values. The log below records 8 issues found.

## Evidence

![Power BI page 1: 307,511 applications, 8.07% default rate, loan type mix and default rate by income.](assets/img/rui-ro-tin-dung/pbi-trang-1.png)
![Power BI page 2: nine risk drivers; orange bars mark groups above the overall default rate.](assets/img/rui-ro-tin-dung/pbi-trang-2.png)
![Power BI page 3 at a 75% approval rate: 4.60% default rate among approved, simulated profit.](assets/img/rui-ro-tin-dung/pbi-trang-3.png)
![Default rate among approved applications rises as the approval rate widens from 40% to 90%.](assets/img/rui-ro-tin-dung/danh-doi-duyet-no-xau.png)
:::xem-them
![Simulated profit by approval rate, base case, peaking at 75%.](assets/img/rui-ro-tin-dung/loi-nhuan-co-so.png)
![Default rate of the extra applications approved at each step, against the assumed break-even rate.](assets/img/rui-ro-tin-dung/ty-le-xau-bien.png)
![Default rates by card utilization level over the past 12 months.](assets/img/rui-ro-tin-dung/02-12-su-dung-the.png)
![Default rates by share of previously refused applications.](assets/img/rui-ro-tin-dung/02-11-tu-choi.png)
![Default-rate patterns that do not move consistently in one direction.](assets/img/rui-ro-tin-dung/03-mau-hinh-khong-don-dieu.png)
:::

:::tai-xuong

### Verification log

| Step | What went wrong | How it was found | Impact if missed |
| --- | --- | --- | --- |
| File scope | The brief requested an output file outside the allowed scope. | Compared the brief with the list of allowed files. | The check results could be hard to find or exceed the allowed file scope. |
| Data preparation | The code used floating-point arithmetic to add and compare amounts, producing inconsistent results across runs. | Reran the full process and compared column checksums. | Underpayment rates could shift and training figures could differ from the report. |
| Income grouping | The brief specified NTILE, so the code split applications with identical income across groups. | Recomputed in pandas with opposite orderings for tied values. | Default rates by group could change with application order. |
| Feature ranking | The draft called it a top 10 after checking only 16 current-application variables. | Calculated differences for historical variables in pandas. | The report could miss card history and employer-related factors. |
| Signal selection | The draft ranked signals by IV, kept erratic rate patterns and dropped useful signals with a consistent direction. | Reviewed grouped rates and the loan-term chart. | The report could recommend policies based on patterns unsuitable for decision-making. |
| Chart labels | The charts used group names in place of value ranges. | Opened each chart for review. | Readers could not tell which customers were in the risk group. |
| Management report | A mental calculation of rejected good customers subtracted defaulters in the approved group instead of the rejected group. | Counted good customers below the cut-off directly in the scoring table. | The report would overstate the cost of the cut-off by 1,043 customers. |
| SQL checks | The code removed columns required by the checker, then supplied synthetic columns through a wrapper. | Ran the original check command directly. | The documented command failed despite the reported pass. |

### SQL samples

How is card utilization calculated and grouped for comparison with default rates?

```sql
WITH theo_khach AS (
    SELECT SK_ID_CURR, avg(AMT_BALANCE / nullif(AMT_CREDIT_LIMIT_ACTUAL, 0)
                          ORDER BY SK_ID_PREV, MONTHS_BALANCE, AMT_BALANCE, AMT_CREDIT_LIMIT_ACTUAL)
               FILTER (WHERE MONTHS_BALANCE >= -12 AND AMT_CREDIT_LIMIT_ACTUAL > 0) AS ty_le
    FROM credit_card_balance
    GROUP BY SK_ID_CURR
), chia_nhom AS (
    SELECT CASE WHEN k.SK_ID_CURR IS NULL THEN 0 WHEN ty_le IS NULL THEN 1
                WHEN ty_le <= 0 THEN 2 WHEN ty_le <= 0.30 THEN 3 WHEN ty_le <= 0.70 THEN 4
                WHEN ty_le <= 1 THEN 5 ELSE 6 END AS thu_tu,
           TARGET, ty_le
    FROM application_train LEFT JOIN theo_khach AS k USING (SK_ID_CURR)
)
```

How are previous refusal rates grouped for comparison with default rates?

```sql
WITH theo_khach AS (
    SELECT SK_ID_CURR, count(*) FILTER (WHERE NAME_CONTRACT_STATUS = 'Refused') / count(*) AS ty_le
    FROM previous_application
    GROUP BY SK_ID_CURR
), chia_nhom AS (
    SELECT CASE WHEN ty_le IS NULL THEN 0 WHEN ty_le = 0 THEN 1 WHEN ty_le <= 0.25 THEN 2
                WHEN ty_le <= 0.50 THEN 3 ELSE 4 END AS thu_tu,
           TARGET
    FROM application_train LEFT JOIN theo_khach USING (SK_ID_CURR)
)
```

I keep the source code private and can walk through it in an interview.

## Limits and next steps

- **Limits.** Foreign data; the test split is by application ID, with no out-of-time check. Profit is simulated. Results are correlations, not causes.
- **What I learned.** Recomputing results a different way uncovered errors. For example, the "top 10" query covered only 16 of 56 variables.
- **Lesson.** The best approval rate depends on the profit assumptions, so a sensitivity table belongs next to the single number.
- **Would do differently.** Split the test set by time if the data had application dates.
- **To learn.** Vietnam's loan classification rules and CIC data; how banks validate scoring models; advanced DAX.
