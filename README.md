# API Bancária Assíncrona com FastAPI

Este projeto é uma API bancária assíncrona desenvolvida com FastAPI, criada durante o curso "Criando sua API Bancária Assíncrona com FastAPI" da DIO em parceria com a Luizalabs. O foco é no back-end com Python, utilizando conceitos de microsserviços para operações bancárias como criação de contas, autenticação e transações (saques e depósitos).

## Descrição

A API de Transações é um microsserviço para registro de transações em contas correntes. Ela permite operações como criação de contas, listagem de contas, listagem de transações por conta e criação de transações de saque e depósito.

## Funcionalidades

### Conta
- Criar contas
- Listar contas
- Listar transações de uma conta pelo ID

### Transação
- Criar transações (saque e depósito)

### Autenticação
- Operações de autenticação (login, etc.)

## Tecnologias Utilizadas

- **FastAPI**: Framework web assíncrono para construção de APIs REST.
- **Uvicorn**: Servidor ASGI para executar a aplicação FastAPI.
- **Databases**: Biblioteca para interações assíncronas com bancos de dados (suporte a SQLite e PostgreSQL).
- **PyJWT**: Para autenticação baseada em tokens JWT.
- **psycopg2-binary**: Driver PostgreSQL para Python.
- **Pydantic Settings**: Para gerenciamento de configurações.
- **Alembic**: Para migrações de banco de dados.
- **Ruff**: Ferramenta de linting e formatação de código.

## Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/banco-fastapi.git
   cd banco-fastapi
   ```

2. Instale as dependências usando Poetry:
   ```bash
   poetry install
   ```

3. Configure o banco de dados:
   - Para desenvolvimento, o projeto usa SQLite por padrão.
   - Para produção, configure PostgreSQL nas configurações.

## Como Executar

1. Ative o ambiente virtual:
   ```bash
   poetry shell
   ```

2. Execute as migrações do banco de dados:
   ```bash
   alembic upgrade head
   ```

3. Inicie o servidor:
   ```bash
   uvicorn src.main:app --reload
   ```

4. Acesse a documentação da API em: `http://localhost:8000/docs`

## Estrutura do Projeto

```
banco-fastapi/
├── alembic.ini                 # Configuração do Alembic para migrações
├── pyproject.toml              # Configurações do Poetry e dependências
├── migrations/                 # Migrações do banco de dados
│   └── versions/
├── src/
│   ├── config.py               # Configurações da aplicação
│   ├── database.py             # Conexão e configuração do banco de dados
│   ├── exceptions.py           # Exceções customizadas
│   ├── main.py                 # Ponto de entrada da aplicação FastAPI
│   ├── security.py             # Utilitários de segurança (JWT, etc.)
│   ├── controllers/            # Controladores/Rotas da API
│   │   ├── auth.py
│   │   ├── conta.py
│   │   └── transacao.py
│   ├── models/                 # Modelos de dados (SQLAlchemy)
│   │   ├── conta.py
│   │   └── transacao.py
│   ├── schemas/                # Schemas Pydantic para validação
│   │   ├── auth.py
│   │   ├── conta.py
│   │   └── transacao.py
│   ├── services/               # Lógica de negócio
│   │   ├── conta.py
│   │   └── transacao.py
│   └── views/                  # Views (se aplicável)
│       ├── auth.py
│       ├── conta.py
│       └── transacao.py
```

## Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## Licença

Este projeto é para fins educacionais e não possui licença específica.