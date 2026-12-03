---
name: conferir-doc-produto
description: Onde o README do produto resume demais; conferir a doc técnica antes de escrever capacidade no site
metadata:
  type: reference
---

Antes de afirmar capacidade, ler a doc técnica do DataBoar/data-boar, não só o README:
- CNPJ alfanumérico é opcional (ligado na configuração) e confere só formato (`docs/SENSITIVITY_DETECTION.md`).
- Categorias sensíveis: o motor já traz uma lista padrão de termos de ML (saúde, religião, opinião política, biometria e outros, em `core/detector.py`, `DEFAULT_ML_TERMS`); a configuração amplia, não substitui. DL é opcional e pede o extra e termos próprios.
- Conectores corporativos (Power BI, Dataverse, SharePoint, WebDAV, SMB/NFS) são Pro quando o licenciamento está em modo enforced (`core/licensing/tier_features.py`); SharePoint Online é Enterprise. Não chamar de "núcleo aberto".
