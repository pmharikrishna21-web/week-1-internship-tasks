"""
Demo: build a prompt for each of the 5 personas, send it to Gemini, save the results.
Run from inside this folder:   python demo.py
"""
import os
import sys
import time

# let this folder import llm_client.py from the project root
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llm_client import ask, has_api_key
from personas import build_default_library

library = build_default_library()

DEMO_INPUTS = {
    "teacher": {"topic": "tokenization in language models", "level": "high school"},
    "code_reviewer": {
        "language": "Python",
        "code": "def avg(nums):\n    return sum(nums) / len(nums)\n",
    },
    "travel_guide": {
        "days": 2,
        "place": "Pondicherry",
        "interests": "beaches, cafes and history",
        "budget": "Rs 8,000 total",
    },
    "data_analyst": {
        "data": "Month,Sales\nJan,120\nFeb,135\nMar,90\nApr,160\nMay,170",
        "question": "What is happening to sales and what should we do?",
    },
    "storyteller": {"genre": "science fiction", "words": 120, "subject": "a lighthouse on Mars"},
}

if not has_api_key():
    print("NOTE: no GEMINI_API_KEY found -> running in DRY RUN mode (prompts only).\n")

print("Personas in library:", library.list_personas(), "\n")

lines = ["# Task 3 Output: Persona Prompts and Responses\n"]
for name in library.list_personas():
    prompt = library.build(name, **DEMO_INPUTS[name])
    print("=" * 70)
    print(f"PERSONA: {name}")
    print("-" * 70)
    print("USER PROMPT:\n" + prompt["user"])
    reply = ask(prompt["user"], system_prompt=prompt["system"])
    print("\nRESPONSE:\n" + reply + "\n")

    lines += [
        f"## {name}\n",
        "**System prompt**\n",
        "```\n" + prompt["system"] + "\n```\n",
        "**User prompt**\n",
        "```\n" + prompt["user"] + "\n```\n",
        "**Response**\n",
        reply + "\n",
    ]
    if has_api_key():
        time.sleep(3)  # stay within free-tier rate limits

with open("task3_output.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Saved results to task3_output.md")
