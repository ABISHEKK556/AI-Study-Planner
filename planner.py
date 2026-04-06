from groq import Groq
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Add your Groq API key here
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_plan(goal, days):

    prompt = f"""
You are an intelligent study planning agent.

Goal: {goal}
Duration: {days} days

Break this goal into structured daily tasks.

Return ONLY valid JSON in this format:
{{
    "Day 1": ["Task 1", "Task 2"],
    "Day 2": ["Task 1", "Task 2"]
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
    )

    content = response.choices[0].message.content.strip()

    print("RAW RESPONSE:\n", content)

    # Remove markdown code blocks
    if content.startswith("```"):
        content = content.replace("```", "").strip()

    # Extract JSON safely
    start = content.find("{")
    end = content.rfind("}") + 1
    content = content[start:end]

    plan_dict = json.loads(content)

    # Convert tasks to trackable structure
    for day in plan_dict:
        plan_dict[day] = [
            {"task": task, "status": "pending"}
            for task in plan_dict[day]
        ]

    return json.dumps(plan_dict, indent=4)