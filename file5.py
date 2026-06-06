from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import Optional

app=FastAPI()

class ItemModel( BaseModel ):
    name:str
    category:str
    price:float

class ItemService:
    def __init__( self ):

        self.storage={}
        self.id_counter=1

    def create( self,item:ItemModel ):
        item_id=self.id_counter

        item_data=dict(item)
        item_data["id"]=item_id

        self.storage[item_id]=item_data
        self.id_counter+=1
        return item_data

    def get_all( self ):

        return list( self.storage.values() )

    def get_by_id( self,item_id:int ):
        return self.storage.get( item_id )

data_manager=ItemService()

@app.get("/items")
def show_all():
    return data_manager.get_all()

@app.get("/items/{item_id}")
def show_one(item_id:int):
    item=data_manager.get_by_id( item_id )
    if not item:
        raise HTTPException( status_code=404,detail="Not found" )
    return item

@app.post("/items")
def add_one(item:ItemModel):
    return data_manager.create(item)