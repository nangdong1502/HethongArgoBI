"""
Test nhanh các hàm analytics sau khi sửa lỗi crop_id
"""
from analytics import get_shi_index, get_season_statistics, get_care_history_details, get_weather_details, build_context_for_ai

print("\n" + "="*70)
print("🧪 TEST CÁC HÀM ANALYTICS SAU KHI SỬA LỖI")
print("="*70)

try:
    print("\n1️⃣ TEST GET_SHI_INDEX:")
    shi = get_shi_index()
    print(f"   ✅ SHI Score: {shi['shi_score']}")
    print(f"   ✅ Status: {shi['status']}")
    print(f"   ✅ Weather: {shi['weather']}")
    print(f"   ✅ Care: {shi['care']}")
    
    print("\n2️⃣ TEST GET_SEASON_STATISTICS:")
    season = get_season_statistics()
    if season:
        print(f"   ✅ Season ID: {season['season_id']}")
        print(f"   ✅ Crop Name: {season['crop_name']}")
        print(f"   ✅ Days: {season['days_since_start']}")
        print(f"   ✅ Care Activities: {season['total_care_activities']}")
    else:
        print("   ⚠️ Không có dữ liệu")
    
    print("\n3️⃣ TEST GET_CARE_HISTORY_DETAILS:")
    care = get_care_history_details()
    print(f"   ✅ Số hoạt động: {len(care)}")
    if care:
        for i, c in enumerate(care[:3], 1):
            print(f"   {i}. {c['date']} - {c['type']} - Score: {c['score']}")
    
    print("\n4️⃣ TEST GET_WEATHER_DETAILS:")
    weather = get_weather_details()
    print(f"   ✅ Số ngày: {len(weather)}")
    if weather:
        for i, w in enumerate(weather[:3], 1):
            print(f"   {i}. {w['date']}: {w['temp']}°C, Rain: {w['rain']}mm, Humidity: {w['humidity']}%")
    
    print("\n5️⃣ TEST BUILD_CONTEXT_FOR_AI:")
    context = build_context_for_ai()
    print(f"   ✅ Context length: {len(context)} ký tự")
    print("\n   Preview (200 ký tự đầu):")
    print("   " + context[:200].replace("\n", "\n   "))
    
    print("\n" + "="*70)
    print("✅ TẤT CẢ CÁC HÀM HOẠT ĐỘNG BÌNH THƯỜNG!")
    print("="*70)
    
    print("\n💡 Bây giờ bạn có thể:")
    print("   1. Chạy server: uvicorn main:app --reload")
    print("   2. Test API: http://localhost:8000/conversational-bi?question=Mùa vụ hiện tại")
    print("   3. Xem docs: http://localhost:8000/docs")
    
except Exception as e:
    print(f"\n❌ LỖI: {str(e)}")
    import traceback
    traceback.print_exc()
