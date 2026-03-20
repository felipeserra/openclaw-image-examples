# Configuração do Ambiente para Geração de Imagens

Este guia ajuda a configurar o ambiente necessário para gerar imagens usando as APIs Pollinations e Unsplash no OpenClaw.

## Pré-requisitos

- Python 3.11 ou superior
- Git
- Acesso ao terminal

## 1. Obtenha as chaves de API

### Pollinations AI

1. Acesse [https://pollinations.ai](https://pollinations.ai) e crie uma conta.
2. Copie sua chave de API (começa com `sk_`).
3. Guarde a chave para o próximo passo.

### Unsplash

1. Acesse [https://unsplash.com/developers](https://unsplash.com/developers) e crie um aplicativo.
2. Copie a chave de acesso (Access Key).
3. Guarde a chave para o próximo passo.

## 2. Configure as variáveis de ambiente

No seu terminal, defina as variáveis:

```bash
export POLLINATIONS_API_KEY="sua_chave_pollinations"
export UNSPLASH_ACCESS_KEY="sua_chave_unsplash"
```

Para tornar permanente, adicione ao seu `~/.bashrc` ou `~/.zshrc`:

```bash
echo 'export POLLINATIONS_API_KEY="sua_chave_pollinations"' >> ~/.bashrc
echo 'export UNSPLASH_ACCESS_KEY="sua_chave_unsplash"' >> ~/.bashrc
source ~/.bashrc
```

## 3. Instale as dependências

No diretório do repositório:

```bash
pip install -r requirements.txt
```

Isso instalará `requests` e `Pillow`.

## 4. Verifique a instalação

Teste a conectividade com as APIs:

```bash
# Pollinations (gera imagem de teste 64x64)
python examples/pollinations_simple.py --size 64

# Unsplash (busca uma imagem)
python examples/unsplash_simple.py --query "nature"
```

Se tudo estiver correto, você verá imagens salvas no diretório `output/`.

## 5. Uso da Skill image_generate

O OpenClaw já inclui a skill `image_generate` pronta para uso. Você pode chamá-la diretamente:

```bash
# Via linha de comando
python ~/.openclaw/skills/image_generate/image_generate.py generate --prompt "um gato espacial" --out /tmp/gato.jpg

# Ou via Python, importando as funções
```

## Solução de Problemas

- **Erro de chave inválida**: Verifique se as variáveis de ambiente estão corretas e se as chaves estão ativas.
- **Timeout**: As APIs podem estar lentas. Aumente o timeout nos exemplos se necessário.
- **Rate limits**: Respeite os limites das APIs. Use cache quando possível.

## Notas

- As imagens geradas pelo Pollinations são criadas sob demanda e podem conter marca d'água dependendo do plano.
- O Unsplash exige atribuição do autor nas imagens baixadas. Consulte a licença de cada imagem.
