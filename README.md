# LangChain Demo App

A minimal learning project to explore LangChain.

## Tech Stack

- Python 3.13
- LangChain
- Streamlit
- OpenAI API
- FAISS vector store
- Poetry

## Architecture

CLI uses same RAG agent as the Streamlit app. Share backend processing.

```bash
cli.py ─┐
        ├──→ agents.py → tools.py (RAG) → vectorstore.py
app.py ─┘
```

## Setup

```bash
poetry install
cp .env.example .env
```

Add your API key to `.env`:

```
OPENAI_API_KEY=your_key_here
```

## Run the Streamlit app

```bash
make run
```

## Run the CLI

```bash
poetry run ai-chat
```

## Sample Questions

Ask a coffee question like "Can you explain the difference between a latte and a cappuccino?"
