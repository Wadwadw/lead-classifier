import json
import re

VALID_PRIORITIES = {"high", "medium", "low"}

PROMPT_TEMPLATE = """Lead information:
Name: {name}
Company: {company}
Query: {query}

Classify this lead's industry and sales priority based on the query.
Respond with ONLY a JSON object, no other text, in this exact shape:
{{"industry": "<one or two words, e.g. IT, Retail, Finance>", "priority": "high" | "medium" | "low"}}"""


def _extract_json(text: str) -> str:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError(f"no JSON object found in model response: {text!r}")
    return match.group(0)


def classify_lead(client, name: str, company: str, query: str) -> dict:
    prompt = PROMPT_TEMPLATE.format(name=name, company=company, query=query)
    response = client.generate_content(prompt)
    result = json.loads(_extract_json(response.text))
    if result.get("priority") not in VALID_PRIORITIES:
        raise ValueError(f"invalid priority from model: {result.get('priority')!r}")
    if not isinstance(result.get("industry"), str) or not result.get("industry").strip():
        raise ValueError(f"invalid industry from model: {result.get('industry')!r}")
    return result
