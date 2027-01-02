# Custos do projeto

Estimativas pelos preços da API, medidas por `~/.claude/skills/auditar-projeto/scripts/custos.py` a partir das sessões do Claude Code deste projeto. Num plano por assinatura, leia os valores como proporção do limite de uso. Cada rodada também tem um evento `custo` na issue [`[registro] Eventos do projeto`](https://github.com/DataBoar/data-boar-site/issues/103).

## Resumo

| Rodada | Início (UTC) | Total (US$) | Mesclado na rodada |
| --- | --- | --- | --- |
| 1 | 2026-11-13T18:08 | 4,54 | #104 (PR #101, mesclada pelo operador) |
| 2 | 2026-11-13T19:35 | 7,27 | #106 (PR #107, mesclada pelo operador) |
| 3 | 2026-11-14T04:13 | 19,42 | #108 (PR #109, mesclada pelo operador) e PR #111 (plano do entregável 7) |
| 4 | 2026-11-15T23:57 | 9,83 | #148 (PR #150, mesclada pelo operador); criada a #151 |
| 5 | 2026-12-03T15:44 | 17,50 | nada; correções da #152 |
| 6 | 2026-12-03T18:19 | 3,74 | nada; demonstração na #152, criada a #155 |
| 7a | 2026-12-03T19:21 | 0,71 | nada; pausa por limite de uso |
| 7 | 2026-12-03T19:49 | 3,36 | nada mesclado; #152 revisada (ressalvas), formulário r1 |
| 8 | 2026-12-04T01:05 | 2,41 | nada mesclado; respostas r1, #156 e data-boar#2457 |
| 9 | 2026-12-04T01:35 | 2,30 | nada; #157 medida, #158 |
| 10 | 2026-12-04T01:55 | 0,17 | nada; 8.9 na #152 |
| 11 | 2026-12-04T02:15 | 3,11 | nada na rodada; #152 mesclada pelo operador às 02:48 |
| 12 | 2026-12-04T02:43 | 10,04 | nada; 8.6, 8.7 e 8.10 prontas no branch, PR espera o operador |
| 13 | 2026-12-04T03:31 | 17,17 | PR #182 |
| **Acumulado** | | **101,57** | |

## Rodada 1, desde 2026-11-13T18:08

- **Total:** US$ 4,54 (evento publicado em [#103](https://github.com/DataBoar/data-boar-site/issues/103#issuecomment-6862963148)).
- **Por agente:** project-manager 4,52 · sessão sem agente 0,02.
- **Por tarefa:** coordenação 4,52 · sem tarefa identificada 0,02.
- **Entregas:** #104 inteira (PR #101): `simple/` com Haiku, FreeBSD, NetBSD e OpenBSD (46 projetos, 120 links); instalação por SO em `opensource.html` (pt/en); inventário `WHEELHOUSE_BSD_HAIKU.md`; gerador sem nome de wheel duplicado; Release `wheelhouse-haiku-2026-11-04` criada e a antiga (`haiko`) removida depois de o índice no ar ser conferido.
- **Chamou a atenção:**
  - Rodada só do project-manager, sem outros agentes; os US$ 0,02 de "sessão sem agente" são de outra sessão no mesmo intervalo.
  - A #104 não tem ID `[x.y]` no título (veio como pedido do operador), por isso o custo sai em "coordenação"; no plano é a 4.x.
  - O `check-all` rodou duas vezes (SHA `1a740aa` e `91daedd`) porque o `main` ganhou o #102 com o mesmo `docs/operacao.md` (conflito add/add), o que exigiu um merge assinado e novo CI.

## Rodada 2, desde 2026-11-13T19:35

- **Total:** US$ 7,27 (evento publicado em [#103](https://github.com/DataBoar/data-boar-site/issues/103#issuecomment-6871518200)).
- **Por agente:** project-manager 5,03 · Explore 2,20 · sessão sem agente 0,03.
- **Por tarefa:** coordenação 5,03 · sem tarefa identificada 2,23.
- **Entregas:** entregável 5 inteiro (#106, PR #107): seção "Os bestiais" em `opensource.html` (pt/en), ponteiros em `index.html` e `solucao.html`, guardrail `BestiaryCopy`; lista "sem prova" no corpo da PR.
- **Chamou a atenção:**
  - Os US$ 2,20 do Explore são a conferência das afirmações nos 4 repos privados (2 agentes de leitura), exigida pela ordem do operador.
  - O `check-all` rodou duas vezes: a primeira falhou no ruff (UP031/FURB167) no teste novo; corrigido na raiz, sem afrouxar regra. SHA final `b5ba22a` com saída 0.

## Rodada 3, desde 2026-11-14T04:13

- **Total:** US$ 19,42 (evento publicado em [#103](https://github.com/DataBoar/data-boar-site/issues/103#issuecomment-6903539954)).
- **Por agente:** project-manager 19,40 · sessão sem agente 0,02.
- **Por tarefa:** coordenação 19,40 · sem tarefa identificada 0,02.
- **Entregas:** entregável 6 inteiro (#108, PR #109): corpo EN das 3 páginas, `BilingualParity`, `scripts/build-en.py` (`/en/`, hreflang, datas do `git log`, sitemap), EN do head e do JSON-LD, `<main>`/`<article>`, seletor que navega; texto de instalação sem "só Linux". Plano do entregável 7 (#110, PR #111).
- **Chamou a atenção:**
  - US$ 19,42 é cerca de 3,3× a média das rodadas 1 e 2 (US$ 5,91). Motivo provável: épica grande numa sessão longa, com 9 execuções completas do `check-all` em SHAs diferentes.
  - Retrabalho meu: o CodeQL `py/bad-tag-filter` (alto) veio de um regex sobre `<script>` no teste novo; o `check-all` não roda CodeQL. Corrigido na raiz com `html.parser`, sem dismiss nem teste afrouxado. Lição: depois do push, olhar também os alertas de code scanning da PR.
  - O texto "só Linux é suportado" e o "macOS em construção" saíram por ordem do operador; vinham de uma regra de redação sem fonte.
  - A #111 conflitou com a #109 em `docs/plano.md` (previsto); merge assinado e `check-all` de novo.
  - A limpeza pós-merge apagou 38 branches locais antigas já mescladas, além das minhas. Nada se perdeu (`git branch -d` só apaga o mesclado), mas passou do escopo.

## Rodada 4, desde 2026-11-15T23:57

- **Total:** US$ 9,83 (evento publicado na [#103](https://github.com/DataBoar/data-boar-site/issues/103)). A soma por agente dá US$ 9,82; a diferença de US$ 0,01 é arredondamento dos valores por agente, e o total publicado não muda.
- **Por agente:** project-manager 6,91 · revisor-senior 1,83 · frontend-dev-senior 0,94 · sessão sem agente 0,11 · cyber-senior 0,03.
- **Por tarefa:** coordenação 6,91 · 8.1 1,89 · sem tarefa identificada 1,03.
- **Entregas:** entregável 8, tarefa 8.1 (#148, PR #150): title, meta description pt/EN e subtítulo do hero; regra de merge do PM via `merge-green --pm` no `docs/operacao.md`; criada a #151.
- **Chamou a atenção:** a janela cobre de 15/nov a 03/dez; a sessão passou de 150 mil tokens sem compactar.

## Rodada 5, desde 2026-12-03T15:44

- Total estimado: US$ 17,50 desde 2026-12-03T15:44 UTC.
- Por agente: project-manager 7,11 · revisor-senior 4,82 · frontend-dev-senior 3,98 · general-purpose 1,34 · sessão sem agente 0,15 · cyber-senior 0,09.
- Por tarefa: 8.2 8,90 · coordenação 7,11 · sem tarefa identificada 1,50.
- **Entregas:** tarefa 8.2 (#151, PR #152): correções e conferências; a PR não foi mesclada, aguarda decisão do operador sobre um alerta de segurança.

## Rodada 6, desde 2026-12-03T18:19:52

- Total estimado: US$ 3,74 (evento na #103).
- Por agente: project-manager 2,59 · frontend-dev-senior 0,97 · sessão sem agente 0,15 · cyber-senior 0,03.
- Por tarefa: coordenação 2,59 · 8.2 0,53 · 8.4 0,47 · sem tarefa identificada 0,15.
- **Entregas:** frase B e link da demonstração no PR #152 (SHA `32eb3f5`); tarefa 8.5 criada (#155). Não mesclada: aguarda decisão do operador sobre alertas de segurança.

## Rodada 7a, desde 2026-12-03T19:21:41

- Total estimado: US$ 0,71 desde 2026-12-03T19:21:41 UTC.
- Por agente: project-manager 0,66 · sessão sem agente 0,04.
- Por tarefa: coordenação 0,66 · sem tarefa identificada 0,04.
- **Entregas:** nenhuma; advisories fechados pelo operador, pré-checagem verde, pausa por limite de uso.

## Rodada 7, desde 2026-12-03T19:49

- **Total:** US$ 3,36 (evento publicado em #103).
- **Por agente:** project-manager 2,01 · revisor-senior 1,28 · sessão sem agente 0,06.
- **Por tarefa:** coordenação 2,01 · 8.2 1,28 · sem tarefa identificada 0,06.
- **Entregas:** revisão da PR #152 e formulário de perguntas r1; nada mesclado.

## Rodada 8, desde 2026-12-04T01:05

- **Total:** US$ 2,41 (evento publicado em #103).
- **Por agente:** project-manager 2,41. **Por tarefa:** coordenação 2,41.
- **Entregas:** respostas r1 registradas, #156, DataBoar/data-boar#2457; nada mesclado.
- **Atenção:** sessão sem compactação automática.

## Rodada 9, desde 2026-12-04T01:35

- Total estimado: US$ 2,30 desde 2026-12-04T01:35:00 UTC.
- Por agente: qa-senior 1,47 · project-manager 0,78 · sessão sem agente 0,04.
- Por tarefa: 8.8 1,47 · coordenação 0,78 · sem tarefa identificada 0,04.
- **Entregas:** medição de contraste (#157), FAQ de senha registrado (#158); nada mesclado.

## Rodada 10, desde 2026-12-04T01:55

- Total estimado: US$ 0,17 desde 2026-12-04T01:55:00 UTC.
- Por agente: project-manager 0,15 · cyber-senior 0,02.
- Por tarefa: coordenação 0,15 · 8.2 0,02.
- **Entregas:** 8.9 na PR #152 (df9cb54), DataBoar/data-boar#2459 aberta e assumida pelo boar-pm (T17.1); nada mesclado.

## Rodada 11, desde 2026-12-04T02:15

- Total estimado: US$ 3,11 desde 2026-12-04T02:15:00 UTC.
- Por agente: revisor-senior 2,03 · project-manager 1,08.
- Por tarefa: 8.2 2,03 · coordenação 1,08.
- **Entregas:** #152 revisada (ressalvas), merge entregue ao operador; #159 criada.

## Rodada 12, desde 2026-12-04T02:43:08

- Total estimado: US$ 10,04 (evento na #103).
- Por agente: project-manager 8,65 · arquiteto-senior 1,31 · sessão sem agente 0,08.
- Por tarefa: coordenação 8,65 · 8.6 1,31 · sem tarefa identificada 0,08.
- **Entregas:** 8.6, 8.7 e 8.10 pelo opencode; check-all verde; nada mesclado.
- **Atenção:** sessão longa do PM; opencode precisou de correções no D8.6-5 e no painel EN do FAQ.

## Rodada 13, desde 2026-12-04T03:31

- Total estimado: US$ 17,17 (dois eventos na #103: 17,12 e 0,05). Modelos sem preço na tabela ficam fora.
- Por agente: project-manager 13,48 · revisor-senior 3,26 · sessão sem agente 0,05.
- **Entregas:** PR #182 mesclada (9.1, 9.2; parciais de 9.3, 8.5 e 8.13).
