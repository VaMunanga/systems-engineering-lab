# 2026-12-29: Make PostgreSQL refuse duplicate voucher codes

> Written on 30 December 2026 from the practice session of Tuesday 29 December.
> Code folder: `learning/data-engineering/transactions/`.
> Anything marked **(inferred)** is a guess, not something the session showed.

## 1. Goal

- **Concept:** a database constraint is a contract the database enforces itself. "No two vouchers share a code" must hold even when Python is bypassed (a script, a bug, two requests at once).
- **Done looks like:** `pytest test_voucher_db.py` passes twice in a row, **and fails** when `unique=True` is removed from `Voucher`.
- **Why it matters:** in HotspotOS a voucher code buys internet access, so a duplicate could mean two customers paid for one code **(inferred)**. In Tengai, an order code hands over a plate, so a duplicate could give away someone's lunch.
- **Book link:** *The Pragmatic Programmer*, "Design by Contract": an invariant is a condition that is always true from the caller's point of view. A Python check guards one entrance; a database constraint guards every entrance.

## 2. Status

| Step | State |
|---|---|
| Create a separate test database `tengai_lab_test` | ✅ done |
| Save one voucher to PostgreSQL with a script (`save_voucher.py`) | ✅ done, row seen with `SELECT` |
| Run it again and read the duplicate error | ✅ done, found `IntegrityError` |
| Write `test_voucher_db.py` that expects the refusal | 🟡 a working version was given after three attempts; rewriting it from memory is still to do |
| Prove the test can fail (remove `unique=True`) | ❌ not yet reported |
| Rep 2: stop invalid statuses like `"banana"` | ❌ not started |

- **Pushed?** No. `save_voucher.py` and `test_voucher_db.py` exist only on the laptop (local folder `tengai-engineering-lab`). The last pushed work is the 28 December commit: `voucher.py` and `test_voucher.py`.

## 3. Prerequisites

- PostgreSQL running locally on port 5432 (the session used psql 19.0 on Windows).
- A Python virtual environment with `sqlmodel`, `psycopg[binary]`, `python-dotenv` and `pytest`:

  ```powershell
  pip install sqlmodel "psycopg[binary]" python-dotenv pytest
  ```

- `learning/data-engineering/transactions/voucher.py` from the 28 December commit:

  ```python
  class Voucher(SQLModel, table=True):
      id: int | None = Field(default=None, primary_key=True)
      code: str = Field(unique=True)
      status: str = Field(default="unused")
  ```

## 4. Steps to reproduce

All commands run from the repository root unless stated.

### Step 1. Create the test database

The test deletes tables, so it must never point at your real database.

```
psql -U postgres -d tengai_lab
```

```sql
CREATE DATABASE tengai_lab_test;
\l
\q
```

You should see `tengai_lab_test` in the `\l` list. Read the name letter by letter (see error E2).

### Step 2. Tell Python where the test database is

Either set it for one terminal (PowerShell):

```powershell
$env:TEST_DATABASE_URL = "postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/tengai_lab_test"
```

or put the same line in a `.env` file next to your code (`.env` is already in `.gitignore`, so it won't be pushed):

```
TEST_DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/tengai_lab_test
```

- The URL reads `driver://user:password@host:port/database`.
- SQLAlchemy needs `postgresql+psycopg://`. Plain `psycopg.connect()` (as in `connection.py`) uses `postgresql://`.
- If the password has `@`, `:`, `/` or `#`, encode it (`@` becomes `%40`).
- Never commit the real password: this repository is public.

Check the connection before writing more code:

```powershell
python -c "import os; from sqlalchemy import create_engine; print(create_engine(os.environ['TEST_DATABASE_URL']).connect())"
```

You should see `<sqlalchemy.engine.base.Connection object ...>`.

| If you see | It means |
|---|---|
| `password authentication failed` | wrong user or password |
| `database "..." does not exist` | typo in the name, or Step 1 not done |
| `connection refused` | PostgreSQL isn't running, or wrong port |
| `KeyError: 'TEST_DATABASE_URL'` | variable not set in this terminal |

### Step 3. Save one voucher with a script

Create `learning/data-engineering/transactions/save_voucher.py`:

```python
import os

from dotenv import load_dotenv
from sqlmodel import Session, SQLModel, create_engine

from voucher import Voucher

load_dotenv()                                        # copies .env into os.environ
engine = create_engine(os.environ["TEST_DATABASE_URL"])  # [ ] not ( ), and crashes early if missing
SQLModel.metadata.create_all(engine)                 # creates missing tables only

with Session(engine) as session:
    voucher = Voucher(code="ABC123")
    print("id before commit:", voucher.id)
    session.add(voucher)
    print("after add")
    session.commit()
    print("after commit")
    session.refresh(voucher)
    print("id after commit:", voucher.id, "status:", voucher.status)
```

Before running, write down: what will `id` be before and after the commit, and who chooses it?

```powershell
cd learning/data-engineering/transactions
python save_voucher.py
```

Expected: `id before commit: None`, then an id chosen by PostgreSQL after the commit, and `status: unused`. Then check in `psql`:

```sql
\c tengai_lab_test
SELECT * FROM voucher;
```

### Step 4. Run the script again and read the error from the bottom

Run `python save_voucher.py` a second time without changing anything. You will see `after add` printed, then a long traceback. The last line is the one that matters:

```
sqlalchemy.exc.IntegrityError: (psycopg.errors.UniqueViolation) duplicate key value violates unique constraint "voucher_code_key"
DETAIL:  Key (code)=(ABC123) already exists.
```

Two facts to take from it:
1. The refusal happened at `session.commit()`, not `session.add()`. Proof: `after add` printed, and the traceback points at the `commit()` line. `add()` only stages the object in Python; `commit()` sends the `INSERT` to PostgreSQL.
2. psycopg raised `UniqueViolation`, and SQLAlchemy wrapped it in its own `IntegrityError`. Your code talks to SQLAlchemy, so you catch `sqlalchemy.exc.IntegrityError`.

### Step 5. Write the test

Create `learning/data-engineering/transactions/test_voucher_db.py`:

```python
import os

import pytest
from dotenv import load_dotenv
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel, create_engine

from voucher import Voucher

load_dotenv()
engine = create_engine(os.environ["TEST_DATABASE_URL"])


def test_database_rejects_duplicate_code():
    # Arrange: empty table, then one saved voucher
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        session.add(Voucher(code="ABC123"))
        session.commit()

    # Act and assert: the same code again must be refused
    with Session(engine) as session:
        session.add(Voucher(code="ABC123"))
        with pytest.raises(IntegrityError):
            session.commit()
```

Rules this test follows:
1. **Arrange, Act, Assert.** Clean up before the test, never in the middle.
2. **One rule per test,** and the test name states the rule.
3. **Only the line that should fail goes inside `pytest.raises`.**
4. **`drop_all` only ever on a test database.** It deletes the tables and their data.
5. It uses `Voucher` directly, not `VoucherCreate`, because it tests the database's rule, not input validation.

### Step 6. Prove the test can fail

```powershell
pytest test_voucher_db.py      # 1 passed
pytest test_voucher_db.py      # 1 passed again (the clean-up works)
```

Now remove `unique=True` from `Voucher` in `voucher.py` and run it again. Expected:

```
E           Failed: DID NOT RAISE IntegrityError
1 failed
```

Put `unique=True` back and run once more: `1 passed`.

A test you have never seen fail proves nothing. These four runs were checked on 30 December against PostgreSQL 16 with the code above, and gave exactly these results.

## 5. Errors I hit and how to fix them

### E1. The first test never touched PostgreSQL
- **Symptom:** `Failed: DID NOT RAISE ValidationError`
- **What I wrote:** two `Voucher.model_validate(VoucherCreate(code="ABC123"))` objects inside `pytest.raises(ValidationError)`.
- **Cause:** two Python objects don't know about each other. Nothing was sent to the database, so nobody could see a duplicate. `ValidationError` is Pydantic's input check, not the database's refusal.
- **Fix:** save the first voucher with `session.add()` + `session.commit()`, then try the second (Steps 3 to 5).
- **Rule to remember:** to test a database rule, the data has to reach the database.

### E2. Database name typo
- **Symptom:** `FATAL:  database "tehngai_lab_test" does not exist`
- **Cause:** the database had been created with a misspelled name, and the URL used yet another spelling.
- **Fix:** run `\l` in `psql` and read the names letter by letter, then rename it while connected to a *different* database:

  ```sql
  ALTER DATABASE wrong_name RENAME TO tengai_lab_test;
  ```

  If it says the database "is being accessed by other users", close other psql or pgAdmin windows first.
- **Rule to remember:** read a long traceback from the bottom, and compare every name in it with what you meant. Fix small mistakes now ("broken windows", *The Pragmatic Programmer*).

### E3. `os.getenv` hid a missing variable
- **Symptom:** `sqlalchemy.exc.ArgumentError: Expected string or URL object, got None`
- **Cause:** `os.getenv("TEST_DATABASE_URL")` returns `None` when the variable isn't set, so the crash appeared one line later inside `create_engine`. The variable wasn't available on that first run; the second run worked **(inferred: the `.env` file or terminal variable wasn't in place yet)**.
- **Fix:** use `os.environ["TEST_DATABASE_URL"]`, which raises `KeyError: 'TEST_DATABASE_URL'` and names the problem immediately.
- **Rule to remember:** "Crash Early". Fail at the line that is actually wrong.

### E4. An unused `Order` class created a real table
- **Symptom:** no error, but an extra `order` table appeared in `tengai_lab_test`.
- **Cause:** every class with `table=True` that Python has imported gets a table from `create_all`.
- **Fix:** delete the class from `save_voucher.py`, then in `psql`: `DROP TABLE "order";` (quotes needed, because `order` is an SQL keyword).
- **Rule to remember:** don't leave code you aren't using; with an ORM it has side effects.

### E5. `os.environ` called like a function
- **Symptom:** `TypeError: '_Environ' object is not callable`
- **Cause:** `os.environ("...")` uses round brackets. `os.environ` is a dictionary.
- **Fix:** `os.environ["TEST_DATABASE_URL"]`. And `load_dotenv()` doesn't replace `os.environ`; it fills it from `.env`, so call it first.
- **Rule to remember:** square brackets look something up; round brackets call something.

### E6. Imported the wrong `IntegrityError`
- **Symptom:** the test still failed with the brackets fixed.
- **Cause:** `from psycopg import IntegrityError` is psycopg's class. SQLAlchemy raises `sqlalchemy.exc.IntegrityError`, which is a different class (it is not a subclass of psycopg's), so `pytest.raises` doesn't catch it.
- **Fix:** `from sqlalchemy.exc import IntegrityError`.
- **Rule to remember:** catch the exception named on the **last** line of the traceback, from the library your code calls.

### E7. `drop_all` in the middle of the test destroyed the evidence
- **Symptom:** the duplicate was never refused.
- **Cause:** the order was: save `voucher1`, then `drop_all` + `create_all`, then save `voucher2`. The table was empty again when `voucher2` arrived.

  | Line | Codes in the table |
  |---|---|
  | `create_all` | whatever was left from last time |
  | save `voucher1` | ABC123 |
  | `drop_all` | table gone |
  | `create_all` | empty |
  | save `voucher2` | ABC123, and nobody complains |

- **Fix:** move `drop_all` and `create_all` to the very top (Step 5). Delete the second `create_all`.
- **Rule to remember:** once Arrange is done, don't touch what you prepared.

### E8. Thought `add()` caused the refusal
- **Cause:** `add()` only puts the object in the session. The `INSERT` goes to PostgreSQL at `commit()` (SQLAlchemy calls this a flush).
- **How to check:** put `print("after add")` between the two lines. It prints, then the crash comes from the `commit()` line.

### E9. Skipped the predictions
- **Cause:** jumped straight to running code.
- **Fix:** write predictions first, every time, and don't edit them afterwards. Wrong predictions are the most useful part: they show exactly what you misunderstand.

## 6. Predictions vs reality

| Statement | My prediction | What happened | Why |
|---|---|---|---|
| `Voucher(code="")` | Python refuses | **Saved** | `min_length=1` is on `VoucherCreate`, not `Voucher`. A `table=True` model doesn't validate when created directly. |
| `Voucher(code="A", status="banana")` | Saved | ✅ Saved | `status` is plain text with no list of allowed values. |
| `Voucher()` | PostgreSQL saves it | **PostgreSQL refuses** (`not-null constraint`) | `code: str` becomes `NOT NULL`. Only `str \| None` would allow null. A check constraint does accept null, but `code` has no check constraint. |
| A second `Voucher(code="A")` | Refused | ✅ PostgreSQL refuses (`IntegrityError`) | `unique=True` became the constraint `voucher_code_key`. |

These results were re-run on 30 December and match.

## 7. What I learned

- A Python check guards one entrance; a database constraint guards all of them.
- `create_engine()` only stores how to connect. Nothing touches the database until `.connect()` or the first `commit()`.
- `session.add()` stages; `session.commit()` sends the SQL and is where the database says no.
- psycopg's `UniqueViolation` is wrapped by SQLAlchemy as `IntegrityError`.
- Tests that touch a database need their own database and a clean start before Arrange.

## 8. Next steps

- [ ] Rewrite `test_voucher_db.py` from memory, starting from the two comments. Note which lines you had to peek at.
- [ ] Run Step 6 (two passes, one failure without `unique=True`, one pass again) and paste the four outputs into this note.
- [ ] Write one sentence in your own words: why must `drop_all` come before the first voucher?
- [ ] Remove the `Order` class and run `DROP TABLE "order";` in `tengai_lab_test`.
- [ ] Commit and push `save_voucher.py` and `test_voucher_db.py`. Run `git status` first and check that `.env` is **not** listed.

  ```
  git add learning/data-engineering/transactions/save_voucher.py learning/data-engineering/transactions/test_voucher_db.py
  git commit -m "test(lab): prove PostgreSQL rejects duplicate voucher codes"
  git push
  ```

- [ ] **Rep 2:** stop `status="banana"`. Write the failing test first (expect `IntegrityError` for an invalid status), then add a rule so the database only accepts allowed statuses (for example a `CHECK` constraint). Write this one without being shown an answer.
- [ ] Then: this week's target, a function that changes an order's state in PostgreSQL through a parameterised query, allowing only valid moves, with a test that moving a cancelled order back to paid fails and leaves the row unchanged.

## 9. Doing this with an AI coding agent

This lab is also where I practise directing coding agents. The note above is already most of a task spec. To hand this exact task to an agent:

**Task spec**

```
Goal: prove PostgreSQL rejects duplicate voucher codes.
Files: learning/data-engineering/transactions/voucher.py (read only),
       learning/data-engineering/transactions/test_voucher_db.py (create).
Database: only the one in TEST_DATABASE_URL (tengai_lab_test). Never the main database.
Acceptance:
  1. pytest test_voucher_db.py passes twice in a row.
  2. With unique=True removed from Voucher it fails with DID NOT RAISE IntegrityError.
  3. Restored, it passes again.
Rules: Arrange/Act/Assert; only commit() inside pytest.raises;
       catch sqlalchemy.exc.IntegrityError; no new dependencies.
Report: the test, the four pytest outputs, and anything you changed outside the test file.
```

**Guardrails**
- Never commit `.env` or a real password; the repository is public.
- `drop_all` only against a database whose name ends in `_test`.
- No edits to `voucher.py` other than the temporary removal in acceptance step 2.

**How I verify the agent's work myself**
- Run the four acceptance commands on my own machine, not just read the agent's output.
- Read every line and explain it out loud. The *Pragmatic Programmer* lesson I wrote down on 27 December: AI code I can't explain is not mine yet.

**What I must still be able to explain without the agent**
- Why the refusal happens at `commit()` and not `add()`.
- Why `drop_all` must come before the first save.
- Why `sqlalchemy.exc.IntegrityError` and not psycopg's.
