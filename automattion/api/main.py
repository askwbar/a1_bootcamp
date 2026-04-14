from fastapi import FastAPI
import psycopg2
app = FastAPI()
conn = psycopg2.connect(
        host  = 'localhost',
        database='qassam',
        user='postgres',
        password='admin',
        port=5432

    
)

@app.get('/raw')
def raw():
    cur  = conn.cursor()
    cur.execute(
        """
        select * from raw_data
        order by timestamp desc
        limit 100
        """
    )
    return cur.fetchall()