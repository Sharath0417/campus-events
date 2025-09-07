import psycopg2

def get_connection():
    try:
        conn = psycopg2.connect(
            host="127.0.0.1",
            database="campus_events",
            user="postgres",
            password="Patil@2004"
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

