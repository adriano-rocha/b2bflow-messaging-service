import os
import logging
from dotenv import load_dotenv
import requests
from supabase import create_client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def buscar_contatos():
    response = supabase.table("contatos").select("*").execute()
    return response.data

def enviar_mensagem(telefone, nome):
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"
    
    payload = {
        "phone": telefone,
        "message": f"Olá, {nome} tudo bem com você?"
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        logging.info(f"Mensagem enviada com sucesso para {nome} ({telefone})")
    else:
        logging.error(f"Erro ao enviar para {nome} ({telefone}): {response.status_code} - {response.text}")

def main():
    logging.info("Buscando contatos no Supabase...")
    contatos = buscar_contatos()
    
    if not contatos:
        logging.warning("Nenhum contato encontrado na tabela.")
        return

    logging.info(f"{len(contatos)} contato(s) encontrado(s).")
    
    for contato in contatos:
        nome = contato["nome"]
        telefone = contato["telefone"]
        logging.info(f"Contato: {nome} | Telefone: {telefone}")
        enviar_mensagem(telefone, nome)

if __name__ == "__main__":
    main()