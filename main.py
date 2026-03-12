from fastapi import FastAPI
from enum import Enum
from pydantic import BaseModel
from fastapi import Query 
from fastapi import Path
app = FastAPI()
items = [
    {"id":1 , "name":"book" , "price":"15" , "stock": True},
    {"id":2 , "name":"game" , "price":"50" , "stock": True},
    {"id":3 , "name":"cd" , "price":"30" , "stock": True},
    {"id":4 , "name":"magazine" , "price":"10" , "stock": False},
    {"id":5 , "name":"book" , "price":"10" , "stock": True},
    {"id":6 , "name":"game" , "price":"10" , "stock": True}
]
@app.get("/")
async def main():
    return{
        "email":"name",
        "name":"yassir",
        "pass":"yasie10-2"
           }
@app.get("/Users",include_in_schema=False)
async def users():
    return{
        "name1":"yassir",
        "name2":"tempest"
           }
@app.get("/Users/item")
async def get_user_id():
    return items
# class UsersList(str,Enum):
#     admin=1
#     manger=2
#     user=3
# @app.get("/{user_type}/{user_id}")
# async def get_user_type(user_type:UsersList,user_id):
#     return {"id":user_id,
#         "type":user_type.name}#
@app.get("/item")  
async def list_items(
    start:int =0,
    end:int =10,
    id:int =None,
    name:str=None
    ):
    # if id:
    #     item =next((item for item  in items if item["id"]==id),None)
    #     if item:
    #         return item
    #     else:
    #         return {"message":"item not found"}
    if id:
        fillter=[]
        for item in items:
            if item["id"]==id:
                fillter.append(item)
        return fillter
    return items[start:end]
@app.get("/item/price")
async def list_items_price(price:str=None):
    if price:
        fultter=[]
        for item in items:
            if item["price"]==price:
                fultter.append(item)
        return fultter
    return items[0:10]
class Item(BaseModel):
    name:str
    decription: str | None =None
    price:float
    tax:float
@app.post("/posts")
async def create_item(item:Item):
    item_dect=item.dict()
    price_with_tax=item.price + (item.price*item.tax)
    item_dect.update({"totalte_price":price_with_tax,
                      "text":"taht your price with tax we use evry technology of calcul the's numbers"})
    return item_dect

@app.get("/items/list")
async def root(name:str="unknown"):
    return {"name":name}
@app.get("/validate")
async def validdation(name:str =Query(...,min_length=3,
                                      max_length=10 ,
                                      regex="^[a-zA-Z\s]+$"),
                    age:int=Query(...,max_length=3)):
    return {"name":name}
@app.get("/items/{id}")
async def get_id(id:int=Path(...,ge=1,gt=12)):
    return {"itemID":id}