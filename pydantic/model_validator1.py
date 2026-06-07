#here the object with just the fields we wanna work will be passed and then validated 
from pydantic import BaseModel , field_validator , model_validator

class Book(BaseModel):
    name:str
    author:str
    contents:list[str]
    price:int
    discount:int

    @model_validator(mode="after")
    def check(self):
        if self.price>self.discount:
            return self
        else:
            raise ValueError("price cant be lesser than discount")
   
book=Book(name=" fastapi  ",author='chatgpt',contents=['pydantic','field validator','model validator'],price=800,discount=2000)

print(book)

print(book.name)



"""
800 is int?         ✅
200 is int?         ✅
Create Book object (self) ✅
Run model validator ✅


(or)

Incoming Data
      ↓
Type Validation
      ↓
Field Validators
      ↓
Temporary Model Creation
      ↓
Model Validators
      ↓
Final Object Creation
"""