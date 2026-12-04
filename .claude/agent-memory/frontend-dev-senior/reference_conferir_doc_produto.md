---
name: conferir-doc-produto
description: Onde o README do produto resume demais; conferir a doc técnica antes de escrever capacidade no site
metadata:
  type: reference
---

Antes de afirmar capacidade, ler a doc técnica do DataBoar/data-boar, não só o README:
- CNPJ alfanumérico é opcional (ligado na configuração) e confere só formato (`docs/SENSITIVITY_DETECTION.md`).
- Categorias sensíveis: o motor já traz uma lista padrão de termos de ML (saúde, religião, opinião política, biometria e outros, em `core/detector.py`, `DEFAULT_ML_TERMS`); a configuração amplia, não substitui. DL é opcional e pede o extra e termos próprios.
- Parte dos conectores corporativos é recurso comercial, liberado conforme a licença (conferir em `core/licensing/tier_features.py`); no site, não citar nome de faixa e não chamar de "núcleo aberto". Listas de conectores no texto usam "entre eles".
- Arquivos com senha (#158, texto aprovado pelo operador): sim para PDF, ZIP (ZipCrypto) e 7z (extra de compactados), com a senha no config.yaml; Excel com senha não. Não afirmar DOCX nem PPTX (o `docs/USAGE.md` cita, o código não confirma).
- Menor: o motor só marca com nome de coluna de idade ou nascimento E valor abaixo do limite (configurável, 18 por padrão; `_detect_possible_minor`).
