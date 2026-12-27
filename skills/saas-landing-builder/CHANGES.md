# Changes

- **2026-12-19** — `scripts/page_structure_analyzer.py`: pinned the dependency install hint from `pip install requests beautifulsoup4` to `pip install requests==2.34.2 beautifulsoup4==4.15.0` (the current releases on PyPI at review time). Why: SAFETY.md R11 rejects instructions to install anything that is not pinned to an exact version.

- 2026-12-27 (`SKILL.md`, `scripts/page_structure_analyzer.py`, `source.json`): Removed mandatory promotional footer; hardened `fetch_page()` to public HTTPS-only with redirect validation and 5 MB response cap; declared user-supplied HTTPS URL network scope — SAFETY.md R24, §5 (HTTPS/SSRF)
