from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client


class ClientRepository:
    def __init__(self, session: Session):
        self.session = session

    def create(self, full_name: str, phone: str, email: str | None = None,
               passport: str | None = None) -> Client:
        client = Client(
            full_name=full_name,
            phone=phone,
            email=email,
            passport=passport,
        )
        self.session.add(client)
        self.session.commit()
        self.session.refresh(client)
        return client

    def get_by_id(self, client_id: int) -> Client | None:
        return self.session.get(Client, client_id)

    def get_all(self) -> list[Client]:
        stmt = select(Client).order_by(Client.id)
        return list(self.session.scalars(stmt).all())

    def update(self, client_id: int, **kwargs) -> Client | None:
        client = self.get_by_id(client_id)
        if client is None:
            return None
        for key, value in kwargs.items():
            if hasattr(client, key):
                setattr(client, key, value)
        self.session.commit()
        self.session.refresh(client)
        return client

    def delete(self, client_id: int) -> bool:
        client = self.get_by_id(client_id)
        if client is None:
            return False
        self.session.delete(client)
        self.session.commit()
        return True

    def find_by_phone(self, phone: str) -> Client | None:
        stmt = select(Client).where(Client.phone == phone)
        return self.session.scalars(stmt).first()