from psycopg2 import Error as DatabaseError
from flask_restful import Resource

from models.instituicaocurso import InstituicaoCursoSchema
from services.InstituicaoEnsinoCursosService import InstituicaoEnsinoCursosService
from helpers.logger import logger

instituicaoCursosSchema = InstituicaoCursoSchema(many=True)


class InstituicaoEnsinoCursosController(Resource):
    def get(self, id_instituicao):
        try:
            logger.info(f"Listando os cursos da Instituição de Ensino {id_instituicao}")
            cursos = InstituicaoEnsinoCursosService().get_cursos_by_instituicao(id_instituicao)

            if cursos is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return instituicaoCursosSchema.dump(cursos), 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
