#!/usr/bin/env python3
"""Validate the embedded skill pack structure and mandatory safety invariants."""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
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
LINK_RE = re.compile(r"(?<!!)\[[^]]+\]\(([^)]+)\)")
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
STATEFUL_SKILLS = {
    "can-debug",
    "debug-embedded-linux",
    "debug-gdb-openocd",
    "debug-jlink",
    "deploy-embedded-linux",
    "flash-idf",
    "flash-jlink",
    "flash-openocd",
    "modbus-debug",
    "peripheral-driver",
    "serial-monitor",
    "stm32-hal-development",
    "test-embedded-firmware",
    "visa-debug",
    "workflow",
}


def parse_string_scalar(value: str) -> str | None:
    """Accept the small, documented frontmatter subset without a YAML dependency."""

    value = value.strip()
    if not value or value.startswith(("[", "{", "|", ">", "&", "*", "!")):
        return None
    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            return None
        return parsed if isinstance(parsed, str) and parsed else None
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            return None
        parsed = value[1:-1].replace("''", "'")
        return parsed or None
    if value.startswith("#") or " #" in value:
        return None
    return value


def parse_frontmatter(path: Path) -> tuple[dict[str, str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not text.startswith("---\n"):
        return {}, [f"{path}: missing YAML frontmatter"]
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, [f"{path}: unterminated YAML frontmatter"]

    data: dict[str, str] = {}
    for line_no, line in enumerate(text[4:end].splitlines(), start=2):
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):[ ]+(.+)", line)
        if not match:
            errors.append(f"{path}:{line_no}: frontmatter must be a single key: string line")
            continue
        key, raw_value = match.groups()
        value = parse_string_scalar(raw_value)
        if value is None:
            errors.append(f"{path}:{line_no}: frontmatter value must be a non-empty scalar string")
            continue
        if key in data:
            errors.append(f"{path}:{line_no}: duplicate frontmatter key {key}")
            continue
        data[key] = value
    return data, errors


def parse_agent_yaml(path: Path) -> tuple[dict[str, str], list[str]]:
    """Parse the deliberately restricted agent metadata format used by this pack."""

    data: dict[str, str] = {}
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "interface:":
        return {}, [f"{path}: expected top-level interface:"]
    for line_no, line in enumerate(lines[1:], start=2):
        if not line or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"  ([a-z_]+): (.+)", line)
        if not match:
            errors.append(f"{path}:{line_no}: expected two-space-indented key: value")
            continue
        key, raw_value = match.groups()
        if key not in AGENT_KEYS:
            errors.append(f"{path}:{line_no}: unsupported interface key {key}")
            continue
        try:
            value = json.loads(raw_value)
        except json.JSONDecodeError:
            errors.append(f"{path}:{line_no}: {key} must be a double-quoted string")
            continue
        if not isinstance(value, str) or not value:
            errors.append(f"{path}:{line_no}: {key} must be a non-empty string")
            continue
        if key in data:
            errors.append(f"{path}:{line_no}: duplicate interface key {key}")
            continue
        data[key] = value
    return data, errors


def validate_links(root: Path, skill: Path, skill_md: Path) -> list[str]:
    errors: list[str] = []
    for raw_link in LINK_RE.findall(skill_md.read_text(encoding="utf-8")):
        link = raw_link.split("#", 1)[0].strip()
        if not link or "://" in link or link.startswith("mailto:"):
            continue
        if link.startswith("/") or ".." in Path(link).parts:
            errors.append(f"{skill_md}: unsupported local link {raw_link}")
            continue
        base = root if link.startswith("shared/") else skill
        if not (base / link).is_file():
            errors.append(f"{skill_md}: broken local link {raw_link}")
    return errors


def validate_plan_scripts(root: Path, skills: list[Path]) -> list[str]:
    errors: list[str] = []
    for skill in skills:
        plan = skill / "scripts" / "plan.py"
        if not plan.is_file():
            errors.append(f"{skill}: missing scripts/plan.py smoke-test entry point")
            continue
        try:
            completed = subprocess.run(
                [sys.executable, str(plan)],
                cwd=root,
                text=True,
                capture_output=True,
                timeout=5,
                check=False,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            errors.append(f"{plan}: smoke test could not run: {exc}")
            continue
        if completed.returncode != 0:
            errors.append(f"{plan}: smoke test failed: {completed.stderr.strip()}")
            continue
        try:
            payload = json.loads(completed.stdout)
        except json.JSONDecodeError:
            errors.append(f"{plan}: must emit JSON")
            continue
        if payload.get("skill") != skill.name:
            errors.append(f"{plan}: emitted skill does not match directory")
    return errors


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    for item in ROOT_FILES:
        if not (root / item).is_file():
            errors.append(f"missing {item}")

    contracts = root / "shared" / "contracts.md"
    if contracts.is_file():
        contract_text = contracts.read_text(encoding="utf-8")
        for heading in (
            "## State-Change Preflight Contract",
            "## Bus and Instrument Validation Contract",
            "schema_version",
        ):
            if heading not in contract_text:
                errors.append(f"{contracts}: missing {heading}")

    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return errors + ["missing skills/"]
    skills = sorted(path for path in skills_dir.iterdir() if path.is_dir())
    if not skills:
        errors.append("skills/ contains no skill directories")

    for skill in skills:
        if not NAME_RE.fullmatch(skill.name):
            errors.append(f"{skill}: invalid directory name")
        skill_md = skill / "SKILL.md"
        if not skill_md.is_file():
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
        errors.extend(validate_links(root, skill, skill_md))
        if skill.name in STATEFUL_SKILLS:
            if "shared/safety.md" not in skill_text:
                errors.append(f"{skill_md}: stateful skill must reference shared/safety.md")
            if "safety_preflight" not in skill_text:
                errors.append(f"{skill_md}: stateful skill must require safety_preflight")

        agent_yaml = skill / "agents" / "openai.yaml"
        if not agent_yaml.is_file():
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
        if not references_dir.is_dir() or not any(references_dir.glob("*.md")):
            errors.append(f"{skill}: references/ must contain markdown")
        scripts_dir = skill / "scripts"
        if not scripts_dir.is_dir() or not any(path.is_file() for path in scripts_dir.iterdir()):
            errors.append(f"{skill}: scripts/ must contain at least one script")

    for script in sorted(root.rglob("*.py")):
        if ".git" in script.parts or "__pycache__" in script.parts:
            continue
        try:
            ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
        except (SyntaxError, UnicodeDecodeError) as exc:
            errors.append(f"{script}: invalid Python: {exc}")
    errors.extend(validate_plan_scripts(root, skills))
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errors = validate(root)
    if errors:
        print("\n".join(errors))
        return 1
    print("embedded skill pack ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
