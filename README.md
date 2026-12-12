# AI man

An experimental autonomous agent designed to develop its own interests, explore information, create work, and reflect on experience.

This is a bounded autonomy system, not a claim of machine consciousness. Its internal affect and self-model are functional mechanisms; they do not establish subjective experience.

## First milestone

The initial implementation uses the xAI API with Grok as its only reasoning provider. It maintains local SQLite memory, selects curiosity-driven topics from its own recent experiences, and records reflections between cycles.

## Safety model

- No arbitrary host shell access.
- No access to personal files or credentials beyond explicitly configured project data.
- No automatic purchases, public posts, account changes, or irreversible external actions.
- Bounded cycle count, request timeout, and local memory.
- External capabilities must be added as explicit, separately reviewed tools.

The first runtime only reasons and records reflections. It does not browse the internet, publish content, operate accounts, or execute generated code.

## Requirements

- Python 3.11+
- An xAI API key with API access

## Setup

Clone the repository, then create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
```

On macOS or Linux:

```bash
source .venv/bin/activate
cp .env.example .env
```

Add your xAI API key to `.env`, then install and run:

```bash
pip install -e .
aiman
```

The default model is `grok-4.7`. Set `XAI_MODEL` to another model available to your xAI API account if needed. API usage may incur charges under your xAI account.

## Runtime

The first version runs a finite number of cycles per invocation. It chooses what to explore from its own recent experiences and curiosity signals.

```bash
aiman --cycles 3
python -m unittest discover -s tests
```

Use Ctrl+C to stop a running session. Experiences are stored in `data/aiman.sqlite3`.

## Project status

Early foundation. Browser exploration, controlled tools, richer self-modeling, and creator workflows are later milestones and are not enabled in this version.
