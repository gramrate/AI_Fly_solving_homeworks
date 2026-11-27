"""Discover skill metadata while pinning complete instructions per run."""

import hashlib
import re
from pathlib import Path

import yaml


def discover(directory):
    skills, errors = {}, []
    for path in sorted(Path(directory).glob("*/SKILL.md")):
        try:
            if path.is_symlink() or path.parent.is_symlink():
                raise ValueError("symlink is not allowed")
            content = path.read_text()
            if len(content) > 100_000:
                raise ValueError("skill exceeds 100000 characters")
            parts = content.split("---", 2)
            if len(parts) != 3 or parts[0].strip():
                raise ValueError("missing YAML frontmatter")
            meta = yaml.safe_load(parts[1])
            if not isinstance(meta, dict):
                raise ValueError("frontmatter must be an object")
            name, description = meta.get("name"), meta.get("description")
            if not isinstance(name, str) or not re.fullmatch(
                r"[a-z0-9]+(?:-[a-z0-9]+)*", name
            ):
                raise ValueError("invalid name")
            if not isinstance(description, str) or not description.strip():
                raise ValueError("description is required")
            if name in skills:
                raise ValueError("duplicate name")
            skills[name] = {
                "name": name,
                "description": description,
                "content": content,
                "sha256": hashlib.sha256(content.encode()).hexdigest(),
            }
        except (ValueError, OSError, yaml.YAMLError) as exc:
            errors.append({"path": str(path), "error": str(exc)})
    return skills, errors
