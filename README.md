# WhatsApp Learning Clone

A learning implementation of a small WhatsApp-like chat system using FastAPI, Beanie, MongoDB, and WebSockets.

## Current scope

- Development-only username sessions
- MongoDB-backed user, conversation, and message models
- Initial session endpoint

Authentication, encryption, realtime messaging, delivery receipts, read receipts, typing events, and reactions will be added incrementally.

## Local setup

1. Copy `.env.example` to `.env` and set the MongoDB connection values.
2. Install dependencies with `uv sync`.
3. Start the API:

   ```text
   uv run uvicorn main:app --reload
   ```

4. Open the API documentation at `http://127.0.0.1:8000/docs`.

## Session endpoint

```text
POST /sessions
Content-Type: application/json

{"username": "Alice"}
```

This endpoint is an identity selector for local learning. It is not authentication.
