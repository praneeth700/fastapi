from fastapi import FastAPI ,Path , Query 
import json
app=FastAPI()

def read():
    with open('details.json','r') as file:
        data=json.load(file)
        return data

@app.get("/")
def home():
    return {"message":'hello'}

@app.get('/val')
def display():
    d=read()
    return d
    
@app.get("/val/{p_id}")
def get(p_id:str=Path (...,description="enter id",example="like p1,p2")):
    details=read()
    return details[p_id]

@app.get('/sort')
def sort_data(metrics:str=Query(...,description="what are the tings which we need to take to evaluate the things"),order:str = Query(description="eithe asc or desc")):

