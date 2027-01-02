# Data Boar: site

**English:** [README.md](README.md)

Fonte de [databoar.com.br](https://databoar.com.br). O produto fica em [DataBoar/data-boar](https://github.com/DataBoar/data-boar).

HTML, CSS e JavaScript estáticos, publicados pelo GitHub Pages a cada push no `main`.

## Organização

| Caminho | O que é |
|---|---|
| `*.html`, `casos/` | Páginas em português, a fonte; cada uma traz o texto em inglês num painel oculto |
| `en/` | Páginas em inglês, geradas e commitadas |
| `partials/` | Cabeçalho e rodapé comuns, e metadados das páginas em inglês |
| `css/`, `js/`, `images/` | Arquivos estáticos |
| `simple/` | Índice de pacotes dos wheels pré-compilados |
| `scripts/`, `tests/` | Geradores e checagens |
| `docs/` | Plano, operação e ADRs |

## Como editar

Não edite `en/` à mão. Cabeçalho e rodapé só em `partials/site-chrome/`. Depois de mudar página ou chrome:

```bash
python3 scripts/sync-site-chrome.py
python3 scripts/build-en.py
scripts/check-all.sh
```

## Regras

Evidência, não conclusão jurídica. As regras de redação e as regras para quem contribui, pessoas e agentes, estão em [AGENTS.md](AGENTS.md).
