Português | [English](README.md)

# safe-deploy

Troca um arquivo no ar só se um teste passar. Se não passar, o arquivo antigo volta sozinho.

Nasceu de uma falha real: o código foi mudado no servidor, parecia pronto e nunca foi instalado nem testado, então "feito" era só uma frase. A solução é uma ordem fixa: cópia de segurança, aplicar, conferir e voltar automaticamente se a conferência falhar.

## O que faz

- Copia o arquivo no ar para `arquivo.bak_AAMMDD_HHMMSS` antes de mexer.
- Aplica o arquivo novo e roda o seu comando de conferência (`{target}` é o caminho do arquivo no ar).
- Conferência falhou: restaura a cópia e sai com código 1. Se não havia arquivo antigo, remove o novo.
- `rollback` restaura a cópia mais recente depois.

Python 3.9+, só biblioteca padrão. Não usa a internet.

## Instalar e usar

```
git clone https://github.com/lucianatimnordeste-gif/safe-deploy
cd safe-deploy
python safe_deploy.py deploy app.py app_novo.py --check "python -m py_compile {target}"
python safe_deploy.py rollback app.py
```

## Usar com o Claude

A skill está pronta em um arquivo: `safe-deploy-skill.zip`, na raiz deste repositório.

- **Claude no navegador ou app de computador:** Customize > Skills > + Add e envie o ZIP. "Code execution and file creation" precisa estar ligado em Settings > Capabilities.
- **Claude Code:** descompacte e ponha a pasta `safe-deploy` dentro de `~/.claude/skills/`.

Depois diga ao agente: "publique esta mudança com safe-deploy". Esta configuração é só uma vez.

## Testar

```
pip install pytest
python -m pytest tests
```

Licença MIT.
