"""
Test xem chatbot có đưa ra số liệu cụ thể từ SQL Server không

Chạy file này để kiểm tra:
    python test_chatbot_numbers.py

Hoặc test qua API:
    http://localhost:8000/conversational-bi?question=Cho tôi biết số liệu chi tiết về mùa vụ hiện tại
"""

import requests
import re

def test_chatbot_with_numbers():
    """Test chatbot với các câu hỏi về số liệu"""
    
    print("="*70)
    print("🧪 TEST CHATBOT - KIỂM TRA SỐ LIỆU CỤ THỂ")
    print("="*70 + "\n")
    
    # Các câu hỏi test
    test_questions = [
        "Mùa vụ hiện tại có ổn không? Cho tôi biết số liệu cụ thể.",
        "Điểm SHI của mùa vụ là bao nhiêu?",
        "Thời tiết 7 ngày qua như thế nào? Có số liệu không?",
        "Tôi đã chăm sóc cây bao nhiêu lần rồi?",
        "Nhiệt độ và độ ẩm hiện tại ra sao?",
        "Phân tích chi tiết mùa vụ cho tôi với đầy đủ số liệu"
    ]
    
    base_url = "http://localhost:8000/conversational-bi"
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{'='*70}")
        print(f"📝 CÂU HỎI {i}: {question}")
        print(f"{'='*70}")
        
        try:
            response = requests.get(base_url, params={"question": question}, timeout=30)
            data = response.json()
            
            if data.get("success"):
                ai_response = data.get("ai_response", "")
                shi_data = data.get("shi_data", {})
                
                # Đếm số lượng số liệu trong câu trả lời
                numbers = re.findall(r'\d+\.?\d*', ai_response)
                unique_numbers = set(numbers)
                
                print(f"\n✅ NHẬN ĐƯỢC RESPONSE")
                print(f"\n📊 SỐ LIỆU TỪ DATABASE:")
                print(f"   - SHI Score: {shi_data.get('shi_score')}")
                print(f"   - Weather Score: {shi_data.get('weather')}")
                print(f"   - Care Score: {shi_data.get('care')}")
                print(f"   - Temp: {shi_data.get('temp_avg')}°C")
                print(f"   - Humidity: {shi_data.get('humidity_avg')}%")
                
                print(f"\n🤖 AI RESPONSE:")
                print(ai_response)
                
                print(f"\n📈 PHÂN TÍCH:")
                print(f"   - Số lượng con số trong response: {len(numbers)}")
                print(f"   - Số lượng con số duy nhất: {len(unique_numbers)}")
                
                # Kiểm tra xem có đủ số liệu không
                if len(unique_numbers) >= 8:
                    print(f"   ✅ PASS: Chatbot đã đưa ra {len(unique_numbers)} số liệu khác nhau (≥8)")
                else:
                    print(f"   ⚠️ WARNING: Chỉ có {len(unique_numbers)} số liệu (cần ≥8)")
                
                # Kiểm tra xem có trích dẫn SHI score không
                if str(shi_data.get('shi_score')) in ai_response:
                    print(f"   ✅ PASS: Có trích dẫn điểm SHI ({shi_data.get('shi_score')})")
                else:
                    print(f"   ⚠️ WARNING: Không trích dẫn điểm SHI trực tiếp")
                
            else:
                print(f"❌ LỖI: {data.get('error')}")
                
        except Exception as e:
            print(f"❌ EXCEPTION: {str(e)}")
        
        print("\n" + "="*70)
        if i < len(test_questions):
            input("\n⏸️  Nhấn Enter để tiếp tục câu hỏi tiếp theo...")


def test_direct_database():
    """Test truy vấn trực tiếp database"""
    print("\n" + "="*70)
    print("🔍 TEST TRUY VẤN TRỰC TIẾP SQL SERVER")
    print("="*70 + "\n")
    
    try:
        from analytics import (
            get_shi_index, 
            get_season_statistics,
            get_care_history_details,
            get_weather_details,
            build_context_for_ai
        )
        
        print("📊 SHI INDEX:")
        shi = get_shi_index()
        for key, value in shi.items():
            print(f"   {key}: {value}")
        
        print("\n📅 SEASON STATISTICS:")
        season = get_season_statistics()
        if season:
            for key, value in season.items():
                print(f"   {key}: {value}")
        
        print("\n🧑‍🌾 CARE HISTORY (5 gần nhất):")
        care = get_care_history_details()
        for i, c in enumerate(care, 1):
            print(f"   {i}. {c['date']} - {c['type']} - Score: {c['score']}")
        
        print("\n🌤️ WEATHER DETAILS (7 ngày):")
        weather = get_weather_details()
        for i, w in enumerate(weather, 1):
            print(f"   {i}. {w['date']}: {w['temp']}°C, Rain: {w['rain']}mm, Humidity: {w['humidity']}%")
        
        print("\n📄 FULL CONTEXT FOR AI:")
        print("-"*70)
        context = build_context_for_ai()
        print(context)
        print("-"*70)
        
        print("\n✅ Tất cả dữ liệu SQL Server đều hoạt động!")
        
    except Exception as e:
        print(f"❌ LỖI KẾT NỐI DATABASE: {str(e)}")


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════╗
║  TEST CHATBOT - KIỂM TRA SỐ LIỆU CỤ THỂ TỪ SQL SERVER           ║
╚══════════════════════════════════════════════════════════════════╝

Chương trình này sẽ:
1. Test truy vấn trực tiếp SQL Server
2. Test chatbot với các câu hỏi về số liệu
3. Kiểm tra xem AI có trích dẫn đủ số liệu không (≥8 con số)

Yêu cầu:
- Backend đang chạy tại http://localhost:8000
- SQL Server đã kết nối thành công
- Database KDTM có dữ liệu

""")
    
    choice = input("Chọn test: [1] Database trực tiếp, [2] Chatbot API, [3] Cả hai: ")
    
    if choice == "1":
        test_direct_database()
    elif choice == "2":
        test_chatbot_with_numbers()
    else:
        test_direct_database()
        print("\n\n")
        input("Nhấn Enter để tiếp tục test Chatbot API...")
        test_chatbot_with_numbers()
    
    print("\n\n✅ HOÀN THÀNH TEST!")
