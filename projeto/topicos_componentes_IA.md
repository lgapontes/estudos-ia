# Guia de estudos — Componentes e técnicas para trabalhar com IA em desenvolvimento de software

> **Base do material:** vídeo enviado nesta conversa (`snapinsta-1796842038675.mp4`, aproximadamente 2min23s).
>
> **Critério de leitura:** o vídeo apresenta uma sequência visual de “peças” e exemplos de instruções para um agente de programação. Alguns nomes não aparecem integralmente ou estão parcialmente encobertos; nesses casos, o tópico foi nomeado a partir do texto legível e do objeto mostrado, sem atribuir ao vídeo conceitos que não estejam sustentados pelas imagens. Os aprofundamentos e links abaixo complementam o conteúdo com documentação e literatura técnica.

## 1. Visão geral do que o vídeo apresenta

O vídeo ilustra um fluxo de trabalho com um agente de programação (a interface aparenta ser de um agente executado no terminal, em um repositório). Entre as instruções legíveis estão:

- “implementa o checkout novo”;
- resumir a sessão e começar outra;
- perguntar quando faltar informação;
- responder somente com o *diff*;
- seguir exemplos;
- revisar contra critérios antes de entregar;
- separar instruções, código e log;
- explicar a abordagem antes de codificar;
- usar um modelo com *thinking*;
- mapear, propor e depois executar;
- propor três arquiteturas e compará-las;
- revisar como especialista em segurança;
- escrever o prompt para a tarefa.

O vídeo também mostra objetos/etiquetas que permitem identificar as seguintes áreas: **repositório**, **agente**, **resumo de sessão**, **exemplos**, **critérios**, **logs**, **modo de raciocínio (*thinking*)**, **planejamento**, **Tree of Thoughts**, **revisor/persona** e **metaprompting**.

Esses elementos não são todos “componentes de IA” no mesmo sentido. Alguns são partes da arquitetura de um agente; outros são técnicas de prompting, práticas de engenharia de software ou mecanismos de controle de qualidade.

## 2. Repositório, contexto do projeto e instruções persistentes

### 2.1. O que estudar

O repositório é a fonte de contexto do projeto: código-fonte, estrutura de pastas, documentação, testes, configurações e histórico de alterações. Um agente de programação precisa compreender esse contexto antes de alterar arquivos.

Estude:

- organização de repositórios e convenções de projeto;
- leitura e navegação de código existente;
- documentação de arquitetura e decisões técnicas;
- arquivos de instruções para agentes (por exemplo, `AGENTS.md`, `CLAUDE.md` ou equivalentes);
- instruções globais versus instruções específicas de diretórios;
- hierarquia, precedência e conflito entre instruções;
- gestão de contexto: o que deve estar sempre disponível e o que deve ser consultado sob demanda;
- diferença entre documentação descritiva e verificações executáveis.

### 2.2. Questões para aprofundar

1. Como o agente descobre quais arquivos são relevantes para uma tarefa?
2. Como evitar instruções longas, redundantes ou contraditórias?
3. Como garantir que uma regra importante seja efetivamente verificada, em vez de apenas mencionada em um arquivo?
4. Como separar regras permanentes do projeto de informações temporárias de uma sessão?
5. Como registrar decisões arquiteturais para que o agente não volte a propor soluções já descartadas?

### 2.3. Aplicação prática

Crie um repositório pequeno com:

- um arquivo de visão geral do projeto;
- um arquivo de arquitetura;
- instruções curtas para o agente;
- regras específicas por módulo;
- testes automatizados que verifiquem as regras críticas.

Peça ao agente para implementar uma alteração simples. Depois confira quais arquivos ele consultou, quais instruções aplicou e se os testes realmente validaram o resultado.

### 2.4. Leituras e documentação

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Anthropic — Steering Claude Code: CLAUDE.md, skills, hooks, rules e subagents](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
- [Documentação do GitHub Copilot — Custom instructions](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot)
- [Documentação do Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview)
- [Documentação do Cursor](https://docs.cursor.com/)

## 3. Agentes de IA e arquitetura agentiva

### 3.1. O que é um agente

Um agente de IA é um sistema que usa um modelo para interpretar um objetivo, decidir próximos passos e, quando autorizado, interagir com ferramentas ou ambientes externos. Em desenvolvimento de software, isso pode envolver ler arquivos, pesquisar símbolos, editar código, executar testes, consultar documentação e apresentar alterações.

É importante distinguir:

- **LLM/modelo:** componente que interpreta e gera conteúdo;
- **agente:** aplicação que coordena modelo, contexto, ferramentas, estado e ciclo de execução;
- **ferramentas:** operações externas disponibilizadas ao agente;
- **ambiente:** repositório, terminal, IDE, navegador, banco de dados etc.;
- **orquestração:** lógica que determina a ordem das etapas e o tratamento dos resultados.

### 3.2. Tópicos de estudo

- arquitetura de agentes e ciclos *observe–plan–act*;
- chamada de ferramentas (*tool/function calling*);
- definição de ferramentas com parâmetros estruturados;
- planejamento e decomposição de tarefas;
- estado da execução e memória;
- tratamento de erros e repetição de operações;
- limites de autonomia e aprovação humana;
- agentes especializados e subagentes;
- execução paralela versus sequencial;
- protocolos de integração, incluindo MCP (*Model Context Protocol*);
- observabilidade e rastreabilidade de ações.

### 3.3. Exercício

Desenhe um agente que receba “implemente uma nova tela de checkout” e tenha ferramentas para:

1. listar arquivos;
2. pesquisar componentes existentes;
3. ler arquivos;
4. propor um plano;
5. editar arquivos;
6. executar testes;
7. mostrar o diff;
8. aguardar aprovação antes de operações de risco.

Defina quais etapas podem ocorrer sem aprovação e quais exigem confirmação.

### 3.4. Leituras

- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- [OpenAI — Function calling](https://platform.openai.com/docs/guides/function-calling)
- [Model Context Protocol — Documentação](https://modelcontextprotocol.io/introduction)
- [LangGraph — Conceitos e visão geral](https://docs.langchain.com/oss/python/langgraph/overview)

## 4. Gestão de contexto, resumo de sessão e continuidade

O vídeo mostra a instrução “resume a sessão e começa outra”. Isso aponta para gestão de contexto e continuidade de trabalho entre sessões.

### 4.1. Por que isso importa

Conversas longas acumulam decisões, tentativas, arquivos alterados, erros e hipóteses. Quando o contexto fica grande ou uma nova sessão é iniciada, informações importantes podem se perder. Um resumo útil deve preservar o estado de trabalho, não apenas contar o que aconteceu.

### 4.2. O que um bom resumo de sessão deve conter

- objetivo original;
- escopo incluído e excluído;
- arquitetura e decisões já tomadas;
- arquivos consultados ou modificados;
- alterações concluídas;
- testes executados e respectivos resultados;
- problemas ainda abertos;
- hipóteses não confirmadas;
- próximos passos concretos;
- comandos relevantes para retomar o trabalho.

### 4.3. Tópicos de estudo

- janela de contexto e limites de tokens;
- sumarização de conversas;
- memória de curto e longo prazo em agentes;
- compactação de contexto (*context compaction*);
- recuperação seletiva de informações;
- estado persistente em workflows;
- diferença entre histórico bruto, resumo e fonte de verdade;
- prevenção de perda ou distorção de decisões.

### 4.4. Exercício

Interrompa uma tarefa no meio, gere um resumo estruturado e inicie uma nova sessão usando somente esse resumo e o repositório. Avalie se o agente consegue continuar sem inventar decisões nem repetir trabalho.

### 4.5. Leituras

- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [OpenAI — Conversation state](https://platform.openai.com/docs/guides/conversation-state)

## 5. Engenharia de prompts e instruções operacionais

O vídeo mostra comandos curtos que delimitam o comportamento esperado: perguntar se faltar informação, responder somente com o diff, mapear antes de executar e revisar antes de entregar.

### 5.1. Fundamentos

Engenharia de prompts é a prática de estruturar instruções, contexto, exemplos e formato de saída para orientar o modelo. Em sistemas de agentes, o prompt não é apenas uma pergunta: pode definir objetivo, restrições, ferramentas disponíveis, critérios de sucesso e política de ação.

### 5.2. Tópicos de estudo

- instruções de sistema, desenvolvedor e usuário;
- hierarquia e separação de instruções;
- definição de objetivo e escopo;
- restrições e critérios de aceitação;
- formato de saída estruturado;
- prompts com etapas sequenciais;
- exemplos positivos e negativos;
- delimitação de dados não confiáveis;
- prompts reutilizáveis e templates;
- engenharia de contexto versus engenharia de prompts;
- testes e versionamento de prompts.

### 5.3. Estrutura recomendada para um prompt de tarefa de programação

1. **Objetivo:** o que deve ser construído ou alterado.
2. **Contexto:** arquitetura, tecnologias e comportamento atual.
3. **Escopo:** o que pode e o que não pode ser modificado.
4. **Restrições:** compatibilidade, padrões, segurança e desempenho.
5. **Plano:** análise e proposta antes da implementação, quando necessário.
6. **Critérios de aceitação:** condições objetivas para considerar a tarefa concluída.
7. **Verificação:** testes, lint, análise de diff e revisão.
8. **Entrega:** arquivos alterados, resultados e limitações conhecidas.

### 5.4. Exercício

Escreva três versões de um prompt para a mesma tarefa: uma vaga, uma estruturada e outra com exemplos. Compare a qualidade do código, a aderência ao escopo, o número de retrabalhos e o custo de execução.

### 5.5. Leituras

- [Anthropic — Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI — Prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)
- [Google — Prompt design strategies](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-design-strategies)

## 6. Few-shot prompting e exemplos de referência

O vídeo mostra a instrução “segue esses dois exemplos”. Isso corresponde ao uso de exemplos no prompt, frequentemente chamado de *few-shot prompting* ou *multishot prompting*.

### 6.1. Conceito

Em vez de apenas descrever o comportamento esperado, são fornecidos exemplos de entrada e saída. O modelo usa esses exemplos como referência para reproduzir padrões de formato, estilo, decisões ou classificação.

### 6.2. O que estudar

- zero-shot, one-shot e few-shot;
- seleção de exemplos representativos;
- exemplos positivos, negativos e casos-limite;
- diversidade dos exemplos;
- exemplos de formato versus exemplos de raciocínio;
- viés causado por exemplos muito semelhantes;
- exemplos contraditórios;
- exemplos dinâmicos recuperados de uma base;
- avaliação com dados que não foram usados como exemplos.

### 6.3. Boas práticas

- usar exemplos próximos da tarefa real;
- cobrir situações comuns e exceções;
- evitar exemplos ambíguos ou incorretos;
- separar claramente instruções e exemplos;
- não confundir exemplo ilustrativo com regra obrigatória;
- testar se o modelo generaliza para casos inéditos.

### 6.4. Exercício

Monte um conjunto com 10 pares de solicitação e resposta esperada para uma tarefa de programação. Reserve outros casos, nunca mostrados ao modelo, para avaliar se os exemplos melhoraram a generalização.

### 6.5. Leituras

- [Anthropic — Prompting best practices: use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI — Prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)

## 7. Critérios de aceitação, avaliação e testes de qualidade

O vídeo mostra uma lista de critérios e a instrução “revisa contra os critérios antes de entregar”. Isso é uma prática de validação baseada em critérios explícitos.

### 7.1. O que estudar

- requisitos funcionais e não funcionais;
- critérios de aceitação;
- definição de pronto (*Definition of Done*);
- testes unitários, integração e ponta a ponta;
- análise estática, lint e formatação;
- testes de regressão;
- avaliação de respostas de LLM (*LLM evaluation*);
- conjuntos de avaliação (*eval datasets*);
- métricas de qualidade, custo e latência;
- avaliação humana e automatizada;
- testes adversariais e casos-limite.

### 7.2. Critérios objetivos para tarefas de código

Exemplos:

- a funcionalidade solicitada existe;
- o comportamento anterior não foi quebrado;
- os testes relevantes passam;
- não foram adicionadas dependências desnecessárias;
- as permissões e validações estão corretas;
- o diff está limitado ao escopo;
- a documentação foi atualizada quando necessário;
- não há segredos, credenciais ou dados sensíveis no código.

### 7.3. Avaliação de sistemas baseados em LLM

Não avalie apenas se uma resposta “parece boa”. Crie casos de teste, respostas de referência quando aplicável, rubricas de avaliação e critérios mensuráveis. Compare versões de prompts e modelos com o mesmo conjunto de testes.

### 7.4. Exercício

Crie uma rubrica de 0 a 2 pontos para correção funcional, aderência ao escopo, legibilidade, segurança e testes. Avalie manualmente 10 alterações produzidas pelo agente e compare com os resultados dos testes automatizados.

### 7.5. Leituras

- [OpenAI — Evals](https://platform.openai.com/docs/guides/evals)
- [OpenAI — Evaluation best practices](https://platform.openai.com/docs/guides/evaluation-best-practices)
- [Anthropic — Define success criteria and build evaluations](https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests)
- [Google — Gen AI evaluation service](https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview)

## 8. Logs, rastreabilidade e separação entre instruções, código e registros

O vídeo contém a instrução “separa instrução, código e log” e mostra um elemento identificado como log. O ponto central é não misturar regras permanentes, artefatos de implementação e registros de execução.

### 8.1. Conceitos

- **Instruções:** orientações que definem como o agente deve trabalhar.
- **Código:** implementação do produto e scripts do projeto.
- **Logs:** registros do que aconteceu durante a execução.
- **Traces:** sequência correlacionada de operações de uma execução, incluindo chamadas ao modelo e ferramentas.
- **Métricas:** medidas agregadas, como latência, taxa de erro e custo.

### 8.2. O que estudar

- logging estruturado;
- níveis de log (debug, info, warning, error);
- correlação por identificador de execução;
- rastreamento de chamadas de ferramentas;
- observabilidade de aplicações com LLM;
- armazenamento e retenção de logs;
- proteção de dados pessoais e segredos;
- reprodução e diagnóstico de falhas;
- auditoria de alterações feitas por agentes.

### 8.3. Exercício

Implemente um fluxo simples que registre, para cada execução:

- identificador da tarefa;
- prompt ou versão do prompt (sem registrar segredos);
- modelo utilizado;
- ferramentas acionadas;
- arquivos alterados;
- duração;
- resultado dos testes;
- erro, se houver.

Avalie quais dados são realmente necessários para depuração e quais devem ser omitidos por privacidade ou segurança.

### 8.4. Leituras

- [OpenTelemetry — Documentation](https://opentelemetry.io/docs/)
- [LangSmith — Observability](https://docs.smith.langchain.com/)
- [OpenAI — Tracing in the Agents SDK](https://openai.github.io/openai-agents-python/tracing/)

## 9. Diff, revisão de alterações e controle de versão

O vídeo mostra a instrução “responde só com o diff”. Em desenvolvimento, *diff* é a representação das diferenças entre versões de arquivos. Solicitar somente o diff pode tornar a revisão mais objetiva, mas não substitui testes nem revisão do comportamento.

### 9.1. O que estudar

- fundamentos de Git;
- commits, branches e pull requests;
- leitura de diffs;
- diff contextual e estatísticas de alteração;
- revisão de código;
- identificação de alterações fora do escopo;
- conflitos e reversão;
- geração de patches;
- integração contínua (CI);
- revisão de dependências e arquivos de configuração.

### 9.2. Checklist de revisão

1. O diff corresponde ao pedido?
2. Há arquivos alterados sem justificativa?
3. A implementação respeita a arquitetura existente?
4. Foram introduzidas vulnerabilidades ou dados sensíveis?
5. Os testes cobrem os casos relevantes?
6. O código trata erros e entradas inválidas?
7. A documentação acompanha a mudança?
8. O resultado pode ser revertido com segurança?

### 9.3. Exercício

Peça ao agente para implementar uma mudança pequena. Analise o diff antes de executar os testes e depois novamente. Registre problemas encontrados em cada etapa.

### 9.4. Leituras

- [Git — git diff](https://git-scm.com/docs/git-diff)
- [GitHub — About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- [Google Engineering Practices — Code review](https://google.github.io/eng-practices/review/)

## 10. Planejamento antes da execução: mapear, propor e executar

O vídeo apresenta a instrução “mapeia, propõe, depois executa” e sugere propor três arquiteturas e compará-las. Essa abordagem separa análise, decisão e implementação.

### 10.1. Etapas

**Mapear**
- entender o objetivo;
- inspecionar o repositório;
- identificar componentes envolvidos;
- levantar dependências e restrições;
- localizar riscos e lacunas de informação.

**Propor**
- apresentar alternativas viáveis;
- explicar vantagens e desvantagens;
- comparar complexidade, custo, segurança e manutenção;
- recomendar uma opção;
- explicitar premissas e incertezas.

**Executar**
- obter aprovação quando a tarefa exigir;
- implementar em etapas pequenas;
- validar cada etapa;
- revisar o diff;
- relatar resultados e pendências.

### 10.2. Comparação de arquiteturas

Ao pedir três arquiteturas, não basta listar três nomes. Defina critérios de comparação, por exemplo:

| Critério | Pergunta |
|---|---|
| Complexidade | Quanto código e infraestrutura exige? |
| Manutenção | É fácil evoluir e depurar? |
| Escalabilidade | Suporta aumento de usuários e dados? |
| Segurança | Como controla acesso e dados? |
| Custo | Qual o custo de desenvolvimento e operação? |
| Desempenho | Qual a latência esperada? |
| Compatibilidade | Integra-se com a arquitetura existente? |
| Reversibilidade | É possível mudar de direção sem grande retrabalho? |

### 10.3. O que estudar

- engenharia de requisitos;
- análise de sistemas existentes;
- arquitetura de software;
- diagramas C4 e UML;
- ADR (*Architecture Decision Records*);
- análise de trade-offs;
- decomposição de tarefas;
- planejamento de execução;
- workflows com aprovação humana;
- execução incremental e rollback.

### 10.4. Exercício

Escolha uma funcionalidade real. Solicite ao agente três propostas arquiteturais, compare-as por uma matriz de critérios e só então autorize a implementação da alternativa escolhida.

### 10.5. Leituras

- [C4 Model](https://c4model.com/)
- [Michael Nygard — Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [AWS — Architecture decision records](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/welcome.html)
- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents)

## 11. Modelos com capacidade de raciocínio (*Thinking / Reasoning Models*)

O vídeo recomenda “usa o modelo com thinking”. Esse recurso se refere a modelos ou modos de inferência que dedicam mais processamento a tarefas complexas antes de produzir a resposta final.

### 11.1. O que estudar

- diferença entre modelos gerais e modelos orientados a raciocínio;
- raciocínio em múltiplas etapas;
- orçamento de tokens e esforço de raciocínio;
- latência, custo e qualidade;
- tarefas que se beneficiam de raciocínio aprofundado;
- limites e falhas de raciocínio aparente;
- uso de ferramentas durante tarefas complexas;
- verificação externa de resultados;
- avaliação comparativa entre modelos e configurações.

### 11.2. Cuidados conceituais

Uma resposta longa ou uma explicação passo a passo não prova que o resultado está correto. Também não é necessário usar o modo de maior raciocínio em toda tarefa: tarefas simples podem ser resolvidas com modelos mais rápidos e baratos. Compare resultados em testes representativos do seu próprio uso.

Não dependa de solicitar a exposição integral do raciocínio interno do modelo. Prefira pedir um plano verificável, premissas, decisões, evidências, resultados de ferramentas e uma justificativa resumida.

### 11.3. Exercício

Compare dois modelos ou configurações na mesma tarefa de programação. Meça:

- taxa de testes aprovados;
- defeitos encontrados na revisão;
- aderência ao escopo;
- latência;
- custo;
- necessidade de intervenção humana.

### 11.4. Leituras

- [OpenAI — Reasoning models](https://platform.openai.com/docs/guides/reasoning)
- [Anthropic — Prompting best practices: thinking and reasoning](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Google — Gemini thinking](https://ai.google.dev/gemini-api/docs/thinking)

## 12. Tree of Thoughts (ToT)

O vídeo identifica explicitamente “Tree-of-Thoughts” e mostra a ideia de comparar alternativas (A, B e C). ToT é uma técnica de inferência que explora diferentes caminhos de solução, avalia estados intermediários e seleciona caminhos promissores.

### 12.1. Diferença em relação a uma resposta linear

Em uma abordagem linear, o modelo tende a desenvolver uma solução em uma sequência. Em ToT, o problema é tratado como uma busca: o modelo gera alternativas, avalia cada uma, pode aprofundar algumas e descartar outras.

### 12.2. Componentes conceituais

- geração de pensamentos/candidatos;
- avaliação de estados intermediários;
- seleção dos candidatos mais promissores;
- expansão de caminhos;
- busca em largura (BFS) ou profundidade (DFS);
- retrocesso (*backtracking*);
- critério de parada;
- seleção da solução final.

### 12.3. Quando pode ser útil

- comparação de arquiteturas;
- planejamento com várias decisões interdependentes;
- problemas de lógica e busca;
- geração e avaliação de estratégias;
- tarefas em que uma escolha inicial ruim compromete o resultado.

### 12.4. Limitações

ToT aumenta custo e latência, pode gerar alternativas redundantes e depende da qualidade do mecanismo de avaliação. Não é garantia de solução superior em qualquer tarefa. Em problemas de programação reais, combinar exploração com testes, análise estática e validação do repositório costuma ser mais confiável do que confiar apenas na autoavaliação do modelo.

### 12.5. Exercício

Peça três abordagens para uma funcionalidade. Defina critérios de avaliação antes de gerar as opções. Faça o modelo avaliar cada alternativa e, em seguida, valide a melhor com protótipo ou teste técnico.

### 12.6. Leituras

- [Artigo original — Tree of Thoughts: Deliberate Problem Solving with Large Language Models (arXiv)](https://arxiv.org/abs/2305.10601)
- [Publicação nos anais do NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/271db9922b8d1f4dd7aaef84ed5ac703-Abstract-Conference.html)
- [Código de referência dos autores](https://github.com/princeton-nlp/tree-of-thought-llm)

## 13. Persona especializada e agente revisor

O vídeo mostra “revisa como especialista em segurança!” e um objeto identificado como “revisor”. Isso pode ser entendido como uma persona ou papel especializado usado em uma etapa de revisão.

### 13.1. O que estudar

- prompting por papéis (*role prompting*);
- agentes especializados;
- revisão independente;
- separação entre autor e revisor;
- revisão de código orientada por critérios;
- revisão de arquitetura;
- revisão de segurança;
- revisão de acessibilidade e desempenho;
- consenso e resolução de divergências entre agentes;
- custo de múltiplas chamadas ao modelo.

### 13.2. Revisor de segurança

Um revisor especializado deve examinar, entre outros pontos:

- autenticação e autorização;
- validação de entradas;
- tratamento de segredos;
- exposição de dados;
- injeção SQL e comandos;
- XSS e SSRF;
- dependências vulneráveis;
- permissões excessivas;
- logs que contenham dados sensíveis;
- riscos específicos de ferramentas acionadas por agentes.

### 13.3. Limite importante

A persona “especialista em segurança” não transforma o modelo em auditor certificado e não substitui ferramentas especializadas, testes, revisão humana ou controles de execução. O papel orienta a análise; a segurança precisa ser garantida também pelo código, pelas permissões e pela infraestrutura.

### 13.4. Exercício

Use dois papéis separados: um agente implementador e outro revisor. O revisor recebe a solicitação original, os critérios, o diff e os resultados dos testes. Peça que reporte apenas problemas concretos, com arquivo, trecho, impacto e forma de reprodução.

### 13.5. Leituras

- [OWASP — Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [OWASP — LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [OWASP — AI/LLM Application Security Testing and Red Teaming](https://owasp.github.io/DevSecOpsGuideline/2-Process/2-4-Test/2-4-6-AI-LLM-Application-Security-Testing/)
- [NIST — AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## 14. Metaprompting

O vídeo termina com a instrução “escreve o prompt pra essa tarefa” e identifica o tópico como “METAPROMPTING”.

### 14.1. Conceito

Metaprompting é usar um modelo para criar, revisar, otimizar ou adaptar prompts destinados a outra tarefa ou a outra execução do próprio modelo. Em vez de pedir diretamente a solução, pede-se ao modelo que formule a instrução mais adequada para obter a solução.

### 14.2. O que estudar

- geração automática de prompts;
- otimização iterativa de prompts;
- prompts como artefatos versionados;
- critérios para avaliar prompts;
- templates e variáveis;
- geração de instruções a partir de requisitos;
- revisão de ambiguidade e contradições;
- testes A/B de prompts;
- otimização automática e seus limites;
- relação entre metaprompting e prompt engineering.

### 14.3. Processo recomendado

1. Descrever a tarefa e o resultado desejado.
2. Informar contexto, restrições e ferramentas disponíveis.
3. Pedir ao modelo um prompt inicial.
4. Revisar o prompt para remover ambiguidades e instruções inseguras.
5. Testar com exemplos representativos.
6. Avaliar o resultado por critérios definidos.
7. Ajustar e versionar o prompt.
8. Repetir os testes após alterações de modelo ou contexto.

### 14.4. Exercício

Forneça ao modelo uma tarefa de programação e peça que gere um prompt completo para um agente de código. Avalie se o prompt define objetivo, contexto, limites, plano, critérios de aceitação, testes e formato de entrega. Compare o resultado com um prompt escrito manualmente.

### 14.5. Leituras

- [Anthropic — Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI — Prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)
- [DSPy — Programming, not prompting, foundation models](https://dspy.ai/)

## 15. Segurança e controle de autonomia do agente

Embora o vídeo apresente a revisão de segurança como uma persona, segurança deve atravessar toda a arquitetura do agente.

### 15.1. Tópicos fundamentais

- prompt injection direto e indireto;
- conteúdo externo não confiável;
- validação de parâmetros de ferramentas;
- princípio do menor privilégio;
- autorização fora do modelo;
- aprovação humana para ações sensíveis;
- isolamento de ambiente e sandbox;
- proteção de credenciais;
- tratamento seguro de saídas do modelo;
- auditoria e rastreabilidade;
- testes de red team.

### 15.2. Regra de arquitetura

Não use o prompt como mecanismo de autorização. O modelo pode propor uma ação, mas o código da aplicação deve validar permissões, parâmetros e condições antes de executá-la. Saídas do modelo e conteúdo recuperado de arquivos, páginas ou ferramentas devem ser tratados como dados potencialmente não confiáveis.

### 15.3. Leituras

- [OWASP — Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [OWASP — Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [NIST — AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## 16. Como os componentes se relacionam

Uma forma prática de organizar os elementos do vídeo é separá-los em camadas:

| Camada | Elementos | Função |
|---|---|---|
| Contexto do projeto | Repositório, documentação e instruções persistentes | Dar ao agente conhecimento do projeto e suas regras |
| Orquestração | Agente, ferramentas, estado e planejamento | Transformar objetivo em ações controladas |
| Contexto de sessão | Resumos, memória e logs | Preservar continuidade e permitir diagnóstico |
| Instrução ao modelo | Prompt engineering, few-shot e metaprompting | Orientar comportamento e formato de resposta |
| Raciocínio e busca | Thinking, planejamento e Tree of Thoughts | Explorar e comparar soluções |
| Qualidade | Critérios, testes, diff e revisão especializada | Verificar se a mudança está correta e segura |
| Governança | Permissões, aprovações e auditoria | Controlar o que o agente pode executar |

### 16.1. Fluxo integrado sugerido

1. Receber a solicitação.
2. Consultar instruções e contexto do repositório.
3. Identificar lacunas e perguntar quando necessário.
4. Mapear arquivos, dependências e restrições.
5. Propor alternativas quando houver decisões arquiteturais relevantes.
6. Definir critérios de aceitação.
7. Elaborar um plano de execução.
8. Implementar em etapas.
9. Executar testes e verificações.
10. Gerar e revisar o diff.
11. Fazer revisão especializada, inclusive de segurança quando pertinente.
12. Registrar logs e decisões relevantes.
13. Entregar resumo, arquivos alterados, testes e pendências.
14. Se a sessão terminar, produzir um resumo de continuidade.

## 17. Sequência recomendada de estudos

A sequência abaixo prioriza fundamentos antes de técnicas mais sofisticadas.

### Etapa 1 — Fundamentos de LLM e prompting

- [ ] Entender tokens, contexto e limites dos modelos.
- [ ] Estudar prompt engineering.
- [ ] Praticar instruções estruturadas e formatos de saída.
- [ ] Estudar zero-shot, one-shot e few-shot.
- [ ] Comparar modelos e configurações em tarefas simples.

**Resultado esperado:** conseguir elaborar prompts claros e avaliar suas respostas.

### Etapa 2 — Agentes e ferramentas

- [ ] Estudar arquitetura de agentes.
- [ ] Entender tool calling.
- [ ] Criar ferramentas simples para leitura e alteração de arquivos.
- [ ] Implementar planejamento e execução por etapas.
- [ ] Adicionar limites e aprovação humana.

**Resultado esperado:** construir um agente simples que execute uma tarefa controlada.

### Etapa 3 — Contexto e continuidade

- [ ] Estudar context engineering.
- [ ] Criar instruções persistentes de projeto.
- [ ] Implementar resumo de sessão.
- [ ] Separar memória, histórico, documentação e logs.
- [ ] Testar retomada de tarefas entre sessões.

**Resultado esperado:** manter continuidade sem depender de uma conversa interminável.

### Etapa 4 — Engenharia de software assistida por IA

- [ ] Estudar Git e diff.
- [ ] Definir critérios de aceitação.
- [ ] Integrar testes, lint e análise estática.
- [ ] Criar revisão automatizada de alterações.
- [ ] Registrar resultados e falhas.

**Resultado esperado:** o agente não apenas gera código; ele entrega alterações verificáveis.

### Etapa 5 — Raciocínio e técnicas avançadas

- [ ] Estudar modelos com thinking/reasoning.
- [ ] Aprender decomposição e planejamento.
- [ ] Estudar Tree of Thoughts e busca.
- [ ] Praticar comparação de arquiteturas.
- [ ] Estudar metaprompting e otimização de prompts.

**Resultado esperado:** selecionar técnicas avançadas somente quando agregarem valor mensurável.

### Etapa 6 — Segurança e avaliação contínua

- [ ] Estudar OWASP Top 10 para aplicações LLM.
- [ ] Testar prompt injection.
- [ ] Aplicar menor privilégio e validação fora do modelo.
- [ ] Criar conjunto de avaliações recorrentes.
- [ ] Monitorar custo, latência, falhas e qualidade.

**Resultado esperado:** operar o agente com limites, rastreabilidade e critérios de qualidade.

## 18. Projeto prático integrador

Construa um agente de programação para um repositório de demonstração.

### Funcionalidades mínimas

- ler instruções do repositório;
- analisar uma solicitação;
- perguntar quando faltar informação essencial;
- mapear arquivos e dependências;
- propor plano antes de alterar código;
- implementar mudanças pequenas;
- executar testes;
- gerar diff;
- revisar o diff contra critérios;
- realizar revisão de segurança;
- registrar logs;
- produzir resumo de continuidade.

### Critérios de avaliação do projeto

| Critério | Evidência |
|---|---|
| Compreensão do contexto | O agente identifica os arquivos e regras relevantes |
| Planejamento | Apresenta plano coerente antes de executar |
| Aderência ao escopo | Não modifica arquivos desnecessários |
| Qualidade técnica | Testes e verificações passam |
| Revisão | Identifica problemas reais no diff |
| Segurança | Ferramentas têm permissões mínimas e ações sensíveis são controladas |
| Continuidade | Outra sessão consegue retomar o trabalho |
| Observabilidade | Execuções podem ser diagnosticadas |
| Eficiência | Custo e latência são compatíveis com a tarefa |

## 19. Glossário

- **Agente:** sistema que usa um modelo e ferramentas para perseguir um objetivo.
- **Context engineering:** seleção e organização do contexto fornecido ao modelo.
- **Diff:** representação das diferenças entre versões de arquivos.
- **Few-shot prompting:** uso de exemplos no prompt.
- **LLM:** modelo de linguagem de grande escala.
- **Metaprompting:** uso de um modelo para criar ou otimizar prompts.
- **Prompt injection:** tentativa de alterar o comportamento do modelo por meio de instruções maliciosas inseridas em entradas ou conteúdos externos.
- **RAG:** geração aumentada por recuperação de informação; técnica relacionada à recuperação de fontes relevantes para compor o contexto do modelo.
- **Thinking/reasoning:** capacidades ou modos de inferência voltados a tarefas que exigem raciocínio mais elaborado.
- **ToT (Tree of Thoughts):** técnica que explora e avalia múltiplos caminhos de solução.
- **Tool calling:** mecanismo pelo qual o modelo solicita a execução de ferramentas externas.
- **Trace:** registro encadeado das operações de uma execução.
- **Critério de aceitação:** condição verificável que define quando uma tarefa atende ao requisito.

## 20. Observações para transformar este guia em conteúdo programático

1. Os itens do vídeo não formam uma lista homogênea de tecnologias. Misturam arquitetura, prompting, técnicas de raciocínio, engenharia de software e práticas de segurança.
2. “Agente”, “thinking” e “Tree of Thoughts” merecem módulos conceituais próprios. “Diff”, “logs” e “critérios” são práticas e mecanismos de engenharia que devem ser estudados junto à implementação de agentes.
3. Metaprompting e few-shot são técnicas de prompting; não substituem avaliação empírica.
4. Persona especializada é uma forma de orientar a análise, não uma garantia de especialização ou correção.
5. Planejamento antes da execução é uma política de workflow. Deve ser reforçado por ferramentas, permissões, testes e pontos de aprovação.
6. A prioridade deve ser construir primeiro um agente simples, observável e testável. Técnicas de busca e raciocínio mais caras devem ser introduzidas quando os testes demonstrarem benefício.

## 21. Fontes principais

- [Anthropic — Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [OpenAI — A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- [OpenAI — Prompt engineering](https://platform.openai.com/docs/guides/prompt-engineering)
- [OpenAI — Evals](https://platform.openai.com/docs/guides/evals)
- [Tree of Thoughts — artigo original](https://arxiv.org/abs/2305.10601)
- [OWASP — Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/introduction)
- [OpenTelemetry](https://opentelemetry.io/docs/)
