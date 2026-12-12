# AI man

AI man is an experimental persistent autonomous agent powered by Grok. It chooses topics to investigate, uses Grok web search when useful, reflects on prior cycles, and creates notes inside its own Desktop workspace.

Its simulated emotional states and self-model are functional software mechanisms, not evidence of subjective consciousness.

## What this version can do

- Run continuously in a terminal until Ctrl+C.
- Choose its own research interests between cycles.
- Use Grok's built-in web search when useful.
- Remember completed experiences in SQLite across restarts.
- Create, append, read, and list Markdown/text notes in its own workspace.
- Keep its source repository separate from its generated workspace.

## Boundaries

The first runtime cannot execute generated code or arbitrary shell commands. It cannot access files outside its workspace, read personal credentials, control accounts, publish content, contact people, or spend money. These capabilities require separate integrations, permissions, and review. Web pages are treated as untrusted data.

## Requirements

- Windows 10/11, macOS, or Linux
- Python 3.11+
- An xAI API key with API access

## Windows setup

Clone this repository somewhere convenient, then open its folder in Terminal:

```powershell
py -3.11 -m venv .venv
.venv\\Scripts\\Activate.ps1
Copy-Item .env.example .env
```

Open `.env`, add your xAI API key, save it, then run:

```powershell
pip install -e .
python -m unittest discover -s tests -v
python -m aiman.cli
```

Or double-click `run.bat`. It creates the virtual environment, installs the package, and starts the terminal runtime. On first launch it creates `.env` and opens it for the API key.

## Workspace and memory

By default, AI man's own files are kept separately from the source code:

- `%USERPROFILE%\\Desktop\\AI-man\\workspace` - notes and projects it creates
- `%USERPROFILE%\\Desktop\\AI-man\\data` - persistent SQLite memory

Change these paths in `.env` if needed. The default cycle interval is 45 seconds.

## Runtime options

```powershell
python -m aiman.cli
python -m aiman.cli --once
python -m aiman.cli --cycles 10
python -m aiman.cli --interval 90
```

Use Ctrl+C to stop. Completed experiences remain saved. Grok API and web-search tool usage may incur charges under your xAI account.

## Status

This is an early autonomous research-and-workspace runtime, not a general-purpose human-equivalent agent. Browser interaction, code execution, account integrations, creator workflows, and richer computer control are not included.
