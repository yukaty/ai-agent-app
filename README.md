## Requirements

- Python 3.12+
- Poetry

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

## Project layout

- `src/ai_agent_app/app.py` - Streamlit UI entrypoint.
- `src/ai_agent_app/cli.py` - CLI entrypoint.
