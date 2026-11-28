# Task 4: Chain-of-Thought Reasoning Demo

**Chain-of-thought (CoT) prompting** means asking the model to reason step by step before answering.
This demo sends 6 word problems (classic trick questions plus multi-step math) two ways:

| Mode | Prompt ends with |
|---|---|
| Direct | "Give ONLY the final answer, no explanation" |
| Chain-of-thought | "Think step by step... then give the final answer" |

The script reads the `Final Answer:` line from each reply, compares it with the known correct answer,
and prints a score table. Everything is saved to `cot_results.md`.

## Run
```bash
pip install google-genai python-dotenv
python cot_demo.py
```
(Without an API key it runs in dry-run mode.)

## Findings
(Paste 4 to 5 sentences after running. Things to mention: did CoT score higher? Did direct answers fall for
the trick questions? Strong modern models often get all of these right even directly, so also point out how
the step-by-step answers make the reasoning visible and checkable.)
