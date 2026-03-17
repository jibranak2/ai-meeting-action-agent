import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

client = OpenAI(api_key=api_key)


def extract_action_items(notes: str) -> list[dict]:
    prompt = f"""
Return ONLY valid JSON.

You are an assistant that extracts structured action items from meeting notes.

Return a JSON array.
Each item in the array must follow this schema:

{{
  "task": "",
  "owner": "",
  "priority": "low",
  "deadline": "",
  "category": ""
}}

Rules:
- priority must be one of: low, medium, high
- category should be one of: strategy, legal, operations, analytics, partnership, other
- if owner is unclear, use "Unassigned"
- if deadline is unclear, use "Not specified"
- do not include any explanation outside the JSON

Meeting notes:
{notes}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    content = response.choices[0].message.content
    return json.loads(content)