from marshmallow import Schema, fields, validate


class InstituicaoCurso:

    def __init__(
        self,
        instituicao_ensino_id,
        curso_id,
        ano_censo,
        quantidade_cursos=0,
        quantidade_matriculas=0,
        id=None,
        co_curso=None,
        nome=None,
        codigo_area=None,
        nome_area=None
    ):
        self.id = id
        self.instituicao_ensino_id = instituicao_ensino_id
        self.curso_id = curso_id
        self.ano_censo = ano_censo
        self.quantidade_cursos = quantidade_cursos
        self.quantidade_matriculas = quantidade_matriculas
        self.co_curso = co_curso
        self.nome = nome
        self.codigo_area = codigo_area
        self.nome_area = nome_area


class InstituicaoCursoSchema(Schema):
    id = fields.Int(dump_only=True)
    instituicao_ensino_id = fields.Int(dump_only=True)
    curso_id = fields.Int(dump_only=True)
    co_curso = fields.Int(required=True, validate=validate.Range(min=1))
    nome = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    codigo_area = fields.Int(required=False, allow_none=True)
    nome_area = fields.Str(required=False, allow_none=True, validate=validate.Length(max=200))
    ano_censo = fields.Int(required=True, validate=validate.Range(min=0))
    quantidade_cursos = fields.Int(load_default=0, validate=validate.Range(min=0))
    quantidade_matriculas = fields.Int(load_default=0, validate=validate.Range(min=0))
