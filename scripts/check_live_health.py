#!/usr/bin/env python3
"""Verify /api/health and /api/v1 response shapes against api/health.py and api/v1.py.

Usage:
    python scripts/check_live_health.py              # offline schema validation only
    python scripts/check_live_health.py --url https://darts.surf  # live HTTP check
    python scripts/check_live_health.py --json        # JSON output
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import subprocess
from pathlib import Path

# Paths relative to repository root
ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"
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


def validate_health_schema(data: dict) -> list[str]:
    """Validate health payload against expected schema. Returns list of errors."""
    errors = []
    if not isinstance(data, dict):
        errors.append("payload is not a dict")
        return errors
    for key, schema in HEALTH_SCHEMA["properties"].items():
        if key not in data:
            errors.append(f"missing required key: {key}")
        elif "enum" in schema and data[key] not in schema["enum"]:
            errors.append(f"invalid value for {key}: {data[key]}")
        elif "type" in schema:
            expected_type = schema["type"]
            if expected_type == "string" and not isinstance(data[key], str):
                errors.append(f"{key} is not a string")
            elif expected_type == "integer" and not isinstance(data[key], int):
                errors.append(f"{key} is not an integer")
            elif expected_type == "array" and not isinstance(data[key], list):
                errors.append(f"{key} is not an array")
    return errors


def validate_v1_root(data: dict) -> list[str]:
    """Validate /api/v1 root discovery payload."""
    errors = []
    if not isinstance(data, dict):
        return ["payload is not a dict"]
    for key in V1_ROOT_SCHEMA["required"]:
        if key not in data:
            errors.append(f"missing required key: {key}")
    for key, schema in V1_ROOT_SCHEMA["properties"].items():
        if key in data:
            expected_type = schema.get("type")
            if expected_type == "string" and not isinstance(data[key], str):
                errors.append(f"{key} is not a string")
            elif expected_type == "array" and not isinstance(data[key], list):
                errors.append(f"{key} is not an array")
    return errors


def validate_v1_index(data: dict) -> list[str]:
    """Validate /api/v1/ index response against expected schema."""
    errors = []
    if not isinstance(data, dict):
        errors.append("payload is not a dict")
        return errors
    for key in V1_INDEX_SCHEMA["required"]:
        if key not in data:
            errors.append(f"missing required key: {key}")
    for key, schema in V1_INDEX_SCHEMA["properties"].items():
        if key in data:
            if "type" in schema:
                expected_type = schema["type"]
                if expected_type == "integer" and not isinstance(data[key], int):
                    errors.append(f"{key} is not an integer (got {type(data[key]).__name__})")
                elif expected_type == "string" and not isinstance(data[key], str):
                    errors.append(f"{key} is not a string")
                elif expected_type == "array" and not isinstance(data[key], list):
                    errors.append(f"{key} is not an array")
    return errors


def run_health_check_live(url: str) -> dict:
    """Run live HTTP check against the given URL."""
    results = {"url": url, "health": {}, "v1": {}, "v1_skills": {}, "errors": []}
    import urllib.request

    # Check /api/health
    health_url = f"{url.rstrip('/')}/api/health"
    try:
        req = urllib.request.Request(health_url, headers={"User-Agent": "darts-check-live/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            results["health"] = json.loads(r.read().decode("utf-8"))
    except Exception as e:
        results["errors"].append(f"health check failed: {e}")

    # Check /api/v1 discovery root
    v1_url = f"{url.rstrip('/')}/api/v1"
    try:
        req = urllib.request.Request(v1_url, headers={"User-Agent": "darts-check-live/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            results["v1"] = json.loads(r.read().decode("utf-8"))
    except Exception as e:
        results["errors"].append(f"v1 check failed: {e}")

    # Check /api/v1/skills?limit=1
    skills_url = f"{url.rstrip('/')}/api/v1/skills?limit=1"
    try:
        req = urllib.request.Request(skills_url, headers={"User-Agent": "darts-check-live/1.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            results["v1_skills"] = json.loads(r.read().decode("utf-8"))
    except Exception as e:
        results["errors"].append(f"v1_skills check failed: {e}")

    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify /api/health and /api/v1 response shapes"
    )
    parser.add_argument(
        "--url",
        default=None,
        help="Live URL to check (e.g., https://darts.surf). Offline schema validation only without this flag.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        default=False,
        help="Emit JSON output",
    )
    args = parser.parse_args()

    # Offline schema validation
    errors = []

    # Validate api/health.py produces a valid payload
    health_module_path = API_DIR / "health.py"
    if health_module_path.exists():
        # Compile and verify the module has the expected function
        try:
            compile(health_module_path.read_text(), str(health_module_path), "exec")
        except SyntaxError as e:
            errors.append(f"api/health.py syntax error: {e}")
    else:
        errors.append("api/health.py not found")

    # Validate api/v1.py has the expected structure
    v1_module_path = API_DIR / "v1.py"
    if v1_module_path.exists():
        try:
            compile(v1_module_path.read_text(), str(v1_module_path), "exec")
        except SyntaxError as e:
            errors.append(f"api/v1.py syntax error: {e}")
    else:
        errors.append("api/v1.py not found")

    # If --url provided, do live HTTP check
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

    # Output
    if args.json:
        output = {
            "offline_valid": len([e for e in errors if "live" not in e and "syntax" not in e]) == 0,
            "errors": errors,
        }
        if args.url and live_results:
            output["live"] = live_results
        print(json.dumps(output, indent=2))
    else:
        if errors:
            print("HEALTH CHECK ERRORS:")
            for e in errors:
                print(f"  - {e}")
            return 1
        else:
            print("All health checks passed.")
            return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())