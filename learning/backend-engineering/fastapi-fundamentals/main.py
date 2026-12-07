from fastapi import FastAPI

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
                "location": "HIT Small Gate",
                "active":True
            },
            {
                "vendor_id":2,
                "name": "Melz",
                "location": "HIT Small Gate",
                "active":True
            },
            {
                "vendor_id":3,
                "name": "Kule",
                "location": "HIT Small Gate",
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
    
