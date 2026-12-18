# 🏋️ Workout API

API REST assíncrona desenvolvida com **FastAPI**, **SQLAlchemy (`AsyncSession`)**, **Pydantic v2** e **PostgreSQL** (com suporte a ambiente Docker e gerenciamento via **Poetry**), voltada ao cadastro e consulta de **atletas**, **categorias** e **centros de treinamento**.

## 🛠️ Tecnologias e Ferramentas

- **Linguagem:** Python 3.13
- **Framework Web:** FastAPI
- **Gerenciador de Dependências:** Poetry
- **Servidor ASGI:** Uvicorn
- **Banco de Dados:** PostgreSQL (`postgresql+asyncpg`) / SQLAlchemy Async ORM
- **Validação de Dados:** Pydantic v2 (`pydantic-settings`)
- **Concorrência ORM:** `greenlet`

## 📂 Estrutura do Projeto

```text
workout_api/
├── atleta/
│   ├── controller.py      # Rotas CRUD de atletas
│   ├── models.py          # AtletaModel
│   └── schemas.py         # AtletaIn, AtletaOut, AtletaUpdate
├── categoria/
│   ├── controller.py      # Rotas CRUD de categorias
│   ├── models.py          # CategoriaModel
│   └── schemas.py         # CategoriaIn, CategoriaOut
├── centro/
│   ├── controller.py      # Rotas CRUD de centros de treinamento
│   ├── models.py          # CentroModel
│   └── schemas.py         # CentroIn, CentroOut, CentroAtleta
├── configs/
│   ├── database.py        # Engine assíncrona e get_session
│   └── settings.py        # Configurações via BaseSettings (DB_URL)
├── contrib/
│   ├── models.py          # BaseModel (UUID)
│   ├── schemas.py         # BaseSchema e OutMixin
│   └── repository/
│       └── dependencies.py # DatabaseDependency
├── main.py                # Instância FastAPI e registro de rotas
├── models.py              # Importações agregadoras dos models
└── routers.py             # Agregador de routers (/atletas, /categorias, /centrostreinamento)
```

## 🚀 Como Executar Localmente
### 1. Instalar dependências com Poetry
```
poetry install
```

### 2. Configurar variáveis de ambiente
Defina `DB_URL` (padrão em `settings.py`: `postgresql+asyncpg://workout:workout@localhost/workout`).

### 3. Subir a API
```
poetry run uvicorn workout_api.main:app --reload
```

## 📑 Documentação Interativa
* **Swagger UI:** http://127.0.0.1:8000/docs

* **ReDoc:** http://127.0.0.1:8000/redoc

## 📌 Endpoints Principais
* `/atletas` — Criar, listar, buscar por ID, atualizar (`PATCH`) e remover atletas (`409` em CPF duplicado).

* `/categorias` — Criar, listar, buscar por ID e remover categorias.

* `/centrostreinamento` — Criar, listar, buscar por ID e remover centros de treinamento.