# 글 작성 마크다운 템플릿 안내

새 글을 작성할 때는 아래 템플릿 중 하나를 복사해 `src/content/posts/{category}/{YYYY-MM-DD}-{slug}.md` 경로에 저장하세요.

## 템플릿 목록

| 파일 | 용도 | 권장 저장 경로 |
| --- | --- | --- |
| [`ai-tech.md`](./ai-tech.md) | AI 논문 리뷰, 모델 최적화, 기술 정리 | `src/content/posts/ai-tech/YYYY-MM-DD-slug.md` |
| [`ai-tech-troubleshooting.md`](./ai-tech-troubleshooting.md) | 가벼운 트러블슈팅 / TIL 노트 | `src/content/posts/ai-tech/YYYY-MM-DD-slug.md` |
| [`devlog-projects.md`](./devlog-projects.md) | Jarvis(Life OS), 스팀 게임 개발 일지 | `src/content/posts/devlog-projects/YYYY-MM-DD-slug.md` |
| [`investing-macro.md`](./investing-macro.md) | 기업 평가, 섹터·매크로 분석 *(자산 액수 비공개)* | `src/content/posts/investing-macro/YYYY-MM-DD-slug.md` |
| [`essays-retro.md`](./essays-retro.md) | 분기 독서 서평, 연간 만다라트 회고, 전시·음악회 감상 | `src/content/posts/essays-retro/YYYY-MM-DD-slug.md` |

## 빠른 복사 예시

```bash
cp templates/ai-tech.md src/content/posts/ai-tech/2027-01-10-my-first-note.md
```

## Frontmatter 필수 항목

```yaml
---
title: "글 제목"
date: 2027-01-10
category: ai-tech # ai-tech | devlog-projects | investing-macro | essays-retro
tags: [tag1, tag2]
summary: "목록과 SEO 메타 설명에 표시될 1~2문장 요약"
draft: true # 공개 발행 시 false로 변경
---
```

> 작성 완료 후 `draft: false`로 변경하고 `main` 브랜치에 push하면 GitHub Actions가 자동으로 빌드·배포합니다.
