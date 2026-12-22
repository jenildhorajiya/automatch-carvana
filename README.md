# AutoMatch Lab — Explainable AI Car-Buying Assistant

I pitched AutoMatch Lab for the **Carvana Apex program**. It helps buyers compare vehicles by budget, fuel economy, and cargo space. Python filters and ranks the cars and calculates monthly payments. An optional OpenAI integration explains the trade-offs using those results.

This independent prototype is unaffiliated with Carvana.

> **Important:** The 10 sample vehicles, prices, MPG, cargo space, and mileage values are synthetic examples, *not* live Carvana inventory or verified specifications. Loan calculations are illustrative principal-and-interest estimates, not offers. No purchase or credit recommendation is intended.

## Run locally

Requires Python 3.11+.

```bash
cd automatch-carvana
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                # Windows: copy .env.example .env
# Optional: set OPENAI_API_KEY in .env for a REAL model tool-calling demonstration.
uvicorn main:app --reload --port 8001
```

Open **http://127.0.0.1:8001**.

- **No API key:** the app still runs and clearly labels the results **rules-only preview**. It does NOT pretend that its rule-generated text or tool trace is AI-generated.
- **With a valid API key:** the app uses the **OpenAI Responses API** to call domain tools and generate a grounded buyer explanation. The frontend displays the **actual executed tool trace**. `OPENAI_MODEL` is configurable; default is `gpt-4.1-mini`.

**Never show your key while screen recording.** Do not commit `.env`.

## The key engineering decision

| Concern | Owner | Why |
|---|---|---|
| Understand nuanced customer intent | LLM (`agent.py`) | Useful for flexible language and trade-offs |
| Enforce max price / body / minimum MPG | Python (`engine.py`, `agent.py`) | Hard constraints must not be relaxed by a prompt |
| Calculate loan payment | Python (`engine.py`) | Financial arithmetic should be deterministic and tested |
| Rank matched cars | Python (`engine.py`) | Stable, auditable weighted score, not a mysterious confidence number |
| Explain the comparison | LLM with tool results | Natural-language explanation, restricted to known facts |
| Inspect reasoning actions | UI trace | Shows actual tool calls, args, and outputs—*not* private chain of thought |

## Architecture

```text
Browser → POST /api/analyze → Pydantic validation → search_inventory + ranking
                                                   ↓
                                               candidate cards
                                                   ↓
                                          Is API key available?
                              no ┌─────────────────┴──────────────┐ yes
                                 ↓                                ↓
                         rules-only preview           Responses API tool loop
                                                                    ├─ search_inventory
                                                                    ├─ calculate_monthly_payment
                                                                    └─ compare_tradeoffs
                                                                 ↓
                                                     grounded natural-language note
                                                                 ↓
                                                  response + executed tool trace
```

This is a prototype: no production vehicle API integration, authentication, loan approvals, insurance estimates, or persistence. No external datasets are fetched.

## Code tour for a short recording

1. **`prompts/agent_system.txt`**: look at the `REQUIRED WORKFLOW` and `TRUST BOUNDARIES` sections. Show how the prompt prevents invented prices and loan claims.
2. **`engine.py`**: show `monthly_payment(...)`, then `search_inventory(...)`. These are the deterministic parts.
3. **`agent.py`**: show tool schemas and the `run_agent(...)` loop. Highlight the guard: user filters come from trusted backend state, never model-supplied values.
4. **`tests/test_engine.py` and `evidence/test_results.txt`**: show boundary checks and test evidence.
5. **Browser > Behind the build**: if you have a valid API key, show real function calls. Without a key, be clear that no LLM calls were run.

## Tests

```bash
python -m pytest -q
```

## Design and collaboration artifacts

- `docs/DESIGN_DECISIONS.md` — why this architecture and what trade-offs remain.
- `docs/AI_BUILD_LOG.md` — factual record of what ChatGPT generated, tested, and did not test in this chat.
- `prompts/01_discovery.md`, `02_scaffold.md`, `03_critique.md` — **suggested AI collaboration prompts to run yourself and adapt**. These are templates, **not** evidence that you previously sent these exact prompts.
- `prompts/agent_system.txt` — the **real** system instructions used by the code.
- `docs/VIDEO_SCRIPT.md` — timed 3–5 minute outline, with on-screen actions.
- `docs/RECORDING_CHECKLIST.md` — capture plan.

## AI assistance

ChatGPT helped generate this prototype. The [build log](docs/AI_BUILD_LOG.md) describes its contributions and the limits of the original testing.
