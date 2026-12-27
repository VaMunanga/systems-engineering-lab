from connection import get_connection

def get_sale_by_reference(reference):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM sales_sample WHERE reference = %s;", (reference,))
            sale = cursor.fetchone()
            return sale
def insert_sale(reference:str,amount_cents:int,status:str):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO sales_sample (reference, amount_cents, status) VALUES (%s, %s, %s);", (reference, amount_cents, status))
            

