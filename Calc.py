from fastapi import FastAPI, Depends
from pydantic import BaseModel
from fastapi import HTTPException
import models, schemas, crud, database
from sqlalchemy.orm import Session

app = FastAPI()

# endpoint kalkulator
@app.post("/calc", response_model=schemas.CalculateResponse)
def calculate(data: schemas.CalculateRequest, db: Session = Depends(database.get_db)):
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

    # panggil sesuai definisi crud
    return crud.create_calculation(db, data, result)


@app.get("/history", response_model=list[schemas.CalculateResponse])
def get_history(db: Session = Depends(database.get_db)):
    return crud.get_history(db)

@app.delete("/history/{calc_id}", response_model=schemas.CalculateResponse)
def delete_calculation(calc_id: int, db: Session = Depends(database.get_db)):
    calc = crud.delete_calculation(db, calc_id)
    if not calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    return calc
    
    
