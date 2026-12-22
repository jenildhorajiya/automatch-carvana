# Collaboration prompt 3 — challenge the first version

**Run/adapt this yourself; save the response if you discuss its result in the pitch.**

> Act as a skeptical code reviewer for my AI-powered car assistant. Look for cases where the model could hallucinate prices, bypass hard filters, call a tool with an unknown vehicle ID, or hide API errors. Check whether the app distinguishes a real LLM response from offline heuristics. Suggest a specific test for each risk, then rank fixes by customer impact and implementation complexity. Don't write a new app. Help me reason through the trade-offs.

**Potential changes to make yourself:** Add a real mock-based agent test, tighten the 'must call tools' validation, or verify IDs from final model output. Record your own changes in `docs/DESIGN_DECISIONS.md`.
