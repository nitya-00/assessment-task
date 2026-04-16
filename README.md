# FastAPI API Key and Rate Limiting Service

This project is a simple FastAPI application that:

- generates API keys
- protects a private route using an API key
- applies rate limiting with a sliding window approach

It is designed as a clean starter project for assignment submission and can be extended later with a real database or Redis.

## Project Structure

```text
app/
├── __init__.py
├── main.py
├── database.py
├── models.py
├── rate_limiter.py
├── middleware.py
└── routes/
    ├── __init__.py
    ├── auth.py
    └── protected.py
```

## Features

- API key generation
- Protected endpoint using `x-api-key`
- In-memory API key storage
- Sliding window rate limiting
- Middleware-based request validation

## Requirements

- Python 3.10 or higher
- `fastapi`
- `uvicorn`

## Install

Use `python3 -m pip` if `pip` is not available in your terminal.

```bash
python3 -m pip install fastapi uvicorn
```

## Run the App

From the project root folder:

```bash
python3 -m uvicorn app.main:app --reload
```

If port `8000` is already in use:

```bash
python3 -m uvicorn app.main:app --reload --port 8001
```

## Local URLs

- Swagger Docs: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

If you run on port `8001`, replace `8000` with `8001`.

## API Endpoints

### 1. Generate API Key

`POST /auth/generate`

Example response:

```json
{
  "api_key": "your-generated-api-key"
}
```

### 2. Access Protected Route

`GET /protected`

Header:

```text
x-api-key: your-generated-api-key
```

Example response:

```json
{
  "message": "You have access to protected data!"
}
```

## How the Rate Limiter Works

The app uses a sliding window rate limiter:

- limit: `10` requests
- window: `60` seconds

Each API key stores recent request timestamps in memory. Old timestamps are removed when they fall outside the time window.

## Example Test Flow

1. Start the server.
2. Open `http://127.0.0.1:8000/docs`.
3. Run `POST /auth/generate`.
4. Copy the returned API key.
5. Run `GET /protected`.
6. Add the `x-api-key` header with your key.

## Notes

- Data is stored in memory, so it resets when the server restarts.
- This version is good for learning and assignment submission.
- For production use, Redis or a database should be used instead of in-memory storage.

## Future Improvements

- Redis-based rate limiting
- Persistent database storage
- Logging and monitoring
- JWT authentication support
