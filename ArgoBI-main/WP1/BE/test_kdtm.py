"""Quick test to verify wp1_season table exists in KDTM database"""
import pyodbc

try:
    conn = pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=NgocHai;"
        "DATABASE=KDTM;"
        "Trusted_Connection=yes;"
    )
    print("✅ Connected to KDTM database successfully!")
    
    cur = conn.cursor()
    
    # Check if wp1_season table exists
    cur.execute("""
        SELECT TABLE_NAME 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_NAME = 'wp1_season'
    """)
    
    if cur.fetchone():
        print("✅ Table 'wp1_season' exists!")
        
        # Show sample data
        cur.execute("SELECT TOP 5 * FROM wp1_season")
        rows = cur.fetchall()
        print(f"\nSample data ({len(rows)} rows):")
        for row in rows:
            print(f"  {row}")
    else:
        print("⚠️ Table 'wp1_season' does NOT exist in KDTM database")
        print("\nAvailable tables:")
        cur.execute("""
            SELECT TABLE_NAME 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_TYPE = 'BASE TABLE'
            ORDER BY TABLE_NAME
        """)
        for row in cur.fetchall():
            print(f"  - {row[0]}")
    
    conn.close()
    
except Exception as e:
    print(f"❌ Error: {e}")
