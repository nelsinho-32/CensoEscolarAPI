import os
import psycopg2

from helpers.application import app
from helpers.database import get_connection
from helpers.file.json import read

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")

COLUNAS_INSTITUICAO = [
    "no_entidade", "co_entidade", "no_uf", "sg_uf", "co_uf", "no_municipio", "co_municipio", "nu_ano_censo",
    "qt_mat_bas", "qt_mat_inf", "qt_mat_fund", "qt_mat_med", "qt_mat_prof", "qt_mat_eja", "qt_mat_esp"
]


def criar_tabelas(connection):
    with open(SCHEMA_PATH, encoding="utf-8") as file, connection.cursor() as cursor:
        cursor.execute(file.read())


def popular_instituicoes(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM tb_instituicao_ensino")
        if cursor.fetchone()[0] > 0:
            return

        instituicoes = read("instituicoes.json") or []
        registros = [
            tuple(str(i[c]) if c == "co_entidade" else i[c] for c in COLUNAS_INSTITUICAO)
            for i in instituicoes
        ]

        if registros:
            cursor.executemany(f"""
                INSERT INTO tb_instituicao_ensino ({", ".join(COLUNAS_INSTITUICAO)})
                VALUES ({", ".join(["%s"] * len(COLUNAS_INSTITUICAO))})
                ON CONFLICT (co_entidade) DO NOTHING
            """, registros)
        print(f"{len(registros)} instituições inseridas.")


def popular_cursos(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM tb_instituicao_curso")
        if cursor.fetchone()[0] > 0:
            return

        cursos = read("cursos.json") or []
        if not cursos:
            return

        cursos_unicos = {}
        for item in cursos:
            cursos_unicos[int(item["co_curso"])] = (
                int(item["co_curso"]),
                item["nome"],
                item.get("codigo_area"),
                item.get("nome_area")
            )

        cursor.executemany("""
            INSERT INTO tb_curso_tecnico (co_curso, nome, codigo_area, nome_area)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (co_curso) DO NOTHING
        """, list(cursos_unicos.values()))

        cursor.execute("SELECT co_entidade, id FROM tb_instituicao_ensino")
        mapa_ie = {str(row[0]): row[1] for row in cursor.fetchall()}

        cursor.execute("SELECT co_curso, id FROM tb_curso_tecnico")
        mapa_curso = {int(row[0]): row[1] for row in cursor.fetchall()}

        vinculos = []
        for item in cursos:
            ie_id = mapa_ie.get(str(item["co_entidade"]))
            curso_id = mapa_curso.get(int(item["co_curso"]))
            if ie_id and curso_id:
                vinculos.append((
                    ie_id,
                    curso_id,
                    int(item["ano_censo"]),
                    int(item.get("quantidade_cursos", 0)),
                    int(item.get("quantidade_matriculas", 0))
                ))

        if vinculos:
            cursor.executemany("""
                INSERT INTO tb_instituicao_curso (instituicao_ensino_id, curso_id, ano_censo, quantidade_cursos, quantidade_matriculas)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (instituicao_ensino_id, curso_id, ano_censo) DO NOTHING
            """, vinculos)
        print(f"{len(vinculos)} vínculos de cursos inseridos.")


def popular_usuarios(connection):
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM tb_usuario")
        if cursor.fetchone()[0] > 0:
            return

        usuarios = read("usuarios.json") or []
        registros = [
            (u["nome"], u["cpf"], u.get("nascimento"), u.get("email"))
            for u in usuarios
        ]

        if registros:
            cursor.executemany("""
                INSERT INTO tb_usuario (nome, cpf, nascimento, email)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (cpf) DO NOTHING
            """, registros)
        print(f"{len(registros)} usuários inseridos.")


def main():
    with app.app_context():
        connection = get_connection()
        try:
            criar_tabelas(connection)
            popular_instituicoes(connection)
            popular_cursos(connection)
            popular_usuarios(connection)
            connection.commit()
        except psycopg2.Error as e:
            connection.rollback()
            print(f"O PostgreSQL lançou uma exceção: {str(e)}")


if __name__ == "__main__":
    main()
