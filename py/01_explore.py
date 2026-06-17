import pandas as pd

df = pd.read_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\OnlineRetail.csv",
    encoding='latin1'
)

print("=== SHAPE ===")
print(df.shape)

print("\n=== COLUMNS ===")
print(df.columns.tolist())

print("\n=== FIRST 5 ROWS ===")
print(df.head())

print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== INVOICE NUMBERS STARTING WITH 'C' (CANCELLATIONS) ===")
print(df[df['InvoiceNo'].astype(str).str.startswith('C')].shape[0])

print("\n=== NEGATIVE QUANTITY ROWS ===")
print((df['Quantity'] < 0).sum())

print("\n=== NEGATIVE OR ZERO UNIT PRICE ROWS ===")
print((df['UnitPrice'] <= 0).sum())