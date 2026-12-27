import psycopg
import os 

def get_connection():
    database_url = os.environ["DATABASE_URL"]
    conn = psycopg.connect(database_url)
    
    return conn

def check_connection():
    conn = get_connection()
    print(conn.cursor)


conn = get_connection()
print(conn.cursor)



    