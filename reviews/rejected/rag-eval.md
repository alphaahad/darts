# rag-eval

- **Source:** `https://github.com/glebis/claude-skills` (`rag-eval`, MIT) — see `reviews/rag-eval/2026-12-27-second-review.md`
- **Date:** 2026-12-27 (rejected following independent second review)
- **Decision:** Rejected.
- **Rule(s):** R19, §4, §5, §10
- **Reason:** Broken/incomplete extraction — `SKILL.md` directs use of `scripts/eval_sweep.py`, `references/best-practices.md`, `references/evidence-base.md`, `assets/eval_config.template.yaml`, and `assets/gold_set.template.jsonl`, none of which are bundled. Also declared `risk_class: "B"` with `network: []` despite using `OPENROUTER_API_KEY` / `OPENAI_API_KEY` and instructing web research via `tavily-search` / `firecrawl-research`, and `scripts/session_ingest.py` lacks strict validation on `session_id` and `--path`.
