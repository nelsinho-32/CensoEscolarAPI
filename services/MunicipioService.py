from repositories.MunicipioRepository import MunicipioRepository


class MunicipioService():
    def __init__(self):
        self.municipioRepository = MunicipioRepository()

    def get_resumo(self, id):
        municipio = self.municipioRepository.getMunicipio(id)
        co_municipio = municipio.co_municipio if municipio is not None else id
        resumo = self.municipioRepository.getResumoByCoMunicipio(co_municipio)
        if municipio is None and resumo["qt_instituicao_ensino"] == 0:
            return None
        return resumo
