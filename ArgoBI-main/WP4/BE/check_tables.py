"""
Kiểm tra cấu trúc bảng care_log và weather_daily
"""
from database import get_connection

try:
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n" + "="*70)
    print("🔍 KIỂM TRA CẤU TRÚC BẢNG CARE_LOG VÀ WEATHER_DAILY")
    print("="*70)
    
    # Kiểm tra care_log
    print("\n1️⃣ CẤU TRÚC BẢNG CARE_LOG:")
    cursor.execute("""
        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_NAME = 'care_log'
        ORDER BY ORDINAL_POSITION
    """)
    columns = cursor.fetchall()
    for col in columns:
        print(f"   - {col[0]} ({col[1]}) {'NULL' if col[2]=='YES' else 'NOT NULL'}")
    
    # Xem dữ liệu mẫu
    print("\n   DỮ LIỆU MẪU:")
    cursor.execute("SELECT TOP 1 * FROM care_log")
    row = cursor.fetchone()
    if row:
        columns = [column[0] for column in cursor.description]
        for i, col in enumerate(columns):
            print(f"   - {col}: {row[i]}")
    
    # Kiểm tra weather_daily
    print("\n2️⃣ CẤU TRÚC BẢNG WEATHER_DAILY:")
    cursor.execute("""
        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_NAME = 'weather_daily'
        ORDER BY ORDINAL_POSITION
    """)
    columns = cursor.fetchall()
    for col in columns:
        print(f"   - {col[0]} ({col[1]}) {'NULL' if col[2]=='YES' else 'NOT NULL'}")
    
    # Xem dữ liệu mẫu
    print("\n   DỮ LIỆU MẪU:")
    cursor.execute("SELECT TOP 1 * FROM weather_daily")
    row = cursor.fetchone()
    if row:
        columns = [column[0] for column in cursor.description]
        for i, col in enumerate(columns):
            print(f"   - {col}: {row[i]}")
    
    print("\n" + "="*70)
    conn.close()
    
except Exception as e:
    print(f"\n❌ LỖI: {str(e)}")
