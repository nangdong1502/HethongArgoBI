"""
Kiểm tra cấu trúc bảng season và các bảng liên quan
"""
from database import get_connection

try:
    conn = get_connection()
    cursor = conn.cursor()
    
    print("\n" + "="*70)
    print("🔍 KIỂM TRA CẤU TRÚC DATABASE")
    print("="*70)
    
    # Kiểm tra bảng season
    print("\n1️⃣ CẤU TRÚC BẢNG SEASON:")
    cursor.execute("""
        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_NAME = 'season'
        ORDER BY ORDINAL_POSITION
    """)
    columns = cursor.fetchall()
    for col in columns:
        print(f"   - {col[0]} ({col[1]}) {'NULL' if col[2]=='YES' else 'NOT NULL'}")
    
    # Kiểm tra xem có cột crop_id không
    cursor.execute("""
        SELECT COUNT(*)
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_NAME = 'season' AND COLUMN_NAME = 'crop_id'
    """)
    has_crop_id = cursor.fetchone()[0] > 0
    print(f"\n   ⚠️ Có cột crop_id: {'✅ CÓ' if has_crop_id else '❌ KHÔNG'}")
    
    # Kiểm tra bảng crop
    print("\n2️⃣ KIỂM TRA BẢNG CROP:")
    cursor.execute("""
        SELECT COUNT(*)
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_NAME = 'crop'
    """)
    has_crop_table = cursor.fetchone()[0] > 0
    print(f"   Bảng crop tồn tại: {'✅ CÓ' if has_crop_table else '❌ KHÔNG'}")
    
    if has_crop_table:
        cursor.execute("SELECT COUNT(*) FROM crop")
        crop_count = cursor.fetchone()[0]
        print(f"   Số loại cây trồng: {crop_count}")
    
    # Kiểm tra các bảng khác
    print("\n3️⃣ CÁC BẢNG KHÁC:")
    for table_name in ['care_log', 'weather_daily']:
        cursor.execute(f"""
            SELECT COUNT(*)
            FROM INFORMATION_SCHEMA.TABLES
            WHERE TABLE_NAME = '{table_name}'
        """)
        exists = cursor.fetchone()[0] > 0
        if exists:
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            print(f"   - {table_name}: ✅ ({count} dòng)")
        else:
            print(f"   - {table_name}: ❌ KHÔNG TỒN TẠI")
    
    # Xem dữ liệu mẫu từ season
    print("\n4️⃣ DỮ LIỆU MẪU TỪ BẢNG SEASON:")
    cursor.execute("SELECT TOP 1 * FROM season")
    columns = [column[0] for column in cursor.description]
    row = cursor.fetchone()
    
    if row:
        for i, col in enumerate(columns):
            print(f"   - {col}: {row[i]}")
    else:
        print("   ⚠️ Không có dữ liệu")
    
    print("\n" + "="*70)
    
    # Đưa ra khuyến nghị
    print("\n💡 KHUYẾN NGHỊ:")
    if not has_crop_id:
        print("""
   ⚠️ QUAN TRỌNG: Cột 'crop_id' chưa tồn tại trong bảng season!
   
   Giải pháp:
   1. Chạy script setup: quick_setup.sql trong SQL Server Management Studio
   2. Hoặc chạy lệnh: python setup_crop_table.py (nếu có)
   3. Hoặc tạm thời fix code để không dùng crop_id
        """)
    else:
        print("   ✅ Database đã đầy đủ! Có thể sử dụng bình thường.")
    
    conn.close()
    
except Exception as e:
    print(f"\n❌ LỖI: {str(e)}")
