"""さくら配信用に、ダッシュボードへアーカイブサイトのヘッダー・フッター・ファビコンを付ける。

使い方: python scripts/archive_chrome.py out/index.html [サイトのURL]
サイトのURLを渡すと、その dashboards.html のヘッダーからナビを読み取って同じ並びにする。
ダッシュボードは <サイト>/dashboards/<名前>/ に置くので、サイトへのリンクは ../../ からの相対パスにする
（試験版 /dr_gis_test/ と本番 /dr_gis/ のどちらでもそのまま動く）。
"""
import re
import sys
import urllib.request
from html import escape
from html.parser import HTMLParser

SITE = "../../"
# サイトのナビ（左・右）。転送時にサイトの dashboards.html から読み取り、取れなければこの既定値を使う。
NAV_LEFT = [
    ("about.html", "このサイトについて"),
    ("dashboards.html", "ダッシュボード"),
    ("datasets/index.html", "データ"),
    ("links/index.html", "他機関のデータ"),
    ("maps.html", "地図"),
]
NAV_RIGHT = [
    ("terms.html", "利用条件"),
    ("en/index.html", "English"),
]
CURRENT = "dashboards.html"


class _NavParser(HTMLParser):
    """Quarto のヘッダー（#quarto-header）から、ul.navbar-nav ごとのリンクを取り出す。"""

    def __init__(self):
        super().__init__()
        self.in_header = False
        self.groups = []  # [(is_right, [(href, label)])]
        self.href = None
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "header" and a.get("id") == "quarto-header":
            self.in_header = True
        if not self.in_header:
            return
        cls = a.get("class") or ""
        if tag == "ul" and "navbar-nav" in cls:
            self.groups.append(("ms-auto" in cls, []))
        elif tag == "a" and "nav-link" in cls and self.groups:
            self.href, self.text = a.get("href"), []

    def handle_data(self, data):
        if self.href is not None:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "header":
            self.in_header = False
        if tag == "a" and self.href is not None:
            label = "".join(self.text).strip()
            href = self.href[2:] if self.href.startswith("./") else self.href
            if label and not href.startswith(("http:", "https:", "#")):
                self.groups[-1][1].append((href, label))
            self.href = None


def fetch_nav(site_url):
    """サイトのナビを読み取る。失敗したら None。"""
    try:
        with urllib.request.urlopen(site_url.rstrip("/") + "/dashboards.html", timeout=30) as r:
            html = r.read().decode("utf-8")
    except Exception as e:  # noqa: BLE001
        print(f"::warning::サイトのナビを読み取れませんでした（{e}）。既定のナビを使います。")
        return None
    p = _NavParser()
    p.feed(html)
    left = [x for right, items in p.groups if not right for x in items]
    right = [x for r_, items in p.groups if r_ for x in items]
    if not left:
        print("::warning::サイトのナビが見つかりませんでした。既定のナビを使います。")
        return None
    return left, right


def nav_items(items):
    out = []
    for href, label in items:
        cur = ' aria-current="page"' if href == CURRENT else ""
        out.append(f'<li><a href="{SITE}{href}"{cur}>{escape(label)}</a></li>')
    return "".join(out)


def header(left, right):
    end = f'<ul class="end">{nav_items(right)}</ul>' if right else ""
    return f"""<header class="archive-header" id="archive-header">
    <div class="bar">
      <a class="archive-brand" href="{SITE}index.html">災害復興GISデータアーカイブ</a>
      <button class="archive-toggle" type="button" aria-controls="archive-nav" aria-expanded="false" onclick="var h=document.getElementById('archive-header');var o=h.classList.toggle('open');this.setAttribute('aria-expanded',o)">メニュー</button>
      <nav class="archive-nav" id="archive-nav" aria-label="ウェブサイト">
        <ul>{nav_items(left)}</ul>
        {end}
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


def main(path, site_url=None):
    nav = fetch_nav(site_url) if site_url else None
    left, right = nav if nav else (NAV_LEFT, NAV_RIGHT)
    print("ナビ:", " / ".join(l for _, l in left), "|", " / ".join(l for _, l in right))
    html = open(path, encoding="utf-8").read()
    # サイト内リンク（試験版の絶対URL）を相対パスに
    html = re.sub(r"https://masumura-lab\.jp/dr_gis(?:_test)?/", SITE, html)
    # 自前フッターの「アーカイブのトップ」リンクはヘッダーと重なるので外す
    html = html.replace(f'<a href="{SITE}">災害復興GISデータアーカイブ</a>', "")
    html = html.replace("</head>", HEAD + "</head>", 1)
    html = re.sub(r"<body([^>]*)>", lambda m: f'<body{m.group(1)} class="in-archive">', html, count=1)
    html = html.replace('<main id="main">', header(left, right) + '  <main id="main">', 1)
    html = html.replace("</body>", FOOTER + "</body>", 1)
    for needle in ("archive-header", "archive-footer", "favicon"):
        if needle not in html:
            sys.exit(f"{needle} を挿入できませんでした")
    open(path, "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
