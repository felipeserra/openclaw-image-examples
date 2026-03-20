# OpenClaw Image Generation Examples

Este repositório contém exemplos de código e artigos sobre como gerar imagens no ecossistema OpenClaw usando as ferramentas disponíveis.

## Ferramentas Disponíveis

- **Pollinations AI**: Geração de imagens a partir de prompts de texto via API.
- **Unsplash**: Busca e download de imagens de estoque (via API).
- **Skill image_generate**: Wrapper Python para a API Pollinations.
- **Skill trends-curator**: Contém ImageController que oferece suporte a Pollinations e Unsplash com cache e validação.

## Configuração do Ambiente

Consulte o arquivo [SETUP.md](SETUP.md) para instruções detalhadas sobre como configurar as variáveis de ambiente e instalar dependências.

## Exemplos

- `examples/pollinations_simple.py` - Gera uma imagem usando a skill image_generate.
- `examples/unsplash_simple.py` - Busca uma imagem do Unsplash.
- `examples/advanced_demo.py` - Demonstração com fallback entre Pollinations e Unsplash.

## Como Usar

1. Configure as variáveis de ambiente (POLLINATIONS_API_KEY e UNSPLASH_ACCESS_KEY).
2. Instale as dependências: `pip install -r requirements.txt`.
3. Execute os exemplos: `python examples/pollinations_simple.py`.

## Recursos

- [Pollinations AI](https://pollinations.ai)
- [Unsplash Developer API](https://unsplash.com/developers)
- [OpenClaw Skills](https://github.com/felipeserra/openclaw)
