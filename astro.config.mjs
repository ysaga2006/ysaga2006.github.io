// @ts-check
import { defineConfig } from 'astro/config';

// 自分のドメインに移るときは、site と base の2か所を書き換える。
// 例: site: 'https://example.com', base: '/'
export default defineConfig({
  site: 'https://ysaga2006.github.io',
  base: '/',
  trailingSlash: 'always',
});
