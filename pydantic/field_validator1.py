from pydantic import BaseModel , field_validator

class Book(BaseModel):
    name:str
    author:str
    publisher:str
    contents:list[str]
    price:int

    @field_validator('price')
    def checkprice(price):
        if price>200 and price<1000:
            return price
        else:
            raise ValueError("Price must be between 200 and 1000")

    @field_validator('name')
    def checkname(name:str):
      name1=name.strip()
      if len(name1)>0:
            return name1
      else:
            raise ValueError('enter valid name')



book=Book(name=" fastapi  ",author='chatgpt',publisher='openai',contents=['pydantic','field validator','model validator'],price=800)

print(book)

print(book.name)


"""
Incoming Data
      ↓
Type Validation
      ↓
Field Validator
      ↓
Object Creation
"""