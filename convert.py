# convert.py
import re
import os
from scrape import scrape_articles
from markdownify import markdownify as md

def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s) 
    return s.strip("-")


def to_markdown(article):
    body = md(article["body"] or "", heading_style="ATX")
    return f"# {article['title']}\n\nArticle URL: {article['html_url']}\n\n{body}"

def save_articles(articles):
    os.makedirs("articles", exist_ok=True)
    used = set()
    paths = {}     
    for article in articles:
        slug = slugify(article["title"])
        if not slug or slug in used:
            slug = f"{slug}-{article['id']}".strip("-")
        used.add(slug)

        path = f"articles/{slug}.md"
        with open(path, "w", encoding="utf-8") as f:
            f.write(to_markdown(article))
        paths[article["id"]] = path         
    return paths                             

if __name__ == "__main__":
    save_articles(scrape_articles() )