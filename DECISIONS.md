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