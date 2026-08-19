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
## Running with Docker

Requires Docker Desktop only. Postgres and Ollama both run in containers.

    git clone https://github.com/sarmadnagori/chatbot-fastapi
    cd chatbot-fastapi
    cp .env.example .env
    docker compose up

First run downloads ~2.5 GB of images. Once the containers are up, pull the
model into the Ollama container:

    docker compose exec ollama ollama pull llama3.2

That's another 2 GB and only needs doing once — it persists in a named volume.

Then open http://localhost:8001/docs

Conversation history persists across restarts. `docker compose down -v` wipes
both the database and the model.

Note: Ollama in a container runs on CPU, so replies are slower than native.
For faster inference, remove the `ollama` service and set
`OLLAMA_HOST=http://host.docker.internal:11434` to use a local Ollama install.