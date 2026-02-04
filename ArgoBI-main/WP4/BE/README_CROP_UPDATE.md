# 🌾 Cập nhật Database: Thêm bảng Crop và tính SHI mới

## 📋 Tổng quan

Cập nhật này bổ sung:
1. **Bảng `crop`**: Lưu thông tin cây trồng (nhiệt độ tối ưu, độ ẩm, nhu cầu nước)
2. **Công thức SHI mới**: `SHI = 0.6 × care_score + 0.4 × weather_score`
3. **So sánh điều kiện thực tế vs tối ưu**: Chatbot sẽ đánh giá điều kiện môi trường so với yêu cầu của cây trồng

---

## 🚀 Hướng dẫn thực hiện

### Bước 1: Chạy SQL Script

Mở **SQL Server Management Studio** và chạy file:
```
setup_crop_table.sql
```

Hoặc copy-paste các câu lệnh sau:

```sql
-- 1. Tạo bảng crop
CREATE TABLE crop (
    crop_id INT IDENTITY(1,1) PRIMARY KEY,
    crop_name NVARCHAR(100),
    optimal_temp_min DECIMAL(4,1),
    optimal_temp_max DECIMAL(4,1),
    optimal_humidity INT,
    water_need NVARCHAR(50)
);

-- 2. Thêm dữ liệu cây trồng
INSERT INTO crop (crop_name, optimal_temp_min, optimal_temp_max, optimal_humidity, water_need)
VALUES
(N'Lúa', 25, 35, 80, N'Cao'),
(N'Cà phê', 18, 30, 75, N'Trung bình'),
(N'Hồ tiêu', 20, 32, 78, N'Trung bình'),
(N'Thanh long', 22, 35, 65, N'Thấp'),
(N'Chuối', 26, 35, 85, N'Cao'),
(N'Xoài', 24, 34, 70, N'Trung bình'),
(N'Cam', 20, 30, 75, N'Trung bình'),
(N'Điều', 24, 36, 60, N'Thấp');

-- 3. Liên kết season với crop
ALTER TABLE season ADD crop_id INT;
ALTER TABLE season ADD CONSTRAINT fk_season_crop
FOREIGN KEY (crop_id) REFERENCES crop(crop_id);
```

### Bước 2: Kiểm tra kết quả

Test query SHI:
```sql
SELECT 
    s.season_id,
    c.crop_name,
    s.growth_stage,
    ROUND(AVG(cl.care_score), 1) AS care_score,
    ROUND(AVG(w.weather_score), 1) AS weather_score,
    ROUND(0.6 * AVG(cl.care_score) + 0.4 * AVG(w.weather_score), 2) AS SHI
FROM season s
JOIN crop c ON s.crop_id = c.crop_id
JOIN care_log cl ON s.season_id = cl.season_id
JOIN weather_daily w ON w.weather_date BETWEEN s.start_date AND s.end_date
GROUP BY s.season_id, c.crop_name, s.growth_stage
ORDER BY s.season_id;
```

### Bước 3: Test API Endpoints

```bash
# 1. Test thông tin crop
curl http://localhost:8000/crop-info

# 2. Test SHI index
curl http://localhost:8000/shi-index

# 3. Test conversational BI
curl -X POST http://localhost:8000/conversational-bi \
  -H "Content-Type: application/json" \
  -d '{"question": "Mùa vụ lúa này có ổn không?"}'
```

---

## 📊 Công thức SHI mới

### Công thức cũ (phức tạp):
```
SHI = (care_score × 40%) + (weather_score × 30%) + 
      (temp_score × 15%) + (rain_score × 15%)
```

### Công thức mới (đơn giản hơn):
```
SHI = 0.6 × care_score + 0.4 × weather_score
```

**Ưu điểm:**
- ✅ Đơn giản, dễ hiểu
- ✅ Tập trung vào 2 yếu tố chính: Chăm sóc (60%) và Thời tiết (40%)
- ✅ Dữ liệu lấy trực tiếp từ database (không cần tính toán phụ)

---

## 🌡️ So sánh điều kiện tối ưu

Chatbot giờ sẽ so sánh:

| Thông số | Tối ưu (từ bảng crop) | Thực tế (từ sensor) | Đánh giá |
|----------|----------------------|---------------------|----------|
| Nhiệt độ | 25-35°C (Lúa) | 28°C | ✅ OK |
| Độ ẩm | 80% (Lúa) | 75% | ⚠️ Thấp 5% |
| Nước | Cao (Lúa) | - | - |

---

## 🤖 Kết quả Chatbot

**Câu hỏi:** "Mùa vụ lúa này có ổn không?"

**Trả lời mới (có optimal data):**
```
📊 **Tổng quan mùa vụ Lúa #1**
- Giai đoạn: Sinh trưởng
- Điểm SHI: 85.2/100 → Đánh giá: Tốt

🌡️ **Điều kiện môi trường:**
- Nhiệt độ: 28°C ✅ (trong khoảng tối ưu 25-35°C)
- Độ ẩm: 75% ⚠️ (thấp hơn 5% so với tối ưu 80%)
- Điểm chăm sóc: 85.3/100
- Điểm thời tiết: 85.0/100

📈 **Công thức SHI:**
SHI = 0.6 × 85.3 + 0.4 × 85.0 = 85.2

💡 **Khuyến nghị:**
1. Tăng tưới tiêu để đạt độ ẩm 80% (hiện tại 75%)
2. Duy trì chế độ chăm sóc hiện tại
3. Theo dõi sâu bệnh (pest_level: 15%)
```

---

## 📁 Files đã thay đổi

1. **`analytics.py`**:
   - `get_current_season_data()`: JOIN với bảng `crop`
   - `get_shi_index()`: Công thức mới `0.6 * care + 0.4 * weather`
   - `build_context_for_ai()`: So sánh optimal vs thực tế

2. **`main.py`**:
   - Endpoint mới: `/crop-info` - Xem SHI của tất cả mùa vụ

3. **`setup_crop_table.sql`**:
   - Script tạo bảng `crop` và dữ liệu mẫu

---

## ✅ Checklist

- [ ] Chạy `setup_crop_table.sql` trong SQL Server
- [ ] Test query SHI thành công
- [ ] Khởi động server: `uvicorn main:app --reload`
- [ ] Test `/crop-info` endpoint
- [ ] Test `/conversational-bi` với câu hỏi về cây trồng
- [ ] Kiểm tra chatbot có so sánh optimal vs thực tế

---

## 🆘 Troubleshooting

### Lỗi: "Invalid column name 'crop_id'"
➡️ Bạn chưa chạy `ALTER TABLE season ADD crop_id INT`

### Lỗi: Foreign key constraint
➡️ Xóa dữ liệu cũ: `DELETE FROM season` trước khi thêm constraint

### Chatbot không hiện optimal data
➡️ Kiểm tra log: `📊 [DEBUG] Season data` phải có `optimal_temp_min`

---

## 📞 Liên hệ

Nếu gặp vấn đề, kiểm tra:
1. SQL Server đang chạy
2. Database `KDTM` tồn tại
3. Bảng `crop` đã có dữ liệu: `SELECT * FROM crop`
