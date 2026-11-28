"""Pre-release verification and deployment helper for AegisInquisitor."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FORBIDDEN_PATH_PATTERNS = (
    re.compile(r"/Users/"),
    re.compile(r"127\.0\.0\.1"),
    re.compile(r"localhost:78\d{2}"),
)


def validate_release_bundle(repo_root: Path) -> dict:
    """Validate plugin manifest, skills, hooks, docs, and path hygiene before release."""
    errors: list[str] = []
    manifest_path = repo_root / "plugin.json"
    if not manifest_path.is_file():
        return {"ok": False, "version": "", "tag": "", "errors": ["Missing plugin.json"], "next_commands": []}

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    version = str(manifest.get("version", "")).strip()
    if not version:
        errors.append("plugin.json missing 'version'")

    for rule_rel in manifest.get("rules", []):
        if not (repo_root / rule_rel).is_file():
            errors.append(f"Missing rule file: {rule_rel}")

    for skill_rel in manifest.get("skills", []):
        skill_md = repo_root / skill_rel / "SKILL.md"
        if not skill_md.is_file() or not skill_md.read_text(encoding="utf-8").startswith("---"):
            errors.append(f"Invalid or missing skill frontmatter: {skill_rel}/SKILL.md")

    hooks_rel = manifest.get("hooks", "")
    hooks_path = repo_root / hooks_rel
    if not hooks_rel or not hooks_path.is_file():
        errors.append(f"Missing hooks file: {hooks_rel}")
    else:
        hooks_data = json.loads(hooks_path.read_text(encoding="utf-8"))
        for entries in hooks_data.get("hooks", {}).values():
            for entry in entries:
                for hook in entry.get("hooks", []):
                    cmd = hook.get("command", "")
                    match = re.search(r"\$\{PLUGIN_ROOT\}/([^\s\"']+)", cmd)
                    if match and not (repo_root / match.group(1)).is_file():
                        errors.append(f"Missing hook script: {match.group(1)}")

    for required_doc in ("README.md", "llms.txt", "LICENSE"):
        if not (repo_root / required_doc).is_file():
            errors.append(f"Missing required file: {required_doc}")

    scan_roots = [
        repo_root / "plugin.json",
        repo_root / "hooks.json",
        repo_root / "README.md",
        repo_root / "llms.txt",
        *(repo_root / "rules").glob("*.md"),
        *(repo_root / "skills").glob("*/SKILL.md"),
        *(p for p in (repo_root / "scripts").glob("*.py") if p.name != "release_check.py"),
    ]
    for path in scan_roots:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN_PATH_PATTERNS:
            if pattern.search(text):
                errors.append(f"Forbidden local path pattern {pattern.pattern!r} in {path.relative_to(repo_root)}")

    tag = f"v{version}" if version else "v0.1.0"
    next_commands = [
        "pytest -q tests/",
        f"git tag -a {tag} -m 'Release {tag}' && git push origin {tag}",
        "npx skills add Sierra0106/aegis-inquisitor --agent antigravity --yes",
    ]
    return {
        "ok": len(errors) == 0,
        "version": version,
        "tag": tag,
        "errors": errors,
        "next_commands": next_commands,
    }


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(argv[0]).resolve() if argv else Path(__file__).resolve().parent.parent
    result = validate_release_bundle(repo_root)
    status = "PASS" if result["ok"] else "FAIL"
    print(f"AegisInquisitor Release Check [{status}] — version {result['version']} (tag {result['tag']})")
    if result["errors"]:
        for err in result["errors"]:
            print(f"  - ERROR: {err}")
        return 1
    print("Next release/deploy commands:")
    for cmd in result["next_commands"]:
        print(f"  $ {cmd}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
