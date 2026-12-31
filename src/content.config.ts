import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const posts = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/posts' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    category: z.enum([
      'ai-tech',
      'devlog-projects',
      'investing-macro',
      'essays-retro',
    ]),
    tags: z
      .array(z.union([z.string(), z.number()]).transform(String))
      .default([]),
    summary: z.string(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { posts };
