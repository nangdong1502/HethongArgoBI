"""
Test chatbot với câu hỏi về rau củ quả (mùa vụ hiện tại)
"""
import sys
sys.path.append('.')

from ai import analyze_season_health

print("\n" + "="*70)
print("🧪 TEST CHATBOT VỚI MÙA VỤ HIỆN TẠI (RAU CỦ QUẢ)")
print("="*70)

questions = [
    "Mùa vụ hiện tại có tốt không? Cho tôi số liệu chi tiết.",
    "Tình hình rau củ quả của tôi thế nào?",
    "Tôi cần chăm sóc gì thêm cho mùa vụ này?"
]

for i, question in enumerate(questions, 1):
    print(f"\n{'='*70}")
    print(f"CÂU HỎI {i}: {question}")
    print('='*70)
    
    try:
        result = analyze_season_health(question)
        print(f"\n🤖 RESPONSE:")
        print(result['ai_response'])
        
        # Đếm số liệu
        import re
        numbers = re.findall(r'\d+\.?\d*', result['ai_response'])
        print(f"\n📊 Số lượng con số: {len(numbers)}")
        
    except Exception as e:
        print(f"❌ LỖI: {str(e)}")
    
    if i < len(questions):
        print("\n" + "."*70)
