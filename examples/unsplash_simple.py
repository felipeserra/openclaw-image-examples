#!/usr/bin/env python3
"""
Exemplo simples de uso da API do Unsplash para buscar e baixar uma imagem.

Este script demonstra como utilizar a chave de acesso UNSPLASH_ACCESS_KEY para
buscar uma foto relacionada a um tema e salvar localmente.
"""

import os
import sys
import requests
from pathlib import Path
from datetime import datetime

def main():
    # Lê a chave do Unsplash do ambiente
    access_key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not access_key:
        print("Erro: a variável de ambiente UNSPLASH_ACCESS_KEY não está definida.")
        print("Configure conforme SETUP.md")
        sys.exit(1)

    # Tema de busca (pode ser passado como argumento)
    query = "nature"
    if len(sys.argv) > 1:
        query = sys.argv[1]

    print(f"Buscando imagem no Unsplash para: '{query}'")

    # 1. Buscar fotos
    search_url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {access_key}"}
    params = {
        "query": query,
        "per_page": 1,
        "orientation": "landscape"
    }

    try:
        resp = requests.get(search_url, headers=headers, params=params, timeout=15)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        print(f"Falha na busca de imagens: {e}")
        sys.exit(1)
    except ValueError:
        print("Resposta inválida do Unsplash (não é JSON)")
        sys.exit(1)

    if not data.get("results"):
        print(f"Nenhuma imagem encontrada para '{query}'.")
        sys.exit(0)

    photo = data["results"][0]
    image_url = photo["urls"]["regular"]
    alt_description = photo.get("alt_description") or "Sem descrição"
    author_name = photo["user"]["name"]
    author_username = photo["user"]["username"]

    print(f"Imagem selecionada: {alt_description}")
    print(f"Autor: {author_name} (@{author_username})")

    # 2. Baixar a imagem
    try:
        img_resp = requests.get(image_url, timeout=30)
        img_resp.raise_for_status()
    except requests.RequestException as e:
        print(f"Falha ao baixar a imagem: {e}")
        sys.exit(1)

    # 3. Salvar em disco
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    # Determinar extensão a partir do Content-Type
    content_type = img_resp.headers.get("Content-Type", "")
    ext = ".jpg"
    if "png" in content_type:
        ext = ".png"
    elif "webp" in content_type:
        ext = ".webp"

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_query = "".join(c if c.isalnum() else "_" for c in query)[:30]
    filename = f"unsplash_{safe_query}_{timestamp}{ext}"
    out_path = output_dir / filename

    try:
        out_path.write_bytes(img_resp.content)
        print(f"Imagem salva em: {out_path}")
        print("Atribuição: Certifique-se de creditar o autor conforme a licença Unsplash.")
    except OSError as e:
        print(f"Erro ao salvar arquivo: {e}")
        sys.exit(1)

    return 0

if __name__ == "__main__":
    sys.exit(main())
