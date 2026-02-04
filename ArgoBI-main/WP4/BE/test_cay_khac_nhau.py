"""
Test chatbot với các loại cây khác nhau
"""

from analytics import detect_crop_from_question, get_available_crops

print("="*60)
print("TEST PHÁT HIỆN CÂY TRỒNG TỪ CÂU HỎI")
print("="*60)

test_questions = [
    "Cách phòng trừ sâu bệnh cho lúa?",
    "Mùa vụ ổi Đài Loan có ổn không?",
    "Cà phê arabica cần tưới bao nhiêu?",
    "Tình hình cây cao su thế nào?",
    "Xoài Cát Chu có cần bón phân không?",
    "Mùa vụ này ổn không?",  # Không chỉ định cây cụ thể
]

for question in test_questions:
    crop = detect_crop_from_question(question)
    print(f"\n❓ Câu hỏi: {question}")
    print(f"   🌱 Phát hiện: {crop if crop else 'Không xác định (sẽ lấy mùa vụ mới nhất)'}")

print("\n" + "="*60)
print("DANH SÁCH CÂY TRỒNG CÓ SẴN TRONG DATABASE")
print("="*60)
print(get_available_crops())
print("\n")
