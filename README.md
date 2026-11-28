# FastAPI Zero

Projeto inicial de uma API REST com FastAPI. 

## Requisitos

- Python 3.14 ou superior (versão 3.x)
- Poetry

## Instalação

Na raiz do projeto, instale as dependências:

```bash
poetry install
```

## Executar a aplicação

```bash
poetry run task run
```

A API ficará disponível em <http://127.0.0.1:8000>. A documentação interativa
do FastAPI está em <http://127.0.0.1:8000/docs>.

## Testes

Execute os testes e a verificação de lint com:

```bash
poetry run task test
```

Após a execução bem-sucedida, o relatório HTML de cobertura é gerado em
`htmlcov/index.html`.