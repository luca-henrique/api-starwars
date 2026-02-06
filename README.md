# Star Wars API Proxy

API Proxy para a Star Wars API (SWAPI) desenvolvida com FastAPI, focada em performance e pronta para deploy no Google Cloud Run.

## Tecnologias

- **Python 3.10+**
- **FastAPI**: Framework web moderno e rápido.
- **Httpx**: Cliente HTTP assíncrono.
- **Cachetools**: Cache em memória (TTL).
- **Pydantic V2**: Validação de dados.
- **Docker**: Containerização.

## Funcionalidades

- **Proxy Transparente**: Consulta a SWAPI (/people).
- **Cache**: Evita chamadas repetidas à API externa (TTL de 5 minutos).
- **Ordenação Local**: Suporte a ordenação por campos (ex: `name`, `height`) na página atual.
- **Autenticação**: Validação via Header `X-API-KEY`.

## Recursos Disponíveis

A API oferece acesso aos seguintes recursos do universo Star Wars:

- **Personagens** (`/people`): Buscar listagem de personagens.
- **Filmes** (`/films`): Buscar listagem de filmes.
- **Planetas** (`/planets`): Buscar listagem de planetas.
- **Naves** (`/starships`): Buscar listagem de naves estelares.

Todos os recursos suportam paginação (`page`), busca (`search`) e ordenação (`sort_by`).

## Como Rodar

### Pré-requisitos

- Python 3.10+
- Docker (Opcional)

### 1. Configuração Local

1.  Clone o repositório e entre na pasta:

    ```bash
    cd teste-tecnico-python-fast-api
    ```

2.  Crie e ative um ambiente virtual:

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # Linux/Mac
    # venv\Scripts\activate   # Windows
    ```

3.  Instale as dependências:

    ```bash
    python3 -m pip install -r requirements.txt
    ```

4.  Crie um arquivo `.env` (opcional, defaults usados se omitido):

    ```bash
    echo "API_KEY=mysecretapikey" > .env
    ```

5.  Rode a aplicação:
    ```bash
    uvicorn app.main:app --reload
    ```
    Acesse a documentação automática em: [http://localhost:8000/docs](http://localhost:8000/docs)

### 2. Rodando com Docker

1.  Construa a imagem:

    ```bash
    docker build -t swapi-proxy .
    ```

2.  Rode o container:
    ```bash
    docker run -p 8080:8080 -e API_KEY=mysecretapikey swapi-proxy
    ```
    Acesse em: [http://localhost:8080/api/v1/people](http://localhost:8080/api/v1/people)

### 3. Testes

Para rodar os testes unitários:

```bash
# Instale dependências de teste se necessário (já inclusas no requirements.txt)
python3 -m pytest tests/
```

## Exemplo de Uso

**Requisição (cURL):**

```bash
curl -X 'GET' \
  'http://localhost:8000/api/v1/people?page=1&sort_by=name&order=asc' \
  -H 'accept: application/json' \
  -H 'X-API-KEY: mysecretapikey'
```
