from sqlalchemy.orm import Session
import models, schemas

def create_calculation(db: Session, data: schemas.CalculateRequest, result: float):
    calc = models.Calculation(
        x=data.x,
        y=data.y,
        operation=data.operation,
        result=result
    )
    db.add(calc)
    db.commit()
    db.refresh(calc)
    return calc

def get_history(db: Session):
    return db.query(models.Calculation).all()

def delete_calculation(db: Session, calc_id: int):
    calc = db.query(models.Calculation).filter(models.Calculation.id == calc_id).first()
    if calc:
        db.delete(calc)
        db.commit()
    return calc
