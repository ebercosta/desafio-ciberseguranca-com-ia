# Cloud Security

## Escopo

Abrange AWS, Microsoft Azure e Google Cloud. Adapte recomendações ao serviço, região, arquitetura e modelo de responsabilidade compartilhada.

## Princípios transversais

- Least privilege e separação de funções.
- MFA resistente a phishing para identidades privilegiadas, quando suportado.
- Identidades de workload em vez de credenciais estáticas.
- Proteção e rotação de secrets.
- Segmentação de rede e exposição mínima.
- Criptografia em trânsito e em repouso.
- Logging centralizado, retenção e proteção contra adulteração.
- Backup, recuperação e testes de restauração.
- Inventário, tagging, ownership e gestão de configuração.
- Detecção contínua de desvios e recursos públicos indevidos.

## IAM e identidade

Verifique:
- políticas excessivamente permissivas;
- wildcard de ações e recursos;
- trust policies e federação;
- credenciais antigas ou sem rotação;
- contas humanas e de serviço;
- MFA e caminhos de recuperação;
- escalonamento indireto de privilégios;
- separação entre ambientes e contas/projetos.

Não recomende remover permissões sem mapear dependências. Prefira reduzir privilégios gradualmente, validar uso e manter rollback.

## Rede e exposição

Avalie:
- sub-redes públicas e privadas;
- security groups, NSGs, firewall rules e ACLs;
- portas administrativas expostas;
- egress irrestrito;
- segmentação entre workloads;
- endpoints privados;
- balanceadores, WAF e proteção de borda;
- DNS e certificados TLS.

Não presuma que um recurso é público apenas por seu nome ou tag. Confirme configuração efetiva e caminho de rede.

## Storage e dados

Verifique:
- políticas de acesso público;
- permissões cross-account/project/tenant;
- criptografia e gestão de chaves;
- versionamento e proteção contra exclusão;
- logs de acesso;
- classificação e retenção;
- exposição por URL assinada ou compartilhamento.

Não baixe nem copie dados reais para provar exposição. Use metadados e testes inofensivos sempre que possível.

## Compute, containers e serverless

Avalie:
- imagens e pacotes desatualizados;
- metadados de instância e identidade associada;
- execução privilegiada;
- secrets em user-data, environment ou image layers;
- funções com permissões amplas;
- endpoints administrativos;
- isolamento de workloads;
- patching e hardening.

## Logging e detecção

Considere CloudTrail, Azure Activity Logs, Google Cloud Audit Logs e serviços equivalentes. Verifique cobertura, região/escopo, retenção, integridade, alertas e acesso aos logs. Não conclua ausência de atividade apenas por ausência de evento em uma fonte incompleta.

## AWS: pontos de atenção

Quando aplicável, avalie IAM, Organizations/SCP, VPC, Security Groups, NACLs, S3, KMS, EC2, Lambda, CloudTrail, Config, GuardDuty, Security Hub e Systems Manager. Confirme a documentação atual e as particularidades da conta/região.

## Azure e GCP

Azure: Entra ID, RBAC, subscriptions, VNets, NSGs, Key Vault, Storage, Defender for Cloud, Monitor e Activity Logs.

GCP: IAM, Organization Policies, projects, VPC firewall, Cloud Storage, KMS, Cloud Audit Logs, Security Command Center e Workload Identity.

## Segurança operacional

- Comece com consultas read-only.
- Não altere políticas, rotas, firewall ou IAM sem aprovação explícita.
- Não desative logging ou detecção para facilitar testes.
- Proteja identificadores e dados da conta.
- Confirme conta, projeto, tenant, região e ambiente antes de qualquer operação.
- Use dry-run/plan quando disponível.
- Inclua rollback e valide dependências.

## Referências recomendadas

Documentação oficial dos provedores, AWS Well-Architected Security Pillar, Azure Security Benchmark, Google Cloud Security Foundations, CIS Benchmarks e NIST.
