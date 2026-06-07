from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel,field_validator,model_validator
import json

app=FastAPI()


def data_extract():
    with open('data.json','r') as f:
        data=json.load(f)
        return data
    
def load_data(data):
    with open('data.json','w') as f:
        json.dump(data,f)
    

class Book(BaseModel):
    id:str
    name:str
    author:str
    price:int
    discount:int

    @field_validator('name')
    def checkname(n):
        n1=n.strip()
        if len(n1)<1:
            raise ValueError("name of the book shouldnt be empty")
        return n1
    @model_validator(mode='after')
    def checkdiscount(self):
        if self.discount>(self.price/2):
            raise ValueError("sicount cant be greater than 50%")
        return self

@app.get("/")
def home_page():
    return {"message":"you are at the home page of library "}


#create 

@app.post('/post_data')
def send_data(book:Book):
    data=data_extract()
    if book.id in data:
        raise HTTPException(status_code=400,detail="this book already exists")
    file=book.model_dump()
    del file["id"]
    data[book.id]=file

    load_data(data)

    return {
        "message":"the data is sucessfully stored"
    }

#read

@app.get("/get_book/{book_id}")
def get_book(book_id):
    data = data_extract()
    if book_id not in data.keys():
        raise HTTPException(status_code=404,detail="this book is not in list")
    return data[book_id]

#update

@app.put("/update_details/{book_id}")
def update_details(book_id:str,b:Book):
    data=data_extract()
    if book_id not in data:
        raise HTTPException(status_code=404,detail="this book is not in the list")
    new_data=b.model_dump()
    del new_data["id"]
    data[book_id]=new_data
    load_data(data)
    return{"message":"book sucessfully updated"}




#delete


@app.delete("/delete_book/{book_id}")
def delete_book(book_id):
    data=data_extract()
    if book_id not in data:
        raise HTTPException(status_code=404,detail="no book found with this id")
    del data[book_id]
    load_data(data)

    return {"message":"book sucessfully deleated"}

#query params

@app.get("/filter_books_author")
def get_book_by_author(author:str,max_price:int):
    data=data_extract()
    d={}
    for i in data:
        if data[i]["author"]==author and data[i]["price"]<max_price:
            d[i]=data[i]
    if len(d)==0:
        raise HTTPException(status_code=404,detail="no author with that anme exists")
    return d


    








