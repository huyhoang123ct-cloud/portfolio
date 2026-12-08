---
title: Campaign Hub
headline: Web application for campaign approvals and tracking
slug: campaign-hub
order: 5
group: upbase
tag: Change control
tag_style: default
role: Product Owner and Business Analyst
org: UpBase
period: 09–12/2026
scope: Process standardization through pilot readiness and handover
result: Ready for a pilot with **4 brands** and handed over. All **approximately 120 changes** went through approval, with no data loss incidents.
cover: assets/img/covers/campaign-hub.svg
cover_alt: Campaign tracking steps from registration through reporting
tools: Lark Docs | GitHub | Supabase (PostgreSQL) | Vercel | Claude Code, Codex
downloads:
ai: AI agents (Claude Code, Codex) wrote the code from task briefs I wrote. Another agent reviewed the work independently. I set the scope, finalized the specifications, and approved each change before it was applied.
---
## Summary
- **Context.** Teams tracked campaigns for multiple brands across separate spreadsheets. Team leads had difficulty spotting delays, and anyone with a link could see all the data.
- **Role.** As Product Owner and BA, I standardized the process, wrote specifications, set the scope, and approved each change.
- **Result.** The application was ready for a pilot with 4 brands and handed over. All approximately 120 changes went through approval, with no data loss incidents.

## Context
Each campaign requires 4–5 teams to coordinate from registration through reporting. The workflow was spread across a legacy Lark Base registration system and several spreadsheets. Team leads had to read lengthy reports to identify overdue work.

:::truoc-sau
![Before: Separate spreadsheets and lengthy reports for tracking overdue work.](assets/img/campaign-hub/truoc-bang-tinh.png)
![After: A shared application with role-based access.](assets/img/campaign-hub/sau-mot-app.png)
:::

## Approach
**1. Process standardization.** Wrote requirements, specifications, and acceptance criteria using team documentation and templates. Team leads approved each stage. The workflow spans 7 stages and 13 campaign types, with a library of 266 tasks that generates checklists at kickoff.

**2. Approval and return rules.** Team leads and designated owners could send a campaign back one step at a time and had to record a reason. An active campaign could only be paused or canceled.

**3. Access testing for 6 roles.** Specified database-level access controls. Tested read, create, update, and delete permissions using an account assigned to each role.

**4. Change control.** Every database change had a rollback plan and was tested in a transaction that was always rolled back. Test and production shared a database, so each command required approval before execution.

**5. Pilot scope.** Kept checklists, approvals, and tabular data entry in scope. Deferred automated dashboards and sales data until after the pilot. The screens used sample figures pending data approval.

## Evidence
![Return rules showing who can send a campaign back, how many steps they can go back, and when a reason is required.](assets/img/campaign-hub/luong-duyet.png)
![Access test matrix comparing actual and expected results for accounts assigned to each role.](assets/img/campaign-hub/ma-tran-quyen.png)
![Database change control with rollback, independent review, and approval before each command is applied.](assets/img/campaign-hub/kiem-soat-thay-doi-db.png)
:::xem-them
![Roadmap showing approval criteria at each stage.](assets/img/campaign-hub/lo-trinh-cong-duyet.png)
![Post-pilot dashboard wireframe for team leads, comparing actual and planned values by metric.](assets/img/campaign-hub/wireframe-bang-lead.png)
![Documentation structure covering requirements, specifications, task briefs, trials, and handover.](assets/img/campaign-hub/bo-tai-lieu.png)
:::

## Results
- **Application.** The registration-to-reporting workflow runs in production and is ready for a pilot with 4 brands.
- **Changes.** About 120 code changes and nearly 50 database changes went through the same approval step, with no data loss incidents.
- **Backup.** A test restore matched the row counts and contents of every original table.
- **Handover.** Delivered documentation on risks, architecture, and daily operations. Evidence images are redrawings with sample figures. The original screenshots contain internal data.

## Lessons and next steps
- **Lesson.** Independent review caught most access-control issues. Documenting the rules in task briefs helps AI agents apply them consistently.
- **What I would change.** Separate test and production databases from the start to reduce reliance on command-by-command approval.
- **Further learning.** Test and production environment management and basic test automation.
