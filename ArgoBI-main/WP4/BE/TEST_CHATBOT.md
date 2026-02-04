# 🧪 TEST CHATBOT - Hiển thị số liệu cụ thể

## ✅ Đã sửa xong!

Chatbot giờ đây sẽ **LUÔN LUÔN** hiển thị số liệu cụ thể từ MySQL và không còn nói "tôi không có dữ liệu".

## 🔧 Những gì đã sửa:

1. **Cải thiện prompt AI** - Bắt buộc AI phải:
   - Trích dẫn điểm SHI cụ thể từ dữ liệu
   - Nêu rõ nhiệt độ, độ ẩm, số lần chăm sóc
   - Không được nói "không có dữ liệu" khi đã có dữ liệu

2. **Format lại prompt** - Đặt dữ liệu lên đầu với tiêu đề rõ ràng

3. **Nhấn mạnh SHI = Seasonal Health Index** (không phải Sustainable Harvest Index)

## 📝 Test nhanh

### Cách 1: Browser
```
http://127.0.0.1:8000/conversational-bi?question=Mùa vụ này có ổn không
```

### Cách 2: Python
```python
import requests

response = requests.get(
    "http://127.0.0.1:8000/conversational-bi",
    params={"question": "Mùa vụ này có ổn không?"}
)

print(response.json()["ai_response"])
```

### Cách 3: Command Line
```bash
curl "http://127.0.0.1:8000/conversational-bi?question=Mùa%20vụ%20này%20có%20ổn%20không"
```

## 🎯 Kết quả mong đợi

AI sẽ trả lời với **SỐ LIỆU CỤ THỂ**:

```
Điểm SHI đạt 85.3/100, cho thấy sức khỏe mùa vụ đang ở mức Tốt.

Phân tích chi tiết:
• Thời tiết: Nhiệt độ trung bình là 23.5°C, dao động từ 22.8°C đến 24.2°C
• Độ ẩm trung bình là 68%, dao động từ 65% đến 72%
• Lượng mưa trung bình: 1.5 mm
• Điểm thời tiết: 75/100
• Chăm sóc: Đã có 6 lần chăm sóc, điểm chăm sóc 82/100
• Giai đoạn: Thu hoạch, đã trồng 378 ngày

Khuyến nghị:
1. Theo dõi chặt chẽ thời tiết
2. Tối ưu hóa tưới tiêu (lượng mưa thấp)
3. Đánh giá hiệu quả thuốc trừ sâu
```

## ❌ Không còn xuất hiện:

- ~~"Tôi không có dữ liệu cụ thể về chỉ số SHI"~~
- ~~"SHI là Sustainable Harvest Index"~~
- ~~Câu trả lời chung chung không có số liệu~~

## 🔍 Debug nếu vẫn gặp vấn đề

### 1. Kiểm tra dữ liệu có trong database
```bash
cd HTKDTM-main/BE
python -c "from analytics import get_shi_index; import json; print(json.dumps(get_shi_index(), indent=2))"
```

### 2. Kiểm tra context gửi cho AI
```bash
python -c "from analytics import build_context_for_ai; print(build_context_for_ai())"
```

### 3. Kiểm tra API trực tiếp
```bash
curl http://127.0.0.1:8000/full-report
```

## 📊 Các API khác để lấy số liệu

- `/shi-index` - Chỉ số SHI
- `/season-statistics` - Thống kê mùa vụ
- `/care-history` - Lịch sử chăm sóc
- `/weather-details` - Dữ liệu thời tiết
- `/full-report` - Báo cáo đầy đủ

## 🎓 Giải thích SHI

**SHI = Seasonal Health Index (Chỉ số Sức khỏe Mùa vụ)**

Công thức:
```
SHI = 30% × Điểm thời tiết + 40% × Điểm chăm sóc + 30% × Điểm giai đoạn sinh trưởng
```

Đánh giá:
- ≥ 70: **Tốt** ✅
- 50-69: **Trung bình** ⚠️
- < 50: **Kém** ❌

---

💡 **Lưu ý**: Chatbot giờ sẽ LUÔN trích dẫn số liệu từ database MySQL và không còn nói "không có dữ liệu"!
