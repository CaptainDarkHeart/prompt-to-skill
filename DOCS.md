# Prompt to Skill - Documentation

## Table of Contents

1. [Architecture](#architecture)
2. [5P Framework Deep Dive](#5p-framework-deep-dive)
3. [Skill File Format](#skill-file-format)
4. [API Reference](#api-reference)
5. [Extending the Tool](#extending-the-tool)

---

## Architecture

```
Input (Prompt text)
       ↓
[FivePAnalyzer] → 5P Framework scoring + recommendations
       ↓
[SkillCategorizer] → Detect skill type
       ↓
[SkillGenerator] → Build skill file with template
       ↓
[EvalGenerator] → Optional eval criteria
       ↓
Output (.skill.md file)
```

### Core Modules

| Module | Purpose |
|--------|---------|
| `analyzer.py` | Analyzes prompts using 5P Framework (LLM or rule-based fallback) |
| `categorizer.py` | Classifies prompts into skill categories |
| `generator.py` | Generates structured skill files from analysis |
| `evaluator.py` | Creates built-in evaluation criteria |

---

## 5P Framework Deep Dive

The 5P Framework evaluates prompts across five dimensions. Each is scored 1-5.

### Purpose

**Question**: Why is this being done? What goal?

| Score | Meaning |
|-------|---------|
| 5 | Clear, specific goal stated |
| 4 | Mostly clear with minor gaps |
| 3 | Some context but vague |
| 2 | Minimal context |
| 1 | No clear purpose |

### People

**Question**: Who uses this? Who benefits? Who's the audience?

| Score | Meaning |
|-------|---------|
| 5 | Specific users/audience defined |
| 4-2 | Audience partially defined |
| 1 | No user context |

### Process

**Question**: What steps or approach is specified?

| Score | Meaning |
|-------|---------|
| 5 | Clear methodology/steps defined |
| 4-2 | Some process guidance |
| 1 | No process guidance |

### Platform

**Question**: Which tools, systems, or context does this run in?

| Score | Meaning |
|-------|---------|
| 5 | Specific platforms/tools mentioned |
| 4-2 | Some platform context |
| 1 | No platform context |

### Performance

**Question**: How is success measured? What does good output look like?

| Score | Meaning |
|-------|---------|
| 5 | Clear success criteria defined |
| 4-2 | Partial criteria |
| 1 | No success criteria |

### Scoring Formula

The 5P scores contribute to an overall quality prediction:
- 1 iteration → ~90% quality
- 2 iterations → ~100% quality

---

## Skill File Format

Generated skills follow this structure:

```markdown
---
name: skill-name
version: 1.0.0
license: MIT
description: |
  One-line description and longer explanation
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

## 5P Analysis

Scoring and recommendations for each dimension.

## Instructions

Step-by-step guidance for executing the skill.

## Input

What the skill needs to run.

## Output

What the skill produces.

## Examples

Input/output pairs.

## Edge Cases

How to handle ambiguous cases.
```

---

## API Reference

### FivePAnalyzer

```python
from src.analyzer import FivePAnalyzer

analyzer = FivePAnalyzer(api_key="your-api-key")  # or env ANTHROPIC_API_KEY

result = analyzer.analyze(
    prompt="Your prompt text here",
    previous_results=None,  # List of previous iterations for refinement
    user_context=None       # Optional additional context
)
```

**Returns:**
```python
{
    "scores": {
        "purpose": {"score": 1-5, "finding": "...", "recommendation": "..."},
        "people": {...},
        "process": {...},
        "platform": {...},
        "performance": {...}
    },
    "overall_score": 3.4,
    "gap_summary": "Purpose needs clarification...",
    "improved_prompt": "Refined version of the prompt"
}
```

### SkillCategorizer

```python
from src.categorizer import SkillCategorizer

categorizer = SkillCategorizer()
category = categorizer.categorize("Write a blog post about AI")
metadata = categorizer.get_category_metadata(category)
```

**Categories:** `document`, `analysis`, `code`, `research`, `communication`, `general`

### SkillGenerator

```python
from src.generator import SkillGenerator

generator = SkillGenerator()
skill_file = generator.generate(
    original_prompt="Your prompt",
    five_p_results=[analysis_result],
    category="document",
    include_eval=True
)
```

---

## Extending the Tool

### Adding New Categories

Edit `data/categories.json`:

```json
{
  "categories": {
    "your_category": {
      "name": "Your Category",
      "description": "What it does",
      "icon": "🔧",
      "keywords": ["keyword1", "keyword2"]
    }
  }
}
```

### Customizing 5P Weights

Edit `src/analyzer.py` `_analyze_fallback()` to adjust keyword lists and scoring logic.

### Adding Output Formats

Extend `src/generator.py` with new template methods and add format options to `main.py`.

---

## Troubleshooting

### "LLM analysis failed, using fallback"

The tool falls back to rule-based analysis when:
- No API key is configured
- API connection fails

The fallback uses keyword matching and may be less accurate.

### Generated skill has generic name

The name is auto-generated from prompt keywords. Use `-o` to specify a custom name, or edit the skill's `name` field in the YAML frontmatter.

### Empty output file

Ensure the input file contains text and is not empty.