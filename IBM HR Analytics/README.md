# HR Employee Attrition Analysis (Power BI)

![HR Employee Attrition Dashboard](dashboard.png)

## Project Overview
Employee turnover is one of the highest hidden costs for organizations. This project analyzes the **IBM HR Analytics Employee Attrition & Performance** dataset (1,470 employee records) in **Power BI** to uncover the primary drivers of attrition and deliver actionable retention recommendations.

## Business Objectives
* Quantify overall company attrition and identify high-risk departments and job roles.
* Evaluate how compensation, job level, age, marital status, and business travel impact employee retention.
* Build an interactive, single-page executive dashboard for HR stakeholders.

## 🛠️ Tools & Data Preparation
* **Tool:** Microsoft Power BI Desktop (Power Query & DAX)
* **Feature Selection:** Reduced the raw dataset from **35 columns to 14 high-signal fields** in Power Query by dropping zero-variance constants (`EmployeeCount`, `Over18`, `StandardHours`) and low-correlation noise columns.
* **Data Modeling:** Created custom conditional columns (`Age Group`, `Salary Band`) and core DAX measures (`Total Employees`, `Attrition Count`, `Attrition Rate %`, `Avg Monthly Income`).

## Key Findings
* **Overall Baseline:** Out of **1,470 employees**, **237** left the company, resulting in a **16.1% overall attrition rate** with an average monthly income of **~$7K**.
* **Role Hotspots:** **Sales Representatives (39.8%)**, **Laboratory Technicians (23.9%)**, and **Human Resources (23.1%)** experience the highest turnover, compared to just **2.5%** for Research Directors.
* **Compensation & Entry-Level Risk:** Employees earning **Under $3K/month** have a **28.6% attrition rate**—more than double the **$3K–$6K** bracket (**12.7%**). Similarly, **Job Level 1** employees leave at **26.3%**, far above senior levels.
* **Early-Career Turnover:** Employees **under age 25** have the highest attrition at **39.2%**, followed by the **25–34** age group at **20.2%**.
* **Travel & Marital Status:** **Frequent travelers** leave at **24.9%** (vs. **8.0%** for non-travelers). **Single employees** show a **25.5%** attrition rate overall—spiking to **38.5%** among single employees who travel frequently.

## Actionable Recommendations
1. **Review Entry-Level Compensation:** Audit pay bands for roles under **$3K/month** and **Job Level 1** (especially Sales Reps and Lab Technicians) to close market gaps.
2. **Optimize Travel Policies:** Reduce mandatory frequent travel where remote alternatives exist, or introduce travel stipends/flex-time for high-travel roles.
3. **Early-Career Retention Program:** Implement structured mentorship and clear 12–24 month promotion pathways for employees **under 35** to curb early-tenure churn.

## Repository Contents
* `HR_Attrition_Dashboard.pbix` — Interactive Power BI report file
* `dashboard.png` — High-resolution dashboard snapshot
* `README.md` — Project documentation and insights
