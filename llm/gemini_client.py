# gemini_client.py

import os
import json
from dotenv import load_dotenv
import google.generativeai as genai
from llm.prompts import build_prompt_1, build_prompt_2

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-pro")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(
    MODEL_NAME,
    generation_config={"temperature": 0}
)


def _clean_json(text: str) -> str:
    """Strip markdown code fences that LLMs commonly add."""
    text = text.strip()
    
    # Remove ```json ... ``` fences
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:].strip()
    
    return text


def run_prompt_1(
    current_query: str,
    previous_query: str | None,
    query_state: dict
) -> dict:

    prompt = build_prompt_1(
        current_query=current_query,
        previous_query=previous_query,
        query_state=query_state
    )

    # 🔍 DEBUG: Print only context summary, not full prompt
    print("\n--- PROMPT CONTEXT ---")
    print(f"Previous Query: {previous_query}")
    print(f"Current Query: {current_query}")
    print("-" * 40)

    response = model.generate_content(prompt)
    raw_text = response.text
    cleaned = _clean_json(raw_text)

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        raise RuntimeError(
            f"Gemini returned invalid JSON:\nRaw: {raw_text}\nCleaned: {cleaned}"
        )


def run_prompt_2(final_query_state: dict) -> str:
    """Generate SQL from final merged query state."""
    prompt = build_prompt_2(final_query_state)

    # 🔍 DEBUG: Verify data is actually in the prompt
    print("\n--- PROMPT-2 INPUT (DEBUG) ---")
    print(prompt[:1500])
    print("\n[... prompt continues ...]")

    response = model.generate_content(prompt)

    # Prompt-2 outputs ONLY SQL
    return response.text.strip()