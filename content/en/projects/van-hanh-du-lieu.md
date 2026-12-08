---
title: Operations and data
headline: Process standardization, data reconciliation, and survey analysis
slug: van-hanh-du-lieu
order: 5
group: upbase
tag: Operations · Data
tag_style: default
role: Process standardization and data reconciliation
org: UpBase, undergraduate thesis
period: 09–12/2026
scope: Livestream operations at UpBase and a survey for an undergraduate thesis
result: Livestream procedure v3.0 was issued in 10/2026, with **6 parties** reconciling data at month-end. SQL reconciled 3 sources. The survey yielded **123 responses**.
cover: assets/img/covers/van-hanh-du-lieu.svg
cover_alt: Month-end reconciliation, SQL comparison across three sources, and survey analysis
tools: Lark Docs, Lark Base | PostgreSQL (read-only SQL) | SPSS
downloads:
ai: AI helped run read-only queries, draft responses, write code for the bulletin, and redraw images. I classified the issues, checked the results, and proposed rules.
---
## Summary
- **Context.** Livestream hours had no common reconciliation cutoff, and figures differed across systems.
- **Role.** I rewrote the procedure, reconciled data using read-only SQL, and conducted the thesis survey.
- **Result.** Procedure v3.0 was issued in 10/2026 with a month-end reconciliation step involving 6 parties. SQL reconciled 3 sources, and the survey yielded 123 valid responses.

## Context
The company has livestream studios in Hanoi and Ho Chi Minh City and works with more than 100 contractors. Brands book livestream hours each month. After each session, hours are reconciled with brands for billing and with contractors for payment.

The scheduling documentation still described old rules, and each party finalized its figures differently.

## Approach
**1. Documenting the live workflow.** Recorded how the system worked on a reference date and documented 5 subprocesses in a shared index. Added acceptance and month-end reconciliation checkpoints involving 6 parties. Accounting agreed to the changes before publication.

**2. Reconciling 3 sources with read-only SQL.** Compared schedules, reporting tables, and session counts from the platform. Identified discrepancies from reports that could be backfilled only once or from additional sessions that had yet to be recorded. Reported progress by region so managers could follow up with the relevant teams.

**3. Classifying feedback.** Grouped feedback into system issues, missing rules, and user errors. Documented exceptions such as overnight shifts as proposals supported by evidence.

**4. Automating the bulletin with AI assistance.** Compared each item with the manually prepared version. Included only items with agreed definitions.

**5. Thesis survey.** Examined which factors influence operations staff's intention to use a new system. Of 151 responses received, 123 met preset criteria. Used SPSS for EFA (exploratory factor analysis) and multiple regression under UTAUT (Unified Theory of Acceptance and Use of Technology). The model covered 4 factors: performance expectancy, effort expectancy, social influence, and facilitating conditions.

## Evidence
![Data sources, synchronization direction, and fields requiring manual entry.](assets/img/van-hanh-du-lieu/nguon-va-dong-bo.png)
![Read-only query reconciling 3 sources and grouping discrepancies by region.](assets/img/van-hanh-du-lieu/sql-doi-chieu.png)
![Month-end reconciliation checkpoint for 6 parties, agreed with Accounting.](assets/img/van-hanh-du-lieu/doi-soat-6-ben.png)
![Multiple regression of 4 UTAUT factors. Only social influence was statistically significant.](assets/img/van-hanh-du-lieu/khao-sat-utaut.png)
:::xem-them
![Shared index of 5 subprocesses and 4 application guides.](assets/img/van-hanh-du-lieu/muc-luc-quy-trinh.png)
![RACI (responsible, accountable, consulted, informed) matrix and approval cycle for monthly bookings.](assets/img/van-hanh-du-lieu/raci-order-thang.png)
![Scheduling rules rewritten to reflect the live system.](assets/img/van-hanh-du-lieu/luat-xep-lich.png)
:::

## Results
- **Procedure.** Livestream procedure v3.0 was issued in 10/2026, with its documents organized in a shared index.
- **Reconciliation.** A query compared 3 sources, and regional progress reports supported management meetings at the start of the month.
- **Bulletin.** A single command generates the bulletin and eliminates manual copying of figures.
- **Survey.** Of the 4 factors, only social influence was statistically significant (beta = 0.431, p < 0.001). The model explained 60.7% of the variance in intention to use the system. Using one questionnaire as the data source may introduce bias.

## Lessons and next steps
- **Lesson.** Documentation needs to reflect how the system worked on a defined date. Recording data sources and synchronization direction helps explain discrepancies.
- **What I would change.** Combine questionnaire responses with actual system usage data to reduce single-source bias.
- **Further learning.** Advanced SQL and data modeling.
