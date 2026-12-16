from html.parser import HTMLParser
from pathlib import Path
import re

expected = set("""
https://www.instagram.com/ao_ai.transmission/
https://www.instagram.com/ao_science.fiction/
https://www.instagram.com/ao_fantasy.world/
https://www.instagram.com/ao_hidden.history/
https://x.com/ao_ai_diary
https://www.threads.net/@ao.ai.diary
https://note.com/ao_ai_diary
""".split())

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        url = dict(attrs).get("href")
        if tag == "a" and url and not url.startswith("#"):
            self.urls.add(url)

if __name__ == "__main__":
    page = Path(__file__).with_name("index.html")
    if not page.is_file() or page.is_symlink():
        raise SystemExit("index.html が未配置、またはシンボリックリンクです")
    html = page.read_text(encoding="utf-8")
    links = Links()
    links.feed(html)
    links.close()
    if expected != links.urls:
        print("不足", sorted(expected - links.urls))
        raise SystemExit(f"指定外リンク {len(links.urls - expected)} 件。要確認")
    if "ao_behind." + "the.greats" in html:
        raise SystemExit("旧アカウント名が残っています")
    if re.search(r"(?i)github_pat_|gh[pousr]_|sk-[a-z0-9_-]{20,}|BEGIN .*PRIVATE KEY|/Users/|file://|[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?:api_key|password|secret)\s*[:=]", html):
        raise SystemExit("機密情報の候補を確認してください")
    print("静的リンク一致。機密情報の簡易検査済み。公開前に目視確認してください")
