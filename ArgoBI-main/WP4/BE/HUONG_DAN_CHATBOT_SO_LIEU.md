# 📊 HƯỚNG DẪN SỬ DỤNG CHATBOT VỚI SỐ LIỆU CỤ THỂ

## Tổng quan
Chatbot AgroBI Assistant giờ đây có khả năng **trích dẫn số liệu cụ thể từ SQL Server** khi người dùng hỏi về mùa vụ.

## 🎯 Tính năng chính

### 1. Số liệu được trích dẫn
Khi bạn hỏi về mùa vụ, chatbot sẽ cung cấp:

✅ **Chỉ số SHI (Seasonal Health Index)**
- Điểm SHI tổng thể (0-100)
- Điểm thời tiết (0-100)
- Điểm chăm sóc (0-100)
- Điểm giai đoạn sinh trưởng

✅ **Dữ liệu thời tiết**
- Nhiệt độ trung bình, min, max (°C)
- Lượng mưa trung bình (mm)
- Độ ẩm không khí (%)
- Xu hướng 7 ngày qua

✅ **Thông tin chăm sóc**
- Tổng số lần chăm sóc
- Chi tiết 3-5 hoạt động gần nhất
- Điểm số từng hoạt động

✅ **Thông tin mùa vụ**
- Tên cây trồng
- Số ngày đã trồng
- Giai đoạn sinh trưởng
- Ngày bắt đầu/kết thúc

---

## 📝 CÁC CÂU HỎI MẪU

### Câu hỏi tổng quan:
```
1. "Mùa vụ hiện tại có ổn không? Cho tôi biết số liệu cụ thể."
2. "Phân tích chi tiết tình hình mùa vụ với đầy đủ số liệu."
3. "Tổng quan mùa vụ hiện tại của tôi."
```

### Câu hỏi về SHI:
```
4. "Điểm SHI của mùa vụ là bao nhiêu?"
5. "Chỉ số sức khỏe mùa vụ như thế nào?"
6. "SHI score hiện tại ra sao?"
```

### Câu hỏi về thời tiết:
```
7. "Thời tiết 7 ngày qua như thế nào?"
8. "Nhiệt độ và độ ẩm hiện tại là bao nhiêu?"
9. "Lượng mưa gần đây thế nào?"
```

### Câu hỏi về chăm sóc:
```
10. "Tôi đã chăm sóc cây bao nhiêu lần rồi?"
11. "Các hoạt động chăm sóc gần đây như thế nào?"
12. "Điểm chăm sóc của tôi là bao nhiêu?"
```

### Câu hỏi so sánh:
```
13. "So với điều kiện tối ưu, mùa vụ của tôi thế nào?"
14. "Cần cải thiện gì để tăng điểm SHI?"
```

---

## 🚀 CÁCH SỬ DỤNG

### Phương pháp 1: Qua Browser (GET Request)
```
http://localhost:8000/conversational-bi?question=Mùa vụ hiện tại có ổn không?
```

### Phương pháp 2: Qua POST Request
```python
import requests

response = requests.post(
    "http://localhost:8000/conversational-bi",
    json={"question": "Cho tôi biết số liệu chi tiết mùa vụ"}
)

print(response.json()["ai_response"])
```

### Phương pháp 3: Test Script
```bash
cd HTKDTM-main/WP4/BE
python test_chatbot_numbers.py
```

---

## 📊 CẤU TRÚC RESPONSE

Response từ API sẽ có dạng:

```json
{
  "success": true,
  "question": "Mùa vụ hiện tại có ổn không?",
  "ai_response": "📊 **TỔNG QUAN MÙA VỤ**\nHiện tại bạn đang trồng...",
  "shi_data": {
    "shi_score": 73.52,
    "status": "Tốt",
    "weather": 68.80,
    "care": 75.20,
    "temp_avg": 27.3,
    "humidity_avg": 78.5,
    "alerts": []
  },
  "season_data": {
    "season_id": 1,
    "crop_name": "Lúa",
    "days_since_start": 42,
    "total_care_activities": 15
  }
}
```

---

## ✅ KIỂM TRA CHẤT LƯỢNG

Một câu trả lời TỐT phải có:

✅ **Tối thiểu 8-10 con số cụ thể** từ database
✅ **Trích dẫn điểm SHI** (VD: "Điểm SHI đạt 73.5/100")
✅ **Số liệu thời tiết** (nhiệt độ, độ ẩm, lượng mưa)
✅ **Số lần chăm sóc** và chi tiết hoạt động
✅ **Ngày tháng cụ thể** cho các sự kiện
✅ **Khuyến nghị** dựa trên số liệu phân tích

### Ví dụ câu trả lời TỐT:
```
📊 **TỔNG QUAN MÙA VỤ**
Hiện tại bạn đang trồng **Lúa** từ ngày **01/01/2026**, đã được **42 ngày**. 
Cây đang ở giai đoạn **Flowering** với tổng cộng **15 hoạt động chăm sóc**.

🎯 **CHỈ SỐ SHI**
- Điểm SHI: **73.5/100** - Đánh giá: **Tốt**
- Điểm thời tiết: **68.8/100**
- Điểm chăm sóc: **75.2/100**

🌤️ **THỜI TIẾT**
- Nhiệt độ: **27.3°C** (23.1°C - 31.5°C)
- Độ ẩm: **78.5%**
- Lượng mưa: **12.3mm**
```

### Ví dụ câu trả lời XẤU (tránh):
```
Mùa vụ đang khá ổn định. Thời tiết thuận lợi. 
Nên tiếp tục chăm sóc như hiện tại.
```
❌ Không có số liệu cụ thể
❌ Trả lời chung chung

---

## 🔧 TROUBLESHOOTING

### Lỗi: "Không có dữ liệu"
**Nguyên nhân:** Database chưa có dữ liệu hoặc kết nối thất bại

**Giải pháp:**
```bash
# Kiểm tra kết nối
python check_database.py

# Setup dữ liệu mẫu
python quick_setup.sql
```

### Lỗi: AI không trích dẫn số liệu
**Nguyên nhân:** Prompt chưa đủ mạnh hoặc context bị thiếu

**Giải pháp:**
- Kiểm tra file `ai.py` có đúng prompt mới không
- Test trực tiếp: `python test_chatbot_numbers.py`
- Xem log console khi gọi API

### Lỗi: "❌ AI error: ..."
**Nguyên nhân:** Vertex AI API hoặc credentials

**Giải pháp:**
```bash
# Kiểm tra vertex_key.json
# Kiểm tra PROJECT_ID và LOCATION trong .env
# Test vertex AI: python vertex_ai.py
```

---

## 📈 CẢI TIẾN SO VỚI PHIÊN BẢN CŨ

| Tính năng | Trước | Sau |
|-----------|-------|-----|
| Số liệu cụ thể | ❌ Không có | ✅ 8-10 con số/câu trả lời |
| Trích dẫn SHI | ❌ Không | ✅ Luôn có |
| Chi tiết thời tiết | ❌ Chung chung | ✅ 7 ngày với số liệu |
| Lịch sử chăm sóc | ❌ Không | ✅ 3-5 hoạt động gần nhất |
| Nguồn dữ liệu | ❓ Mock | ✅ SQL Server thực |
| Cảnh báo | ❌ Không | ✅ Có cảnh báo cụ thể |

---

## 🎓 LƯU Ý KHI SỬ DỤNG

1. **Luôn hỏi cụ thể**: Câu hỏi càng chi tiết, câu trả lời càng hữu ích
2. **Kiểm tra data**: Đảm bảo SQL Server có dữ liệu mới
3. **So sánh response**: Dùng `/full-report` để xem raw data
4. **Feedback**: Nếu AI trả lời sai, báo lỗi để cải thiện prompt

---

## 📞 HỖ TRỢ

Nếu gặp vấn đề, kiểm tra:
1. Backend đang chạy: `http://localhost:8000/docs`
2. Database kết nối: `GET /test-database`
3. Dữ liệu có đủ: `GET /full-report`
4. Test script: `python test_chatbot_numbers.py`

---

## 📚 TÀI LIỆU LIÊN QUAN

- `README_CHATBOT_DATA.md` - Chi tiết các API endpoints
- `TEST_CHATBOT.md` - Hướng dẫn test chatbot
- `test_chatbot_numbers.py` - Script test tự động
- `analytics.py` - Logic tính toán SHI
- `ai.py` - Logic gọi Vertex AI

---

**Phiên bản:** 2.0  
**Cập nhật:** 16/01/2026  
**Tác giả:** AgroBI Team
