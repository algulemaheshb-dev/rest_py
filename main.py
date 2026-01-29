from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Fast Memory API")

# Initial Data (In-Memory DB)
db = {
    1: {"id": 1, "item": "Server Rack", "status": "active"},
    2: {"id": 2, "item": "Switch", "status": "pending"}
}

class Item(BaseModel):
    id: int
    item: str
    status: str

@app.get("/items", response_model=List[Item])
async def get_items():
    return list(db.values())

@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    return db[item_id]

@app.post("/items", response_model=Item)
async def create_item(item: Item):
    if item.id in db:
        raise HTTPException(status_code=400, detail="ID already exists")
    db[item.id] = item.dict()
    return item