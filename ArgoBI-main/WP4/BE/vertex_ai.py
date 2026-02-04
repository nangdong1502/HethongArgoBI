import vertexai
from vertexai.generative_models import GenerativeModel

PROJECT_ID = "nhom6-480208"
LOCATION = "asia-southeast1"

vertexai.init(project=PROJECT_ID, location=LOCATION)

model = GenerativeModel("gemini-1.5-pro")

def ask_ai(prompt: str) -> str:
    response = model.generate_content(prompt)
    return response.text
