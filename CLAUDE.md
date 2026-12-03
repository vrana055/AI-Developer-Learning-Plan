# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal learning workspace for a 42-day "AI for Software Developers" course, not a software project. There is no build, lint or test tooling. Content is Markdown notes plus small practice scripts.

## Key files

- `AI-Developer-42-Day-Plan.md`: the source of truth. A 6-week plan; each day has a Learn column and a Build column. Weekly themes: theory, LLM behavior and prompting, LLM APIs in Node, Claude Code/MCP, RAG, agents/evals/safety.
- `PROGRESS.md`: the resume tracker. It has a "Resume here" block (current day, next step, last-updated date), per-day checklists, and a session log table.
- `Day-N/` folders (e.g. `Day-1/`): one per day. Each holds a `README.md` (day plan, experiments, end-of-day check, notes), numbered topic notes (`01-*.md`, `02-*.md`), and the day's build code.
- `ai-software-developer-roadmap.pdf`: the original roadmap the plan extends.

## Workflow conventions

- When the user says "Day N" or "resume", read `PROGRESS.md` first, then the matching row in the plan.
- After finishing a step, update `PROGRESS.md`: tick checklist items, update "Resume here", and append a session log row.
- Save explanations given in chat as notes in the day's folder, following the existing `Day-1/` layout.
- Language split from the plan: theory notebooks and ML scripts are Python (run in Google Colab); application builds from Week 3 onward are TypeScript/Node. Keep one folder per day.
- Explanations for the user follow a pattern: concept, concrete examples, comparison table, quick self-test with collapsed answers.
