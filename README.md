[README.md](https://github.com/user-attachments/files/28873494/README.md)
# 📊 AttriLens — HR & Employee Attrition Analysis

> A multi-page Power BI dashboard that transforms raw HR data into actionable attrition intelligence across four analytical lenses: Overview, Employee Demographics, Job & Satisfaction, and Compensation & Risk.

---

## 🧭 Dashboard Pages

### 1. Attrition Overview
The executive summary page. Tracks headline KPIs and shows where attrition is concentrated across departments, experience bands, and time.

| KPI | Value |
|---|---|
| Total Headcount | 1,470 |
| Attrition Count | 237 |
| Active Employees | 1,233 |
| Overall Attrition Rate | **16%** |

**Key Findings:**
- New hires exit fastest — 85 employees left within their first year, the highest of any experience group, pointing to a broken onboarding experience
- R&D leads all departments in attrition, contributing the highest exit count and taking critical knowledge with it

---

### 2. Employee Demographics
Breaks down attrition by age group, gender, marital status, and education field to identify which employee profiles are most at risk.

| Metric | Value |
|---|---|
| Avg Age | 36.92 |
| Avg Commute Distance | 9.19 |
| Avg Companies Worked | 2.69 |
| Avg Working Years | 11.28 |

**Key Findings:**
- Single employees have the highest attrition rate (0.26) — more than double that of married (0.12) and divorced (0.10) employees
- Male employees account for 53% of attrition; HR graduates (26%) and Technical Degree holders (24%) are the highest-risk education groups

---

### 3. Job & Satisfaction
Examines how job satisfaction, work-life balance, business travel, and training frequency relate to attrition patterns.

| Metric | Value |
|---|---|
| Avg Training Times | 2.80 |
| Avg Job Satisfaction | 2.7 (High) |
| Avg Overtime Percentage | 5.51 |
| Avg Work-Life Balance | 2.8 (Better) |

**Key Findings:**
- Employees rated "Better" for work-life balance still account for 127 exits — the highest of any rating — proving balance alone does not drive retention
- Rare business travellers drive 66% of all attrition (156 of 237 exits), indicating that burnout is rooted in daily work conditions, not travel

---

### 4. Compensation & Risk
Connects income bands, department risk, and job roles to surface where financial and structural vulnerabilities are highest.

| Metric | Value |
|---|---|
| Avg Monthly Income | $6,500 |
| Avg Tenure | 7.01 years |
| Avg Experience | 7.01 years |
| High-Risk Employees | **106** |

**Key Findings:**
- Attrition is heaviest in the lowest pay bands (below $3K and $3K–$5K), confirming compensation is the most underleveraged retention tool
- R&D accounts for 56.1% of all exits, and 106 employees are currently flagged as high-risk — the crisis is already in motion

---

## 🔽 Filters Available (All Pages)

- Department
- Gender
- Experience Band
- Designation
- Business Travel
- Year Group
- Marital Status
- Education / Education Field
- Job Satisfaction
- Work-Life Balance
- Performance Rating
- Attrition Status

---

## 🛠️ Tools Used

| Tool | Purpose |
|---|---|
| Power BI Desktop | Dashboard development and publishing |
| DAX | Custom measures, KPI calculations, attrition rate logic |
| Power Query | Data cleaning and transformation |

---

## 📁 File Structure

```
HR & EMPLOYEE ATTRITION ANALYSIS/
├── AttriLens.pbix           # Main Power BI report file
├── data/
│   └── hr_data.csv          # Source dataset (anonymized)
├── assets/
│   └── screenshots/         # Dashboard page previews
│       ├── overview.png
│       ├── demographics.png
│       ├── job_satisfaction.png
│       └── compensation_risk.png
└── README.md                # This file
```

---

## 🚀 How to Open

1. Download and install [Power BI Desktop](https://powerbi.microsoft.com/desktop) (free)
2. Clone or download this repository
3. Open `AttriLens.pbix` in Power BI Desktop
4. If prompted, refresh the data connection pointing to `data/hr_data.csv`
5. Use the slicers on each page to explore specific segments

---

## ⚠️ Data Privacy Notice

This report uses **anonymized/synthetic HR data** for demonstration purposes. No real employee personally identifiable information (PII) is included in this repository. If adapting for internal use, ensure compliance with your organization's data privacy policies and applicable regulations (GDPR, PDPA, etc.).

---

## 📌 Insights Summary

| Area | Critical Risk |
|---|---|
| Experience | First-year employees (0–1 yr) have the highest exit count (85) |
| Department | R&D accounts for 56.1% of all attrition |
| Demographics | Single employees leave at 2× the rate of married peers |
| Compensation | Lowest income bands (<$3K, $3K–$5K) drive the most exits |
| Workforce | 106 employees currently flagged as high-risk |

---

## 👤 Author

**AttriLens HR Analytics**
Built with Power BI Desktop · Data-driven HR decision making

---

## 📄 License

This project is licensed under the MIT License. See `LICENSE` for details.
