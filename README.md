# OptiBot Mini-Clone

Scrapes OptiSigns support articles, converts them to Markdown and syncs them to an OpenAI vector store.

## Setup

Copy `.env.sample` to `.env` and set `API_KEY`.

To start with a new vector store, leave `VECTOR_STORE_ID` empty and set the content of `state.json` to `{}`. Then copy the printed ID into `.env`.

Local:

```
pip install -r requirements.txt
python main.py
python ask.py
```

Docker:

```
docker build -t optibot .
docker run --env-file .env -v "$(pwd)/state.json:/app/state.json" optibot
```

On Windows CMD, replace `$(pwd)` with `%cd%`.

## Chunking

OpenAI's default "auto" strategy (currently 800 tokens, 400 overlap). Help articles are organized by headings, so this size usually keeps a set of steps together, and the overlap preserves context across boundaries.

## Change detection

Each article's Markdown is hashed with SHA-256 and compared with `state.json`: new IDs are uploaded, changed hashes replace the old file, unchanged ones are skipped.

## Daily job

GitHub Actions runs daily at 08:00 (GMT+7) and commits the updated `state.json`.

Logs: https://github.com/whatdadogdoing/some-exercise/actions/workflows/daily.yml

## Results

- Files uploaded: 403
- Chunks: ~1506 (estimate: 4 chars ≈ 1 token)

![Answer](screenshot.png)