orders= []
def create_order(food,quantity):
    order = {"food": food,"quantity":quantity}
    order["order_id"] = len(orders)+1
    orders.append(order)
    return order

create_order("Sadza",2)
create_order("Rice",1)

print(orders)
