from sqlalchemy import SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Uf(db.Model):
    __tablename__ = "tb_uf"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    co_uf: Mapped[int] = mapped_column(SmallInteger, nullable=False, unique=True)
    no_uf: Mapped[str] = mapped_column(String(50), nullable=False)
