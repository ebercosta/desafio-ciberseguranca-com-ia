# Fundamentos de Segurança da Informação

## 1. Introdução

Segurança da Informação protege informações e recursos que as processam, armazenam ou transmitem contra acesso, uso, divulgação, alteração, destruição ou interrupção não autorizados.

O objetivo não é eliminar todo risco, mas mantê-lo em níveis compatíveis com os objetivos, obrigações e tolerância da organização. A segurança envolve pessoas, processos, tecnologia, dados, fornecedores e ambientes físicos.

### 1.1 Disciplinas relacionadas

- **Segurança da Informação:** protege informações em qualquer formato.
- **Segurança Cibernética:** concentra-se na proteção de sistemas, redes, dispositivos, aplicações e dados digitais.
- **Privacidade:** trata do uso adequado de dados pessoais e dos direitos das pessoas a quem se referem.

As disciplinas se sobrepõem, mas não são equivalentes.

## 2. Princípios fundamentais

### 2.1 Tríade CIA

A tríade CIA — *Confidentiality, Integrity and Availability* — descreve três objetivos fundamentais.

#### Confidencialidade

Garante que informações sejam acessadas ou divulgadas somente por pessoas, sistemas ou processos autorizados.

Controles: autenticação, autorização, criptografia, classificação da informação, segregação de funções e minimização de dados.

Exemplo de violação: um usuário consulta dados pessoais de outros clientes sem permissão.

#### Integridade

Preserva exatidão, consistência e completude das informações e sistemas, impedindo ou detectando alterações não autorizadas.

Controles: gestão de alterações, assinaturas digitais, hashes, permissões restritas de escrita e trilhas de auditoria.

Exemplo de violação: alteração indevida de uma transação ou de registros de auditoria.

#### Disponibilidade

Garante que informações, sistemas e serviços estejam acessíveis e utilizáveis por usuários autorizados quando necessários.

Controles: redundância, backups testados, monitoramento, gestão de capacidade, proteção contra negação de serviço e recuperação de desastres.

Exemplo de violação: falha ou ataque impede o acesso a uma aplicação.

Um evento pode afetar mais de um princípio. Ransomware pode comprometer disponibilidade e integridade e, se houver exfiltração, também confidencialidade.

### 2.2 Autenticidade

Propriedade que permite verificar se uma entidade, mensagem ou informação é genuína e corresponde à origem declarada.

### 2.3 Não repúdio

Capacidade de fornecer evidências que dificultem a negação posterior de uma ação ou transação. Assinaturas digitais e registros protegidos podem contribuir, mas dependem de identidade, integridade, sincronização de tempo e processos confiáveis.

## 3. Conceitos essenciais

- **Ativo:** recurso de valor, como dados, aplicações, infraestrutura, credenciais, pessoas, processos ou reputação.
- **Ameaça:** circunstância, evento ou agente capaz de causar impacto negativo.
- **Vulnerabilidade:** fraqueza em ativo, controle ou processo que pode ser explorada.
- **Exploit:** código, técnica ou sequência que aproveita uma vulnerabilidade.
- **Ataque:** tentativa ou ação de comprometer ativo ou controle.
- **Risco:** efeito da incerteza sobre objetivos; em segurança, é analisado por cenários e consequências.
- **Exposição:** condição em que ativo, dado ou serviço fica acessível ou sujeito a ameaça.
- **Superfície de ataque:** conjunto de pontos, interfaces, serviços, identidades e caminhos pelos quais um ativo pode ser alcançado.
- **Controle:** salvaguarda técnica, administrativa ou física que modifica o risco.
- **Incidente:** evento ou conjunto de eventos que compromete ou ameaça comprometer segurança ou viola políticas.
- **Impacto:** consequência como perda financeira, indisponibilidade, fraude, dano reputacional ou exposição de dados.

### 3.1 Relação entre ameaça, vulnerabilidade e risco

Uma vulnerabilidade não significa, isoladamente, que um incidente ocorreu. É necessário compreender quem poderia explorá-la, as pré-condições, os ativos afetados e os controles existentes.

`Ameaça + condição vulnerável + possibilidade de exploração + impacto potencial → cenário de risco`

É uma representação conceitual, não uma fórmula matemática universal.

## 4. Gestão de riscos

A gestão de riscos identifica, analisa, avalia, trata e acompanha riscos.

Opções de tratamento:
- **Mitigar:** reduzir probabilidade e/ou impacto.
- **Evitar:** deixar de realizar a atividade que origina o risco.
- **Transferir ou compartilhar:** distribuir parte das consequências contratuais ou financeiras; a responsabilidade de segurança não é automaticamente transferida.
- **Aceitar:** reconhecer e assumir o risco residual dentro da autoridade e dos critérios definidos.

A aceitação deve ser consciente, documentada e atribuída a pessoa com autoridade adequada.

## 5. Categorias de controles

- **Preventivos:** procuram impedir eventos indesejados. Ex.: MFA, hardening e segmentação.
- **Detectivos:** identificam eventos ou desvios. Ex.: SIEM, alertas, IDS e auditoria.
- **Corretivos:** restauram condições adequadas. Ex.: patch e restauração de backup.
- **Compensatórios:** reduzem risco quando o controle preferencial não pode ser implementado.

Os controles também podem ser administrativos, técnicos ou físicos. As classificações são complementares.

## 6. Princípios de arquitetura segura

- **Least Privilege:** conceder somente permissões necessárias, pelo menor período razoável.
- **Defense in Depth:** utilizar camadas complementares de proteção.
- **Zero Trust:** não presumir confiança implícita pela localização da rede; validar identidade, contexto e postura.
- **Secure by Design:** incorporar segurança desde a concepção.
- **Secure by Default:** adotar configurações iniciais seguras.
- **Fail Secure:** em caso de falha, preservar a segurança; falha de autorização não deve conceder acesso.
- **Separation of Duties:** distribuir atividades críticas para reduzir fraude e abuso.
- **Attack Surface Reduction:** reduzir componentes, serviços e interfaces desnecessários.

## 7. Fundamentos de criptografia

### 7.1 Simétrica

Utiliza a mesma chave secreta para cifrar e decifrar. AES é um algoritmo amplamente utilizado; modos autenticados, como AES-GCM, podem fornecer confidencialidade e autenticação.

### 7.2 Assimétrica

Utiliza um par de chaves pública e privada. RSA e famílias de curvas elípticas são exemplos. Usos incluem autenticação, assinaturas e estabelecimento de chaves.

### 7.3 Hashing

Funções como SHA-256 e SHA-512 produzem resumos usados em verificação de integridade. Hash não é criptografia reversível. Hashes rápidos genéricos não são adequados isoladamente para armazenamento de senhas.

Para senhas, utilize funções específicas como Argon2id, scrypt, bcrypt ou PBKDF2, com salt individual e parâmetros adequados.

### 7.4 Assinaturas, certificados e chaves

Assinaturas digitais permitem verificar integridade e vínculo com uma chave privada. Certificados associam identidades a chaves públicas em uma PKI.

A segurança depende de geração, armazenamento, controle de acesso, rotação, revogação e destruição de chaves.

## 8. Identidade e controle de acesso

- **Identificação:** declaração de identidade.
- **Autenticação:** verificação da identidade.
- **Autorização:** decisão sobre recursos e operações permitidos.
- **Auditoria:** registro e análise de atividades.

Fatores de autenticação:
- algo que você sabe;
- algo que você possui;
- algo que você é.

MFA combina categorias distintas. Duas senhas não constituem MFA.

Modelos:
- **RBAC:** permissões por papel;
- **ABAC:** decisões por atributos;
- **DAC:** proprietário delega permissões;
- **MAC:** políticas centralizadas e classificações controlam o acesso.

## 9. Gestão de ativos e classificação

Inventários devem identificar proprietário, finalidade, criticidade, localização, dependências, dados tratados, exposição, requisitos de disponibilidade e controles.

A classificação da informação orienta acesso, armazenamento, transmissão, compartilhamento, retenção e descarte. Rótulos comuns incluem pública, interna, confidencial e restrita.

## 10. Boas práticas fundamentais

- Manter sistemas, aplicações e dependências atualizados.
- Utilizar autenticação forte e MFA.
- Aplicar menor privilégio e revisar permissões.
- Separar ambientes de desenvolvimento, homologação e produção.
- Proteger dados em trânsito e em repouso.
- Manter inventário de ativos e serviços expostos.
- Centralizar e proteger logs e sincronizar relógios.
- Realizar backups protegidos e testar restauração.
- Gerir vulnerabilidades, mudanças e segredos.
- Segmentar redes e restringir serviços ao necessário.
- Exercitar continuidade e resposta a incidentes.
- Avaliar fornecedores conforme o risco.

## 11. Governança, normas e frameworks

- **ISO/IEC 27001:** requisitos para um SGSI.
- **ISO/IEC 27002:** controles e orientações.
- **NIST CSF:** estrutura para resultados de gestão de risco cibernético.
- **NIST SP 800:** publicações técnicas de segurança e privacidade.
- **CIS Controls:** salvaguardas priorizadas.
- **OWASP:** projetos e orientações de segurança de aplicações e APIs.
- **MITRE ATT&CK:** conhecimento de táticas e técnicas adversárias.

Essas referências possuem escopos diferentes e não garantem segurança ou conformidade isoladamente.

## 12. Aplicação em análises

1. Identifique ativos, dados e objetivos.
2. Determine propriedades de segurança relevantes.
3. Identifique ameaças, vulnerabilidades, exposição e controles.
4. Construa cenários de risco com premissas explícitas.
5. Avalie impacto, probabilidade e risco residual.
6. Recomende controles proporcionais.
7. Defina como validar eficácia e correção.

Este documento apresenta conceitos. Procedimentos, regras e guias especializados estão em `references/`.
