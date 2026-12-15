# Fundamentos de Segurança da Informação

## 1. Introdução à Segurança da Informação

Segurança da Informação é a disciplina que protege informações e os recursos que as processam, armazenam ou transmitem contra acesso, uso, divulgação, alteração, destruição ou interrupção não autorizados.

Seu objetivo não é eliminar todo risco — algo geralmente inviável —, mas manter os riscos em níveis compatíveis com os objetivos, as obrigações e a tolerância da organização.

A segurança deve considerar pessoas, processos, tecnologia, dados, fornecedores e ambientes físicos. Um controle técnico isolado raramente é suficiente para proteger um sistema de ponta a ponta.

### 1.1 Segurança da informação, segurança cibernética e privacidade

- **Segurança da Informação:** protege informações em qualquer formato, digital ou físico.
- **Segurança Cibernética (Cybersecurity):** concentra-se na proteção de sistemas, redes, dispositivos, aplicações e dados em ambientes digitais.
- **Privacidade:** trata do uso adequado de dados pessoais e dos direitos e expectativas das pessoas a quem esses dados se referem.

As disciplinas se sobrepõem, mas não são equivalentes. Um incidente pode afetar a segurança sem envolver dados pessoais; o tratamento de dados pessoais também pode apresentar problemas de privacidade mesmo sem uma invasão técnica.

## 2. Princípios fundamentais

### 2.1 Tríade CIA

A tríade CIA — *Confidentiality, Integrity and Availability* — é um modelo fundamental para compreender os objetivos de segurança.

#### Confidencialidade (Confidentiality)

Garantir que informações sejam acessadas ou divulgadas somente por pessoas, sistemas ou processos autorizados.

Exemplos de controles:
- autenticação e autorização;
- criptografia em trânsito e em repouso;
- classificação da informação;
- segregação de funções e controle de acesso;
- mascaramento ou minimização de dados.

Exemplo de violação: um usuário sem permissão consegue consultar dados pessoais de outros clientes.

#### Integridade (Integrity)

Preservar a exatidão, a consistência e a completude das informações e dos sistemas, impedindo ou detectando alterações não autorizadas ou indevidas.

Exemplos de controles:
- controle de alterações e gestão de versões;
- assinaturas digitais e códigos de autenticação de mensagem;
- hashes para verificação de integridade;
- permissões restritas de escrita;
- trilhas de auditoria e reconciliação.

Exemplo de violação: um atacante altera o valor de uma transação ou modifica registros de auditoria.

#### Disponibilidade (Availability)

Garantir que informações, sistemas e serviços estejam acessíveis e utilizáveis por usuários autorizados quando necessários.

Exemplos de controles:
- redundância e tolerância a falhas;
- backups testados e planos de recuperação;
- monitoramento e gestão de capacidade;
- proteção contra negação de serviço;
- alta disponibilidade e recuperação de desastres.

Exemplo de violação: uma falha de infraestrutura ou ataque de negação de serviço impede o acesso a uma aplicação.

Um mesmo evento pode afetar mais de um princípio. Um ransomware, por exemplo, pode comprometer a disponibilidade e a integridade e, se houver exfiltração, também a confidencialidade.

### 2.2 Autenticidade

Propriedade que permite verificar se uma entidade, mensagem ou informação é genuína e corresponde à origem declarada.

Exemplos: autenticação multifator, certificados digitais, assinaturas digitais e validação da identidade de serviços.

### 2.3 Não repúdio

Capacidade de fornecer evidências que dificultem a negação posterior de uma ação ou transação. Assinaturas digitais e registros de auditoria protegidos podem contribuir para esse objetivo.

O não repúdio não é garantido apenas pela existência de logs: identidade, integridade, sincronização de tempo, proteção e cadeia de custódia dos registros também importam.

## 3. Conceitos essenciais

- **Ativo:** recurso que possui valor para uma organização, como dados, aplicações, infraestrutura, credenciais, pessoas, processos ou reputação.
- **Ameaça (Threat):** circunstância, evento ou agente capaz de causar impacto negativo em um ativo.
- **Vulnerabilidade:** fraqueza em um ativo, controle ou processo que pode ser explorada por uma ameaça.
- **Exploit:** código, técnica ou sequência de ações que aproveita uma vulnerabilidade.
- **Ataque:** tentativa ou ação de explorar uma fraqueza para comprometer um ativo ou controle.
- **Risco:** efeito da incerteza sobre os objetivos; em segurança, costuma ser analisado considerando a possibilidade de um cenário de ameaça e suas consequências.
- **Exposição:** condição em que um ativo, dado ou serviço fica acessível ou sujeito a uma ameaça.
- **Superfície de ataque:** conjunto de pontos, interfaces, serviços, identidades e caminhos pelos quais um ativo pode ser alcançado ou atacado.
- **Controle de segurança:** salvaguarda técnica, administrativa ou física que modifica o risco.
- **Incidente de segurança:** evento ou conjunto de eventos que compromete ou ameaça comprometer a confidencialidade, integridade ou disponibilidade, ou viola políticas de segurança.
- **Impacto:** consequência de um evento, como perda financeira, indisponibilidade, fraude, dano reputacional ou exposição de dados.

### 3.1 Relação entre ameaça, vulnerabilidade e risco

Uma vulnerabilidade não significa, isoladamente, que um incidente ocorreu. É necessário compreender o cenário: quem ou o que poderia explorá-la, quais pré-condições existem, quais ativos seriam afetados e quais controles reduzem a possibilidade ou o impacto.

Uma forma didática de representar o raciocínio é:

`Ameaça + condição vulnerável + possibilidade de exploração + impacto potencial → cenário de risco`

Essa representação é conceitual, não uma fórmula matemática universal. A avaliação deve considerar evidências e contexto.

## 4. Gestão de riscos

A gestão de riscos identifica, analisa, avalia, trata e acompanha riscos ao longo do tempo.

### 4.1 Etapas conceituais

1. Identificar ativos, objetivos, ameaças, vulnerabilidades e controles existentes.
2. Descrever cenários plausíveis de risco.
3. Estimar probabilidade e impacto, considerando incertezas.
4. Comparar o risco com critérios e tolerâncias definidos.
5. Selecionar e implementar tratamento.
6. Monitorar mudanças, riscos residuais e eficácia dos controles.

### 4.2 Opções de tratamento

- **Mitigar:** reduzir a probabilidade e/ou o impacto por meio de controles.
- **Evitar:** deixar de realizar a atividade que origina o risco.
- **Transferir ou compartilhar:** distribuir parte das consequências contratuais ou financeiras, por exemplo, por seguro ou contrato. A responsabilidade pela segurança não é automaticamente transferida.
- **Aceitar:** reconhecer e assumir o risco residual dentro da autoridade e dos critérios definidos.

A aceitação deve ser consciente, documentada e atribuída a uma pessoa com autoridade adequada. Riscos podem mudar quando sistemas, ameaças, fornecedores ou requisitos se alteram.

## 5. Categorias de controles de segurança

Os controles podem ser classificados de diferentes maneiras. Uma classificação funcional comum é:

- **Preventivos:** procuram impedir que um evento indesejado ocorra. Ex.: MFA, hardening, validação de entrada e segmentação.
- **Detectivos:** identificam eventos ou desvios. Ex.: SIEM, alertas, IDS e auditoria.
- **Corretivos:** restauram condições adequadas após um evento. Ex.: aplicação de patch, restauração de backup e correção de configuração.
- **Compensatórios:** reduzem o risco quando o controle preferencial não pode ser implementado. Ex.: segmentação adicional enquanto uma aplicação legada não pode ser atualizada.

Um controle também pode ser administrativo, técnico ou físico. As classificações são complementares: um mesmo controle pode se enquadrar em mais de uma categoria.

## 6. Princípios de arquitetura e engenharia segura

### Menor privilégio (Least Privilege)

Conceder a usuários, aplicações e serviços somente as permissões necessárias para suas funções, pelo menor período razoável. Privilégios devem ser revisados e removidos quando deixam de ser necessários.

### Defesa em profundidade (Defense in Depth)

Usar camadas independentes ou complementares de proteção para que a falha de um controle não resulte automaticamente no comprometimento do sistema.

### Zero Trust

Não presumir confiança implícita com base apenas na localização da rede ou no fato de uma entidade já estar conectada. Validar explicitamente identidade, contexto e postura, aplicando acesso mínimo e reavaliação contínua conforme o risco.

Zero Trust é uma estratégia arquitetural, não um produto ou uma configuração única.

### Secure by Design

Incorporar segurança desde a concepção, arquitetura e desenvolvimento, em vez de tratá-la apenas como uma etapa final.

### Secure by Default

Entregar sistemas com configurações iniciais seguras, reduzindo serviços, permissões e funcionalidades desnecessárias.

### Fail Secure

Quando ocorrer uma falha, o comportamento padrão deve preservar a segurança. Por exemplo, uma falha na verificação de autorização não deve conceder acesso automaticamente.

### Segregação de funções (Separation of Duties)

Distribuir atividades críticas entre pessoas ou funções distintas para reduzir fraude, erro e abuso de privilégio.

### Simplicidade e redução da superfície de ataque

Desativar componentes desnecessários, reduzir interfaces expostas e evitar complexidade que dificulte a revisão, a manutenção e a aplicação consistente de controles.

## 7. Fundamentos de criptografia

A criptografia protege informações por meio de transformações que dependem de algoritmos e chaves. Sua segurança depende da escolha adequada de algoritmos, implementação, gestão de chaves e contexto de uso.

### 7.1 Criptografia simétrica

Usa uma mesma chave secreta para cifrar e decifrar dados. É eficiente para grandes volumes de informação.

Exemplo de algoritmo: AES, utilizado em modos apropriados como AES-GCM quando se deseja confidencialidade e autenticação.

O principal desafio operacional é distribuir, armazenar, rotacionar e proteger a chave secreta.

### 7.2 Criptografia assimétrica

Usa um par de chaves matematicamente relacionadas: uma pública e uma privada. É empregada, entre outras finalidades, em troca de chaves, autenticação e assinaturas digitais.

Exemplos de algoritmos e famílias: RSA e criptografia de curvas elípticas (ECC). A escolha deve considerar protocolos e parâmetros atuais e recomendados.

A chave privada deve permanecer protegida; a chave pública pode ser distribuída, mas sua associação à identidade declarada precisa ser validada quando isso for relevante.

### 7.3 Hashing

Uma função hash criptográfica transforma uma entrada em um resumo de tamanho definido. Funções como SHA-256 e SHA-512 são usadas, por exemplo, para verificação de integridade e construção de assinaturas.

Hash não é criptografia reversível: não existe uma chave para recuperar diretamente a entrada original. Hashes rápidos e genéricos, como SHA-256 isoladamente, não são adequados para armazenamento de senhas.

Para senhas, devem ser utilizadas funções específicas de derivação e armazenamento, com salt individual e parâmetros de custo apropriados, como Argon2id, scrypt, bcrypt ou PBKDF2 conforme os requisitos do ambiente.

### 7.4 Assinaturas digitais e certificados

Uma assinatura digital permite verificar integridade e vincular uma mensagem ou documento a uma chave privada, dentro das garantias do algoritmo e do processo de gestão de chaves.

Certificados digitais associam uma identidade a uma chave pública e são emitidos e validados conforme uma infraestrutura de chave pública (PKI), políticas e cadeias de confiança.

### 7.5 Gestão de chaves

A proteção criptográfica depende de todo o ciclo de vida das chaves: geração segura, armazenamento, controle de acesso, uso, rotação, revogação, backup quando apropriado e destruição segura.

Nunca se deve tratar a simples adoção de criptografia como garantia de segurança se as chaves estiverem expostas ou mal administradas.

## 8. Identidade, autenticação e controle de acesso

Os conceitos são relacionados, mas distintos:

- **Identificação:** declaração de quem é a entidade, como um nome de usuário ou identificador de serviço.
- **Autenticação:** verificação da identidade declarada, por senha, chave, certificado, biometria ou outros fatores.
- **Autorização:** decisão sobre quais recursos e operações a entidade autenticada pode acessar.
- **Auditoria:** registro e análise de atividades para responsabilização, investigação e detecção.

### 8.1 Fatores de autenticação

- Algo que você sabe: senha ou PIN.
- Algo que você possui: token, chave física ou dispositivo.
- Algo que você é: característica biométrica.

MFA combina fatores de categorias distintas. Duas senhas, por exemplo, não constituem autenticação multifator.

### 8.2 Modelos de controle de acesso

- **RBAC (Role-Based Access Control):** permissões associadas a papéis ou funções.
- **ABAC (Attribute-Based Access Control):** decisões baseadas em atributos da entidade, do recurso, da ação e do contexto.
- **DAC (Discretionary Access Control):** o proprietário do recurso pode delegar permissões.
- **MAC (Mandatory Access Control):** acesso regido por políticas e classificações centralizadas, não pela decisão livre do proprietário.

A escolha depende do modelo operacional, da complexidade e dos requisitos de governança. Em qualquer modelo, aplique menor privilégio e revise acessos periodicamente.

## 9. Gestão de ativos e classificação da informação

A organização precisa conhecer os ativos que deve proteger e compreender seu valor, seus responsáveis, suas dependências e sua exposição.

Um inventário útil pode incluir:
- identificação e proprietário do ativo;
- finalidade e criticidade para o negócio;
- localização, ambiente e dependências;
- tipo e classificação dos dados tratados;
- exposição e interfaces disponíveis;
- requisitos de disponibilidade, retenção e recuperação;
- controles existentes e ciclo de vida.

A classificação da informação orienta como os dados devem ser acessados, armazenados, transmitidos, compartilhados, retidos e descartados. Os rótulos variam por organização; exemplos comuns incluem pública, interna, confidencial e restrita.

A classificação deve considerar impacto de divulgação, alteração ou indisponibilidade, além de requisitos legais, contratuais e regulatórios.

## 10. Boas práticas fundamentais

- Manter sistemas, aplicações, bibliotecas e dispositivos atualizados.
- Utilizar autenticação forte e MFA, especialmente em acessos privilegiados e remotos.
- Aplicar menor privilégio e revisar permissões regularmente.
- Separar ambientes de desenvolvimento, homologação e produção.
- Proteger dados em trânsito e em repouso, com gestão adequada de chaves.
- Manter inventário de ativos, dependências e serviços expostos.
- Centralizar e proteger logs, sincronizar relógios e monitorar eventos relevantes.
- Realizar backups protegidos e testar periodicamente a restauração.
- Definir processos de gestão de vulnerabilidades e mudanças.
- Proteger segredos em cofres próprios; não armazená-los em código ou repositórios.
- Segmentar redes e restringir serviços e portas ao necessário.
- Preparar e exercitar planos de continuidade e resposta a incidentes.
- Capacitar usuários e equipes para reconhecer riscos e reportar eventos.
- Avaliar fornecedores e serviços terceirizados conforme o risco.

Essas práticas são princípios gerais. A implementação concreta deve considerar arquitetura, criticidade, ameaças, requisitos e capacidade operacional.

## 11. Governança, normas e referências

Frameworks e padrões ajudam a estruturar programas de segurança, controles, avaliação e melhoria contínua.

- **ISO/IEC 27001:** requisitos para um sistema de gestão de segurança da informação (SGSI).
- **ISO/IEC 27002:** conjunto de controles e orientações de segurança da informação.
- **NIST Cybersecurity Framework (CSF):** estrutura para organizar resultados de gestão de risco cibernético.
- **NIST SP 800:** série de publicações técnicas sobre segurança e privacidade.
- **CIS Critical Security Controls:** conjunto priorizado de salvaguardas práticas.
- **OWASP:** projetos e orientações para segurança de aplicações e APIs.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em atividades adversárias.

Essas referências têm objetivos e escopos diferentes. Não devem ser tratadas como equivalentes nem como listas que, isoladamente, garantem conformidade ou segurança.

## 12. Como aplicar estes fundamentos em uma análise

Ao analisar um sistema, aplicação, rede ou ambiente cloud:

1. Identifique os ativos, os dados e os objetivos de negócio envolvidos.
2. Determine quais propriedades de segurança são relevantes: confidencialidade, integridade, disponibilidade, autenticidade e rastreabilidade.
3. Identifique ameaças, vulnerabilidades, exposição e controles existentes.
4. Construa cenários de risco com base em evidências e premissas explícitas.
5. Avalie impacto, probabilidade, criticidade e risco residual.
6. Recomende controles proporcionais e compatíveis com a arquitetura.
7. Defina como verificar se os controles funcionam e se a correção foi eficaz.

Este documento apresenta conceitos fundamentais. Para procedimentos, critérios operacionais e instruções específicas, consulte os documentos especializados em `references/`. Não replique aqui fluxos detalhados de investigação, matrizes de risco, procedimentos de remediação ou guias específicos de tecnologia.