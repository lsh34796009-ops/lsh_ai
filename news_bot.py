import urllib.request
import xml.etree.ElementTree as ET
import os
import json

# 카테고리별 Google News RSS (한국어) 및 가져올 개수
NEWS_CATEGORIES = [
    {"name": "IT", "count": 2, "url": "https://news.google.com/rss/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGRqTVhZU0FtdHZHZ0pMVWlnQVAB?hl=ko&gl=KR&ceid=KR:ko"},
    {"name": "경제", "count": 2, "url": "https://news.google.com/rss/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx6TVdZU0FtdHZHZ0pMVWlnQVAB?hl=ko&gl=KR&ceid=KR:ko"},
    {"name": "스포츠", "count": 1, "url": "https://news.google.com/rss/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRFp1ZEdvU0FtdHZHZ0pMVWlnQVAB?hl=ko&gl=KR&ceid=KR:ko"},
]

def fetch_rss_news(url, limit):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        xml_data = response.read()
    root = ET.fromstring(xml_data)
    items = []
    for item in root.findall("./channel/item")[:limit]:
        title = item.find("title").text
        link = item.find("link").text
        items.append((title, link))
    return items

def build_briefing():
    lines = ["🌅 <b>오늘의 아침 뉴스 브리핑</b>\n"]
    for cat in NEWS_CATEGORIES:
        lines.append(f"<b>[{cat['name']}]</b>")
        news_list = fetch_rss_news(cat["url"], cat["count"])
        for idx, (title, link) in enumerate(news_list, 1):
            lines.append(f"{idx}. <a href='{link}'>{title}</a>")
        lines.append("")  # 카테고리 간 줄바꿈
    return "\n".join(lines)

def send_telegram(text):
    token = os.environ["TELEGRAM_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

if __name__ == "__main__":
    message = build_briefing()
    send_telegram(message)
