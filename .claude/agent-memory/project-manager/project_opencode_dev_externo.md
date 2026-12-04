---
name: opencode-dev-externo
description: O opencode é o dev externo das implementações do site; o que ele erra e como conferir
metadata:
  type: project
---

Ordem do operador (03/dez, chat): usar o opencode como dev externo quando precisar implementar (linha `Dev externo:` do `docs/operacao.md`). Operação pela TUI no herdr, um incremento por prompt, commit do PM.

**Why:** na primeira rodada (modelo Auto) entregou tudo, mas com teste mais rígido que o desenho, painel `data-lang-panel="en"` sem atualizar com os testes verdes, releitura em loop do `en/` gerado e tentativa de reescrever arquivo por heredoc.

**How to apply:** depois de cada incremento, ler o diff e contar o texto novo e o antigo na fonte pt, no painel EN, no `en/` e no `head.en.json`; os testes não pegam frase que faltou.
