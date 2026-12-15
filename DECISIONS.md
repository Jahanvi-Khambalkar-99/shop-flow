# Decisions

## 1. Why FastAPI

- **What I chose:**
 FastAPI for the ShopFlow backend.

- **Why:**
 It checks incoming data for me. With a Pydantic model, a wrong price or a missing field automatically gets a 422 error, so I didn't have to write the checks myself. It also builds the `/docs` page automatically from my code, which made testing easy. And it uses Python type hints, which I was already learning.

- **Other options I considered:**
 Flask, which I've used before, and Django.

- **Trade-off:**
 Flask is simpler and I already knew it, and Django has more built in. With FastAPI, I had to learn Pydantic and type hints first, but it gave me validation and documentation without extra work.

 ## 2. Why PostgreSQL (and SQLAlchemy)

- **What I chose:** PostgreSQL as the database, with SQLAlchemy to talk to it from Python.

- **Why:** Products need to survive a server restart, and a dict in memory doesn't. PostgreSQL is a reliable, widely used relational database, and I already use it in my work, so I can build on what I know. It's also what ShopFlow will need later for orders and users, where tables relate to each other. SQLAlchemy keeps the SQL out of my endpoints, builds queries safely with parameters, and manages sessions and connections for me.

- **Other options I considered:** SQLite, which is simpler because it needs no server, MySQL, and a document database like MongoDB.

- **Trade-off:** PostgreSQL needs a separate server and a password to set up, which is more work than SQLite, and SQLAlchemy adds a layer to learn. In return, I get a database that works the same way locally and in production, and my queries can't be broken by user input.


## 3. A separate test database, set up in `conftest.py`

- **What I chose:** a separate `shopflow_test` database for tests, with the setup in `test/conftest.py`.

- **Why:** tests create and delete data, so they must never touch the real database. Pytest loads `conftest.py` automatically before every test, so the safe setup applies to all tests without anyone having to import it.

- **Other options I considered:** a normal file like `testdb.py` that each test file imports, and testing against the real database.

- **Trade-off:** a second database to create and keep in sync, and a little more setup code. In return, a test can never wipe real data, and I can't forget the setup.