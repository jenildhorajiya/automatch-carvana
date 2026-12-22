# Record an Apex Pitch (3–5 minutes)

1. **Prepare:** Open `docs/DESIGN_DECISIONS.md`, `prompts/agent_system.txt`, `engine.py`, `agent.py`, `tests/test_engine.py`, `evidence/test_results.txt`, and `http://127.0.0.1:8001` in separate tabs/windows. Increase editor font size. Keep credentials out of view.
2. **Do real ownership work:** Run one or more supplied collaboration prompts yourself; save actual transcripts or screenshots. Review code, identify at least one issue, make a meaningful correction, and rerun tests. Only talk about work you actually did.
3. **Run tests:** `python -m pytest -q`.
4. **Enable real AI for a real trace (optional but recommended):** put a valid key in `.env`, restart app, run one query, and confirm the status reads **Live AI + tools**. If it reads **Rules-only preview**, no live LLM tool execution happened.
5. **Record:** Use **Loom** picture-in-picture (camera + screen). Cover company motivation (~45s), SWE fit (~45s), problem / AI planning / code / tests / trace (~2:45), and close (~15s). Prioritize code and decisions over the front-end demo.
6. **Upload and verify:** Follow Carvana's instructions for an accessible video link; use a private/incognito window to test playback.

Tip: Don't talk over 5 minutes; aim for 4:15–4:45. You can use the companion script in `VIDEO_SCRIPT.md` for practice but keep the delivery natural.
