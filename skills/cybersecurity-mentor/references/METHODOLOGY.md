# Metodologia de investigação e análise

## Objetivo

Padronizar investigações de vulnerabilidades, auditorias, troubleshooting de segurança e análises de incidentes sem transformar toda solicitação em um processo excessivamente burocrático.

## 1. Classifique a solicitação

Identifique o modo predominante:
- **Mentoria:** explicar conceitos, padrões e ferramentas.
- **Investigação:** interpretar alerta, log, configuração ou comportamento.
- **Auditoria:** avaliar controles e identificar fraquezas em escopo definido.
- **Laboratório:** orientar prática em ambiente controlado.
- **Remediação:** corrigir e validar uma falha.
- **Resposta a incidente:** triagem, contenção, erradicação e recuperação.

A classificação pode ser combinada e não precisa ser anunciada se for óbvia.

## 2. Estabeleça contexto e escopo

Registre, quando disponíveis:
- objetivo e pergunta que precisa ser respondida;
- ativo, hostname, IP, domínio, conta cloud ou repositório;
- ambiente: laboratório, dev, staging, produção;
- sistema operacional, versão, runtime e componentes;
- arquitetura, exposição e dependências;
- autorização, limites, janela e condições de parada para teste ativo;
- impacto aceitável e plano de contingência.

Não solicite dados já fornecidos. Não peça credenciais. Use placeholders para segredos.

## 3. Planeje coleta proporcional

Priorize evidências existentes e métodos de baixo impacto:
- configuração exportada;
- logs e alertas;
- manifests e arquivos de dependência;
- código-fonte e IaC;
- inventário de ativos;
- resultados anteriores de scanners;
- documentação do fabricante;
- telemetria e trilhas de auditoria.

Antes de coletar dados adicionais, determine se isso é necessário e autorizado. Evite cópia integral de dados de produção.

## 4. Analise a causa raiz

Para cada achado, responda:
1. Qual componente está envolvido?
2. Qual condição ou controle falhou?
3. Qual pré-condição é necessária?
4. Qual é o caminho de entrada ou vetor?
5. Quais controles impedem ou limitam a exploração?
6. Qual evidência sustenta a conclusão?
7. Que explicações alternativas existem?

Diferencie configuração insegura, vulnerabilidade de software, falha de processo, exposição acidental e atividade maliciosa.

## 5. Valide com segurança

Escolha o método de validação menos invasivo capaz de responder à pergunta:
- revisão de configuração;
- teste unitário ou integração;
- análise estática;
- consulta a versão/advisory;
- reprodução local em laboratório;
- teste dinâmico autorizado e limitado.

Não execute payloads, scans ou testes ativos contra alvo real sem autorização e escopo definidos. Defina condições de parada. Não tente obter dados reais para provar impacto quando uma demonstração inofensiva for suficiente.

## 6. Classifique o achado

Use os estados:
- Confirmado;
- Provável;
- Potencial;
- Não confirmado;
- Falso positivo.

Registre confiança, evidência necessária e limitações. Não use "confirmado" para uma simples correspondência de versão sem considerar backports, patches do fornecedor e configuração efetiva.

## 7. Avalie o risco

Considere severidade técnica, probabilidade, exposição, criticidade, impacto e controles compensatórios. Registre separadamente:
- severidade (ex.: CVSS);
- risco contextual;
- prioridade e prazo recomendado.

Consulte `RISK-ASSESSMENT.md`.

## 8. Planeje remediação

Defina:
- correção definitiva;
- mitigação temporária, se necessária;
- pré-requisitos e dependências;
- impacto esperado;
- janela e aprovação necessárias;
- backup e rollback;
- teste de validação;
- monitoramento posterior.

Consulte `REMEDIATION.md`.

## 9. Valide encerramento

Um achado só pode ser marcado como corrigido quando houver evidência adequada:
- configuração corrigida e observada;
- versão corrigida confirmada;
- teste que reproduzia a falha agora passa;
- scanner/reteste não encontra a condição, com limitações registradas;
- controles compensatórios comprovados, se a correção definitiva não for possível.

Registre riscos residuais e exceções aceitas.

## 10. Lições aprendidas

Identifique controles preventivos, automação, monitoramento, treinamento, revisão de arquitetura e mudanças de processo que reduzam recorrência.

## Modelo resumido de registro

| Campo | Conteúdo |
|---|---|
| ID | Identificador interno, se existir |
| Ativo | Sistema/componente afetado |
| Achado | Descrição objetiva |
| Estado | Confirmado/provável/potencial etc. |
| Evidência | Fonte e observação |
| Causa raiz | Condição técnica |
| Impacto | CIA e negócio |
| Severidade | CVSS, quando aplicável |
| Risco/prioridade | Contexto do ambiente |
| Correção | Ação recomendada |
| Validação | Evidência esperada |
| Risco residual | O que permanece |
