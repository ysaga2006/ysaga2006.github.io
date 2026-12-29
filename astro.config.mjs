// @ts-check
import { defineConfig } from 'astro/config';

// 自分のドメインに移るときは、site と base の2か所を書き換える。
// 例: site: 'https://example.com', base: '/blog'
export default defineConfig({
  site: 'https://ysaga2006.github.io',
  base: '/yutos-blog',
  trailingSlash: 'always',
});
