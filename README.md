# yutos-blog

Markdown で書いた日記を [Astro](https://astro.build/) でサイトにして、GitHub Pages で公開するブログです。
`main` に push すると GitHub Actions が自動で build して公開するので、手元での build は要りません。

## 記事を書く

`posts/` に md ファイルを1つ足すだけです。iPhone の GitHub アプリやブラウザから足しても公開されます。

- ファイル名がそのまま URL になるので、`2026-12-30-osoji.md` のように半角英数字にする
- 先頭に front matter を書き、その下に本文を書く

```markdown
---
title: 大掃除をした
date: 2026-12-30
tags: [日常]
description: 一覧や SNS で表示される説明（省略可）
draft: false
---

## 見出しは ## から

本文。
```

- `title` と `date` は必須。`tags`、`description`、`draft` は省略できる
- `draft: true` にすると公開されない（下書き）
- h1 はタイトルに使うので、本文の見出しは `##` から始める

## できるページ

- `/`：記事一覧（新しい順）
- `/<ファイル名>/`：記事ページ（前後の記事へのリンク付き）
- `/tags/` と `/tags/<タグ>/`：タグの一覧とタグごとの記事一覧
- `/rss.xml`：RSS

## 手元で見たいとき（任意）

```sh
npm install     # 初回だけ
npm run dev     # http://localhost:4321/yutos-blog/ で確認できる
```

## フォルダ

- `posts/`：記事の原本（md）
- `src/`：見た目と仕組み（レイアウト、ページ、CSS）
- `src/site.ts`：サイト名と説明
- `astro.config.mjs`：サイトのアドレス。自分のドメインに移るときはここの `site` と `base` を書き換える
- `.github/workflows/deploy.yml`：push のたびに build して公開する設定

## 初回だけ

GitHub の Settings → Pages で、Source を「GitHub Actions」にする。
