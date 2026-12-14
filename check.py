import json
import os
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://example.com/movies"      # رابط صفحة الأفلام
FILE = "seen.json"                      # ملف حفظ الأفلام اللي اتشافت
BOT_TOKEN = "PUT_YOUR_BOT_TOKEN"        # توكن البوت من @BotFather
CHAT_ID = "PUT_YOUR_CHAT_ID"            # آيدي الشات أو القناة

HEADERS = {"User-Agent": "Mozilla/5.0"}

html = requests.get(URL, timeout=20, headers=HEADERS).text
soup = BeautifulSoup(html, "html.parser")

movies = {}
for a in soup.select('a[href*="/movie"]'):
    name = a.get("title") or a.get_text(strip=True)
    if name:
        movies[a["href"]] = name

print("لقيت", len(movies), "فيلم")
if not movies:
    sys.exit("مفيش أفلام اتقرأت")

seen = set(json.load(open(FILE))) if os.path.exists(FILE) else None

# أول تشغيل: بنحفظ بس من غير ما نبعت (عشان ما يبعتش كل الأفلام مرة واحدة)
if seen is not None:
    for href in movies.keys() - seen:
        requests.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            params={
                "chat_id": CHAT_ID,
                "text": f"🎬 فيلم جديد: {movies[href]}\n{urljoin(URL, href)}",
            },
            timeout=20,
        )
        print("اتبعت:", movies[href])

json.dump(sorted(movies.keys()), open(FILE, "w"), ensure_ascii=False)
