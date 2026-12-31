export type CategoryId =
  | 'ai-tech'
  | 'devlog-projects'
  | 'investing-macro'
  | 'essays-retro';

export interface CategoryMeta {
  id: CategoryId;
  label: string;
  shortLabel: string;
  description: string;
  cadence: string;
  note?: string;
}

export const SITE = {
  title: 'J.H.CHOI',
  fullTitle: 'J.H.CHOI — Research Notes & Engineering Log',
  description:
    'AI Scientist 최재현의 기술 노트, 프로젝트 개발기, 투자·매크로 분석 및 회고 아카이브',
  author: 'Jaehyun Choi',
  authorKo: '최재현',
  role: 'AI Scientist',
  email: 'jhchoi2178@gmail.com',
  github: 'https://github.com/jhchoi2178',
  siteUrl: 'https://jhchoi2178.github.io',
  lang: 'ko',
  nav: [
    { label: 'Notes', href: '/' },
    { label: 'Categories', href: '/categories/' },
    { label: 'About', href: '/about/' },
  ],
  /**
   * Giscus 댓글 연동을 원할 경우 GitHub Discussions 활성화 후
   * https://giscus.app 에서 발급받은 값으로 교체하고 enabled를 true로 바꾸세요.
   */
  giscus: {
    enabled: false,
    repo: 'jhchoi2178/jhchoi2178.github.io',
    repoId: '',
    category: 'Announcements',
    categoryId: '',
  },
} as const;

export const CATEGORIES: CategoryMeta[] = [
  {
    id: 'ai-tech',
    label: 'AI & Tech',
    shortLabel: 'AI & Tech',
    description: 'AI Scientist 관점의 논문 리뷰, 모델 최적화, 트러블슈팅, 개발 팁',
    cadence: '월 1회 (필수)',
  },
  {
    id: 'devlog-projects',
    label: 'DevLog & Projects',
    shortLabel: 'DevLog',
    description: 'Jarvis(Life OS) 개발 아키텍처·배포기, 스팀 게임 개발 일지',
    cadence: '격주 ~ 월 1회',
  },
  {
    id: 'investing-macro',
    label: 'Investing & Macro',
    shortLabel: 'Investing',
    description: '기업 평가 글, 섹터·매크로 분석, 포트폴리오 회고',
    cadence: '월 1~2회',
    note: '개인 자산 액수 비공개 원칙 준수',
  },
  {
    id: 'essays-retro',
    label: 'Essays & Retro',
    shortLabel: 'Essays',
    description: '분기 독서 서평, 연간 만다라트 회고, 전시·음악회 감상(공개 가능 선)',
    cadence: '분기 / 연 1회',
  },
];

export const CATEGORY_MAP: Record<CategoryId, CategoryMeta> = Object.fromEntries(
  CATEGORIES.map((c) => [c.id, c])
) as Record<CategoryId, CategoryMeta>;

export function getCategoryMeta(id: CategoryId): CategoryMeta {
  return CATEGORY_MAP[id];
}

export function formatDate(date: Date): string {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${year}.${month}.${day}`;
}

export function estimateReadingTime(content: string): number {
  const plain = content
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`[^`]*`/g, ' ')
    .replace(/[#>*_\-\[\]()]/g, ' ')
    .trim();
  if (!plain) return 1;
  // Blend Korean character reading speed (~450 chars/min) and whitespace words (~200 wpm)
  const chars = plain.replace(/\s+/g, '').length;
  return Math.max(1, Math.round(chars / 480));
}
