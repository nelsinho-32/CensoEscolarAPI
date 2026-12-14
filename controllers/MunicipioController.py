from sqlalchemy.exc import SQLAlchemyError as DatabaseError
from flask_restful import Resource

from models.municipio import MunicipioResumoSchema
from services.MunicipioService import MunicipioService
from helpers.logger import logger

municipioResumoSchema = MunicipioResumoSchema()


class MunicipioResumoResource(Resource):
    def get(self, id):
        try:
            logger.info(f"Consultando resumo do município {id}")
            resumo = MunicipioService().get_resumo(id)

            if resumo is None:
                return {"mensagem": "Município não encontrado"}, 404

            return municipioResumoSchema.dump(resumo), 200
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
