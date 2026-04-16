# llm_agent.py
from openai import OpenAI
from openai.types.chat import ChatCompletion
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_test_plan(study_config):
    prompt = f"""
You are an RTSM test plan agent.

Given this study config:
{study_config}

Return a **test plan** as a Python list of actions, where each action is a dict
with at least:
- "action": one of:
  register_subject,
  record_screening_visit,
  screen_fail_at_visit (with "visit":"Screening"),
  reverse_screen_fail,
  record_randomization_visit,
  early_terminate_at_visit (with "visit":"Visit 4" or "Visit 5"),
  early_terminate_outside_visit,
  reverse_early_termination

The plan should:
1. Register subject
2. Record Screening
3. Screen fail at Screening, then reverse it
4. Randomize
5. Early terminate at Visit 4, then reverse
6. Early terminate outside Visit 4, then reverse
7. Early terminate at Visit 5, then reverse
8. Early terminate outside Visit 5, then reverse

Format ONLY as valid Python list (no extra text):
[
  {{"action": "...", "visit": "..." }}  # or without visit if not needed
]
"""

    resp: ChatCompletion = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are an AI agent that generates test plans for RTSM systems."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.0
    )

    raw_plan = resp.choices[0].message.content
    print("📋 Raw plan from LLM:")
    print(raw_plan)
    return raw_plan