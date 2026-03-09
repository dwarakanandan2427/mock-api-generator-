from faker import Faker

fake = Faker()

def generate_mock_data(entity):
    
    if entity == "users":
        return [
            {"id": 1, "name": fake.name(), "email": fake.email()},
            {"id": 2, "name": fake.name(), "email": fake.email()}
        ]
    
    if entity == "products":
        return [
            {"id": 1, "name": fake.word(), "price": 500},
            {"id": 2, "name": fake.word(), "price": 800}
        ]

    return {"message": "Unknown entity"}