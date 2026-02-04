"""Check the season table structure"""
import pyodbc

conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=NgocHai;"
    "DATABASE=KDTM;"
    "Trusted_Connection=yes;"
)

cur = conn.cursor()

# Get column information
cur.execute("""
    SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_NAME = 'season'
    ORDER BY ORDINAL_POSITION
""")

print("Structure of 'season' table:")
print("-" * 60)
for row in cur.fetchall():
    print(f"  {row[0]:<30} {row[1]:<15} {'NULL' if row[2] == 'YES' else 'NOT NULL'}")

# Show sample data
print("\nSample data from 'season' table:")
print("-" * 60)
cur.execute("SELECT TOP 3 * FROM season")
rows = cur.fetchall()

if rows:
    # Get column names
    columns = [column[0] for column in cur.description]
    print("Columns:", ", ".join(columns))
    print()
    for row in rows:
        print(row)
else:
    print("No data in table")

conn.close()
