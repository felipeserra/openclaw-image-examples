# Exemplos de Geração de Imagens

Esta pasta contém scripts de exemplo para usar as APIs de geração de imagens no OpenClaw.

## pollinations_simple.py

Demonstra como usar a skill `image_generate` para gerar uma imagem a partir de um prompt de texto.

```bash
python pollinations_simple.py
```

**Pré-requisitos:** `POLLINATIONS_API_KEY` definida.

## unsplash_simple.py

Busca e baixa uma imagem do Unsplash com base em uma consulta.

```bash
python unsplash_simple.py "paisagem montanhosa"
```

**Pré-requisitos:** `UNSPLASH_ACCESS_KEY` definida.

## advanced_demo.py

Script completo que primeiro tenta gerar via Pollinations e, se falhar, busca no Unsplash. Se ambas falharem, cria um placeholder simples.

```bash
python advanced_demo.py "tema da imagem"
```

**Pré-requisitos:** Ambas as chaves definidas (ou pelo menos uma).

## Saída

As imagens geradas/baixadas são salvas na pasta `output/` no diretório raiz do repositório.
