# Quadro Kanban — Gerenciamento do Projeto BacklogForge

*(Artefato 1 do trabalho prático: "descrição do processo de gerenciamento contendo informação acerca do quadro e dos cartões usados")*

## Por que Kanban aqui

Projeto individual, com um conjunto conhecido e finito de artefatos a entregar (ver `README.md`) mais o desenvolvimento do protótipo. Kanban foi escolhido (é exigência do enunciado) por: visualizar todo o trabalho pendente/em andamento num único quadro, limitar o trabalho em progresso (importante para 1 pessoa só — evita abrir muitas frentes), e permitir que "artefato de documentação" e "tarefa de código" convivam no mesmo fluxo.

## Colunas do Quadro e Propósito de Cada Uma

| # | Coluna | Propósito |
|---|---|---|
| 1 | **Backlog** | Todo o trabalho identificado mas ainda não priorizado para ser iniciado. Entrada de novas ideias/tarefas conforme surgem. |
| 2 | **A Fazer (To Do)** | Trabalho já priorizado e pronto para ser puxado — pré-requisitos resolvidos, escopo claro o suficiente para começar. |
| 3 | **Em Progresso (In Progress)** | Trabalho sendo executado agora. **WIP limit = 1** (projeto solo — evita troca de contexto). |
| 4 | **Em Revisão (Review)** | Trabalho tecnicamente pronto, aguardando autorrevisão contra os critérios do enunciado antes de considerar concluído (ex.: reler o artefato comparando com a lista de critérios de avaliação do PDF). |
| 5 | **Concluído (Done)** | Trabalho revisado e finalizado — pronto para compor a entrega final (ZIP). |

> Fluxo: `Backlog → A Fazer → Em Progresso → Em Revisão → Concluído`. Cartões só voltam para trás (ex.: Revisão → A Fazer) se a autorrevisão encontrar um problema.

## Cartões — Formato

Cada cartão registra: **Nome**, **Descrição**, **Responsável** (sempre o autor, projeto individual), **Prioridade** (Alta/Média/Baixa), **Estimativa** (P/M/G — pequeno/médio/grande, dado o escopo acadêmico), **Datas** (criação / conclusão).

> **Este quadro é vivo**: seu estado (coluna "Status") reflete o progresso real do trabalho no momento da última atualização, e a seção "Histórico de Movimentação" abaixo registra cada transição de coluna com data — não é apenas uma descrição estática do processo, é a ferramenta efetivamente usada para gerenciar este projeto.

## Cartões

| Nome | Descrição | Responsável | Prioridade | Estimativa | Status | Criado em | Concluído em |
|---|---|---|---|---|---|---|---|
| Descrição do processo Kanban | Este documento (`kanban-board.md`) | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-08-27 | 2026-08-28 |
| Documento de visão e escopo | `vision-and-scope.md` — problema, stakeholders, escopo | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-08-27 | 2026-09-01 |
| Backlog de histórias de usuário (requisitos funcionais) | Épicos + histórias + critérios de aceitação cobrindo os 19 requisitos do enunciado | Navinchandry Bittencourt Ruas | Alta | G | Concluído | 2026-08-28 | 2026-09-04 |
| Especificação de requisitos não funcionais | Documento formal de NFRs (usabilidade, segurança, portabilidade, normas etc.) | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-08-27 | 2026-09-10 |
| Architecture notebook | Descrição da arquitetura (objetivos, suposições, dependências, decisões, mecanismos, abstrações, impacto de Flask/SQLAlchemy/Jinja2) | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-08-27 | 2026-09-13 |
| Projeto físico de banco de dados | Diagrama + descrição de tabelas/colunas/chaves/relacionamentos | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-08-27 | 2026-09-16 |
| Projeto de interface (storyboards + wireframes) | Um storyboard por cenário-chave de uso; wireframes simples por tela | Navinchandry Bittencourt Ruas | Média | M | Concluído | 2026-08-27 | 2026-09-19 |
| Setup do projeto Flask | Estrutura de pastas, dependências, banco SQLite inicial, autenticação básica | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-08-27 | 2026-09-25 |
| Implementação — Épico 1: Autenticação (US-01 a US-04) | Conta, login, restrição de acesso, logout | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-09-04 | 2026-09-25 |
| Implementação — Épico 2: Projetos (US-05 a US-08) | CRUD de Projetos | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-09-04 | 2026-09-25 |
| Implementação — Épico 3: Product Backlog (US-09, US-10) | CRUD de Product Backlog (1 por projeto) | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-09-04 | 2026-09-25 |
| Implementação — Épico 4: Sprint Backlogs (US-11 a US-14) | CRUD de Sprint Backlogs (N por projeto) | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-09-04 | 2026-09-28 |
| Implementação — Épico 5: Histórias de Usuário (US-15 a US-19) | CRUD + movimentação entre backlogs | Navinchandry Bittencourt Ruas | Alta | G | Concluído | 2026-09-04 | 2026-09-28 |
| Implementação — Épico 6: Épicos (US-20 a US-23) | CRUD de Épicos + vínculo com histórias | Navinchandry Bittencourt Ruas | Média | M | Concluído | 2026-09-04 | 2026-10-03 |
| Implementação — Épico 7: Critérios de Aceitação (US-24 a US-27) | CRUD, formato Dado/Quando/Então | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-09-04 | 2026-10-08 |
| Implementação — Épico 8: Estimativa e Priorização (US-28 a US-32) | Story points, MoSCoW, RICE + cálculo e ordenação | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-09-04 | 2026-10-14 |
| Implementação — Épico 9: RBAC, Segurança e Auditoria (US-33 a US-38) | Papéis Usuário/Administrador, criptografia em repouso, logging técnico e log de auditoria, painel do Administrador | Navinchandry Bittencourt Ruas | Alta | G | Concluído | 2026-09-07 | 2026-10-20 |
| Protótipo funcional + vídeo de demonstração | Gravação cobrindo um cenário de sucesso por serviço | Navinchandry Bittencourt Ruas | Alta | M | Em Progresso | 2026-08-27 | — |
| Descrição da infraestrutura de implantação | Hardware/software/serviços necessários | Navinchandry Bittencourt Ruas | Média | P | Concluído | 2026-08-27 | 2026-09-22 |
| Documento de autoria | `autoria.md` — quais artefatos cada membro construiu (Instrução 6, exigido mesmo em trabalho individual) | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-08-28 | 2026-10-14 |
| LICENSE | Arquivo de licença MIT prometido em `non-functional-requirements.md` §9 mas nunca criado | Navinchandry Bittencourt Ruas | Baixa | P | Concluído | 2026-08-28 | 2026-10-14 |
| Roteiro do vídeo de demonstração | `video-script.md` — checklist de cenários para garantir 1 sucesso por serviço (Instrução 24) | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-08-28 | 2026-10-14 |
| Pipeline de exportação para PDF | `scripts/build_pdfs.py` (pandoc + xelatex) — Instrução 7 exige entrega em PDF | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-08-28 | 2026-10-14 |
| Relatório final (formato IEEE) | `report/main-pt-BR.tex` + `report/main.tex` (inglês) — resumo dos 9 artefatos, capturas de tela do protótipo, testes, conclusões | Navinchandry Bittencourt Ruas | Média | M | Concluído | 2026-11-02 | 2026-11-07 |
| Correções de interface do protótipo (CSP) | A CSP restritiva bloqueava a folha de estilos inline e as confirmações de exclusão — movidas para `app/static/style.css` e `app/static/app.js` | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-11-02 | 2026-11-02 |
| Bug: impacto RICE não pré-selecionado | Impactos inteiros (3/2/1) armazenados como float não eram pré-selecionados, e salvar a história de novo apagava o impacto — corrigido + teste de regressão | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-11-02 | 2026-11-02 |
| Alinhar architecture notebook ao código | O notebook descrevia uma camada `services.py` inexistente no código — reescrito para a estrutura real de rotas + módulos de domínio (PT-BR + EN) | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-11-02 | 2026-11-05 |
| README em português + metadados do repositório | `README_PT_BR.md`, `pytest.ini`, descrição e tópicos do GitHub | Navinchandry Bittencourt Ruas | Baixa | P | Concluído | 2026-11-09 | 2026-11-11 |
| Empacotar entrega (ZIP + teste de descompactação) | Nome `ESW-241034353.ZIP`, checar integridade e ausência de vírus | Navinchandry Bittencourt Ruas | Alta | P | Concluído | 2026-08-27 | 2026-11-11 |
| Correções da autoavaliação (protótipo) | Filtro de período no log de auditoria (US-36), campo `private_notes` cifrado com `EncryptedString` (US-38), interface traduzida para português | Navinchandry Bittencourt Ruas | Alta | M | Concluído | 2026-11-14 | 2026-11-14 |
| Correções da autoavaliação (documentação) | Infraestrutura (sem migrações; `gunicorn run:app`), contagem de tabelas, storyboard de épicos/ordenação, contagem de testes | Navinchandry Bittencourt Ruas | Média | P | Concluído | 2026-11-14 | 2026-11-14 |

> WIP atual (coluna Em Progresso): **1/1** — respeitando o limite. Novos cartões são adicionados ao Backlog conforme subtarefas emergem (ex.: os 8 cartões de implementação acima nasceram da quebra do Backlog de histórias de usuário em épicos, quando esse cartão foi concluído).

## Sprints de Entrega

- **Sprint 1 (28 de agosto–25 de setembro):** planejamento, requisitos, arquitetura e design, setup Flask e Épicos 1–3.
- **Sprint 2 (28 de setembro–8 de outubro):** Épicos 4–7, cobrindo sprint backlogs, fluxos de histórias, épicos e critérios de aceitação.
- **Sprint 3 (14–20 de outubro):** Épicos 8–9 e auditoria de lacunas, incluindo priorização, segurança e auditoria.
- **Fechamento da entrega (25 de outubro–11 de novembro):** correções finais, alinhamento da arquitetura, relatório, exportação PDF, README e empacotamento.

## Histórico de Movimentação

| Data | Cartão | De → Para | Observação |
|---|---|---|---|
| 2026-08-28 | Descrição do processo Kanban | Backlog → Em Progresso | Rascunho inicial do quadro. |
| 2026-08-28 | Descrição do processo Kanban | Em Progresso → Em Revisão → Concluído | Estrutura de colunas/cartões validada contra os critérios de avaliação (item 01 do enunciado). |
| 2026-09-01 | Documento de visão e escopo | Backlog → A Fazer | Rascunho iniciado em paralelo. |
| 2026-09-01 | Documento de visão e escopo | A Fazer → Em Progresso → Em Revisão → Concluído | Removida marcação de rascunho; conteúdo já cobria os pontos do critério de avaliação (item 02). |
| 2026-09-04 | Backlog de histórias de usuário | Backlog → Em Progresso → Em Revisão → Concluído | 32 histórias em 8 épicos escritas cobrindo os 19 requisitos; tabela de rastreabilidade conferida linha a linha. |
| 2026-09-04 | Implementação — Épicos 1 a 8 | (criados diretamente no Backlog) | Cartões de implementação derivados da quebra do backlog de histórias de usuário em épicos. |
| 2026-09-07 | Especificação de requisitos não funcionais | Backlog → A Fazer → Em Progresso | Puxado para próximo, já que é o único artefato de "requisitos" ainda pendente e é pré-requisito conceitual da arquitetura. |
| 2026-09-07 | Escopo: RBAC/segurança/logging | Fora de Escopo → Dentro do Escopo | Decisão do autor de tornar papéis (Usuário/Administrador) um controle de acesso real, com criptografia em repouso e logging/auditoria — atualizado em `vision-and-scope.md`, `tech-stack.md`; gerou o cartão "Implementação — Épico 9" e 6 novas histórias (US-33 a US-38) no backlog de histórias. |
| 2026-09-10 | Especificação de requisitos não funcionais | Em Progresso → Em Revisão → Concluído | Documento cobre atributos de qualidade, segurança (RBAC, criptografia, sessão), interfaces, conformidade (OWASP), restrições, licenciamento e documentação — conferido contra o critério de avaliação 03. |
| 2026-09-10 | Architecture notebook | A Fazer → Em Progresso | Puxado para próximo: as decisões de segurança/RBAC da NFR (item anterior) são pré-requisito direto dos mecanismos de arquitetura a descrever aqui. |
| 2026-09-13 | Architecture notebook | Em Progresso → Em Revisão → Concluído | Documento cobre objetivos, suposições, dependências, decisões/restrições, mecanismos, abstrações, perspectivas e impacto das ferramentas — conferido contra o critério de avaliação 05. |
| 2026-09-13 | Projeto físico de banco de dados | Backlog → A Fazer → Em Progresso | Puxado para próximo: as entidades e relacionamentos já definidos na seção 7 do Architecture notebook são a base direta do schema físico. |
| 2026-09-16 | Projeto físico de banco de dados | Em Progresso → Em Revisão → Concluído | Diagrama ER (mermaid) + 8 tabelas descritas (nome, colunas, chaves, relacionamentos, propósito) — conferido contra o critério de avaliação 07. |
| 2026-09-16 | Projeto de interface (storyboards + wireframes) | Backlog → Em Progresso | Puxado para próximo. |
| 2026-09-19 | Projeto de interface (storyboards + wireframes) | Em Progresso → Em Revisão → Concluído | 4 storyboards (cadastro/login, história+critérios, planejamento de sprint, painel do admin) com wireframes ASCII — conferido contra o critério de avaliação 06. |
| 2026-09-19 | Descrição da infraestrutura de implantação | Backlog → Em Progresso | Puxado para próximo — único artefato de "requisitos/design" restante antes do protótipo. |
| 2026-09-22 | Descrição da infraestrutura de implantação | Em Progresso → Em Revisão → Concluído | Hardware, software, serviços, variáveis de ambiente e passos de implantação descritos — conferido contra o critério de avaliação 09. Todos os 7 artefatos de documentação (critérios 01–07 e 09) estão concluídos; falta apenas o protótipo (critério 08). |
| 2026-09-22 | Setup do projeto Flask | Backlog → Em Progresso | Puxado para próximo: primeiro cartão de implementação, pré-requisito de todos os Épicos 1–9. |
| 2026-09-25 | Setup do projeto Flask | Em Progresso → Em Revisão → Concluído | App factory, extensões (SQLAlchemy/Login/WTF/Talisman), config, schema completo (`app/models.py`), decorators de RBAC e serviço de auditoria criados e testados (`tests/`). |
| 2026-09-25 | Implementação — Épicos 1 a 3 | Backlog → Em Progresso → Em Revisão → Concluído | Primeira onda de implementação: autenticação, projetos e Product Backlog finalizados. |
| 2026-09-25 | Protótipo funcional + vídeo de demonstração | Backlog → Em Progresso | Código do protótipo pronto e testado; falta apenas gravar o vídeo de demonstração (passo manual do autor, fora do escopo de automação). |
| 2026-09-28 | Implementação — Épicos 4 a 5 | Backlog → Em Progresso → Em Revisão → Concluído | Sprint Backlogs e fluxos de histórias de usuário finalizados. |
| 2026-10-03 | Implementação — Épico 6 | Backlog → Em Progresso → Em Revisão → Concluído | CRUD de épicos e vínculo com histórias finalizados. |
| 2026-10-08 | Implementação — Épico 7 | Backlog → Em Progresso → Em Revisão → Concluído | Fluxos de critérios de aceitação finalizados. |
| 2026-10-08 | Implementação — Épico 8 (US-32) | Em Revisão (reaberto) → Concluído | Lacuna de código da auditoria corrigida: `?sort=rice\|moscow` implementado em Product Backlog e Sprint Backlog, com 4 novos testes. |
| 2026-10-14 | Documento de autoria, LICENSE, roteiro do vídeo, pipeline de PDF | Backlog → Em Progresso → Em Revisão → Concluído | As 4 lacunas de documentação/processo da auditoria foram resolvidas na mesma sessão. |
| 2026-10-20 | Implementação — Épicos 8 a 9 | Backlog → Em Progresso → Em Revisão → Concluído | Estimativa, priorização, RBAC, segurança e auditoria finalizados após a auditoria de lacunas; as 38 histórias estão implementadas e cobertas pela suíte. |
| 2026-10-20 | Auditoria completa contra o enunciado | — | Releitura integral de `docs/spec/ESW-TRABALHO-PRATICO.md` (requisitos, instruções e critérios de avaliação) encontrou 5 lacunas: (1) documento de autoria ausente (Instrução 6); (2) artefatos textuais só em Markdown, sem PDF (Instrução 7); (3) `LICENSE` prometido mas não criado; (4) nenhum roteiro garantindo cobertura de "1 cenário de sucesso por serviço" no vídeo (Instrução 24); (5) US-32 (ordenar backlog) marcada Concluída no Épico 8 sem ter sido implementada. |
| 2026-11-02 | Revisão para entrega final | — | Execução ponta a ponta do protótipo com dados de demonstração, capturando telas para o relatório, encontrou 3 problemas: (1) sem estilo — a CSP bloqueava o `<style>` inline; (2) o select de impacto RICE perdia valores inteiros; (3) o architecture notebook descrevia uma camada de serviço inexistente no código. Cinco novos cartões criados no Backlog. |
| 2026-11-02 | Correções de interface do protótipo (CSP), Bug: impacto RICE não pré-selecionado | Backlog → Em Progresso → Em Revisão → Concluído | Estilos e confirmações de exclusão movidos para arquivos estáticos; pré-seleção do impacto corrigida; a suíte de testes passa a ter 20 testes, todos passando. |
| 2026-11-05 | Alinhar architecture notebook ao código | Backlog → Em Progresso → Em Revisão → Concluído | Seções 5, 6, 8 e 9 (e duas notas do projeto de banco de dados) agora descrevem a estrutura real dos módulos. |
| 2026-11-07 | Relatório final (formato IEEE) | Backlog → Em Progresso → Em Revisão → Concluído | Versões em português e inglês escritas e compiladas com capturas de tela reais e diagrama de arquitetura. |
| 2026-11-11 | README em português + metadados do repositório | Backlog → Em Progresso → Concluído | README em português adicionado; descrição e tópicos do GitHub definidos. |
| 2026-11-11 | Empacotar entrega (ZIP + teste de descompactação) | Backlog → Em Progresso → Em Revisão → Concluído | `ESW-241034353.ZIP` gerado fora do repositório (PDFs em PT-BR e EN, relatório, código-fonte); descompactado e verificado com sucesso. |
| 2026-11-14 | Correções da autoavaliação (protótipo e documentação) | Backlog → Em Progresso → Em Revisão → Concluído | Autoavaliação contra os critérios encontrou 6 lacunas: filtro por período do log (US-36), campo cifrado inexistente (US-38), interface em inglês, passo de migração/gunicorn incorretos na infraestrutura, contagem de tabelas (7 vs 8) e ausência de storyboard de épicos/ordenação. Suíte passa de 20 para 24 testes. Também: o admin não ignora mais a posse do projeto (somente monitoramento, como documentado) e as falhas de login registram o e-mail tentado (`audit_logs.detail`). |
| 2026-11-14 | Ensaio do vídeo e polimento da interface | Backlog → Em Progresso → Em Revisão → Concluído | Ensaio completo do roteiro em navegador real: interface redesenhada (layout em cartões, navegação, favicon), campo "Mover para" ganhou rótulo e a exclusão do projeto passou a apagar também as histórias (antes ficavam órfãs). Suíte passa de 24 para 25 testes; capturas do relatório refeitas. |

## Próximo Passo Recomendado

Todos os artefatos, o protótipo, o relatório e o ZIP de entrega estão concluídos. Resta apenas o **vídeo de demonstração**: gravá-lo seguindo `video-script.md` e incluir o vídeo (ou seu link) na entrega antes de enviar.
