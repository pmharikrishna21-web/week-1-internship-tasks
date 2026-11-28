"""
Small helper to call Google Gemini (free tier).
Used by Task 3 and Task 4.

Setup:
  1. Get a free key at https://aistudio.google.com  ->  "Get API key"
  2. Create a file named .env in this folder with one line:
         GEMINI_API_KEY=your_key_here
  3. pip install google-genai python-dotenv

If no key is found, ask() returns a DRY RUN message instead of calling the API,
so you can test the project without a key.
"""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv is optional; you can also set the variable in your terminal

# If this model name stops working, open aistudio.google.com and copy a current model name.
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def has_api_key() -> bool:
    return bool(os.getenv("GEMINI_API_KEY"))


def ask(user_prompt: str, system_prompt: str = None, temperature: float = 0.7) -> str:
    """Send a prompt to Gemini and return the reply text."""
    if not has_api_key():
        return (
            "[DRY RUN - no GEMINI_API_KEY found, so no model was called]\n"
            f"System prompt sent: {bool(system_prompt)}\n"
            f"User prompt: {user_prompt[:150]}..."
        )

    from google import genai
    from google.genai import types

    try:
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model=MODEL,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=temperature,
            ),
        )
        return response.text
    except Exception as e:
        raise RuntimeError(
            f"Gemini call failed: {e}\n"
            "Check: (1) your API key in .env, (2) the model name (set GEMINI_MODEL), "
            "(3) free-tier rate limit - wait a minute and retry."
        )
