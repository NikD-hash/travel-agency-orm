from app.db import SessionLocal
from app.repositories import ClientRepository

session = SessionLocal()
repo = ClientRepository(session)

# CREATE
client = repo.create(
    full_name="Иванов Иван Иванович",
    phone="+79991234567",
    email="ivanov@example.com",
    passport="4500 123456",
)
print("Создан:", client)

# READ
found = repo.get_by_id(client.id)
print("Найден по ID:", found)

all_clients = repo.get_all()
print("Все клиенты:", all_clients)

# UPDATE
updated = repo.update(client.id, phone="+79997654321")
print("Обновлён:", updated)

# FIND BY PHONE
by_phone = repo.find_by_phone("+79997654321")
print("По телефону:", by_phone)

# DELETE
deleted = repo.delete(client.id)
print("Удалён:", deleted)

session.close()