from repositories.InstituicaoEnsinoRepository import InstituicaoEnsinoRepository


class InstituicaoEnsinoCursosService():
    def __init__(self):
        self.instituicaoEnsinoRepository = InstituicaoEnsinoRepository()

    def get_cursos_by_instituicao(self, id_instituicao):
        instituicao = self.instituicaoEnsinoRepository.getInstituicao(id_instituicao)
        if instituicao is None:
            instituicao = self.instituicaoEnsinoRepository.getInstituicaoByCodigo(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.getCursosByInstituicaoEnsino(instituicao.id)
