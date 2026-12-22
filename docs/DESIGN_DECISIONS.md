# Architecture decision record — AutoMatch Lab

## Problem

A buyer may know that they want a fuel-efficient family car but not understand which vehicles meet budget limits or how prices translate into monthly payments. Generic chatbots might answer fluently while inventing availability, vehicle data, or finance numbers.

## Hypothesis

An LLM can clarify trade-offs and decide when to invoke tools, while an ordinary service handles constraints, ranking and arithmetic. The UI should reveal the numbers and the sequence of **executed tools**.

## Alternatives considered

### Option A: Ask an LLM to recommend cars and estimate payments directly
- **Pro:** Fast implementation, flexible natural language.
- **Con:** Prices, APR math, or availability can be hallucinated. Non-repeatable results are difficult to test.
- **Decision:** Rejected for facts and arithmetic.

### Option B: Entirely rules-based recommendation engine
- **Pro:** Fast, inexpensive, testable, transparent.
- **Con:** Not great at nuance or natural-language explanations.
- **Decision:** Retained as a clearly labeled offline preview and as the deterministic core.

### Option C: Hybrid assistant with constrained model tool-calling (**selected**)
- **Pro:** Flexible communication with stable data and pricing logic; actions are inspectable.
- **Con:** API latency/cost, error handling, prompt injection, and imperfect tool adherence.
- **Decision:** Selected with guardrails, turn cap, request validation, and explicit fallback labeling.

## Specific implementation choices

1. **Synthetic local inventory.** Avoid implying an integration with Carvana or a live offer. The data is a reproducible fixture for the demo.
2. **Hard filters are backend-owned.** The model can choose ranking priority but `max_price`, `body`, and `min_mpg` always come from validated request state. It cannot talk the database into relaxing constraints.
3. **Amortization in Python.** Financed principal = `max(price - down_payment, 0)`. Monthly interest rate = `APR / 1200`. For `n` months, `payment = P * r * (1+r)^n / ((1+r)^n - 1)`. When APR is 0, return `P/n`. This estimate excludes taxes, fees, insurance.
4. **Explainable ranking, not AI confidence.** Features—price headroom, combined MPG, cargo space, model year—are normalized and combined with fixed priority-specific weights. `fit_score` is a demo heuristic, *not* a probability of satisfaction.
5. **Real trace versus preview.** Only display a real tool trace when there were real function calls. No API key means no fake agent trace.
6. **Limited system scope.** API model call is capped to six rounds. Only three read-only tools are registered; no execution of arbitrary code.
7. **Fail visibly.** If model invocation fails, UI explicitly reports it has switched to rules-based preview.

## Evaluation questions

- Are any returned vehicles above the user's hard price limit? (Should be **never**.)
- Is the payment formula correct for zero APR, typical APR, and down payment greater than price?
- Can an unknown vehicle ID be compared? (Should be **no**.)
- Does the assistant disclose that inventory is synthetic and payment estimates are illustrative?
- Does AI mode actually call tools and return outputs before generating an explanation?

## Next steps for production

- Secure inventory integration with authoritative price + VIN + vehicle history data.
- Real financing quotes from licensed provider, with proper consent and disclosures.
- Structured JSON final response that validates all vehicle IDs and numeric citations before rendering model prose.
- Evaluation set of buyer intents (empty inventory, adversarial instructions, ambiguous priorities, over-budget cases) and offline replays.
- Observability: latency, tool success, model cost, rejected constraints, and user outcome metrics.
