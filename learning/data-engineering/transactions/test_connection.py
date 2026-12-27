from connection import get_connection

def test_database_connection():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1;")
            result = cursor.fetchone()
            assert result == (1,)

def test_database_name():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT current_database();")
            current_database = cursor.fetchone()[0]
            assert current_database == "tengai_lab"

def test_connection_closes():
    with get_connection() as conn:
       result = conn.closed
       assert result == False

    assert conn.closed == True

def test_cursor_closes():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            result = cursor.closed
            assert result == False

        assert cursor.closed == True