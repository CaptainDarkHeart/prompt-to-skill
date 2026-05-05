"""
5P Framework Analyzer - Analyzes prompts using the 5P methodology.

5P Framework by Trust Insights:
- Purpose: Why is this being done? What goal?
- People: Who uses this? Who benefits?
- Process: What steps are needed?
- Platform: Which tools/systems does it interact with?
- Performance: How is success measured?
"""

import json
import os
import sys
import anthropic
from typing import Dict, List, Any, Optional


FIVE_P_SYSTEM_PROMPT = """You are a prompt analysis expert using the 5P Framework by Trust Insights.

Your task is to analyze any prompt and score it across 5 dimensions. For each dimension,
provide both a score (1-5) and specific recommendations for improvement.

The 5P Framework:

1. **PURPOSE (P1)**: Why is this being done? What goal or outcome?
   - Score 5: Clear, specific goal stated
   - Score 1: No clear purpose or goal

2. **PEOPLE (P2)**: Who uses this? Who benefits? Who's the audience?
   - Score 5: Specific users/audience defined
   - Score 1: No user context

3. **PROCESS (P3)**: What steps or approach is specified?
   - Score 5: Clear methodology/steps defined
   - Score 1: No process guidance

4. **PLATFORM (P4)**: Which tools, systems, or context does this run in?
   - Score 5: Specific platforms/tools mentioned
   - Score 1: No platform context

5. **PERFORMANCE (P5)**: How is success measured? What does good output look like?
   - Score 5: Clear success criteria defined
   - Score 1: No success criteria

Return your analysis as a JSON object with this structure:
{
  "scores": {
    "purpose": {"score": 1-5, "finding": "what's present", "recommendation": "what to add"},
    "people": {"score": 1-5, "finding": "what's present", "recommendation": "what to add"},
    "process": {"score": 1-5, "finding": "what's present", "recommendation": "what to add"},
    "platform": {"score": 1-5, "finding": "what's present", "recommendation": "what to add"},
    "performance": {"score": 1-5, "finding": "what's present", "recommendation": "what to add"}
  },
  "overall_score": 1-5,
  "gap_summary": "2-3 sentence summary of the main gaps",
  "improved_prompt": "A refined version of the prompt incorporating all recommendations"
}

IMPORTANT: Return ONLY the JSON object, no markdown formatting, no code blocks."""


REFINE_PROMPT_TEMPLATE = """You are refining a prompt using the 5P Framework.

ORIGINAL PROMPT:
{original_prompt}

PREVIOUS 5P ANALYSIS:
{previous_analysis}

USER FEEDBACK/CONTEXT (if any):
{user_context}

Your task is to produce an IMPROVED version of the prompt that addresses the gaps
identified in the previous analysis. Focus on:
1. Adding missing Purpose clarity
2. Defining the People/audience
3. Clarifying the Process/steps
4. Specifying the Platform/tools
5. Adding Performance criteria

Return a JSON object:
{{
  "refined_prompt": "The improved prompt incorporating 5P recommendations",
  "changes_made": ["list of key changes from previous version"],
  "new_gaps": ["any remaining gaps that need future attention"]
}}

Return ONLY the JSON object, no markdown formatting."""


class FivePAnalyzer:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.client = None
        if self.api_key:
            self.client = anthropic.Anthropic(api_key=self.api_key)

    def analyze(self, prompt: str, previous_results: Optional[List[Dict]] = None,
               user_context: Optional[str] = None) -> Dict[str, Any]:
        if not self.client:
            return self._analyze_fallback(prompt)

        try:
            if previous_results:
                return self._refine_analysis(prompt, previous_results, user_context)
            return self._first_analysis(prompt)
        except Exception as e:
            print(f"  Warning: LLM analysis failed ({e}), using fallback", file=sys.stderr)
            return self._analyze_fallback(prompt)

    def _first_analysis(self, prompt: str) -> Dict[str, Any]:
        response = self.client.messages.create(
            model="claude-opus-4-5-20251120",
            max_tokens=4096,
            system=FIVE_P_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}]
        )
        result = json.loads(response.content[0].text)
        result["iteration"] = 1
        return result

    def _refine_analysis(self, prompt: str, previous_results: List[Dict],
                        user_context: Optional[str] = None) -> Dict[str, Any]:
        prev = previous_results[-1]
        refine_prompt = REFINE_PROMPT_TEMPLATE.format(
            original_prompt=prompt,
            previous_analysis=json.dumps(prev, indent=2),
            user_context=user_context or "No additional context provided"
        )
        response = self.client.messages.create(
            model="claude-opus-4-5-20251120",
            max_tokens=4096,
            system=FIVE_P_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": refine_prompt}]
        )
        result = json.loads(response.content[0].text)
        result["iteration"] = len(previous_results) + 1
        result["previous_results"] = previous_results
        return result

    def _analyze_fallback(self, prompt: str) -> Dict[str, Any]:
        prompt_lower = prompt.lower()
        scores = {}

        scores["purpose"] = self._score_dimension(prompt, [
            "goal", "objective", "purpose", "want to", "need to", "create",
            "generate", "write", "analyze", "help me"
        ], ["just", "somehow", "thing"])
        scores["people"] = self._score_dimension(prompt, [
            "user", "audience", "customer", "client", "reader", "team",
            "manager", "stakeholder", "for", "who"
        ], [])
        scores["process"] = self._score_dimension(prompt, [
            "step", "first", "then", "next", "finally", "method", "approach",
            "how to", "using", "follow", "流程"
        ], ["do it", "somehow", "whatever"])
        scores["platform"] = self._score_dimension(prompt, [
            "python", "javascript", "excel", "word", "slack", "email",
            "api", "database", "sql", "tableau", "salesforce", "jira",
            "github", "notion", "google"
        ], [])
        scores["performance"] = self._score_dimension(prompt, [
            "should", "must", "include", "ensure", "result", "output",
            "deliverable", "metric", "kpi", "measure", "success"
        ], ["good", "nice", "best"])

        overall = sum(s["score"] for s in scores.values()) / 5

        return {
            "scores": scores,
            "overall_score": round(overall, 2),
            "gap_summary": self._summarize_gaps(scores),
            "improved_prompt": self._generate_improved_prompt(prompt, scores),
            "iteration": 1
        }

    def _score_dimension(self, text: str, positive_keywords: List[str],
                        negative_keywords: List[str]) -> Dict[str, Any]:
        text_lower = text.lower()
        positive_count = sum(1 for kw in positive_keywords if kw in text_lower)
        negative_count = sum(1 for kw in negative_keywords if kw in text_lower)

        base_score = min(5, max(1, 2 + positive_count))
        if negative_count > 0 and positive_count == 0:
            base_score = max(1, base_score - 1)

        finding = "Found indicators" if positive_count > 0 else "No clear indicators"
        recommendation = "Consider adding more specific context" if base_score < 4 else "Well defined"

        return {
            "score": base_score,
            "finding": finding,
            "recommendation": recommendation
        }

    def _summarize_gaps(self, scores: Dict) -> str:
        gaps = []
        for dim, data in scores.items():
            if data["score"] < 4:
                gaps.append(f"{dim.title()} needs clarification")
        if not gaps:
            return "Prompt is well-structured across all 5P dimensions."
        return " ".join(gaps) + "."

    def _generate_improved_prompt(self, prompt: str, scores: Dict) -> str:
        improvements = []
        if scores["purpose"]["score"] < 4:
            improvements.append("Add a clear statement of PURPOSE: What specific goal does this accomplish?")
        if scores["people"]["score"] < 4:
            improvements.append("Define the PEOPLE: Who is the intended audience or user?")
        if scores["process"]["score"] < 4:
            improvements.append("Clarify the PROCESS: What steps or approach should be followed?")
        if scores["platform"]["score"] < 4:
            improvements.append("Specify the PLATFORM: What tools or systems are relevant?")
        if scores["performance"]["score"] < 4:
            improvements.append("Define PERFORMANCE: What does successful output look like?")

        if improvements:
            return prompt + "\n\n[5P Improvements needed: " + " | ".join(improvements) + "]"
        return prompt
