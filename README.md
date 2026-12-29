# yutos-blog

Markdown で書いた日記を、`build.py` で HTML にして GitHub Pages で公開するブログです。

## 記事を書いて公開する流れ

1. `posts/` に md ファイルを作る（ファイル名がそのまま URL になるので、`2026-12-30-osoji.md` のように半角英数字にする）
2. 先頭に front matter を書き、その下に本文を書く

   ```markdown
   ---
   title: 大掃除をした
   date: 2026-12-30
   tags: [日常]
   ---

   ## 見出しは ## から

   本文。
   ```

   - `title` と `date` は必須、`tags` は省略できる
   - h1 はタイトルに使うので、本文の見出しは `##` から始める

3. `python build.py` で `docs/` を作り直す
4. `open docs/index.html` で手元で確認する
5. `git add posts docs` → `git commit -m "…"` → `git push`

## フォルダ

- `posts/`：記事の原本（md）
- `static/`：CSS など、そのまま公開するファイル。build のたびに `docs/` にコピーされる
- `docs/`：build.py が作る公開用の HTML。手で編集しない（次の build で消える）

## 初回だけ

- `python3 -m venv .venv` → `source .venv/bin/activate` → `pip install -r requirements.txt`
- GitHub の Settings → Pages で、公開元を `main` ブランチの `/docs` にする
