"""
Skill Categorizer - Infers the skill category from prompt content.
"""

import re
from typing import Dict, List


CATEGORY_PATTERNS = {
    "document": {
        "keywords": [
            "write", "draft", "edit", "rewrite", "create", "generate content",
            "blog", "article", "post", "email", "letter", "memo", "report",
            "summary", "newsletter", "copy", "script", "narrative", "story"
        ],
        "examples": ["Write a blog post about...", "Draft an email to...", "Create a press release..."]
    },
    "analysis": {
        "keywords": [
            "analyze", "analysis", "research", "evaluate", "assess", "review",
            "examine", "investigate", "study", "compare", "contrast", "data",
            "insight", "finding", "recommendation", "metric", "kpi", "trend"
        ],
        "examples": ["Analyze the quarterly sales data...", "Research competitor pricing..."]
    },
    "code": {
        "keywords": [
            "code", "programming", "script", "function", "class", "api",
            "python", "javascript", "java", "sql", "html", "css", "debug",
            "implement", "algorithm", "database", "query", "build", "software"
        ],
        "examples": ["Write a Python function to...", "Create an API endpoint..."]
    },
    "research": {
        "keywords": [
            "research", "find", "lookup", "search", "gather", "collect",
            "information", "background", "overview", "summary of", "learn about",
            "explore", "discover", "investigate"
        ],
        "examples": ["Research the history of...", "Find information on..."]
    },
    "communication": {
        "keywords": [
            "presentation", "slide", "deck", "pitch", "proposal", "talk",
            "speech", "script", "talking points", "meeting", "agenda",
            "stakeholder", "update", "briefing"
        ],
        "examples": ["Create a presentation about...", "Write talking points for..."]
    }
}


class SkillCategorizer:
    def __init__(self):
        self.categories = CATEGORY_PATTERNS

    def categorize(self, prompt: str) -> str:
        prompt_lower = prompt.lower()

        scores = {}
        for category, data in self.categories.items():
            score = 0
            matched_keywords = []
            for keyword in data["keywords"]:
                if keyword in prompt_lower:
                    score += 1
                    matched_keywords.append(keyword)
            scores[category] = {
                "score": score,
                "matched": matched_keywords
            }

        best_category = max(scores.items(), key=lambda x: x[1]["score"])

        if best_category[1]["score"] == 0:
            return "general"

        return best_category[0]

    def get_category_metadata(self, category: str) -> Dict:
        metadata = {
            "document": {
                "name": "Document Creation",
                "description": "Writing, editing, and content generation tasks",
                "icon": "📝"
            },
            "analysis": {
                "name": "Analysis & Reporting",
                "description": "Data analysis, research, and insight generation",
                "icon": "📊"
            },
            "code": {
                "name": "Code & Technical",
                "description": "Programming, scripting, and technical tasks",
                "icon": "💻"
            },
            "research": {
                "name": "Research & Information",
                "description": "Information gathering and summarization",
                "icon": "🔍"
            },
            "communication": {
                "name": "Communication",
                "description": "Presentations, proposals, and messaging",
                "icon": "🎤"
            },
            "general": {
                "name": "General Purpose",
                "description": "Tasks that don't fit other categories",
                "icon": "⚙️"
            }
        }

        return metadata.get(category, metadata["general"])

    def suggest_skill_name(self, prompt: str) -> str:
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

        significant_words = [w for w in words if w not in stop_words and len(w) > 2]

        key_verbs = ["write", "analyze", "research", "create", "build", "generate",
                     "develop", "produce", "draft", "edit", "review", "assess"]

        for i, word in enumerate(significant_words):
            if word in key_verbs and i + 1 < len(significant_words):
                significant_words = significant_words[i+1:]
                break

        name = " ".join(significant_words[:4])
        name = name.replace("-", " ").title()

        if not name:
            return "Untitled Skill"

        return name
