import os
import json
from anthropic import Anthropic

MODEL = "claude-3-haiku-20240307"

def get_client():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise Exception("ANTHROPIC_API_KEY not found")
    return Anthropic(api_key=api_key)

def extract_funds_from_text(raw_text):

    client = get_client()

    response = client.messages.create(
        model=MODEL,
        max_tokens=1500,
        temperature=0,
        system="You are a financial document extraction engine. Return only valid JSON. No commentary.",
        messages=[
            {
                "role": "user",
                "content": f"""
Extract mutual fund data from this statement text.

Return JSON exactly like:

{{
  "account_type": "RRSP | TFSA | Non-Registered",
  "funds": [
    {{
      "fund_name": "",
      "market_value": 0,
      "book_value": 0,
      "mer": 0
    }}
  ]
}}

Text:
{raw_text}
"""
            }
        ]
    )

    return response.content[0].text


def generate_advisor_summary(case_data):

    client = get_client()

    response = client.messages.create(
        model=MODEL,
        max_tokens=800,
        temperature=0.3,
        system="You are a senior wealth advisor writing internal case notes.",
        messages=[
            {
                "role": "user",
                "content": f"""
Write a concise plain English summary.

Data:
{json.dumps(case_data, indent=2)}

Explain:
1) What the client owns
2) Why it is green or human path
3) The complexity risk

Keep under 250 words.
"""
            }
        ]
    )

    return response.content[0].text