# Prompt to Skill Claude Code Skill

Analyzes prompts and converts them into reusable, installable skills.

## Usage

When user asks to convert a prompt into a skill:

1. Ask user to paste the prompt text (or provide a file path)
2. Run the conversion using the local prompt_to_skill tool:

```bash
cd /Users/dantaylor/Claude/prompttoskill
python main.py <path_to_prompt.txt> -o <output_name> -f <format>
```

3. Present the generated skill file to the user

## Options

- `-o, --output`: Output file name (default: input name with .skill.md extension)
- `-c, --category`: Force a specific category (document, analysis, code, research, communication)
- `--iterations`: Number of 5P refinement passes (default: 1, use 2 for highest quality)
- `--eval`: Include built-in evaluation criteria in the skill

## 5P Framework

| Letter | Dimension | What it Measures |
|--------|-----------|------------------|
| **P** | Purpose | Why is this being done? What goal? |
| **P** | People | Who uses this? Who benefits? |
| **P** | Process | What steps are needed? |
| **P** | Platform | Which tools/systems? |
| **P** | Performance | How is success measured? |

## Categories

- **document**: Writing, editing, content creation
- **analysis**: Data analysis, reporting, research
- **code**: Programming, scripting, technical tasks
- **research**: Information gathering, summarization
- **communication**: Email, messaging, presentations

## Examples

Convert a prompt file to a skill:
```bash
python main.py my_prompt.txt -o my_skill.md
```

Generate a skill with 2 iterations and built-in evals:
```bash
python main.py my_prompt.txt -o my_skill.md --iterations 2 --eval
```

## Installation

Requires ANTHROPIC_API_KEY environment variable for LLM-based analysis, or uses rule-based fallback.
