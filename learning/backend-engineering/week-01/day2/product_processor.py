import json 
import os
from pathlib import Path

print(os.getcwd())
print(os.listdir())

file_path = Path(__file__).parent / "products.json"
print(file_path.exists())
print(file_path.is_file())
print(file_path.is_dir())

print(file_path)
def load_products(file_path):
    with open(file_path,'r') as file:
        products = json.load(file)
    return products

file_path = Path(__file__).parent / "products.json"
my_products = load_products(file_path)
print(my_products)


def process_products(products):
    count_valid = 0
    count_invalid=0
    total=0
    for product in products:
        if product['quantity']>0:
            count_valid+=1
            total += product['price_cents']*product['quantity']

        else:
            count_invalid+=1
        
    summary = {
        "Valid records": count_valid,
        "Invalid records": count_invalid,
        "Total":total
    }
    return summary


detail = process_products(my_products)
print(detail)

def save_summary(products):

    with open('summary.json', 'w') as file:
        json.dump(products,file)

my_summary = save_summary(detail)

#Tests in the summary and all :
assert detail['Valid records'] == 2
assert detail['Invalid records'] == 1
assert detail['Total'] == 700

#Arrange 
empty_products = []

#act 
empty_result = process_products(empty_products)

#assert
assert empty_result['Valid records'] == 0
assert empty_result['Invalid records'] == 0
assert empty_result['Total'] == 0
print('Empty dataset test passed')

#Arrange
zero_quantity = [{"name": "Thai Rice",
        "quantity": 0,
        "price_cents": 150}]

#act
zero_test = process_products(zero_quantity)

assert zero_test['Valid records'] == 0
assert zero_test['Invalid records'] == 1
assert zero_test['Total'] == 0

print('Zero quantity test passed')

#arrange 
one_quantity =[{"name": "Brown Rice",
        "quantity": 1,
        "price_cents": 150}] 

#act 
four_test = process_products(one_quantity)

#test
assert four_test['Valid records'] == 1
assert four_test['Invalid records'] == 0
assert four_test['Total'] == 150

print("Quantity of one test passed")

#arrange 
four_quantity =[{"name": "Brown Rice",
        "quantity": 4,
        "price_cents": 150}] 

#act 
four_test = process_products(four_quantity)

#test
assert four_test['Valid records'] == 1
assert four_test['Invalid records'] == 0
assert four_test['Total'] == 600

print("Quantity of four test passed")

#arrange 
two_negative_quantity =[
    {
        "name": "Brown Rice",
        "quantity": -1,
        "price_cents": 150},
    {
        "name": "Chinese Rice",
        "quantity": -2,
        "price_cents": 150
    }] 

#act 
two_negative_test = process_products(two_negative_quantity)

#test
assert two_negative_test['Valid records'] == 0
assert two_negative_test['Invalid records'] == 2
assert two_negative_test['Total'] == 0

print("Quantity of two negative test passed")






