from pydantic import BaseModel

class Book(BaseModel):
    name:str
    author:str
    price:int
b=Book(name="python",author="reddy",price="hello")



c=b.model_dump()
print(c)
print(type(c))
print(" ")

d=b.model_dump_json()
print(d)
print(type(d))