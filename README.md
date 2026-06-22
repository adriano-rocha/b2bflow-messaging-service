# b2bflow Messaging Service

Script Python que lê contatos cadastrados no Supabase e envia mensagens personalizadas via WhatsApp usando a Z-API.

## Tecnologias

- Python 3
- Supabase (PostgreSQL)
- Z-API (WhatsApp)
- python-dotenv
- requests

## Setup da tabela no Supabase

Crie uma tabela chamada `contatos` com as seguintes colunas:

| Coluna | Tipo |
|---|---|
| id | int8 (auto) |
| created_at | timestamp (auto) |
| nome | text |
| telefone | text |

O campo `telefone` deve estar no formato internacional, sem espaços ou caracteres especiais.
Exemplo: `5511999999999`

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto baseado no `.env.example`:

```env
SUPABASE_URL=url_do_seu_projeto_supabase
SUPABASE_KEY=sua_secret_key_do_supabase
ZAPI_INSTANCE_ID=id_da_sua_instancia_zapi
ZAPI_TOKEN=token_da_sua_instancia_zapi
```

## Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/adriano-rocha/b2bflow-messaging-service.git
cd b2bflow-messaging-service

# 2. Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure o .env com suas credenciais

# 5. Execute
python main.py
```

## ⚠️ Observação sobre a Z-API

Este projeto utiliza uma instância trial da Z-API (válida por 3 dias).
Caso o trial expire antes da execução, será necessário:
1. Criar uma nova instância em https://www.z-api.io
2. Atualizar `ZAPI_INSTANCE_ID` e `ZAPI_TOKEN` no arquivo `.env`

O código foi desenvolvido e testado seguindo a documentação oficial da Z-API.