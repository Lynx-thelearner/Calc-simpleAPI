from pydantic import BaseModel

class CalculateRequest(BaseModel):
    x : float
    y : float
    operation : str  
    
class CalculateResponse(BaseModel):
    id: int
    x: float
    y: float
    operation: str
    result: float
    
    class Config:
        from_attributes = True