"""
Script test các API mới để lấy số liệu chi tiết từ MySQL và kết quả SHI
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def print_section(title):
    """In tiêu đề phần"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_season_statistics():
    """Test API thống kê mùa vụ"""
    print_section("1. THỐNG KÊ MÙA VỤ")
    
    response = requests.get(f"{BASE_URL}/season-statistics")
    data = response.json()
    
    if data["success"]:
        stats = data["data"]
        print(f"✅ Mã mùa vụ: {stats['season_id']}")
        print(f"✅ Loại cây: {stats['crop_name']}")
        print(f"✅ Ngày bắt đầu: {stats['start_date']}")
        print(f"✅ Số ngày đã trồng: {stats['days_since_start']} ngày")
        print(f"✅ Tổng số lần chăm sóc: {stats['total_care_activities']} lần")
        print(f"✅ Tổng số bản ghi thời tiết: {stats['total_weather_records']} ngày")
    else:
        print("❌ Không có dữ liệu mùa vụ")

def test_care_history():
    """Test API lịch sử chăm sóc"""
    print_section("2. LỊCH SỬ CHĂM SÓC (5 lần gần nhất)")
    
    response = requests.get(f"{BASE_URL}/care-history")
    data = response.json()
    
    if data["success"]:
        care_list = data["data"]
        for i, care in enumerate(care_list, 1):
            print(f"\n  {i}. Ngày: {care['date']}")
            print(f"     Loại: {care['type']}")
            print(f"     Điểm: {care['score']}/100")
            print(f"     Ghi chú: {care['notes']}")
    else:
        print("❌ Không có dữ liệu chăm sóc")

def test_weather_details():
    """Test API dữ liệu thời tiết chi tiết"""
    print_section("3. DỮ LIỆU THỜI TIẾT (7 ngày gần nhất)")
    
    response = requests.get(f"{BASE_URL}/weather-details")
    data = response.json()
    
    if data["success"]:
        weather_list = data["data"]
        for i, w in enumerate(weather_list, 1):
            print(f"\n  {i}. Ngày: {w['date']}")
            print(f"     Nhiệt độ: {w['temp']}°C")
            print(f"     Lượng mưa: {w['rain']} mm")
            print(f"     Độ ẩm: {w['humidity']}%")
            print(f"     Điều kiện: {w['condition']}")
    else:
        print("❌ Không có dữ liệu thời tiết")

def test_shi_index():
    """Test API chỉ số SHI"""
    print_section("4. CHỈ SỐ SHI (Seasonal Health Index)")
    
    response = requests.get(f"{BASE_URL}/shi-index")
    data = response.json()
    
    if data["success"]:
        shi = data["data"]
        print(f"✅ Điểm SHI tổng thể: {shi['shi_score']}/100")
        print(f"✅ Đánh giá: {shi['status']}")
        print(f"✅ Điểm thời tiết: {shi['weather']}/100")
        print(f"✅ Điểm chăm sóc: {shi['care']}/100")
        print(f"✅ Giai đoạn: {shi['growth_stage']}")
        print(f"✅ Nhiệt độ TB: {shi['temp_avg']}°C")
        print(f"✅ Lượng mưa TB: {shi['rain']} mm")
        print(f"✅ Độ ẩm TB: {shi['humidity_avg']}%")
        if shi['alerts']:
            print(f"⚠️  Cảnh báo: {', '.join(shi['alerts'])}")
        else:
            print("✅ Không có cảnh báo")
    else:
        print("❌ Không có dữ liệu SHI")

def test_full_report():
    """Test API báo cáo đầy đủ"""
    print_section("5. BÁO CÁO ĐẦY ĐỦ")
    
    response = requests.get(f"{BASE_URL}/full-report")
    data = response.json()
    
    if data["success"]:
        print("✅ Đã lấy báo cáo đầy đủ thành công!")
        print("\n📄 CONTEXT ĐƯỢC GỬI CHO AI:")
        print("-" * 60)
        print(data["data"]["formatted_context"])
        print("-" * 60)
    else:
        print("❌ Không thể lấy báo cáo đầy đủ")

def test_conversational_bi():
    """Test API Conversational BI"""
    print_section("6. CONVERSATIONAL BI - CHATBOT VỚI DỮ LIỆU THỰC")
    
    questions = [
        "Mùa vụ này có ổn không?",
        "Cho tôi biết tình hình chi tiết về nhiệt độ và độ ẩm",
        "Tôi đã chăm sóc được bao nhiêu lần rồi?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n🤔 Câu hỏi {i}: {question}")
        print("-" * 60)
        
        response = requests.get(f"{BASE_URL}/conversational-bi", params={"question": question})
        data = response.json()
        
        if data["success"]:
            print(f"🤖 AI Response:\n")
            print(data["ai_response"])
        else:
            print("❌ Lỗi khi gọi API")
        
        print("-" * 60)

def main():
    print("\n" + "="*60)
    print("  TEST CÁC CHỨC NĂNG MỚI - CHATBOT VỚI DỮ LIỆU MYSQL & SHI")
    print("="*60)
    
    try:
        # Test từng API
        test_season_statistics()
        test_care_history()
        test_weather_details()
        test_shi_index()
        test_full_report()
        
        # Test Conversational BI với câu hỏi thực tế
        test_conversational_bi()
        
        print("\n" + "="*60)
        print("  ✅ HOÀN THÀNH TẤT CẢ CÁC TEST")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ LỖI: {e}")
        print("Vui lòng kiểm tra:")
        print("  1. Server FastAPI đang chạy tại http://127.0.0.1:8000")
        print("  2. Database SQL Server đã kết nối thành công")
        print("  3. Có dữ liệu trong các bảng Season, care_log, weather_daily")

if __name__ == "__main__":
    main()
