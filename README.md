# AI Developer Learning Plan

My 42-day path from ML fundamentals to building a RAG chatbot and tool-using agent, aimed at software developers. Notes, diagrams and practice code are kept here, one folder per day.

## The plan

[AI-Developer-42-Day-Plan.md](AI-Developer-42-Day-Plan.md) is a 6-week schedule. Each day has a **Learn** part (theory, reading, video) and a **Build** part (hands-on).

| Week | Theme |
|---|---|
| 1 | Theory foundations: ML, neural nets, transformers |
| 2 | How LLMs are built and behave, plus prompting |
| 3 | LLM APIs in Node: streaming, tool calling, chatbot |
| 4 | AI-assisted engineering: Claude Code, skills, hooks, MCP |
| 5 | RAG: grounding LLMs in your own data |
| 6 | Agents, evals, safety and shipping a capstone |

Theory and notebooks are in Python (Google Colab). Applications from Week 3 onward are TypeScript/Node.

## Progress

Track current status in [PROGRESS.md](PROGRESS.md). It has a "Resume here" block, per-day checklists and a session log.

| Day | Topic | Status |
|---|---|---|
| [1](Day-1/) | AI/ML/DL/GenAI, learning types, Iris classifier | In progress |
| 2 to 42 | See the plan | Not started |

## Repo layout

```
AI-Developer-42-Day-Plan.md   the full plan
PROGRESS.md                   resume tracker
CLAUDE.md                     guidance for Claude Code in this repo
Day-N/                        notes and code for each day
  README.md                   day plan, experiments, end-of-day check
  01-*.md, 02-*.md            topic notes
  03-diagrams.md              Mermaid diagrams
  *.py / *.ts                 build code
```

## Viewing the diagrams

Diagrams are written in Mermaid. They render on GitHub. In VS Code, install the "Markdown Preview Mermaid Support" extension.

## Running the code

Python scripts are meant for [Google Colab](https://colab.research.google.com). Paste the script into a notebook cell and run it. For example, [Day-1/iris_classifier.py](Day-1/iris_classifier.py) trains a KNN classifier on the Iris dataset.
