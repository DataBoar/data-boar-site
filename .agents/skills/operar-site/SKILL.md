---
name: operar-site
description: "When editing site pages, text, English content, footer, or opening PRs on the site — follow the site workflow and operator constraints. Use for any edit to the data-boar-site repo. Gatilhos em pt-BR: editar página, texto, rodape, EN, abrir PR no site."
---

# Operar o data-boar-site

## Why
This repo is PUBLIC: no client/partner/competitor names, prices, or local machine paths. The operator constraint is non-negotiable.

## Do not change the site design or the hero. The mascot stays: it is non-negotiable.
This covers: `css/`, `style.css`, the `.hero` block of `index.html`, and `images/mascot-*`. Ask the operator before any visual change.

## Bilingual page editing workflow
The PT pages at the root and in `casos/` are the source. Each carries its EN body in a hidden `data-lang-panel="en"` panel. After editing, run:

```bash
python3 scripts/build-en.py
```

The generated `en/*.html` is committed. EN metadata lives in `partials/i18n/head.en.json`.

## Chrome sync
Edit only `partials/site-chrome/` and run:

```bash
python3 scripts/sync-site-chrome.py
```

See also the `site-chrome` skill for full details.

## Order after an edit
1. `sync-site-chrome.py`
2. `build-en.py`
3. Commit

## Gates
- `./scripts/install-hooks.sh`, once per clone
- `scripts/pre-commit`, runs at every commit
- `scripts/check-all.sh` with exit 0 at the exact SHA before PR, with `CHECK_ALL_EXIT=0` in PR body
- Never use `--no-verify`

## Doctrine
- One PR per theme, only to `main`
- Commit signed by SSH (the HITL is the sole author; no tool co-authorship or session trailers)
- "evidence, not legal conclusion"
- neither LLM nor generative model "decides" findings

## Content prohibitions
No competitor names, satellite repo URLs, partner names, client names, prices, or plan names. Describe the rule by category only. See also `AGENTS.md` for the full site doctrine.

## Guardrails (cite instead of duplicating)
- `AntiOverclaim` — `tests/test_guardrails.py`
- `AntiLlmDecision` — `tests/test_guardrails.py`

## Related
- `AGENTS.md` — full site doctrine and roles
- `tests/test_guardrails.py` — guardrail implementations