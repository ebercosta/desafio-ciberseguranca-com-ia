# Fundamentos de Segurança em Cloud

## 1. Objetivo e modelo de responsabilidade

Segurança em cloud envolve proteger identidades, dados, workloads, redes, aplicações, configurações e operações em provedores como AWS, Azure e Google Cloud.

O modelo de responsabilidade compartilhada distribui obrigações entre provedor e cliente. A divisão exata depende do serviço e do modelo contratado (IaaS, PaaS ou SaaS). O provedor protege componentes sob sua responsabilidade; o cliente continua responsável por aspectos como identidade, dados, configurações e uso seguro do serviço, conforme o contrato.

Não presuma que “estar na cloud” significa estar automaticamente seguro ou que o provedor assume toda a segurança.

## 2. Modelos de serviço

- **IaaS:** cliente administra mais componentes, como sistema operacional, rede lógica, aplicações e dados.
- **PaaS:** provedor gerencia parte maior da plataforma; cliente continua responsável por aplicações, identidades, dados e configurações disponíveis.
- **SaaS:** provedor opera a aplicação; cliente administra usuários, permissões, dados, configurações e integrações oferecidas.

Responsabilidades devem ser verificadas por serviço, não apenas por categoria.

## 3. Identidade e acesso (IAM)

IAM é uma das principais fronteiras de segurança cloud.

Conceitos:
- usuários, grupos, roles e service principals;
- políticas de identidade e de recurso;
- federação e SSO;
- credenciais temporárias;
- MFA;
- trust relationships;
- permissões administrativas;
- condição, contexto e escopo de políticas.

Princípios:
- menor privilégio;
- evitar credenciais permanentes quando identidades temporárias são viáveis;
- separar funções administrativas e operacionais;
- revisar permissões e relações de confiança;
- proteger contas raiz ou altamente privilegiadas;
- auditar criação, uso e alteração de credenciais.

Uma política aparentemente restrita pode conceder acesso amplo por meio de combinações, herança, wildcard ou trust policy. Avalie o efeito efetivo.

## 4. Redes cloud

Componentes comuns:
- redes virtuais e sub-redes;
- tabelas de rotas;
- internet gateways e NAT;
- security groups ou controles stateful;
- network ACLs;
- balanceadores;
- VPN e conectividade privada;
- endpoints privados;
- DNS privado e público.

A exposição depende da combinação entre endereço, rota, firewall, listener, configuração da aplicação e identidade. Uma instância em sub-rede pública não é necessariamente acessível, e uma instância privada pode ter caminhos indiretos de exposição.

Aplique segmentação por função e ambiente, restrinja egress quando viável e evite acesso administrativo direto da internet.

## 5. Storage e proteção de dados

Serviços de object storage, discos, bancos gerenciados e backups podem armazenar dados sensíveis.

Avalie:
- políticas de acesso e exposição pública;
- criptografia em repouso e em trânsito;
- gestão de chaves;
- versionamento e retenção;
- logs de acesso;
- replicação e residência dos dados;
- classificação e ciclo de vida;
- backups e restauração.

Criptografia não corrige política de acesso excessiva. Dados cifrados ainda podem ser expostos por identidades autorizadas indevidamente ou por chaves comprometidas.

## 6. Compute, containers e serverless

Workloads incluem máquinas virtuais, containers, Kubernetes, funções serverless e serviços gerenciados.

Controles relevantes:
- imagens e sistemas atualizados;
- identidades de workload com privilégios mínimos;
- metadata service protegido;
- secrets fora de imagens e código;
- isolamento de rede;
- configuração segura de runtime;
- logging e monitoramento;
- gestão de vulnerabilidades;
- políticas de admissão e configuração em orquestradores.

Em Kubernetes, considere RBAC, NetworkPolicy, secrets, admission control, segurança de nodes, imagens, API server e isolamento entre namespaces. Namespace não é, isoladamente, fronteira forte de segurança.

## 7. Serviços de metadados e credenciais

Serviços de metadata podem fornecer informações e credenciais temporárias a workloads. Acesso indevido a metadata pode permitir roubo de credenciais e escalonamento.

Proteja endpoints de metadata conforme as recomendações do provedor, limite acesso a partir de workloads e evite SSRF. Não exponha tokens temporários ou credenciais em logs.

## 8. Logging, monitoramento e postura

Telemetria cloud pode incluir:
- eventos de plano de controle;
- logs de acesso a dados;
- flow logs;
- logs de identidade;
- eventos de workload;
- alertas de postura e detecção;
- trilhas de auditoria.

Garanta habilitação, cobertura regional, retenção, proteção contra alteração e centralização. A ausência de eventos pode indicar falta de logging, não ausência de atividade.

Ferramentas CSPM/CNAPP e serviços nativos ajudam a identificar configurações e comportamentos suspeitos, mas findings precisam de validação contextual.

## 9. Segredos e chaves

Utilize serviços de gestão de segredos e chaves quando apropriado. Separe permissões para administrar chaves e utilizá-las, aplique rotação conforme risco e audite operações.

Evite:
- secrets em repositórios;
- credenciais embutidas em imagens;
- variáveis de ambiente persistentes sem controle;
- permissões amplas de leitura de secrets;
- compartilhamento entre ambientes;
- exposição em logs e pipelines.

## 10. Governança e organização

Organizações cloud podem usar contas, subscriptions, projects, management groups, folders e organizações para separar ambientes e responsabilidades.

Uma estrutura bem governada favorece:
- isolamento entre produção e não produção;
- políticas centralizadas;
- logging central;
- gestão de custos e inventário;
- guardrails;
- segregação administrativa;
- resposta consistente a incidentes.

## 11. Resiliência e continuidade

Considere zonas e regiões, redundância, backups, recuperação de desastres, dependências de serviços gerenciados e limites de quota.

Alta disponibilidade não é sinônimo de backup. Replicação pode propagar exclusões ou corrupção. Teste restauração e recuperação de ponta a ponta.

## 12. Como avaliar um ambiente cloud

1. Identifique contas, projetos, regiões e ativos.
2. Entenda o modelo de responsabilidade do serviço.
3. Avalie identidades, políticas e trust relationships.
4. Mapeie exposição e fluxos de rede.
5. Verifique storage, dados, chaves e secrets.
6. Analise workloads, imagens e configurações.
7. Confirme logging, detecção e retenção.
8. Avalie backups, resiliência e recuperação.
9. Correlacione findings com criticidade e contexto.
10. Defina correções, validação e responsáveis.

Para orientação específica de provedores, consulte `references/CLOUD-SECURITY.md`. Para risco, remediação e incidentes, consulte as respectivas referências.
