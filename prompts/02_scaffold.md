# Collaboration prompt 2 — scaffold with constraints

> Help me write a Python FastAPI service for an explainable car-buying assistant. Start with type-checked `Preferences` inputs. Implement a deterministic vehicle filter, weighted ranking based on budget/MPG/cargo, and an amortization calculator. Keep all inventory data local and synthetic. Then design three read-only LLM tool schemas: search_inventory, calculate_monthly_payment, compare_tradeoffs. The LLM must never be responsible for price or loan math, and must not relax hard filters. Include unit tests for zero APR, invalid inputs, and empty results. Explain any design choice you make rather than only dumping code.

**Where to inspect:** `main.py`, `engine.py`, `agent.py`, `tests/test_engine.py`.
