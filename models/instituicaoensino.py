from datetime import datetime
from typing import Optional

from marshmallow import Schema, fields, validate, EXCLUDE
from sqlalchemy import String, CHAR, Integer, SmallInteger, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from helpers.database import db


class InstituicaoEnsino(db.Model):

    __tablename__ = "tb_instituicao_ensino"

    id: Mapped[int] = mapped_column("id", Integer, primary_key=True, autoincrement=True)
    no_entidade: Mapped[str] = mapped_column("no_entidade", String(255), nullable=False)
    co_entidade: Mapped[str] = mapped_column("co_entidade", String(20), nullable=False, unique=True, index=True)
    no_uf: Mapped[str] = mapped_column("no_uf", String(255), nullable=False)
    sg_uf: Mapped[str] = mapped_column("sg_uf", CHAR(2), nullable=False)
    co_uf: Mapped[int] = mapped_column("co_uf", Integer, nullable=False, index=True)
    no_municipio: Mapped[str] = mapped_column("no_municipio", String(255), nullable=False)
    co_municipio: Mapped[int] = mapped_column("co_municipio", Integer, nullable=False, index=True)
    nu_ano_censo: Mapped[int] = mapped_column("nu_ano_censo", Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column("qt_mat_bas", Integer, nullable=False, default=0)
    qt_mat_inf: Mapped[int] = mapped_column("qt_mat_inf", Integer, nullable=False, default=0)
    qt_mat_fund: Mapped[int] = mapped_column("qt_mat_fund", Integer, nullable=False, default=0)
    qt_mat_med: Mapped[int] = mapped_column("qt_mat_med", Integer, nullable=False, default=0)
    qt_mat_prof: Mapped[int] = mapped_column("qt_mat_prof", Integer, nullable=False, default=0)
    qt_mat_eja: Mapped[int] = mapped_column("qt_mat_eja", Integer, nullable=False, default=0)
    qt_mat_esp: Mapped[int] = mapped_column("qt_mat_esp", Integer, nullable=False, default=0)
    in_internet: Mapped[Optional[int]] = mapped_column("in_internet", SmallInteger, nullable=True)
    in_biblioteca: Mapped[Optional[int]] = mapped_column("in_biblioteca", SmallInteger, nullable=True)
    in_laboratorio_informatica: Mapped[Optional[int]] = mapped_column("in_laboratorio_informatica", SmallInteger, nullable=True)
    in_quadra_esportes: Mapped[Optional[int]] = mapped_column("in_quadra_esportes", SmallInteger, nullable=True)
    in_acessibilidade_inexistente: Mapped[Optional[int]] = mapped_column("in_acessibilidade_inexistente", SmallInteger, nullable=True)
    in_agua_potavel: Mapped[Optional[int]] = mapped_column("in_agua_potavel", SmallInteger, nullable=True)
    in_esgoto_inexistente: Mapped[Optional[int]] = mapped_column("in_esgoto_inexistente", SmallInteger, nullable=True)
    created: Mapped[datetime] = mapped_column("created_at", DateTime, nullable=False, server_default=func.current_timestamp())
    deleted_at: Mapped[Optional[datetime]] = mapped_column("deleted_at", DateTime, nullable=True)

    cursos: Mapped[list["InstituicaoCurso"]] = relationship(
        back_populates="instituicao",
        cascade="all, delete-orphan"
    )

    def __init__(
        self,
        no_entidade,
        co_entidade,
        no_uf,
        sg_uf,
        co_uf,
        no_municipio,
        co_municipio,
        nu_ano_censo,
        qt_mat_bas,
        qt_mat_inf,
        qt_mat_fund,
        qt_mat_med,
        qt_mat_prof,
        qt_mat_eja,
        qt_mat_esp,
        in_internet=None,
        in_biblioteca=None,
        in_laboratorio_informatica=None,
        in_quadra_esportes=None,
        in_acessibilidade_inexistente=None,
        in_agua_potavel=None,
        in_esgoto_inexistente=None,
        id=None,
        created=None,
        deleted_at=None
    ):
        self.id = id
        self.no_entidade = no_entidade
        self.co_entidade = str(co_entidade)
        self.no_uf = no_uf
        self.sg_uf = sg_uf
        self.co_uf = co_uf
        self.no_municipio = no_municipio
        self.co_municipio = co_municipio
        self.nu_ano_censo = nu_ano_censo
        self.qt_mat_bas = qt_mat_bas
        self.qt_mat_inf = qt_mat_inf
        self.qt_mat_fund = qt_mat_fund
        self.qt_mat_med = qt_mat_med
        self.qt_mat_prof = qt_mat_prof
        self.qt_mat_eja = qt_mat_eja
        self.qt_mat_esp = qt_mat_esp
        self.in_internet = in_internet
        self.in_biblioteca = in_biblioteca
        self.in_laboratorio_informatica = in_laboratorio_informatica
        self.in_quadra_esportes = in_quadra_esportes
        self.in_acessibilidade_inexistente = in_acessibilidade_inexistente
        self.in_agua_potavel = in_agua_potavel
        self.in_esgoto_inexistente = in_esgoto_inexistente
        if isinstance(created, str):
            created = datetime.fromisoformat(created)
        self.created = created
        self.deleted_at = deleted_at


class InstituicaoEnsinoCompactoSchema(Schema):
    no_entidade = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    co_entidade = fields.Str(required=True, validate=validate.Length(min=1))
    co_uf = fields.Int(required=True)
    co_municipio = fields.Int(required=True)
    nu_ano_censo = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_bas = fields.Int(required=True, validate=validate.Range(min=0))


class InstituicaoEnsinoSchema(Schema):
    id = fields.Int(dump_only=True)
    no_entidade = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    co_entidade = fields.Str(required=True, validate=validate.Length(min=1, max=20))
    no_uf = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    sg_uf = fields.Str(required=True, validate=validate.Length(min=1, max=2))
    co_uf = fields.Int(required=True)
    no_municipio = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    co_municipio = fields.Int(required=True)
    nu_ano_censo = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_bas = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_inf = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_fund = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_med = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_prof = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_eja = fields.Int(required=True, validate=validate.Range(min=0))
    qt_mat_esp = fields.Int(required=True, validate=validate.Range(min=0))
    in_internet = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_biblioteca = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_laboratorio_informatica = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_quadra_esportes = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_acessibilidade_inexistente = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_agua_potavel = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    in_esgoto_inexistente = fields.Int(required=False, allow_none=True, load_default=None, validate=validate.OneOf([0, 1]))
    created = fields.DateTime(dump_only=True)


class IndicadoresQuerySchema(Schema):
    class Meta:
        unknown = EXCLUDE

    co_uf = fields.Int(required=True, validate=validate.Range(min=1))
