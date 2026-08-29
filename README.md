# wsBackend-FabricaDeSoftware26.2

# Fábrica de Software — Projeto Django (Autores e Livros)

API desenvolvida em Django REST Framework para gerenciamento de Autores e Livros, com relacionamento entre entidades e integração com a API pública da Open Library para busca de livros por ISBN.

## Tecnologias utilizadas

- Python 3.12
- Django 6.1
- Django REST Framework
- SQLite (banco de dados padrão)
- Requests (para consumo de API externa)

## Pré-requisitos

- Python 3.x instalado
- pip instalado

## Como rodar o projeto

1. Clone o repositório:
```bash
git clone https://github.com/ruanxanel/wsBackend-FabricaDeSoftware26.2.git
cd wsBackend-FabricaDeSoftware26.2
```

2. Crie e ative um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Aplique as migrations do banco de dados:
```bash
python3 manage.py migrate
```

5. Rode o servidor de desenvolvimento:
```bash
python3 manage.py runserver
```

6. Acesse a API navegável no navegador:
http://127.0.0.1:8000/

## Documentação da API (Swagger)

O projeto conta com documentação interativa gerada automaticamente via `drf-spectacular`, onde é possível visualizar e testar todos os endpoints diretamente pelo navegador.

Acesse em: http://127.0.0.1:8000/api/docs/


## Endpoints disponíveis

### Autores
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/autores/` | Lista todos os autores |
| POST | `/api/autores/` | Cria um novo autor |
| GET | `/api/autores/<id>/` | Detalha um autor específico |
| PUT/PATCH | `/api/autores/<id>/` | Atualiza um autor |
| DELETE | `/api/autores/<id>/` | Remove um autor (bloqueado se houver livros vinculados) |

### Livros
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/livros/` | Lista todos os livros |
| POST | `/api/livros/` | Cria um novo livro |
| GET | `/api/livros/<id>/` | Detalha um livro específico |
| PUT/PATCH | `/api/livros/<id>/` | Atualiza um livro |
| DELETE | `/api/livros/<id>/` | Remove um livro |

### Busca externa (Open Library)
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/livros/buscar_externo/?isbn=<isbn>` | Busca dados de um livro na Open Library pelo ISBN |

## Regras de negócio

- Um Livro está sempre vinculado a um Autor (relação de chave estrangeira).
- Não é possível excluir um Autor que possua Livros vinculados a ele — a API retorna erro `400 Bad Request` com uma mensagem explicativa.
- A busca externa trata três cenários: ISBN não informado (`400`), livro não encontrado (`404`) e erro de conexão com a API externa (`500`).