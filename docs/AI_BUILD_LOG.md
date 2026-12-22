# AI collaboration log — actual session record

Date: **November 20, 2026**

This log distinguishes **what happened in this chat** from suggested follow-up prompts. It is not a fabricated history of previous development.

## Actual user brief

The user asked for a **3–5 minute Carvana Engineering Apex pitch**, including:
- Why Carvana and why join now;
- Why the Software Engineering track;
- An AI-driven project to build, including a walkthrough of AI's role in planning and coding, plus prompts, decisions, docs and code.

The user explicitly said: "firstly give me the solution of 1 and 2. and then build something great for 3 and give me the solution for 3."

## What ChatGPT built in this session

1. Researched the current **Engineering Apex** posting and the latest public Carvana results for time-specific pitch grounding.
2. Chose a **hybrid car-buying recommendation assistant** instead of a freeform chatbot: grounded tools for inventory / calculations, LLM for language and coordination.
3. Generated a FastAPI backend, local synthetic inventory fixture, pure Python ranking and amortization functions, an OpenAI Responses API tool-loop implementation, and a HTML/CSS/JavaScript UI.
4. Wrote developer instructions with **required tool steps** and **trust boundaries** (`prompts/agent_system.txt`).
5. Generated architecture decisions, prompt exercises, a video script, and test cases.
6. Ran tests, fixed a local pytest import/path issue by adding `pytest.ini`, then added mocked model-tool-loop tests.
7. Ran the final test suite: **12 passed**. Captured the output in `evidence/test_results.txt`.
8. Inspected a local, **rules-only preview** screenshot. The screenshot in `evidence/app_preview.png` is not evidence that an LLM was called.

## What was *not* done

- No authenticated live model call. This environment had no API key or reachable OpenAI API, so the real AI flow was **code-reviewed and mock-tested**, not end-to-end tested against a model.
- No real Carvana inventory integration and no Carvana API data.
- No user screen recording has been made.
- The suggested prompts `01_discovery.md`, `02_scaffold.md`, and `03_critique.md` were **authored as exercises**; they have not been run by the user in this record.

## What the candidate should actually do before filming

Run it on their laptop, execute the proposed prompts and save the actual AI interactions, choose and implement at least one meaningful refinement, verify the results, and update this log. Then narrate only the collaboration and code decisions they truly performed. This transforms an assistant-produced starter into a project they have personally driven.
