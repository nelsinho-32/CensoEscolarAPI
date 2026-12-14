import os
from sqlalchemy import select, func, text
from sqlalchemy.exc import SQLAlchemyError

from helpers.application import app
from helpers.database import db
from helpers.file.json import read
from models.uf import Uf
from models.municipio import Municipio
from models.instituicaoensino import InstituicaoEnsino
from models.curso import CursoTecnico
from models.instituicaocurso import InstituicaoCurso
from models.usuario import Usuario

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UF_MUNICIPIO_SQL = os.path.join(BASE_DIR, "dataset", "uf_municipio_ibge.sql")

COLUNAS_INFRAESTRUTURA = (
    "in_internet",
    "in_biblioteca",
    "in_laboratorio_informatica",
    "in_quadra_esportes",
    "in_acessibilidade_inexistente",
    "in_agua_potavel",
    "in_esgoto_inexistente",
)


def garantir_colunas_infraestrutura():
    for coluna in COLUNAS_INFRAESTRUTURA:
        db.session.execute(
            text(f"ALTER TABLE tb_instituicao_ensino ADD COLUMN IF NOT EXISTS {coluna} SMALLINT NULL")
        )
    db.session.commit()


def popular_uf_municipio():
    total_ufs = db.session.scalar(select(func.count(Uf.id)))
    db.session.close()
    if total_ufs and total_ufs > 0:
        return

    if os.path.exists(UF_MUNICIPIO_SQL):
        with open(UF_MUNICIPIO_SQL, encoding="utf-8") as file:
            sql_content = file.read()
        raw_conn = db.engine.raw_connection()
        try:
            with raw_conn.cursor() as cursor:
                cursor.execute(sql_content)
            raw_conn.commit()
        finally:
            raw_conn.close()
        print("Tabelas tb_uf e tb_municipio populadas.")


def popular_instituicoes():
    instituicoes = read("instituicoes.json") or []
    total = db.session.scalar(select(func.count(InstituicaoEnsino.id)))
    if total and total > 0:
        mapa_json = {str(item["co_entidade"]): item for item in instituicoes}
        existentes = db.session.scalars(select(InstituicaoEnsino)).all()
        atualizadas = 0
        for ie in existentes:
            item = mapa_json.get(ie.co_entidade)
            if item and ie.in_internet is None:
                for coluna in COLUNAS_INFRAESTRUTURA:
                    setattr(ie, coluna, item.get(coluna))
                atualizadas += 1
        if atualizadas > 0:
            db.session.commit()
            print(f"{atualizadas} instituições atualizadas com indicadores de infraestrutura.")
        return

    for item in instituicoes:
        ie = InstituicaoEnsino(
            no_entidade=item["no_entidade"],
            co_entidade=str(item["co_entidade"]),
            no_uf=item["no_uf"],
            sg_uf=item["sg_uf"],
            co_uf=int(item["co_uf"]),
            no_municipio=item["no_municipio"],
            co_municipio=int(item["co_municipio"]),
            nu_ano_censo=int(item["nu_ano_censo"]),
            qt_mat_bas=int(item["qt_mat_bas"]),
            qt_mat_inf=int(item["qt_mat_inf"]),
            qt_mat_fund=int(item["qt_mat_fund"]),
            qt_mat_med=int(item["qt_mat_med"]),
            qt_mat_prof=int(item["qt_mat_prof"]),
            qt_mat_eja=int(item["qt_mat_eja"]),
            qt_mat_esp=int(item["qt_mat_esp"]),
            in_internet=item.get("in_internet"),
            in_biblioteca=item.get("in_biblioteca"),
            in_laboratorio_informatica=item.get("in_laboratorio_informatica"),
            in_quadra_esportes=item.get("in_quadra_esportes"),
            in_acessibilidade_inexistente=item.get("in_acessibilidade_inexistente"),
            in_agua_potavel=item.get("in_agua_potavel"),
            in_esgoto_inexistente=item.get("in_esgoto_inexistente"),
        )
        db.session.add(ie)
    db.session.commit()
    print(f"{len(instituicoes)} instituições inseridas.")


def popular_cursos():
    total = db.session.scalar(select(func.count(InstituicaoCurso.id)))
    if total and total > 0:
        return

    cursos = read("cursos.json") or []
    if not cursos:
        return

    mapa_ie = {
        ie.co_entidade: ie.id
        for ie in db.session.scalars(select(InstituicaoEnsino)).all()
    }
    mapa_curso = {
        c.co_curso: c.id
        for c in db.session.scalars(select(CursoTecnico)).all()
    }

    for item in cursos:
        co_curso = int(item["co_curso"])
        if co_curso not in mapa_curso:
            curso = CursoTecnico(
                co_curso=co_curso,
                nome=item["nome"],
                codigo_area=item.get("codigo_area"),
                nome_area=item.get("nome_area")
            )
            db.session.add(curso)
            db.session.flush()
            mapa_curso[co_curso] = curso.id

    inseridos = 0
    for item in cursos:
        ie_id = mapa_ie.get(str(item["co_entidade"]))
        curso_id = mapa_curso.get(int(item["co_curso"]))
        if ie_id and curso_id:
            vinculo = InstituicaoCurso(
                instituicao_ensino_id=ie_id,
                curso_id=curso_id,
                ano_censo=int(item["ano_censo"]),
                quantidade_cursos=int(item.get("quantidade_cursos", 0)),
                quantidade_matriculas=int(item.get("quantidade_matriculas", 0))
            )
            db.session.add(vinculo)
            inseridos += 1

    db.session.commit()
    print(f"{inseridos} vínculos de cursos inseridos.")


def popular_usuarios():
    total = db.session.scalar(select(func.count(Usuario.id)))
    if total and total > 0:
        return

    usuarios = read("usuarios.json") or []
    for item in usuarios:
        usuario = Usuario(
            nome=item["nome"],
            cpf=item["cpf"],
            nascimento=item.get("nascimento"),
            email=item.get("email")
        )
        db.session.add(usuario)
    db.session.commit()
    print(f"{len(usuarios)} usuários inseridos.")


def main():
    with app.app_context():
        try:
            db.create_all()
            garantir_colunas_infraestrutura()
            popular_uf_municipio()
            popular_instituicoes()
            popular_cursos()
            popular_usuarios()
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Erro ao inicializar banco de dados: {str(e)}")


if __name__ == "__main__":
    main()
