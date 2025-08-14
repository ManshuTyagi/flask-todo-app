# Flask Todo App (Docker Ready)

A simple Flask-based REST API for managing todo items.

## How to Run Locally

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   python app.py
   ```

The API will be available at `http://localhost:5000`.

## Why is it Docker Ready?

- The server listens on `0.0.0.0` so it works inside containers.
- All dependencies are listed in `requirements.txt`.
- No extra OS dependencies—easy to containerize!

## Endpoints

- `GET /todos` - List all todos
- `POST /todos` - Create a new todo (JSON: `{"title": "Task Title"}`)
- `PUT /todos/<id>` - Update a todo (JSON: `{"title": "...", "done": true/false}`)
- `DELETE /todos/<id>` - Delete a todo
