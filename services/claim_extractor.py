import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_claims(text):
    prompt = f"""
    You are an expert fact-checking AI.

    Extract ONLY factual verifiable claims.

    Include:
    - statistics
    - dates
    - percentages
    - financial figures
    - technical benchmarks
    - named factual assertions

    Ignore:
    - opinions
    - vague marketing statements

    Return ONLY valid JSON array.

    Example:
    [
      "India's GDP growth was 8.2% in 2024",
      "OpenAI reached 100 million users in 2 months"
    ]

    TEXT:
    {text[:12000]}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)[:10]
    except:
        return []