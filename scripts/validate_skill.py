from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md", "VERSION", "CHANGELOG.md",
    "skills/hunhax-code-assistant/SKILL.md",
    "config/settings.json",
    "prompts/code.md", "prompts/debug.md",
    "prompts/brainstorm.md", "prompts/solve.md",
    "prompts/review.md", "prompts/test.md",
    "prompts/context.md", "prompts/refactor.md",
    "prompts/release.md",
]
missing = [p for p in required if not (ROOT / p).is_file() or (ROOT / p).stat().st_size == 0]
if missing:
    print("Missing or empty files:", ", ".join(missing))
    sys.exit(1)

try:
    settings = json.loads((ROOT / "config/settings.json").read_text(encoding="utf-8"))
except (json.JSONDecodeError, OSError) as exc:
    print("Invalid settings.json:", exc)
    sys.exit(1)

skill = (ROOT / "skills/hunhax-code-assistant/SKILL.md").read_text(encoding="utf-8")
if not skill.startswith("---\n") or not re.search(r"(?m)^name: hunhax-code-assistant$", skill):
    print("Skill frontmatter is missing or invalid.")
    sys.exit(1)

commands = ["/code", "/debug", "/brainstorm", "/solve", "/review", "/test", "/context", "/refactor"]
missing_commands = [cmd for cmd in commands if cmd not in skill]
if missing_commands:
    print("Commands missing from SKILL.md:", ", ".join(missing_commands))
    sys.exit(1)

if settings.get("version") != (ROOT / "VERSION").read_text(encoding="utf-8").strip():
    print("Version mismatch between settings.json and VERSION.")
    sys.exit(1)

print("Skill validation passed.")
