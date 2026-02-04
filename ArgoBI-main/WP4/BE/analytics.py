from database import get_connection

# =============================
# 1. Quy đổi growth_stage → Growth score
# =============================
def growth_to_score(stage: str) -> int:
    mapping = {
        "Germination": 30,
        "Vegetative": 60,
        "Flowering": 80,
        "Fruiting": 90,
        "Harvest": 100
    }
    return mapping.get(stage, 50)

# =============================
# 2. Tính SHI
# =============================
def calculate_shi(weather, care, growth_stage):
    growth = growth_to_score(growth_stage)
    shi = 0.3 * weather + 0.4 * care + 0.3 * growth
    return round(shi, 2)

# =============================
# 3. Sinh cảnh báo
# =============================
def generate_alerts(shi, temp, rain, care, humidity):
    alerts = []

    if shi < 50:
        alerts.append("⚠️ Nguy cơ mùa vụ kém")

    if temp > 35:
        alerts.append("🔥 Stress nhiệt")

    if rain > 80:
        alerts.append("🌧️ Nguy cơ rửa trôi phân")

    if care < 60:
        alerts.append("🧑‍🌾 Cần tăng cường chăm sóc")

    if humidity is not None and humidity < 30:
        alerts.append("💧 Độ ẩm thấp - Cần tưới")

    if humidity is not None and humidity > 90:
        alerts.append("💦 Độ ẩm cao - Nguy cơ nấm bệnh")

    return alerts

# =============================
# 4. Query dữ liệu + Tính SHI (mở rộng: thêm độ ẩm và range nhiệt)
# =============================
def get_shi_index(crop_filter=None):
    """Tính chỉ số SHI cho mùa vụ
    Args:
        crop_filter: Lọc theo loại cây (nếu None thì lấy mùa vụ mới nhất)
    """
    conn = get_connection()
    cursor = conn.cursor()

    if crop_filter:
        cursor.execute("""
            SELECT TOP 1
                s.season_id,
                s.growth_stage,
                AVG(w.weather_score) AS weather,
                AVG(w.temp) AS temp_avg,
                MIN(w.temp) AS temp_min,
                MAX(w.temp) AS temp_max,
                AVG(w.rain) AS rain,
                AVG(w.humidity) AS humidity_avg,
                MIN(w.humidity) AS humidity_min,
                MAX(w.humidity) AS humidity_max,
                AVG(c.care_score) AS care
            FROM season s
            JOIN weather_daily w ON w.weather_date BETWEEN s.start_date AND s.end_date
            JOIN care_log c ON c.season_id = s.season_id
            WHERE s.crop_type LIKE N'%' + ? + N'%'
            GROUP BY s.season_id, s.growth_stage
            ORDER BY MAX(s.start_date) DESC
        """, (crop_filter,))
    else:
        cursor.execute("""
            SELECT TOP 1
                s.season_id,
                s.growth_stage,
                AVG(w.weather_score) AS weather,
                AVG(w.temp) AS temp_avg,
                MIN(w.temp) AS temp_min,
                MAX(w.temp) AS temp_max,
                AVG(w.rain) AS rain,
                AVG(w.humidity) AS humidity_avg,
                MIN(w.humidity) AS humidity_min,
                MAX(w.humidity) AS humidity_max,
                AVG(c.care_score) AS care
            FROM season s
            JOIN weather_daily w ON w.weather_date BETWEEN s.start_date AND s.end_date
            JOIN care_log c ON c.season_id = s.season_id
            GROUP BY s.season_id, s.growth_stage
            ORDER BY MAX(s.start_date) DESC
        """)

    row = cursor.fetchone()
    conn.close()

    if not row:
        return {
            "shi_score": None,
            "status": "Không có dữ liệu",
            "weather": None,
            "care": None,
            "growth_stage": None,
            "temp_avg": None,
            "temp_min": None,
            "temp_max": None,
            "rain": None,
            "humidity_avg": None,
            "humidity_min": None,
            "humidity_max": None,
            "alerts": []
        }

    (season_id, growth_stage, weather, temp_avg, temp_min, temp_max,
     rain, humidity_avg, humidity_min, humidity_max, care) = row

    shi = calculate_shi(weather, care, growth_stage)
    alerts = generate_alerts(shi, temp_avg, rain, care, humidity_avg)

    status = "Tốt" if shi >= 70 else "Trung bình" if shi >= 50 else "Kém"

    return {
        "shi_score": shi,
        "status": status,
        "weather": round(weather, 2) if weather is not None else None,
        "care": round(care, 2) if care is not None else None,
        "growth_stage": growth_stage,
        "temp_avg": round(temp_avg, 1) if temp_avg is not None else None,
        "temp_min": round(temp_min, 1) if temp_min is not None else None,
        "temp_max": round(temp_max, 1) if temp_max is not None else None,
        "rain": round(rain, 1) if rain is not None else None,
        "humidity_avg": round(humidity_avg, 1) if humidity_avg is not None else None,
        "humidity_min": round(humidity_min, 1) if humidity_min is not None else None,
        "humidity_max": round(humidity_max, 1) if humidity_max is not None else None,
        "alerts": alerts
    }

# =============================
# 5. Context cho AI  ⭐ CỰC QUAN TRỌNG
# =============================
def build_context_for_ai(user_question=None):
    """Xây dựng context từ database cho AI
    Args:
        user_question: Câu hỏi của người dùng (để phát hiện loại cây)
    """
    # Phát hiện loại cây từ câu hỏi
    crop_filter = None
    if user_question:
        crop_filter = detect_crop_from_question(user_question)
        if crop_filter:
            print(f"🔍 [Analytics] Phát hiện cây trồng: {crop_filter}")
    
    # Lấy dữ liệu với filter
    shi = get_shi_index(crop_filter)
    season_stats = get_season_statistics(crop_filter)
    
    # Nếu không tìm thấy dữ liệu cho cây cụ thể, trả về thông báo
    if not season_stats and crop_filter:
        return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ KHÔNG TÌM THẤY DỮ LIỆU
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Không tìm thấy mùa vụ nào của cây "{crop_filter}" trong database.

Các loại cây có sẵn trong hệ thống:
{get_available_crops()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    care_history = get_care_history_details()
    weather_details = get_weather_details()

    # Phần 1: Thông tin tổng quan mùa vụ
    season_info = ""
    if season_stats:
        season_info = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 THÔNG TIN MÙA VỤ HIỆN TẠI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Mã mùa vụ: {season_stats['season_id']}
• Loại cây trồng: {season_stats['crop_name']}
• Ngày bắt đầu: {season_stats['start_date']}
• Ngày kết thúc dự kiến: {season_stats['end_date']}
• Giai đoạn sinh trưởng: {season_stats['growth_stage']}
• Số ngày đã trồng: {season_stats['days_since_start']} ngày
• Tổng số hoạt động chăm sóc: {season_stats['total_care_activities']} lần
• Tổng số bản ghi thời tiết: {season_stats['total_weather_records']} ngày

"""

    # Phần 2: Chỉ số SHI và đánh giá
    shi_info = f"""━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 CHỈ SỐ SHI (Seasonal Health Index - Sức khỏe mùa vụ)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⭐ Điểm SHI tổng thể: {shi['shi_score']}/100
📊 Đánh giá: {shi['status']}

Các chỉ số thành phần:
  • Điểm thời tiết (Weather Score): {shi['weather']}/100
  • Điểm chăm sóc (Care Score): {shi['care']}/100
  • Giai đoạn sinh trưởng: {shi['growth_stage']}

📐 Công thức SHI: 30% Thời tiết + 40% Chăm sóc + 30% Giai đoạn sinh trưởng

"""

    # Phần 3: Dữ liệu thời tiết chi tiết
    weather_info = f"""━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌤️ DỮ LIỆU THỜI TIẾT TỪ SQL SERVER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Trung bình toàn mùa vụ:
  • Nhiệt độ trung bình: {shi['temp_avg']}°C
  • Khoảng nhiệt độ: {shi['temp_min']}°C đến {shi['temp_max']}°C
  • Lượng mưa trung bình: {shi['rain']} mm
  • Độ ẩm trung bình: {shi['humidity_avg']}%
  • Khoảng độ ẩm: {shi['humidity_min']}% đến {shi['humidity_max']}%

📅 Chi tiết 7 ngày gần nhất:
"""
    for i, w in enumerate(weather_details, 1):
        weather_info += f"  {i}. Ngày {w['date']}: Nhiệt độ {w['temp']}°C, Mưa {w['rain']}mm, Độ ẩm {w['humidity']}%, Điều kiện: {w['condition']}\n"

    # Phần 4: Lịch sử chăm sóc
    care_info = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧑‍🌾 LỊCH SỬ CHĂM SÓC (5 hoạt động gần nhất)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Điểm chăm sóc trung bình: {shi['care']}/100
Tổng số hoạt động: {season_stats['total_care_activities'] if season_stats else 'N/A'} lần

Chi tiết hoạt động:
"""
    for i, care in enumerate(care_history, 1):
        care_info += f"  {i}. Ngày {care['date']} - {care['type']}: Điểm {care['score']}/100 - {care['notes']}\n"

    # Phần 5: Cảnh báo
    alerts_info = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ CẢNH BÁO VÀ LƯU Ý
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    if shi['alerts']:
        for alert in shi['alerts']:
            alerts_info += f"  • {alert}\n"
    else:
        alerts_info += "  ✅ Không có cảnh báo - Mùa vụ đang trong tình trạng tốt\n"
    
    alerts_info += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"

    # Tổng hợp context
    context = season_info + shi_info + weather_info + care_info + alerts_info
    return context

# =============================
# 6. Lấy dữ liệu mùa vụ
# =============================
def get_current_season_data():
    return get_shi_index()

# =============================
# 7. Lấy lịch sử chăm sóc chi tiết
# =============================
def get_care_history_details():
    """Lấy chi tiết 5 bản ghi chăm sóc gần nhất"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT TOP 5
            cl.care_date,
            cl.watering,
            cl.fertilizing,
            cl.pesticide,
            cl.care_score
        FROM care_log cl
        JOIN season s ON cl.season_id = s.season_id
        ORDER BY cl.care_date DESC
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    care_list = []
    for row in rows:
        # Tạo mô tả hoạt động dựa trên các cột
        activities = []
        if row[1]:  # watering
            activities.append(f"Tưới nước: {row[1]}%")
        if row[2]:  # fertilizing (bit = True/False)
            activities.append("Bón phân")
        if row[3]:  # pesticide (bit = True/False)
            activities.append("Phun thuốc trừ sâu")
        
        care_type = ", ".join(activities) if activities else "Chăm sóc chung"
        
        care_list.append({
            "date": str(row[0]),
            "type": care_type,
            "score": row[4],
            "notes": care_type
        })
    
    return care_list

# =============================
# 8. Lấy dữ liệu thời tiết chi tiết
# =============================
def get_weather_details():
    """Lấy dữ liệu thời tiết 7 ngày gần nhất"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT TOP 7
            w.weather_date,
            w.temp,
            w.rain,
            w.humidity,
            w.weather_score
        FROM weather_daily w
        ORDER BY w.weather_date DESC
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    weather_list = []
    for row in rows:
        # Xác định điều kiện thời tiết dựa trên temp và rain
        temp = row[1]
        rain = row[2]
        if rain and rain > 50:
            condition = "Mưa to"
        elif rain and rain > 10:
            condition = "Mưa"
        elif temp and temp > 35:
            condition = "Nắng nóng"
        elif temp and temp < 20:
            condition = "Lạnh"
        else:
            condition = "Bình thường"
        
        weather_list.append({
            "date": str(row[0]),
            "temp": round(row[1], 1) if row[1] else None,
            "rain": round(row[2], 1) if row[2] else None,
            "humidity": round(row[3], 1) if row[3] else None,
            "weather_score": row[4],
            "condition": condition
        })
    
    return weather_list

# =============================
# 9. Phát hiện loại cây từ câu hỏi
# =============================
def detect_crop_from_question(question: str) -> str:
    """Phát hiện loại cây trồng từ câu hỏi của người dùng"""
    question_lower = question.lower()
    
    # Danh sách các từ khóa cây trồng
    crop_keywords = {
        "lúa": ["lúa", "lua", "rice", "jasmine", "st24", "st25"],
        "cà chua": ["cà chua", "ca chua", "tomato"],
        "dưa chuột": ["dưa chuột", "dua chuot", "cucumber"],
        "bắp cải": ["bắp cải", "bap cai", "cabbage"],
        "cải thảo": ["cải thảo", "cai thao"],
        "rau muống": ["rau muống", "rau muong"],
        "cà rót": ["cà rót", "ca rot", "eggplant"],
        "ớt": ["ớt", "ot", "pepper"],
        "khoai lang": ["khoai lang"],
        "khoai tây": ["khoai tây", "khoai tay", "potato"],
        "cà rốt": ["cà rốt", "ca rot", "carrot"],
        "xoài": ["xoài", "xoai", "mango"],
        "cam": ["cam", "orange"],
        "bưởi": ["bưởi", "buoi", "pomelo"],
        "thanh long": ["thanh long", "dragon fruit"],
        "nhãn": ["nhãn", "nhan", "longan"],
        "vải": ["vải", "vai", "lychee"],
        "sầu riêng": ["sầu riêng", "sau rieng", "durian"],
        "mít": ["mít", "mit", "jackfruit"],
        "ổi": ["ổi", "oi", "guava"],
        "cà phê": ["cà phê", "ca phe", "coffee", "arabica", "robusta"],
        "cao su": ["cao su", "rubber"],
        "điều": ["điều", "dieu", "cashew"],
        "tiêu": ["tiêu", "tieu", "pepper"],
        "chè": ["chè", "che", "tea"],
        "mía": ["mía", "mia", "sugarcane"],
        "bông": ["bông", "bong", "cotton"],
        "hoa hồng": ["hoa hồng", "hoa hong", "rose"],
        "cúc": ["cúc", "cuc", "chrysanthemum"],
        "đậu": ["đậu", "dau", "bean"],
        "lạc": ["lạc", "lac", "peanut"],
        "ngô": ["ngô", "ngo", "corn", "maize"],
        "dừa": ["dừa", "dua", "coconut"],
        "chuối": ["chuối", "chuoi", "banana"],
        "đu đủ": ["đu đủ", "du du", "papaya"],
        "bí": ["bí", "bi", "squash", "pumpkin"]
    }
    
    # Tìm từ khóa phù hợp
    for crop_name, keywords in crop_keywords.items():
        for keyword in keywords:
            if keyword in question_lower:
                return crop_name
    
    return None  # Không tìm thấy cây cụ thể

# =============================
# Lấy danh sách cây có sẵn trong database
# =============================
def get_available_crops():
    """Lấy danh sách các loại cây đang có trong database"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT DISTINCT crop_type
        FROM season
        ORDER BY crop_type
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        return "Chưa có dữ liệu cây trồng nào"
    
    crop_list = [row[0] for row in rows if row[0]]
    return ", ".join(crop_list)

# =============================
# 10. Lấy thống kê tổng quan mùa vụ
# =============================
def get_season_statistics(crop_filter=None):
    """Lấy thống kê tổng hợp về mùa vụ hiện tại
    Args:
        crop_filter: Lọc theo loại cây (nếu None thì lấy mùa vụ mới nhất)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    if crop_filter:
        # Tìm mùa vụ theo loại cây cụ thể
        cursor.execute("""
            SELECT TOP 1
                s.season_id,
                COALESCE(s.crop_type, 'Unknown') as crop_name,
                s.start_date,
                s.end_date,
                s.growth_stage,
                DATEDIFF(day, s.start_date, GETDATE()) as days_since_start,
                (SELECT COUNT(*) FROM care_log WHERE season_id = s.season_id) as total_care_activities,
                (SELECT COUNT(DISTINCT weather_date) FROM weather_daily WHERE weather_date BETWEEN s.start_date AND GETDATE()) as total_weather_records
            FROM season s
            WHERE s.crop_type LIKE N'%' + ? + N'%'
            ORDER BY s.start_date DESC
        """, (crop_filter,))
    else:
        # Lấy mùa vụ mới nhất
        cursor.execute("""
            SELECT TOP 1
                s.season_id,
                COALESCE(s.crop_type, 'Unknown') as crop_name,
                s.start_date,
                s.end_date,
                s.growth_stage,
                DATEDIFF(day, s.start_date, GETDATE()) as days_since_start,
                (SELECT COUNT(*) FROM care_log WHERE season_id = s.season_id) as total_care_activities,
                (SELECT COUNT(DISTINCT weather_date) FROM weather_daily WHERE weather_date BETWEEN s.start_date AND GETDATE()) as total_weather_records
            FROM season s
            ORDER BY s.start_date DESC
        """)
    
    row = cursor.fetchone()
    conn.close()
    
    if not row:
        return None
    
    return {
        "season_id": row[0],
        "crop_name": row[1],
        "start_date": str(row[2]),
        "end_date": str(row[3]) if row[3] else "Chưa kết thúc",
        "growth_stage": row[4],
        "days_since_start": row[5],
        "total_care_activities": row[6],
        "total_weather_records": row[7]
    }

