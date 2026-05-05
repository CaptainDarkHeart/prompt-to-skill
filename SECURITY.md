# Security Policy

## Reporting Security Issues

If you discover a security vulnerability, please report it via GitHub Issues.

## Security Best Practices

### API Key Handling

**Do:**
- Set `ANTHROPIC_API_KEY` as an environment variable
- Use a `.env` file (already in `.gitignore`) for local development
- Use `--api-key` only in trusted environments

**Don't:**
- Commit API keys to version control
- Pass API keys on command line in shared/trusted environments (process listings may be visible)
- Share `.env` files

### Input Files

- The tool restricts input files to the current working directory (no path traversal)
- Default maximum input size is 1MB (configurable via `--max-input-size`)
- Only regular files are accepted (no directories, symlinks)

### Output Files

- Output files are written relative to the current working directory
- Cannot write to paths outside the current directory

### Generated Skills

Generated skill files are markdown templates. They do not execute arbitrary code, but:
- Review skill content before installing
- Skills may include tool permissions - audit these before use
- The `allowed-tools` list in skill YAML frontmatter controls what tools the skill can use
