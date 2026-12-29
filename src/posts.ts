import { getCollection } from 'astro:content';

// 下書き（draft: true）を除き、新しい順に並べた記事一覧
export async function getPosts() {
  const posts = await getCollection('posts', ({ data }) => !data.draft);
  return posts.sort(
    (a, b) => b.data.date.getTime() - a.data.date.getTime() || b.id.localeCompare(a.id),
  );
}
