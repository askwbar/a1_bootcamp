import psycopg2 
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="raw_db_qassam",
        user="postgres",
        password="admin",
        port=5432
    )