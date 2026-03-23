#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_GLOB = "unlua-*"
REQUIRED_FRONTMATTER_KEYS = ("name", "description")
REQUIRED_AGENT_KEYS = ("display_name", "short_description", "default_prompt")


def has_utf8_bom(raw: bytes) -> bool:
    return raw.startswith(b"\xef\xbb\xbf")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    block = text[4:end]
    data: dict[str, str] = {}
    for line in block.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def validate_yaml_pairs(file_path: Path, required_keys: tuple[str, ...]) -> list[str]:
    errors: list[str] = []
    raw = file_path.read_bytes()
    if has_utf8_bom(raw):
        errors.append(f"{file_path}: UTF-8 BOM detected")
    text = raw.decode("utf-8", errors="replace")
    data: dict[str, str] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    for key in required_keys:
        if not data.get(key):
            errors.append(f"{file_path}: missing key '{key}'")
    return errors


def validate_skill_dir(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"{skill_dir}: missing SKILL.md")
        return errors

    raw = skill_md.read_bytes()
    if has_utf8_bom(raw):
        errors.append(f"{skill_md}: UTF-8 BOM detected")
    text = raw.decode("utf-8", errors="replace")
    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        errors.append(f"{skill_md}: invalid YAML frontmatter delimiters")
        return errors

    for key in REQUIRED_FRONTMATTER_KEYS:
        if not frontmatter.get(key):
            errors.append(f"{skill_md}: missing frontmatter key '{key}'")

    expected_name = skill_dir.name
    if frontmatter.get("name") != expected_name:
        errors.append(
            f"{skill_md}: name mismatch (expected '{expected_name}', got '{frontmatter.get('name', '')}')"
        )

    agents_yaml = skill_dir / "agents" / "openai.yaml"
    if not agents_yaml.exists():
        errors.append(f"{skill_dir}: missing agents/openai.yaml")
    else:
        errors.extend(validate_yaml_pairs(agents_yaml, REQUIRED_AGENT_KEYS))

    references_dir = skill_dir / "references"
    if not references_dir.exists():
        errors.append(f"{skill_dir}: missing references directory")

    return errors


def main() -> int:
    skill_dirs = sorted(path for path in ROOT.glob(SKILL_GLOB) if path.is_dir())
    if not skill_dirs:
        print("No unlua-* skill directories found.")
        return 2

    errors: list[str] = []
    for skill_dir in skill_dirs:
        errors.extend(validate_skill_dir(skill_dir))

    if errors:
        print("Validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Validation OK")
    print(f"- skills checked: {len(skill_dirs)}")
    print("- frontmatter, agents config, and references directories are present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())