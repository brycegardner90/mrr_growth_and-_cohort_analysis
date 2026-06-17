import sqlite3
import pandas as pd

conn = sqlite3.connect(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\retail.db"
)

# Pull the row-level data with cohort fields for the heatmap and trend charts
df = pd.read_sql("""
    SELECT
        CustomerID,
        InvoiceNo,
        CohortMonth,
        OrderMonth,
        PeriodNumber,
        Revenue
    FROM transactions
""", conn)

# Build the retention percentage table needed for the heatmap
cohort_data = df.groupby(['CohortMonth', 'PeriodNumber'])['CustomerID'].nunique().reset_index()
cohort_data.columns = ['CohortMonth', 'PeriodNumber', 'CustomerCount']

cohort_sizes = cohort_data[cohort_data['PeriodNumber'] == 0][['CohortMonth', 'CustomerCount']]
cohort_sizes.columns = ['CohortMonth', 'CohortSize']

cohort_data = cohort_data.merge(cohort_sizes, on='CohortMonth')
cohort_data['RetentionPct'] = (cohort_data['CustomerCount'] / cohort_data['CohortSize']) * 100

# Export the heatmap-ready table
cohort_data.to_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\cohort_heatmap.csv",
    index=False
)

# Export overall monthly revenue trend
monthly_revenue = df.groupby('OrderMonth')['Revenue'].sum().reset_index()
monthly_revenue.columns = ['OrderMonth', 'TotalRevenue']
monthly_revenue.to_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\monthly_revenue.csv",
    index=False
)

# Export cohort lifetime value summary
cohort_revenue = df.groupby('CohortMonth')['Revenue'].sum().reset_index()
cohort_customers = df.groupby('CohortMonth')['CustomerID'].nunique().reset_index()
cohort_summary = cohort_revenue.merge(cohort_customers, on='CohortMonth')
cohort_summary.columns = ['CohortMonth', 'TotalRevenue', 'CustomerCount']
cohort_summary['RevenuePerCustomer'] = cohort_summary['TotalRevenue'] / cohort_summary['CustomerCount']
cohort_summary.to_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\cohort_summary.csv",
    index=False
)

print(f"Heatmap export: {len(cohort_data)} rows")
print(f"Monthly revenue export: {len(monthly_revenue)} rows")
print(f"Cohort summary export: {len(cohort_summary)} rows")
print("\nAll Tableau exports complete.")