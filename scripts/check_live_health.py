#!/usr/bin/env python3
"""Verify /api/health and /api/v1 response shapes against api/health.py and api/v1.py.

Usage:
    python scripts/check_live_health.py                       # offline payload validation
    python scripts/check_live_health.py --url https://darts.surf  # offline + live HTTP check
    python scripts/check_live_health.py --json                # JSON output (exits 1 on error)
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API_DIR = ROOT / "api"

HEALTH_SCHEMA = {
    "type": "object",
    "required": ["status", "service", "version", "standard", "time"],
    "properties": {
        "status": {"type": "string", "enum": ["ok"]},
        "service": {"type": "string"},
        "version": {"type": "string"},
        "standard": {"type": "string"},
        "time": {"type": "string"},
    },
}

V1_ROOT_SCHEMA = {
    "type": "object",
    "required": ["api_version", "credit_notice", "endpoints"],
    "properties": {
        "api_version": {"type": "string"},
        "credit_notice": {"type": "string"},
        "endpoints": {"type": "array"},
    },
}

V1_INDEX_SCHEMA = {
    "type": "object",
    "required": ["api_version", "credit_notice", "total", "skills"],
    "properties": {
        "api_version": {"type": "string"},
        "credit_notice": {"type": "string"},
        "total": {"type": "integer", "minimum": 0},
        "skills": {"type": "array"},
        "markets": {"type": "array"},
        "count": {"type": "integer", "minimum": 0},
        "limit": {"type": "integer", "minimum": 1},
        "offset": {"type": "integer", "minimum": 0},
    },
}


def _check_type(val, expected_type: str) -> bool:
    if expected_type == "string":
        return isinstance(val, str)
    if expected_type == "integer":
        return isinstance(val, int) and not isinstance(val, bool)
    if expected_type == "array":
        return isinstance(val, list)
    return True


def validate_health_schema(data: dict) -> list[str]:
    """Validate health payload against expected schema. Returns list of errors."""
    if not isinstance(data, dict):
        return ["payload is not a dict"]
    errors = []
    for key, schema in HEALTH_SCHEMA["properties"].items():
        if key not in data:
            errors.append(f"missing required key: {key}")
        elif "enum" in schema and data[key] not in schema["enum"]:
            errors.append(f"invalid value for {key}: {data[key]}")
        elif "type" in schema and not _check_type(data[key], schema["type"]):
            errors.append(f"{key} is not a {schema['type']}")
    return errors


def validate_v1_root(data: dict) -> list[str]:
    """Validate /api/v1 root discovery payload."""
    if not isinstance(data, dict):
        return ["payload is not a dict"]
    errors = []
    for key in V1_ROOT_SCHEMA["required"]:
        if key not in data:
            errors.append(f"missing required key: {key}")
    for key, schema in V1_ROOT_SCHEMA["properties"].items():
        if key in data and "type" in schema and not _check_type(data[key], schema["type"]):
            errors.append(f"{key} is not a {schema['type']}")
    return errors


def validate_v1_index(data: dict) -> list[str]:
    """Validate /api/v1/skills response against expected schema."""
    if not isinstance(data, dict):
        return ["payload is not a dict"]
    errors = []
    for key in V1_INDEX_SCHEMA["required"]:
        if key not in data:
            errors.append(f"missing required key: {key}")
    for key, schema in V1_INDEX_SCHEMA["properties"].items():
        if key in data and "type" in schema and not _check_type(data[key], schema["type"]):
            errors.append(f"{key} is not a {schema['type']} (got {type(data[key]).__name__})")
    return errors


def run_offline_checks() -> list[str]:
    """Import api/health.py and api/v1.py and validate real generated payloads."""
    errors: list[str] = []
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))

    # 1. api/health.py
    try:
        health_mod = importlib.import_module("api.health")
        payload = health_mod.health_payload()
        for err in validate_health_schema(payload):
            errors.append(f"offline /api/health schema error: {err}")
    except Exception as e:
        errors.append(f"offline api/health.py error: {e}")

    # 2. api/v1.py (offline deterministic fixture so this works without site/dist/ or network)
    try:
        v1_mod = importlib.import_module("api.v1")
        root_body = v1_mod.route({})
        for err in validate_v1_root(root_body):
            errors.append(f"offline /api/v1 schema error: {err}")

        prev_cache = getattr(v1_mod, "_INDEX_CACHE", None)
        if prev_cache is None:
            v1_mod._INDEX_CACHE = [{
                "id": "pdf",
                "n": "PDF toolkit",
                "d": "Work with PDF files.",
                "m": "Everyday Life",
                "mi": "everyday",
                "r": "Documents",
                "ri": "documents",
                "k": "B",
                "a": "Anthropic",
                "l": "Apache-2.0",
                "su": "https://github.com/anthropics/skills",
                "h": "0" * 64,
                "net": False,
            }]
        try:
            skills_body = v1_mod.route({"route": "skills", "limit": "1"})
        finally:
            v1_mod._INDEX_CACHE = prev_cache
        for err in validate_v1_index(skills_body):
            errors.append(f"offline /api/v1/skills schema error: {err}")
    except Exception as e:
        errors.append(f"offline api/v1.py error: {e}")

    return errors


def run_health_check_live(url: str) -> dict:
    """Run live HTTP check against the given URL."""
    results = {"url": url, "health": {}, "v1": {}, "v1_skills": {}, "errors": []}
    base = url.rstrip("/")

    for key, path in (("health", "/api/health"), ("v1", "/api/v1"), ("v1_skills", "/api/v1/skills?limit=1")):
        try:
            req = urllib.request.Request(f"{base}{path}", headers={"User-Agent": "darts-check-live/1.0"})
            with urllib.request.urlopen(req, timeout=10) as r:
                results[key] = json.loads(r.read().decode("utf-8"))
        except Exception as e:
            results["errors"].append(f"{key} check failed: {e}")

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify /api/health and /api/v1 response shapes"
    )
    parser.add_argument(
        "--url",
        default=None,
        help="Live URL to check (e.g., https://darts.surf). Offline validation only without this flag.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        default=False,
        help="Emit JSON output",
    )
    args = parser.parse_args(argv)

    offline_errors = run_offline_checks()
    errors = list(offline_errors)

    live_results = {}
    if args.url:
        live_results = run_health_check_live(args.url)
        errors.extend(live_results.get("errors", []))
        if live_results.get("health"):
            h_errors = validate_health_schema(live_results["health"])
            if h_errors:
                errors.append(f"live /api/health schema errors: {h_errors}")
        if live_results.get("v1"):
            r_errors = validate_v1_root(live_results["v1"])
            if r_errors:
                errors.append(f"live /api/v1 schema errors: {r_errors}")
        if live_results.get("v1_skills"):
            v_errors = validate_v1_index(live_results["v1_skills"])
            if v_errors:
                errors.append(f"live /api/v1/skills schema errors: {v_errors}")

    if args.json:
        output: dict = {
            "offline_valid": len(offline_errors) == 0,
            "errors": errors,
        }
        if args.url and live_results:
            output["live"] = live_results
        print(json.dumps(output, indent=2))
        return 1 if errors else 0

    if errors:
        print("HEALTH CHECK ERRORS:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("All health checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
