# Contributing to Prompt to Skill

Thank you for your interest in contributing!

## How to Contribute

### Reporting Issues

- Search existing issues first
- Use the issue template
- Include reproduction steps and environment details

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes
4. Run tests if applicable
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request

### Code Style

- Follow PEP 8
- Use type hints where possible
- Add docstrings to functions and classes
- Keep functions focused and single-purpose

### Testing

```bash
# Test the tool
python main.py sample_prompt.txt -o test_output.md

# Clean up
rm test_output.md
```

## Development Setup

```bash
git clone https://github.com/dantaylor/prompt-to-skill.git
cd prompt-to-skill
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## License

By contributing, you agree that your contributions will be licensed under the MIT License.