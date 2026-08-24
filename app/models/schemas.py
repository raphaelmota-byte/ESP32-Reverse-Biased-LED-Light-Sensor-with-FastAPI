from pydantic import BaseModel

class LuminosityResult(BaseModel):
    current_value : int 
    threshold : int
    is_dark: bool
    
class LuminosityInput(BaseModel):
    raw_value: int
    threshold: int = 1200  