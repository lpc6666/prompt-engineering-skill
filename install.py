"""Install the public skill for the current Codex user. No network access."""

import argparse
import os
from pathlib import Path

NAME = "prompt-engineering"
FILES = ("SKILL.md", "agents/openai.yaml", "references/templates.md", "references/evaluation.md")
RULE = (
    "<!-- prompt-engineering:start -->\n"
    "- 用户请你判断初步方案、核查其他 AI 的建议、起草或修改交给 AI 的话时，"
    "使用 `$prompt-engineering`。技能未出现在列表时直接读取当前用户的 "
    "`~/.agents/skills/prompt-engineering/SKILL.md`。只问概念或直接要求执行任务时按原任务处理。\n"
    "<!-- prompt-engineering:end -->\n"
)


def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-routing", action="store_true",
                        help="Append an opt-in rule to the active user-level Codex instructions.")
    args = parser.parse_args()

    source = Path(__file__).resolve().parent / NAME
    target = Path.home() / ".agents" / "skills" / NAME
    codex = Path(os.environ["CODEX_HOME"]).expanduser() if os.getenv("CODEX_HOME") else Path.home() / ".codex"
    if not codex.is_absolute():
        raise SystemExit("Use an absolute CODEX_HOME path.")
    other = codex / "skills" / NAME
    if (other / "SKILL.md").exists() and other.resolve() != target.resolve():
        raise SystemExit(f"Another user installation exists at {other}. Review it before installing.")

    package = {name: (source / name).read_bytes() for name in FILES}
    if target.is_symlink():
        raise SystemExit(f"Refusing to install over a symlink at {target}.")
    if target.exists():
        for name, data in package.items():
            path = target / name
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Existing installation differs. Left unchanged: {target}")
    else:
        target.mkdir(parents=True)
        for name, data in package.items():
            path = target / name
            path.parent.mkdir(exist_ok=True)
            with path.open("xb") as handle:
                handle.write(data)
    print(f"Skill ready: {target}")

    if args.with_routing:
        codex.mkdir(parents=True, exist_ok=True)
        guide = codex / "AGENTS.override.md"
        if not guide.is_file() or not guide.read_text(encoding="utf-8-sig").strip():
            guide = codex / "AGENTS.md"
        if guide.is_symlink():
            raise SystemExit(f"Add the routing rule manually to the linked file: {guide}")
        old = guide.read_text(encoding="utf-8-sig") if guide.exists() else ""
        if RULE not in old:
            if "prompt-engineering:start" in old or "prompt-engineering:end" in old:
                raise SystemExit(f"Existing routing rule was edited. Left unchanged: {guide}")
            newline = "\r\n" if guide.exists() and b"\r\n" in guide.read_bytes() else "\n"
            with guide.open("a", encoding="utf-8", newline=newline) as handle:
                handle.write(("\n\n" if old else "") + RULE)
        print(f"Routing rule ready: {guide}")


if __name__ == "__main__":
    install()
