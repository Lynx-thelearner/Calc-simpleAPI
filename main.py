from fastapi import FastAPI;
from pydantic import BaseModel;

app = FastAPI();

#GET
@app.get("/")
def read_root():
    return {"Message": "Hello World"};

#PATH parameter?
@app.get("/hello/{name}")
def read_item(name: str):
    return {"Message": f"Hello {name}"};

#POST
class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
def create_item(item: Item):
    return {"received": item};
