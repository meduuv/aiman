# AI man

An experimental autonomous agent designed to develop its own interests, explore information, create work, and reflect on experience.

This is a bounded autonomy system, not a claim of machine consciousness. Its internal affect and self-model are functional mechanisms; they do not establish subjective experience.

## First milestone

The initial implementation is a lightweight Python runtime using the xAI API as its primary reasoning model. It maintains local memory, generates its own curiosity-driven agenda, and records decisions between sessions.

## Safety model

- No arbitrary host shell access.
- No access to personal files or credentials beyond explicitly configured project data.
- No automatic purchases, public posts, account changes, or irreversible external actions.
- Bounded cycle count, request timeout, and memory storage.
- External capabilities must be added as explicit, separately reviewed tools.

The agent may propose actions, but the initial runtime only reasons, explores its own notes, and records reflections. It does not publish content or execute generated code.

## Requirements

- Python 3.11+
- An xAI API key

## Setup

Copy `.env.example` to `.env`, add your key, then run:

```bash
python -m venv .venv
```

Activate the environment and run:

```bash
pip install -e .
aiman
```

Set `XAI_MODEL` to a model available to your xAI account. The default is configurable rather than tied to a model name that may change.

## Runtime

The first version runs a finite number of cycles per invocation. It chooses what to think about from its own recent experiences and curiosity signals. Use `--cycles` to change the bound.

## Project status

Early foundation. Browser exploration, controlled tools, creator workflows, and stronger isolation are later milestones and are not enabled in this version.
