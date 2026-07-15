#!/usr/bin/env python3
"""Validate the embedded skill pack structure."""

from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path


ROOT_FILES = [
    "shared/contracts.md",
    "shared/failure-taxonomy.md",
    "shared/platform-compatibility.md",
    "shared/safety.md",
    "shared/project_detect.py",
    "templates/skill-template/SKILL.md",
    "scripts/install.py",
    "scripts/validate_repo.py",
    "scripts/em_config.py",
]

NAME_RE = re.compile(r"^[a-z0-9-]{1,63}$")
FRONTMATTER_KEYS = {"name", "description"}
AGENT_KEYS = ["display_name", "short_description", "default_prompt"]
REQUIRED_HEADINGS = [
    "## Applicable Scenarios",
    "## Necessary Inputs",
    "## Automatic Detection",
    "## Execution Steps",
    "## Failure Offloading",
    "## Platform Specifications",
    "## Output Conventions",
    "## Handover Relationships",
]


def parse_frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not text.startswith("---\n"):
        return {}, [f"{path}: missing YAML frontmatter"]
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, [f"{path}: unterminated YAML frontmatter"]
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            errors.append(f"{path}: invalid frontmatter line: {line}")
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data, errors


def parse_agent_yaml(path: Path) -> tuple[dict[str, str], list[str]]:
    """Parse the small required interface block without adding a YAML dependency."""

    data: dict[str, str] = {}
    errors: list[str] = []
    in_interface = False
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if not line.startswith((" ", "\t")):
            in_interface = stripped == "interface:"
            if in_interface:
                continue
            if any(stripped.startswith(f"{key}:") for key in AGENT_KEYS):
                errors.append(f"{path}:{line_no}: interface fields must be nested under interface:")
            continue

        if not in_interface:
            continue
        if not line.startswith("  ") or line.startswith("   ") or ":" not in stripped:
            errors.append(f"{path}:{line_no}: expected two-space-indented key: value")
            continue

        key, value = stripped.split(":", 1)
        if key not in AGENT_KEYS:
            continue
        value = value.strip()
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            errors.append(f"{path}:{line_no}: {key} must be a double-quoted string")
            continue
        if not isinstance(parsed, str) or not parsed:
            errors.append(f"{path}:{line_no}: {key} must be a non-empty string")
            continue
        data[key] = parsed
    return data, errors


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    for item in ROOT_FILES:
        if not (root / item).exists():
            errors.append(f"missing {item}")

    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        errors.append("missing skills/")
        return errors

    skills = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skills:
        errors.append("skills/ contains no skill directories")

    for skill in skills:
        if not NAME_RE.match(skill.name):
            errors.append(f"{skill}: invalid directory name")
        skill_md = skill / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"{skill}: missing SKILL.md")
            continue
        meta, meta_errors = parse_frontmatter(skill_md)
        errors.extend(meta_errors)
        skill_text = skill_md.read_text(encoding="utf-8")
        extra_meta = set(meta) - FRONTMATTER_KEYS
        if extra_meta:
            errors.append(f"{skill_md}: unsupported frontmatter keys: {', '.join(sorted(extra_meta))}")
        if meta.get("name") != skill.name:
            errors.append(f"{skill_md}: name must match directory name")
        if not meta.get("description"):
            errors.append(f"{skill_md}: missing description")
        for heading in REQUIRED_HEADINGS:
            if heading not in skill_text:
                errors.append(f"{skill_md}: missing required heading {heading}")
        if "(references/usage.md)" not in skill_text:
            errors.append(f"{skill_md}: must link directly to references/usage.md")

        agent_yaml = skill / "agents" / "openai.yaml"
        if not agent_yaml.exists():
            errors.append(f"{skill}: missing agents/openai.yaml")
        else:
            agent_meta, agent_errors = parse_agent_yaml(agent_yaml)
            errors.extend(agent_errors)
            for key in AGENT_KEYS:
                if not agent_meta.get(key):
                    errors.append(f"{agent_yaml}: missing {key}")
            short_description = agent_meta.get("short_description", "")
            if short_description and not 25 <= len(short_description) <= 64:
                errors.append(f"{agent_yaml}: short_description must be 25-64 characters")
            default_prompt = agent_meta.get("default_prompt", "")
            if default_prompt and f"${skill.name}" not in default_prompt:
                errors.append(f"{agent_yaml}: default_prompt must mention ${skill.name}")

        references_dir = skill / "references"
        if not references_dir.is_dir():
            errors.append(f"{skill}: missing references/")
        elif not any(references_dir.glob("*.md")):
            errors.append(f"{skill}: references/ must contain at least one markdown file")

        scripts_dir = skill / "scripts"
        if not scripts_dir.is_dir():
            errors.append(f"{skill}: missing scripts/")
        elif not any(p.is_file() for p in scripts_dir.iterdir()):
            errors.append(f"{skill}: scripts/ must contain at least one script")

    for script in sorted(root.rglob("*.py")):
        if ".git" in script.parts:
            continue
        try:
            ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
        except (SyntaxError, UnicodeDecodeError) as exc:
            errors.append(f"{script}: invalid Python: {exc}")

    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errors = validate(root)
    if errors:
        for error in errors:
            print(error)
        return 1
    print("embedded skill pack ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
