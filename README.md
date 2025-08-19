# API CRUD Simples com Flask

Este é um projeto simples que demonstra uma API RESTful para operações CRUD (Create, Read, Update, Delete) de usuários, utilizando Flask. Os dados são armazenados em memória enquanto a aplicação está em execução.

## Como Executar

### Pré-requisitos

-   Python 3.x
-   pip

### Instalação

1.  Clone este repositório ou baixe os arquivos.
2.  Navegue até a pasta do projeto e instale as dependências:
    ```bash
    pip install Flask
    ```

### Execução

Para iniciar o servidor de desenvolvimento, execute o seguinte comando no seu terminal:

```bash
python app.py
```

O servidor estará disponível em `http://127.0.0.1:5000`.

## Endpoints da API

A seguir estão os endpoints disponíveis na API.

---

### 1. Criar Usuário

-   **Método:** `POST`
-   **URL:** `/user`
-   **Descrição:** Cria um novo usuário.
-   **Corpo da Requisição (JSON):**
    ```json
    {
        "nome": "Maria Silva",
        "idade": 30,
        "sexo": "Feminino",
        "email": "maria.silva@example.com"
    }
    ```
-   **Resposta de Sucesso (201 Created):**
    ```json
    {
        "id": 1,
        "nome": "Maria Silva",
        "idade": 30,
        "sexo": "Feminino",
        "email": "maria.silva@example.com"
    }
    ```

---

### 2. Obter Usuário por ID

-   **Método:** `GET`
-   **URL:** `/user/<id>`
-   **Descrição:** Retorna os detalhes de um usuário específico.
-   **Resposta de Sucesso (200 OK):**
    ```json
    {
        "id": 1,
        "nome": "Maria Silva",
        "idade": 30,
        "sexo": "Feminino",
        "email": "maria.silva@example.com"
    }
    ```
-   **Resposta de Erro (404 Not Found):**
    ```json
    {
        "mensagem": "Usuário não encontrado"
    }
    ```

---

### 3. Atualizar Usuário

-   **Método:** `PUT`
-   **URL:** `/user/<id>`
-   **Descrição:** Atualiza os dados de um usuário existente.
-   **Corpo da Requisição (JSON):**
    ```json
    {
        "nome": "Maria da Silva Sauro",
        "idade": 32,
        "sexo": "Feminino",
        "email": "maria.sauro@example.com"
    }
    ```
-   **Resposta de Sucesso (200 OK):**
    ```json
    {
        "id": 1,
        "nome": "Maria da Silva Sauro",
        "idade": 32,
        "sexo": "Feminino",
        "email": "maria.sauro@example.com"
    }
    ```

---

### 4. Deletar Usuário

-   **Método:** `DELETE`
-   **URL:** `/user/<id>`
-   **Descrição:** Remove um usuário do sistema.
-   **Resposta de Sucesso (200 OK):**
    ```json
    {
        "mensagem": "Usuário deletado"
    }
    ```