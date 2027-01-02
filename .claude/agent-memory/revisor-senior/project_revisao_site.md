---
name: revisao-site-armadilhas
description: Armadilhas já vistas ao revisar PRs do data-boar-site (Pages publica tudo, afirmações do produto, CI parcial, review pendente)
metadata:
  type: project
---

- O `pages-deploy.yml` sobe `path: .` com arquivos ocultos: `.claude/` e `docs/` vão ao ar no site. Ler todo diff de memória de agente como texto público; caminho privado ou detalhe pessoal é bloqueante. A pré-checagem não pega isso.
- Afirmação sobre o produto: conferir no `DataBoar/data-boar` pelo `gh api`, no código além da doc. `core/detector.py` soma os termos de ML padrão (com categorias sensíveis) aos da configuração; `core/licensing/tier_features.py` dá a faixa dos conectores.
- Promessa sobre relatório ou falha ("o bloqueio é registrado"): conferir o caminho de erro em cada formato e em cada conector (`on_read_barrier` e `save_failure`), com senha errada e sem senha. Texto aprovado com evidência "sem execução" se reproduz chamando a função do produto, da tag, em pasta temporária (`uv run --no-project --with`). Antes de classificar, ler a linha `-` do diff para saber se a promessa nasceu no PR ou já estava no `main`, e dizer isso na revisão.
- `docs/operacao.md` ("Honestidade comercial") veta preços e planos comerciais no site. Em todo texto sobre licença ou conector, ler a linha inteira antes de julgar ou sugerir; nomear plano pede exceção escrita do operador.
- Sugestão de redação minha vira texto publicado: antes de propor frase sobre detecção, ler a condição no código (e/ou, limites). Ex.: marca de menor exige nome de coluna de idade ou nascimento e valor abaixo do limite.
- O CI roda `build-en --check` e o sync do site-chrome por dentro de `tests/test_guardrails.py`; não achei no CI `test_site_surface` nem `test_faro_privacy`. Antes de dizer que o CI não cobre algo, procurar também em `tests/`, não só nos workflows.
- Correção de texto pode entrar só em pt: o corpo em EN mora no painel `data-lang-panel="en"` da própria página (`en/` é gerado), e a paridade testada não pega frase que faltou. Em cada bloco mudado, conferir o par (`git diff --word-diff`). Pedir ressalva sempre "em pt e EN" (`AGENTS.md`, paridade semântica).
- A triagem de segurança pode deixar um review `PENDING` no PR, e aí `gh pr review` falha (repetiu-se em duas rodadas do #152). Não enviar nem apagar rascunho alheio: publicar como comentário e avisar quem chamou.
- Na conferência, o mesmo PR pode ter ganho tarefa nova (no #152 entrou a #154): ler o diff inteiro desde o último head e a issue nova. Condição "antes de publicar" da issue sem registro vai na primeira linha de "Em aberto", porque `ressalvas` libera o merge pelo PM.
- No FAQ, conferir também o JSON-LD (`head.en.json`) contra o corpo visível em EN: no #160 a correção entrou só no JSON-LD.
- Reescrita em linguagem simples derruba o qualificador que limita a promessa (no #182, "API S3"): conferir o escopo contra os drivers do produto (`connectors/object_storage_driver.py`; `gcs` em `NOT_AVAILABLE_YET`) e se a descrição do PR não ficou citando o texto antigo.

**Why:** achados da revisão do PR #152.

**How to apply:** em todo PR do site, antes de dar o veredito.
