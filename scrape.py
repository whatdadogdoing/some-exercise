import requests

def scrape_articles(base_url="https://support.optisigns.com/api/v2/help_center/en-us/articles.json?per_page=100"):
    all_articles = []
    url = base_url

    while url:
        print(f"Fetching: {url}")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        data = resp.json()

        print(f"count: {data['count']}, articles in this page: {len(data['articles'])}")
        all_articles.extend(data["articles"])
        url = data.get("next_page")

    print(f"\nTotal articles fetched: {len(all_articles)}")

    published = [a for a in all_articles if not a["draft"]]
    print(f"Non-draft articles: {len(published)}")

    print("\nFirst 5 titles:")
    for a in published[:5]:
        print(f"- {a['title']}")

    return published

if __name__ == "__main__":
    scrape_articles()