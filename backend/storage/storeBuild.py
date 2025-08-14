from backend.schemas import BuildData
from backend.core.setup import checkPolynomial

user_data_storage = {} 

def store_equation_data(user_id: int, data: BuildData):
    user_data_storage[user_id] = data.model_dump()
    print(f"Stored data: {user_data_storage[user_id]}")
    return {"message": "Received data for user_id: " + str(user_id)}

def get_stored_data(user_id: int):
    if user_data_storage[user_id] is None:
        return {"message": "No data stored yet"}
    return user_data_storage[user_id]

