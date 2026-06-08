from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,field_validator,model_validator
import sqlite3


app=FastAPI()
def get_connection():
    return sqlite3.connect("books.db")

conn=get_connection()
cursor=conn.cursor()

cursor.execute("""
    create table if not exists books(
        id text primary key,
        name text,
        author text,
        price integer,
        discount integer
    )
""")

conn.commit()
conn.close()



class Book(BaseModel):
    id:str
    name:str
    author:str
    price:int
    discount:int

    @field_validator("id")
    def check_id(id):
        id1=id.strip()
        if len(id1)<1:
            raise ValueError("id shouldnt be empty")
        return id1

    @model_validator(mode="after")
    def check_discount(self):
        if self.price/2<self.discount:
            raise ValueError("discount cant be greater than price")
        return self


@app.post("/post_book")
def post_book(b:Book):   #b is nothing but book  which is Book pydantic parameter

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        select * from books
        where id=?
    """,
    (b.id,)
    )

    if cursor.fetchone():
        raise HTTPException(status_code=400,detail="book already exists")

    cursor.execute("""
        insert into books("id","name","author","price","discount")
        values(?,?,?,?,?)
    """,
    (b.id,b.name,b.author,b.price,b.discount)
    )
    

    conn.commit()
    conn.close()

    return {"message":"data sucessfully stored"}
    



@app.get("/get_allbooks")
def get_all():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        select * from books
    """) 

    data=cursor.fetchall()


    conn.close()

    return data


@app.get("/get_book_byid/{b_id}")
def get_byid(b_id:str):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        select * from books
        where id=?
    """,
    (b_id,)
    )
    if not cursor.fetchone():
        raise HTTPException(status_code=404,detail="book dosent exist")

    data=cursor.fetchone()

    conn.close()
    return data


@app.put("/update_details/{b_id}")
def update(b_id:str,b:Book):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        select * from books
        where id=?
    """,
    (b_id,)
    )
    if not cursor.fetchone():
        raise HTTPException(status_code=404,detail="book dosent exist")


    cursor.execute("""
        update books
        set name=?,author=?,price=?,discount=?
        where id=?
    """,
    (b.name,b.author,b.price,b.discount,b_id)
    )


    conn.commit()
    conn.close()

    return {"message":"details of the book got updated"}


@app.delete("/delete_book/{b_id}")
def delete_book(b_id:str):
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
        select * from books
        where id=?
    """,
    (b_id,)
    )
    if not cursor.fetchone():
        raise HTTPException(status_code=404,detail="book dosent exist")

    

    cursor.execute("""
        delete from books
        where id=?
    """,
    (b_id,)
    )

    conn.commit()
    conn.close()

    return {"message": "deletion is sucessful"}





