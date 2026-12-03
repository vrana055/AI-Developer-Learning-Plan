# AI for Software Developers: 42-Day Plan (Theory + Practical + GenAI + Agentic AI)

**Based on your uploaded roadmap** (4 weeks, TypeScript/Node, tools-first), extended to 6 weeks with a theory track, deeper GenAI and a full Agentic AI block.

**Assumptions:** about 1.5 to 2 hours on weekdays, 3 hours on weekends (about 12 hours a week). Apps are in TypeScript/Node, as in your roadmap. Theory and notebooks are in Python (Colab is enough). Swap languages if you prefer.

**Each day has two parts:** 📖 Learn (theory/reading/video) and 🛠 Build (hands-on). Day 7, 14, 21... are build and review days.

Resource names are from your PDF unless noted. If a link has moved, search the title on the same site.

---

## Week 1: Theory foundations (ML, neural nets, transformers)

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 1 | What AI/ML/DL/GenAI are. Supervised vs unsupervised vs reinforcement learning. Train/validation/test, overfitting. | Colab: train a tiny scikit-learn classifier (Iris), look at accuracy and a confusion matrix. |
| 2 | Linear/logistic regression, loss functions, gradient descent (intuition). | Implement gradient descent for linear regression in NumPy (about 20 lines). |
| 3 | Neural networks: neurons, layers, activations, backpropagation. 3Blue1Brown neural network series (first 3 videos). | Train a small MNIST classifier in PyTorch. |
| 4 | Embeddings and representation learning. Embeddings (Anthropic docs). | Colab touchpoint from your PDF: embed 10 sentences, compare cosine similarity. |
| 5 | Tokenization and sequence models. Tiktokenizer. | Paste code, English and another language into the tokenizer; compare token counts and cost. |
| 6 | Transformers and attention. "But what is a GPT?" (3Blue1Brown); Jay Alammar's *The Illustrated Transformer*. | Sketch self-attention by hand for a 4-word sentence. |
| 7 | **Review + build.** Intro to Large Language Models (Karpathy, 1 hr). | Write a one-page summary: how an LLM generates text, in your own words. |

## Week 2: How LLMs are built and behave (GenAI theory) + prompting

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 8 | Pretraining, scaling, context window. Deep Dive into LLMs like ChatGPT (Karpathy), part 1. | Note the pretraining → SFT → RLHF pipeline as a diagram. |
| 9 | Post-training, RLHF, hallucination. Karpathy deep dive, part 2. | List 5 hallucination cases you can provoke; test them on a model. |
| 10 | Sampling: temperature, top-p, max tokens. Open vs closed models, cost/latency (Models overview). | Run the same prompt at temperature 0, 0.7 and 1.2; compare. |
| 11 | Prompt engineering: system prompts, few-shot, chain-of-thought (Prompt engineering overview). | Write 3 prompt variants for a classification task and compare. |
| 12 | Structured output, JSON, schema-constrained responses. | Extract structured data from messy text into JSON; validate it with Zod. |
| 13 | Multimodal and other GenAI: image, audio and video models, diffusion at a high level. | Send an image + question to a vision model; extract text from a screenshot. |
| 14 | **Review + build.** Optional: Karpathy "Neural Networks: Zero to Hero" (first video). | Small CLI: summarise a file with a chosen model, with temperature/system prompt flags. |

## Week 3: LLM APIs in Node (practical GenAI)

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 15 | Anthropic and OpenAI Node SDKs, messages format. | Hello-world calls with both SDKs; compare output shape. |
| 16 | Streaming (Streaming messages docs), retries, error handling. | Stream tokens to the terminal; add retry/backoff. |
| 17 | Token and cost tracking, model choice by task. | Add a usage/cost logger to your CLI. |
| 18 | Tool calling overview, JSON schemas, Zod. | Define 2 tools (e.g. weather lookup, DB query); handle one tool-call round trip. |
| 19 | Chatbot backend: Express/Fastify/Next.js, SSE (MDN), Vercel AI SDK. | Streaming chat route with conversation history and a system prompt. |
| 20 | Chatbot frontend, memory, trimming/summarising history. AI SDK UI chatbot. | Streaming chat UI; persist messages; summarise long histories. |
| 21 | **Review + build.** Prompt caching docs. | Enable prompt caching, rate limit the endpoint; **Deliverable:** working streaming chatbot with tool calling. |

## Week 4: AI-assisted engineering (Claude Code, Skills, Hooks, MCP)

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 22 | Claude Code overview, quickstart, how it works. | Install it; use plan mode on a real repo; review every diff. |
| 23 | Best practices, context management. CLAUDE.md and memory. | Write a CLAUDE.md for your repo. |
| 24 | Common workflows; test-first (TDD) with AI. | Failing tests first, AI implements, you review. |
| 25 | Skills (Claude Code skills, Agent Skills overview). | Create 2 skills ("API endpoint with tests", "PR description"). |
| 26 | Hooks and subagents. | Hook that lints/tests after edits; a code-review subagent. |
| 27 | MCP: what it is, using existing servers (GitHub, filesystem, DB). | Connect 2 to 3 servers; watch the tool calls. |
| 28 | **Review + build.** Build an MCP server (docs, TypeScript SDK, Inspector). | Custom MCP server with one tool (internal API/DB); test in the Inspector. Optional: headless `claude -p`, GitHub Actions review. |

## Week 5: RAG (grounding GenAI in your data)

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 29 | Why RAG; RAG vs fine-tuning vs long context. Chunking strategies (Pinecone). | Collect 20 to 50 of your own docs; try 3 chunk sizes. |
| 30 | Vector databases: pgvector, Chroma, Qdrant. | Embed chunks and store in a vector DB. |
| 31 | Retrieval: top-k, similarity metrics. | Question → retrieve → answer pipeline in TypeScript. |
| 32 | Hybrid search (keyword + vector), reranking. Hybrid queries (Qdrant). | Add hybrid search; compare vs vector-only on 10 questions. |
| 33 | Contextual Retrieval (Anthropic), Citations docs. | Add citations to answers; handle "I don't know". |
| 34 | Advanced RAG: query rewriting, graph RAG (overview). | Add query rewriting; note where it helps or hurts. |
| 35 | **Review + build.** | Finish a RAG chatbot over your docs; write what failed and why. |

## Week 6: Agentic AI, evals, safety and shipping

| Day | 📖 Learn | 🛠 Build |
|---|---|---|
| 36 | Agent concepts: loop, tools, memory, planning. Building Effective Agents (Anthropic); effective context engineering. | Sketch an agent loop on paper for your use case. |
| 37 | Workflows vs agents; patterns (routing, orchestrator-workers, evaluator-optimizer). | Write a plain TypeScript agent loop with 3 tools (no framework). |
| 38 | Multi-agent systems. How we built our multi-agent research system. | Add a subagent/planner step; compare with the single agent. |
| 39 | Frameworks: Claude Agent SDK, LangGraph.js, Mastra. | Rebuild the agent in one framework; note what it adds. Give it your RAG as a tool. |
| 40 | Evals and observability: Hamel Husain on evals, Promptfoo, Langfuse. | 20 to 30 question test set; run Promptfoo; add Langfuse tracing. |
| 41 | Safety: prompt injection (Simon Willison series), OWASP Top 10 for LLM apps; agent permissions and human-in-the-loop. | Try to prompt-inject your own agent; add input validation and confirmation for risky tools. |
| 42 | **Capstone.** Production: Docker, secrets, cost/latency review. | Dockerize, README, short demo. **Deliverable:** RAG + tool-using agent with evals and tracing. |

---

## After day 42
- DeepLearning.AI short courses (agentic RAG, multi-agent systems), Anthropic courses on GitHub (tool use, evals).
- Hugging Face LLM course and Agents course for open models and Python depth.
- Fine-tuning basics (LoRA), voice and multimodal apps.
- For deeper theory: Andrew Ng's ML Specialization, fast.ai, or Karpathy's "Let's build GPT".

## Tips
- If you fall behind, drop the optional items. Don't skip the Build column.
- Keep one repo with a folder per week, and a notes file with what surprised you.
- Do the Python touchpoints in Colab; keep your applications in Node.
