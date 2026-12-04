---
name: project-base-ausente
description: data-boar-site não tem docs/arquitetura.md nem docs/decisoes.md; decisões vivem em docs/adr (Proposed, só HITL aceita); guardrails em tests/test_guardrails.py
metadata:
  type: project
---

Em 03/dez/2026 o repo não tinha `docs/arquitetura.md` nem `docs/decisoes.md`; o primeiro desenho foi `docs/desenho/8.6.md`. Decisões do repo ficam em `docs/adr/` (ADR-0001, formato UMADR, nasce Proposed e só o HITL aceita).

**Why:** o repo é site estático com doutrina própria (AGENTS.md + ADR-0001); criar `docs/decisoes.md` paralelo duplicaria o registro de decisões.

**How to apply:** não criar `docs/decisoes.md`; decisão nova vira ADR Proposed em `docs/adr/` ou "nenhuma nova" no desenho. Guardrail novo = classe aditiva em `tests/test_guardrails.py` (CI roda `unittest tests.test_guardrails`). Texto de agente não pode citar literalmente os regex de `AntiOverclaim` (casa consigo mesmo). Skills de terceiros fixadas por hash em `skills-lock.json`: não editar. A base da arquitetura ainda não foi pedida ([[skill-base-arquitetura]]).
