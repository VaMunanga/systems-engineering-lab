# Systems Engineering Lab

> A long-term engineering laboratory documenting my journey toward mastering backend engineering, distributed systems, software architecture, and production-grade software development.

## Mission

To become a world-class backend engineer capable of designing, building, deploying, and scaling reliable software systems while documenting the journey through projects, notes, architecture diagrams, and engineering journals.

The rule of this lab: **practice first, then apply.** A concept is only marked practiced when there is code and a test or runnable exercise in this repo proving it. Notes alone do not count.

## Current state (honest snapshot, 26 December 2026)

### Practiced in code

- **HTTP / REST with FastAPI** — `learning/backend-engineering/fastapi-fundamentals/main.py`: menu, vendor and order endpoints, path/query parameters, filtering, Pydantic request/response models, field validation, and deliberate status codes (201 create, 404 not found, 409 conflict, 422 validation). Public vs admin vendor response models hide private fields.
- **API testing with pytest** — `test_main.py`: `TestClient` tests for listing/filtering vendors, 404s, hidden private fields, invalid order quantity, order creation/storage, and order acceptance, including fixtures (`clean_orders`, `pending_orders`, `expired_order`), idempotent double-accept, and expired-order rejection.
- **Order state transitions (first pass)** — acceptance logic in the endpoint (`PENDING_VENDOR_ACCEPTANCE` → `VENDOR_ACCEPTED`, with `accepted_at` timestamp); `state_machine.py` is an early, incomplete extraction of allowed transitions and is not yet wired in or correct.
- **Python fundamentals** — `learning/backend-engineering/week-01/`: JSON file processing, validation, and small unit-tested functions.
- **SQL basics (started)** — `learning/data-engineering/day1/`: `CREATE TABLE` practice (identity primary keys, `NOT NULL`, `UNIQUE`, `CHECK`, defaults, `TIMESTAMPTZ`) and `INSERT ... RETURNING` practice. Not yet verified end-to-end against a running PostgreSQL, and the insert file does not yet match the table definitions exactly — fixing that is part of the next practice block.
- **ORM/async engine exposure (stub only)** — `projects/music-market-place/application/db.py` creates an async SQLAlchemy/SQLModel engine and tables. This is a starting stub, not database practice yet: no sessions, queries, migrations, or tests.

Storage in the FastAPI practice app is still in-memory Python lists. There is no persistence yet.

### Studied / noted, not yet proven in code

These were ticked on the old roadmap, but this repo does not yet contain code that proves them, so they are not claimed as practiced:

- Networking fundamentals
- Webhooks
- Async programming and the event loop (beyond the `db.py` stub above)
- Threads vs processes
- JSON (used in exercises, not studied as a topic)

### Gaps — not started

- [ ] Database drivers (connecting from Python, parameterised queries)
- [ ] Connection pooling
- [ ] Transactions
- [ ] ACID
- [ ] Authentication
- [ ] Caching
- [ ] Deployment

The empty files under `learning/data-engineering/transactions/` are placeholders for the transactions work, not completed practice.

## Next practice path: databases first

Databases are the current focus. In order:

1. **Database driver** — connect Python to PostgreSQL with a real driver (psycopg), run parameterised queries, and do full CRUD on one table (vendors). First job: make `01-create_tables.sql` and `02-insert_data.sql` agree and run cleanly. No string-formatted SQL.
2. **SQLAlchemy + sessions** — one model, a session dependency in FastAPI, an Alembic migration, and pytest against a test database. This is issue #8.
3. **Connection pooling** — what a pool is, pool size vs concurrent requests, what happens when the pool is exhausted; measure it, don't just read about it.
4. **Transactions and ACID** — concurrent writes, unique constraints, idempotency keys, and a failing-test-first demo of double-recording. This is issue #10, and it is the same skill Tengai's capped slot booking needs (issue #1).
5. **Then:** state machines + audit history (#11), auth/config/secrets (#12), caching, deployment.

Each step lands as code + tests + a short note on what broke and what I learned, before the concept is applied in a real project (HotspotOS / Tengai).

## Repository structure

- `learning/backend-engineering/fastapi-fundamentals/` — FastAPI practice app, tests, dated learning notes
- `learning/backend-engineering/week-01/` — Python fundamentals exercises
- `learning/data-engineering/` — SQL and database practice
- `projects/music-market-place/` — early project stub (database setup only)
- `docs/` — backend fundamentals notes, architecture principles, Tengai Feb 2027 spec/tickets
- `journal/` — engineering journal entries and weekly reviews

## Running what's here

FastAPI practice app (in-memory storage, no database needed):

```bash
cd learning/backend-engineering/fastapi-fundamentals
pip install fastapi uvicorn pytest httpx
uvicorn main:app --reload
```

Then open `http://127.0.0.1:8000/docs`, or run the tests:

```bash
pytest test_main.py
```

Note: `requirements.txt` in that folder is currently a broken symlink, so dependencies are installed explicitly above until it is replaced with a real file.

SQL practice files in `learning/data-engineering/day1/` are meant to be run against a local PostgreSQL with `psql`; they are a work in progress (see Current state).

## Reading list

- The Pragmatic Programmer
- The Personal MBA
- The Mom Test

## License

MIT
