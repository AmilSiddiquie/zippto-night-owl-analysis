
# Zippto Night Owl — Night-Time Delivery Analysis

## Project Overview
An end-to-end business analytics project investigating the profitability and operational performance of Zippto's night-time food delivery operations.

The project uses PySpark, Databricks, SQL, Python, Streamlit and Power BI to analyse delivery performance, unit economics, customer behaviour and a free-delivery experiment.

## Live Dashboard
[Open the interactive Streamlit Dashboard](https://zippto-night-owl-analysis-cpdfir32kq2waypfwj9gys.streamlit.app/)

## Business Questions
- Are night-time delivery orders profitable?
- How do contribution margins vary by city and time period?
- What data-quality issues affect the analysis?
- Does free delivery improve customer behaviour?
- Does increased order frequency translate into higher contribution?

## Key Findings

### Night-Time Unit Economics
- Night delivered orders: 29,343
- Net revenue: ₹33.37 lakh
- Contribution before fixed store costs: ₹14.29 lakh
- Fixed night store costs: ₹20.61 lakh
- Final contribution: **−₹6.32 lakh**
- Final contribution per order: **−₹21.52**

### Free-Delivery Experiment
- Conversion: 21.33% control vs 21.64% free delivery
- Orders per ordering customer increased by approximately 13.63%.
- Contribution per assigned customer decreased by approximately 30.97%.
- The contribution decline was statistically significant.

**Recommendation:** Avoid a broad free-delivery rollout. Consider targeted minimum-basket offers and monitor contribution.

## Project Structure
- `01_Data_Exploration.ipynb` — Initial data exploration
- `02_M1_Data_Quality_Report.ipynb` — Data-quality assessment
- `03_M2_Unit_Economics_Report.ipynb` — Unit economics
- `04_M3_Business_Questions.ipynb` — Business question analysis
- `06_Experiment_Analysis.ipynb` — Experiment evaluation
- `app.py` — Streamlit dashboard application
- `dashboard_summary_v2.csv` — Dashboard summary dataset
- `Zippto_Night_Owl_Dashboardss.pbix` — Power BI dashboard file

## Tools & Technologies
Python | PySpark | Databricks | SQL | Pandas | Streamlit | Power BI | GitHub

## Business Recommendation
Prioritise profitable growth over order volume. Improve night-time rider utilisation, review fixed operating costs and use targeted promotions rather than blanket free delivery.

## Author
Amil Siddiquie
