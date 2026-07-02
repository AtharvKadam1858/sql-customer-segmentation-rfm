import sqlite3
import pandas as pd

DATABASE_PATH = "database/customer_segmentation.db"

query = """
SELECT *
FROM customers
LIMIT 10;
"""

try:
    print("=" * 70)
    print("Connecting to Customer Segmentation Database...")
    print("=" * 70)

    conn = sqlite3.connect(DATABASE_PATH)

    print("✅ Database Connected Successfully!\n")
    print("Executing SQL Query...\n")

    df = pd.read_sql_query(query, conn)
    print(df)

    print("\n" + "=" * 70)
    print(f"Total Rows Returned : {len(df)}")
    print("=" * 70)

    conn.close()
    print("\n✅ Database Connection Closed Successfully!")

except Exception as e:
    print("\n❌ Error Occurred")
    print(e)