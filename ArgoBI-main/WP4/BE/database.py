import pyodbc

def get_connection():
    """
    Kết nối SQL Server
    
    LƯU Ý: Nếu gặp lỗi đăng nhập:
    1. Mở SQL Server Management Studio
    2. Properties > Security > Chọn "SQL Server and Windows Authentication mode"
    3. Restart SQL Server service
    4. Hoặc đổi sang Windows Authentication (xóa UID và PWD)
    """
    try:
        # Cấu hình 1: SQL Server Authentication
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=NgocHai;"
            "DATABASE=KDTM;"
            "UID=sa;"
            "PWD=Ngochai01;"
            "TrustServerCertificate=yes;"  # Bỏ qua lỗi SSL certificate
            "Encrypt=no"  # Tắt mã hóa nếu local server
        )
        print("✅ Kết nối SQL Server thành công (SQL Authentication)")
        return conn
    except Exception as e:
        print(f"❌ Lỗi SQL Authentication: {e}")
        print("🔄 Thử Windows Authentication...")
        
        try:
            # Cấu hình 2: Windows Authentication (backup)
            conn = pyodbc.connect(
                "DRIVER={ODBC Driver 17 for SQL Server};"
                "SERVER=NgocHai;"
                "DATABASE=KDTM;"
                "Trusted_Connection=yes;"
                "TrustServerCertificate=yes"
            )
            print("✅ Kết nối SQL Server thành công (Windows Authentication)")
            return conn
        except Exception as e2:
            print(f"❌ Lỗi Windows Authentication: {e2}")
            raise Exception(f"Không thể kết nối SQL Server. Vui lòng kiểm tra:\n"
                          f"1. SQL Server đã chạy chưa?\n"
                          f"2. Tên server NgocHai đúng chưa?\n"
                          f"3. Database KDTM tồn tại chưa?\n"
                          f"4. User 'sa' password 'Ngochai01' đúng chưa?")

