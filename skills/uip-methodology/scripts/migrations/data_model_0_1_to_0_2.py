"""data-model 0.1 -> 0.2: every field states where it is in each system that holds it (`systems`).

See decisions_0_1_to_rules_0_2.py for the two functions of a step.

The step only writes what 0.1 already says: a field with a `source_key`, in an entity whose `source.application` is a
system id, gets `systems: { <application>: <source_key> }`. Every other field gets `systems: {}` (a field the robot
computes or derives, or one whose system a person still has to name). `lists` and `list` are optional and not added.
"""

from __future__ import annotations

import json
import re
from typing import Any

from ruamel.yaml import YAML

KIND_AFTER, VERSION_AFTER = "data-model", "0.2"
NOTE = "data-model 0.1 -> 0.2: `systems` on every field, filled from source.application and source_key"

SYSTEM_ID = re.compile(r"^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$")


def systems_of(entity: Any, field: Any) -> dict[str, str]:
    """What the step writes for one field."""
    app = str((entity.get("source") or {}).get("application") or "")
    key = field.get("source_key")
    if key and not field.get("derived") and SYSTEM_ID.match(app):
        return {app: str(key)}
    return {}


def _insert_after(mapping: Any, after: str | None, key: str, value: Any) -> None:
    keys = list(mapping)
    if hasattr(mapping, "insert") and after in keys:
        mapping.insert(keys.index(after) + 1, key, value)
    else:
        mapping[key] = value


def migrate(data: Any) -> None:
    for entity in data.get("entities") or []:
        for field in entity.get("fields") or []:
            if "systems" not in field:
                _insert_after(field, "source_key" if "source_key" in field else None, "systems", systems_of(entity, field))
    data["version"] = VERSION_AFTER


def _flow(value: dict[str, str]) -> str:
    if not value:
        return "{}"
    return "{ " + ", ".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in value.items()) + " }"


_ENTITY_ID = re.compile(r"^  - id:\s*([A-Z0-9_]+)\s*$")
_FLOW_FIELD = re.compile(r"^(\s*- \{\s*name:\s*)([A-Za-z0-9_]+)(,.*)\}(\s*(?:#.*)?)$")
_BLOCK_FIELD = re.compile(r"^(\s*)- name:\s*([A-Za-z0-9_]+)\s*(#.*)?$")
_SOURCE_KEY = re.compile(r'(,\s*source_key:\s*(?:"(?:[^"\\]|\\.)*"|\'[^\']*\'|[^,}]+))')


def rewrite(text: str) -> str:
    data = YAML(typ="safe").load(text) or {}
    wanted = {
        (e.get("id"), f.get("name")): systems_of(e, f)
        for e in data.get("entities") or []
        for f in e.get("fields") or []
        if "systems" not in f
    }
    out, entity = [], None
    for line in text.splitlines(keepends=True):
        body, nl = (line[:-1], "\n") if line.endswith("\n") else (line, "")
        m = _ENTITY_ID.match(body)
        if m:
            entity = m.group(1)
        m = _FLOW_FIELD.match(body)
        if m and (entity, m.group(2)) in wanted:
            value = _flow(wanted.pop((entity, m.group(2))))
            rest = m.group(3)
            sk = _SOURCE_KEY.search(rest)
            if sk:
                rest = rest[: sk.end()] + f", systems: {value}" + rest[sk.end():]
            else:
                rest = rest.rstrip() + f", systems: {value} "
            out.append(f"{m.group(1)}{m.group(2)}{rest}}}{m.group(4)}{nl}")
            continue
        m = _BLOCK_FIELD.match(body)
        if m and (entity, m.group(2)) in wanted:
            out.append(line)
            out.append(f"{m.group(1)}  systems: {_flow(wanted.pop((entity, m.group(2))))}\n")
            continue
        out.append(line)
    text = "".join(out)
    return re.sub(r'^version:\s*"?0\.1"?', f'version: "{VERSION_AFTER}"', text, count=1, flags=re.MULTILINE)
