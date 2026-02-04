"""
Script kiểm tra cấu trúc database KDTM
"""
from database import get_connection

try:
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n" + "="*60)
    print("📊 KIỂM TRA CẤU TRÚC DATABASE KDTM")
    print("="*60)
    
    # Liệt kê tất cả các bảng
    print("\n1️⃣ Danh sách các bảng trong database:")
    cursor.execute("""
        SELECT TABLE_NAME 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_TYPE = 'BASE TABLE'
    """)
    tables = cursor.fetchall()
    for table in tables:
        print(f"   - {table[0]}")
    
    # Kiểm tra bảng CropSeasons có tồn tại không
    cursor.execute("""
        SELECT COUNT(*) 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_NAME = 'CropSeasons'
    """)
    exists = cursor.fetchone()[0]
    
    if exists:
        print(f"\n2️⃣ Cấu trúc bảng CropSeasons:")
        cursor.execute("""
            SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_NAME = 'CropSeasons'
            ORDER BY ORDINAL_POSITION
        """)
        columns = cursor.fetchall()
        for col in columns:
            print(f"   - {col[0]} ({col[1]}) {'NULL' if col[2]=='YES' else 'NOT NULL'}")
        
        # Đếm số dòng
        cursor.execute("SELECT COUNT(*) FROM CropSeasons")
        count = cursor.fetchone()[0]
        print(f"\n3️⃣ Số dòng dữ liệu: {count}")
        
        if count > 0:
            print(f"\n4️⃣ Dữ liệu mẫu (5 dòng đầu):")
            cursor.execute("SELECT TOP 5 * FROM CropSeasons")
            rows = cursor.fetchall()
            for row in rows:
                print(f"   {row}")
    else:
        print("\n❌ Bảng CropSeasons không tồn tại!")
        print("\n💡 Bạn cần tạo bảng này. Chạy script: create_table.sql")
    
    conn.close()
    print("\n" + "="*60 + "\n")
    
except Exception as e:
    print(f"\n❌ Lỗi: {e}\n")
