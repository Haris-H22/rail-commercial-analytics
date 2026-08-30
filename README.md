Rail Commercial Analytics — EMR Performance Dashboard

**Python · SQL · Power BI · DAX · Data Analysis · Data Visualisation**

An end-to-end data analytics project analysing railway commercial performance, passenger journeys, revenue recovery and sector performance across multiple financial years.

The project demonstrates the complete data analytics workflow, from data inspection and cleaning through to SQL analysis, Power BI modelling, DAX calculations and executive-level insights.

---

## 📊 Project Overview

The objective of this project was to analyse historical railway performance data and develop an interactive Power BI dashboard capable of answering key commercial questions.

The analysis focuses on:

- Revenue performance and trends
- Passenger journey volumes
- Revenue recovery following the COVID-19 pandemic
- Revenue per passenger journey
- Sector revenue contribution
- Market share
- Comparison against the 2019/20 pre-pandemic baseline
- Key business insights and recommendations

---

## 🔄 Analytics Workflow

```text
Raw Data
    ↓
Python Data Inspection
    ↓
Python Data Cleaning & Preparation
    ↓
Processed Datasets
    ↓
SQL Database
    ↓
SQL Analysis
    ↓
Power BI Data Model
    ↓
DAX Measures
    ↓
Interactive Dashboard
    ↓
Executive Insights & Recommendations
1. Data Preparation — Python

Python was used to inspect, clean and prepare the source datasets before analysis.

Data preparation included:
Inspecting the structure and quality of the datasets
Identifying missing and inconsistent values
Cleaning and standardising column names
Converting data types
Preparing financial-year fields
Cleaning passenger journey data
Preparing revenue data
Exporting processed datasets for downstream analysis
Python tools
Python
Pandas
NumPy
Python scripts
python/
├── data_inspection.py
├── data_cleaning.py
├── journeys_cleaning.py
├── load_database.py
└── analysis.py
2. SQL Analysis

The cleaned datasets were loaded into a SQLite database and analysed using SQL.

SQL was used to investigate:

Revenue statistics
Passenger journey statistics
Annual performance
Revenue growth
Financial-year comparisons
Revenue and journey trends
Performance categorisation
Example SQL
SELECT
    MAX(total_revenue_m) AS highest_revenue,
    MIN(total_revenue_m) AS lowest_revenue,
    AVG(total_revenue_m) AS average_revenue
FROM rail_commercial;

The SQL analysis helped validate the processed data and identify trends before building the Power BI dashboard.

3. Power BI Dashboard

The final analysis was developed in Power BI using data modelling, DAX measures and interactive visualisations.

The dashboard contains 5 pages.

Page 1 — Overview

Provides a high-level view of EMR performance.

Key metrics include:

Latest revenue
Revenue growth
Passenger journeys
Revenue per journey
Market share
Revenue recovery
Revenue performance over time
Dashboard Preview

Page 2 — Revenue Analysis

Focuses on revenue performance and recovery over time.

The page analyses:

Revenue trends
Year-on-year revenue growth
Revenue recovery
Revenue gap against the 2019/20 baseline
Revenue by sector
Dashboard Preview

Page 3 — Journey / Passenger Analysis

Focuses on passenger demand and journey performance.

The analysis includes:

Passenger journey trends
Journey recovery against 2019/20
Revenue per journey
Relationship between revenue and passenger journeys
Dashboard Preview

Page 4 — Sector / Market Analysis

Examines how revenue is distributed across railway sectors.

The page includes:

Revenue by sector
Sector revenue share
Revenue trends by sector
Revenue vs passenger journeys
Largest contributing sectors
Dashboard Preview

Page 5 — Executive Insight Analysis

The final page summarises the key findings from the analysis and provides an analytical recommendation.

The page compares current performance against the 2019/20 pre-pandemic baseline and highlights important commercial trends.

Dashboard Preview

4. DAX & Data Modelling

DAX was used to create dynamic measures and KPIs within Power BI.

Examples include revenue recovery, sector revenue share and revenue per journey.

Revenue Recovery
Revenue Recovery % =
DIVIDE(
    [Latest Revenue],
    [2019/20 Revenue]
)
Sector Revenue Share
Sector Revenue Share =
DIVIDE(
    [Sector Revenue],
    CALCULATE(
        [Sector Revenue],
        REMOVEFILTERS(SectorRevenue[Sector])
    )
)

A dedicated financial-year table was also created to support consistent time-based analysis and filtering across the report.

Key Findings

The analysis identified several important performance trends.

Passenger Journey Recovery

Passenger journeys recovered to approximately 105% of the 2019/20 baseline.

Revenue Recovery

Revenue recovered to approximately 92% of the 2019/20 level, leaving a remaining revenue gap.

Largest Revenue Sector

London & South East was the largest sector, representing approximately 49% of sector revenue.

Revenue vs Passenger Demand

Passenger volumes have recovered beyond the pre-pandemic baseline while revenue remains below the 2019/20 level.

Revenue Efficiency

Revenue per journey provides an additional measure of commercial performance alongside passenger volumes, helping identify differences between demand recovery and revenue recovery.

Business Recommendation
Focus on improving revenue generated per passenger journey.

Passenger journeys have recovered to approximately 105% of 2019/20 levels, while revenue recovery remains at approximately 92%.

This suggests that improving revenue generated per journey could provide an opportunity to close the remaining revenue gap.

🛠Technologies Used
Technology	Purpose
Python	Data inspection, cleaning and preparation
Pandas	Data manipulation
NumPy	Data processing
SQL	Data querying and analysis
SQLite	Analytical database
Power BI	Dashboard development and visualisation
DAX	KPI calculations and analytical measures
Git / GitHub	Version control and project documentation
📁 Repository Structure
rail-commercial-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── data_inspection.py
│   ├── data_cleaning.py
│   ├── journeys_cleaning.py
│   ├── load_database.py
│   └── analysis.py
│
├── sql/
│   └── analysis.sql
│
├── powerbi/
│   ├── EMR_Performance_Analysis.pbix
│   └── screenshots/
│       ├── Overview.png
│       ├── Revenue Analysis.png
│       ├── Journeys Analysis.png
│       ├── Sector & Market Analysis.png
│       └── Executive insights.png
│
├── .gitignore
└── README.md
Skills Demonstrated

This project demonstrates practical experience in:

Data cleaning and preprocessing
Exploratory data analysis
SQL querying
Data transformation
Data modelling
DAX
KPI development
Data visualisation
Dashboard design
Trend analysis
Comparative analysis
Business insight generation
Communicating analytical findings
Project Outcome

The project demonstrates an end-to-end approach to data analytics, combining Python, SQL and Power BI to transform raw railway performance data into an interactive analytical dashboard and actionable business insights.