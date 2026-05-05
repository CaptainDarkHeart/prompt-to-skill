"""
Prompt to Skill - Convert prompts into reusable, installable skills.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.analyzer import FivePAnalyzer
from src.categorizer import SkillCategorizer
from src.generator import SkillGenerator
from src.evaluator import EvalGenerator


def main():
    parser = argparse.ArgumentParser(description="Convert prompts into installable skills")
    parser.add_argument("input", help="Prompt text file (.txt)")
    parser.add_argument("-o", "--output", default=None, help="Output skill file name (default: <input_name>.md)")
    parser.add_argument("-c", "--category", default=None, help="Force skill category")
    parser.add_argument("--iterations", type=int, default=1, help="Number of 5P refinement iterations (default: 1)")
    parser.add_argument("--api-key", default=None, help="Anthropic API key (or set ANTHROPIC_API_KEY env var)")
    parser.add_argument("--eval", action="store_true", help="Include built-in evaluation criteria")
    parser.add_argument("--max-input-size", type=int, default=1024*1024, help="Max input file size in bytes (default: 1MB)")

    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    if not input_path.is_file():
        print(f"Error: Input is not a file: {input_path}", file=sys.stderr)
        sys.exit(1)

    file_size = input_path.stat().st_size
    if file_size > args.max_input_size:
        print(f"Error: Input file exceeds maximum size of {args.max_input_size} bytes", file=sys.stderr)
        sys.exit(1)

    if file_size == 0:
        print("Error: Input file is empty", file=sys.stderr)
        sys.exit(1)

    try:
        input_path.relative_to(Path.cwd())
    except ValueError:
        print("Error: Input file must be within current working directory", file=sys.stderr)
        sys.exit(1)

    if args.output:
        output_path = Path(args.output).resolve()
        if output_path.is_absolute() and not output_path.is_relative_to(Path.cwd().resolve()):
            print("Error: Output path must be within current working directory", file=sys.stderr)
            sys.exit(1)
        if not output_path.suffix:
            output_path = output_path.with_suffix(".md")
    else:
        output_path = input_path.with_suffix(".skill.md")

    if not output_path.parent.exists():
        print(f"Error: Output directory does not exist: {output_path.parent}", file=sys.stderr)
        sys.exit(1)

    print(f"Loading prompt from: {input_path}")
    with open(input_path) as f:
        prompt_text = f.read().strip()

    if not prompt_text:
        print("Error: Input file is empty", file=sys.stderr)
        sys.exit(1)

    print("Analyzing prompt with 5P Framework...")
    analyzer = FivePAnalyzer(api_key=args.api_key)

    five_p_results = []
    for i in range(args.iterations):
        iteration_label = f" (iteration {i+1}/{args.iterations})" if args.iterations > 1 else ""
        print(f"  Running 5P analysis{iteration_label}...")
        result = analyzer.analyze(prompt_text, previous_results=five_p_results if i > 0 else None)
        five_p_results.append(result)

    print("Categorizing skill type...")
    categorizer = SkillCategorizer()
    category = args.category or categorizer.categorize(prompt_text)
    print(f"  Detected category: {category}")

    print("Generating skill file...")
    generator = SkillGenerator()
    skill_content = generator.generate(
        original_prompt=prompt_text,
        five_p_results=five_p_results,
        category=category,
        include_eval=args.eval
    )

    with open(output_path, "w") as f:
        f.write(skill_content)

    print(f"\nSkill generated: {output_path}")
    print(f"\nNext steps:")
    print(f"  1. Review the generated skill file")
    print(f"  2. Install in Claude/Claude Code/Codex/Antigravity")
    print(f"  3. Test with the built-in evals if included")


if __name__ == "__main__":
    main()
