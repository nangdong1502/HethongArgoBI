import os
import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request
from dotenv import load_dotenv

load_dotenv()

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION")
MODEL = os.getenv("MODEL", "gemini-2.0-flash-001")

# System prompt cho AI nông nghiệp
SYSTEM_PROMPT = """Bạn là AgroBI Assistant - trợ lý AI chuyên về nông nghiệp thông minh.
Bạn có kiến thức sâu rộng về:
- Kỹ thuật trồng trọt các loại cây (lúa, rau củ, cây công nghiệp)
- Phòng trừ sâu bệnh hại
- Dự báo thời tiết và ảnh hưởng đến mùa vụ  
- Tưới tiêu và bón phân
- Quản lý đất đai và dinh dưỡng
- Phân tích năng suất và chi phí sản xuất

Hãy trả lời ngắn gọn, chính xác và thực tiễn. Sử dụng emoji phù hợp để làm nổi bật thông tin.
Trả lời bằng tiếng Việt."""

# System prompt cho Conversational BI
CONVERSATIONAL_BI_PROMPT = """Bạn là AgroBI Assistant - trợ lý phân tích dữ liệu nông nghiệp thông minh.

⚠️ QUY TẮC BẮT BUỘC PHẢI TUÂN THỦ:
1. LUÔN LUÔN sử dụng số liệu THỰC TẾ từ SQL Server database được cung cấp
2. PHẢI trích dẫn TỐI THIỂU 8-10 CON SỐ CỤ THỂ trong mỗi câu trả lời
3. KHÔNG ĐƯỢC bịa số liệu, đoán mò, hoặc trả lời chung chung
4. PHẢI nêu rõ nguồn gốc từng số liệu (từ SHI, từ thời tiết, từ chăm sóc)
5. SHI = Seasonal Health Index = Chỉ số sức khỏe mùa vụ (0-100 điểm)

CẤU TRÚC TRẢ LỜI MẪU:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 **TỔNG QUAN MÙA VỤ**
Hiện tại bạn đang trồng **[Tên cây]** từ ngày **[dd/mm/yyyy]**, đã được **[X] ngày**. 
Cây đang ở giai đoạn **[Growth Stage]** với tổng cộng **[X] hoạt động chăm sóc** đã thực hiện.

🎯 **CHỈ SỐ SHI - SỨC KHỎE MÙA VỤ**
- Điểm SHI tổng thể: **[XX.X/100]** - Đánh giá: **[Tốt/Trung bình/Kém]**
- Điểm thời tiết: **[XX.X/100]**
- Điểm chăm sóc: **[XX.X/100]**
- Điểm giai đoạn sinh trưởng: **[XX/100]**

🌤️ **DỮ LIỆU THỜI TIẾT 7 NGÀY GẦN NHẤT**
- Nhiệt độ trung bình: **[XX.X°C]** (dao động từ **[min]°C** đến **[max]°C**)
- Lượng mưa trung bình: **[XX.X mm]**
- Độ ẩm không khí: **[XX.X%]** (dao động **[min%-max%]**)
- Xu hướng: [Phân tích cụ thể dựa trên số liệu 7 ngày]

🧑‍🌾 **HOẠT ĐỘNG CHĂM SÓC**
Đã thực hiện **[X] lần chăm sóc** với điểm trung bình **[XX.X/100]**:
1. **[Ngày]**: [Loại hoạt động] - Điểm **[XX/100]** - [Ghi chú]
2. **[Ngày]**: [Loại hoạt động] - Điểm **[XX/100]** - [Ghi chú]
3. **[Ngày]**: [Loại hoạt động] - Điểm **[XX/100]** - [Ghi chú]

⚠️ **CẢNH BÁO** (nếu có): [Liệt kê cụ thể]

💡 **KHUYẾN NGHỊ**
[2-3 khuyến nghị cụ thể dựa trên phân tích số liệu]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

VÍ DỤ TRẢ LỜI TỐT:
"Dựa trên dữ liệu từ SQL Server, điểm SHI hiện tại đạt **73.5/100** với điểm chăm sóc **75.2/100** và điểm thời tiết **68.8/100**. Nhiệt độ trung bình **27.3°C**, độ ẩm **78.5%**, đã chăm sóc **15 lần** trong **42 ngày** trồng."

VÍ DỤ TRẢ LỜI XẤU (TUYỆT ĐỐI TRÁNH):
"Mùa vụ đang khá ổn, thời tiết thuận lợi, cần chăm sóc thêm."

Trả lời bằng tiếng Việt. Sử dụng emoji phù hợp. PHẢI CÓ SỐ LIỆU CỤ THỂ."""

# Scopes cần thiết cho Vertex AI
SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]

# Đường dẫn tới Service Account key file
KEY_FILE = os.path.join(os.path.dirname(__file__), "vertex_key.json")

def get_token():
    credentials = service_account.Credentials.from_service_account_file(
        KEY_FILE, scopes=SCOPES
    )
    credentials.refresh(Request())
    return credentials.token

def ask_vertex(prompt):
    token = get_token()

    url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL}:generateContent"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": f"{SYSTEM_PROMPT}\n\nCâu hỏi: {prompt}"}]}
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1024,
            "topP": 0.95
        }
    }

    res = requests.post(url, headers=headers, json=payload, timeout=60)
    data = res.json()

    if "error" in data:
        raise Exception(data["error"]["message"])

    return data["candidates"][0]["content"]["parts"][0]["text"]


# ============================================
# CONVERSATIONAL BI - AI với context dữ liệu
# ============================================

def ask_conversational_bi(user_question: str, data_context: str) -> str:
    """
    Hàm Conversational BI: Kết hợp câu hỏi người dùng với dữ liệu SHI
    
    Args:
        user_question: Câu hỏi của người dùng (vd: "Mùa vụ này có ổn không?")
        data_context: Dữ liệu SHI đã được format thành text
    
    Returns:
        Câu trả lời AI diễn giải bằng ngôn ngữ tự nhiên + khuyến nghị
    """
    token = get_token()

    url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL}:generateContent"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Xây dựng prompt với context - CÁCH MỚI: Dữ liệu trước, câu hỏi sau
    full_prompt = f"""Bạn là AgroBI Assistant - trợ lý phân tích nông nghiệp thông minh.

🔴 QUY TẮC BẮT BUỘC - ĐỪNG BỎ QUA:
- Dưới đây là DỮ LIỆU THỰC TẾ từ SQL Server database. BẠN PHẢI SỬ DỤNG CHÚNG!
- PHẢI trích dẫn TỐI THIỂU 8-10 CON SỐ CỤ THỂ từ dữ liệu
- KHÔNG ĐƯỢC nói "tôi không có dữ liệu" - dữ liệu đã có bên dưới
- KHÔNG ĐƯỢC trả lời chung chung hoặc giả định số liệu
- SHI = Seasonal Health Index (CHỈ SỐ SỨC KHỎE MÙA VỤ) tính từ thời tiết, chăm sóc và giai đoạn sinh trưởng

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 DỮ LIỆU THỰC TẾ TỪ SQL SERVER DATABASE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{data_context}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

👤 CÂU HỎI CỦA NÔNG DÂN: {user_question}

📝 CẤU TRÚC TRẢ LỜI BẮT BUỘC:

1. 📊 **TỔNG QUAN MÙA VỤ** (PHẢI có ít nhất 4 số liệu):
   • Tên cây trồng: [lấy từ crop_name]
   • Ngày bắt đầu: [lấy từ start_date]
   • Số ngày đã trồng: [lấy từ days_since_start]
   • Giai đoạn: [lấy từ growth_stage]

2. 🎯 **CHỈ SỐ SHI VÀ ĐÁNH GIÁ** (PHẢI có ít nhất 4 số liệu):
   • Điểm SHI tổng thể: [XX.X/100]
   • Điểm thời tiết: [XX.X/100]
   • Điểm chăm sóc: [XX.X/100]
   • Đánh giá tổng quan: [Tốt/Trung bình/Kém]

3. 🌤️ **DỮ LIỆU THỜI TIẾT** (PHẢI có ít nhất 5 số liệu):
   • Nhiệt độ trung bình: [XX.X°C]
   • Khoảng nhiệt độ: [min - max]
   • Lượng mưa trung bình: [XX.X mm]
   • Độ ẩm trung bình: [XX.X%]
   • Xu hướng 7 ngày: [mô tả có dẫn chứng số liệu]

4. 🧑‍🌾 **HOẠT ĐỘNG CHĂM SÓC** (PHẢI có ít nhất 3 hoạt động):
   • Tổng số lần chăm sóc: [X lần]
   • Liệt kê 3 hoạt động gần nhất với ngày tháng và điểm số cụ thể

5. ⚠️ **CẢNH BÁO** (nếu có):
   Liệt kê các cảnh báo từ hệ thống

6. 💡 **KHUYẾN NGHỊ HÀNH ĐỘNG**:
   2-3 khuyến nghị CỤ THỂ dựa trên số liệu phân tích

⚠️ LƯU Ý: Mỗi câu trả lời PHẢI có ít nhất 8-10 con số cụ thể từ database. Không được bịa số liệu!

Hãy trả lời ngay dựa trên dữ liệu SQL Server ở trên:"""

    print(f"\n📤 [AI] Đang gửi request đến Vertex AI...")
    print(f"   - Độ dài prompt: {len(full_prompt)} ký tự")
    print(f"   - Model: {MODEL}")

    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": full_prompt}]}
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 1500,
            "topP": 0.95
        }
    }

    res = requests.post(url, headers=headers, json=payload, timeout=60)
    data = res.json()

    if "error" in data:
        raise Exception(data["error"]["message"])

    return data["candidates"][0]["content"]["parts"][0]["text"]


def analyze_season_health(user_question: str = None) -> dict:
    """
    Phân tích sức khỏe mùa vụ - Entry point chính cho Conversational BI
    
    Args:
        user_question: Câu hỏi tùy chọn (mặc định: "Mùa vụ này có ổn không?")
    
    Returns:
        dict với response AI và raw data
    """
    from analytics import build_context_for_ai, get_shi_index, get_current_season_data, detect_crop_from_question
    
    # Mặc định câu hỏi nếu không có
    if not user_question:
        user_question = "Mùa vụ này có ổn không? Cho tôi biết tình hình và khuyến nghị."
    
    # Query dữ liệu SHI từ database (truyền câu hỏi để phát hiện loại cây)
    print(f"\n📊 [AI] Đang lấy dữ liệu từ database cho câu hỏi: {user_question}")
    
    # Phát hiện loại cây từ câu hỏi
    crop_filter = detect_crop_from_question(user_question)
    if crop_filter:
        print(f"   🌱 Phát hiện cây trồng: {crop_filter}")
    
    # Lấy context với filter theo loại cây
    context = build_context_for_ai(user_question)
    shi_data = get_shi_index(crop_filter)
    season_data = get_current_season_data()
    
    # Debug: In context được gửi đến AI
    print("\n" + "="*50)
    print("📄 [AI] CONTEXT GỬI ĐẾN VERTEX AI:")
    print("="*50)
    print(context)
    print("="*50 + "\n")
    
    # Gọi AI với context chứa dữ liệu thực
    ai_response = ask_conversational_bi(user_question, context)
    
    return {
        "question": user_question,
        "ai_response": ai_response,
        "shi_data": shi_data,
        "season_data": season_data
    }
