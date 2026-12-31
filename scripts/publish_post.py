#!/usr/bin/env python3
"""draft: true인 블로그 포스트를 선택해 draft: false로 발행하는 스크립트.

필수 패키지:
    pip install questionary

사용법:
    python3 scripts/publish_post.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import questionary
except ImportError:
    print(
        "오류: 'questionary' 패키지가 설치되어 있지 않습니다.\n"
        "아래 명령어로 설치 후 다시 실행해 주세요:\n\n"
        "    pip install questionary\n",
        file=sys.stderr,
    )
    sys.exit(1)

REPO_ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = REPO_ROOT / "src" / "content" / "posts"

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(\r?\n|\Z)", re.DOTALL)
DRAFT_TRUE_RE = re.compile(r"^draft\s*:\s*true\s*$", re.MULTILINE | re.IGNORECASE)
TITLE_RE = re.compile(r'^title\s*:\s*["\']?(.*?)["\']?\s*$', re.MULTILINE)


def parse_frontmatter(text: str) -> str | None:
    match = FRONTMATTER_RE.match(text)
    return match.group(1) if match else None


def replace_frontmatter(text: str, new_fm: str) -> str:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("유효한 YAML frontmatter(--- ... ---)를 찾을 수 없습니다.")
    newline = match.group(2)
    return f"---\n{new_fm}\n---{newline}{text[match.end():]}"


def find_draft_posts() -> list[tuple[Path, str]]:
    """src/content/posts/ 아래에서 frontmatter가 draft: true인 포스트 목록을 반환한다."""
    drafts: list[tuple[Path, str]] = []
    if not POSTS_DIR.exists():
        return drafts

    for path in sorted(POSTS_DIR.rglob("*")):
        if path.suffix not in {".md", ".mdx"} or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            continue
        if DRAFT_TRUE_RE.search(fm):
            title_match = TITLE_RE.search(fm)
            title = title_match.group(1).strip() if title_match else path.stem
            drafts.append((path, title))

    return drafts


def main() -> None:
    drafts = find_draft_posts()
    if not drafts:
        print("\n발행할 draft(draft: true) 포스트가 없습니다.")
        return

    choices = [
        questionary.Choice(
            title=f"{path.relative_to(POSTS_DIR)}  —  {title}",
            value=path,
        )
        for path, title in drafts
    ]

    selected_path: Path | None = questionary.select(
        "발행(draft: false)할 포스트를 선택하세요:",
        choices=choices,
    ).ask()

    if selected_path is None:
        print("취소되었습니다.")
        return

    text = selected_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    if fm is None:
        print("유효한 frontmatter를 찾을 수 없습니다.", file=sys.stderr)
        sys.exit(1)

    new_fm = DRAFT_TRUE_RE.sub("draft: false", fm, count=1)
    updated_text = replace_frontmatter(text, new_fm)
    selected_path.write_text(updated_text, encoding="utf-8")

    rel_path = selected_path.relative_to(REPO_ROOT)
    print(f"\n발행 상태로 변경 완료: {rel_path} (draft: false)")


if __name__ == "__main__":
    main()
