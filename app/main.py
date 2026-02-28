from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db

app = FastAPI(title="test-backend-fastapi")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup():
    init_db()


@app.get("/")
def root():
    return {"service": "test-backend-fastapi", "status": "running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/items")
def get_items():
    return [{"id": 1, "name": "Test Item"}]
