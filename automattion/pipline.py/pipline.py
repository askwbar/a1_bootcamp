import pandas as pd 
import os 
import schedule
import time
from dp import get_connection

data_folder= 'E:/Qassam/automattion/data/incoming'
processed_folder = 'E:/Qassam/automattion/data/preprocessed'
os.makedirs(processed_folder, exist_ok=True)

device_counters = {}

def run_pipline():
    global device_counters
    files = os.listdir(data_folder)
    if not files:
        return
    records = []

    for file in files:
        path= os.path.join(data_folder, file)
        with open(path) as f:
            line = f.readline().strip()
            records.append(line.split(','))
        os.rename(path, os.path.join(processed_folder, file))

    df = pd.DataFrame(records, columns=['time_stamp','device','metric','value'])
    df['time_stamp'] = pd.to_datetime(df['time_stamp'])
    df['value'] = df['value'].astype(float)

    conn = get_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute(
            """
            insert into raw_data(timestamp,device,metric,value)
            values (%s,%s,%s,%s)
            """,
            (row.time_stamp,row.device,row.metric,row.value)
        ) 

        device_counters[row.device] = device_counters.get(row.device,0) +1

    conn.commit()
    print('raw data inserted')

schedule.every(1).seconds.do(run_pipline)

while True:
    schedule.run_pending()
    time.sleep(1)