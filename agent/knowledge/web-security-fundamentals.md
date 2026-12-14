# Fundamentos de Segurança de Aplicações Web e APIs

## 1. Objetivo e modelo de segurança

Aplicações web e APIs conectam usuários, serviços e dados por meio de protocolos e componentes distribuídos. A segurança depende de controles em todas as camadas: navegador, cliente, gateway, aplicação, identidade, infraestrutura, integrações e armazenamento.

Este documento apresenta conceitos. Procedimentos de revisão, testes e remediação estão em `references/WEB-APPLICATION-SECURITY.md`.

## 2. Arquitetura básica

Uma arquitetura comum contém:
- cliente/browser ou aplicação móvel;
- DNS, CDN, WAF e balanceador;
- proxy reverso ou API gateway;
- frontend e backend;
- serviços internos;
- banco de dados, cache e filas;
- provedores de identidade e integrações externas.

Cada componente cria fronteiras de confiança. Dados recebidos de um componente devem ser validados mesmo quando a comunicação ocorre em rede interna.

## 3. HTTP e sessão

HTTP é um protocolo de aplicação baseado em requisições e respostas. Métodos, cabeçalhos, status codes, cookies e corpos transportam dados e metadados.

HTTPS protege o canal com TLS, mas não garante que a aplicação esteja livre de falhas.

Sessões representam o estado de autenticação ou interação do usuário. Identificadores de sessão devem ser imprevisíveis, protegidos e invalidados quando necessário.

Cookies de sessão devem considerar atributos:
- `Secure`: restringe envio a conexões HTTPS;
- `HttpOnly`: impede acesso direto via APIs JavaScript do navegador;
- `SameSite`: controla envio em contextos cross-site.

Esses atributos reduzem riscos específicos, mas não substituem proteção contra XSS, CSRF ou falhas de autorização.

## 4. Identidade e autenticação

Autenticação verifica quem é o usuário ou serviço. Pode utilizar senha, MFA, passkeys, certificados ou federação de identidade.

Conceitos relevantes:
- armazenamento seguro de senhas com funções apropriadas;
- MFA resistente a phishing quando possível;
- recuperação de conta segura;
- proteção contra credential stuffing e brute force;
- gestão de sessão e revogação;
- autenticação de workload para comunicação entre serviços.

OAuth 2.0 é um framework de autorização. OpenID Connect (OIDC) adiciona uma camada de identidade sobre OAuth 2.0. Não trate access token como prova universal de identidade; valide issuer, audience, assinatura, expiração e demais claims conforme o protocolo e o cenário.

## 5. Autorização

Autorização determina quais ações uma identidade pode realizar sobre um recurso.

Verificações devem ocorrer no servidor e em cada operação sensível. Ocultar um botão na interface não é controle de acesso.

Modelos comuns:
- RBAC: permissões associadas a papéis;
- ABAC: decisões baseadas em atributos;
- políticas por recurso e relação;
- autorização contextual.

Falhas de autorização incluem:
- IDOR/BOLA: acesso a objeto de outro usuário por manipulação de identificador;
- escalonamento horizontal: acesso a recursos de outro usuário no mesmo nível;
- escalonamento vertical: obtenção de privilégios superiores;
- ausência de verificação em endpoints ou operações específicas.

## 6. Validação de entrada e codificação de saída

Entradas devem ser tratadas como não confiáveis, independentemente da origem. Validação deve considerar tipo, formato, tamanho, faixa, estrutura e contexto de negócio.

Validação não substitui parametrização de consultas nem codificação contextual de saída.

Controles importantes:
- consultas parametrizadas para SQL;
- APIs seguras de acesso a banco;
- allowlists quando aplicáveis;
- limites de tamanho e profundidade;
- parsing robusto;
- codificação contextual para HTML, atributo, JavaScript, CSS e URL;
- evitar concatenação de comandos e consultas com dados não confiáveis.

## 7. Classes comuns de vulnerabilidade

### Injection

Ocorre quando dados não confiáveis alteram a estrutura de uma consulta ou comando. Exemplos incluem SQL Injection, NoSQL Injection, OS Command Injection e LDAP Injection.

Prevenção: APIs parametrizadas, separação entre dados e instruções, privilégios mínimos e validação contextual.

### Cross-Site Scripting (XSS)

Permite que conteúdo controlado por atacante seja executado no contexto do navegador da vítima. Pode ser stored, reflected ou DOM-based.

Prevenção: codificação contextual de saída, sanitização quando HTML permitido for necessário, CSP como defesa adicional e APIs seguras de DOM.

### Cross-Site Request Forgery (CSRF)

Induz o navegador autenticado a enviar uma ação não desejada. Controles podem incluir tokens anti-CSRF, SameSite, validação de origem e desenho de APIs que não dependam de cookies automaticamente enviados sem proteção.

### Server-Side Request Forgery (SSRF)

Faz o servidor realizar requisições influenciadas por entrada do usuário. Pode expor serviços internos ou metadados de cloud.

Prevenção: allowlist de destinos, validação após resolução DNS, bloqueio de ranges internos não necessários, egress controlado, proteção de metadata endpoint e ausência de redirecionamentos não validados.

### Path Traversal e acesso a arquivos

Permite acessar arquivos fora do diretório esperado ou manipular caminhos. Utilize identificadores controlados, APIs seguras, normalização e validação de destino, além de permissões restritas.

### Insecure Deserialization

Pode causar execução de código, alteração de estado ou bypass de controles quando dados serializados não confiáveis são desserializados de forma insegura. Prefira formatos simples, validação de esquema e mecanismos seguros.

### Security Misconfiguration

Inclui defaults inseguros, debug exposto, headers ausentes, permissões excessivas, serviços desnecessários e configurações inconsistentes.

## 8. APIs

APIs devem aplicar autenticação, autorização por objeto e função, validação de esquema, limites de consumo e tratamento seguro de erros.

Aspectos relevantes:
- inventário e versionamento de endpoints;
- controle de acesso em cada objeto e função;
- rate limiting e quotas;
- validação de tipos, tamanho e estrutura;
- proteção de campos sensíveis e mass assignment;
- gestão de tokens e scopes;
- CORS restritivo e consciente;
- documentação e desativação de versões antigas;
- logging sem exposição de tokens ou dados sensíveis.

CORS é uma política implementada por navegadores para controlar leitura cross-origin. Não é mecanismo de autenticação ou autorização do servidor.

## 9. Dados e lógica de negócio

Nem toda falha é uma vulnerabilidade técnica clássica. Regras de negócio podem ser abusadas quando limites, sequência de operações, concorrência ou validação de estado não são aplicados corretamente.

Exemplos:
- alteração indevida de preço ou quantidade;
- repetição de transação;
- abuso de cupons ou créditos;
- bypass de etapas de aprovação;
- corrida entre operações;
- manipulação de parâmetros controlados pelo cliente.

A lógica crítica deve ser validada no servidor, com controles de consistência, idempotência e autorização.

## 10. Browser security e headers

Headers de segurança podem reduzir exposição:
- Content-Security-Policy (CSP);
- Strict-Transport-Security (HSTS);
- X-Content-Type-Options;
- Referrer-Policy;
- frame-ancestors via CSP;
- Permissions-Policy.

A configuração deve considerar compatibilidade e comportamento da aplicação. Headers não substituem correções de código.

## 11. Arquitetura e ciclo de desenvolvimento

Segurança deve ser incorporada desde requisitos e modelagem de ameaças até implementação, revisão, testes, deploy e operação.

Práticas úteis:
- threat modeling;
- revisão de código;
- SAST, DAST e SCA;
- testes de autorização;
- gestão de dependências;
- secret scanning;
- ambientes separados;
- configuração segura;
- logs e monitoramento;
- gestão de vulnerabilidades e atualização.

## 12. Como analisar uma aplicação

Considere:
1. ativos, dados e fluxos;
2. fronteiras de confiança;
3. identidades, autenticação e sessões;
4. autorização por recurso e função;
5. entradas, saídas e serialização;
6. APIs e integrações;
7. lógica de negócio;
8. armazenamento e segredos;
9. configuração e infraestrutura;
10. logs, monitoramento e resposta.

Para testes ativos, confirme escopo e autorização. Consulte `references/WEB-APPLICATION-SECURITY.md`, `references/OFFENSIVE-SECURITY.md` e `references/REMEDIATION.md`.
