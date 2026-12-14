# Fundamentos de Resposta a Incidentes

## 1. Objetivo

Resposta a incidentes é o conjunto coordenado de atividades para preparar, identificar, analisar, conter, erradicar e recuperar-se de eventos de segurança, além de aprender com eles.

O objetivo é reduzir impacto, preservar evidências, restaurar operações com segurança e prevenir recorrência. A resposta deve ser integrada à gestão de riscos, continuidade, privacidade, jurídico, comunicação e operação de TI.

Procedimentos detalhados estão em `references/INCIDENT-RESPONSE.md`.

## 2. Evento, alerta e incidente

- **Evento:** ocorrência observável em um sistema ou processo.
- **Alerta:** notificação gerada por regra, ferramenta ou pessoa, indicando possível condição relevante.
- **Incidente:** evento ou conjunto de eventos que compromete ou ameaça comprometer segurança, políticas ou operações.

Nem todo alerta é incidente. A triagem deve considerar evidências, contexto, impacto e confiança.

## 3. Preparação

A preparação reduz o tempo de resposta e melhora a qualidade das decisões.

Elementos fundamentais:
- plano e critérios de declaração de incidente;
- papéis, responsabilidades e contatos;
- inventário e mapa de dependências;
- logging e telemetria;
- sincronização de tempo;
- backups e procedimentos de recuperação;
- ferramentas e acessos de emergência;
- procedimentos de preservação de evidências;
- comunicação interna e externa;
- exercícios e simulações.

A equipe deve conhecer previamente quem pode autorizar contenção, indisponibilidade e mudanças emergenciais.

## 4. Detecção e triagem

Fontes comuns:
- alertas de SIEM, EDR, IDS/IPS e cloud security;
- logs de identidade, autenticação e acesso;
- alterações de configuração;
- telemetria de rede;
- denúncias de usuários;
- notificações de fornecedores;
- indicadores de comprometimento (IOCs).

Na triagem, determine:
- o que foi observado;
- quando começou e se continua;
- ativos e identidades envolvidos;
- alcance conhecido e possível;
- dados potencialmente afetados;
- controles que podem estar comprometidos;
- confiança e lacunas da evidência.

Não confunda ausência de logs com ausência de atividade maliciosa.

## 5. Classificação e priorização

A prioridade depende de impacto, alcance, criticidade do ativo, exposição, continuidade, dados envolvidos, privilégio e atividade adversária.

Considere:
- confidencialidade, integridade e disponibilidade;
- potencial de propagação;
- persistência;
- privilégio e identidade;
- obrigações legais e contratuais;
- impacto sobre clientes e operação;
- risco de destruir evidências durante a resposta.

Severidade técnica, prioridade operacional e classificação regulatória podem ser diferentes.

## 6. Contenção

Contenção limita impacto e propagação. Pode envolver isolamento de endpoint, bloqueio de credenciais, restrição de tráfego, suspensão de integração ou segmentação temporária.

A escolha deve equilibrar:
- interrupção do ataque;
- continuidade do negócio;
- preservação de evidências;
- possibilidade de o atacante perceber a resposta;
- risco de perda de dados;
- reversibilidade.

Contenção em produção exige autoridade, comunicação e avaliação do impacto. Não execute ações disruptivas sem aprovação apropriada, salvo quando houver procedimento emergencial previamente autorizado.

## 7. Preservação de evidências

Evidências podem incluir logs, imagens forenses, memória, snapshots, tráfego, arquivos e registros de cloud.

Princípios:
- documentar quem coletou, quando, onde e como;
- preservar originais;
- calcular hashes quando aplicável;
- registrar transferências e acessos;
- manter relógios e timestamps contextualizados;
- limitar acesso;
- evitar alterações desnecessárias no sistema investigado.

A cadeia de custódia e os requisitos legais variam conforme o caso e a jurisdição.

## 8. Erradicação

Erradicação remove a causa e os mecanismos do incidente, por exemplo:
- vulnerabilidade explorada;
- credenciais comprometidas;
- persistência maliciosa;
- configuração insegura;
- software não autorizado;
- acesso indevido de fornecedor.

Não remova artefatos antes de coletar evidências necessárias. Corrigir apenas o indicador visível pode deixar o vetor inicial ou outros mecanismos ativos.

## 9. Recuperação

A recuperação restaura serviços de forma controlada:
- utilizar fontes e backups confiáveis;
- corrigir a causa raiz;
- rotacionar segredos quando necessário;
- validar integridade e configuração;
- monitorar sinais de recorrência;
- liberar serviços gradualmente;
- documentar critérios de retorno.

Backup não deve ser considerado confiável sem validação de integridade e origem.

## 10. Comunicação e governança

A resposta pode exigir participação de segurança, infraestrutura, desenvolvimento, negócio, jurídico, privacidade, comunicação e fornecedores.

Comunicações devem ser:
- precisas e baseadas em fatos;
- coordenadas por responsáveis;
- adequadas ao público;
- consistentes com obrigações legais e contratuais;
- cuidadosas para não divulgar detalhes que aumentem o risco.

Não declare violação de dados pessoais sem evidências suficientes; ao mesmo tempo, não atrase a avaliação de obrigações de notificação.

## 11. Pós-incidente e melhoria contínua

Após estabilização:
- reconstrua a linha do tempo;
- identifique causa raiz e fatores contribuintes;
- avalie detecção e resposta;
- registre decisões e limitações;
- identifique controles ausentes ou ineficazes;
- atribua ações corretivas e responsáveis;
- atualize playbooks, alertas e treinamentos;
- acompanhe a conclusão das melhorias.

A análise deve buscar aprendizado e melhoria do sistema, não apenas atribuição individual de culpa.

## 12. Como estruturar uma investigação

1. Confirmar o alerta e a fonte.
2. Definir escopo e responsáveis.
3. Preservar evidências relevantes.
4. Construir linha do tempo.
5. Identificar ativos, identidades e dados envolvidos.
6. Estimar alcance e impacto.
7. Recomendar contenção proporcional.
8. Investigar vetor inicial e persistência.
9. Planejar erradicação e recuperação.
10. Validar retorno seguro e documentar lições.

Consulte `references/INCIDENT-RESPONSE.md` para o procedimento detalhado e `references/ALWAYS-NEVER.md` para os limites operacionais.
