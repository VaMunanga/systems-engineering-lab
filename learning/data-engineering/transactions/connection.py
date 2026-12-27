import psycopg
import os 

def get_connection():
    database_url = os.environ["DATABASE_URL"]
    conn = psycopg.connect(database_url)
    
    
    return conn

def check_connection():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT current_database();")
            current_database = cursor.fetchone()[0]
            print(f"Connected to database: {current_database}")    
    
            print(cursor.closed)
            print(conn.closed)

        print(cursor.closed)
        print(conn.closed)
        
    print(cursor.closed)
    print(conn.closed)

if __name__ == "__main__":
    check_connection()
    


# with get_connection() as conn:
#     with conn.cursor() as cursor:
#         cursor.execute("SELECT current_database();")
#         current_database = cursor.fetchone()[0]
#         print(f"Connected to database: {current_database}")

#         print(cursor.closed)
#         print(conn.closed)

#     print(cursor.closed)
#     print(conn.closed)





    