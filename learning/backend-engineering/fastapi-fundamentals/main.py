import re
import logging
from unittest.mock import Base
from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi import HTTPException
from datetime import datetime, timezone

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OrderItem(BaseModel):
    vendor_id:int = Field(gt=0,description="Greater than zero")
    food:str = Field(min_length=3,max_length=100)
    quantity: int = Field(gt=0,le=20,description = "Greater than zero")

class OrderResponse(BaseModel):
    order_id:int
    vendor_id:int
    food:str
    quantity:int
    status:str


class VendorResponse(BaseModel):
    vendor_id:int
    name:str
    active:bool

class PublicVendorResponse(BaseModel):
    vendor_id:int
    name:str
    active:bool

class AdminVendorResponse(PublicVendorResponse):
    daily_revenue:float
    commission_due:float
    total_orders:int

    

class MenuItemResponse(BaseModel):
    item_id:int=Field(gt=0)
    name:str=Field(min_length= 8, max_length=100)
    price:float=Field(ge=0)
    available:bool

menu_items = [
    {
        "item_id":1,
        "name": "Sadza and Chicken",
        "price": 1.50,
        "available": True,
        "production_cost":0.90     
     },
     {
        "item_id":2,
        "name": "Rice and Chicken",
        "price": 1.50,
        "available": True,
        "production_cost":0.85         
    },
    {
        "item_id":3,
        "name": "Sadza and Chicken Stew",
        "price": 1.50,
        "available": True,
        "production_cost":0.90     
    }
]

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

@app.get("/menu",response_model=list[MenuItemResponse])
def getmenu(available:bool):
    results=[]
    for menu in menu_items:
        if menu["available"] == available:
            results.append(menu)
    return results

    

    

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
                "active":True,
                "daily_revenue":60,
                "commission_due":3.00,
                "total_orders": 40
            },
            {
                "vendor_id":2,
                "name": "Melz",
                "active":True,
                "daily_revenue": 105.5,
                "commission_due":4.5,
                "total_orders":58
            },
            {
                "vendor_id":3,
                "name": "Kule",
                "active":False,
                "daily_revenue": 88,
                "commission_due":3.8,
                "total_orders":54

            },
            {
                "vendor_id":4,
                "name": "Franny",
                "active":False,
                "daily_revenue": 60,
                "commission_due":3.75,
                "total_orders":54           
            }
                ]
@app.get("/vendor/{vendor_id}",response_model=VendorResponse)
def get_vendor(vendor_id:int):
    for vendor in tengai_vendors:
        if vendor['vendor_id']==vendor_id:
            return vendor
    else:
        raise HTTPException(status_code=404, detail="Vendor not found")


@app.get("/vendors",response_model=list[VendorResponse])
def get_vendors_by_query(active:bool | None = None , limit:int |None = None)->list:
    results = []
    for vendor in tengai_vendors:
        if vendor['active']==active or active is None :
            results.append(vendor)
    return results[:limit]

tengai_orders = []
@app.post("/orders",response_model=OrderResponse,status_code=201)
def make_order(order:OrderItem):
    for vendor in tengai_vendors:
        if vendor['vendor_id'] == order.vendor_id:
            if vendor['active'] == False:
                raise HTTPException(status_code=409 ,detail="Vendor cannot take orders currently at the moment")
                logger.info("Order rejected: vendor_id=%s is inactive",order.vendor_id)
            else:
                order_data = order.model_dump()
                order_data["order_id"]= len(tengai_orders) + 1
                logger.info(
                    "Creating order for vendor_id=%s",
                    order.vendor_id
                )
                order_data["status"]="PENDING_VENDOR_ACCEPTANCE"
                tengai_orders.append(order_data)
                print("RETURN VALUE: ", tengai_orders)
                print("RETURN TYPE",type(tengai_orders))
                return order_data
                logger.info("Order stored: order_id=%s",order_data['order_id'])

    
    raise HTTPException(status_code=404, detail= "Vendor not found")

@app.get("/orders",response_model= list[OrderItem])
def get_orders():
    print("RETURNED VALUE", tengai_orders)
    return tengai_orders

@app.get("/orders/{order_id}",response_model=OrderResponse)
def get_order(order_id:int):
    for the_order in tengai_orders:
        if the_order['order_id']==order_id:
            
            return the_order
    else:
        raise HTTPException(status_code=404, detail="Order not found")


@app.get("/public/vendors",response_model=list[PublicVendorResponse])
def get_vendors():
    return tengai_vendors

@app.get("/admin/vendors",response_model=list[AdminVendorResponse])
def get_vendors():
    return tengai_vendors


# does the code below actually return http status 200 when the order is accepted?

@app.post("/orders/{order_id}/accepted")
def accept_order(order_id:int):
    for the_order in tengai_orders:
        if the_order["order_id"]==order_id:
            if the_order["status"] == "VENDOR_ACCEPTED":
                return the_order
            elif the_order["status"] != "PENDING_VENDOR_ACCEPTANCE":
                raise HTTPException(status_code=409, detail="Order cannot be accepted at this stage")
            the_order["status"] = "VENDOR_ACCEPTED"
            accepted_time = datetime.now(timezone.utc).isoformat()
            the_order["accepted_at"] = accepted_time
            return the_order

        
    raise HTTPException(status_code=404, detail="Order not found")





        



    

