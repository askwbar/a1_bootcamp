from fastapi import FastAPI
from faker import Faker

app = FastAPI()
fake = Faker()

@ app.get('/users/')
def get_users():
    users = []
    for i in range(200):
        users.append({
            'name': fake.name(),
            'email': fake.email(),
            'number': fake.phone_number()
        })
    return users