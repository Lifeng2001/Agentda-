import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import json
load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
plan = []

# manual function to add an event to the plan
def add_event(task, duration_h, suggested, source = "manual"):
    plan.append({"task": task, "duration_h": duration_h, "suggested": suggested, "source": source})
def plan_with_ai(sentence):
    prompt = f"""
You are a task-planning assistant. Take the sentence below, break it
into individual tasks, estimate how many hours each one needs, and
suggest a time this week for each.

Return ONLY JSON, no other text, in this exact format:
[
  {{"task": "task name", "duration_h": number, "suggested": "Day HH:MM"}}
]

User's sentence: {sentence}
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    
    )
    ai_tasks = json.loads(response.text)
    for item in ai_tasks:
        add_event(task=item["task"], duration_h=item["duration_h"], suggested=item["suggested"], source="ai")
plan_with_ai("I need to prepare a presentation, write a report, and attend a team meeting.")
add_event("Check emails", 1, "Monday 09:00")
print("Current plan:")
for item in plan:
    print(f"- [{item['source']}] {item['task']}: {item['duration_h']}h, {item['suggested']}")

