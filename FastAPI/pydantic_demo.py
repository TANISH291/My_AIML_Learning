from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel): # pydantic class 
    id :float 
    name :str

app=FastAPI()

@app.get('/user',response_model=User)
def get_user():
    return User(id=121,name='Bruce')  #pydantic model constuctor 


