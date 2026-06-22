import os
import logging
from dotenv import load_dotenv
from supabase import create_client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def buscar_contatos():
    response = supabase.table("contatos").select("*").execute()
    return response.data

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

if __name__ == "__main__":
    main()