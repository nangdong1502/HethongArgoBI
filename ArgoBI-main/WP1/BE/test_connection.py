"""
Database Connection Troubleshooter for WP1
This script helps diagnose SQL Server connection issues
"""

import pyodbc

def test_server_connection():
    """Test if we can connect to the SQL Server instance"""
    print("=" * 60)
    print("Testing SQL Server Connection")
    print("=" * 60)
    
    try:
        # Try to connect without specifying a database
        conn = pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=NgocHai;"
            "Trusted_Connection=yes;"
        )
        print("✅ Successfully connected to server 'NgocHai'")
        
        # List available databases
        cur = conn.cursor()
        cur.execute("""
            SELECT name 
            FROM sys.databases 
            WHERE name NOT IN ('master', 'tempdb', 'model', 'msdb')
            ORDER BY name
        """)
        
        databases = [row[0] for row in cur.fetchall()]
        print(f"\n📊 Available databases ({len(databases)}):")
        for db in databases:
            print(f"   - {db}")
        
        conn.close()
        
        # Check if HTKDTM exists
        if 'HTKDTM' in databases:
            print("\n✅ Database 'HTKDTM' exists!")
            print("   The issue might be permissions.")
            test_htkdtm_connection()
        else:
            print("\n❌ Database 'HTKDTM' NOT FOUND!")
            print("\nSolutions:")
            print("1. Create the database 'HTKDTM' in SQL Server Management Studio (SSMS)")
            print("2. Or update the connection string to use an existing database:")
            if databases:
                print(f"   Suggested: Use '{databases[0]}'")
        
        return True
        
    except pyodbc.Error as e:
        print(f"❌ Connection failed: {e}")
        print("\nPossible issues:")
        print("1. SQL Server service is not running")
        print("2. Server name 'NgocHai' is incorrect")
        print("3. SQL Server is not configured to accept Windows Authentication")
        print("\nTo check:")
        print("- Open SQL Server Configuration Manager")
        print("- Verify SQL Server service is running")
        print("- Check server name in SSMS")
        return False

def test_htkdtm_connection():
    """Test connection to HTKDTM database specifically"""
    print("\n" + "=" * 60)
    print("Testing HTKDTM Database Access")
    print("=" * 60)
    
    try:
        conn = pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=NgocHai;"
            "DATABASE=HTKDTM;"
            "Trusted_Connection=yes;"
        )
        print("✅ Successfully connected to HTKDTM database!")
        
        # Check for wp1_season table
        cur = conn.cursor()
        cur.execute("""
            SELECT TABLE_NAME 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_NAME = 'wp1_season'
        """)
        
        result = cur.fetchone()
        if result:
            print("✅ Table 'wp1_season' exists!")
            
            # Check table data
            cur.execute("SELECT COUNT(*) FROM wp1_season")
            count = cur.fetchone()[0]
            print(f"   Records in wp1_season: {count}")
        else:
            print("⚠️ Table 'wp1_season' does not exist!")
            print("   You need to create the wp1_season table")
        
        conn.close()
        
    except pyodbc.Error as e:
        print(f"❌ Cannot access HTKDTM database: {e}")
        print("\nSolutions:")
        print("1. Grant your Windows user access to HTKDTM database in SSMS:")
        print("   - Right-click HTKDTM database → Properties → Permissions")
        print("   - Add your Windows user and grant permissions")
        print("2. Or use SQL Server Authentication instead of Windows Authentication")

def show_connection_info():
    """Display current connection settings"""
    print("\n" + "=" * 60)
    print("Current Connection Settings")
    print("=" * 60)
    print("Driver: SQL Server")
    print("Server: NgocHai")
    print("Database: HTKDTM")
    print("Auth: Windows (Trusted_Connection)")
    print("\n")

if __name__ == "__main__":
    show_connection_info()
    test_server_connection()
    print("\n" + "=" * 60)
