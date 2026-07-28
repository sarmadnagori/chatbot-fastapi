# chat-ai

A minimal FastAPI chatbot backend that uses a local [Ollama](https://ollama.com) model (`llama3.2`) for inference and PostgreSQL to persist conversation history per `conversation_id`.

## Requirements

- Python >= 3.14
- PostgreSQL (running and reachable)
- [Ollama](https://ollama.com) running locally with the `llama3.2` model pulled:
  ```bash
  ollama pull llama3.2
  ```

## Setup

1. Install dependencies (using [uv](https://github.com/astral-sh/uv)):
   ```bash
   uv sync
   ```

2. Create a `.env` file in the project root with your database connection details:
   ```
   DB_NAME=your_db_name
   DB_USER=your_db_user
   DB_HOST=your_db_host
   ```

3. Run the server:
   ```bash
   uv run fastapi dev main.py
   ```

On startup, the app connects to Postgres and creates a `messages` table if it doesn't already exist.

## API

### `POST /Chatbot`

Send a message and get a model-generated reply. Conversation history is loaded from and saved to the database, keyed by `conversation_id`.

**Request body:**
```json
{
  "text": "Hello!",
  "conversation_id": "some-unique-id"
}
```

**Response:**
```json
{
  "reply": "Hi there! How can I help you today?"
}
```
