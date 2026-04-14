import requests
import pandas as pd 
response = requests.get(
    'http://localhost:8888/users'
)

data = response.json()
df = pd.DataFrame(data)

df.to_csv('users.csv' , index = False)
print('done')