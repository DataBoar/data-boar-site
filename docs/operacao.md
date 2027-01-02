# Operação — data-boar-site

Modo: autonomo
Duelo: não
Dev externo: opencode, em toda tarefa de implementação (ordem do operador, 03/dez/2026, no chat: "use o opencode como dev ext se precisar implementar algo")
Pausa: não
Contexto do PM: aviso=300000 passo=60000 janela=400000 (pedido do operador, 04/dez/2026; a trava ainda não lê esta linha, projectAgents#210: um aviso `[contexto-pm]` abaixo de 300 mil reais é só repetir o comando; anotar a memória a partir de 300 mil e de novo a cada 60 mil)
Segurança: modo=desligado (ordem do operador, 04/dez/2026, no chat: "desligue temporariamente o cyber sr por favor, ele fica impedindo progresso com comentarios FP entao mais atrapalha od q ajuda até ser corrigido"; temporário, só o operador religa)

Proteção do main: ruleset `main-branch-protection` ativo (conferido em 01/jan/2027); o `main` só anda por PR, também para plano e memória.

## Estado (01/jan/2027)

- Mescladas desde 04/dez: #160, #167, #176, #177, #178, #182 (em 02/jan/2027).
- Produto: linha pública v1.8.1, build recomendado v1.8.1.post2 (31/dez); a 1.8.1.post3 está na data-boar#2730, aberta.

## Regras vigentes

- **Merge (ordem do operador, 03/dez/2026):** no modo autônomo o PM pode mesclar, somente com `merge-green --pm data-boar-site#<n>` (uma PR por chamada, merge commit), quando o veredito do revisor cobrir o head atual e o wrapper aprovar todas as condições dele. Nunca squash, nunca `--auto`, nunca `gh pr merge` direto, nunca `--admin`. Se o wrapper recusar, ou no modo supervisionado, quem mescla é o operador. Agentes abrem a PR e entregam o veredito.
- **Mostrar o escopo antes de abrir a PR**; uma PR epic por tema, com `Closes #N` só quando a PR realmente fecha a issue.
- **Commits assinados (SSH)**, sem `Co-Authored-By` nem trailer de sessão de ferramenta; PR-only para o `main`; `scripts/check-all.sh` verde antes de abrir PR (doutrina em `AGENTS.md` e `docs/adr/ADR-0001`).
- **Honestidade comercial**: evidência, não conclusão jurídica; nenhuma capacidade ou plataforma afirmada sem evidência pública; o site é público (sem nomes de satélites privados, parceiros, clientes, preços ou planos comerciais). **Exceção por ordem do operador (14/nov/2026): os bestiais Sage Remora, Faithful Ferret, Stealthy Stoat e Keen Platypus podem ser nomeados, só com o que a documentação dos repos prova, sem link para os repos (privados), sem detalhe interno, sem nome de parceiro e sem texto jurídico; o que é simulado ou de demonstração vem rotulado.**
- **Nunca rascunho**, em PR nem em issue (ordem do operador, 12/nov/2026): a PR só abre pronta, com `check-all` de saída 0 no SHA exato e o "vai" do operador; trabalho em andamento fica em commit local.
- **Custo de CI**: cada PR reroda o pipeline inteiro; agrupar o trabalho de um tema numa PR só.
- **Implantação**: o site publica pelo GitHub Pages ao mesclar no `main`; a publicação de Releases de wheels (upload de assets) é ato do operador.

## Decisões pendentes do operador

| Assunto | Situação |
| --- | --- |
| Issues fora do plano (#162, #163, #165, #168–#175, #179, #180) | Dizer quais entram e em que ordem |
| Contraste de cor (P4, medição na #157) | Decidir se muda algo |
| Regra do Cursor `execution-priority-and-pr-batching.mdc` | Commit assinado local, nunca publicado. Publicar por PR ou descartar |

Registro: em 13/nov/2026 o operador mandou o PM criar a Release `wheelhouse-haiku-2026-11-04` (exceção pontual à regra de que o upload de Release é do operador) e, depois de a #101 mesclar e o `simple/` no ar ser conferido, remover a Release e a tag `wheelhouse-haiko-2026-11-04`. Decisão do operador (13/nov/2026): os wheels do Haiku ficam na Release, com o passo manual documentado, sem hospedar no Pages.

Ver o plano de gestão em [plano.md](plano.md).

## Decisões já tomadas

- **"Só Linux é suportado" saiu do site (14/nov/2026, ordem do operador):** o Windows tem caminho nativo por PyPI (`pipx install data-boar`, guia `windows.html`) e o macOS instala pelo PyPI; só o MSI está em construção. Evidência no CI do `data-boar`: job `test-windows` (suíte completa em `windows-latest` + smoke de `pip install`) e `homebrew-tap.yml` (instala e testa em `macos-15`; o CI não roda a suíte completa em macOS). O texto diz "instalação validada no CI" e não promete nível de suporte; Homebrew segue fora do site enquanto o data-boar#2156 estiver aberto. A regra de redação do `PLAN_SITE_ALIGN_1_8_0.md` que dizia o contrário está superada.
