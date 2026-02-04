"""
Test chatbot với câu hỏi về lúa
"""
import sys
sys.path.append('.')

from ai import analyze_season_health
import json

print("\n" + "="*70)
print("🧪 TEST CHATBOT VỚI CÂU HỎI VỀ CÂY LÚA")
print("="*70)

question = "Mùa vụ hiện tại có tốt cho cây lúa không? Cho tôi biết số liệu cụ thể."

print(f"\n❓ CÂU HỎI: {question}\n")

try:
    result = analyze_season_health(question)
    
    print("📊 DỮ LIỆU TỪ DATABASE:")
    print(json.dumps(result['shi_data'], indent=2, ensure_ascii=False))
    
    print("\n" + "="*70)
    print("🤖 AI RESPONSE:")
    print("="*70)
    print(result['ai_response'])
    print("="*70)
    
    # Kiểm tra xem có số liệu không
    import re
    numbers = re.findall(r'\d+\.?\d*', result['ai_response'])
    print(f"\n📈 PHÂN TÍCH: Tìm thấy {len(numbers)} con số trong response")
    
    if len(numbers) >= 8:
        print("✅ PASS: Chatbot đã đưa ra đủ số liệu (≥8)")
    else:
        print(f"⚠️ WARNING: Chỉ có {len(numbers)} số liệu, cần cải thiện prompt")
    
except Exception as e:
    print(f"❌ LỖI: {str(e)}")
    import traceback
    traceback.print_exc()
