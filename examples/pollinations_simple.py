#!/usr/bin/env python3
"""
Exemplo simples de uso da skill image_generate para gerar uma imagem via Pollinations AI.

Este script demonstra como importar e utilizar a função generate_image diretamente.
"""

import sys
import os
from pathlib import Path

# Adiciona o diretório da skill image_generate ao path
SKILL_DIR = Path.home() / ".openclaw" / "skills" / "image_generate"
if SKILL_DIR.exists():
    sys.path.insert(0, str(SKILL_DIR))
else:
    print(f"Erro: skill directory não encontrado em {SKILL_DIR}")
    sys.exit(1)

# Importa a função generate_image da skill
try:
    from image_generate import generate_image
except ImportError as e:
    print(f"Falha ao importar generate_image: {e}")
    print("Verifique se a skill image_generate está instalada corretamente.")
    sys.exit(1)

def main():
    # Prompt de exemplo
    prompt = "Um gato espacial usando um capacete futurista, estilo realista"

    # Diretório de saída
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    # Gera nome de arquivo com timestamp
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = output_dir / f"pollinations_{timestamp}.jpg"

    print(f"Gerando imagem para o prompt: {prompt}")
    print(f"Tamanho: 1024x1024 (padrão)")

    try:
        saved_path = generate_image(
            prompt=prompt,
            out=str(out_path),
            width=1024,
            height=1024,
            model=os.getenv("POLLINATIONS_MODEL", "grok-imagine")
        )
        print(f"Imagem salva em: {saved_path}")
        return 0
    except Exception as e:
        print(f"Erro na geração da imagem: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
