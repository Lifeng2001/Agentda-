import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import json
load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
prompt = """
You are a task-planning assistant. Take the sentence below, break it
into individual tasks, estimate how many hours each one needs, and
suggest a time this week for each.

Return ONLY JSON, no other text, in this exact format:
[
  {"task": "task name", "duration_h": number, "suggested": "Day HH:MM"}
]

User's sentence: This week I need to finish my essay, study for finals, and call the dentist.
"""
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
    ),
)
text = response.text
plan = json.loads(text)
for item in plan:
    print(f"Task: {item['task']}, Duration: {item['duration_h']} hours, Suggested Time: {item['suggested']}")
