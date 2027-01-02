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

## Adding a page without breaking the SEO invariants
What is indexable is what `sitemap.xml` lists. `SeoChecks` and `EnglishSite` in `tests/test_guardrails.py` check every page listed there.

1. Create the PT page at the root or in `casos/`, with its EN body in the `data-lang-panel="en"` panels.
2. In the `<head>`, write one `<title>` and one `<meta name="description">`, not empty and not used by another page in the same language.
3. Keep one `<h1>` per language panel.
4. Do not write canonical or hreflang by hand: `build-en.py` does it.
5. Add the EN `<title>`, description and JSON-LD to `partials/i18n/head.en.json`.
6. Add one line for the PT URL to `sitemap.xml`, with `<changefreq>` and `<priority>`; `build-en.py` adds the EN entry, the alternates and the dates.
7. Link to the new page from at least one other page, in the two language panels.
8. Run the two scripts in the order above, then `python3 -m unittest tests.test_guardrails.SeoChecks tests.test_guardrails.EnglishSite`.

A single-URL page (no EN twin, like `agende-demonstracao.html`) is listed in `EXCLUDED` of `scripts/build-en.py` and in `EnglishSite.SINGLE`. If the sitemap lists it, write its description and canonical by hand. If it must stay out of search results, like `login.html`, leave it out of the sitemap.

## Gates
- `./scripts/install-hooks.sh`, once per clone
- `scripts/pre-commit`, runs at every commit
- `scripts/check-all.sh` with exit 0 at the exact SHA before PR, with `CHECK_ALL_EXIT=0` in PR body
- Never use `--no-verify`

## Doctrine
- One PR per theme, only to `main`
- Commit signed by SSH (the HITL is the sole author; no tool co-authorship or session trailers)
- "evidence, not legal conclusion"
- no LLM or generative model "decides" findings

## Content prohibitions
No competitor names, satellite repo URLs, partner names, client names, prices, or plan names. Describe the rule by category only. See also `AGENTS.md` for the full site doctrine.

## Guardrails (cite instead of duplicating)
- `AntiOverclaim` — `tests/test_guardrails.py`
- `AntiLlmDecision` — `tests/test_guardrails.py`

## Related
- `AGENTS.md` — full site doctrine and roles
- `tests/test_guardrails.py` — guardrail implementations