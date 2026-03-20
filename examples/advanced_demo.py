#!/usr/bin/env python3
"""
Demonstração avançada: gera ou busca uma imagem com fallback.

1. Tenta gerar uma imagem via Pollinations AI (usando a skill image_generate).
2. Se a geração falhar, busca uma imagem do Unsplash.

Uso: python advanced_demo.py "tema da imagem"
"""

import sys
import os
import requests
from pathlib import Path
from datetime import datetime

# Configuração inicial
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

# Adiciona a skill image_generate ao path
SKILL_DIR = Path.home() / ".openclaw" / "skills" / "image_generate"
if SKILL_DIR.exists():
    sys.path.insert(0, str(SKILL_DIR))

def generate_pollinations(prompt: str) -> Path | None:
    """Tenta gerar uma imagem via Pollinations. Retorna Path se sucesso, None caso contrário."""
    try:
        from image_generate import generate_image
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = output_dir / f"advanced_pollinations_{timestamp}.jpg"
        print(f"[Pollinations] Tentando gerar: {prompt}")
        saved = generate_image(
            prompt=prompt,
            out=str(out_path),
            width=1024,
            height=1024,
            model=os.getenv("POLLINATIONS_MODEL", "grok-imagine")
        )
        print(f"[Pollinations] Imagem gerada com sucesso: {saved}")
        return Path(saved)
    except Exception as e:
        print(f"[Pollinations] Falha: {e}")
        return None

def fetch_unsplash(query: str) -> Path | None:
    """Busca uma imagem no Unsplash. Retorna Path se sucesso, None caso contrário."""
    access_key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not access_key:
        print("[Unsplash] UNSPLASH_ACCESS_KEY não definida.")
        return None

    try:
        search_url = "https://api.unsplash.com/search/photos"
        headers = {"Authorization": f"Client-ID {access_key}"}
        params = {"query": query, "per_page": 1, "orientation": "landscape"}
        resp = requests.get(search_url, headers=headers, params=params, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        if not data.get("results"):
            print("[Unsplash] Nenhuma imagem encontrada.")
            return None
        photo = data["results"][0]
        image_url = photo["urls"]["regular"]
        img_resp = requests.get(image_url, timeout=30)
        img_resp.raise_for_status()
        # Salvar
        content_type = img_resp.headers.get("Content-Type", "")
        ext = ".jpg" if "jpeg" in content_type else ".png" if "png" in content_type else ".jpg"
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_query = "".join(c if c.isalnum() else "_" for c in query)[:30]
        out_path = output_dir / f"advanced_unsplash_{safe_query}_{timestamp}{ext}"
        out_path.write_bytes(img_resp.content)
        print(f"[Unsplash] Imagem baixada: {out_path}")
        return out_path
    except Exception as e:
        print(f"[Unsplash] Falha: {e}")
        return None

def main():
    # Prompt / query
    if len(sys.argv) < 2:
        prompt = "Um gato espacial usando um capacete futurista, estilo realista"
        query = "space cat"
        print(f"Nenhum argumento fornecido. Usando padrão: '{prompt}'")
    else:
        prompt = sys.argv[1]
        query = sys.argv[1]

    print("=== Demo Avançado de Geração de Imagem ===")
    print(f"Tema: {prompt}\n")

    # 1. Tentar Pollinations
    result = generate_pollinations(prompt)
    if result:
        print(f"\nImagem final obtida via Pollinations: {result}")
        return 0

    # 2. Fallback para Unsplash
    print("\nPollinations falhou. Tentando Unsplash...")
    result = fetch_unsplash(query)
    if result:
        print(f"\nImagem final obtida via Unsplash: {result}")
        return 0

    print("\nNenhuma fonte produziu uma imagem. Criando placeholder...")
    # 3. Placeholder simples usando Pillow
    try:
        from PIL import Image, ImageDraw, ImageFont
        width, height = 1024, 512
        img = Image.new("RGB", (width, height), color="#0077B5")
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        except:
            font = ImageFont.load_default()
        text = prompt[:40]
        bbox = draw.textbbox((0,0), text, font=font)
        text_width = bbox[2]-bbox[0]
        text_height = bbox[3]-bbox[1]
        position = ((width - text_width)//2, (height - text_height)//2)
        draw.text(position, text, fill="white", font=font)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        placeholder_path = output_dir / f"placeholder_{timestamp}.jpg"
        img.save(placeholder_path, "JPEG")
        print(f"Placeholder criado: {placeholder_path}")
    except Exception as e:
        print(f"Falha ao criar placeholder: {e}")
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())
