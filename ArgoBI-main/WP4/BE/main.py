from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from ai import ask_vertex, analyze_season_health
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

class ConversationalBIRequest(BaseModel):
    question: Optional[str] = None

@app.post("/plant-ai")
def plant_ai(data: Question):
    """
    Plant AI endpoint - Trả lời câu hỏi với SỐ LIỆU CỤ THỂ từ SQL Server
    
    Endpoint này sẽ:
    1. Lấy dữ liệu mùa vụ từ SQL Server
    2. Đưa vào context cho AI
    3. Trả về câu trả lời với số liệu cụ thể
    """
    try:
        # Sử dụng analyze_season_health để lấy dữ liệu từ SQL Server
        result = analyze_season_health(data.question)
        return {"reply": result["ai_response"]}
    except Exception as e:
        return {"reply": f"❌ AI error: {str(e)}"}


# ============================================
# CONVERSATIONAL BI ENDPOINTS
# ============================================

@app.get("/conversational-bi")
def conversational_bi_get(question: Optional[str] = None):
    """
    Conversational BI endpoint (GET method)
    
    Dễ dàng test qua browser:
    http://localhost:8000/conversational-bi
    http://localhost:8000/conversational-bi?question=Mùa vụ này có ổn không?
    """
    try:
        print("\n" + "="*60)
        print("🤖 [CONVERSATIONAL BI] Bắt đầu xử lý câu hỏi...")
        print("="*60)
        
        result = analyze_season_health(question)
        
        print(f"\n✅ [SUCCESS] Đã phân tích xong!")
        print(f"   - SHI Score: {result['shi_data']['shi_score']}/100")
        print(f"   - Đánh giá: {result['shi_data']['status']}")
        print("="*60 + "\n")
        
        return {
            "success": True,
            "data_source": "SQL Server (nếu kết nối thành công) hoặc Mock Data (nếu lỗi)",
            "question": result["question"],
            "ai_response": result["ai_response"],
            "shi_data": result["shi_data"],
            "season_data": result["season_data"]
        }
    except Exception as e:
        print(f"\n❌ [ERROR] {str(e)}\n")
        return {
            "success": False,
            "error": f"❌ Lỗi phân tích: {str(e)}",
            "ai_response": None
        }


@app.post("/conversational-bi")
def conversational_bi_post(data: ConversationalBIRequest):
    """
    Conversational BI endpoint (POST method)
    
    Workflow:
    1. Nhận câu hỏi từ user (vd: "Mùa vụ này có ổn không?")
    2. Query dữ liệu SHI từ database
    3. Đưa số liệu + context vào prompt
    4. Vertex AI diễn giải bằng ngôn ngữ tự nhiên + khuyến nghị
    
    Request body:
        {"question": "Mùa vụ này có ổn không?"}
    
    Response:
        {
            "success": true,
            "question": "Mùa vụ này có ổn không?",
            "ai_response": "📊 **Tổng quan**...",
            "shi_data": {...},
            "season_data": {...}
        }
    """
    try:
        result = analyze_season_health(data.question)
        return {
            "success": True,
            "question": result["question"],
            "ai_response": result["ai_response"],
            "shi_data": result["shi_data"],
            "season_data": result["season_data"]
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"❌ Lỗi phân tích: {str(e)}",
            "ai_response": None
        }


@app.get("/shi-index")
def get_shi():
    """Lấy chỉ số SHI (Seasonal Health Index) hiện tại"""
    try:
        from analytics import get_shi_index
        shi = get_shi_index()
        return {"success": True, "data": shi}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/season-data")
def get_season():
    """Lấy dữ liệu mùa vụ hiện tại"""
    try:
        from analytics import get_current_season_data
        data = get_current_season_data()
        return {"success": True, "data": data}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/test-database")
def test_database():
    """Test kết nối database và hiển thị dữ liệu thô"""
    try:
        from database import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        
        result = {
            "connection": "✅ Kết nối SQL Server thành công",
            "tables": {},
            "shi_calculation": {}
        }
        
        # Test bảng Season
        try:
            cursor.execute("SELECT COUNT(*) FROM Season")
            count = cursor.fetchone()[0]
            result["tables"]["Season"] = f"✅ Có {count} dòng dữ liệu"
            
            if count > 0:
                cursor.execute("SELECT TOP 1 * FROM Season ORDER BY start_date DESC")
                row = cursor.fetchone()
                result["season_sample"] = {
                    "season_id": row[0] if len(row) > 0 else None,
                    "start_date": str(row[1]) if len(row) > 1 else None,
                    "end_date": str(row[2]) if len(row) > 2 else None,
                    "plant_age": row[3] if len(row) > 3 else None,
                    "growth_stage": row[4] if len(row) > 4 else None,
                }
        except Exception as e:
            result["tables"]["Season"] = f"❌ Lỗi: {str(e)}"
        
        # Test bảng care_log
        try:
            cursor.execute("SELECT COUNT(*) FROM care_log")
            count = cursor.fetchone()[0]
            result["tables"]["care_log"] = f"✅ Có {count} dòng dữ liệu"
            
            if count > 0:
                cursor.execute("SELECT TOP 1 AVG(care_score) FROM care_log")
                avg_care = cursor.fetchone()[0]
                result["care_avg"] = round(avg_care, 2) if avg_care else 0
        except Exception as e:
            result["tables"]["care_log"] = f"❌ Lỗi: {str(e)}"
        
        # Test bảng weather_daily
        try:
            cursor.execute("SELECT COUNT(*) FROM weather_daily")
            count = cursor.fetchone()[0]
            result["tables"]["weather_daily"] = f"✅ Có {count} dòng dữ liệu"
            
            if count > 0:
                cursor.execute("SELECT TOP 1 AVG(temp), AVG(rain), AVG(weather_score) FROM weather_daily")
                row = cursor.fetchone()
                result["weather_avg"] = {
                    "temp": round(row[0], 2) if row[0] else 0,
                    "rain": round(row[1], 2) if row[1] else 0,
                    "weather_score": round(row[2], 2) if row[2] else 0
                }
        except Exception as e:
            result["tables"]["weather_daily"] = f"❌ Lỗi: {str(e)}"
        
        conn.close()
        
        # Tính SHI từ dữ liệu thực
        from analytics import get_shi_index
        shi = get_shi_index()
        result["shi_calculation"] = shi
        
        return {"success": True, "data": result}
        
    except Exception as e:
        return {"success": False, "error": f"❌ Lỗi kết nối: {str(e)}"}


@app.get("/crop-info")
def get_crop_info():
    """Lấy thông tin cây trồng và tính toán SHI cho tất cả mùa vụ"""
    try:
        from database import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        
        # Query SHI cho tất cả mùa vụ (không dùng bảng crop vì chưa có crop_id)
        cursor.execute("""
            SELECT 
                s.season_id,
                s.crop_type,
                NULL AS optimal_temp_min,
                NULL AS optimal_temp_max,
                NULL AS optimal_humidity,
                NULL AS water_need,
                s.growth_stage,
                ROUND(AVG(cl.care_score), 1) AS avg_care_score,
                ROUND(AVG(w.weather_score), 1) AS avg_weather_score,
                ROUND(AVG(w.temp), 1) AS avg_temp,
                ROUND(AVG(w.humidity), 1) AS avg_humidity,
                ROUND(0.6 * AVG(cl.care_score) + 0.4 * AVG(w.weather_score), 2) AS SHI
            FROM season s
            LEFT JOIN care_log cl ON s.season_id = cl.season_id
            LEFT JOIN weather_daily w 
                ON w.weather_date BETWEEN s.start_date AND s.end_date
            GROUP BY s.season_id, s.crop_type, s.growth_stage
            ORDER BY s.season_id
        """)
        
        seasons = []
        for row in cursor.fetchall():
            seasons.append({
                "season_id": row[0],
                "crop_name": row[1],
                "optimal_temp_min": float(row[2]) if row[2] else None,
                "optimal_temp_max": float(row[3]) if row[3] else None,
                "optimal_humidity": row[4],
                "water_need": row[5],
                "growth_stage": row[6],
                "care_score": float(row[7]) if row[7] else 0,
                "weather_score": float(row[8]) if row[8] else 0,
                "avg_temp": float(row[9]) if row[9] else 0,
                "avg_humidity": float(row[10]) if row[10] else 0,
                "shi_score": float(row[11]) if row[11] else 0,
                "status": "Tốt" if (row[11] and row[11] >= 70) else ("Trung bình" if (row[11] and row[11] >= 50) else "Cần cải thiện")
            })
        
        conn.close()
        
        return {
            "success": True,
            "formula": "SHI = 0.6 × care_score + 0.4 × weather_score",
            "total_seasons": len(seasons),
            "seasons": seasons
        }
        
    except Exception as e:
        return {"success": False, "error": f"❌ Lỗi: {str(e)}"}


# ============================================
# BI DATA APIs - Detailed Information
# ============================================

@app.get("/season-statistics")
def get_season_stats():
    """Lấy thống kê chi tiết về mùa vụ hiện tại"""
    try:
        from analytics import get_season_statistics
        stats = get_season_statistics()
        if not stats:
            return {"success": False, "message": "Không có dữ liệu mùa vụ"}
        return {"success": True, "data": stats}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/care-history")
def get_care_history():
    """Lấy lịch sử chăm sóc 5 lần gần nhất"""
    try:
        from analytics import get_care_history_details
        return {"success": True, "data": get_care_history_details()}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/weather-details")
def get_weather_details():
    """Lấy dữ liệu thời tiết 7 ngày gần nhất"""
    try:
        from analytics import get_weather_details
        return {"success": True, "data": get_weather_details()}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/full-report")
def get_full_report():
    """Lấy báo cáo đầy đủ bao gồm tất cả số liệu"""
    try:
        from analytics import (
            get_shi_index, 
            get_season_statistics, 
            get_care_history_details, 
            get_weather_details,
            build_context_for_ai
        )
        
        return {
            "success": True,
            "data": {
                "shi_index": get_shi_index(),
                "season_statistics": get_season_statistics(),
                "care_history": get_care_history_details(),
                "weather_details": get_weather_details(),
                "formatted_context": build_context_for_ai()
            }
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

from wp4_service import wp4_full_report

@app.get("/wp4-report")
def wp4_report():
    return wp4_full_report()
