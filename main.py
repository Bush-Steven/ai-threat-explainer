from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

print("\nAI Threat Explainer\n")

alert = input("Paste your security alert: ")

prompt = f"""
You are a cybersecurity analyst.

Analyze the following alert and provide:

1. Risk level
2. Explanation
3. Possible attacks
4. Remediation steps

Alert:
{alert}
"""

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents=prompt
)

print("\n--- AI Analysis ---\n")
print(response.text)
