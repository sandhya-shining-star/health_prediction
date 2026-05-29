import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_health_prediction(glucose, haemoglobin, cholesterol):
    api_key = os.getenv("GROQ_API_KEY")

    prompt = f"""You are a medical AI assistant. Analyze these blood test results and respond in EXACTLY this format, nothing else:

RISK: [write only one of these: NORMAL or MODERATE RISK or HIGH RISK]
DESCRIPTION: [write 2-3 sentences about the health condition and recommendation]

Blood Test Results:
- Glucose: {glucose} mg/dL
- Haemoglobin: {haemoglobin} g/dL
- Cholesterol: {cholesterol} mg/dL

Rules:
- NORMAL = all values in healthy range
- MODERATE RISK = one or two values slightly abnormal
- HIGH RISK = one or more values critically abnormal
- Always recommend consulting a doctor"""

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    body = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 200
    }

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=body,
            timeout=15
        )
        result = response.json()

        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        elif "error" in result:
            return f"API Error: {result['error'].get('message', str(result['error']))}"
        else:
            return f"Unexpected response: {str(result)}"

    except requests.exceptions.Timeout:
        return "Prediction unavailable: request timed out."
    except Exception as e:
        return f"Prediction unavailable: {str(e)}"