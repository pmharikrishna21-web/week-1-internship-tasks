# GenAI Foundations and Prompt Engineering: Assignment

| Task | Folder | What it is |
|---|---|---|
| 1 | `task1_prompts/` | 20 optimized prompts (summarization, code generation, analysis, creative writing) with technique notes |
| 2 | `task2_tokenizers/` | BPE vs WordPiece vs SentencePiece on the same corpus |
| 3 | `task3_prompt_templates/` | Prompt template library with 5 AI personas |
| 4 | `task4_chain_of_thought/` | Direct vs step-by-step prompting demo |

## Setup
```bash
pip install -r requirements.txt
```
For Tasks 3 and 4, get a free Gemini API key at https://aistudio.google.com and create a `.env` file:
```
GEMINI_API_KEY=your_key_here
```
Never upload `.env` to GitHub (it is already in `.gitignore`).
Without a key, Tasks 3 and 4 run in dry-run mode.

## Run each task
```bash
cd task2_tokenizers && python tokenizer_comparison.py
cd task3_prompt_templates && python demo.py
cd task4_chain_of_thought && python cot_demo.py
```
