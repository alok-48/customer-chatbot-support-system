import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

def get_response(message):
    prompt = """You are a helpful customer support chatbot for a tech company.
    Your role is to assist customers with their queries efficiently and politely.
    Provide clear, concise answers and escalate if necessary.
    """
    try:
        response = model.generate_content(prompt + "\nUser query: " + message)
        return response.text.strip()
    except Exception as e:
        return "Sorry, I'm having trouble responding right now. Please try again later."