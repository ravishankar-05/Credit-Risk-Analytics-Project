import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CONFIGURATION ---
DB_NAME = "fintech_db.sqlite"
INPUT_FILE = "loan_data.csv"
REPORT_FOLDER = "reports"

if not os.path.exists(REPORT_FOLDER):
    os.makedirs(REPORT_FOLDER)

def run_pipeline():
    # --- PHASE 1: AUTOMATION (Ingest Data) ---
    print("Step 1: Loading CSV data into SQL Database...")
    if not os.path.exists(INPUT_FILE):
        print("Error: CSV not found!")
        return

    # Read CSV
    raw_df = pd.read_csv(INPUT_FILE)
    
    # Connect to SQLite (creates the file if it doesn't exist)
    conn = sqlite3.connect(DB_NAME)
    
    # Dump raw data into a SQL table named 'applications'
    raw_df.to_sql('applications', conn, if_exists='replace', index=False)
    print(" -> Data successfully loaded into 'applications' table.")

    # --- PHASE 2: SQL LOGIC (The "Analyst" Work) ---
    print("Step 2: Running SQL Credit Scoring Model...")
    
    # ---------------------------------------------------------
    # THIS IS THE MOST IMPORTANT PART FOR YOUR INTERVIEW
    # We use SQL to calculate metrics and decide loan status.
    # ---------------------------------------------------------
    sql_query = """
    SELECT 
        applicant_id,
        name,
        loan_type,
        monthly_income,
        monthly_debt,
        credit_score,
        
        -- 1. Calculate Debt-to-Income Ratio (DTI)
        -- Formula: (Debt / Income) * 100
        ROUND((monthly_debt * 1.0 / monthly_income) * 100, 1) as dti_ratio,
        
        -- 2. The Underwriting Logic (CASE Statement)
        CASE 
            WHEN credit_score >= 700 AND (monthly_debt * 1.0 / monthly_income) * 100 < 35 THEN 'Super Prime (Approved)'
            WHEN credit_score >= 650 AND (monthly_debt * 1.0 / monthly_income) * 100 < 45 THEN 'Prime (Approved)'
            ELSE 'High Risk (Rejected)'
        END as risk_category
        
    FROM applications
    ORDER BY credit_score DESC;
    """
    
    # Run the query and load results back into Pandas
    processed_df = pd.read_sql(sql_query, conn)
    conn.close()

    # --- PHASE 3: REPORTING (The Output) ---
    print("\n--- UNDERWRITING RESULTS (Generated via SQL) ---")
    print(processed_df[['name', 'dti_ratio', 'credit_score', 'risk_category']])

    # Generate Summary Stats
    approved_count = len(processed_df[processed_df['risk_category'].str.contains('Approved')])
    total_count = len(processed_df)
    approval_rate = (approved_count / total_count) * 100

    print("\n--- PORTFOLIO SUMMARY ---")
    print(f"Total Applications: {total_count}")
    print(f"Approved:           {approved_count}")
    print(f"Approval Rate:      {approval_rate:.1f}%")

    # --- PHASE 4: VISUALIZATION ---
    # Create a bar chart showing risk categories
    category_counts = processed_df['risk_category'].value_counts()
    
    plt.figure(figsize=(8, 5))
    category_counts.plot(kind='bar', color=['red', 'green', 'blue'])
    plt.title('Loan Application Outcomes')
    plt.ylabel('Number of Applicants')
    plt.xticks(rotation=0)
    plt.tight_layout()
    
    chart_path = f"{REPORT_FOLDER}/credit_risk_summary.png"
    plt.savefig(chart_path)
    print(f"Chart saved at: {chart_path}")
    plt.close()

if __name__ == "__main__":
    run_pipeline()