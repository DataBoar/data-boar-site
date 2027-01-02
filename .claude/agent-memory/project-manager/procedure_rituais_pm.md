---
name: rituais-pm-site
description: Sequência de rituais do project-manager neste repositório, do início da sessão ao fechamento da rodada
metadata:
  type: feedback
---

Rituais do PM no site (registrados em 04/dez/2026; revistos em 02/jan/2027 com o que a sessão da PR #182 mostrou). Vieram do framework projectAgents (PA).

1. `git fetch`; ler memória, `docs/operacao.md` e plano do `origin/main`. No "continue" depois de uma pausa, conferir no GitHub o que andou sem o PM antes de planejar.
2. `limpar_ambiente.py` (ver, depois `--aplicar`) sem subagente rodando.
3. `fila.py`; um escritor por vez no clone.
4. `registrar-evento` em cada passagem.
5. Tarefa nova: ID `[x.y]` e linha no plano; trilha rápida leva `trilha-rapida` e `pronta-para-dev`.
6. Dev externo: abrir `operar-dev-externo` e a `operar-<harness>`, ref `backup/pre-<tarefa>`, brief em inglês com o texto ou patch VERBATIM, um incremento por prompt, commit é do PM, conferência por `git diff`. No opencode: `/goal` e cada `@skill` pelo seletor + Tab; aviso por um `herdr agent wait` em background; ler a tela a cada aviso.
7. Afirmação de produto em copy: conferir a prova (release, tag, issue mesclada) antes de publicar. PR aberta não é prova.
8. Texto público: o operador vê o texto final antes do merge. Linguagem natural, sem datas nem versões, alguns exemplos sem tentar esgotar a lista.
9. `check-all` com saída 0 no SHA exato; PR pronta, nunca rascunho. Push com refspec explícito (`git push -u origin <branch>`) e conferir o `headRefOid` antes de confiar no CI.
10. Pré-checagem e revisor com os textos fixos (segurança conforme a linha `Segurança:`); não escrever no clone enquanto rodam. Nunca acrescentar contexto ao revisor.
11. Merge só por `merge-green --pm`; na prática o operador tem rodado o `merge-green` ele mesmo. Depois: evento `merge` com o que ficou sem aplicar, voltar ao `main`, apagar os `backup/pre-*` mesclados.
12. Fim de rodada: `custos.py --evento`, comentário na #103, `docs/custos.md` e memória numa PR de gestão (o `main` é só por PR).
13. Antes de perguntar ao operador, conferir a issue irmã no data-boar e a memória global.
14. No ai-memory, passar `workspace` e `project` explícitos (`default` / `databoar-data-boar-site`).
15. Trava GateGuard (Fact-Forcing): apresentar os fatos pedidos e repetir o MESMO comando.

**Why:** a ordem evita revisão sobre commit velho, claim sem prova (a PR #182 chegou a afirmar teste de MinIO que só existia em PR aberta) e perda de estado na compactação.

**How to apply:** em toda rodada. Ver [[opencode-dev-externo]] e [[project-wheelhouse-state]].
