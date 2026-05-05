# Prompt to Skill

![Prompt to Skill](images/prompttoskill.png)

Stop retyping the same prompt. Turn it into a skill that actually works.

## Overview

Prompt to Skill takes any prompt you've been pasting over and over and turns it into a reusable, installable skill — with the **5P Framework** by Trust Insights™ baked in. In head-to-head testing, that 5P layer lifted task quality from 44% to 100%.

## Features

- **5P Framework Analysis** — Purpose, People, Process, Platform, Performance
- **Automatic Skill Categorization** — Detects document, analysis, code, research, or communication skills
- **Anthropic-Spec Output** — Generates properly structured skill files
- **Built-in Evals** — Optional evaluation criteria for quality assurance
- **Multi-Iteration Refinement** — Double-pass achieves 100% quality
- **Installable Anywhere** — Claude, Claude Code, OpenAI Codex, Google Antigravity

## Why the 5P Framework Matters

Testing by Trust Insights showed:

| Configuration | Quality Score |
|---------------|---------------|
| Baseline (raw prompt) | 44% |
| 1 iteration of 5P | 90% |
| 2 iterations of 5P | 100% |

A minute of extra processing. More than double the output quality.

## Installation

```bash
git clone https://github.com/dantaylor/prompt-to-skill.git
cd prompt-to-skill
pip install -r requirements.txt
```

### API Key Setup

Set your Anthropic API key as an environment variable:

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

Or use the `--api-key` flag (not recommended for shared environments).

## Usage

### Basic Usage

```bash
python main.py my_prompt.txt -o my_skill.md
```

### With Built-in Evals

```bash
python main.py my_prompt.txt -o my_skill.md --eval
```

### Two Iterations for Maximum Quality

```bash
python main.py my_prompt.txt -o my_skill.md --iterations 2
```

### Command Line Options

| Flag | Description | Default |
|------|-------------|---------|
| `input` | Prompt text file (.txt) | (required) |
| `-o, --output` | Output file name | `<input>.skill.md` |
| `-c, --category` | Force category | auto-detect |
| `--iterations` | 5P refinement passes | 1 |
| `--eval` | Include evaluation criteria | false |
| `--api-key` | Anthropic API key | env var |
| `--max-input-size` | Max file size (bytes) | 1048576 (1MB) |

## 5P Framework

| Letter | Dimension | What it Measures |
|--------|-----------|------------------|
| **P** | Purpose | Why is this being done? What goal? |
| **P** | People | Who uses this? Who benefits? |
| **P** | Process | What steps are needed? |
| **P** | Platform | Which tools/systems? |
| **P** | Performance | How is success measured? |

Skipping them is the most common reason prompts underperform. Running them is the most reliable way to lift output quality.

## Skill Categories

| Category | Description |
|----------|-------------|
| **document** | Writing, editing, content creation |
| **analysis** | Data analysis, reporting, research |
| **code** | Programming, scripting, technical tasks |
| **research** | Information gathering, summarization |
| **communication** | Presentations, proposals, messaging |

## Output Format

The tool generates a markdown skill file:

```markdown
---
name: Skill Name
version: 1.0.0
license: MIT
description: |
  What this skill does
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - AskUserQuestion
---

# Skill Name

[5P analysis, instructions, examples, edge cases...]
```

## Who is this for?

- **Individual contributors** — Stop reinventing prompts every Monday
- **Managers and team leads** — Standardize prompts across your team
- **Operations and enablement** — Turn tribal knowledge into installable skills
- **Agencies and consultants** — Package skills as deliverables, not Google Docs

## Project Structure

```
prompt-to-skill/
├── main.py              # CLI entry point
├── requirements.txt    # Dependencies
├── README.md            # This file
├── LICENSE              # MIT license
├── SECURITY.md          # Security policy
├── claude_md/
│   └── CLAUDE.md       # Claude Code skill
├── data/
│   └── categories.json  # Skill categories
└── src/
    ├── __init__.py
    ├── analyzer.py     # 5P Framework analysis
    ├── categorizer.py  # Skill type detection
    ├── generator.py    # Skill file generation
    └── evaluator.py    # Evaluation criteria
```

## Dependencies

- `anthropic` — LLM API for 5P analysis
- `python-dotenv` — Environment variable handling

## Security

See [SECURITY.md](SECURITY.md) for details on:
- API key handling best practices
- Input validation and size limits
- Path traversal protections

## License

MIT License

## Acknowledgments

This tool is inspired by and reverse-engineered from Trust Insights' "Prompt to Skill" concept, incorporating:
- [Trust Insights](https://trustinsights.ai) 5P Framework methodology
- [Anthropic](https://anthropic.com) Claude API