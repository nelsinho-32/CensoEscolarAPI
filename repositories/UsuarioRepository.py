from psycopg2 import Error as DatabaseError

from helpers.database import get_connection
from models.usuario import Usuario


class UsuarioRepository():

    def row_to_usuario(self, row):
        nascimento = row[3].isoformat() if hasattr(row[3], "isoformat") else row[3]
        return Usuario(
            id=row[0],
            nome=row[1],
            cpf=row[2],
            nascimento=nascimento,
            email=row[4]
        )

    def getUsuarios(self):
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT id, nome, cpf, nascimento, email
                FROM tb_usuario
                ORDER BY id
            """)
            rows = cursor.fetchall()
            return [self.row_to_usuario(row) for row in rows]
        except DatabaseError:
            connection.rollback()
            raise

    def getUsuario(self, id):
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT id, nome, cpf, nascimento, email
                FROM tb_usuario
                WHERE id = %s
            """, (id,))
            row = cursor.fetchone()
            if row is None:
                return None
            return self.row_to_usuario(row)
        except DatabaseError:
            connection.rollback()
            raise

    def createUsuario(self, data):
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO tb_usuario (nome, cpf, nascimento, email)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """, (
                data.get("nome"),
                data.get("cpf"),
                data.get("nascimento"),
                data.get("email")
            ))
            novo_id = cursor.fetchone()[0]
            connection.commit()
            return self.getUsuario(novo_id)
        except DatabaseError:
            connection.rollback()
            raise

    def updateUsuario(self, id, data):
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                UPDATE tb_usuario
                SET nome = %s, cpf = %s, nascimento = %s, email = %s
                WHERE id = %s
            """, (
                data.get("nome"),
                data.get("cpf"),
                data.get("nascimento"),
                data.get("email"),
                id
            ))
            atualizado = cursor.rowcount > 0
            if not atualizado:
                connection.rollback()
                return None
            connection.commit()
            return self.getUsuario(id)
        except DatabaseError:
            connection.rollback()
            raise

    def deleteUsuario(self, id):
        connection = get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                DELETE FROM tb_usuario
                WHERE id = %s
            """, (id,))
            removido = cursor.rowcount > 0
            connection.commit()
            return removido
        except DatabaseError:
            connection.rollback()
            raise
