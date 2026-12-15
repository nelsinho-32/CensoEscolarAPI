class Usuario():
    def __init__(self, id, nome, cpf, nascimento, email):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.nascimento = nascimento
        self.email = email

    def toDict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "cpf": self.cpf,
            "nascimento": self.nascimento,
            "email": self.email
        }
