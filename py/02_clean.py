import pandas as pd

df = pd.read_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\OnlineRetail.csv",
    encoding='latin1'
)

# ── CLEANING ────────────────────────────────────────────

# Drop rows with no CustomerID — can't track a cohort for an unknown customer
df = df.dropna(subset=['CustomerID'])

# Drop cancellations (InvoiceNo starting with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

# Drop negative or zero quantity (returns, errors)
df = df[df['Quantity'] > 0]

# Drop negative or zero unit price (free items, data errors)
df = df[df['UnitPrice'] > 0]

# Convert InvoiceDate to a real datetime — critical for cohort analysis
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], format='%m/%d/%Y %H:%M')

# Convert CustomerID to a clean integer (currently float)
df['CustomerID'] = df['CustomerID'].astype(int)

# Create a Revenue column — Quantity x UnitPrice
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Confirm everything looks right
print("=== CLEANED SHAPE ===")
print(df.shape)

print("\n=== CLEANED DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES (should be all 0) ===")
print(df.isnull().sum())

print("\n=== DATE RANGE (should be Dec 2010 to Dec 2011) ===")
print(df['InvoiceDate'].min(), "to", df['InvoiceDate'].max())

print("\n=== REVENUE QUICK STATS ===")
print(df['Revenue'].describe())

# Save cleaned file
df.to_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\retail_cleaned.csv",
    index=False
)
print("\nCleaned file saved.")