from openai import OpenAI
import json

client = OpenAI(api_key="YOUR_API_KEY_HERE")

def generate_explanation(query, recommendation):
    prompt = f"""
You are a road safety expert.

Given:
Safety context:
{json.dumps(query, indent=2)}

Selected intervention (already decided, do NOT change it):
{json.dumps(recommendation, indent=2)}

Task:
- Explain WHY this intervention is appropriate
- Refer to standards if provided
- Do NOT suggest alternative interventions
- Do NOT introduce new rules
- Keep explanation concise and professional

Return ONLY valid JSON with keys:
- explanation
- confidence
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)
