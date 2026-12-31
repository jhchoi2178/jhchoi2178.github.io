# J.H.CHOI — Research Notes & Engineering Log

Astro 기반의 커스텀 정적 블로그입니다. **퍼블릭 브랜딩(GitHub 블로그)**과 **프라이빗 기록(Notion)**을 분리하고, 지속 가능하게 운영할 수 있도록 4개 대분류 구조로 설계되었습니다.

## 1. 디렉토리 구조

```text
.
├── .github/workflows/deploy.yml   # GitHub Actions 자동 빌드/배포
├── _drafts/legacy-jekyll/         # 기존 Jekyll 포스트 및 에셋 보관 (공개 빌드 제외)
├── public/                        # 정적 파일 (avatar.png, favicon.svg)
├── templates/                     # 카테고리별 글 작성 템플릿 (4종)
└── src/
    ├── config/site.ts             # 사이트 메타데이터, 4개 카테고리, Giscus 설정
    ├── content.config.ts          # Astro Content Collections Frontmatter 스키마
    ├── content/posts/
    │   ├── ai-tech/               # AI & Tech
    │   ├── devlog-projects/       # DevLog & Projects
    │   ├── investing-macro/       # Investing & Macro
    │   └── essays-retro/          # Essays & Retro
    ├── components/                # Header, Footer, Giscus
    ├── layouts/BaseLayout.astro   # 공통 레이아웃, SEO/OG, 테마 전환
    ├── pages/                     # index, categories, about, posts/[...slug], rss.xml, 404
    └── styles/global.css          # 라이트/다크 디자인 시스템 (Vanilla CSS)
```

## 2. 카테고리 구조 및 작성 가이드

| 카테고리 폴더 | 화면 표시명 | 포함 콘텐츠 | 권장 주기 |
| --- | --- | --- | --- |
| `ai-tech` | **AI & Tech** | AI Scientist 논문 리뷰, 모델 최적화, 트러블슈팅, 개발 팁 | 월 1회 (필수) |
| `devlog-projects` | **DevLog & Projects** | Jarvis(Life OS) 개발 아키텍처·배포기, 스팀 게임 개발 일지 | 격주 ~ 월 1회 |
| `investing-macro` | **Investing & Macro** | 기업 평가, 섹터·매크로 분석, 포트폴리오 회고 *(자산 액수 비공개)* | 월 1~2회 |
| `essays-retro` | **Essays & Retro** | 분기 독서 서평, 연간 만다라트 회고, 전시·음악회 감상(공개 가능 선) | 분기 / 연 1회 |

> **제외 대상 (Notion으로 이동)**
> 짧은 일기, 분노 반성문, 도파민 디톡스 로그, 감정 플레이리스트, 개인 자산 액수·지출 내역, 대인관계·멘탈 기록, 단순 요리 메모.

## 3. 새 글 작성 워크플로우

1. `templates/{category}.md` 파일을 복사해 아래 경로에 저장합니다.
   ```text
   src/content/posts/{category}/{YYYY-MM-DD}-{slug}.md
   ```
2. Frontmatter 표준을 채웁니다 (`title`, `date`, `category`, `tags`, `summary`, `draft`).
   ```yaml
   ---
   title: "글 제목"
   date: 2027-01-15
   category: ai-tech # ai-tech | devlog-projects | investing-macro | essays-retro
   tags: [llm, optimization]
   summary: "목록과 SEO 메타 설명에 표시될 1~2문장 요약"
   draft: true # 발행 준비 완료 시 false로 변경
   ---
   ```
3. 발행 시 `draft: false`로 바꾼 뒤 `main` 브랜치에 push하면 GitHub Actions가 자동으로 빌드·배포합니다.

## 4. 로컬 개발 및 빌드

```bash
npm install
npm run dev      # 로컬 미리보기 (http://localhost:4321)
npm run build    # 프로덕션 빌드 검증 (dist/)
npm run preview  # 빌드 결과 미리보기
```

## 5. GitHub Pages 배포 설정 (최초 1회)

이 저장소는 `.github/workflows/deploy.yml`을 통해 배포됩니다. GitHub 저장소의 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 설정해 주세요.

## 6. 댓글 (Giscus) 연동 방법 (선택)

1. GitHub 저장소의 **Settings → Features → Discussions**를 활성화합니다.
2. [giscus.app](https://giscus.app/ko)에서 저장소(`jhchoi2178/jhchoi2178.github.io`)의 `repoId`, `categoryId`를 발급받습니다.
3. `src/config/site.ts`의 `SITE.giscus` 값을 채우고 `enabled: true`로 변경합니다.

## 7. 운영 팁

- **완벽주의 경계**: 거창한 논문급 글만 쓰려 하지 말고, "오늘 해결한 문제 1개" 또는 "읽은 논문 핵심 3줄 + 내 의견" 수준의 짧은 노트도 `ai-tech`에 가볍게 발행하세요.
- **기존 글 보관**: 마이그레이션 전 Jekyll 포스트 3개와 이미지는 `_drafts/legacy-jekyll/`에 보관되어 있어 공개 빌드에는 노출되지 않습니다.
