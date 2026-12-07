# Design de interface — <nome do projeto>

Atualizado em: AAAA-MM-DD
Vale para: todas as telas do sistema e para o painel do projeto (`dashboard/index.html`).
Produzido com: <`frontend-design` | guia mínimo deste modelo>

Este modelo dá o formato. O conteúdo vem do contexto real do usuário e do produto: uma paleta, uma fonte ou um elemento visual copiados de outro projeto são defeito, não padrão.

## 1. De onde vem a identidade

- Contexto de uso real (onde, em que dispositivo, com que pressa, com que luz):
- Público e o que ele espera de uma ferramenta como esta:
- Superfícies (uma linha por tipo de tela, por exemplo operação, retaguarda, área pública):

| Superfície | Quem usa | Ação principal | Dispositivo e contexto |
|---|---|---|---|
| | | | |

- Restrições (marca existente, acessibilidade exigida, idioma, desempenho, tema claro/escuro):

## 2. Cores

Nomes de token descrevem o papel, não a cor.

| Token | Valor | Papel |
|---|---|---|
| `--cor-fundo` | | Fundo principal |
| `--cor-superficie` | | Superfície de conteúdo |
| `--cor-texto` | | Texto principal |
| `--cor-texto-suave` | | Texto de apoio |
| `--cor-borda` | | Bordas e divisórias |
| `--cor-destaque` | | Ação principal |
| `--cor-aviso` | | Atenção |
| `--cor-erro` | | Erro e bloqueio |
| `--cor-sucesso` | | Concluído |
| `--cor-foco` | | Foco de teclado e informação neutra |

Regras mínimas:

- Contraste de texto conforme o nível de acessibilidade combinado (padrão: WCAG AA).
- Estado nunca só por cor: acompanhe de texto ou ícone.
- Defina qual elemento recebe a cor de destaque em cada tela, e mantenha essa regra consistente.

## 3. Tipografia

Fonte(s) escolhida(s) e o motivo (legibilidade no contexto de uso, personalidade, licença). A fonte é empacotada no build, não carregada de um serviço externo, salvo decisão registrada.

| Uso | Família | Peso | Tamanho/entrelinha |
|---|---|---|---|
| Título de página | | | |
| Título de seção | | | |
| Nome de item / botão | | | |
| Texto corrido | | | |
| Texto de apoio | | | |

Regras mínimas:

- Números alinhados em tabelas e valores (`font-variant-numeric: tabular-nums`).
- Idioma do usuário, com acentuação correta.

## 4. Espaço, toque e forma

- Escala de espaçamento (por exemplo 4, 8, 12, 16, 24, 32, 48):
- Alvo de toque mínimo: 44 x 44 px (maior nas superfícies de operação rápida).
- Raio de borda e uso de sombra:
- Tokens de cor, tipografia e espaçamento ficam em um único lugar (configuração do Tailwind ou variáveis CSS) e são reutilizados por todas as telas.

## 5. Elemento diferenciador

Um detalhe visual ou de interação que torna o produto reconhecível, ligado ao contexto de uso (não decorativo). Descreva onde aparece e onde **não** deve aparecer.

## 6. Wireframes em ASCII

Um por superfície do item 1. Mostre posição da ação principal, navegação e área de conteúdo.

```text
+-----------------------------------------------+
| cabeçalho / navegação                          |
+-----------------------------------------------+
| conteúdo principal                             |
+-----------------------------------------------+
| ação principal                                 |
+-----------------------------------------------+
```

## 7. Componentes base

Liste os componentes que as primeiras histórias vão criar (por exemplo botão principal, secundário e destrutivo, campo com rótulo e erro, selo de estado, aviso, tabela, cartão) e, para cada um, o token que usa.

## 8. Estados obrigatórios

- Carregando
- Vazio
- Erro
- Sucesso
- Sem conexão (se o produto prevê uso sem conexão)

## 9. Modo de trabalho

- Modo normal: apresentar paleta, tipografia e wireframes e aguardar aprovação antes de codar interface.
- Modo autônomo: gravar este documento, regenerar `dashboard/index.html` e seguir para a implementação.
