# Web Application & API Security

## Escopo

Avalie aplicações web, serviços backend, APIs REST/GraphQL, autenticação, autorização, sessões, integrações e configuração de servidores.

## Referenciais

Use OWASP Top 10, OWASP API Security Top 10, OWASP ASVS, OWASP Testing Guide e CWE conforme aplicável. Verifique a edição atual antes de citar categorias ou versões.

## Áreas de análise

### Autenticação e sessão
- armazenamento e hash de senhas;
- MFA e recuperação de conta;
- proteção contra credential stuffing;
- expiração, rotação e invalidação de sessão;
- cookies Secure, HttpOnly e SameSite;
- proteção de tokens e refresh tokens;
- OAuth 2.0 / OpenID Connect implementados corretamente.

### Autorização
- controle de acesso no servidor;
- IDOR/BOLA e BFLA;
- isolamento entre tenants;
- autorização por objeto e função;
- privilégio mínimo;
- validação de propriedade do recurso.

Não considere esconder botões na interface como controle de autorização.

### Entrada e saída
- SQL/NoSQL injection;
- command injection;
- XSS armazenado, refletido e DOM-based;
- SSRF;
- path traversal;
- template injection;
- desserialização insegura;
- validação de schema e tipos;
- encoding contextual de saída.

### Browser e transporte
- TLS e headers de segurança;
- CORS;
- CSP;
- CSRF;
- clickjacking;
- cache de dados sensíveis;
- upload e download de arquivos;
- redirects e URLs externas.

### APIs
- autenticação e autorização por endpoint;
- rate limiting e quotas;
- mass assignment;
- exposição excessiva de propriedades;
- validação de payload;
- inventário e versões;
- tratamento de erros;
- logging sem segredos;
- proteção de operações sensíveis.

### Arquitetura e dependências
- trust boundaries;
- gestão de secrets;
- dependências vulneráveis;
- configuração de debug;
- ambientes e dados de teste;
- filas, webhooks e integrações;
- segurança de arquivos e armazenamento.

## Análise de código

Ao revisar código:
1. identifique entrada controlada pelo usuário;
2. siga o fluxo até o sink ou operação sensível;
3. examine validação, encoding e autorização;
4. procure controles ausentes ou aplicados no local errado;
5. demonstre a causa raiz com trecho mínimo;
6. proponha correção idiomática para o framework e versão;
7. inclua teste de regressão.

Não afirme que um trecho isolado é seguro sem considerar o fluxo e a configuração ao redor.

## Demonstração segura

Use aplicação local, staging autorizado ou laboratório. Utilize dados fictícios. Não extraia dados de terceiros nem provoque impacto real. Para provar BOLA/IDOR, demonstre acesso negado a um objeto de teste de outro usuário fictício, sem consultar dados reais.

## Remediação

Prefira:
- consultas parametrizadas;
- autorização no servidor e por objeto;
- validação por allowlist;
- encoding contextual;
- CSRF tokens e SameSite conforme o fluxo;
- CSP adequada;
- limites de tamanho e tipo de upload;
- timeouts e allowlists de saída para SSRF;
- gestão segura de sessão e secrets;
- rate limiting e monitoramento.

Explique trade-offs e evite correções superficiais, como filtros de strings para substituir prepared statements.
