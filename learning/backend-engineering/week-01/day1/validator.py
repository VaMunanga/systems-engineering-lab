import json 
filename= 'orders.json'

with open(filename) as f_obj:
    order = json.load(f_obj)
    print("Order id is :" + order)
    