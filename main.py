import json
import os
import sys
import math
from dotenv import load_dotenv
from openai import OpenAI

from scrape import scrape_articles
from convert import save_articles
from delta import content_hash, classify
from contextlib import suppress
from openai import NotFoundError, OpenAI

LIMIT = None  

load_dotenv()
client = OpenAI(api_key=os.getenv("API_KEY"))

VS_ID = os.getenv("VECTOR_STORE_ID")
if not VS_ID:
    VS_ID = client.vector_stores.create(name="optibot-docs").id
    print("VECTOR_STORE_ID =", VS_ID)
    with open(".env", "a", encoding="utf-8") as f:
        f.write(f"\nVECTOR_STORE_ID={VS_ID}\n")

state = {}
if os.path.exists("state.json"):
    with open("state.json", encoding="utf-8") as f:
        state = json.load(f)

def save_state():
    with open("state.json", "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

paths = save_articles(scrape_articles()[:LIMIT])
count = {"added": 0, "updated": 0, "skipped": 0, "failed": 0}

for article_id, path in paths.items():
    try:
        with open(path, encoding="utf-8") as f:
            new_hash = content_hash(f.read())
        status = classify(article_id, new_hash, state)

        if status != "skipped":
            with open(path, "rb") as f:
                file = client.files.create(file=f, purpose="assistants")
            result = client.vector_stores.files.create_and_poll(
                vector_store_id=VS_ID, file_id=file.id
            )
            if result.status != "completed":
                raise RuntimeError(result.status)

            old = state.get(str(article_id))
            state[str(article_id)] = {"hash": new_hash, "file_id": file.id}
            save_state()

            if old:
                with suppress(NotFoundError):
                    client.vector_stores.files.delete(old["file_id"], vector_store_id=VS_ID)
                with suppress(NotFoundError):
                    client.files.delete(old["file_id"])

        count[status] += 1
        print(status, path)
    except Exception as e:
        print("LỖI:", path, e)
        count["failed"] += 1
chunks = 0
for path in paths.values():
    with open(path, encoding="utf-8") as f:
        tokens = len(f.read()) / 4
    chunks += 1 + max(0, math.ceil((tokens - 800) / 400))
print(f"files: {len(paths)}, chunks (estimate): {chunks}")
print(count)
sys.exit(1 if count["failed"] else 0)