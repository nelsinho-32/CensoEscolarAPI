from flask_restful import Api

from controllers.IndexController import IndexResource, HealthResource
from controllers.IntituicaoEnsinoController import (
    InstituicoesResource,
    InstituicaoResource,
    InstituicoesIndicadoresResource,
)
from controllers.InstituicaoEnsinoCursosController import (
    InstituicaoEnsinoCursosController,
    InstituicaoEnsinoCursoController,
)
from controllers.MunicipioController import MunicipioResumoResource
from controllers.UsuarioController import UsuariosResource, UsuarioResource

api = Api(prefix='/v1')

api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicoesIndicadoresResource, "/instituicoesensino/indicadores")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")
api.add_resource(InstituicaoEnsinoCursosController, "/instituicoesensino/<int:id_instituicao>/cursos")
api.add_resource(InstituicaoEnsinoCursoController, "/instituicoesensino/<int:id_instituicao>/cursos/<int:id_curso>")
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")
api.add_resource(UsuariosResource, "/usuarios")
api.add_resource(UsuarioResource, "/usuarios/<int:id>")
