---
name: conferir-doc-produto
description: Onde o README do produto resume demais; conferir a doc técnica antes de escrever capacidade no site
metadata:
  type: reference
---

Antes de afirmar capacidade, ler a doc técnica do DataBoar/data-boar, não só o README:
- CNPJ alfanumérico é opcional (ligado na configuração) e confere só formato (`docs/SENSITIVITY_DETECTION.md`).
- Categorias sensíveis dependem de termos de ML/DL na configuração (mesmo arquivo).
- Alguns conectores (ex.: Power BI, Dataverse) têm faixa de licença em `core/licensing/tier_features.py`; não chamar de "núcleo aberto".
