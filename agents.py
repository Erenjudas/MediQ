import google.genai as genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def agent_a(user_symptom):
    """Agent A — Questioner"""
    prompt = f"""You are a medical assistant. A patient says: "{user_symptom}"

Your job is to ask ONE short, most relevant follow-up question to better understand their condition.
- Ask only one question
- Keep it simple and clear
- Medical context only
- Do not give any diagnosis yet"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text

def agent_b(user_symptom, followup_question, user_answer):
    """Agent B — Answerer"""
    prompt = f"""You are an experienced medical advisor.

Patient reported: "{user_symptom}"
You asked: "{followup_question}"
Patient answered: "{user_answer}"

Now give a helpful, accurate medical response based on ALL this information.
- Be clear and concise
- Suggest next steps
- Always recommend seeing a doctor for serious symptoms
- Do not give a definitive diagnosis"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text
