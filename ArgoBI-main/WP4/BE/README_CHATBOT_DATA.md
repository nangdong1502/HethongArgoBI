# 📊 TÀI LIỆU API - CHATBOT VỚI DỮ LIỆU MYSQL & SHI

## Tổng quan
Hệ thống đã được nâng cấp để chatbot có thể **ghi ra số liệu cụ thể** từ MySQL database và kết quả SHI (Seasonal Health Index).

## 🆕 Các API Mới

### 1. **GET /season-statistics**
Lấy thống kê tổng quan về mùa vụ hiện tại

**Response:**
```json
{
  "success": true,
  "data": {
    "season_id": 1,
    "crop_name": "Lúa",
    "start_date": "2026-01-01",
    "end_date": "2026-04-30",
    "growth_stage": "Flowering",
    "days_since_start": 13,
    "total_care_activities": 15,
    "total_weather_records": 13
  }
}
```

**Ý nghĩa:**
- Số ngày đã trồng từ lúc bắt đầu
- Tổng số lần đã chăm sóc cây
- Tổng số bản ghi thời tiết đã thu thập

---

### 2. **GET /care-history**
Lấy lịch sử 5 hoạt động chăm sóc gần nhất

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "date": "2026-01-13",
      "type": "Watering",
      "score": 85,
      "notes": "Tưới nước đầy đủ"
    },
    {
      "date": "2026-01-12",
      "type": "Fertilizing",
      "score": 90,
      "notes": "Bón phân NPK"
    }
  ]
}
```

**Ý nghĩa:**
- Xem lại các hoạt động chăm sóc đã thực hiện
- Điểm số đánh giá chất lượng chăm sóc
- Ghi chú chi tiết từng hoạt động

---

### 3. **GET /weather-details**
Lấy dữ liệu thời tiết chi tiết 7 ngày gần nhất

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "date": "2026-01-14",
      "temp": 27.5,
      "rain": 10.2,
      "humidity": 75.0,
      "weather_score": 85,
      "condition": "Sunny"
    },
    {
      "date": "2026-01-13",
      "temp": 28.0,
      "rain": 5.0,
      "humidity": 70.0,
      "weather_score": 80,
      "condition": "Partly Cloudy"
    }
  ]
}
```

**Ý nghĩa:**
- Theo dõi xu hướng thời tiết (tăng/giảm)
- Nhiệt độ, lượng mưa, độ ẩm cụ thể từng ngày
- Điều kiện thời tiết tổng quát

---

### 4. **GET /shi-index**
Lấy chỉ số SHI (Seasonal Health Index) - Chỉ số sức khỏe mùa vụ

**Response:**
```json
{
  "success": true,
  "data": {
    "shi_score": 73.5,
    "status": "Tốt",
    "weather": 85.2,
    "care": 88.5,
    "growth_stage": "Flowering",
    "temp_avg": 27.3,
    "temp_min": 22.0,
    "temp_max": 32.5,
    "rain": 12.5,
    "humidity_avg": 72.5,
    "humidity_min": 60.0,
    "humidity_max": 85.0,
    "alerts": ["🌧️ Nguy cơ rửa trôi phân"]
  }
}
```

**Công thức SHI:**
```
SHI = 30% × Weather Score + 40% × Care Score + 30% × Growth Stage Score
```

**Đánh giá:**
- SHI ≥ 70: **Tốt** ✅
- 50 ≤ SHI < 70: **Trung bình** ⚠️
- SHI < 50: **Kém** ❌

---

### 5. **GET /full-report**
Lấy báo cáo đầy đủ bao gồm tất cả dữ liệu

**Response:**
```json
{
  "success": true,
  "data": {
    "shi_index": { /* ... */ },
    "season_statistics": { /* ... */ },
    "care_history": [ /* ... */ ],
    "weather_details": [ /* ... */ ],
    "formatted_context": "=== THÔNG TIN MÙA VỤ ===\n..."
  }
}
```

**Ý nghĩa:**
- Tổng hợp toàn bộ dữ liệu trong 1 request
- `formatted_context`: Text được format sẵn để gửi cho AI
- Tiết kiệm số lượng API calls

---

### 6. **GET /conversational-bi**
API Chatbot - Trả lời câu hỏi bằng ngôn ngữ tự nhiên với dữ liệu thực

**Parameters:**
- `question` (string, optional): Câu hỏi của người dùng

**Example:**
```
GET /conversational-bi?question=Mùa vụ này có ổn không?
```

**Response:**
```json
{
  "success": true,
  "pipeline": "User → SQL + Weather → SHI → Vertex AI → Recommendation",
  "question": "Mùa vụ này có ổn không?",
  "ai_response": "📊 **Tổng quan mùa vụ**\n\nMùa vụ Lúa hiện tại đang ở giai đoạn Flowering...",
  "shi_data": { /* ... */ },
  "season_data": { /* ... */ }
}
```

**Đặc điểm:**
- ✅ AI sử dụng dữ liệu thực từ MySQL
- ✅ Trích dẫn số liệu cụ thể (điểm SHI, nhiệt độ, số lần chăm sóc...)
- ✅ Phân tích xu hướng từ dữ liệu 7 ngày
- ✅ Đưa ra khuyến nghị dựa trên số liệu

---

## 🔧 Cải tiến Backend

### File: `analytics.py`

#### **Hàm mới 1: `get_season_statistics()`**
```python
def get_season_statistics():
    """Lấy thống kê tổng hợp về mùa vụ hiện tại"""
    # SQL Query: JOIN Season + care_log + weather_daily
    # Return: season_id, crop_name, dates, care_count, weather_count
```

#### **Hàm mới 2: `get_care_history_details()`**
```python
def get_care_history_details():
    """Lấy chi tiết 5 bản ghi chăm sóc gần nhất"""
    # SQL Query: SELECT TOP 5 từ care_log ORDER BY date DESC
    # Return: List[{date, type, score, notes}]
```

#### **Hàm mới 3: `get_weather_details()`**
```python
def get_weather_details():
    """Lấy dữ liệu thời tiết 7 ngày gần nhất"""
    # SQL Query: SELECT TOP 7 từ weather_daily ORDER BY date DESC
    # Return: List[{date, temp, rain, humidity, condition}]
```

#### **Hàm cải tiến: `build_context_for_ai()`**
Được nâng cấp để bao gồm:
- ✅ Thông tin tổng quan mùa vụ
- ✅ Chỉ số SHI chi tiết
- ✅ Dữ liệu thời tiết 7 ngày
- ✅ Lịch sử chăm sóc 5 lần gần nhất
- ✅ Cảnh báo (nếu có)

**Context mẫu gửi cho AI:**
```
=== THÔNG TIN MÙA VỤ ===
Mã mùa vụ: 1
Loại cây trồng: Lúa
Số ngày đã trồng: 13 ngày
Tổng số hoạt động chăm sóc: 15 lần

=== CHỈ SỐ SHI ===
🎯 Điểm SHI: 73.5/100
📊 Đánh giá: Tốt

=== DỮ LIỆU THỜI TIẾT ===
Nhiệt độ trung bình: 27.3°C
Thời tiết 7 ngày gần nhất:
  1. 2026-01-14: 27.5°C, Mưa: 10mm...
  2. 2026-01-13: 28.0°C, Mưa: 5mm...

=== LỊCH SỬ CHĂM SÓC ===
  1. 2026-01-13 - Watering: Điểm 85/100
  2. 2026-01-12 - Fertilizing: Điểm 90/100
```

---

### File: `ai.py`

#### **Cải tiến CONVERSATIONAL_BI_PROMPT**
Prompt mới yêu cầu AI:
- ✅ PHẢI trích dẫn 5-7 số liệu cụ thể
- ✅ PHẢI phân tích xu hướng từ dữ liệu 7 ngày
- ✅ PHẢI nêu cụ thể các hoạt động chăm sóc gần đây
- ✅ KHÔNG được trả lời chung chung

**Cấu trúc trả lời của AI:**
1. 📊 Tổng quan mùa vụ (với số ngày, điểm SHI)
2. 📈 Phân tích số liệu chi tiết (điểm chăm sóc, xu hướng thời tiết)
3. ⚠️ Cảnh báo (từ hệ thống)
4. 💡 Khuyến nghị hành động (2-3 hành động cụ thể)

---

## 📝 Cách test

### 1. Chạy server
```bash
cd HTKDTM-main/BE
uvicorn main:app --reload
```

### 2. Chạy script test
```bash
python test_detailed_data.py
```

### 3. Test thủ công
```bash
# Test thống kê mùa vụ
curl http://127.0.0.1:8000/season-statistics

# Test lịch sử chăm sóc
curl http://127.0.0.1:8000/care-history

# Test thời tiết
curl http://127.0.0.1:8000/weather-details

# Test chatbot
curl "http://127.0.0.1:8000/conversational-bi?question=Mùa vụ này có ổn không?"
```

---

## 🎯 Lợi ích

### Trước khi cải tiến:
- ❌ AI chỉ có dữ liệu tổng quan
- ❌ Không biết lịch sử chăm sóc chi tiết
- ❌ Không biết xu hướng thời tiết
- ❌ Thiếu số liệu cụ thể

### Sau khi cải tiến:
- ✅ AI có đầy đủ dữ liệu từ MySQL
- ✅ Biết rõ 5 hoạt động chăm sóc gần nhất
- ✅ Phân tích xu hướng thời tiết 7 ngày
- ✅ Trích dẫn số liệu cụ thể (ngày, điểm, nhiệt độ...)
- ✅ Đưa ra khuyến nghị chính xác hơn

---

## 📊 Ví dụ câu trả lời của Chatbot

**Câu hỏi:** "Mùa vụ này có ổn không?"

**Trả lời (có số liệu cụ thể):**
```
📊 **Tổng quan mùa vụ Lúa**

Mùa vụ hiện tại đã trồng được 13 ngày, đang ở giai đoạn Flowering. 
Điểm SHI đạt 73.5/100 - Đánh giá: Tốt ✅

📈 **Phân tích số liệu chi tiết**

• Điểm chăm sóc: 88.5/100 (đã thực hiện 15 lần chăm sóc)
• Điểm thời tiết: 85.2/100
• Nhiệt độ trung bình: 27.3°C (khoảng 22°C - 32.5°C)
• Lượng mưa trung bình: 12.5mm
• Độ ẩm trung bình: 72.5% (60% - 85%)

Xu hướng 7 ngày gần đây: Nhiệt độ tăng nhẹ, lượng mưa ổn định.

Hoạt động chăm sóc gần đây:
- 13/01: Watering - Điểm 85/100
- 12/01: Fertilizing - Điểm 90/100

⚠️ **Cảnh báo**
🌧️ Nguy cơ rửa trôi phân do lượng mưa

💡 **Khuyến nghị**
1. Tiếp tục theo dõi nhiệt độ cao (>32°C)
2. Cân nhắc bón phân bổ sung sau mưa
3. Duy trì tưới nước đều đặn
```

---

## 🔗 Liên kết

- [FastAPI Docs](http://127.0.0.1:8000/docs) - Swagger UI để test API
- [Database Schema](quick_setup.sql) - Cấu trúc database
- [Test Script](test_detailed_data.py) - Script test tự động
