"""Optional FastAPI entry point: uvicorn backend.asgi:app --host 127.0.0.1"""
from fastapi import FastAPI
from starlette.middleware.wsgi import WSGIMiddleware

from .app import configured_app

app = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)
app.mount("/", WSGIMiddleware(configured_app()))

