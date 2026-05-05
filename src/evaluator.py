"""
Evaluator Generator - Creates built-in evaluation criteria for skills.
"""

import re
from typing import Dict, List, Any


class EvalGenerator:
    def __init__(self):
        pass

    def generate_eval_section(self, prompt: str, category: str) -> str:
        criteria = self._generate_criteria(prompt, category)
        tests = self._generate_tests(prompt, category)

        eval_section = f"""
## Evaluation Criteria

Use these criteria to verify the skill performs correctly:

{criteria}

### Eval Instructions

1. Copy the skill file to your skills directory
2. Run the skill with the test inputs below
3. Compare outputs against expected results
4. Score each criterion: Pass / Fail / Needs Improvement
"""
        if tests:
            eval_section += f"\n{tests}"

        return eval_section

    def _generate_criteria(self, prompt: str, category: str) -> str:
        base_criteria = [
            ("Completeness", "All required elements from the prompt are present in the output"),
            ("Accuracy", "Information provided is correct and appropriate for the task"),
            ("Clarity", "Output is well-organized and easy to understand"),
            ("Relevance", "Output directly addresses the task without unnecessary tangents")
        ]

        category_criteria = {
            "document": [
                ("Tone", "Writing style matches the intended audience and purpose"),
                ("Structure", "Content follows logical organization (intro, body, conclusion)"),
                ("Grammar", "No spelling, grammar, or punctuation errors")
            ],
            "analysis": [
                ("Methodology", "Analysis approach is appropriate and stated"),
                ("Data Usage", "Data or evidence cited appropriately"),
                ("Conclusions", "Conclusions follow logically from the analysis")
            ],
            "code": [
                ("Functionality", "Code executes without errors"),
                ("Readability", "Code is well-commented and follows style conventions"),
                ("Robustness", "Code handles edge cases appropriately")
            ],
            "research": [
                ("Sources", "Information comes from credible sources"),
                ("Objectivity", "Information is presented objectively"),
                ("Coverage", "All key aspects of the topic are covered")
            ],
            "communication": [
                ("Clarity", "Message is clear and unambiguous"),
                ("Professionalism", "Tone is appropriate for the audience"),
                ("Actionability", "Next steps or calls to action are clear")
            ]
        }

        all_criteria = base_criteria + category_criteria.get(category, [])

        output = []
        for i, (name, desc) in enumerate(all_criteria, 1):
            output.append(f"{i}. **{name}**: {desc}")

        return "\n".join(output)

    def _generate_tests(self, prompt: str, category: str) -> str:
        test_scenarios = self._generate_test_scenarios(prompt, category)

        if not test_scenarios:
            return ""

        output = ["\n### Test Scenarios\n"]
        for i, (input_text, expected) in enumerate(test_scenarios, 1):
            output.append(f"**Test {i}**")
            output.append(f"- Input: {input_text}")
            output.append(f"- Expected: {expected}")
            output.append("")

        return "\n".join(output)

    def _generate_test_scenarios(self, prompt: str, category: str) -> List[tuple]:
        prompt_lower = prompt.lower()

        if any(kw in prompt_lower for kw in ["write", "blog", "article", "post"]):
            return [
                ("A specific topic with no style guidance", "Content generated with reasonable defaults"),
                ("A topic with specified word count", "Output respects the length constraint"),
                ("A technical topic", "Technical terms used accurately")
            ]

        if any(kw in prompt_lower for kw in ["email", "message", "letter"]):
            return [
                ("Formal business communication", "Professional tone maintained"),
                ("Request for information", "Clear, courteous request with specifics")
            ]

        if any(kw in prompt_lower for kw in ["analyze", "analysis"]):
            return [
                ("Sample data set", "Insights emerge from the data"),
                ("Vague question", "Asks clarifying questions before proceeding")
            ]

        if any(kw in prompt_lower for kw in ["code", "program", "script", "function"]):
            return [
                ("Simple programming task", "Code works and is documented"),
                ("Task with unclear requirements", "Code includes assumptions stated")
            ]

        return []
