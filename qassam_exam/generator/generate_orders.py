import random
from faker import Faker
import schedule
import time
from datetime import datetime
import psycopg2
fake = Faker()

def gen_order():
    return  {
        "user_id": random.randint(1,50),
        "product_id": random.randint(1,50),
        "quantity": random.randint(1,50),
        "price": round(random.uniform(1, 500), 2),
        "status": random.choice(["shipped", "paid", "created"]),
        "created_at": fake.date_time_between(datetime(2023, 3, 22, 23, 12, 46, 9455),datetime.now())
    }


def db_insertion(dsn):
    order = gen_order()
    with psycopg2.connect(dsn) as conn:
        with conn.cursor() as cur:
            t0 = time.time()
            cur.execute("""  
            INSERT INTO raw_orders (user_id, product_id,quantity,price,status,created_at)
            values (%s,%s,%s,%s,%s,%s)
        """, (order['user_id'],order["product_id"],order["quantity"],order["price"],order["status"],order["created_at"]))
            conn.commit()
            elapsed = time.time() - t0
    return f"completed in {elapsed:.2f}s"
 
DSN ="dbname=raw_db_qassam user=postgres password=admin host=localhost port=5432"

schedule.every(1).seconds.do(db_insertion,dsn= DSN)
i=0
while True:
    schedule.run_pending()
    time.sleep(0.5)
    