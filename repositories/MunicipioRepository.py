from sqlalchemy import select, func, or_

from helpers.database import db
from models.municipio import Municipio
from models.instituicaoensino import InstituicaoEnsino


class MunicipioRepository():

    def getMunicipio(self, id):
        stmt = select(Municipio).where(
            or_(Municipio.co_municipio == id, Municipio.id == id)
        )
        return db.session.scalars(stmt).first()

    def getResumoByCoMunicipio(self, co_municipio):
        stmt = (
            select(
                func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(InstituicaoEnsino.qt_mat_bas), 0).label("qt_matricula")
            )
            .where(
                InstituicaoEnsino.co_municipio == co_municipio,
                InstituicaoEnsino.deleted_at.is_(None)
            )
        )
        row = db.session.execute(stmt).one()
        return {
            "qt_instituicao_ensino": int(row.qt_instituicao_ensino or 0),
            "qt_matricula": int(row.qt_matricula or 0)
        }
