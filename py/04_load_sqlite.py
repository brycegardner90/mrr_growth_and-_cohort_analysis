import pandas as pd
import sqlite3

df = pd.read_csv(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\csv\retail_analyzed.csv"
)

conn = sqlite3.connect(
    r"C:\Users\bryce\Desktop\Data Projects\Side Projects\SaaS Practice\03 - MRR Growth and Cohort Analysis\retail.db"
)

df.to_sql('transactions', conn, if_exists='replace', index=False)

print("Database created and table loaded.")
print(f"Rows loaded: {len(df)}")

check = pd.read_sql("SELECT * FROM transactions LIMIT 5", conn)
print("\n=== FIRST 5 ROWS FROM SQL ===")
print(check)

conn.close()