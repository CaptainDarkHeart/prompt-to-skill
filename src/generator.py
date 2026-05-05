"""
Skill Generator - Creates properly structured skill files.
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Any


SKILL_TEMPLATE = """---
name: {skill_name}
version: 1.0.0
license: MIT
description: |
  {description}
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - AskUserQuestion
---

# {skill_name}

{intro_text}

---

## 5P Analysis

This skill was generated using the 5P Framework by Trust Insights.

{five_p_analysis}

---

## Instructions

{instructions}

---

## Input

{input_spec}

---

## Output

{output_spec}

---

## Examples

{examples}

---

## Edge Cases

{edge_cases}

{eval_section}
"""


EVAL_SECTION_TEMPLATE = """

---

## Evaluation Criteria

Use these criteria to verify the skill performs correctly:

{eval_criteria}

### Eval Instructions

1. Copy the skill file to your skills directory
2. Run the skill with the test inputs below
3. Compare outputs against expected results
4. Score each criterion: Pass / Fail / Needs Improvement

{eval_tests}
"""


class SkillGenerator:
    def __init__(self):
        self.template = SKILL_TEMPLATE

    def generate(self, original_prompt: str, five_p_results: List[Dict],
                category: str, include_eval: bool = False) -> str:
        skill_name = self._generate_skill_name(original_prompt)
        description = self._generate_description(original_prompt, category)

        intro = self._generate_intro(original_prompt, five_p_results[-1] if five_p_results else None)
        five_p_analysis = self._format_five_p_analysis(five_p_results)
        instructions = self._generate_instructions(original_prompt, five_p_results[-1] if five_p_results else None)
        input_spec = self._generate_input_spec(original_prompt)
        output_spec = self._generate_output_spec(original_prompt, five_p_results[-1] if five_p_results else None)
        examples = self._generate_examples(original_prompt, category)
        edge_cases = self._generate_edge_cases(original_prompt, category)

        eval_section = ""
        if include_eval:
            from src.evaluator import EvalGenerator
            eval_gen = EvalGenerator()
            eval_section = eval_gen.generate_eval_section(original_prompt, category)

        return self.template.format(
            skill_name=skill_name,
            description=description,
            intro_text=intro,
            five_p_analysis=five_p_analysis,
            instructions=instructions,
            input_spec=input_spec,
            output_spec=output_spec,
            examples=examples,
            edge_cases=edge_cases,
            eval_section=eval_section
        )

    def _generate_skill_name(self, prompt: str) -> str:
        prompt_lower = prompt.lower()
        words = re.findall(r'\b\w+\b', prompt_lower)

        stop_words = {
            "a", "an", "the", "to", "for", "of", "in", "on", "at", "is", "are",
            "was", "were", "be", "been", "being", "have", "has", "had", "do",
            "does", "did", "will", "would", "could", "should", "may", "might",
            "can", "this", "that", "these", "those", "i", "you", "we", "they",
            "it", "me", "my", "your", "our", "their", "what", "which", "who",
            "when", "where", "why", "how", "and", "or", "but", "not", "no",
            "just", "please", "help", "need", "want", "write", "create", "make"
        }

        significant = [w for w in words if w not in stop_words and len(w) > 2]

        key_verbs = ["write", "analyze", "research", "create", "build", "generate",
                     "develop", "produce", "draft", "edit", "review", "assess"]

        for i, word in enumerate(significant):
            if word in key_verbs and i + 1 < len(significant):
                significant = significant[i+1:]
                break

        name = " ".join(significant[:4])
        name = name.replace("-", " ").title()

        return name or "Untitled Skill"

    def _generate_description(self, prompt: str, category: str) -> str:
        category_descriptions = {
            "document": "Generates written content including articles, emails, reports, and marketing copy.",
            "analysis": "Analyzes data and information to produce insights and recommendations.",
            "code": "Writes, reviews, or debugs code across various programming languages.",
            "research": "Gathers and summarizes information on specified topics.",
            "communication": "Creates presentations, proposals, and professional communications.",
            "general": "Handles general-purpose tasks as specified by user input."
        }

        base = category_descriptions.get(category, category_descriptions["general"])
        return f"{base} This skill was generated from a prompt and refined using the 5P Framework."

    def _generate_intro(self, prompt: str, five_p_result: Dict = None) -> str:
        intro = f"You are a skill that executes the following task:\n\n> {prompt[:200]}{'...' if len(prompt) > 200 else ''}\n\n"

        if five_p_result and "improved_prompt" in five_p_result:
            intro += "This skill has been optimized using the 5P Framework (Purpose, People, Process, Platform, Performance) to ensure high-quality, consistent outputs.\n\n"

        return intro

    def _format_five_p_analysis(self, results: List[Dict]) -> str:
        if not results:
            return "5P analysis not available."

        latest = results[-1]

        if "scores" not in latest:
            return latest.get("gap_summary", "Analysis complete.")

        output = []
        for dim in ["purpose", "people", "process", "platform", "performance"]:
            if dim in latest.get("scores", {}):
                score_data = latest["scores"][dim]
                emoji = "✅" if score_data["score"] >= 4 else "⚠️"
                output.append(f"### {emoji} {dim.title()} (Score: {score_data['score']}/5)")
                output.append(f"- **Finding**: {score_data['finding']}")
                output.append(f"- **Recommendation**: {score_data['recommendation']}")
                output.append("")

        if len(results) > 1:
            output.append(f"**Iterations**: {len(results)} (Quality improved from {results[0].get('overall_score', 'N/A')} to {latest.get('overall_score', 'N/A')})")

        return "\n".join(output)

    def _generate_instructions(self, prompt: str, five_p_result: Dict = None) -> str:
        instructions = []

        instructions.append("Follow these instructions when executing this skill:")

        instructions.append("\n1. **Clarify the goal** - Confirm you understand what output is needed")
        instructions.append("2. **Check context** - Ask for any missing information about audience, tone, or constraints")
        instructions.append("3. **Execute** - Produce the requested output following the prompt guidelines")
        instructions.append("4. **Validate** - Ensure output meets the criteria specified")
        instructions.append("5. **Present** - Deliver the result clearly to the user")

        if five_p_result and "improved_prompt" in five_p_result:
            instructions.append("\n6. **Apply 5P principles** - Consider the Purpose, People, Process, Platform, and Performance criteria when in doubt")

        return "\n".join(instructions)

    def _generate_input_spec(self, prompt: str) -> str:
        specs = ["- The original prompt or task description"]

        prompt_lower = prompt.lower()
        if any(kw in prompt_lower for kw in ["write", "create", "draft"]):
            specs.append("- Topic or subject matter")
        if any(kw in prompt_lower for kw in ["audience", "for", "to"]):
            specs.append("- Target audience or recipient")
        if any(kw in prompt_lower for kw in ["format", "style", "tone"]):
            specs.append("- Desired format, style, or tone")
        if any(kw in prompt_lower for kw in ["length", "long", "short", "brief"]):
            specs.append("- Length or detail requirements")

        specs.append("- Any specific constraints or requirements")

        return "\n".join(specs)

    def _generate_output_spec(self, prompt: str, five_p_result: Dict = None) -> str:
        specs = []

        prompt_lower = prompt.lower()
        if any(kw in prompt_lower for kw in ["write", "create", "draft"]):
            specs.append("- Complete written content (document, article, email, etc.)")
        if any(kw in prompt_lower for kw in ["analyze", "research"]):
            specs.append("- Structured analysis with key findings")
        if any(kw in prompt_lower for kw in ["code", "program"]):
            specs.append("- Working code implementation")
        if any(kw in prompt_lower for kw in ["summarize", "summary"]):
            specs.append("- Concise summary of key points")

        specs.append("- Any deliverables specified in the prompt")

        if five_p_result and five_p_result.get("scores", {}).get("performance", {}).get("score", 0) >= 4:
            specs.append("- Output that meets the success criteria defined")

        return "\n".join(specs)

    def _generate_examples(self, prompt: str, category: str) -> str:
        category_examples = {
            "document": """| Input | Output |
|------|--------|
| "Write a blog post about AI trends" | A 500-word blog post on AI trends with intro, body, and conclusion |
| "Draft an email to apologize to a customer" | Professional apology email with clear next steps |""",
            "analysis": """| Input | Output |
|------|--------|
| "Analyze Q3 sales data" | Breakdown of sales by region, product, and trend analysis |
| "Research competitor pricing" | Comparison table with pricing tiers and features |""",
            "code": """| Input | Output |
|------|--------|
| "Write a Python function to sort a list" | Python function with docstring and example usage |
| "Debug this SQL query" | Fixed query with explanation of the issue |""",
            "research": """| Input | Output |
|------|--------|
| "Find info on machine learning" | Summary of ML concepts, applications, and key terms |
| "Research renewable energy options" | Overview of solar, wind, hydro with pros/cons |""",
            "communication": """| Input | Output |
|------|--------|
| "Create a 10-slide deck on our product" | 10-slide presentation outline with speaker notes |
| "Write meeting agenda for Q1 review" | Structured agenda with time allocations |""",
            "general": """| Input | Output |
|------|--------|
| User-provided task | Task-specific output following prompt guidelines |"""
        }

        return category_examples.get(category, category_examples["general"])

    def _generate_edge_cases(self, prompt: str, category: str) -> str:
        edge_cases = [
            f"- If input is ambiguous, ask clarifying questions before proceeding",
            f"- If the task is outside scope, explain limitations and suggest alternatives",
            f"- If required information is missing, request it before generating output"
        ]

        prompt_lower = prompt.lower()
        if any(kw in prompt_lower for kw in ["technical", "code", "programming"]):
            edge_cases.append("- If language/framework not specified, use a common choice (Python for scripts, JavaScript for web)")
        if any(kw in prompt_lower for kw in ["sensitive", "confidential", "private"]):
            edge_cases.append("- Handle sensitive content carefully; do not log or expose confidential information")
        if any(kw in prompt_lower for kw in ["legal", "medical", "financial"]):
            edge_cases.append("- Include disclaimer that this does not constitute professional legal/medical/financial advice")

        return "\n".join(edge_cases)
