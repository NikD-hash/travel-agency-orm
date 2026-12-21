from datetime import date
from sqlalchemy import String, Date, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Tour(Base):
    __tablename__ = "tours"

    id: Mapped[int] = mapped_column(primary_key=True)
    country: Mapped[str] = mapped_column(String(100), nullable=False)
    resort: Mapped[str] = mapped_column(String(100), nullable=False)
    hotel: Mapped[str] = mapped_column(String(200), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)
    price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    seats: Mapped[int] = mapped_column(default=0)

    def __repr__(self) -> str:
        return f"Tour(id={self.id!r}, country={self.country!r}, hotel={self.hotel!r})"