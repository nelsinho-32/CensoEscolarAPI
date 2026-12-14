from marshmallow import Schema, fields
from sqlalchemy import Integer, SmallInteger, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Municipio(db.Model):
    __tablename__ = "tb_municipio"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    co_municipio: Mapped[int] = mapped_column(Integer, nullable=False, unique=True)
    co_uf: Mapped[int] = mapped_column(SmallInteger, ForeignKey("tb_uf.co_uf"), nullable=False, index=True)
    no_municipio: Mapped[str] = mapped_column(String(100), nullable=False, index=True)


class MunicipioResumoSchema(Schema):
    qt_instituicao_ensino = fields.Int(required=True)
    qt_matricula = fields.Int(required=True)
