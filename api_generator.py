from faker import Faker

fake = Faker()

def generate_mock(entity):

    if entity == "users":
        return [
            {"id": 1, "name": fake.name(), "email": fake.email()},
            {"id": 2, "name": fake.name(), "email": fake.email()}
        ]

    if entity == "products":
        return [
            {"id": 1, "name": fake.word(), "price": 500},
            {"id": 2, "name": fake.word(), "price": 1000}
        ]

    if entity == "orders":
        return [
            {"id": 1, "status": "delivered"},
            {"id": 2, "status": "pending"}
        ]

    return [{"message": "mock data"}]