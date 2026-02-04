"""
Test chatbot về lúa
"""

import requests
import json

# Test câu hỏi về lúa
question_lua = "Cách phòng trừ sâu bệnh cho lúa?"

print("="*70)
print(f"🌾 TEST CHATBOT - CÂU HỎI VỀ LÚA")
print("="*70)
print(f"Câu hỏi: {question_lua}\n")

response = requests.post(
    "http://127.0.0.1:8000/plant-ai",
    json={"question": question_lua},
    timeout=60
)

print(f"Status Code: {response.status_code}")
print(f"Response JSON: {json.dumps(response.json(), indent=2, ensure_ascii=False)}\n")

if response.status_code == 200:
    data = response.json()
    print("="*70)
    print("📊 TRẢ LỜI CỦA CHATBOT:")
    print("="*70)
    # Thử các key khác nhau
    if "response" in data:
        print(data["response"])
    elif "ai_response" in data:
        print(data["ai_response"])
    elif "answer" in data:
        print(data["answer"])
    else:
        print("Toàn bộ response:")
        print(json.dumps(data, indent=2, ensure_ascii=False))
else:
    print(f"❌ Lỗi: {response.status_code}")
    print(response.text)
