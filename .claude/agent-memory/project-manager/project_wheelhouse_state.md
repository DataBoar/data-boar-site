---
name: project-wheelhouse-state
description: Estado do site/índice de wheels (simple/), entregáveis 2, 4, 5 (bestiais), 6 (site bilíngue) e 7 (comparação por categoria) do plano, o que está pendente e as decisões do operador
metadata:
  type: project
---
## Estado atual (02/jan/2027, ler primeiro; o resto é histórico)

- PR #182 mesclada pelo operador em 02/jan (cabbb91); #166 e #181 fechadas. Texto de object storage é do operador: sem datas nem versões, com alguns exemplos (nem zero, nem lista completa). S8 ("compatíveis com S3") não foi aplicada.
- PRs #182 e #183 no main; nenhuma PR aberta antes da de ritual. Pergunta aberta ao operador: a próxima tarefa é 9.3 (#164) + S7, e o jcode (skills abertas por ele em 02/jan, ainda não usado) entra só nela ou substitui o opencode na linha `Dev externo:`?
- Sobras S7 da revisão (próxima PR de código): newline final em AUTHORS e READMEs; bloco "5)" antes do "4)" em scripts/check-all.sh.
- Próximas: sobras de #164, #161 e #155; 9.1 ganha MinIO quando a data-boar#2730 for mesclada; #162–#180 fora do plano esperam o operador.
- v1.8.1.post2 existe (31/dez). Conferir claim de produto no CHANGELOG/tag antes de publicar.

## Histórico até 04/dez

- **Último estado:** PR #160 em `29d24be`, revisor `ressalvas`, não mesclada. Espera o operador: `Dev externo:`; texto da linha `Segurança:` (repo público); escopo da #149. Depois: `merge-green --pm data-boar-site#160` (rótulo `cyber-achados` pode travar), eventos `merge`, linha da 8.13 (#161) no plano, desenhos 8.11/8.12/8.5, lição na memória do revisor (linha de controle do operacao.md: comparar com origin/main), limpar o dev externo, custo da rodada 13. As linhas abaixo desta seção sobre a rodada 13 são anteriores.
- PR #160 (8.6 #149, 8.7 #156, 8.10 #159, gestão e memórias) aberta depois do "pode abrir" do operador no chat; em revisão. 1ª revisão (head 893caf4): corrigir.
- Rodada 13 em andamento. Correções da 1ª revisão aplicadas e em commit (o opencode enfraqueceu o AntiOverclaim na 1ª entrega; recusado e restaurado: conferir sempre o diff dos testes). Próximos passos:
  1. Feitos no head ad38948: check-all, push, corpo, pré-checagem, segurança (dois LOW; o do parser de frontmatter procede). Falta a conferência do revisor (sonnet, texto fixo). O LOW entra junto com o que ele apontar; conferir também o artigo pedido no S3 da FAQ.
  - 04/dez: operador mandou no chat apagar o review PENDING 6183287007 do #160 (só ele; não é permissão permanente). Apagado e registrado no PR.
  - 04/dez, ordem do operador no chat: "desligue temporariamente o cyber sr por favor, ele fica impedindo progresso com comentarios FP entao mais atrapalha od q ajuda até ser corrigido". Registrar em docs/operacao.md, não chamar a cyber-senior.
  - Revisor no head ad38948: `ressalvas`. Próximos: (a) destino das sugestões no PR (S7 e S3 completo nas 4 superfícies: corpo pt/EN e JSON-LD pt/EN; LOW1 descartado; S2, redação da skill e vermelho do test: tarefa ou descarte); (b) uma correção só via dev externo, com saída vermelha do S7; (c) check-all, push, corpo da PR (hoje diz S3 aplicado, só em parte), prechecagem, revisor sonnet; (d) merge só por `merge-green --pm` e com a linha `Dev externo:` confirmada pelo operador; (e) escopo da #149: sem registro do "pode abrir" na issue.
  - Feito: destinos no PR, cyber desligada em operacao.md, correção do dev externo (d89e48f, CHECK_ALL_EXIT=0). Próximo: push, corpo, prechecagem, revisor sonnet; depois operador confirma `Dev externo:` e escopo da #149. Issues no projectAgents: #206 (advisory reaberto), #209 (trava, [2.77]), #210 (aviso de contexto).
  - Lição para a memória do revisor: no FAQ, conferir o JSON-LD contra o corpo visível em EN.
  - Fila: 8.11, 8.12 e 8.5 para o arquiteto (sem build); 8.7 e 8.10 estão na PR #160.
  2. A triagem de segurança deixa review PENDING quando há achado (projectAgents#207, keen-platypus#542): conferir antes de chamar o revisor; apagar só com ordem do operador.
  3. Operador confirma a linha `Dev externo:` do docs/operacao.md. Merge só por `merge-green --pm`.
  4. Depois do merge: eventos `merge`, voltar ao main, limpar o ambiente do dev externo, fechar a rodada (custo).
- 8.5 (#155): marca e licença já correm na data-boar#2457; alinhar o texto do site a ela. #146 e #147 entraram no plano (8.11 e 8.12).

**Rodada 4 encerrada (03/dez/2026), US$ 9,83:** PR #150 mesclada pelo operador (`6aa5528`), #148 fechada, site conferido no ar. A menção à autoria do mascote é informação pública (blogs do autor e do app): o operador disse que não há problema, não apontar de novo.
Próximos passos:
- #151 [8.2]: PR #152 em `ff80ae5` (`CHECK_ALL_EXIT=0`), com o lede da home e o rodapé aprovados pelo operador (pt e EN confirmados). Revisor ainda não conferiu esse head. Segurança: último resultado `sem-achados` em `51fd13e`; conferir no PR o veredito do head. Próximo: prechecagem, revisor (conferência, sonnet), merge por `merge-green --pm` ou operador.
- Em aberto com o operador: citar Supabase/S3/Azure no roadmap; demonstração com achados acessíveis sem login (confirmar se é intencional); texto interno antigo em commits da PR (decisão no merge).
- Rodada 5 aberta desde 2026-12-03T15:44; parcial US$ 13,49; evento `custo` e linha no `docs/custos.md` só no fechamento.
- Regras aprendidas: copy se varre em lede, CTA, rodapé e JSON-LD; não escrever no clone enquanto a segurança roda.
- Há uma pendência de estilo de texto aguardando confirmação do operador, tratada fora deste repositório.
- Este plano/custos/memória estão no branch `docs/151-escopo-corpo` (sem PR): vão na PR única da #151.
- O operador pode ligar a compactação automática do PM (README do framework).

Estado em 2026-12-03 (entregável 8):

- #148 (title, meta e uma linha de subtítulo) na PR #150. Continuação: #151 (abrangência além de LGPD/PII como texto no corpo das páginas, para SEO).
- **Restrição permanente do operador: não mudar o design, principalmente o hero; o mascote FICA.**
- **Intenção do posicionamento:** o produto não é só um scanner de LGPD nem apenas de PII, sem esconder que também faz inventário LGPD. Título e meta não precisam caber tudo; há várias páginas.
- Não encurtar texto que o operador propôs sem ele pedir.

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

## Rodada 5 em andamento (início 2026-12-03T15:44)
- PR #152 @ff80ae5: segurança fechou (2 LOW). Próximo: pré-checagem -> revisor-senior (sonnet, texto fixo); se corrigir, LOW na mesma rodada do dev.
- Depois: merge pelo operador, conferir site, #151, custo da rodada 5.

## Rodada 5 encerrada (03/dez)
- PR #152 @ce1ef0b: PARADA. Alerta de segurança em rascunho (rótulo advisory-aberto) só o operador decide. Revisor ainda não conferiu o ce1ef0b.
- Rascunho de revisão PENDING 6175825387 (triagem) a enviar depois da decisão, senão o revisor não publica review.
- Pendente: texto "It does LGPD inventory" (operador); tarefa de color-contrast; slogan EN confirmado pelo operador.
- Commit local sem push (para não mudar o head).

## Demonstração pública (03/dez)
Operador: "é sem login mesmo, é publico!". A demonstração aberta é intencional; não reapontar. 8.4 (#154): link vai como commit local no branch da #152, sem push até a frase da #152 ser escolhida.

## Rodada 6 encerrada (03/dez)

- PR #152 no head `32eb3f5` (origin); commit de memória do fechamento fica local no branch, sem push, para não mudar o SHA revisado.
- Segurança no SHA: `achados`; novos advisories em rascunho e rótulo `advisory-aberto`. Só o operador decide. O operador já tinha fechado o anterior (GHSA-2q83-945r-w2qx) com justificativa.
- Próximos passos: operador decide os advisories e tira o rótulo; conferir review PENDING; pré-checagem; revisor (conferência, sonnet, texto fixo; já houve 3 rodadas, `corrigir` = perguntar); merge pelo operador (`merge-green data-boar-site#152`); fecha #151 e #154.
- Depois: #155 (8.5, autoria) na próxima PR, com a linha no plano; licença e AUTHORS pendentes do operador.
- Pendente avisar: compactação automática do PM não configurada.

## Pausa por limite de uso (03/dez, rodada 7)

- Operador mandou pausar (limite de 5h). Só retoma com "continue". Nenhum subagente rodando.
- PR #152, head `32eb3f5` no origin: advisories fechados pelo operador pela interface, com comentários; rótulo `advisory-aberto` removido; pré-checagem "pronto para o revisor".
- Falta: apagar o review PENDING 6176810216 (operador, ou com "apaga" dele); revisor (conferência, sonnet, texto fixo); merge do operador (`merge-green data-boar-site#152`); fecha #151 e #154; conferir site no ar e o link da demonstração; clone ao main.
- Commits locais sem push no branch `docs/151-escopo-corpo` (memória, custos, origem dos dados): sobem no próximo push; não empurrar antes do merge sem aceitar nova revisão de segurança.
- Depois: #155 (8.5 autoria) com linha no plano; violações de color-contrast ainda sem tarefa.

## Rodada 7 em andamento (retomada em 03/dez com "continue")

- 7.x / #151 e #154, PR #152 @32eb3f5 (com o PM): apagar o review PENDING 6176810216 é do operador (ou com "apaga"); pré-checagem; revisor-senior (sonnet, texto fixo de conferência); `corrigir` volta ao operador (já houve 3 rodadas); merge (operador ou `merge-green --pm data-boar-site#152`); conferir #151, #154, site no ar e link da demonstração; clone ao main.
- Depois: #155 (8.5 autoria) com linha no plano; criar tarefa de color-contrast.
- Commits locais no branch `docs/151-escopo-corpo` sem push (main é PR-only): não empurrar antes do merge.
- Revisor em 32eb3f5: `ressalvas` (review 6181405299). Merge espera o sim do operador na #154 (endereço, lugar do link, ambiente pronto). Ressalvas a destinar antes do merge: S10 "It does LGPD inventory" (operador), S11 linha 8.4 (corrigida no commit local), color-contrast (P4), resto da conferência visual, textos antigos nos commits (operador; squash vetado).
- Formulário r1 enviado ao operador em 03/dez: docs/perguntas-cliente-r1-2026-12-03.pdf (P1 a P5).
- Memória do revisor: commit 0885a9e só no branch local memoria/revisor-pr152 (conflitou no cherry-pick); levar na próxima PR, não apagar o branch.
- Rodada 7 encerrada: US$ 3,36; parada no sim do operador (#154). Próximo "continue": rodada nova.

## Rodada 8 em andamento (início 2026-12-03, após o fechamento da 7)
- Operador avisou: respostas em PDF em docs/. Próximo: ler, registrar em docs/description.md e plano (commit local), aplicar no merge da PR #152 (@32eb3f5, revisor: ressalvas).
- Sessão passou de 150 mil sem compactar: avisar o operador (README do framework).
- Respostas r1 registradas (plano 8.5 a 8.7, P4 e P6 abertas). docs/respostas-cliente-r1-2026-12-03.pdf fica SEM commit (repo público; P5 tem detalhe comercial) até o operador decidir.
- P4: medir color-contrast (páginas e seletores) e levar a lista ao operador; não há lista concreta registrada.
- Antes do merge da #152 ainda faltam: sim na #154 (endereço, lugar, prontidão), "It does LGPD inventory", textos antigos nos commits.
- P6 respondida no chat: nome, logos e mascote reservados (8.5). Correção do NOTICE e docs/MASCOT.md é no data-boar, fora deste repo (auditor: só issue, com ok do operador).
- 8.5: o MASCOT.md do data-boar diz que a fonte canônica da arte atual é este repo (images/), com cópias idênticas em api/static/mascot/ sob BSD-3. A reserva de marca/copyright precisa cobrir images/ aqui e o MASCOT.md/NOTICE lá.
- 8.5: LICENSING.md do data-boar permite exceção por caminho com aviso próprio (modelo pro/LICENSE) e tem cláusula de não retroatividade; usar o mesmo modelo para images/ aqui e api/static/mascot/ lá.
- 8.5/marca: data-boar tem docs/COPYRIGHT_AND_TRADEMARK.md (copyright automático; marca registrada exige INPI/USPTO/EUIPO; ele também afirma mascote em BSD-3) e TERMS_OF_USE.md (nada sobre marca). Ler documentos inteiros antes de aconselhar.
- 8.5/marca: LICENSING_OPEN_CORE_AND_COMMERCIAL.md lido inteiro (rascunho de política): BSD não renuncia marca/trade dress de nome e mascote (linha 21); recomenda registro e TRADEMARK.md. A divergência a corrigir é o copyright da arte concedido em BSD (NOTICE, MASCOT, COPYRIGHT_AND_TRADEMARK).
- Rodada 8, contexto 530k: próximo passo = issue de marca no data-boar (ordem do operador), comentar #155, fechar rodada (custo) e pedir /clear. #152 segue no sim do operador.
- Issue de alinhamento aberta no data-boar: https://github.com/DataBoar/data-boar/issues/2457. #155 comentada.
- Rodada 8 encerrada (US$ 2,41). Próximo "continue": sim do operador na #154 (endereço, lugar, prontidão), "It does LGPD inventory", textos antigos nos commits; P4 medir contraste; PDF respondido sem commit.

## Rodada 9 em andamento (início 2026-12-04T01:35 UTC)
- Contexto: a sessão já abre perto de 136 mil tokens.
- #152 @32eb3f5 (revisor: ressalvas): não fazer push dos commits locais agora; subir uma vez, junto com as correções que dependem do operador.
- P4: criar tarefa 8.8 e issue; medir contraste (qa-senior) e levar a lista ao operador.
- 8.4 já implementada (#152); designs de 8.5/8.6 esperam a #152 (um agente por branch, main só por PR); 8.7 é trilha rápida.

- 8.9 (#158): FAQ "com senha: não" está errado; evidência e texto proposto na issue; DOCX não usa senha no código v1.8.0. Aguarda o operador (texto; entrar na #152; issue no data-boar).
- Rodada 9 encerrada. #157 medida (11 regras reprovam; 4 no hero, que o operador manda preservar; linha 9 é defeito de CSS em agende-demonstracao): operador decide ponto a ponto (P4). Pendentes: texto da #158, se entra na #152, issue no data-boar (DOCX/PPTX), sim da #154, "It does LGPD inventory", histórico de commits, PDF respondido. Compactação do PM não configurada.

## Rodada 10 em andamento (início 2026-12-04T01:55)
- Operador aprovou o texto da #158 e mandou juntar na #152. frontend-dev implementa; depois cyber (SHA novo) e revisor (conferência).
- DOCX/PPTX com senha: sem issue aberta no data-boar (#828 fechada); o operador cobra o PM de lá, não criar issue.
- Rodada 10 encerrada. #152 @df9cb54: segurança rodou, há advisory em rascunho (rótulo advisory-aberto) que bloqueia o merge e a pré-checagem; só o operador decide. Revisor ainda não conferiu esse head. EN da 8.9 não lido pelo operador. data-boar#2459 (bug, P0) = T17.1 no boar-pm, primeiro item da próxima PR épica.
- Operador (03/dez, chat): "para o merge, sim" (#154). Falta: operador fechar GHSA-rqvp e tirar advisory-aberto; prechecagem; revisor (sonnet) no df9cb54; merge-green --pm data-boar-site#152.

- Revisor em df9cb54: pode mesclar com ressalvas (comentário 7398893073). Trava do merge: review PENDING 6181961989 (operador resolve) e revisor republica como review. S15 com o operador. S12-S14 = 8.10 (#159).
- Rodada 11 encerrada. S15: operador mandou manter e corrigir no produto (avisado boar-pm). merge-green --pm recusou: operador roda `merge-green data-boar-site#152`. Depois do merge: evento merge nas issues, conferir site no ar, voltar ao main, levar commits locais e o branch memoria/revisor-pr152 na próxima PR (8.5 a 8.10).
- #152 mesclada pelo operador (326f414, 04/dez 02:48 UTC); FAQ conferido no ar. Branch de trabalho do PM: docs/pos-152 (commits locais, sem push, vão na próxima PR junto com memoria/revisor-pr152). Próximo: desenhos de 8.5 (#155) e 8.6 (#149); 8.7 (#156) e 8.10 (#159) trilha rápida; decidir antes uma PR épica só.

## Rodada 12 em andamento (início 2026-12-04T02:43:08)
- Contexto: a sessão já abre perto de 136 mil tokens (aviso contexto-pm 1).
- Branch de trabalho: docs/pos-152, no clone, commits locais assinados e sem trailers; sem push antes de mostrar o escopo ao operador (main só por PR).
- Uma PR épica: 8.5 (#155), 8.6 (#149), 8.7 (#156), 8.10 (#159) + memória/custos; falta trazer o branch local memoria/revisor-pr152.
- Próximos passos: (1) arquiteto desenha 8.5, 8.6 e P3 (#147); (2) 8.7 e 8.10 trilha rápida; (3) frontend-dev implementa; (4) mostrar escopo, abrir PR, cyber, revisor.
- contexto-pm 3 (344k): compactação automática não configurada; avisar o operador. #146/#147 sem linha no plano: perguntar ao operador. 8.5: sabatina com o operador (licença de images/ x data-boar#2457 aberta) antes do desenho. Em andamento: rótulos trilha rápida 156/159, 8.10 (parte do PM), arquiteto na 8.6.
- 04/dez: 8.6 desenhada; 8.6/8.7/8.10 feitas pelo dev externo opencode, um incremento por vez, com commit do PM.
- 04/dez: opencode concluiu os 4 incrementos e as mutações passaram.
- Rodada 12 encerrada (US$ 10,04). PARADA: mostrar o escopo e esperar o ok do operador para abrir a PR épica (8.6/8.7/8.10, Closes #149 #156 #159). Depois: check-all no SHA, PR pronta, cyber, revisor, merge; limpar o ambiente do dev externo. 8.5: marca/licença já está na data-boar#2457 (Owl -> boar-pm); alinhar o texto do site a ela, não perguntar de novo. #146/#147 fora do plano: perguntar.
