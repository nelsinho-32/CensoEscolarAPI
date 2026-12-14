from marshmallow import Schema, fields, validate


class CursoTecnico:

    def __init__(self, co_curso, nome, codigo_area=None, nome_area=None, id=None):
        self.id = id
        self.co_curso = co_curso
        self.nome = nome
        self.codigo_area = codigo_area
        self.nome_area = nome_area


class CursoTecnicoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_curso = fields.Int(required=True, validate=validate.Range(min=1))
    nome = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    codigo_area = fields.Int(required=False, allow_none=True)
    nome_area = fields.Str(required=False, allow_none=True, validate=validate.Length(max=200))
