from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

# definisi body request (pakai Pydantic)
class CalcRequest(BaseModel):
    x: float
    y: float
    operation: str
    
class CalcResponse(BaseModel):
    x: float
    y: float
    operation: str
    result: float

# endpoint kalkulator
@app.post("/calc", response_model=CalcResponse)
def calculate(data: CalcRequest):
    operations = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        ":": lambda x, y: x / y if y != 0 else None
    }

    if data.operation not in operations:
        raise HTTPException(status_code=400, detail="Invalid operation")

    result = operations[data.operation](data.x, data.y)
    if result is None:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")

    return CalcResponse(
        x=data.x,
        y=data.y,
        operation=data.operation,
        result=result
        )