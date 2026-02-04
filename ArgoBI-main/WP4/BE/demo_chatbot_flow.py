"""
DEMO: Luồng hoạt động của Chatbot với dữ liệu MySQL & SHI
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def print_section(title, color="cyan"):
    colors = {
        "cyan": "\033[96m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
        "reset": "\033[0m"
    }
    print(f"\n{colors.get(color, '')}{'-'*70}")
    print(f"  {title}")
    print(f"{'-'*70}{colors['reset']}")

def step1_user_question():
    """BƯỚC 1: User đặt câu hỏi"""
    print_section("BƯỚC 1: USER HỎI", "green")
    question = "Mùa vụ này có ổn không?"
    print(f"👤 Người dùng hỏi: \"{question}\"")
    return question

def step2_backend_query():
    """BƯỚC 2: Backend query dữ liệu SHI từ MySQL"""
    print_section("BƯỚC 2: BACKEND QUERY DỮ LIỆU TỪ MYSQL", "blue")
    
    # 2.1 - Query chỉ số SHI
    print("\n📊 2.1 - Query chỉ số SHI:")
    response = requests.get(f"{BASE_URL}/shi-index")
    shi_data = response.json()["data"]
    print(f"  ✅ Điểm SHI: {shi_data['shi_score']}/100")
    print(f"  ✅ Đánh giá: {shi_data['status']}")
    print(f"  ✅ Điểm thời tiết: {shi_data['weather']}/100")
    print(f"  ✅ Điểm chăm sóc: {shi_data['care']}/100")
    
    # 2.2 - Query thống kê mùa vụ
    print("\n📈 2.2 - Query thống kê mùa vụ:")
    response = requests.get(f"{BASE_URL}/season-statistics")
    season_stats = response.json()["data"]
    print(f"  ✅ Loại cây: {season_stats['crop_name']}")
    print(f"  ✅ Số ngày trồng: {season_stats['days_since_start']} ngày")
    print(f"  ✅ Số lần chăm sóc: {season_stats['total_care_activities']} lần")
    
    # 2.3 - Query lịch sử chăm sóc
    print("\n🌱 2.3 - Query lịch sử chăm sóc (3 lần gần nhất):")
    response = requests.get(f"{BASE_URL}/care-history")
    care_history = response.json()["data"][:3]
    for i, care in enumerate(care_history, 1):
        print(f"  {i}. {care['date']}: {care['type']} - Điểm {care['score']}/100")
    
    # 2.4 - Query thời tiết
    print("\n🌤️  2.4 - Query thời tiết (3 ngày gần nhất):")
    response = requests.get(f"{BASE_URL}/weather-details")
    weather = response.json()["data"][:3]
    for i, w in enumerate(weather, 1):
        print(f"  {i}. {w['date']}: {w['temp']}°C, Mưa: {w['rain']}mm, Độ ẩm: {w['humidity']}%")
    
    return shi_data, season_stats, care_history, weather

def step3_build_context():
    """BƯỚC 3: Xây dựng context cho AI"""
    print_section("BƯỚC 3: XÂY DỰNG CONTEXT CHO VERTEX AI", "yellow")
    
    response = requests.get(f"{BASE_URL}/full-report")
    context = response.json()["data"]["formatted_context"]
    
    print("📄 Context được gửi đến Vertex AI:")
    print("\033[90m" + "-"*70)  # Gray color
    print(context[:500] + "...")  # Hiển thị 500 ký tự đầu
    print("-"*70 + "\033[0m")
    print(f"\n✅ Tổng độ dài context: {len(context)} ký tự")
    
    return context

def step4_vertex_ai_response(question):
    """BƯỚC 4: Vertex AI diễn giải và đưa khuyến nghị"""
    print_section("BƯỚC 4: VERTEX AI PHÂN TÍCH & KHUYẾN NGHỊ", "magenta")
    
    print("🤖 Đang gọi Vertex AI API...")
    print("   Pipeline: User → SQL + Weather → SHI → Vertex AI → Recommendation\n")
    
    response = requests.get(f"{BASE_URL}/conversational-bi", params={"question": question})
    
    if response.status_code == 200:
        result = response.json()
        ai_response = result["ai_response"]
        
        print("✅ Phản hồi từ AI:\n")
        print("\033[92m" + "-"*70)  # Green color
        print(ai_response)
        print("-"*70 + "\033[0m")
        
        return ai_response
    else:
        print(f"❌ Lỗi: {response.status_code}")
        print(f"Chi tiết: {response.text}")
        return None

def main():
    print("\n" + "="*70)
    print("  🌾 DEMO: LUỒNG HOẠT ĐỘNG CHATBOT VỚI DỮ LIỆU MYSQL & SHI")
    print("="*70)
    
    try:
        # BƯỚC 1: User hỏi
        question = step1_user_question()
        
        # BƯỚC 2: Backend query dữ liệu
        shi_data, season_stats, care_history, weather = step2_backend_query()
        
        # BƯỚC 3: Build context
        context = step3_build_context()
        
        # BƯỚC 4: Vertex AI phân tích
        ai_response = step4_vertex_ai_response(question)
        
        if ai_response:
            print_section("✅ HOÀN THÀNH", "green")
            print("🎯 Tóm tắt luồng:")
            print("  1. ✅ User hỏi: 'Mùa vụ này có ổn không?'")
            print("  2. ✅ Backend query MySQL: SHI, thống kê, lịch sử, thời tiết")
            print("  3. ✅ Build context với số liệu cụ thể")
            print("  4. ✅ Vertex AI diễn giải + đưa khuyến nghị dựa trên dữ liệu")
            print("\n💡 Điểm mạnh:")
            print("  • AI sử dụng dữ liệu THỰC từ MySQL")
            print("  • Trích dẫn SỐ LIỆU CỤ THỂ (điểm, ngày, nhiệt độ...)")
            print("  • Khuyến nghị dựa trên PHÂN TÍCH DỮ LIỆU")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ LỖI: Không thể kết nối đến server!")
        print("Vui lòng kiểm tra:")
        print("  1. Server FastAPI đang chạy: uvicorn main:app --reload")
        print("  2. URL đúng: http://127.0.0.1:8000")
    except Exception as e:
        print(f"\n❌ LỖI: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
