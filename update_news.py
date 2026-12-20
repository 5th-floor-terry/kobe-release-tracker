import json, os, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

# Google News RSS search endpoint. Headlines are informational; they do not
# automatically overwrite the curated release calendar.
QUERIES = [
    'Nike Kobe Protro release 2027',
    'Kobe sneaker release date Nike SNKRS',
    'Nike Kobe 10 Protro 2027'
]
items, seen = [], set()
for query in QUERIES:
    url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(query) + "&hl=en-US&gl=US&ceid=US:en"
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 KobeReleaseTracker/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            root = ET.fromstring(response.read())
        for item in root.findall(".//item"):
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            source = (item.findtext("source") or "Google News").strip()
            pub = (item.findtext("pubDate") or "").strip()
            if not title or not link or link in seen: continue
            seen.add(link)
            try: date = parsedate_to_datetime(pub).astimezone(timezone.utc).strftime("%b %d, %Y")
            except Exception: date = "Recent"
            items.append({"title":title,"link":link,"source":source,"date":date})
    except Exception as exc:
        print(f"Feed fetch failed for {query}: {exc}")
items.sort(key=lambda x:x["date"], reverse=True)
with open("data/news.json","w",encoding="utf-8") as f:
    json.dump({"updatedAt":datetime.now(timezone.utc).isoformat(),"items":items[:30]},f,indent=2,ensure_ascii=False)
print(f"Saved {min(len(items),30)} news headlines")
