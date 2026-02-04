from ai import ask_vertex
from wp4_analysis import analyze_factors

def ai_decision_report():
    factors = analyze_factors()

    prompt = f"""
    Dữ liệu thống kê hệ thống:
    {factors}

    Hãy:
    1. Phân tích yếu tố ảnh hưởng năng suất
    2. Diễn giải số liệu
    3. Đưa ra khuyến nghị
    """

    return ask_vertex(prompt)
