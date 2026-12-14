from sqlalchemy import select, func, case, or_
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import joinedload

from helpers.database import db
from models.instituicaoensino import InstituicaoEnsino
from models.curso import CursoTecnico
from models.instituicaocurso import InstituicaoCurso

CAMPOS_EDITAVEIS = (
    "no_entidade", "co_entidade", "no_uf", "sg_uf", "co_uf", "no_municipio",
    "co_municipio", "nu_ano_censo", "qt_mat_bas", "qt_mat_inf", "qt_mat_fund",
    "qt_mat_med", "qt_mat_prof", "qt_mat_eja", "qt_mat_esp",
    "in_internet", "in_biblioteca", "in_laboratorio_informatica",
    "in_quadra_esportes", "in_acessibilidade_inexistente",
    "in_agua_potavel", "in_esgoto_inexistente"
)


class InstituicaoEnsinoRepository():

    def getInstituicoes(self, limit, offset):
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.deleted_at.is_(None))
            .order_by(InstituicaoEnsino.id)
            .limit(limit)
            .offset(offset)
        )
        return db.session.scalars(stmt).all()

    def countInstituicoes(self):
        stmt = (
            select(func.count(InstituicaoEnsino.id))
            .where(InstituicaoEnsino.deleted_at.is_(None))
        )
        return db.session.scalar(stmt)

    def getInstituicao(self, id):
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.id == id, InstituicaoEnsino.deleted_at.is_(None))
        )
        return db.session.scalars(stmt).first()

    def getInstituicaoByCodigo(self, co_entidade):
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.co_entidade == str(co_entidade), InstituicaoEnsino.deleted_at.is_(None))
        )
        return db.session.scalars(stmt).first()

    def inserirInstituicao(self, data):
        try:
            instituicao = InstituicaoEnsino(**data)
            db.session.add(instituicao)
            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def atualizarInstituicao(self, id, data):
        try:
            instituicao = self.getInstituicao(id)
            if instituicao is None:
                return None

            for campo in CAMPOS_EDITAVEIS:
                if campo in data:
                    setattr(instituicao, campo, data[campo])

            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def softDeleteInstituicao(self, id):
        try:
            instituicao = self.getInstituicao(id)
            if instituicao is None:
                return False

            instituicao.deleted_at = func.current_timestamp()
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def getIndicadoresPorUf(self, co_uf):
        stmt = (
            select(
                func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_internet == 1, 1), else_=0)), 0).label("qt_internet"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_biblioteca == 1, 1), else_=0)), 0).label("qt_biblioteca"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_laboratorio_informatica == 1, 1), else_=0)), 0).label("qt_lab_informatica"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_quadra_esportes == 1, 1), else_=0)), 0).label("qt_quadra"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_acessibilidade_inexistente == 0, 1), else_=0)), 0).label("qt_acessibilidade"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_agua_potavel == 1, 1), else_=0)), 0).label("qt_agua_potavel"),
                func.coalesce(func.sum(case((InstituicaoEnsino.in_esgoto_inexistente == 0, 1), else_=0)), 0).label("qt_esgoto"),
            )
            .where(InstituicaoEnsino.co_uf == co_uf, InstituicaoEnsino.deleted_at.is_(None))
        )
        row = db.session.execute(stmt).one()
        return {
            "qt_instituicao_ensino": int(row.qt_instituicao_ensino or 0),
            "qt_internet": int(row.qt_internet or 0),
            "qt_biblioteca": int(row.qt_biblioteca or 0),
            "qt_lab_informatica": int(row.qt_lab_informatica or 0),
            "qt_quadra": int(row.qt_quadra or 0),
            "qt_acessibilidade": int(row.qt_acessibilidade or 0),
            "qt_agua_potavel": int(row.qt_agua_potavel or 0),
            "qt_esgoto": int(row.qt_esgoto or 0),
        }

    def getCursosByInstituicaoEnsino(self, instituicao_ensino_id):
        stmt = (
            select(InstituicaoCurso)
            .options(joinedload(InstituicaoCurso.curso))
            .join(InstituicaoCurso.curso)
            .where(InstituicaoCurso.instituicao_ensino_id == instituicao_ensino_id)
            .order_by(CursoTecnico.nome)
        )
        return db.session.scalars(stmt).all()

    def getCursoByInstituicaoEnsino(self, instituicao_ensino_id, id_curso):
        stmt = (
            select(InstituicaoCurso)
            .options(joinedload(InstituicaoCurso.curso))
            .join(InstituicaoCurso.curso)
            .where(
                InstituicaoCurso.instituicao_ensino_id == instituicao_ensino_id,
                or_(
                    InstituicaoCurso.id == id_curso,
                    InstituicaoCurso.curso_id == id_curso,
                    CursoTecnico.co_curso == id_curso
                )
            )
        )
        return db.session.scalars(stmt).first()

    def inserirCursoInstituicao(self, instituicao_ensino_id, data):
        try:
            stmt_curso = select(CursoTecnico).where(CursoTecnico.co_curso == data["co_curso"])
            curso = db.session.scalars(stmt_curso).first()
            if curso is None:
                curso = CursoTecnico(
                    co_curso=data["co_curso"],
                    nome=data["nome"],
                    codigo_area=data.get("codigo_area"),
                    nome_area=data.get("nome_area")
                )
                db.session.add(curso)
                db.session.flush()

            vinculo = InstituicaoCurso(
                instituicao_ensino_id=instituicao_ensino_id,
                curso_id=curso.id,
                ano_censo=data["ano_censo"],
                quantidade_cursos=data.get("quantidade_cursos", 0),
                quantidade_matriculas=data.get("quantidade_matriculas", 0)
            )
            db.session.add(vinculo)
            db.session.commit()
            db.session.refresh(vinculo)
            return vinculo
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def atualizarCursoInstituicao(self, instituicao_ensino_id, id_curso, data):
        try:
            vinculo = self.getCursoByInstituicaoEnsino(instituicao_ensino_id, id_curso)
            if vinculo is None:
                return None

            if vinculo.curso.co_curso != data["co_curso"]:
                stmt_curso = select(CursoTecnico).where(CursoTecnico.co_curso == data["co_curso"])
                curso = db.session.scalars(stmt_curso).first()
                if curso is None:
                    curso = CursoTecnico(
                        co_curso=data["co_curso"],
                        nome=data["nome"],
                        codigo_area=data.get("codigo_area"),
                        nome_area=data.get("nome_area")
                    )
                    db.session.add(curso)
                    db.session.flush()
                vinculo.curso_id = curso.id
                vinculo.curso = curso
            else:
                vinculo.curso.nome = data["nome"]
                vinculo.curso.codigo_area = data.get("codigo_area")
                vinculo.curso.nome_area = data.get("nome_area")

            vinculo.ano_censo = data["ano_censo"]
            vinculo.quantidade_cursos = data.get("quantidade_cursos", 0)
            vinculo.quantidade_matriculas = data.get("quantidade_matriculas", 0)

            db.session.commit()
            db.session.refresh(vinculo)
            return vinculo
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def removerCursoInstituicao(self, instituicao_ensino_id, id_curso):
        try:
            vinculo = self.getCursoByInstituicaoEnsino(instituicao_ensino_id, id_curso)
            if vinculo is None:
                return False

            db.session.delete(vinculo)
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise
