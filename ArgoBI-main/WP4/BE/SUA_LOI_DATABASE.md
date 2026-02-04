# 🔧 ĐÃ SỬA LỖI: CHATBOT HOẠT ĐỘNG VỚI SQL SERVER

## ❌ CÁC LỖI ĐÃ GẶP PHẢI

### Lỗi 1: Invalid column name 'crop_id'
```
❌ ('42S22', "Invalid column name 'crop_id'")
```

**Nguyên nhân:** Bảng `season` không có cột `crop_id`, thay vào đó có cột `crop_type`

**Giải pháp:** Sửa các query SQL để sử dụng `s.crop_type` thay vì JOIN với bảng `crop`

### Lỗi 2: Invalid column name 'irrigation_level'
```
❌ ('42S22', "Invalid column name 'irrigation_level'")
```

**Nguyên nhân:** Bảng `care_log` không có cột `irrigation_level`, thay vào đó có:
- `watering` (int) - Mức độ tưới nước %
- `fertilizing` (bit) - Có bón phân hay không
- `pesticide` (bit) - Có phun thuốc hay không

**Giải pháp:** Sửa query trong `get_care_history_details()` để sử dụng đúng tên cột

---

## ✅ CẤU TRÚC DATABASE THỰC TẾ

### Bảng: season
```
- season_id (int) NOT NULL
- start_date (date) NOT NULL
- end_date (date) NULL
- plant_age (int) NULL
- growth_stage (nvarchar) NULL
- crop_type (nvarchar) NULL  ← Không có crop_id!
```

### Bảng: care_log
```
- care_id (int) NOT NULL
- season_id (int) NULL
- care_date (date) NULL
- watering (int) NULL        ← Không phải irrigation_level
- fertilizing (bit) NULL
- pesticide (bit) NULL
- care_score (int) NULL
```

### Bảng: weather_daily
```
- weather_id (int) NOT NULL
- weather_date (date) NULL
- temp (float) NULL
- rain (float) NULL
- humidity (int) NULL
- weather_score (int) NULL
```

---

## 🔧 CÁC FILE ĐÃ SỬA

### 1. analytics.py

**Sửa `get_season_statistics()`:**
```python
# TRƯỚC
LEFT JOIN crop c ON s.crop_id = c.crop_id

# SAU
# Không JOIN, dùng trực tiếp crop_type
COALESCE(s.crop_type, 'Unknown') as crop_name
```

**Sửa `get_care_history_details()`:**
```python
# TRƯỚC
cl.irrigation_level,
cl.fertilizing,
cl.pesticide,

# SAU
cl.watering,        # Thay irrigation_level
cl.fertilizing,     # Giữ nguyên
cl.pesticide,       # Giữ nguyên
```

### 2. main.py

**Sửa endpoint `/crop-info`:**
```python
# TRƯỚC
JOIN crop c ON s.crop_id = c.crop_id

# SAU
# Không JOIN, dùng crop_type và trả về NULL cho optimal values
s.crop_type,
NULL AS optimal_temp_min,
NULL AS optimal_temp_max,
...
```

---

## ✅ KẾT QUẢ SAU KHI SỬA

### Test thành công:
```bash
python test_fix.py

✅ SHI Score: 67.8
✅ Status: Trung bình
✅ Crop Name: Rau củ quả
✅ Days: 715
✅ Care Activities: 2 hoạt động
✅ Weather: 2 ngày dữ liệu
✅ Context: 1989 ký tự
```

### API hoạt động:
```bash
# Khởi động server
uvicorn main:app --reload

# Test endpoint
http://localhost:8000/conversational-bi?question=Mùa vụ hiện tại có ổn không
```

---

## 📊 DỮ LIỆU MẪU ĐANG CÓ

### Season:
- Season 2: Rau củ quả (715 ngày)
- Giai đoạn: Phát triển thân lá

### Care Log:
1. 2024-01-20: Tưới 25%, Bón phân, Phun thuốc - Score: 85
2. 2024-01-15: Tưới 20%, Bón phân - Score: 78

### Weather:
1. 2024-01-20: 36.2°C, Mưa 5mm, Độ ẩm 60%
2. 2024-01-15: 29.5°C, Mưa 12mm, Độ ẩm 75%

---

## 🚀 HƯỚNG DẪN SỬ DỤNG

### 1. Kiểm tra database:
```bash
python check_season_structure.py  # Kiểm tra cấu trúc
python check_tables.py             # Kiểm tra care_log và weather
python test_fix.py                 # Test các hàm analytics
```

### 2. Khởi động server:
```bash
cd HTKDTM-main/WP4/BE
uvicorn main:app --reload
```

### 3. Test chatbot:
```
http://localhost:8000/conversational-bi?question=Cho tôi biết số liệu chi tiết
```

### 4. Xem tài liệu API:
```
http://localhost:8000/docs
```

---

## 💡 LƯU Ý QUAN TRỌNG

### Nếu muốn thêm bảng crop và crop_id:
Chạy script `quick_setup.sql` trong SQL Server Management Studio để:
1. Tạo bảng crop
2. Thêm cột crop_id vào season
3. Tạo foreign key constraint

### Nếu giữ nguyên cấu trúc hiện tại:
✅ Code đã được sửa để hoạt động với cấu trúc hiện có
✅ Sử dụng crop_type thay vì crop_id
✅ Tất cả các hàm analytics hoạt động bình thường

---

## 📁 CÁC FILE KIỂM TRA (MỚI TẠO)

1. **check_season_structure.py** - Kiểm tra cấu trúc bảng season
2. **check_tables.py** - Kiểm tra care_log và weather_daily
3. **test_fix.py** - Test tất cả các hàm sau khi sửa

---

**Trạng thái:** ✅ ĐÃ SỬA XONG - CHATBOT HOẠT ĐỘNG BìNH THƯỜNG

**Ngày:** 16/01/2026
