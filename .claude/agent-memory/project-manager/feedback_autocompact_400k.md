---
name: autocompact-400k
description: O operador escolheu a janela de autocompactação em 400k; não pedir para mudar
metadata:
  type: feedback
---

A janela de autocompactação em 400k é escolha do operador (dita no chat em 03/dez/2026): segundo ele, é o que a Anthropic recomendou.

**Why:** o framework supõe compactação perto de 150k, e eu relatei como "não configurada", o que estava errado. As anotações antigas em [[project_wheelhouse_state]] dizendo isso estão superadas.

**How to apply:** não sugerir `/autocompact 150k` nem relatar a compactação como ausente. Diante do aviso `[contexto-pm]`, anotar a memória e seguir.
