"""posts/ の Markdown 記事を HTML にして docs/ に書き出す。

使い方: python build.py
GitHub Pages は docs/ をそのまま公開する。
"""

import html
import shutil
from pathlib import Path

import markdown

SITE_TITLE = "yutos-blog"

POSTS_DIR = Path("posts")
STATIC_DIR = Path("static")
OUT_DIR = Path("docs")


def parse_post(path):
    """md ファイルを front matter（辞書）と本文に分ける。"""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: 先頭に front matter（--- で囲んだ部分）がありません")
    _, info, body = text.split("---", 2)

    meta = {}
    for line in info.splitlines():
        if not line.strip():
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()

    for key in ("title", "date"):
        if key not in meta:
            raise ValueError(f"{path}: front matter に {key} がありません")

    meta["tags"] = parse_tags(meta.get("tags", ""))
    return meta, body


def parse_tags(value):
    """'[日常, 技術]' のような文字列をリスト ['日常', '技術'] にする。"""
    value = value.strip().removeprefix("[").removesuffix("]")
    return [t.strip() for t in value.split(",") if t.strip()]


def page(title, content, home_link=True):
    """全ページ共通の外枠（head とヘッダー）で中身を包む。"""
    site = html.escape(SITE_TITLE)
    header = f'<a href="index.html">{site}</a>' if home_link else site
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">{header}</header>
<main>
{content}
</main>
</body>
</html>
"""


def render_post(meta, body_html):
    """記事1本のページを作る。"""
    title = html.escape(meta["title"])
    date = html.escape(meta["date"])
    tags = "".join(f"<li>{html.escape(t)}</li>" for t in meta["tags"])
    tags_html = f'<ul class="tags">{tags}</ul>' if tags else ""
    content = f"""<article>
<h1>{title}</h1>
<time datetime="{date}">{date}</time>
{tags_html}
{body_html}
</article>"""
    return page(meta["title"], content)


def render_index(entries):
    """記事一覧のページを作る。entries は新しい順に並んでいる前提。"""
    items = []
    for e in entries:
        date = html.escape(e["date"])
        title = html.escape(e["title"])
        items.append(f'<li><time datetime="{date}">{date}</time> <a href="{e["url"]}">{title}</a></li>')
    content = '<ul class="post-list">\n' + "\n".join(items) + "\n</ul>"
    return page(SITE_TITLE, content, home_link=False)


def main():
    OUT_DIR.mkdir(exist_ok=True)

    # 消した記事のページが残らないよう、前回作った HTML を消してから作り直す
    for old in OUT_DIR.glob("*.html"):
        old.unlink()

    # CSS など、そのまま公開するファイルを static/ から docs/ にコピーする
    if STATIC_DIR.exists():
        for f in STATIC_DIR.iterdir():
            if f.is_file():
                shutil.copy(f, OUT_DIR / f.name)

    # GitHub Pages 標準の変換（Jekyll）を止めて、docs/ をそのまま公開させる
    (OUT_DIR / ".nojekyll").touch()

    entries = []
    for p in sorted(POSTS_DIR.glob("*.md")):
        meta, body = parse_post(p)
        body_html = markdown.markdown(body, extensions=["extra"])
        url = p.stem + ".html"
        (OUT_DIR / url).write_text(render_post(meta, body_html), encoding="utf-8")
        entries.append({"title": meta["title"], "date": meta["date"], "url": url})

    # 日付の新しい順。同じ日付ならファイル名の逆順
    entries.sort(key=lambda e: (e["date"], e["url"]), reverse=True)
    (OUT_DIR / "index.html").write_text(render_index(entries), encoding="utf-8")

    print(f"{len(entries)} 件の記事を {OUT_DIR}/ に書き出しました")


if __name__ == "__main__":
    main()
