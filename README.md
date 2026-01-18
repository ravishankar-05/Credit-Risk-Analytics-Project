# 🏦 Automated Credit Risk Scoring Engine

## 📌 Project Overview
This project is an automated **ETL (Extract, Transform, Load) Pipeline** designed to simulate a Fintech underwriting process. It assesses loan eligibility by ingesting raw applicant data, processing financial metrics via **SQL**, and visualizing portfolio risk.

**Goal:** Automate the manual decision-making process for loan approvals based on credit scores and Debt-to-Income (DTI) ratios.

## 🚀 Key Features
* **Hybrid Architecture:** Python manages the pipeline, while **SQL** handles the complex business logic (Risk Scoring).
* **Automated Underwriting:** Implements `CASE WHEN` logic to categorize applicants into **Super Prime**, **Prime**, and **High Risk** tiers.
* **Financial Modeling:** Automatically calculates **Debt-to-Income (DTI)** ratios for every applicant.
* **Reporting:** Generates a visual distribution chart (`.png`) and summary statistics for stakeholders.

## 🛠️ Technologies Used
* **Language:** Python 3.10+
* **Database:** SQLite (Embedded SQL engine)
* **Libraries:** * `Pandas` (Data Manipulation)
  * `Matplotlib` (Data Visualization)
  * `SQLite3` (Database Connectivity)

## 📂 Project Structure
* `credit_risk_pipeline.py`: The main script that runs the ETL process.
* `loan_data.csv`: The raw dataset containing applicant financial history.
* `fintech_db.sqlite`: The SQL database generated automatically by the script.
* `reports/`: Folder where the final charts and analytics are saved.

## ⚙️ How to Run
1. **Install Dependencies:**
   ```bash
   pip install pandas matplotlib