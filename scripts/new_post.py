#!/usr/bin/env python3
"""새 블로그 포스트(draft: true) 생성 스크립트.

필수 패키지:
    pip install questionary

사용법:
    python3 scripts/new_post.py
"""

from __future__ import annotations

import datetime as dt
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
TEMPLATES_DIR = REPO_ROOT / "templates"

CATEGORIES: dict[str, tuple[str, str, str]] = {
    "1": ("ai-tech", "AI & Tech", "ai-tech.md"),
    "2": ("devlog-projects", "DevLog & Projects", "devlog-projects.md"),
    "3": ("investing-macro", "Investing & Macro", "investing-macro.md"),
    "4": ("essays-retro", "Essays & Retro", "essays-retro.md"),
}

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(\r?\n|\Z)", re.DOTALL)
DRAFT_ANY_RE = re.compile(r"^draft\s*:\s*(true|false)\s*$", re.MULTILINE | re.IGNORECASE)
DATE_RE = re.compile(r"^date\s*:.*$", re.MULTILINE)
TITLE_RE = re.compile(r'^title\s*:\s*["\']?(.*?)["\']?\s*$', re.MULTILINE)


def normalize_slug(raw: str) -> str:
    """URL에 안전한 slug 형태로 변환한다."""
    slug = raw.strip().lower()
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"[^a-z0-9-]", "", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug


def check_slug_issues(raw: str) -> list[str]:
    """원본 입력값이 slug 규칙에 어긋나는 이유를 목록으로 반환한다."""
    issues: list[str] = []
    if not raw.strip():
        issues.append("빈 값입니다.")
        return issues

    if raw != raw.strip():
        issues.append("앞뒤에 공백이 있습니다.")
    if re.search(r"[A-Z]", raw):
        issues.append("영문 대문자가 포함되어 있습니다 (소문자만 권장).")
    if re.search(r"[\s_]", raw):
        issues.append("공백 또는 밑줄(_)이 포함되어 있습니다 (하이픈 '-' 사용).")
    if re.search(r"[^a-zA-Z0-9\s_-]", raw):
        issues.append("허용되지 않는 문자(한글/특수문자 등)가 포함되어 있습니다.")
    if re.search(r"-{2,}", raw):
        issues.append("연속된 하이픈('--')이 포함되어 있습니다.")
    if raw.strip().startswith("-") or raw.strip().endswith("-"):
        issues.append("앞 또는 뒤에 하이픈('-')이 있습니다.")
    return issues


def is_valid_slug(slug: str) -> bool:
    """표준 slug 형식(영문 소문자, 숫자, 단일 하이픈 구분)인지 검증한다."""
    return bool(SLUG_RE.fullmatch(slug))


def prompt_validated_slug() -> str | None:
    """slug를 입력받아 형식 검사 및 변환 확인을 거쳐 유효한 slug를 반환한다."""
    while True:
        raw_slug = input("slug를 입력하세요 (예: llm-quantization-notes): ")

        if is_valid_slug(raw_slug):
            print(f"✔ slug 형식 확인 완료: {raw_slug}")
            return raw_slug

        issues = check_slug_issues(raw_slug)
        print("\n⚠ 입력한 slug가 표준 형식에 맞지 않습니다:")
        for issue in issues:
            print(f"  - {issue}")

        suggested = normalize_slug(raw_slug)
        if not suggested or not is_valid_slug(suggested):
            print("  → 자동 변환 결과가 비어 있거나 유효하지 않습니다. 영문 소문자/숫자/하이픈(-)으로 다시 입력해 주세요.\n")
            continue

        print(f"  → 자동 변환 제안: {suggested}")
        use_suggested = questionary.confirm(
            f"변환된 slug '{suggested}'(으)로 계속 진행할까요? (아니오 선택 시 다시 입력)",
            default=True,
        ).ask()

        if use_suggested is None:
            return None
        if use_suggested:
            print(f"✔ 변환된 slug 적용 완료: {suggested}")
            return suggested
        print("다시 입력해 주세요.\n")


def parse_frontmatter(text: str) -> str | None:
    match = FRONTMATTER_RE.match(text)
    return match.group(1) if match else None


def replace_frontmatter(text: str, new_fm: str) -> str:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("유효한 YAML frontmatter(--- ... ---)를 찾을 수 없습니다.")
    newline = match.group(2)
    return f"---\n{new_fm}\n---{newline}{text[match.end():]}"


def main() -> None:
    print("\n=== 카테고리 목록 ===")
    for num, (cat_id, label, _) in CATEGORIES.items():
        print(f"  {num}. {label} ({cat_id})")

    cat_num = input("\n카테고리 번호를 입력하세요 (1-4): ").strip()
    if cat_num not in CATEGORIES:
        print(f"잘못된 카테고리 번호입니다: {cat_num}", file=sys.stderr)
        sys.exit(1)

    category_id, category_label, default_template = CATEGORIES[cat_num]

    template_name = default_template
    if category_id == "ai-tech":
        template_name = questionary.select(
            "사용할 AI & Tech 템플릿을 선택하세요:",
            choices=[
                questionary.Choice("논문 리뷰 / 기술 정리 (ai-tech.md)", value="ai-tech.md"),
                questionary.Choice(
                    "트러블슈팅 / TIL 노트 (ai-tech-troubleshooting.md)",
                    value="ai-tech-troubleshooting.md",
                ),
            ],
        ).ask()
        if not template_name:
            print("취소되었습니다.")
            return

    slug = prompt_validated_slug()
    if slug is None:
        print("취소되었습니다.")
        return

    custom_title = input("글 제목 (엔터 시 템플릿 기본값 유지): ").strip()

    today = dt.date.today().isoformat()
    template_path = TEMPLATES_DIR / template_name
    if not template_path.exists():
        print(f"템플릿 파일을 찾을 수 없습니다: {template_path}", file=sys.stderr)
        sys.exit(1)

    target_dir = POSTS_DIR / category_id
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / f"{today}-{slug}.md"

    if target_path.exists():
        overwrite = questionary.confirm(
            f"이미 파일이 존재합니다 ({target_path.relative_to(REPO_ROOT)}). 덮어쓸까요?",
            default=False,
        ).ask()
        if not overwrite:
            print("취소되었습니다.")
            return

    content = template_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(content)
    if fm is None:
        print("템플릿에 유효한 frontmatter가 없습니다.", file=sys.stderr)
        sys.exit(1)

    if DATE_RE.search(fm):
        fm = DATE_RE.sub(f"date: {today}", fm, count=1)
    else:
        fm += f"\ndate: {today}"

    if custom_title:
        escaped_title = custom_title.replace('"', '\\"')
        if TITLE_RE.search(fm):
            fm = TITLE_RE.sub(f'title: "{escaped_title}"', fm, count=1)
        else:
            fm = f'title: "{escaped_title}"\n' + fm

    if DRAFT_ANY_RE.search(fm):
        fm = DRAFT_ANY_RE.sub("draft: true", fm, count=1)
    else:
        fm += "\ndraft: true"

    final_content = replace_frontmatter(content, fm)
    target_path.write_text(final_content, encoding="utf-8")

    rel_path = target_path.relative_to(REPO_ROOT)
    print(f"\n생성 완료 [{category_label}]: {rel_path}")
    print("작성이 끝나면 `python3 scripts/publish_post.py`로 발행할 수 있습니다.")


if __name__ == "__main__":
    main()
