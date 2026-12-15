from flask import Flask, request

from models.instituicaoensino import InstituicaoEnsino
from models.usuario import Usuario
from helpers.file.json import read, write

app = Flask(__name__)


def listarInstituicoes():
    dataset = read("instituicoes.json")
    return [
        InstituicaoEnsino(
            int(row["id"]),
            row["no_entidade"],
            row["co_entidade"],
            row["qt_mat_bas"]
        )
        for row in dataset
    ]


def salvarInstituicoes(instituicoes):
    dataset = [instituicao.toDict() for instituicao in instituicoes]
    write("instituicoes.json", dataset)


def listarUsuarios():
    dataset = read("usuarios.json")
    return [
        Usuario(
            int(row["id"]),
            row["nome"],
            row["cpf"],
            row.get("nascimento"),
            row.get("email")
        )
        for row in dataset
    ]


def salvarUsuarios(usuarios):
    dataset = [usuario.toDict() for usuario in usuarios]
    write("usuarios.json", dataset)


@app.route("/")
def index():
    return {"versao": "0.0.1"}, 200


@app.route("/health")
def health():
    return {"health": "ok"}, 200


@app.get("/instituicoesensino")
def getAllInstituicoes():
    instituicoes = listarInstituicoes()
    coEntidade = request.args.get("co_entidade")

    if coEntidade is not None:
        return [
            instituicao.toDict()
            for instituicao in instituicoes
            if str(instituicao.co_entidade) == str(coEntidade)
        ], 200

    return [instituicao.toDict() for instituicao in instituicoes], 200


@app.get("/instituicoesensino/<int:id>")
def getByIdInstituicoes(id):
    instituicoes = listarInstituicoes()
    for instituicao in instituicoes:
        if instituicao.id == id:
            return instituicao.toDict(), 200
    return {"mensagem": "Instituição de ensino não encontrada"}, 404


@app.post("/instituicoesensino")
def postInstituicoes():
    data = request.get_json()
    if not data:
        return {"erro": "Dados não enviados"}, 400

    no_entidade = data.get("no_entidade")
    co_entidade = data.get("co_entidade")
    qt_mat_bas = data.get("qt_mat_bas")

    if no_entidade is None or co_entidade is None or qt_mat_bas is None:
        return {"erro": "Informe no_entidade, co_entidade e qt_mat_bas"}, 400

    instituicoes = listarInstituicoes()
    novoId = max(instituicao.id for instituicao in instituicoes) + 1 if instituicoes else 1

    novaInstituicao = InstituicaoEnsino(novoId, no_entidade, co_entidade, qt_mat_bas)
    instituicoes.append(novaInstituicao)
    salvarInstituicoes(instituicoes)

    return novaInstituicao.toDict(), 201


@app.put("/instituicoesensino/<int:id>")
def putInstituicoes(id):
    instituicoes = listarInstituicoes()
    instituicaoEncontrada = None
    for instituicao in instituicoes:
        if instituicao.id == id:
            instituicaoEncontrada = instituicao
            break

    if instituicaoEncontrada is None:
        return {"mensagem": "Instituição de ensino não encontrada"}, 404

    data = request.get_json()
    if not data:
        return {"erro": "Dados não enviados"}, 400

    no_entidade = data.get("no_entidade")
    co_entidade = data.get("co_entidade")
    qt_mat_bas = data.get("qt_mat_bas")

    if no_entidade is None or co_entidade is None or qt_mat_bas is None:
        return {"erro": "Informe no_entidade, co_entidade e qt_mat_bas"}, 400

    instituicaoEncontrada.no_entidade = no_entidade
    instituicaoEncontrada.co_entidade = co_entidade
    instituicaoEncontrada.qt_mat_bas = qt_mat_bas
    salvarInstituicoes(instituicoes)

    return instituicaoEncontrada.toDict(), 200


@app.delete("/instituicoesensino/<int:id>")
def deleteInstituicoes(id):
    instituicoes = listarInstituicoes()
    instituicaoEncontrada = None
    for instituicao in instituicoes:
        if instituicao.id == id:
            instituicaoEncontrada = instituicao
            break

    if instituicaoEncontrada is None:
        return {"mensagem": "Instituição de ensino não encontrada"}, 404

    instituicoes.remove(instituicaoEncontrada)
    salvarInstituicoes(instituicoes)

    return {"mensagem": "Instituição excluída com sucesso"}, 200


@app.get("/usuarios")
def getAllUsuarios():
    usuarios = listarUsuarios()
    return [usuario.toDict() for usuario in usuarios], 200


@app.get("/usuarios/<int:id>")
def getByIdUsuario(id):
    usuarios = listarUsuarios()
    for usuario in usuarios:
        if usuario.id == id:
            return usuario.toDict(), 200
    return {"mensagem": "Usuário não encontrado"}, 404


@app.post("/usuarios")
def postUsuario():
    data = request.get_json()
    if not data:
        return {"erro": "Dados não enviados"}, 400

    nome = data.get("nome")
    cpf = data.get("cpf")
    nascimento = data.get("nascimento")
    email = data.get("email")

    if nome is None or cpf is None:
        return {"erro": "Informe nome e cpf"}, 400

    usuarios = listarUsuarios()
    novoId = max(usuario.id for usuario in usuarios) + 1 if usuarios else 1

    novoUsuario = Usuario(novoId, nome, cpf, nascimento, email)
    usuarios.append(novoUsuario)
    salvarUsuarios(usuarios)

    return novoUsuario.toDict(), 201


@app.put("/usuarios/<int:id>")
def putUsuario(id):
    usuarios = listarUsuarios()
    usuarioEncontrado = None
    for usuario in usuarios:
        if usuario.id == id:
            usuarioEncontrado = usuario
            break

    if usuarioEncontrado is None:
        return {"mensagem": "Usuário não encontrado"}, 404

    data = request.get_json()
    if not data:
        return {"erro": "Dados não enviados"}, 400

    nome = data.get("nome")
    cpf = data.get("cpf")
    nascimento = data.get("nascimento")
    email = data.get("email")

    if nome is None or cpf is None:
        return {"erro": "Informe nome e cpf"}, 400

    usuarioEncontrado.nome = nome
    usuarioEncontrado.cpf = cpf
    usuarioEncontrado.nascimento = nascimento
    usuarioEncontrado.email = email
    salvarUsuarios(usuarios)

    return usuarioEncontrado.toDict(), 200


@app.delete("/usuarios/<int:id>")
def deleteUsuario(id):
    usuarios = listarUsuarios()
    usuarioEncontrado = None
    for usuario in usuarios:
        if usuario.id == id:
            usuarioEncontrado = usuario
            break

    if usuarioEncontrado is None:
        return {"mensagem": "Usuário não encontrado"}, 404

    usuarios.remove(usuarioEncontrado)
    salvarUsuarios(usuarios)

    return {"mensagem": "Usuário excluído com sucesso"}, 200


def main(arg=[]):
    app.run(debug=True)


if __name__ == '__main__':
    main()
