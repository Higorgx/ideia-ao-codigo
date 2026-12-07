# Skills complementares

Esta Skill define o processo (etapas, gates, documentos). Duas famílias de outras Skills melhoram o resultado sem mudar o processo: **qualidade de interface** e **economia de tokens**. Nenhuma é obrigatória: sem elas o método funciona, com a qualidade mínima descrita em "Sem a Skill complementar".

## Regras de uso

1. **Pergunte antes de instalar.** Skill de terceiros é instrução que o agente passa a obedecer, e o instalador (`npx`) baixa código da rede. Mostre ao usuário o nome, a origem e o comando, e instale só com o "sim" dele. Nunca use opção de confirmação automática (`-y`) por conta própria.
2. **Só as origens desta lista.** Conferir o nome exato no catálogo da origem antes de instalar: nomes mudam entre versões.
3. **Já instalada? Use.** Verifique primeiro o diretório de Skills do agente; não reinstale.
4. **Registre o que foi adotado** em `docs/decisoes.md` (Skill, origem, data), para o próximo agente saber o que esperar.
5. **O processo desta Skill vence.** Uma Skill complementar não remove gate, não muda estado `[C]/[D]/[H]/[P]/[A]` e não autoriza código antes do Gate 6.

## Qualidade de interface

| Skill | Origem | Quando usar | Instalação |
|---|---|---|---|
| `frontend-design` | https://github.com/anthropics/skills | Etapa 4 (gerar `docs/design.md`) e toda história que cria ou altera tela, antes de codar a interface | `npx skills add anthropics/skills --skill frontend-design` |
| `web-design-guidelines` | https://github.com/vercel-labs/agent-skills | Ao concluir cada tela: revisão de acessibilidade, foco, formulários, tipografia, desempenho. Registre achados e correções no status da história | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| `react-best-practices` | https://github.com/vercel-labs/agent-skills | Escrever ou revisar componentes React: re-renderização, tamanho do pacote, busca de dados. Ignore o que for específico de Next.js: aqui o roteamento e os dados vêm do Inertia | `npx skills add vercel-labs/agent-skills --skill react-best-practices` |
| `composition-patterns` | https://github.com/vercel-labs/agent-skills | Componentes com muitas props booleanas, bibliotecas internas de componentes, revisão de arquitetura de componentes | `npx skills add vercel-labs/agent-skills --skill composition-patterns` |

Fluxo na etapa 4: `frontend-design` produz as decisões (superfícies, público, ação principal, paleta, tipografia, wireframes, detalhe diferenciador); `assets/templates/design.md` é o formato em que elas são gravadas.

Fluxo em cada história com tela: `frontend-design` antes de codar; `react-best-practices` e `composition-patterns` durante; `web-design-guidelines` ao concluir. No modo normal, apresente paleta, tipografia e wireframes e espere aprovação antes de codar a interface; no modo autônomo, grave `docs/design.md`, atualize o painel e siga.

### Sem a Skill complementar

Use o guia em `assets/templates/design.md` e as convenções de `references/react-frontend.md` (estados de interface, acessibilidade, responsivo, tokens). Registre em `docs/decisoes.md` que a revisão de interface foi feita só com o checklist mínimo.

## Economia de tokens

Origem: https://github.com/JuliusBrussee/caveman (Apache-2.0).

| Skill | Para que serve aqui |
|---|---|
| `caveman` | Respostas curtas do agente durante a **execução** (etapa 7): menos texto entre chamadas de ferramenta |
| `lean-build` | Histórias de funcionalidade nova: reaproveitar o que existe, escopo fechado |
| `surgical-patch` | Histórias `-fix`: correção no ponto responsável, com teste de regressão |
| `investigate-first` | Falha de causa desconhecida ou intermitente, antes de editar (alimenta `docs/erros.md`) |
| `safe-refactor` | Reorganização de código sem mudar comportamento |
| `migration` | Migrações de banco, API, configuração ou dependência (inclui a atualização do framework) |
| `verify-and-stop` | Conferência de gates de fase e de critérios de aceite sem ampliar o escopo |
| `caveman-compress` | Encurtar arquivos de memória do agente (por exemplo `AGENTS.md`). Envia o arquivo ao provedor de modelo configurado: não use em arquivo com segredo |

Instalação mínima, só as Skills, sem o proxy nem a CLI do projeto: `npx skills add JuliusBrussee/caveman -g`. A CLI e o proxy do mesmo projeto enviam estatísticas de uso por padrão; adotá-los é decisão do usuário, não desta Skill.

Se o ambiente tiver um proxy de linha de comando que comprime a saída de comandos (por exemplo `rtk`), use-o para saídas longas de `cargo test`, `npm run build` e `git`; ele não altera o método.

### Onde a economia NÃO se aplica

A voz curta e a compressão valem para o **trabalho interno** do agente. Nunca para:

- perguntas e resumos da entrevista (etapas 1 a 3): o usuário precisa entender;
- os documentos do projeto (`docs/*.md`) e o painel: são escritos no idioma e no nível do usuário, completos;
- a mensagem de pedido de gate e a mensagem de entrega de fase;
- avisos de risco, ação difícil de desfazer e decisão de produto.

### Economia que já faz parte do método

Estas práticas não dependem de Skill nenhuma: planejar antes de escrever, ler trechos e não arquivos inteiros, rodar primeiro os testes da história, manter `status.md` curto e atual, ler só a referência da etapa corrente (`execucao.md`, seção "Economia").
