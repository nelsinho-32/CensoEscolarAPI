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

api = Api()

api.add_resource(IndexResource, "/", "/v1", "/v1/")
api.add_resource(HealthResource, "/health", "/v1/health")
api.add_resource(
    InstituicoesResource,
    "/instituicoesensino",
    "/instituicoesensino/",
    "/v1/instituicoesensino",
    "/v1/instituicoesensino/",
)
api.add_resource(
    InstituicoesIndicadoresResource,
    "/instituicoesensino/indicadores",
    "/instituicoesensino/indicadores/",
    "/v1/instituicoesensino/indicadores",
    "/v1/instituicoesensino/indicadores/",
)
api.add_resource(
    InstituicaoResource,
    "/instituicoesensino/<int:id>",
    "/v1/instituicoesensino/<int:id>",
)
api.add_resource(
    InstituicaoEnsinoCursosController,
    "/instituicoesensino/<int:id_instituicao>/cursos",
    "/instituicoesensino/<int:id_instituicao>/cursos/",
    "/v1/instituicoesensino/<int:id_instituicao>/cursos",
    "/v1/instituicoesensino/<int:id_instituicao>/cursos/",
    "/instituicoes/<int:id_instituicao>/cursos",
    "/instituicoes/<int:id_instituicao>/cursos/",
    "/v1/instituicoes/<int:id_instituicao>/cursos",
    "/v1/instituicoes/<int:id_instituicao>/cursos/",
)
api.add_resource(
    InstituicaoEnsinoCursoController,
    "/instituicoesensino/<int:id_instituicao>/cursos/<int:id_curso>",
    "/v1/instituicoesensino/<int:id_instituicao>/cursos/<int:id_curso>",
    "/instituicoes/<int:id_instituicao>/cursos/<int:id_curso>",
    "/v1/instituicoes/<int:id_instituicao>/cursos/<int:id_curso>",
)
api.add_resource(
    MunicipioResumoResource,
    "/municipios/<int:id>/resumo",
    "/municipios/<int:id>/resumo/",
    "/v1/municipios/<int:id>/resumo",
    "/v1/municipios/<int:id>/resumo/",
)
api.add_resource(
    UsuariosResource,
    "/usuarios",
    "/usuarios/",
    "/v1/usuarios",
    "/v1/usuarios/",
)
api.add_resource(
    UsuarioResource,
    "/usuarios/<int:id>",
    "/v1/usuarios/<int:id>",
)
