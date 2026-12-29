from convert import slugify, to_markdown
from delta import content_hash, classify

def test_slugify_removes_punctuation():
    slug = slugify("Why didn't my screen update?")
    assert slug == "why-didn-t-my-screen-update"

def test_classify():
    state = {"1": {"hash": content_hash("a"), "file_id": "file-x"}}
    assert classify(2, content_hash("a"), state) == "added"
    assert classify(1, content_hash("b"), state) == "updated"
    assert classify(1, content_hash("a"), state) == "skipped"

def test_to_markdown_has_url():
    article = {"title": "T", "html_url": "https://example.com/a", "body": None}
    assert "Article URL: https://example.com/a" in to_markdown(article)