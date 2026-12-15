# ShopFlow

A backend API for managing products in an online shop, built with **FastAPI** and **PostgreSQL**.

> Work in progress. I'm building it step by step to learn backend development.

## What it can do
- Create, list, get, update and delete products (a RESTful CRUD API)
- Validate incoming data with **Pydantic**, so bad data gets a `422` automatically
- Store products in **PostgreSQL** using **SQLAlchemy**, so they survive a server restart
- Filter products by price and page through the results
- Interactive API docs at `/docs`, generated automatically by FastAPI

## Endpoints
| Method | Address | What it does |
|---|---|---|
| GET | `/health` | Checks the app is running |
| POST | `/products` | Creates a product |
| GET | `/products` | Lists products. Options: `max_price`, `skip`, `limit` |
| GET | `/products/{product_id}` | Gets one product (404 if it doesn't exist) |
| PUT | `/products/{product_id}` | Replaces a product (404 if it doesn't exist) |
| DELETE | `/products/{product_id}` | Deletes a product (404 if it doesn't exist) |

## Project structure
```
app/
  main.py            creates the app and connects the routers
  database.py        database connection and sessions
  models.py          database table (SQLAlchemy)
  schemas.py         request and response models (Pydantic)
  routers/
    products.py      the product endpoints
test/
  test_main.py       automated tests
```

## Requirements
- Python 3.10 or newer
- PostgreSQL

## Setup
1. **Clone the repo** and open the folder.

2. **Create and activate a virtual environment** (Windows):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install "fastapi[standard]" sqlalchemy "psycopg[binary]" python-dotenv pytest httpx
   ```

4. **Create the database.** In PostgreSQL (for example with pgAdmin), create a database called `shopflow`.

5. **Add your settings.** Copy `.env.example` to a new file called `.env`, and put your own PostgreSQL password in it:
   ```
   DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/shopflow
   ```
   The `.env` file is ignored by Git, so your password stays on your computer.

6. **Create the table** (only needed once):
   ```bash
   python -c "from app.models import ProductDB; from app.database import Base, engine; Base.metadata.create_all(engine)"
   ```

## Run
```bash
fastapi dev app/main.py
```
Then open <http://127.0.0.1:8000/docs> to try the endpoints.


## Tests
Run the automated tests with:
```bash
pytest
```
The tests cover every endpoint, including the error cases (422 and 404). Each test creates its own data and cleans up afterwards.


## What I learned
- How a REST API is designed: resources, HTTP methods and status codes
- Validating data with Pydantic
- Connecting FastAPI to PostgreSQL with SQLAlchemy sessions and dependencies
- Keeping secrets out of Git with `.env`
- Writing automated tests with Pytest

## API docs
![Shopflow API Docs](screenshots/docs.png)

## Demo
- A short recording shoving that products survive a server restart 
- A product is created, the server is restarted,and the product is still there because the data lives in Postgre SQL
[Watch the demo](screenshots/demo_1.mp4)

## How the tests work

The tests don't use my real database. They use a separate **test database** (`shopflow_test`), so they can create and delete data without touching real data.

This is set up in `test/conftest.py`, a special file that pytest loads automatically before any test runs. It does two things:

1. **Creates the tables** in the test database before each test, and drops them afterwards, so every test starts clean.
2. **Swaps the database dependency.** The app normally gets its database session from `get_db`. In tests, `app.dependency_overrides` replaces `get_db` with a version that uses the test database. The endpoints' code doesn't change at all.

The test database address is set in `.env` as `TEST_DATABASE_URL`. 

``` bash 
- See `DECISIONS.md` for why the setup lives in `conftest.py`. ```

## Planned next
- Users and login, orders, Docker, deployment to AWS, and an AI shopping assistant.
