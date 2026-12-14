from typing import Optional

from marshmallow import Schema, fields, validate
from sqlalchemy import Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from helpers.database import db


class InstituicaoCurso(db.Model):
    __tablename__ = "tb_instituicao_curso"
    __table_args__ = (
        UniqueConstraint("instituicao_ensino_id", "curso_id", "ano_censo", name="uk_instituicao_curso"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    instituicao_ensino_id: Mapped[int] = mapped_column(ForeignKey("tb_instituicao_ensino.id"), nullable=False, index=True)
    curso_id: Mapped[int] = mapped_column(ForeignKey("tb_curso_tecnico.id"), nullable=False, index=True)
    ano_censo: Mapped[int] = mapped_column(Integer, nullable=False)
    quantidade_cursos: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, default=0)
    quantidade_matriculas: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, default=0)

    instituicao: Mapped["InstituicaoEnsino"] = relationship(back_populates="cursos")
    curso: Mapped["CursoTecnico"] = relationship(back_populates="instituicoes")

    @property
    def co_curso(self):
        return self.curso.co_curso if self.curso else None

    @property
    def nome(self):
        return self.curso.nome if self.curso else None

    @property
    def codigo_area(self):
        return self.curso.codigo_area if self.curso else None

    @property
    def nome_area(self):
        return self.curso.nome_area if self.curso else None


class InstituicaoCursoSchema(Schema):
    id = fields.Int(dump_only=True)
    instituicao_ensino_id = fields.Int(dump_only=True)
    curso_id = fields.Int(dump_only=True)
    co_curso = fields.Int(required=True, validate=validate.Range(min=1))
    nome = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    codigo_area = fields.Int(required=False, allow_none=True, load_default=None)
    nome_area = fields.Str(required=False, allow_none=True, load_default=None, validate=validate.Length(max=200))
    ano_censo = fields.Int(required=True, validate=validate.Range(min=0))
    quantidade_cursos = fields.Int(load_default=0, validate=validate.Range(min=0))
    quantidade_matriculas = fields.Int(load_default=0, validate=validate.Range(min=0))
