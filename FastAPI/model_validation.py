from pydantic import BaseModel,Field
from typing import Optional

class Employees(BaseModel):
    id: int = Field(..., gt=0)  #id is required means not null and greater than 0
    name:str =Field(...,min_length=5,max_length=30)
    department:str =Field(...,min_length=3,max_length=30)
    salary:Optional[int]= Field(gt=10000,default=None)