# Ideia ao Código

Skill para agentes de IA que conduz um software da ideia até o desenvolvimento: entrevista de descoberta, requisitos, PRD, arquitetura, plano por fases e execução com gates de aprovação humana.

Stack fixa: Laravel Rust full-stack em projeto único, com o frontend padrão do próprio framework (Inertia + React + TypeScript + Vite + Tailwind CSS).

Este arquivo é para pessoas. O agente começa por [ideia-ao-codigo/SKILL.md](ideia-ao-codigo/SKILL.md).

## Como funciona

```mermaid
flowchart LR
    A["1 Descoberta<br/>Gate 1"] --> B["2 Requisitos<br/>Gate 2"] --> C["3 PRD<br/>Gate 3"] --> D["4 Arquitetura<br/>Gate 4"] --> E["5 Planejamento<br/>Gate 5"] --> F["6 Autorização<br/>Gate 6"] --> G["7 Execução<br/>gate por fase"]
```

Três princípios: uma única fonte de verdade (o PRD), trabalho fatiado em histórias pequenas com teste automático, e pontos fixos em que um humano valida antes de o trabalho seguir.

## Estrutura do repositório

```
.
├── README.md                          este arquivo
├── scripts/
│   └── validar.py                     confere a Skill (ver "Manutenção")
└── ideia-ao-codigo/                   a Skill; esta pasta é o que se instala
    ├── SKILL.md                       instruções principais: regras, fluxo, índice
    ├── references/                    lidas pelo agente conforme a etapa
    │   ├── metodologia.md             origem do método, diagnóstico, melhorias
    │   ├── entrevista.md              etapa 1
    │   ├── requisitos.md              etapa 2 (estados e identificadores)
    │   ├── prd.md                     etapa 3
    │   ├── arquitetura.md             etapa 4 (camadas, rotas e páginas, banco)
    │   ├── laravel-rust.md            etapa 4 e execução
    │   ├── react-frontend.md          etapa 4 e execução
    │   ├── engenharia.md              princípios de código
    │   ├── planejamento.md            etapa 5
    │   ├── gates.md                   critérios dos gates e controle de mudança
    │   ├── execucao.md                etapa 7
    │   └── skills-complementares.md   Skills de interface e de economia de tokens
    ├── assets/templates/              modelos dos documentos que a Skill produz
    │   ├── descoberta.md  requisitos.md  prd.md  arquitetura.md
    │   ├── laravel-rust-capacidades.md  rotas-e-paginas.md  plano.md
    │   ├── design.md                  guia visual do projeto
    │   ├── multi-tenant.md            checklist para sistemas com várias organizações
    │   ├── registros.md               status, gates, decisões, erros
    │   ├── dashboard-index.html       painel de progresso (HTML estático)
    │   └── prompt-execucao.md         prompts para disparar e conduzir a execução
    └── exemplos/
        ├── entrevista-exemplo.md  prd-exemplo.md  plano-exemplo.md
        └── simulacao.md               o que foi validado e o que não foi
```

## Instalação

Pelo instalador de Skills (confirme o comando na documentação da sua versão):

```bash
npx skills add Higorgx/ideia-ao-codigo
```

Ou à mão:

| Ambiente | Como instalar |
|---|---|
| Claude Code, por usuário | Copie `ideia-ao-codigo/` para `~/.claude/skills/ideia-ao-codigo/` |
| Claude Code, por projeto | Copie `ideia-ao-codigo/` para `.claude/skills/ideia-ao-codigo/` no repositório |
| GitHub Copilot / VS Code | Copie para `.github/skills/ideia-ao-codigo/` (projeto) ou `~/.copilot/skills/ideia-ao-codigo/` (usuário) |
| Claude (aplicativo) | Gere o `.skill` (abaixo) e envie na área de Skills, se a sua organização permitir |
| Outros agentes com suporte ao formato (pasta com `SKILL.md`) | Copie a pasta para o diretório de Skills do agente |
| Agentes sem suporte a Skills, que leem `AGENTS.md` ou equivalente | Copie a pasta para o projeto e acrescente: "Para especificar, planejar ou desenvolver software a partir de uma ideia, leia e siga `ideia-ao-codigo/SKILL.md`." |
| Chat sem acesso a arquivos | Cole `SKILL.md` e o arquivo de referência da etapa atual; guarde você mesmo os documentos produzidos |

Para gerar o `.skill` (um zip da pasta):

```bash
zip -r ideia-ao-codigo.skill ideia-ao-codigo
```

Os caminhos de instalação variam entre versões dos agentes; confirme na documentação do seu.

## Uso

Diga ao agente a sua ideia ("quero criar um sistema para...") ou peça a etapa ("levantar os requisitos", "criar o PRD"). O agente explica o processo, entrevista você e pede a sua aprovação ao fim de cada etapa.

Para retomar em outra sessão ou em outro agente: "continue o projeto; leia `docs/status.md` primeiro".

Para a execução, use os prompts de [prompt-execucao.md](ideia-ao-codigo/assets/templates/prompt-execucao.md).

## Skills complementares (opcionais)

A Skill funciona sozinha. Duas famílias de Skills de terceiros melhoram o resultado:

| Família | Skills | Efeito |
|---|---|---|
| Interface profissional | `frontend-design`, `web-design-guidelines`, `react-best-practices`, `composition-patterns` | Identidade visual própria, revisão de acessibilidade e de qualidade de componentes |
| Economia de tokens | `caveman` e os padrões de trabalho `lean-build`, `surgical-patch`, `investigate-first`, `safe-refactor`, `migration`, `verify-and-stop` | Menos texto e menos retrabalho durante a execução |

O agente pergunta antes de instalar qualquer uma, e a economia de tokens nunca é aplicada aos documentos nem às mensagens para você. Origens, comandos e limites: [skills-complementares.md](ideia-ao-codigo/references/skills-complementares.md).

## O que você precisa saber antes de usar

- **O Laravel Rust está em beta.** A documentação avisa que pode haver mudanças incompatíveis antes da versão 1.0. A Skill trata isso como risco que você aceita explicitamente no Gate 4.
- **A Skill segue o caminho padrão do framework:** um projeto só, com páginas React entregues por Inertia, como `laravel new` cria. Não há repositório de frontend separado nem API intermediária; uma API JSON só é criada se houver consumidor externo. Os templates nativos (estilo Jinja) ficam para e-mails e páginas estáticas.
- **O que a Skill sabe sobre o Laravel Rust é de segunda mão.** A seção 3 de [laravel-rust.md](ideia-ao-codigo/references/laravel-rust.md) vem de um resumo da documentação, não conferido página a página. O agente é instruído a confirmar tudo em https://laravel.com/rust/docs antes de usar, e precisa de acesso à web ou das páginas coladas por você.
- **A validação feita até aqui é uma simulação de mesa.** Leia [simulacao.md](ideia-ao-codigo/exemplos/simulacao.md).

## Compatibilidade

A Skill é feita de arquivos Markdown e não depende de ferramenta exclusiva de um agente.

| O método precisa de | Se o agente não tiver |
|---|---|
| Ler e escrever arquivos | Você guarda os documentos e os cola quando pedido |
| Executar comandos (a partir da etapa 7) | A Skill serve até o Gate 5; a execução é feita por outro agente ou por pessoas, a partir dos mesmos documentos |
| Acesso à web (verificação do Laravel Rust, no Gate 4) | Você fornece as páginas da documentação |
| Memória entre sessões | Não é necessária: o estado está em `docs/status.md` |
| Perguntas interativas com opções | Não são necessárias: as perguntas são feitas em texto |
| Sessões longas (`tmux`, `/loop` no Claude Code) | Opcionais: sem elas, você pede "continue" a cada retomada |
| Rust, Node e a ferramenta de linha de comando do framework instalados (etapa 7) | A execução não começa; a Skill confere isso no Gate 6 |
| Subagentes | Não são usados |

## Manutenção

**Antes de cada commit**

```bash
python3 scripts/validar.py
```

O script confere o frontmatter do `SKILL.md`, se todo caminho citado existe, se nenhum termo de um projeto específico vazou para a Skill, se o painel tem JSON válido e nenhuma dependência externa, e se todo arquivo está indexado.

**Quando atualizar**

| Gatilho | O que revisar |
|---|---|
| Nova versão do Laravel Rust, e sobretudo a 1.0 | `references/laravel-rust.md`: seção 3 inteira, estados da matriz, aviso de beta; `gates.md` (critério de aceite do beta) |
| A Laravel publicar Skills oficiais para agentes | `laravel-rust.md`: apontar para elas e reduzir a seção 3 |
| Confirmado como a autenticação funciona; framework passar a gerar tipos das props | `laravel-rust.md` seção 2, `react-frontend.md`, `arquitetura.md` |
| Mudança no frontend padrão do framework | `references/react-frontend.md` |
| Skill complementar renomeada, removida ou com novo comportamento | `references/skills-complementares.md` |
| Um projeto real revelar etapa confusa ou regra ignorada | O arquivo da etapa; registre o caso em `exemplos/simulacao.md` |

**Como alterar sem quebrar**

- Uma responsabilidade por arquivo. Regra nova vai para o arquivo da etapa; `SKILL.md` só ganha o que vale para todas as etapas.
- Mantenha `SKILL.md` curto: é o único arquivo sempre carregado.
- A Skill é genérica: nada de nome, cor, fonte ou regra de um projeto específico em `references/` ou `assets/` (o validador pega os casos conhecidos). Específico de projeto vai para `docs/` do projeto.
- Ao mudar um estado, identificador ou nome de arquivo, procure o termo em toda a pasta: referências, modelos e exemplos precisam concordar.
- Explique o motivo de cada regra nova. Regra sem motivo é seguida ao pé da letra onde não cabe e ignorada onde cabe.
- Ao mudar um critério de gate, confira se o modelo correspondente tem onde registrar a evidência.
- Não escreva em `laravel-rust.md` nada que você não tenha visto na documentação oficial; se vier de outra fonte, marque a origem.
- Skill de terceiros só entra em `skills-complementares.md` com origem verificada e com a regra "pergunte antes de instalar".

**Como testar uma alteração**

Rode a Skill em um agente novo, com duas ou três ideias diferentes (uma vaga, uma com material pronto, uma com requisito que o framework talvez não atenda), e leia a transcrição: o agente inventou alguma regra? Atravessou algum gate sem aprovação? Citou API do framework sem consultar a documentação? Usou sintaxe de Laravel PHP? Instalou alguma Skill sem perguntar?

**Para trocar a stack**

A stack está concentrada em `laravel-rust.md`, `react-frontend.md`, `arquitetura.md`, nas restrições RT-01 a RT-03 dos modelos, na ordem de tarefas de `planejamento.md` e no Gate 4. Para separar frontend e backend em repositórios distintos, esses são os arquivos a reescrever, acrescentando um contrato de API versionado entre os dois. O restante do método não depende dela.
