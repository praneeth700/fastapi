from pydantic import BaseModel

class Book(BaseModel):
    name:str
    author:str
    publisher:str
    contents:list[str]
    price:int

book=Book(name="fastapi",author='chatgpt',publisher='openai',contents=['pydantic','field validator','model validator'],price=0)

#object will be created after sucessful validation of all the variables one by one 

print("value of variable book")
print(book)

print("type of book")
print(type(book))

book.price="hello"

print("changing data after initialisation")
print(book)

