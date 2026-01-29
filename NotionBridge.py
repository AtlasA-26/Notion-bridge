import requests
import feedparser

# --- CONFIGURATION ---
NOTION_TOKEN = "your_integration_token_here"
DATABASE_ID = "your_database_id_here"

headers = {
    "Authorization": "Bearer " + NOTION_TOKEN,
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28"
}

FEEDS = {
    "STAT News": "https://www.statnews.com/feed/",
    "Fierce Biotech": "https://www.fiercebiotech.com/rss",
    "Nature Biotech": "https://www.nature.com/nbt.rss"
}

def create_notion_page(source, headline, url):
    create_url = "https://api.notion.com/v1/pages"
    data = {
        "parent": {"database_id": DATABASE_ID},
        "properties": {
            "Headline": {"title": [{"text": {"content": headline}}]},
            "Source": {"select": {"name": source}},
            "Link": {"url": url},
            "Status": {"status": {"name": "New"}}
        }
    }
    response = requests.post(create_url, headers=headers, json=data)
    return response.status_code

# --- EXECUTION ---
for source, rss_url in FEEDS.items():
    print(f"Scraping {source}...")
    feed = feedparser.parse(rss_url)
    
    for entry in feed.entries[:3]: # Only the 3 newest per source
        status = create_notion_page(source, entry.title, entry.link)
        if status == 200:
            print(f"✅ Synced: {entry.title[:50]}...")
        else:
            print(f"❌ Failed: {status}")

print("\n--- INTEL FEED UPDATED IN NOTION ---")
