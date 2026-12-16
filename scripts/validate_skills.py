#!/usr/bin/env python3
"""Validate every skills/*/source.json against schema/source.schema.json.

Standard library only. This is a small JSON Schema (draft 2020-12) subset
validator covering exactly the keywords the schema uses: type, enum, const,
required, properties, additionalProperties, items, minItems, maxItems,
uniqueItems, minLength, maxLength, pattern, format (date, uri), oneOf, allOf,
if/then/else and local $ref (#/$defs/...). Unknown keywords are ignored, as
the specification allows.

    python scripts/validate_skills.py                    # every skill record
    python scripts/validate_skills.py skills/pdf/source.json [...]

Exit code 1 if any record is invalid.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "source.schema.json"


def json_type(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    return "object"


def type_ok(value, name: str) -> bool:
    if name == "null":
        return value is None
    if name == "boolean":
        return isinstance(value, bool)
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    return True


def json_equal(a, b) -> bool:
    """JSON equality: false and 0 are different values."""
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def resolve_ref(ref: str, root: dict) -> dict:
    if not ref.startswith("#/"):
        raise ValueError(f"only local $ref is supported: {ref}")
    node = root
    for part in ref[2:].split("/"):
        node = node[part.replace("~1", "/").replace("~0", "~")]
    return node


def validate(value, schema, root: dict, path: str, errors: list[str]) -> None:
    if not isinstance(schema, dict):
        return
    if "$ref" in schema:
        validate(value, resolve_ref(schema["$ref"], root), root, path, errors)

    declared = schema.get("type")
    if declared is not None:
        names = declared if isinstance(declared, list) else [declared]
        if not any(type_ok(value, n) for n in names):
            errors.append(f"{path}: expected {' or '.join(names)}, got {json_type(value)}")
            return

    if "const" in schema and not json_equal(value, schema["const"]):
        errors.append(f"{path}: must be {json.dumps(schema['const'])}")
    if "enum" in schema and not any(json_equal(value, option) for option in schema["enum"]):
        allowed = ", ".join(json.dumps(o) for o in schema["enum"])
        errors.append(f"{path}: must be one of [{allowed}]")

    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(f"{path}: shorter than {schema['minLength']} characters")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(f"{path}: longer than {schema['maxLength']} characters")
        if "pattern" in schema and re.search(schema["pattern"], value) is None:
            errors.append(f"{path}: does not match {schema['pattern']}")
        fmt = schema.get("format")
        if fmt == "date":
            try:
                date.fromisoformat(value)
            except ValueError:
                errors.append(f"{path}: not a date (YYYY-MM-DD): {value!r}")
        elif fmt == "uri" and not urlparse(value).scheme:
            errors.append(f"{path}: not a URI: {value!r}")

    elif isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: needs at least {schema['minItems']} item(s)")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: allows at most {schema['maxItems']} item(s)")
        if schema.get("uniqueItems"):
            seen: list = []
            for item in value:
                if any(json_equal(item, prev) for prev in seen):
                    errors.append(f"{path}: duplicate item {json.dumps(item)[:80]}")
                seen.append(item)
        if "items" in schema:
            for i, item in enumerate(value):
                validate(item, schema["items"], root, f"{path}[{i}]", errors)

    elif isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required '{key}'")
        properties = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for key, item in value.items():
            child = f"{path}.{key}"
            if key in properties:
                validate(item, properties[key], root, child, errors)
            elif extra is False:
                errors.append(f"{path}: unexpected property '{key}'")
            elif isinstance(extra, dict):
                validate(item, extra, root, child, errors)

    for sub in schema.get("allOf", []):
        validate(value, sub, root, path, errors)

    if "oneOf" in schema:
        matched = 0
        for sub in schema["oneOf"]:
            branch: list[str] = []
            validate(value, sub, root, path, branch)
            if not branch:
                matched += 1
        if matched != 1:
            errors.append(f"{path}: must match exactly one of the oneOf branches (matched {matched})")

    if "if" in schema:
        condition: list[str] = []
        validate(value, schema["if"], root, path, condition)
        if not condition and "then" in schema:
            validate(value, schema["then"], root, path, errors)
        elif condition and "else" in schema:
            validate(value, schema["else"], root, path, errors)


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    targets = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "skills").glob("*/source.json"))
    if not targets:
        print("no source.json files found", file=sys.stderr)
        return 2

    failed = 0
    for file in targets:
        rel = file.relative_to(ROOT) if file.is_relative_to(ROOT) else file
        try:
            record = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"{rel}: invalid JSON: {exc}")
            failed += 1
            continue
        errors: list[str] = []
        validate(record, schema, schema, "$", errors)
        if errors:
            failed += 1
            print(f"{rel}: {len(errors)} problem(s)")
            for err in errors:
                print(f"  {err}")

    print(f"{len(targets) - failed}/{len(targets)} records valid against source.schema.json")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
