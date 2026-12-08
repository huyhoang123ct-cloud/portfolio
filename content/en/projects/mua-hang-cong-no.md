---
title: Purchasing and accounts payable
headline: Reviewing purchasing specifications for credit limits and multilevel approvals
slug: mua-hang-cong-no
order: 3
group: upbase
tag: Credit limits · Multilevel approvals
tag_style: bank
role: Business Analyst
org: UpBase
period: 11/2026
scope: Requirements specification before development of the purchasing system
result: Identified **about 10 discrepancies** between documentation and the existing system before development, including possible double-counting of payables that could trigger false credit limit alerts.
cover: assets/img/covers/mua-hang-cong-no.svg
cover_alt: Multilevel approval flow and payable balance checks against credit limits
tools: Lark Base | Lark Docs, Sheets | Lark Whiteboard | HTML wireframe
downloads:
ai: AI (Claude Code, Codex) helped review documentation, draft the consolidated summary, build the wireframe, and redraw the images. I reviewed the sources and finalized the discrepancies and recommendations.
---
## Summary
- **Context.** Purchasing process documents had yet to be checked against live data before development.
- **Role.** As Business Analyst, I reconciled the sources, wrote specifications, and designed the approval flow, permissions, and wireframe.
- **Result.** Identified about 10 discrepancies between the documentation and the existing system before development, including a possible issue with the payable balance calculation.

## Context
For outright purchases, the company carries the inventory and the payable. Each delivery increases the payable balance within a credit limit granted by the brand. The review covered whether the planning, ordering, and payment documentation was ready for development.

## Approach
**1. Source review.** Read three source documents, their comments, and five linked diagrams. Compared them with the live data structure using read-only access. The consolidated document tracks the review status of each source.

**2. Possible double-counting.** Each item row stores the full order value, so summing rows counts the same balance repeatedly. Reported the suspected issue and proposed separating the order header from the line items. The finding still needs validation against the data.

| Storage design | Order | Line items | Calculated payable balance |
|---|---|---|---|
| Current | 1 order worth 100 | 3 rows, each recording 100 | 300 |
| Proposed | Order header records 100 | 3 rows with values of 40, 35, and 25 | 100 |

Figures are illustrative and use arbitrary units.

**3. Proposed control sequence.** Based on Finance's comments, proposed checking the credit limit and stock before placing an order, then reconciling the cost of goods against the invoice.

:::truoc-sau
![Before: The credit limit is checked after ordering. An order may be canceled if it exceeds the limit.](assets/img/mua-hang-cong-no/truoc-kiem-sau.png)
![After: The credit limit and stock are checked before ordering, and costs are then reconciled against the invoice.](assets/img/mua-hang-cong-no/sau-kiem-truoc.png)
:::

**4. Specifications and wireframe.** Specified 59 features, the multilevel approval flow, and permissions by role. A rejection must return the request with a reason. Repeated submissions of the same request must create a single order. The wireframe has 8 sections and went through several rounds of feedback.

## Evidence
![Three-stage approval flow with proposed controls before ordering and during invoice reconciliation.](assets/img/mua-hang-cong-no/chuoi-duyet.png)
![Data flow between Lark Base and the inventory system, with a control to prevent duplicate orders.](assets/img/mua-hang-cong-no/luong-tich-hop.png)
![Permissions matrix showing who can create, approve, and view requests at each step.](assets/img/mua-hang-cong-no/ma-tran-phan-quyen.png)
:::xem-them
![Quarterly planning wireframe showing item-level figures, budget, and pending brand approval.](assets/img/mua-hang-cong-no/wireframe-ke-hoach-quy.png)
![Monthly planning wireframe for splitting purchase quantities into batches and flagging unallocated quantities.](assets/img/mua-hang-cong-no/wireframe-chia-dot.png)
![Consolidated source document with a review status column for each source.](assets/img/mua-hang-cong-no/tai-lieu-nguon.png)
:::

## Results
- **Source documentation.** Consolidated three documents and several separate diagrams into one document specifying 59 features.
- **Discrepancies.** Flagged about 10 discrepancies and open items, including conflicts between documents, differences from live data, a suspected calculation issue, and missing integration details.
- **Limits.** The proposed order structure was submitted and remains unimplemented. The suspected balance issue still needs validation against the data. Evidence images are redrawings of internal documents.

## Lessons and next steps
- **Lesson.** Document comments can contain business rules missing from process diagrams.
- **What I would change.** Validate the finding against the data and finalize the purchase order structure before detailing the screens.
- **Further learning.** Accounts payable accounting and cost-of-goods reconciliation.
