from flask import request
from sqlalchemy.exc import SQLAlchemyError as DatabaseError
from marshmallow import ValidationError
from flask_restful import Resource

from models.usuario import UsuarioSchema
from services.UsuarioService import UsuarioService
from helpers.logger import logger

usuarioSchema = UsuarioSchema()
usuariosSchema = UsuarioSchema(many=True)


class UsuariosResource(Resource):
    def get(self):
        try:
            logger.info("Listando usuários")
            usuarios = UsuarioService().get_all()
            return usuariosSchema.dump(usuarios), 200
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def post(self):
        try:
            data = usuarioSchema.load(request.get_json())
            usuario = UsuarioService().create(data)
            return usuarioSchema.dump(usuario), 201
        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500


class UsuarioResource(Resource):
    def get(self, id):
        try:
            usuario = UsuarioService().get_by_id(id)
            if usuario is None:
                return {"mensagem": "Usuário não encontrado"}, 404
            return usuarioSchema.dump(usuario), 200
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def put(self, id):
        try:
            data = usuarioSchema.load(request.get_json())
            usuario = UsuarioService().update(id, data)
            if usuario is None:
                return {"mensagem": "Usuário não encontrado"}, 404
            return usuarioSchema.dump(usuario), 200
        except ValidationError as err:
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def delete(self, id):
        try:
            removido = UsuarioService().delete(id)
            if not removido:
                return {"mensagem": "Usuário não encontrado"}, 404
            return "", 204
        except DatabaseError:
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
