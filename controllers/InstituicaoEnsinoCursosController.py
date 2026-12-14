from flask import request
from sqlalchemy.exc import SQLAlchemyError as DatabaseError
from marshmallow import ValidationError
from flask_restful import Resource

from models.instituicaocurso import InstituicaoCursoSchema
from services.InstituicaoEnsinoCursosService import InstituicaoEnsinoCursosService
from helpers.logger import logger

instituicaoCursoSchema = InstituicaoCursoSchema()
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

    def post(self, id_instituicao):
        try:
            data = instituicaoCursoSchema.load(request.get_json())
            curso = InstituicaoEnsinoCursosService().create_curso(id_instituicao, data)

            if curso is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404

            return instituicaoCursoSchema.dump(curso), 201

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500


class InstituicaoEnsinoCursoController(Resource):
    def get(self, id_instituicao, id_curso):
        try:
            curso = InstituicaoEnsinoCursosService().get_curso_by_instituicao(id_instituicao, id_curso)

            if curso is None:
                return {"mensagem": "Curso não encontrado para esta instituição de ensino"}, 404

            return instituicaoCursoSchema.dump(curso), 200

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def put(self, id_instituicao, id_curso):
        try:
            data = instituicaoCursoSchema.load(request.get_json())
            curso = InstituicaoEnsinoCursosService().update_curso(id_instituicao, id_curso, data)

            if curso is None:
                return {"mensagem": "Curso não encontrado para esta instituição de ensino"}, 404

            return instituicaoCursoSchema.dump(curso), 200

        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def delete(self, id_instituicao, id_curso):
        try:
            removido = InstituicaoEnsinoCursosService().delete_curso(id_instituicao, id_curso)

            if removido is None:
                return {"mensagem": "Instituição de ensino não encontrada"}, 404
            if not removido:
                return {"mensagem": "Curso não encontrado para esta instituição de ensino"}, 404

            return "", 204

        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
