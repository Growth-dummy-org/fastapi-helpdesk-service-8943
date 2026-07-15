from fastapi import FastAPI

from . import store
from .models import Helpdesk

# build variant 5
app = FastAPI(title="Helpdesk service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/helpdesks")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/helpdesks")
def create(item: Helpdesk):
    store.add(item.name)
    return item
