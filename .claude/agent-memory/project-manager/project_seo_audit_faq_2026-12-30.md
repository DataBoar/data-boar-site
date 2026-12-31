---
name: seo-audit-faq-2026-12-30
description: Auditoria da checklist genérica de SEO contra o repo e 10 perguntas novas de FAQ propostas, com evidência real; issue de segurança do milestone 1.8.1 pedida mas sem conteúdo
metadata:
  type: project
---

Sessão "SEO do data-boar-site" (30/dez/2026): Fabio pediu avaliação, item a item, de uma checklist
genérica de SEO (GSC, planejador de palavras, Trends, AnswerThePublic, Ubersuggest, Screaming Frog,
PageSpeed, pesquisa aprimorada, títulos, perfil no Google/mapa) contra o estado real do site, sem
editar nada. Depois pediu 10 perguntas novas pro FAQ, com evidência do repo (sem inventar feature).

**Why:** base pra decidir o que priorizar no épico `epic/site-quality-perf-seo-2026-12-30` antes de
abrir qualquer PR tocando `faq.html`, schema ou meta tags.

**How to apply:** detalhe completo (checklist item a item, as 10 perguntas com a frase-evidência do
repo, e o que falta escrever) está no vault:
`databoar-commercial/SITE_seo-audit-e-faq-perguntas_2026-12-30.md` e espelhado na ai-memory
(`project/seo-audit-faq-perguntas-2026-12-30.md`). Ler antes de reabrir o levantamento.

**Pendência em aberto (não resolvida nesta sessão):** o operador pediu uma issue pro milestone 1.8.1
no GH, com título/descrição indicando "correção de segurança valendo `.post`", mas nunca deu o
conteúdo da vulnerabilidade. Perguntei duas vezes e segue sem resposta — **não criar a issue sem o
conteúdo real**, não inventar.

**Fechado em 31/dez/2026:** os 3 arquivos pendentes (mais a nota desta sessão e o `MEMORY.md`) foram
commitados e subiram na PR #176, mesclada (merge commit `a4f933f`), com `check-all.sh` verde. O
Cursor Security Agent apontou medium/information-disclosure no `docs/respostas-cliente-r1-2026-12-03.pdf`
(revela o domínio `dashboard.net.br` do dashboard de produção atual); o operador confirmou manter o
conteúdo como está — não é sigilo, serve de rastro pra SEO/divulgação. GitLab sincronizado, clone
local atualizado para `main` e branch da tarefa apagada.
