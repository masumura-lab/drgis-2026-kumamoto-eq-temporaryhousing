"""さくら配信用に、ダッシュボードへアーカイブサイトのヘッダー・フッター・ファビコンを付ける。

使い方: python scripts/archive_chrome.py out/index.html
ダッシュボードは <サイト>/dashboards/<名前>/ に置くので、サイトへのリンクは ../../ からの相対パスにする
（試験版 /dr_gis_test/ と本番 /dr_gis/ のどちらでもそのまま動く）。
"""
import re
import sys

SITE = "../../"
NAV = [
    ("index.html", "トップ"),
    ("datasets/index.html", "データ"),
    ("links/index.html", "他機関のデータ"),
    ("maps.html", "地図"),
    ("dashboards.html", "ダッシュボード"),
    ("terms.html", "利用条件"),
    ("about.html", "このサイトについて"),
]
CURRENT = "dashboards.html"


def nav_items(items):
    out = []
    for href, label in items:
        cur = ' aria-current="page"' if href == CURRENT else ""
        out.append(f'<li><a href="{SITE}{href}"{cur}>{label}</a></li>')
    return "".join(out)


HEADER = f"""<header class="archive-header" id="archive-header">
    <div class="bar">
      <a class="archive-brand" href="{SITE}index.html">災害復興GISデータアーカイブ</a>
      <button class="archive-toggle" type="button" aria-controls="archive-nav" aria-expanded="false" onclick="var h=document.getElementById('archive-header');var o=h.classList.toggle('open');this.setAttribute('aria-expanded',o)">メニュー</button>
      <nav class="archive-nav" id="archive-nav" aria-label="ウェブサイト">
        <ul>{nav_items(NAV)}</ul>
        <ul class="end"><li><a href="{SITE}en/index.html">English</a></li></ul>
      </nav>
    </div>
  </header>
"""

FOOTER = f"""  <footer class="archive-footer">
    <div class="bar">
      <p>© 災害復興GISデータアーカイブ</p>
      <p><a href="{SITE}terms.html">利用条件</a></p>
    </div>
  </footer>
"""

HEAD = f"""  <link rel="icon" type="image/png" href="{SITE}images/favicon.png">
  <link rel="stylesheet" href="assets/archive-chrome.css?v=1">
"""


def main(path):
    html = open(path, encoding="utf-8").read()
    # サイト内リンク（試験版の絶対URL）を相対パスに
    html = re.sub(r"https://masumura-lab\.jp/dr_gis(?:_test)?/", SITE, html)
    # 自前フッターの「アーカイブのトップ」リンクはヘッダーと重なるので外す
    html = html.replace(f'<a href="{SITE}">災害復興GISデータアーカイブ</a>', "")
    html = html.replace("</head>", HEAD + "</head>", 1)
    html = re.sub(r"<body([^>]*)>", lambda m: f'<body{m.group(1)} class="in-archive">', html, count=1)
    html = html.replace('<main id="main">', HEADER + '  <main id="main">', 1)
    html = html.replace("</body>", FOOTER + "</body>", 1)
    for needle in ("archive-header", "archive-footer", "favicon"):
        if needle not in html:
            sys.exit(f"{needle} を挿入できませんでした")
    open(path, "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    main(sys.argv[1])
