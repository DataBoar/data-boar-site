# Data Boar: website

**Português (Brasil):** [README.pt_BR.md](README.pt_BR.md)

Source of [databoar.com.br](https://databoar.com.br). The product lives in [DataBoar/data-boar](https://github.com/DataBoar/data-boar).

Static HTML, CSS and JavaScript, published by GitHub Pages on every push to `main`.

## Layout

| Path | What it is |
|---|---|
| `*.html`, `casos/` | Portuguese pages, the source; each carries its English text in a hidden panel |
| `en/` | English pages, generated and committed |
| `partials/` | Shared header and footer, and English page metadata |
| `css/`, `js/`, `images/` | Assets |
| `simple/` | Package index for prebuilt wheels |
| `scripts/`, `tests/` | Generators and checks |
| `docs/` | Plan, operation notes and ADRs |

## Editing

Do not edit `en/` by hand. Edit the header and footer only in `partials/site-chrome/`. After any page or chrome change:

```bash
python3 scripts/sync-site-chrome.py
python3 scripts/build-en.py
scripts/check-all.sh
```

## Rules

Evidence, not legal conclusion. Wording rules and rules for contributors and agents are in [AGENTS.md](AGENTS.md).
