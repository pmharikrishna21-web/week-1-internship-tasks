# Task 3: Prompt Template Library with 5 AI Personas

A small Python library for reusable prompts.

- `template_library.py`: `PromptTemplate` (text with `{placeholders}`), `Persona` (system prompt + user template), `PromptLibrary` (stores personas and builds prompts).
- `personas.py`: the 5 personas: **teacher, code_reviewer, travel_guide, data_analyst, storyteller**. Each system prompt defines style, rules, and output format.
- `demo.py`: builds a prompt for every persona, calls Gemini, and saves everything to `task3_output.md`.

## Run
```bash
pip install google-genai python-dotenv
python demo.py
```
Without an API key it runs in dry-run mode and only prints the prompts.
With a key (see `../llm_client.py`), it prints and saves real model responses.

## Use it in your own code
```python
from personas import build_default_library
lib = build_default_library()
prompt = lib.build("teacher", topic="photosynthesis", level="middle school")
print(prompt["system"])
print(prompt["user"])
```

## Why this design
System prompts are written once and reused. Only the variables change, which keeps behaviour consistent and makes prompts easy to test and improve.
