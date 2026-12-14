# DevSecOps e segurança de software

## Objetivo

Integrar controles de segurança ao ciclo de desenvolvimento, build, entrega e operação, reduzindo vulnerabilidades sem comprometer indevidamente a produtividade.

## Controles por etapa

### Planejamento e arquitetura
- threat modeling;
- classificação de dados;
- trust boundaries;
- requisitos de segurança;
- revisão de arquitetura e dependências.

### Desenvolvimento
- secure coding;
- revisão de código;
- validação de entrada e autorização;
- gestão de secrets;
- linters e SAST;
- hooks e políticas de branch.

### Dependências e supply chain
- SCA;
- lockfiles e versões reproduzíveis;
- SBOM;
- assinatura e proveniência de artefatos;
- verificação de integridade;
- revisão de dependências transitivas;
- política de atualização e exceções.

### Build e CI/CD
- runners isolados e efêmeros;
- permissões mínimas;
- proteção de secrets;
- OIDC/workload identity em vez de chaves estáticas, quando suportado;
- proteção de branches e ambientes;
- aprovação para deploy de alto risco;
- logs e trilhas de auditoria.

### Containers e Kubernetes
- imagens mínimas e atualizadas;
- usuário não-root;
- capabilities mínimas;
- filesystem read-only quando viável;
- secrets fora da imagem;
- scanning de imagem e configuração;
- políticas de rede;
- RBAC e admission controls;
- isolamento de workloads.

### Infraestrutura como código
- revisão de Terraform, CloudFormation, Bicep, Helm e manifests;
- policy-as-code;
- detecção de recursos públicos;
- IAM e rede;
- criptografia, logging e backup;
- drift detection.

### Operação
- DAST e testes em staging;
- monitoramento e alertas;
- gestão de vulnerabilidades;
- patching;
- rollback e resposta a incidentes.

## Ferramentas

Semgrep, CodeQL, SonarQube, Trivy, Grype, Checkov, tfsec (considerando status/manutenção), Gitleaks e scanners do provedor podem ser relevantes. Verifique manutenção, licença, compatibilidade e versão.

## Gestão de findings

- priorize explorabilidade e contexto;
- diferencie vulnerabilidade alcançável de dependência não utilizada;
- defina SLA por risco;
- documente exceções com owner, justificativa e validade;
- não suprima alertas sem triagem;
- valide correções com reteste.

## Segurança operacional

Não altere pipeline, secrets, permissões, registry ou ambiente de produção sem aprovação. Não imprima secrets em logs nem os envie a scanners externos sem autorização e avaliação de privacidade.
