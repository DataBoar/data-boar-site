---
name: autocompact-400k
description: O operador escolheu a janela de autocompactação em 400k; não pedir para mudar
metadata:
  type: feedback
---

A janela de autocompactação em 400k é escolha do operador (dita no chat em 03/dez/2026): segundo ele, é o que a Anthropic recomendou.

**Why:** o framework supõe compactação perto de 150k, e eu relatei como "não configurada", o que estava errado. As anotações antigas em [[project_wheelhouse_state]] dizendo isso estão superadas.

**How to apply:** não sugerir `/autocompact 150k` nem relatar a compactação como ausente. Os limites do aviso estão na linha `Contexto do PM:` do `docs/operacao.md` (04/dez/2026: aviso em ~300 mil, repete a cada ~60 mil). Abaixo disso, repetir o comando e seguir; a partir disso, anotar a memória. A trava conta em dobro em turno com advisor até o projectAgents#210.
