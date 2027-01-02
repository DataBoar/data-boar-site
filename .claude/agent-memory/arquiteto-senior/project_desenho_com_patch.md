---
name: project-desenho-com-patch
description: no data-boar-site o dev externo é um modelo fraco; desenho com blocos de patch extraíveis, provados por replay, e armadilhas do gerador de SEO
metadata:
  type: project
---

Nos desenhos 8.13 e 9.3 (02/jan/2027) o project-manager pediu código e testes exatos. O formato usado: blocos ` ````diff <id> ` extraídos por `awk` e aplicados com `git apply`, com a contagem de falhas esperada em cada passo.

**Why:** o implementador é um dev externo com modelo fraco; copiar código à mão de um desenho erra.

**How to apply:** prototipar no clone, gerar o patch, restaurar e refazer tudo só com os comandos do documento antes de commitar. O `main` só anda por PR: o desenho vai no branch da épica, não direto no `main`. Armadilhas: mudar uma página PT muda o `lastmod` pela data do commit (`build-en.py` no mesmo dia); a página PT tem um `<h1>` por painel de idioma; `build-en.py --check` não acusa URL repetida no sitemap. Ver [[project-base-ausente]].
