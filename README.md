<<<<<<< HEAD
# PairProg – Real-Time Collaborative Coding Backend

## Overview

PairProg is a backend service that powers real-time collaborative programming. It provides secure room creation, live code editing via WebSocket, a mock autocomplete endpoint, and persists code states using PostgreSQL. The system is modular, designed for scalability and quick integration with modern frontends.

---

## Features
- FastAPI async backend
- PostgreSQL async integration via SQLAlchemy/databases
- CRUD Rooms API (`POST /rooms`)
- Mock autocomplete API (`POST /autocomplete`)
- Real-time WebSocket echo endpoint (`/ws/{roomId}`)
- Modular folder structure for maintainability

---

## Project Structure

```
backend/
├── app/
│   ├── main.py
│   ├── core/
│   │   └── connection_manager.py
│   ├── routers/
│   │   ├── rooms.py
│   │   ├── autocomplete.py
│   │   └── websocket.py
│   ├── services/
│   │   └── room_service.py
│   ├── models/
│   │   ├── database.py
│   │   └── room.py
│   └── schemas/
│       ├── room_schema.py
│       └── autocomplete_schema.py
├── requirements.txt
├── .env.example
├── README.md
```

---

## Prerequisites

- Python 3.10+
- PostgreSQL running locally or remotely

---

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repo_url>
   cd backend
   ```
2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   # On Linux/macOS
   source .venv/bin/activate
   # On Windows
   .venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables:**
   - Copy `.env.example` to `.env` and edit as needed:
     ```env
     POSTGRES_USER=pairprog_user
     POSTGRES_PASSWORD=pairprog_pass
     POSTGRES_DB=pairprog
     POSTGRES_HOST=localhost
     POSTGRES_PORT=5432
     ```
5. **Database migration (optional):**
   - If using Alembic or migrations, run:
     ```bash
     alembic upgrade head
     ```
6. **Start the FastAPI server:**
   ```bash
   uvicorn app.main:app --reload
   ```

---

## API Endpoints

- **POST /rooms**
    - Create a new room
    - Request: `{ "name": "RoomName", "language": "python" }`
    - Response: Full room info with UUID, timestamps
    - Example cURL:
      ```bash
      curl -X POST http://localhost:8000/rooms/ \
           -H "Content-Type: application/json" \
           -d '{"name": "RoomName", "language": "python"}'
      ```

- **POST /autocomplete**
    - Mock completion endpoint for code
    - Request: `{ "language": "python", "code": "print(" }`
    - Response (Python): `{ "completion": "print('Hello World')" }`
    - Example cURL:
      ```bash
      curl -X POST http://localhost:8000/autocomplete \
           -H "Content-Type: application/json" \
           -d '{"language": "python", "code": "print("}'
      ```

- **WebSocket /ws/{roomId}**
    - Real-time echo; send a message and receive it back
    - Route: `ws://localhost:8000/ws/<roomId>`

---

## Testing

- **Swagger UI:**
  - Visit `http://localhost:8000/docs` for interactive API testing.

- **WebSocket:**
  - Use [wscat](https://github.com/websockets/wscat):
    ```bash
    wscat -c ws://localhost:8000/ws/<roomId>
    ```
  - Or use browser/dev tools to test.

---

## Example .env

```
POSTGRES_USER=pairprog_user
POSTGRES_PASSWORD=pairprog_pass
POSTGRES_DB=pairprog
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

---

## Roadmap & Contribution

- Support true collaborative code editing (CRDT/OT)
- User authentication (JWT/session tokens)
- Presence, cursor sharing, multi-cursor support
- End-to-end tests and CI integration
- Docker and deployment configurations

*Contributions are welcome! Please open issues or submit pull requests for new features, bugfixes, or suggestions.*

---

## Common Issues / FAQ

**Q: WebSocket messages aren't received by other clients?**
A: For full collaboration, ensure you are using the latest WebSocket implementation, which broadcasts messages to all connections in the room—not just echo.

**Q: Database connection problems at startup?**
A: Double-check `.env` credentials and that PostgreSQL is running. Try connecting manually (e.g. `psql`) to ensure access.

**Q: Alembic migration errors?**
A: Ensure the Alembic `env.py` is using the correct path and DB URL for your environment. Try deleting and regenerating the migration folder if schema mismatches persist.

**Q: How do I debug FastAPI errors?**
A: Run the server with `--reload` to see live errors in your terminal. Use `/docs` or `/redoc` for Live API exploration.

**Q: Can I run the backend with Docker?**
A: Yes. Add a `docker-compose.yml` as shown in advanced setup. Make sure all volumes, ports, and `.env` values are mapped correctly.
=======
# fastapi-websocket-project
>>>>>>> f4c9a0706aaf39305205065e203505f82594a621
