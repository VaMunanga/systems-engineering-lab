import re
from unittest.mock import Base

from fastapi import FastAPI
from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    vendor_id:int = Field(gt=0,description="Greater than zero")
    food:str = Field(min_length=3,max_length=100)
    quantity: int = Field(gt=0,le=20,description = "Greater than zero")


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Tengai"}

@app.get("/health")
def home():
    return
    {
        "status": "healthy",
        "service": "Tengai API"
    }

@app.get("/menu")
def getmenu():
    menu= [
            {
                "id": 1,
                "name": "Rice and chicken grilled",
                "price_cents":150,
                "available": True
            },
            {
                "id": 2,
                "name": "Sadza and chicken stew",
                "price_cents":150,
                "available": False
            }
        ]
    return menu

    

@app.get("/vendor")
def get_vendor():
    return {
        "id":1,
        "name": "Tina",
        "location": "HIT Small Gate",
        "active":True

    }
tengai_vendors = [
            {
                "vendor_id":1,
                "name": "Tina",
                "active":True
            },
            {
                "vendor_id":2,
                "name": "Melz",
                "active":True
            },
            {
                "vendor_id":3,
                "name": "Kule",
                "active":False
            },
            {
                "vendor_id":4,
                "name": "Franny",
                "active":False                
            }
        ]
@app.get("/vendor/{vendor_id}")
def get_vendor(vendor_id:int):
    for vendor in tengai_vendors:
        if vendor['vendor_id']==vendor_id:
            return vendor
    else:
        return {"error": "Not Found"}


@app.get("/vendors")
def get_vendors_by_query(active:bool | None = None , limit:int |None = None):
    results = []
    for vendor in tengai_vendors:
        if vendor['active']==active or active is None :
            results.append(vendor)
    return results[:limit]


@app.post("/orders")
def make_order(order:OrderItem):
    return order


    

