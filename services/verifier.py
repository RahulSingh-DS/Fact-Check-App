import os
import json
from groq import Groq
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def search_web(claim):
    """
    Search live web for evidence
    """
    try:
        response = tavily_client.search(
            query=claim,
            search_depth="advanced",
            max_results=3
        )

        results = response.get("results", [])

        evidence = []

        for item in results:
            evidence.append({
                "title": item.get("title", ""),
                "content": item.get("content", ""),
                "url": item.get("url", "")
            })

        return evidence

    except Exception:
        return []


def classify_claim(claim, evidence):
    """
    Use Groq to classify claim against evidence
    """
    evidence_text = "\n\n".join(
        [
            f"Title: {item['title']}\nContent: {item['content']}\nSource: {item['url']}"
            for item in evidence
        ]
    )

    prompt = f"""
    You are a professional fact-checking AI.

    Compare the claim with the provided web evidence.

    Return ONLY valid JSON.

    Allowed statuses:
    VERIFIED
    INACCURATE
    FALSE
    UNVERIFIABLE

    JSON format:
    {{
      "status": "FALSE",
      "reason": "Explain why",
      "correct_fact": "Correct factual statement if needed"
    }}

    CLAIM:
    {claim}

    WEB EVIDENCE:
    {evidence_text}
    """

    try:
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.1
        )

        content = response.choices[0].message.content.strip()
        content = content.replace("```json", "").replace("```", "").strip()

        result = json.loads(content)

        return {
            "claim": claim,
            "status": result.get("status", "UNVERIFIABLE"),
            "reason": result.get("reason", ""),
            "correct_fact": result.get("correct_fact", ""),
            "evidence": evidence
        }

    except Exception:
        return {
            "claim": claim,
            "status": "UNVERIFIABLE",
            "reason": "Verification failed",
            "correct_fact": "",
            "evidence": evidence
        }


def verify_claims(claims):
    """
    Full pipeline
    """
    results = []

    for claim in claims:
        evidence = search_web(claim)
        result = classify_claim(claim, evidence)
        results.append(result)

    return results