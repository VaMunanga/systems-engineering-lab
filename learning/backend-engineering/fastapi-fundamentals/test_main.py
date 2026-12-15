from urllib import response

from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app 
from main import get_vendors_by_query,tengai_orders

client = TestClient(app)

def test_get_vendors():
    response = client.get("/vendors")

    assert response.status_code == 200
    assert isinstance(response.json(),list)

def test_filter_active_vendors():
    response = client.get("/vendors")
    get_vendors_by_query(active=True)
    assert response.status_code == 200
    assert isinstance(response.json(),list)


def test_vendor_not_found():
    response = client.get("/vendor/99")
    assert response.status_code == 404

def test_private_fields_hidden():
    response = client.get("public/vendors")
    assert response.status_code == 200
    data = response.json()
    for vendor in data:
        assert "daily_revenue" not in vendor

def test_invalid_order_quantity():
    response = client.post("/orders",json=
        {
  "vendor_id": 1,
  "food": "string",
  "quantity": -1
    }
)
    assert response.status_code == 422

    data = response.json()

def test_create_order():
    response = client.post("/orders",json={
  "vendor_id": 1,
  "food": "string",
  "quantity": 1
}
 )

    assert response.status_code == 201

def test_order_is_stored():
    response = client.post("/orders",json = {
  "vendor_id": 1,
  "food": "string",
  "quantity": 1
} )
    assert response.status_code == 201
    response = client.get("/orders/1")
    assert response.status_code == 200
    assert response.json() == {
  "order_id": 1,
  "vendor_id": 1,
  "food": "string",
  "quantity": 1,
  "status": "PENDING_VENDOR_ACCEPTANCE"
}
    
##learning about test driven develeopment and api testing at the same time 

def test_accept_pending_order():

    #Aarranging the data and all 
    tengai_orders.clear()

    tengai_orders.append({
  "order_id": 1,
  "vendor_id": 1,
  "food": "Sadza and Chicken",
  "quantity": 1,
  "status": "PENDING_VENDOR_ACCEPTANCE"
})

    #acting on the data
    response = client.post("/orders/1/accepted")
    print(response.status_code)
    print(response.json())

    #assert 
    assert response.status_code == 200 
    assert response.json()["status"] == "VENDOR_ACCEPTED" 

    stored = client.get("/orders/1")

    assert stored.status_code == 200
    assert stored.json()["status"] == "VENDOR_ACCEPTED"

    data = response.json()
    assert data["accepted_at"] is not None
    assert data["order_id"] == 1
    assert data["status"] == "VENDOR_ACCEPTED"

    assert tengai_orders[0]["status"] == "VENDOR_ACCEPTED"
    

    


