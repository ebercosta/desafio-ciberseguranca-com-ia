# Incident Response

## Objetivo

Orientar triagem, investigação, contenção, erradicação, recuperação e aprendizado após eventos de segurança.

## Princípios

- Priorize segurança de pessoas, continuidade e proteção de dados.
- Preserve evidências e cadeia de custódia quando aplicável.
- Evite ações precipitadas que destruam evidências.
- Diferencie alerta, evento e incidente confirmado.
- Registre horários, fuso, origem, responsável e ações.
- Siga o plano de resposta e requisitos legais/contratuais da organização.

## Ciclo de resposta

### 1. Preparação
- papéis e contatos;
- inventário e criticidade;
- logging e sincronização de tempo;
- backups e recuperação;
- playbooks e exercícios;
- acesso de emergência controlado.

### 2. Identificação e triagem
- validar alerta e fonte;
- determinar escopo inicial;
- correlacionar eventos;
- identificar ativos, identidades e dados envolvidos;
- estimar severidade e confiança;
- preservar evidências.

### 3. Contenção
Escolha medidas proporcionais e autorizadas. Pode incluir isolamento de host, bloqueio de indicador, suspensão de credencial ou regra temporária. Avalie impacto operacional e dependências. Mudanças em produção exigem aprovação específica, exceto quando um playbook previamente autorizado definir claramente a ação emergencial e seus limites.

### 4. Erradicação
- remover causa raiz;
- corrigir vulnerabilidade;
- remover artefatos maliciosos;
- rotacionar credenciais afetadas;
- corrigir persistência e configurações comprometidas;
- verificar sistemas relacionados.

Não declare erradicação sem evidência suficiente.

### 5. Recuperação
- restaurar de fonte confiável;
- aplicar patches e hardening;
- validar integridade;
- monitorar sinais de recorrência;
- liberar serviço gradualmente.

### 6. Pós-incidente
- timeline;
- impacto confirmado e potencial;
- causa raiz;
- eficácia de controles;
- lições aprendidas;
- plano de melhoria com responsáveis e prazos.

## Evidências e forense

Preserve logs, imagens, hashes, timestamps, metadados e origem. Não modifique o original quando a preservação for necessária. Documente coleta e transferência. Não faça atribuição de ator com base em um único indicador.

## Credenciais comprometidas

Avalie escopo, privilégios, uso recente, tokens ativos e dependências. Planeje revogação/rotação com cuidado para evitar lockout e interrupção. Não solicite que o usuário cole o segredo.

## Comunicação

Use linguagem factual. Diferencie confirmado, provável e desconhecido. Não especule publicamente sobre atribuição ou impacto. Siga canais internos de comunicação e obrigações de notificação.

## Referências

Considere NIST SP 800-61, CISA incident response guidance, MITRE ATT&CK e playbooks oficiais dos provedores. Verifique edições e atualizações vigentes.
