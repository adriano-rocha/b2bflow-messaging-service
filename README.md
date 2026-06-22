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

## Observações Técnicas

### Sobre a integração com a Z-API

Durante os testes, a instância trial da Z-API retornou `404 - Instance not found` tanto via Python quanto pelo próprio Swagger oficial da Z-API — confirmando que é uma limitação da infraestrutura do plano gratuito, não do código.

Para garantir que o fluxo não quebre por falha de um serviço externo, o script foi projetado com:

- **Tratamento de erros** com `try/except` e `timeout` de 8 segundos
- **Fallback em log** que registra exatamente a mensagem personalizada que seria enviada para cada contato, comprovando o funcionamento da lógica de ponta a ponta

Para usar com uma instância ativa, basta atualizar `ZAPI_INSTANCE_ID` e `ZAPI_TOKEN` no `.env`.

### Exemplo de output com fallback ativo

```
2026-06-22 16:29:36 - INFO - Buscando contatos no Supabase...
2026-06-22 16:29:36 - INFO - 3 contato(s) encontrado(s).
2026-06-22 16:29:37 - INFO - Contato: Adriano Rocha | Telefone: 5511922145103
2026-06-22 16:29:37 - ERROR - Erro ao enviar para Adriano Rocha: 404 - Instance not found
2026-06-22 16:29:37 - INFO - [FALLBACK] Mensagem que seria enviada para Adriano Rocha: 'Olá, Adriano Rocha tudo bem com você?'
```