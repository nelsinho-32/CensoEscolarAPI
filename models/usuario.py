from datetime import date
from typing import Optional

from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, String, Date
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Usuario(db.Model):
    __tablename__ = "tb_usuario"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(255), nullable=False)
    cpf: Mapped[str] = mapped_column(String(14), nullable=False, unique=True)
    nascimento: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    def __init__(self, nome, cpf, nascimento=None, email=None, id=None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        if isinstance(nascimento, str) and nascimento:
            nascimento = date.fromisoformat(nascimento)
        self.nascimento = nascimento
        self.email = email


class UsuarioSchema(Schema):
    id = fields.Int(dump_only=True)
    nome = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    cpf = fields.Str(required=True, validate=validate.Length(min=11, max=14))
    nascimento = fields.Date(required=False, allow_none=True, load_default=None)
    email = fields.Str(required=False, allow_none=True, load_default=None, validate=validate.Length(max=255))
