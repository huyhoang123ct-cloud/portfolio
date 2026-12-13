---
title: QR payments and automated reconciliation
headline: Business analysis of bank-connected payment collection for small and medium-sized businesses
slug: doi-soat-qr
order: 1
group: ngan-hang
role: Business Analyst
period: 12/2026
scope: Personal project; the accounting software, bank connection hub, and data are hypothetical; not deployed
result: SQL auto-matched 187 of 242 transactions (77.3%) on simulated data.
tools: BPMN 2.0 (bpmn.io) | PlantUML | OpenAPI 3 | Postman | dbdiagram (DBML) | SQL (SQLite) | Excel | Word | Jira | Confluence
downloads: BRS (Word, Vietnamese)=files/doi-soat-qr/brs.docx | Matching rules (Excel)=files/doi-soat-qr/quy-tac-khop.xlsx | OpenAPI (YAML)=files/doi-soat-qr/openapi.yaml | Postman collection (JSON)=files/doi-soat-qr/doi-soat-qr.postman_collection.json | UAT test cases (Excel)=files/doi-soat-qr/uat-test-cases.xlsx | Screen prototype=files/doi-soat-qr/man-hinh/index.html
ai: AI (Claude Code, Codex) generated the sample data, SQL queries, API specification, diagrams, and screen prototype from the specification. I chose the topic, approved the matching rules and the AI confidence threshold, and cross-checked the results.
card_role: Business Analyst · personal project
thumb: assets/img/doi-soat-qr/man-2-hang-cho.png
thumb_alt: Transaction exception queue showing reason codes and confidence in suggested matches
skills: BPMN | OpenAPI | Postman | SQL (SQLite)
figures: 77.3%=Simulated transactions auto-matched | 55=Transactions routed to the exception queue | 38=UAT test cases
---

## Problem

Small and medium-sized businesses receive bank transfers for invoices. Accountants then download bank statements and match each line against the receivables ledger by hand.
In this personal project, I wrote the BRS (business requirements specification), matching rules, API specification, backlog, and UAT (user acceptance testing) scenarios.

The project assumes accounting software that receives balance-change notifications (webhooks) from a bank connection hub. The software matches each payment to an invoice, posts a receipt, and routes unmatched transactions to a queue. All data is simulated, and the market review uses only public sources.

## Approach

**1. Review the market.** Compared 4 groups of existing solutions and proposed 5 improvements, each with its trade-offs.

**2. Fix shared codes first.** One shared specification holds the statuses, 9 matching scenarios, 4 exception codes, and 14 API error codes used by every document.

**3. Model the process.** Drew four BPMN (Business Process Model and Notation) diagrams that validate against the BPMN 2.0 schema.


**4. Specify the integration.** A sequence diagram covers webhook retries and an idempotency key, which ensures a transaction is posted only once. The OpenAPI 3 specification has 5 APIs with HMAC signatures. The Postman collection passed 96/96 checks on a mock server.

**5. Test the rules in SQL.** Generated 200 invoices and 250 webhook events covering all 9 scenarios, including partial payments, overpayments, and refunds.

**6. Try AI match suggestions.** Scored 30 transactions with invalid payment references. Chose a 0.9 threshold because it produced no wrong suggestions; other cases go to a reviewer.

## Results

- **Auto-matching.** On 242 simulated transactions, the rules auto-matched 187 (77.3%). The remaining 55 went to the exception queue.
- **Documents.** The BRS has 24 requirements (17 functional and 7 non-functional), 8 business rules, and a traceability matrix to stories and test cases.
- **Backlog and UAT.** 4 epics and 18 user stories in Jira; 38 UAT test cases cover every story and matching scenario.
- **Verification.** SQL classified all 242 simulated transactions as the rules table specifies.

## Evidence

![BPMN diagram of the new flow: create a dynamic QR code, receive the webhook, check duplicates, match, and post a receipt.](assets/img/doi-soat-qr/to-be-cap-1.png)
![Sequence diagram: webhook signature, retries, duplicate blocking, and end-of-day reconciliation.](assets/img/doi-soat-qr/tuan-tu.png)
![Exception queue screen: reason code, age in hours, and AI suggestion with confidence (labels in Vietnamese).](assets/img/doi-soat-qr/man-2-hang-cho.png)
![SQL results on simulated data: 187 of 242 transactions (77.3%) auto-matched (labels in Vietnamese).](assets/img/doi-soat-qr/ket-qua-sql.png)
:::xem-them
![AI match-suggestion thresholds: at 0.9, 13 correct and 0 wrong suggestions (labels in Vietnamese).](assets/img/doi-soat-qr/nguong-ai.png)
![BPMN exception handling with chief accountant approval.](assets/img/doi-soat-qr/to-be-cap-2-ngoai-le.png)
![BPMN current process: manual statement matching.](assets/img/doi-soat-qr/as-is-cap-1.png)
![ERD with 12 tables.](assets/img/doi-soat-qr/erd.png)
![Manual matching screen with AI suggestions.](assets/img/doi-soat-qr/man-3-khop-thu-cong.png)
![Reconciliation report screen, simulated data.](assets/img/doi-soat-qr/man-4-bao-cao.png)
![Backlog in the project's personal Jira.](assets/img/doi-soat-qr/jira-backlog.png)
![Sprint board in the personal Jira.](assets/img/doi-soat-qr/jira-board.png)
![BRS page in a personal Confluence space.](assets/img/doi-soat-qr/confluence-brs.png)
:::

## Limits and next steps

- **Limits.** The data is self-generated, so the match rate only illustrates how to measure it. Some legal points still need review. They have yet to be run on a live system.
- **Lesson.** Fixing status and error codes before writing kept the BRS, API, SQL, and test cases consistent.
- **What I would change.** Ask receivables accountants how they match statements before modeling the current process.
- **Further learning.** API and webhook security, QR and interbank payment standards in Vietnam, receivables accounting and electronic accounting vouchers, and ISO 20022.
