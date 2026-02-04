"""
Test don gian chatbot voi cau hoi ve lua
"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from ai import analyze_season_health

question = "Mùa vụ hiện tại có tốt cho cây lúa không?"
print(f"\nCAU HOI: {question}\n")

result = analyze_season_health(question)

print("="*70)
print("AI RESPONSE:")
print("="*70)
print(result['ai_response'])
print("="*70)

# Đếm số liệu
import re
numbers = re.findall(r'\d+\.?\d*', result['ai_response'])
print(f"\nSố lượng con số: {len(numbers)}")
print(f"Crop type: {result.get('season_data', {}).get('status', 'N/A')}")
