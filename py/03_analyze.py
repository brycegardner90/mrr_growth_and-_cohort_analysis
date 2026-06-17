import pandas as pd

df = pd.read_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\retail_cleaned.csv",
    parse_dates=['InvoiceDate']
)

# ── STEP 1: ASSIGN EACH CUSTOMER A COHORT (their first purchase month) ──
df['OrderMonth'] = df['InvoiceDate'].dt.to_period('M')
df['CohortMonth'] = df.groupby('CustomerID')['InvoiceDate'].transform('min').dt.to_period('M')

# ── STEP 2: CALCULATE "PERIOD NUMBER" — months since the cohort started ──
def get_period_number(row):
    return (row['OrderMonth'].year - row['CohortMonth'].year) * 12 + (row['OrderMonth'].month - row['CohortMonth'].month)

df['PeriodNumber'] = df.apply(get_period_number, axis=1)

# ── STEP 3: BUILD THE RETENTION TABLE (unique customers per cohort per period) ──
cohort_data = df.groupby(['CohortMonth', 'PeriodNumber'])['CustomerID'].nunique().reset_index()
cohort_counts = cohort_data.pivot(index='CohortMonth', columns='PeriodNumber', values='CustomerID')

print("=== COHORT SIZES (Period 0 = original cohort size) ===")
print(cohort_counts.iloc[:, 0])

print("\n=== RETENTION TABLE (counts) ===")
print(cohort_counts)

# ── STEP 4: CONVERT TO RETENTION PERCENTAGES ──
cohort_sizes = cohort_counts.iloc[:, 0]
retention_table = cohort_counts.divide(cohort_sizes, axis=0) * 100

print("\n=== RETENTION TABLE (percentages) ===")
print(retention_table.round(1))

# ── STEP 5: REVENUE PER COHORT PER PERIOD (the "MRR by cohort" view) ──
revenue_data = df.groupby(['CohortMonth', 'PeriodNumber'])['Revenue'].sum().reset_index()
revenue_table = revenue_data.pivot(index='CohortMonth', columns='PeriodNumber', values='Revenue')

print("\n=== REVENUE TABLE BY COHORT ===")
print(revenue_table.round(0))

# ── STEP 6: OVERALL MONTHLY MRR (total revenue per calendar month, all cohorts combined) ──
monthly_revenue = df.groupby('OrderMonth')['Revenue'].sum()
print("\n=== TOTAL MONTHLY REVENUE (all customers) ===")
print(monthly_revenue.round(0))

# Save the cohort-tagged data for SQL phase
df.to_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\retail_analyzed.csv",
    index=False
)
print("\nAnalyzed file saved.")