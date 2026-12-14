CREATE TABLE IF NOT EXISTS tb_instituicao_ensino (
    id SERIAL PRIMARY KEY,
    no_entidade VARCHAR(255) NOT NULL,
    co_entidade VARCHAR(20) NOT NULL UNIQUE,
    no_uf VARCHAR(255) NOT NULL,
    sg_uf CHAR(2) NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio VARCHAR(255) NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL DEFAULT 0,
    qt_mat_inf INTEGER NOT NULL DEFAULT 0,
    qt_mat_fund INTEGER NOT NULL DEFAULT 0,
    qt_mat_med INTEGER NOT NULL DEFAULT 0,
    qt_mat_prof INTEGER NOT NULL DEFAULT 0,
    qt_mat_eja INTEGER NOT NULL DEFAULT 0,
    qt_mat_esp INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);

CREATE TABLE IF NOT EXISTS tb_usuario (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    nascimento DATE,
    email VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS tb_curso_tecnico (
    id SERIAL PRIMARY KEY,
    co_curso INTEGER NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    codigo_area INTEGER,
    nome_area VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS tb_instituicao_curso (
    id SERIAL PRIMARY KEY,
    instituicao_ensino_id INTEGER NOT NULL REFERENCES tb_instituicao_ensino(id),
    curso_id INTEGER NOT NULL REFERENCES tb_curso_tecnico(id),
    ano_censo INTEGER NOT NULL,
    quantidade_cursos INTEGER DEFAULT 0,
    quantidade_matriculas INTEGER DEFAULT 0,
    CONSTRAINT uk_instituicao_curso UNIQUE (instituicao_ensino_id, curso_id, ano_censo)
);

CREATE INDEX IF NOT EXISTS ix_instituicao_co_entidade ON tb_instituicao_ensino (co_entidade);
CREATE INDEX IF NOT EXISTS ix_instituicao_co_uf ON tb_instituicao_ensino (co_uf);
CREATE INDEX IF NOT EXISTS ix_instituicao_co_municipio ON tb_instituicao_ensino (co_municipio);
CREATE INDEX IF NOT EXISTS ix_instituicao_curso_ie_id ON tb_instituicao_curso (instituicao_ensino_id);
CREATE INDEX IF NOT EXISTS ix_instituicao_curso_curso_id ON tb_instituicao_curso (curso_id);
