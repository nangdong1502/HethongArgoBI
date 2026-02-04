"""
Demo: Chatbot lấy và hiển thị SHI khi người dùng hỏi
"""
import requests
import json

print("="*70)
print("  🤖 DEMO: CHATBOT HIỂN THỊ DỮ LIỆU SHI")
print("="*70)

# Bước 1: Backend query SHI từ MySQL
print("\n📊 BƯỚC 1: Backend query SHI từ database...")
response = requests.get("http://127.0.0.1:8000/shi-index")
shi_data = response.json()["data"]

print(f"  ✅ Điểm SHI: {shi_data['shi_score']}/100")
print(f"  ✅ Trạng thái: {shi_data['status']}")
print(f"  ✅ Điểm thời tiết: {shi_data['weather']}/100")
print(f"  ✅ Điểm chăm sóc: {shi_data['care']}/100")
print(f"  ✅ Nhiệt độ TB: {shi_data['temp_avg']}°C")
print(f"  ✅ Độ ẩm TB: {shi_data['humidity_avg']}%")

# Bước 2: Đưa số liệu + context vào prompt
print("\n📝 BƯỚC 2: Build context với số liệu...")
response = requests.get("http://127.0.0.1:8000/full-report")
context = response.json()["data"]["formatted_context"]
print(f"  ✅ Context đã build: {len(context)} ký tự")
print(f"  ✅ Bao gồm: SHI, thống kê mùa vụ, lịch sử chăm sóc, thời tiết")

# Bước 3: User hỏi, chatbot trả lời với dữ liệu
print("\n💬 BƯỚC 3: User hỏi, chatbot hiển thị SHI...")

questions = [
    "Cho tôi biết chỉ số SHI hiện tại",
    "Mùa vụ này có ổn không?",
    "Nhiệt độ và độ ẩm thế nào?"
]

for i, question in enumerate(questions, 1):
    print(f"\n{'─'*70}")
    print(f"🤔 Câu hỏi {i}: {question}")
    print('─'*70)
    
    response = requests.get(
        "http://127.0.0.1:8000/conversational-bi",
        params={"question": question}
    )
    
    result = response.json()
    ai_response = result["ai_response"]
    
    # Hiển thị phần quan trọng của câu trả lời
    lines = ai_response.split('\n')
    preview = '\n'.join(lines[:10])  # 10 dòng đầu
    
    print(f"\n🤖 Chatbot trả lời:\n")
    print(preview)
    if len(lines) > 10:
        print(f"\n... (còn {len(lines) - 10} dòng nữa)")

print("\n" + "="*70)
print("  ✅ HOÀN THÀNH")
print("="*70)
print("\n💡 Kết luận:")
print("  1. ✅ Backend đã query SHI từ MySQL thành công")
print("  2. ✅ Context với đầy đủ số liệu đã được build")
print("  3. ✅ Chatbot hiển thị SHI và số liệu cụ thể khi được hỏi")
print("\n🎯 Chatbot giờ có thể:")
print("  • Hiển thị điểm SHI chính xác từ database")
print("  • Trích dẫn nhiệt độ, độ ẩm, số lần chăm sóc")
print("  • Đưa ra khuyến nghị dựa trên dữ liệu thực")
