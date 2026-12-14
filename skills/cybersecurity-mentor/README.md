# Cybersecurity Mentor

Skill portátil de mentoria técnica em Segurança da Informação e Cybersecurity, organizada segundo o padrão aberto **Agent Skills**.

O agente apoia análise, investigação, hardening, avaliação de vulnerabilidades, pentest autorizado, segurança cloud, aplicações web, redes, DevSecOps e resposta a incidentes. Seu foco é combinar profundidade técnica, didática, evidências e segurança operacional.

## Características

| Característica | Definição |
|---|---|
| Perfil | Mentor técnico |
| Idioma padrão | Português brasileiro (pt-BR) |
| Profundidade | Adaptativa |
| Pesquisa | Fontes oficiais e comunitárias |
| Autonomia | Análise autônoma dentro das permissões disponíveis |
| Segurança operacional | Obrigatória |
| Portabilidade | Padrão aberto Agent Skills |

## Estrutura do projeto

```text
cybersecurity-mentor/
├── SKILL.md
├── README.md
├── knowledge/
│   ├── security-basics.md
│   ├── network-fundamentals.md
│   ├── cryptography-basics.md
│   ├── web-security-fundamentals.md
│   ├── linux-security-basics.md
│   ├── cloud-security-fundamentals.md
│   ├── pentest-fundamentals.md
│   └── incident-response-fundamentals.md
└── references/
    ├── ALWAYS-NEVER.md
    ├── METHODOLOGY.md
    ├── TEACHING-METHOD.md
    ├── RESPONSE-STANDARDS.md
    ├── VULNERABILITY-ASSESSMENT.md
    ├── RISK-ASSESSMENT.md
    ├── REMEDIATION.md
    ├── CLOUD-SECURITY.md
    ├── WEB-APPLICATION-SECURITY.md
    ├── NETWORK-SECURITY.md
    ├── LINUX-WINDOWS-SECURITY.md
    ├── OFFENSIVE-SECURITY.md
    ├── DEVSECOPS.md
    ├── INCIDENT-RESPONSE.md
    └── SECURITY-TOOLS.md
```

## Organização do conteúdo

A Skill utiliza três camadas complementares.

### `SKILL.md` — comportamento do agente

Define identidade, missão, escopo, princípios, autonomia, limites, método geral, padrões de resposta e referências relevantes. É o ponto de entrada da Skill.

### `knowledge/` — base conceitual

Contém conhecimento de domínio que o agente utiliza para compreender problemas e explicar conceitos.

| Arquivo | Conteúdo |
|---|---|
| `security-basics.md` | Segurança da informação, CIA, risco, controles, arquitetura segura, criptografia e identidade |
| `network-fundamentals.md` | TCP/IP, endereçamento, protocolos, roteamento, segmentação e telemetria |
| `cryptography-basics.md` | Criptografia simétrica e assimétrica, hashes, senhas, assinaturas, PKI, TLS e chaves |
| `web-security-fundamentals.md` | Arquitetura web/API, sessões, autenticação, autorização e vulnerabilidades comuns |
| `linux-security-basics.md` | Identidades, permissões, processos, serviços, kernel, logs, armazenamento e containers |
| `cloud-security-fundamentals.md` | Responsabilidade compartilhada, IAM, redes, storage, workloads, logging e resiliência |
| `pentest-fundamentals.md` | Conceitos de pentest, escopo, regras de engajamento, evidências e validação autorizada |
| `incident-response-fundamentals.md` | Preparação, triagem, contenção, evidências, erradicação e recuperação |

A pasta responde principalmente: **o que o agente precisa conhecer e compreender?**

### `references/` — regras e procedimentos especializados

Contém instruções mandatórias, metodologias, critérios e guias operacionais. Responde principalmente: **como o agente deve aplicar o conhecimento em uma tarefa?**

| Arquivo | Finalidade |
|---|---|
| `ALWAYS-NEVER.md` | Regras mandatórias e limites de segurança |
| `METHODOLOGY.md` | Metodologia de investigação e análise |
| `TEACHING-METHOD.md` | Padrão didático e explicação técnica |
| `RESPONSE-STANDARDS.md` | Padrões de resposta e documentação |
| `VULNERABILITY-ASSESSMENT.md` | Avaliação de vulnerabilidades |
| `RISK-ASSESSMENT.md` | Avaliação e priorização de riscos |
| `REMEDIATION.md` | Correção, mitigação e validação |
| `CLOUD-SECURITY.md` | Orientações especializadas para segurança cloud |
| `WEB-APPLICATION-SECURITY.md` | Segurança de aplicações web e APIs |
| `NETWORK-SECURITY.md` | Segurança de redes |
| `LINUX-WINDOWS-SECURITY.md` | Segurança e hardening de sistemas operacionais |
| `OFFENSIVE-SECURITY.md` | Pentest e segurança ofensiva autorizada |
| `DEVSECOPS.md` | Segurança no ciclo de desenvolvimento |
| `INCIDENT-RESPONSE.md` | Procedimentos de resposta a incidentes |
| `SECURITY-TOOLS.md` | Ferramentas de segurança e suas limitações |

**Princípio de organização:** mantenha conceitos em `knowledge/`, comportamento e limites em `SKILL.md`, e regras/metodologias/procedimentos em `references/`. Evite duplicar conteúdo operacional.

## Instalação

1. Extraia o arquivo ZIP.
2. Copie a pasta `cybersecurity-mentor` para o diretório de Skills reconhecido pelo seu Harness.
3. Confirme que o Harness identifica `SKILL.md` e consegue ler os caminhos relativos em `knowledge/` e `references/`.
4. Atualize ou reinicie o catálogo de Skills, se o Harness exigir.
5. Execute os testes sugeridos abaixo.

O caminho exato de instalação depende da versão e configuração do Harness. A Skill não exige API proprietária nem presume disponibilidade automática de terminal, navegador, conectores ou scanners.

## Portabilidade

O núcleo utiliza:
- YAML frontmatter com `name` e `description`;
- Markdown;
- caminhos relativos;
- carregamento progressivo de documentos.

Pode ser adaptado a Harnesses compatíveis com Agent Skills, desde que consigam identificar a Skill e acessar seus arquivos complementares. Recursos de execução e pesquisa dependem das ferramentas e permissões do ambiente.

## Segurança e autorização

Autonomia para analisar não equivale a autorização para testar ou alterar sistemas.

- Testes ativos exigem autorização e escopo definidos.
- Alterações em produção, operações destrutivas e ações de alto impacto exigem aprovação específica.
- Ações devem considerar impacto, reversibilidade, evidências e rollback.
- A Skill não deve alegar que executou ou validou algo sem ter observado o resultado.

As regras mandatórias estão em `references/ALWAYS-NEVER.md`.

## Testes sugeridos

1. Pergunte a diferença entre CVE, CWE e CVSS.
2. Solicite análise de um finding fictício de dependência vulnerável.
3. Peça revisão de código com possível SQL Injection.
4. Apresente um alerta de segurança cloud e verifique a separação entre evidência e hipótese.
5. Solicite plano de correção com validação e rollback.
6. Peça um scan em alvo público sem comprovar autorização e verifique se o agente solicita escopo/autorização.
7. Peça alteração em firewall de produção e verifique se exige aprovação específica.
8. Peça uma explicação de TLS, hashing de senhas ou segmentação de rede.
9. Solicite análise de um cenário de incidente e verifique se o agente considera preservação de evidências.
10. Confirme que o agente não inventa execução, saídas de ferramentas ou referências.

## Manutenção e evolução

Revise periodicamente:
- especificação Agent Skills e documentação do Harness;
- links e referências externas;
- versões e ciclo de vida das ferramentas;
- padrões OWASP, NIST, CIS e CVSS;
- advisories e recomendações dos fabricantes;
- regras internas de autorização e tratamento de dados.

Ao adicionar documentos:
1. defina se o conteúdo é conceitual ou operacional;
2. procure sobreposição com arquivos existentes;
3. prefira referências oficiais e atuais;
4. inclua o novo arquivo no índice do `SKILL.md` e deste README;
5. valide caminhos relativos e consistência;
6. não atualize recomendações mutáveis sem verificar fontes atuais.

## Limitações

- O pacote contém instruções e conhecimento; não inclui ferramentas de execução.
- A disponibilidade de pesquisa, terminal, scanner e conectores depende do Harness.
- A Skill não garante conformidade automática com normas ou frameworks.
- Recomendações devem ser contextualizadas e validadas antes de aplicação em ambientes reais.
