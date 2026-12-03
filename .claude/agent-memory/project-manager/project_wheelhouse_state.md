---
name: project-wheelhouse-state
description: Estado do site/índice de wheels (simple/), entregáveis 2, 4, 5 (bestiais), 6 (site bilíngue) e 7 (comparação por categoria) do plano, o que está pendente e as decisões do operador
metadata:
  type: project
---

Estado em 2026-12-03 (#148, entregável 8):

- Copy pronta no branch local `feat/148-positioning-copy`, **sem push e sem PR**: falta o operador aprovar o antes/depois do hero. Subtítulo curto (uma linha no desktop, duas no celular).
- **Restrição permanente do operador: não mudar o design, principalmente o hero; o mascote FICA** (criado pela esposa dele).
- Modo **autonomo** (linha exata sem acento, exigida pelo `merge-green --pm`); a PR da #148 toca `docs/operacao.md`, então o operador a mescla.
- Retrato do clone sujo de antes guardado em `wip/pre-148-dirty-tree-2026-12-03` (local; parte do texto parece regressão); 2 stashes intocados.

Estado em 2026-11-15 (fim da rodada 3):

- **Entregável 4 (#104, PR #101) concluído e mesclado** (b783d65). `simple/` no ar com 46 projetos e 120 links: x86-64-v1 (29/jul), Haiku, FreeBSD, NetBSD, OpenBSD. Release `wheelhouse-haiku-2026-11-04` é a canônica; a `haiko` (typo) foi removida em 13/nov depois de conferir o índice no ar (47 páginas iguais ao repo, 120 links 200, 23 hashes do Haiku OK).
- **Entregável 5 (#106, PR #107) concluído e mesclado** (cbbc956, 14/nov): seção "Os bestiais"/"The beasts" em `opensource.html` (pt/en), ponteiro em `index.html` e `solucao.html`, guardrail `BestiaryCopy`. Conferida no ar. **Decisões do operador:** cartão do Platypus fica (só nome e função); texto do LLM do Platypus como escrito (ferramenta à parte, BYO, Data Boar sem LLM no caminho de decisão); o "sidecar Clojure" NÃO se liga a Sage/Ferret. **Why:** ordem do operador de 14/nov (exceção à regra de não citar satélites); repos privados, sem link nem detalhe interno. **How to apply:** a lista "sem prova" está no corpo da PR #107 e na tarefa 5.5 (pendente: o dono de cada repo confirma antes de qualquer item entrar); nada de L3, `ttl_seconds`, ADR-0006 Proposed, parceiro nem texto jurídico.
- **Entregável 6 (#108, PR #109) concluído e mesclado pelo operador (15/nov, 22:57 UTC, d948b8b):** `/en/` gerado por `scripts/build-en.py` (commitado), hreflang pt-BR/en/x-default, sitemap com `xhtml:link` (31 URLs), EN de title/description/og/JSON-LD em `partials/i18n/head.en.json`, `<main>`/`<article>`, "Atualizado em" e `dateModified` do `git log`, seletor que navega (sem detecção por navegador, sem redirect), `login`/`agende` fora do hreflang, `llms.txt` adiado. Conferido no ar (repo = site, byte a byte). "Só Linux é suportado" saiu: Windows e macOS instalam por PyPI (CI do data-boar valida: suíte completa no Windows, brew install/test no `macos-15`); só o MSI em construção; sem citar Homebrew (data-boar#2156); decisão em `docs/operacao.md`. **How to apply:** o `/en/` vem do PT; depois de editar página ou partial: `sync-site-chrome.py`, depois `build-en.py`, depois commitar. A leitura do EN da `menores` pelo operador não foi confirmada ao PM. Detalhe visual aberto: "Last updated" alinha ao wrap, não à coluna do artigo.
- **Entregável 7 (#110) planejado, PR #111 do plano mesclada:** página de comparação **por categoria, sem citar marca** (scanner local × mapeamento declarativo × DPO-as-a-Service × planilha ANPD), pt/en. Regras do `.agents/product-marketing.md`: claim sobre terceiro datado e com fonte, reconhecendo a força dele; sem preço, depoimento nem migração. **Execução (7.1 em diante) só depois da demo de quarta 18/nov** (ordem do operador). Tarefas 7.1–7.6 no plano.
- **Haiku fica no passo manual** (download, renomear `.` de volta para `~`, `sha256sum -c`, `pip install --no-index --find-links`). **Why:** o GitHub troca `~` por `.` no nome do asset e o pip não acha a tag; o operador decidiu em 13/nov não hospedar ~71 MB no Pages. **How to apply:** não propor hospedar no Pages de novo sem pedido.
- **Pendente:** 4.7 illumos (nenhum wheel guardado, refazer a célula); entregável 2 = refresh do x86-64-v1 para os pins do 1.8.0 (data-boar#2218), em PR própria, só regenerar o `simple/` depois do upload do operador (2.4); entregável 3 = regra de leitura de thread no AGENTS.md (#95); scikit-learn cp314t musllinux sem wheel upstream.
- Decisões pendentes do operador estão em `docs/operacao.md` ("SaaS nosso", regra do Cursor).
- Sessão nova: ler o `docs/operacao.md` e o plano do `origin/main`. O modo vale pelo `docs/operacao.md`.
- Rodadas: 1 = US$ 4,54, 2 = US$ 7,27, 3 = US$ 19,42 (acumulado 31,23; ver `docs/custos.md`; eventos na issue #103). A **rodada 4 começa em 2026-11-15T23:57:50 UTC** (evento `custo` da rodada 3 na #103).
