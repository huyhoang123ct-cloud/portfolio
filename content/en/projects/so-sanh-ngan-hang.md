---
title: What drives MB's ROE?
headline: Comparing MB with 4 banks using 2021-2025 financial statements
slug: so-sanh-ngan-hang
order: 3
group: ngan-hang
role: Business Analyst
org: Personal project
period: 12/2026
scope: Personal analysis exercise using publicly available audited financial statements
result: Decomposed ROE for 5 banks over 2021-2025 in Excel, recalculated it in SQL, and built a web dashboard with filters.
tools: Excel (formulas, charts) | SQL (SQLite) | Web dashboard (Chart.js) | Python | Consolidated financial statements
downloads: Memo (Word)=files/so-sanh-ngan-hang/memo.docx | Open web dashboard=files/so-sanh-ngan-hang/dashboard/index.html
ai: I used AI tools to help read reports, write code and draft content. I set the calculation conventions, cross-checked each figure and interpreted the results.
card_role: Financial analysis · personal project
thumb: assets/img/so-sanh-ngan-hang/dashboard-web.png
thumb_alt: Web dashboard comparing bank metrics with filters and charts by year
skills: Excel | SQL (SQLite) | Web dashboard
figures: 23.5%=MB’s average ROE | 10.2×=MB’s average leverage
---

## Problem

This personal analysis exercise explored the drivers of MB's ROE (return on equity) relative to Vietcombank, Techcombank, ACB, and VPBank in 2021-2025.

I reconciled the data, decomposed ROE in Excel, recalculated it in SQL, and built a dashboard for this personal project.

Personal analysis exercise based on public data; not an assessment or investment recommendation.

The aim was to practice reading bank financial statements. The analysis uses public disclosures and contains no internal data.

## Approach

**1. Source tracking.** Recorded the document, page, and link for nearly 20 line items per bank per year. Of 125 comparisons for 2021-2025, 25 differed because of restatements. The analysis uses the latest reported figures.

**2. Calculation conventions.** ROE uses profit and equity attributable to the parent bank's shareholders. Averages use opening and closing balances. CAR (capital adequacy ratio) is blank for years where no figure was found.

**3. ROE decomposition in Excel.** Broke ROE down into net interest income divided by average total assets (a proxy for NIM, or net interest margin), noninterest income, expenses, provisions, taxes, and leverage. A check column compares the decomposed ROE with the direct calculation.

**4. Recalculation in SQL.** Used the same source figures to recalculate the metrics, including the NIM proxy, ROE, and the components of ROA (return on assets). All 10 checked figures matched Excel.

## Results

- **MB’s ROE.** MB had the highest average ROE in the group in 2021-2025, at 23.5%. Income margin on assets and leverage were the main contributors.

| 2021-2025 average | MB | Techcombank | ACB |
| --- | --- | --- | --- |
| ROA | 2.37% | 2.80% | 2.12% |
| Leverage | 10.2× | 6.4× | 10.8× |
| ROE | 23.5% | 17.6% | 22.9% |

- **2021-2025 averages.** Techcombank had a higher ROA than MB. Leverage of 10.2× contributed to MB's higher ROE. MB's provision expense was 1.06% of average assets, the second-highest in the group.
- **Metrics to monitor.** In 2025, MB's loans increased by 39.6% and customer deposits by 29.0%. Nonperforming loan coverage fell from 268% in 2021 to 94% in 2025. The 2025 CAR also warrants monitoring. The metrics use MB's consolidated figures, excluding MBV.
- **Deliverables.** An Excel workbook with 5 sheets, annotated SQL, a web dashboard, a 2-page memo, a source register, and a reconciliation table.

Sources include 2021-2025 audited consolidated financial statements for 5 banks and annual reports for CAR. I calculated the ratios for this exercise.

## Evidence

![Formula-based ROE breakdown with a validation column, shown for 3 banks.](assets/img/so-sanh-ngan-hang/excel-tach-roe.png)
![SQL recalculation of the metrics, with 10 results checked against Excel.](assets/img/so-sanh-ngan-hang/sql-doi-chieu.png)
![Source register showing the source page for each figure and retaining original values for reconciliation.](assets/img/so-sanh-ngan-hang/nguon-doi-chieu.png)
![Excel dashboard with 8 charts comparing banks over 2021-2025.](assets/img/so-sanh-ngan-hang/dashboard-excel.png)

:::nhung Web dashboard with filters for bank, individual year, or 2021-2025 average=files/so-sanh-ngan-hang/dashboard/index.html

### SQL samples

How are the average ROE, ROA, and leverage retrieved for each bank?

```sql
SELECT n.ten, b.ma, b.roe, b.roa, b.don_bay
FROM v_binh_quan_5_nam AS b
JOIN ngan_hang AS n USING (ma)
ORDER BY n.thu_tu;
```

How are ROE and the other bank metrics calculated?

```sql
CREATE VIEW v_chi_so AS
SELECT ma, nam,
    thu_nhap_lai_thuan / tong_tai_san_bq AS nim,
    chi_phi_hd / toi AS cir,
    lnst / tong_tai_san_bq AS roa,
    lnst_me / von_csh_me_bq AS roe,
    no_xau / cho_vay_gop AS ty_le_no_xau,
    du_phong_cho_vay / no_xau AS bao_phu_no_xau,
    chi_phi_du_phong / cho_vay_gop_bq AS chi_phi_tin_dung,
    cho_vay_gop / cho_vay_gop_dau_ky - 1 AS tang_truong_cho_vay,
    tien_gui_kh / tien_gui_kh_dau_ky - 1 AS tang_truong_tien_gui
FROM v_binh_quan;
```

## Limits and next steps

- **Limits.** A risk assessment would require additional information on each bank's loan mix and strategy.
- **What I learned.** Comparisons require consistent formulas and reporting scope. Keeping both the originally reported and restated figures makes them easier to trace.
- **What I would change.** Add asset quality by loan classification and loan portfolio mix before interpreting provision expenses.
- **Further learning.** Basel capital standards, CAR interpretation, financial statement notes, and Power BI dashboard development.
