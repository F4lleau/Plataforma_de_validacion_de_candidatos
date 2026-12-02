from sqlalchemy import String, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class Municipality(Base):
    __tablename__ = "municipalities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    department: Mapped[str | None] = mapped_column(String(150), nullable=True)
    indec_code: Mapped[str | None] = mapped_column(String(20), nullable=True)
    population: Mapped[int | None] = mapped_column(Integer, nullable=True)
    electoral_category: Mapped[str | None] = mapped_column(String(30), nullable=True)
    council_titular_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    council_substitute_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
