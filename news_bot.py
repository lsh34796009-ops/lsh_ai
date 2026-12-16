Python
import os
import urllib.request
import xml.etree.ElementTree as ET
import json

# 1. Google News 한국 주요 뉴스 RSS 주소
RSS_URL = "https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko"

def get_top_news(limit=5):
    req = urllib.request.Request(RSS_URL, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        xml_data = response.read()
    
    root = ET.fromstring(xml_data)
    items = root.findall('./channel/item')[:limit]
    
    news_list = []
    for idx, item in enumerate(items, 1):
        title = item.find('title').text
        link = item.find('link').text
        # 언론사 이름 분리 및 깔끔하게 정리
        news_list.append(f"{idx}. <a href='{link}'>{title}</a>")
        
    return "\n\n".join(news_list)

def send_telegram(message):
    token = os.environ["TELEGRAM_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }
    
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'}
    )
    urllib.request.urlopen(req)

if __name__ == "__main__":
    news_text = get_top_news(5)
    full_message = (
        "☀️ <b>좋은 아침입니다! 오늘의 주요 뉴스 5가지</b>\n\n"
        f"{news_text}\n\n"
        "오늘 하루도 힘차게 시작해 보세요!"
    )
    send_telegram(full_message)
