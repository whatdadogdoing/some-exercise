import hashlib

def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def classify(article_id, new_hash, state) -> str:
    old = state.get(str(article_id))
    if old is None:
        return "added"
    if old["hash"] != new_hash:
        return "updated"
    return "skipped"

if __name__ == "__main__":
    state = {"123": {"hash": content_hash("hello"), "file_id": "file-abc"}}

    print(classify(999, content_hash("hello"), state))   # added
    print(classify(123, content_hash("hello!"), state))  # updated
    print(classify(123, content_hash("hello"), state))   # skipped