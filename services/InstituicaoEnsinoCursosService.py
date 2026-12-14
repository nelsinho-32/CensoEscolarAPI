from repositories.InstituicaoEnsinoRepository import InstituicaoEnsinoRepository


class InstituicaoEnsinoCursosService():
    def __init__(self):
        self.instituicaoEnsinoRepository = InstituicaoEnsinoRepository()

    def _buscar_instituicao(self, id_instituicao):
        instituicao = self.instituicaoEnsinoRepository.getInstituicao(id_instituicao)
        if instituicao is None:
            instituicao = self.instituicaoEnsinoRepository.getInstituicaoByCodigo(id_instituicao)
        return instituicao

    def get_cursos_by_instituicao(self, id_instituicao):
        instituicao = self._buscar_instituicao(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.getCursosByInstituicaoEnsino(instituicao.id)

    def get_curso_by_instituicao(self, id_instituicao, id_curso):
        instituicao = self._buscar_instituicao(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.getCursoByInstituicaoEnsino(instituicao.id, id_curso)

    def create_curso(self, id_instituicao, data):
        instituicao = self._buscar_instituicao(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.inserirCursoInstituicao(instituicao.id, data)

    def update_curso(self, id_instituicao, id_curso, data):
        instituicao = self._buscar_instituicao(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.atualizarCursoInstituicao(instituicao.id, id_curso, data)

    def delete_curso(self, id_instituicao, id_curso):
        instituicao = self._buscar_instituicao(id_instituicao)
        if instituicao is None:
            return None
        return self.instituicaoEnsinoRepository.removerCursoInstituicao(instituicao.id, id_curso)
