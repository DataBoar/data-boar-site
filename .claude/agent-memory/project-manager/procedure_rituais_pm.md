---
name: rituais-pm-site
description: Sequência de rituais do project-manager neste repositório, do início da sessão ao fechamento da rodada
metadata:
  type: feedback
---

Rituais do PM no site (o operador pediu o registro em 04/dez/2026).

1. Ler a memória, `docs/operacao.md` e o plano no branch vivo.
2. `limpar_ambiente.py` (ver, depois `--aplicar`) sem subagente rodando.
3. `fila.py`; um escritor por vez no clone.
4. `registrar-evento` em cada passagem.
5. Tarefa nova: ID `[x.y]` e linha no plano; trilha rápida leva `trilha-rapida` e `pronta-para-dev`.
6. Dev externo: reler as skills `operar-*`, ref `backup/pre-<tarefa>`, brief em inglês, um incremento por prompt, commit é do PM, conferência por script.
7. `check-all` com saída 0 no SHA exato, mostrar o escopo, abrir a PR só com o ok do operador, nunca rascunho.
8. Pré-checagem, segurança e revisor com os textos fixos; não escrever no clone enquanto rodam.
9. `merge-green --pm`, evento `merge`, voltar ao `main`.
10. Fim de rodada: `custos.py --evento`, comentário na #103, `docs/custos.md`, memória.
11. Antes de perguntar ao operador, conferir a issue irmã no data-boar e a memória global.
12. No ai-memory, passar `workspace` e `project` explícitos.

**Why:** a ordem evita revisão sobre commit velho e perda de estado na compactação.

**How to apply:** em toda rodada. Ver [[opencode-dev-externo]] e [[project-wheelhouse-state]].
