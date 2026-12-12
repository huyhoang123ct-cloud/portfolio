---
title: Digital unsecured lending
headline: Analysis and proposed unsecured lending flow for a banking app
slug: vay-tin-chap-so
order: 2
group: ngan-hang
tag: Banking · Personal project
tag_style: bank
role: Business Analyst
period: 12/2026
scope: Personal project based on public sources for the customer journey and assumptions for internal processing
org:
result: Process diagrams, a BRD with **22 functional requirements**, **15 user stories** in Jira, and **30 UAT test cases**. The tests have yet to be run in a live environment.
cover: assets/img/covers/vay-tin-chap-so.svg
cover_alt: Loan request screen and four-step progress indicator
tools: BPMN 2.0 (bpmn.io) | draw.io | Jira | Confluence | Word | Excel
downloads: BRD (Word)=files/vay-tin-chap-so/brd.docx | Slide deck (PowerPoint)=files/vay-tin-chap-so/deck.pptx
ai: AI (Claude, Codex) helped draft documents and build the wireframe and slide deck from the specifications. I set the scope, decided on the trade-offs, and approved each deliverable.
---
## Summary
- **Context.** A business analysis exercise covering an unsecured loan entirely in-app, from opening the Loans section to receiving the funds.
- **Role.** In this personal project, I analyzed the process, wrote the BRD (business requirements document), built the Jira backlog and wireframe, and designed the test suite.
- **Result.** Each requirement is traceable to a user story, a test case, and a metric. The tests have yet to be run in a live environment.

## Context
The project covers four skills commonly listed in bank BA job postings: requirements analysis, process modeling, testing, and Agile delivery.

The customer journey was reconstructed from public guidance for the MB and VPBank apps, from a customer's perspective and without internal data. The internal process was designed for a hypothetical Bank X and covers credit scoring, underwriting, checks with CIC (National Credit Information Center), and disbursement.

The approval cut-off in this project is an assumption. The [consumer credit risk](du-an/rui-ro-tin-dung/) project uses public data to choose that cut-off from a data analyst's side.

## Approach
**1. Current process.** Reconstructed 13 steps from five public guides and flagged gaps in the sources. Identified 9 opportunities for improvement from a customer's perspective. Each includes a reason a bank might keep its current approach, since many steps manage risk.

**2. Proposed process.** Modeled 9 changes in BPMN 2.0 (Business Process Model and Notation) using the same pools and lanes as the current process for step-by-step comparison. Documented each trade-off. Showing a preliminary credit limit early, for example, could lead customers to interpret it as a lending commitment.

**3. Requirements and backlog.** The BRD contains 22 functional requirements, 20 nonfunctional requirements, 17 business rules, and 15 metrics. Organized the requirements into 15 user stories (requirements written from the user's perspective with acceptance criteria), added them to Jira, and planned Sprint 1.

**4. Wireframe and testing.** Built a clickable wireframe with 8 screens, each with loading and error states. Designed 30 UAT (user acceptance testing) test cases covering all 15 stories, including 13 failure paths such as an incorrect OTP (one-time password) or no response from CIC.

## Evidence
:::truoc-sau
![Before: Level 1 BPMN of the current process; assumed steps are dashed.](assets/img/vay-tin-chap-so/bpmn-l1-hien-tai.png)
![After: Level 1 BPMN of the proposed process; numbered labels mark 9 changes.](assets/img/vay-tin-chap-so/bpmn-l1-moi.png)
:::

:::truoc-sau
![Before: Current customer journey; red numbers mark points where customers may get stuck.](assets/img/vay-tin-chap-so/hanh-trinh-hien-tai.png)
![After: Proposed customer journey; gold numbers mark changes.](assets/img/vay-tin-chap-so/hanh-trinh-moi.png)
:::
:::xem-them
![Level 2 BPMN diagram of underwriting, including the CIC check and the overdue alert.](assets/img/vay-tin-chap-so/bpmn-l2-tham-dinh.png)
![Level 2 BPMN diagram of loan creation and disbursement.](assets/img/vay-tin-chap-so/bpmn-l2-giai-ngan.png)
![Jira user story with acceptance criteria and a link to the business requirement.](assets/img/vay-tin-chap-so/jira-story.png)
![Information screen specification showing which data is already available and what the customer must provide.](assets/img/vay-tin-chap-so/wireframe-dong-y.png)
![Requirements list and approval status in BRD version 1.2 on Confluence.](assets/img/vay-tin-chap-so/confluence-brd.png)
:::

## Results
- **Deliverables.** Process diagrams, a BRD (Word and Confluence), a Jira backlog, an 8-screen wireframe, 30 test cases, and a 10-slide deck.
- **Limits.** The current process draws only on public sources. Thresholds and metric targets are assumptions. The test suite has yet to be run.

## Lessons and next steps
- **Lesson.** Documenting trade-offs for each proposal helps reviewers weigh benefits and risks.
- **Lesson.** Gaps in public sources should be recorded as questions for a live project.
- **What I would change.** Speak with people who have borrowed through the app before finalizing proposed improvements, so the analysis reflects both firsthand accounts and public guides.
- **Further learning.** Current consumer lending and eKYC (electronic know-your-customer) regulations and the use of live data to measure customer drop-off at each step.
