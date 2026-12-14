from typing import Optional

from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from helpers.database import db


class CursoTecnico(db.Model):
    __tablename__ = "tb_curso_tecnico"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    co_curso: Mapped[int] = mapped_column(Integer, nullable=False, unique=True)
    nome: Mapped[str] = mapped_column(String(200), nullable=False)
    codigo_area: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    nome_area: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)

    instituicoes: Mapped[list["InstituicaoCurso"]] = relationship(
        back_populates="curso",
        cascade="all, delete-orphan"
    )


class CursoTecnicoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_curso = fields.Int(required=True, validate=validate.Range(min=1))
    nome = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    codigo_area = fields.Int(required=False, allow_none=True)
    nome_area = fields.Str(required=False, allow_none=True, validate=validate.Length(max=200))
