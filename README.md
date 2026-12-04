# API REST - Controle de Estacionamento

**Grupo:** Equipe 06  
**Tema:** Controle de Entrada e Saída de Veículos (Estacionamento)  

**Integrantes:**
* wenderson arthur dutra oliveira
* luan carlos marques cutrim
* john deyvid oliveira siqueira
* victor alves ribeiro

---

## Descrição do Problema

Estacionamentos rotativos precisam registrar com precisão o fluxo de entrada e saída de veículos para evitar falhas no controle de vagas e erros na cobrança. Esta API REST resolve esse problema automatizando o cadastro de veículos no pátio, validando formatos de placa (Mercosul e antigo) e impedindo registros duplicados de veículos que ainda não saíram. Além disso, o sistema calcula automaticamente o valor a pagar na saída com base na regra de R$ 5,00 por hora iniciada e fornece um resumo financeiro em tempo real.

---

## Tecnologias usadas no projeto

* Python 3: linguagem de programação.
* Django: framework para desenvolvimento web.
* Django REST Framework: criação da API REST.
* SQLite: banco de dados utilizado no desenvolvimento.
* Git e GitHub: controle de versão e colaboração.
* Postman / Insomnia / Thunder Client: testes dos endpoints.

---

## Como Instalar e Rodar o Projeto

Siga os passos abaixo no terminal para executar a aplicação localmente:

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone <https://github.com/luancarlosoficial01/projeto_estacionamento_equipe_6/tree/main>
   cd <projeto_estacionamento_equipe_6-main>
   ```

2. **Crie e ative o ambiente virtual (`venv`):**
   ```bash
   python -m venv venv

   # No Windows (PowerShell/CMD/Vscode):
   venv\Scripts\activate

   # No Linux/Mac:
   source venv/bin/activate

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrations no banco de dados:**
   ```bash
   python manage.py migrate
   ```

5. **Comandos necessários (nessa ordem):**
   ```bash
   python manage.py makemigrations veículos
   python manage.py migrate
   ```

6. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```
   A API estará disponível em `http://127.0.0.1:8000/api/veiculos/`.

---

## Tabela de Endpoints

| Verbo | Rota | Descrição | Status de Sucesso / Erro |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/veiculos/` | Lista todos os veículos (aceita filtros `?tipo=` e `?no_patio=`) | `200 OK` |
| `POST` | `/api/veiculos/` | Registra a entrada de um novo veículo no pátio | `201 Created` / `400 Bad Request` |
| `GET` | `/api/veiculos/{id}/` | Exibe os detalhes de um veículo específico | `200 OK` / `404 Not Found` |
| `PUT` | `/api/veiculos/{id}/` | Atualiza todos os dados editáveis de um veículo | `200 OK` / `400 Bad Request` / `404 Not Found` |
| `PATCH` | `/api/veiculos/{id}/` | Atualiza parcialmente os dados de um veículo | `200 OK` / `400 Bad Request` / `404 Not Found` |
| `DELETE` | `/api/veiculos/{id}/` | Remove o registro de um veículo | `204 No Content` / `404 Not Found` |
| `POST` | `/api/veiculos/{id}/saida/` | Registra a saída do veículo e calcula o valor a pagar | `200 OK` / `404 Not Found` / `409 Conflict` |
| `GET` | `/api/veiculos/resumo/` | Retorna a quantidade de veículos no pátio e o total faturado | `200 OK` |

---

## Exemplos de Requisição e Resposta (JSON)

### 1. Criar Registro de Entrada (`POST /api/veiculos/`)

**Requisição:**
```json
{
    "placa": "ABC1D23",
    "modelo": "Onix",
    "cor": "Prata",
    "tipo": "carro"
}
```

**Resposta (`201 Created`):**
```json
{
    "id": 1,
    "placa": "ABC1D23",
    "modelo": "Onix",
    "cor": "Prata",
    "tipo": "carro",
    "hora_entrada": "2026-12-03T14:10:00-03:00",
    "hora_saida": null,
    "valor_pago": null
}
```

---

### 2. Listar Veículos (`GET /api/veiculos/?no_patio=true`)

**Requisição:**  
Sem corpo (Body vazio).

**Resposta (`200 OK`):**
```json
[
    {
        "id": 1,
        "placa": "ABC1D23",
        "modelo": "Onix",
        "cor": "Prata",
        "tipo": "carro",
        "hora_entrada": "2026-12-03T14:10:00-03:00",
        "hora_saida": null,
        "valor_pago": null
    }
]
```

---

### 3. Detalhar Veículo (`GET /api/veiculos/1/`)

**Requisição:**  
Sem corpo (Body vazio).

**Resposta (`200 OK`):**
```json
{
    "id": 1,
    "placa": "ABC1D23",
    "modelo": "Onix",
    "cor": "Prata",
    "tipo": "carro",
    "hora_entrada": "2026-12-03T14:10:00-03:00",
    "hora_saida": null,
    "valor_pago": null
}
```

---

### 4. Substituir Dados Completos (`PUT /api/veiculos/1/`)

**Requisição:**
```json
{
    "placa": "ABC1D23",
    "modelo": "Onix Plus",
    "cor": "Branco",
    "tipo": "carro"
}
```

**Resposta (`200 OK`):**
```json
{
    "id": 1,
    "placa": "ABC1D23",
    "modelo": "Onix Plus",
    "cor": "Branco",
    "tipo": "carro",
    "hora_entrada": "2026-12-03T14:10:00-03:00",
    "hora_saida": null,
    "valor_pago": null
}
```

---

### 5. Atualizar Parcialmente (`PATCH /api/veiculos/1/`)

**Requisição:**
```json
{
    "cor": "Preto"
}
```

**Resposta (`200 OK`):**
```json
{
    "id": 1,
    "placa": "ABC1D23",
    "modelo": "Onix Plus",
    "cor": "Preto",
    "tipo": "carro",
    "hora_entrada": "2026-12-03T14:10:00-03:00",
    "hora_saida": null,
    "valor_pago": null
}
```

---

### 6. Registrar Saída - Ação Extra (`POST /api/veiculos/1/saida/`)

**Requisição:**  
Sem corpo (Body vazio).

**Resposta (`200 OK`):**
```json
{
    "id": 1,
    "placa": "ABC1D23",
    "modelo": "Onix Plus",
    "cor": "Preto",
    "tipo": "carro",
    "hora_entrada": "2026-12-03T14:10:00-03:00",
    "hora_saida": "2026-12-03T15:35:00-03:00",
    "valor_pago": "10.00"
}
```

**Resposta em caso de saída repetida (`409 Conflict`):**
```json
{
    "erro": "A saida deste veiculo ja foi registrada anteriormente."
}
```

---

### 7. Remover Veículo (`DELETE /api/veiculos/1/`)

**Requisição:**  
Sem corpo (Body vazio).

**Resposta (`204 No Content`):**  
Sem conteúdo retornado no corpo da resposta.

---

## Evidências de Testes

Capturas de tela dos testes realizados nos endpoints (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`)
👉 **[prints dos testes](./prints/)**
