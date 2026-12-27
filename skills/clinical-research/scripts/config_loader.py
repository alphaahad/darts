#!/usr/bin/env python3
# Modified by Darts, 2026-12-27: made ~/.config/research-ops/ config reads and writes explicitly opt-in via RESEARCH_OPS_GLOBAL_CONFIG=1 (SAFETY.md R13). Original: https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/research-ops/skills/clinical-research; see CHANGES.md.
# Modified by Skilling (2026-12-14): default config scope to project-local .research-ops/ (R13).
"""config_loader.py - Customization loader for the clinical-research skill.

Stdlib-only. Importable from the skill's other scripts. Precedence (highest wins):
  1. Project config:  <cwd>/.research-ops/clinical-research.json
  2. Global config:   ~/.config/research-ops/clinical-research.json
  3. Built-in DEFAULTS

The onboarding answers (written by onboard.py) live in these files and are read
here so every tool in this skill picks up the user's customization automatically.
Set RESEARCH_OPS_NO_CONFIG=1 (or pass --no-config to a tool) to ignore saved config. Global config under ~/.config/research-ops/ is opt-in: set RESEARCH_OPS_GLOBAL_CONFIG=1.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

SKILL = "clinical-research"

GLOBAL_CONFIG_DIR = Path.home() / ".config" / "research-ops"
GLOBAL_CONFIG_PATH = GLOBAL_CONFIG_DIR / f"{SKILL}.json"


def global_config_enabled() -> bool:
    """Opt-in gate for reading or writing ~/.config/research-ops/ (R13)."""
    return os.environ.get("RESEARCH_OPS_GLOBAL_CONFIG") == "1"
PROJECT_CONFIG_DIRNAME = ".research-ops"

DEFAULTS: dict[str, Any] = {
    "version": 1,
    "skill": SKILL,
    "default_profile": "drug",
    "default_alpha": 0.05,
    "default_power": 0.80,
    "default_dropout": 0.15,
    "owners": {
        "biostatistician": None,
        "medical_monitor": None,
        "regulatory_owner": None,
    },
    "setup_completed_at": None,
}


def project_config_path(cwd: Path | None = None) -> Path:
    cwd = cwd or Path.cwd()
    return cwd / PROJECT_CONFIG_DIRNAME / f"{SKILL}.json"


def _read_json(path: Path) -> dict[str, Any] | None:
    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else None
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return None


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(cwd: Path | None = None) -> dict[str, Any]:
    """Effective config = DEFAULTS <- global <- project. Honors RESEARCH_OPS_NO_CONFIG."""
    config = dict(DEFAULTS)
    if os.environ.get("RESEARCH_OPS_NO_CONFIG") == "1":
        return config
    global_cfg = _read_json(GLOBAL_CONFIG_PATH) if global_config_enabled() else None
    if global_cfg:
        config = _deep_merge(config, global_cfg)
    project_cfg = _read_json(project_config_path(cwd))
    if project_cfg:
        config = _deep_merge(config, project_cfg)
    return config


def setup_completed() -> bool:
    cfg = (_read_json(GLOBAL_CONFIG_PATH) if global_config_enabled() else None) or _read_json(project_config_path())
    return bool(cfg and cfg.get("setup_completed_at"))


def write_config(config: dict[str, Any], scope: str = "project", cwd: Path | None = None) -> Path:
    if scope != "project" and not global_config_enabled():
        raise PermissionError(
            "Global config under ~/.config/research-ops/ requires RESEARCH_OPS_GLOBAL_CONFIG=1")
    if scope == "project":
        path = project_config_path(cwd)
    else:
        path = GLOBAL_CONFIG_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, sort_keys=True)
    return path


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=f"Inspect {SKILL} customization config.")
    p.add_argument("--show", action="store_true", help="Print the effective config")
    p.add_argument("--status", action="store_true", help="Print setup status + paths")
    p.add_argument("--sample", action="store_true", help="Print the built-in defaults")
    args = p.parse_args(argv)

    if args.sample:
        print(json.dumps(DEFAULTS, indent=2, sort_keys=True))
    elif args.status:
        print(json.dumps({
            "skill": SKILL,
            "global_config_path": str(GLOBAL_CONFIG_PATH),
            "global_config_exists": GLOBAL_CONFIG_PATH.exists(),
            "project_config_path": str(project_config_path()),
            "project_config_exists": project_config_path().exists(),
            "setup_completed": setup_completed(),
        }, indent=2))
    else:
        print(json.dumps(load_config(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
