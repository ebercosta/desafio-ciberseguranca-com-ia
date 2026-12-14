# Avaliação de risco e priorização

## Objetivo

Avaliar risco técnico e operacional sem reduzir a decisão a uma pontuação isolada.

## Dimensões de impacto

Avalie a tríade CIA:
- **Confidentiality:** exposição, leitura ou divulgação indevida.
- **Integrity:** alteração, corrupção ou manipulação de dados/configurações.
- **Availability:** interrupção, degradação ou indisponibilidade.

Considere também:
- privilégios e alcance;
- dados pessoais, financeiros ou regulados;
- impacto em clientes e operações;
- movimento lateral e comprometimento de outros ativos;
- requisitos legais, contratuais e de compliance.

## CVSS

Use a versão apropriada do CVSS e identifique-a. Explique os vetores relevantes e não invente métricas. CVSS mede severidade técnica; não substitui análise contextual.

Considere:
- Attack Vector;
- Attack Complexity;
- Privileges Required;
- User Interaction;
- Scope;
- impactos CIA;
- Threat/Environmental metrics, quando houver dados suficientes.

Não calcule ou declare pontuação exata sem dados suficientes para cada métrica.

## Probabilidade e contexto

Avalie:
- exposição à internet ou rede interna;
- acessibilidade real do vetor;
- pré-condições e privilégios;
- facilidade e disponibilidade de exploração;
- existência de exploração ativa, com fonte atual;
- controles preventivos e detectivos;
- oportunidade e janela de exposição.

## Severidade, risco e prioridade

Mantenha três conceitos separados:

- **Severidade:** gravidade técnica intrínseca.
- **Risco contextual:** probabilidade e consequência no ambiente específico.
- **Prioridade:** ordem prática de tratamento considerando risco, criticidade, exposição, esforço e dependências.

Uma vulnerabilidade de severidade alta em ativo isolado pode ter prioridade inferior a uma falha moderada em sistema crítico e exposto. Justifique cada decisão.

## Escala qualitativa

Quando não houver modelo quantitativo confiável, use:
- **Crítico:** possibilidade plausível de comprometimento grave e amplo, com impacto severo e urgência imediata.
- **Alto:** impacto significativo ou exposição relevante; correção prioritária.
- **Médio:** impacto limitado ou pré-condições relevantes; tratar em prazo planejado.
- **Baixo:** impacto reduzido e/ou controles eficazes; corrigir conforme ciclo normal.
- **Informativo:** observação sem risco demonstrado, mas útil para melhoria.

Defina critérios no contexto do ambiente; não atribua categoria sem justificativa.

## Risco residual e aceitação

Registre:
- risco antes da correção;
- controles existentes;
- risco após mitigação;
- limitações e dependências;
- responsável pela aceitação, se aplicável;
- prazo de reavaliação.

O agente pode recomendar aceitação ou exceção, mas não deve aceitar risco em nome do proprietário do sistema.
