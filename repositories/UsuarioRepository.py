from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import db
from models.usuario import Usuario


class UsuarioRepository():

    def getUsuarios(self):
        stmt = select(Usuario).order_by(Usuario.id)
        return db.session.scalars(stmt).all()

    def getUsuario(self, id):
        stmt = select(Usuario).where(Usuario.id == id)
        return db.session.scalars(stmt).first()

    def createUsuario(self, data):
        try:
            usuario = Usuario(
                nome=data.get("nome"),
                cpf=data.get("cpf"),
                nascimento=data.get("nascimento"),
                email=data.get("email")
            )
            db.session.add(usuario)
            db.session.commit()
            return usuario
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def updateUsuario(self, id, data):
        try:
            usuario = self.getUsuario(id)
            if usuario is None:
                return None

            usuario.nome = data.get("nome")
            usuario.cpf = data.get("cpf")
            usuario.nascimento = data.get("nascimento")
            usuario.email = data.get("email")
            db.session.commit()
            return usuario
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def deleteUsuario(self, id):
        try:
            usuario = self.getUsuario(id)
            if usuario is None:
                return False

            db.session.delete(usuario)
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise
