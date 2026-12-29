import glob
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

store_id = os.getenv("VECTOR_STORE_ID")
if not store_id:
    store_id = client.vector_stores.create(name="optibot-docs").id
    with open(".env", "a", encoding="utf-8") as f:
        f.write(f"\nVECTOR_STORE_ID={store_id}\n")
print("Vector store id:", store_id)

for path in glob.glob("articles/*.md") :
    with open(path, "rb") as f:
        file = client.files.create(file=f, purpose="assistants")

    result = client.vector_stores.files.create_and_poll(
        vector_store_id=store_id,
        file_id=file.id,
    )
    print(path, file.id, result.status)