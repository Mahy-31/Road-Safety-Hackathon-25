from openai import OpenAI
import json
import os

# OPTION 1 (recommended): API key from environment variable
# set it using: setx OPENAI_API_KEY "your_key_here"  (Windows)
client = OpenAI(api_key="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")

def refine_features(step2_output):
    prompt = f"""
You are a road safety domain assistant.

Given the extracted safety features below:
{json.dumps(step2_output, indent=2)}

Rules:
- Fill missing values ONLY if logically inferable.
- Use snake_case.
- Do NOT suggest interventions.
- Return ONLY valid JSON with keys:
  issue_type, asset, inference_note
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)
