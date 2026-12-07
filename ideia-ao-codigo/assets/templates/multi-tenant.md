# Lista de verificação — Sistemas com vários tenants

Use antes do Gate 4, quando o sistema atende várias organizações (lojas, clínicas, empresas, condomínios) com dados separados. "Tenant" é essa organização. Se o sistema atende uma só, registre "Não se aplica" e o motivo em `docs/arquitetura.md`.

Nenhum item pode depender de suposição sobre o framework: confirme cada um na documentação da versão instalada e no projeto descartável (`laravel-rust.md`, seção 4). Marque os itens de banco que não valem para o banco escolhido como "Não se aplica".

## Identidade e contexto

- [ ] Toda entidade de negócio possui `tenant_id` ou vínculo inequívoco ao tenant.
- [ ] Se um login puder pertencer a vários tenants, existe um único tenant ativo por sessão/contexto.
- [ ] O middleware resolve tenant, autenticação e vínculo antes de abrir leitura ou transação.
- [ ] Perfis que atravessam tenants (suporte, administração da plataforma) só o fazem em rotas administrativas explícitas e nunca recebem contexto de tenant implícito.
- [ ] Links públicos identificam o tenant por slug, subdomínio ou segredo opaco; não revelam outros tenants nem usam ID sequencial como identificador público.

## Aplicação

- [ ] Existe um único ponto no Rust que cria, valida e propaga o contexto do tenant.
- [ ] Jobs, listeners, tarefas, webhooks e callbacks iniciam o mesmo contexto com validação persistida.
- [ ] Repositórios, query builder e SQL direto exigem tenant explícito ou transação já configurada.
- [ ] Toda consulta crítica é coberta por teste de cruzamento entre o tenant A e o tenant B.
- [ ] Consulta a dado de outro tenant retorna 404 por padrão.

## Banco (exemplo: PostgreSQL com RLS)

- [ ] RLS está habilitada em todas as tabelas com dados de tenant.
- [ ] As policies usam `tenant_id = current_setting('app.current_tenant_id')::bigint` (ou o tipo do identificador) ou mecanismo equivalente comprovado na versão instalada.
- [ ] A configuração usa `set_config('app.current_tenant_id', $1, true)` em transação, nunca concatenação de SQL.
- [ ] A transação mantém o tenant ativo para leitura e escrita.
- [ ] Models e query builder foram provados em leitura e escrita dentro dessa transação.
- [ ] Relações que podem cruzar tenants usam chave composta ou validação no serviço.
- [ ] Migrações usam role administrativa fora das políticas da aplicação.
- [ ] Índices incluem `tenant_id` antes dos campos de busca frequente.

## Tempo real (se houver)

- [ ] Canais públicos, privados e de presença são separados por tenant.
- [ ] Cada assinatura autoriza usuário e tenant ativo no servidor.
- [ ] Um usuário do tenant A não consegue assinar nem receber eventos do tenant B.
- [ ] O payload não contém dado externo ao tenant ou ao perfil autorizado.
- [ ] A capacidade do serviço de tempo real é estimada por destinatário, em horário de pico.

## Webhooks e integrações (se houver)

- [ ] Webhooks têm rota fora da sessão e de CSRF, ou isenção comprovada pelo framework.
- [ ] Segredos são específicos do tenant e nunca fazem parte do identificador na URL.
- [ ] Assinatura, timestamp, replay e idempotência são verificados antes da regra de negócio.
- [ ] O token público é opaco e separado de qualquer ID sequencial interno.

## Uso sem conexão e sincronização (se houver)

- [ ] O modo sem conexão só permite operações que as regras do Rust já validam e que podem ser conciliadas depois.
- [ ] Não exige catálogo, saldo autoritativo ou decisão sensível implementada apenas no React.
- [ ] Cada evento local tem chave idempotente, tenant, usuário e estado de sincronização.
- [ ] O servidor continua sendo a autoridade em dinheiro, estoque, obrigações legais e conflitos.

## Testes obrigatórios

- [ ] O tenant A não lê dado do tenant B em nenhuma entidade de negócio, relatório ou documento.
- [ ] O tenant A não cria relação apontando para entidade do tenant B.
- [ ] Usuário vinculado a A e B troca de contexto e perde acesso aos dados do tenant anterior.
- [ ] Job ou webhook do tenant B não usa contexto nem credencial do tenant A.
- [ ] Canal de tempo real do tenant B rejeita assinatura de usuário do tenant A.
- [ ] Tenant ausente rejeita leitura e escrita.
- [ ] Duplo clique, reenvio e webhook repetido não duplicam pagamento, pedido ou efeito legal.
