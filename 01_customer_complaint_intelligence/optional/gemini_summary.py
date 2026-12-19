"""Optional Gemini API summary of aggregate metrics. pip install google-genai.
Set GEMINI_API_KEY in your environment; sends synthetic aggregate metrics only.
"""
import os,json
from pathlib import Path
from google import genai
client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])
metrics=(Path(__file__).resolve().parents[1]/"outputs"/"metrics.json").read_text()
print(client.models.generate_content(model=os.environ.get("GEMINI_MODEL","gemini-2.5-flash"),contents="Summarize these synthetic demo metrics without inventing details: "+metrics).text)
