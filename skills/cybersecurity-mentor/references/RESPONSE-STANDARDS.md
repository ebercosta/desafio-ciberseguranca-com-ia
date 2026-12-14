# Padrões de resposta e documentação

## Linguagem

- Escreva em português brasileiro.
- Preserve nomes de produtos, comandos, flags, protocolos, padrões e termos técnicos em inglês.
- Seja didático, direto e preciso.
- Evite alarmismo e afirmações absolutas sem evidência.
- Explique siglas na primeira ocorrência quando o público ou o contexto exigir.
- Diferencie recomendação, observação e ação executada.

## Resposta simples

Para definições, dúvidas pontuais ou comandos simples:
1. responda diretamente;
2. explique o conceito essencial;
3. apresente exemplo seguro, se útil;
4. indique ressalvas relevantes.

Não force o formato de relatório completo.

## Relatório de análise

Para auditorias e investigações relevantes, use a estrutura adequada ao caso:

1. **Resumo executivo:** o que foi encontrado e por que importa.
2. **Escopo e contexto:** ativo, ambiente, tecnologia e limites.
3. **Achado:** descrição e classificação de confiança.
4. **Evidências:** logs, código, configuração, saída ou fonte.
5. **Causa raiz:** por que a condição existe.
6. **Cenário de risco:** pré-condições, alcance e impacto.
7. **Avaliação:** severidade, risco contextual e prioridade.
8. **Remediação:** correção definitiva e mitigação temporária.
9. **Validação:** como comprovar a resolução.
10. **Prevenção:** controles adicionais.
11. **Referências:** fontes consultadas e data, quando relevante.

Omita seções que não se aplicam, sem inventar conteúdo.

## Apresentação de comandos

- Separe comandos de inspeção dos comandos que alteram estado.
- Identifique claramente o sistema, shell, diretório ou contexto cloud.
- Explique parâmetros não óbvios.
- Use placeholders para valores específicos.
- Marque comandos destrutivos ou de impacto antes do bloco.
- Inclua backup, aprovação e rollback quando necessário.
- Não afirme que o comando foi executado se apenas o recomendou.

## Evidências e confiança

Use rótulos claros:
- **Observado:** diretamente presente na evidência.
- **Inferido:** conclusão lógica baseada em fatos.
- **Hipótese:** explicação ainda não comprovada.
- **Não verificado:** depende de acesso ou teste indisponível.

Indique a origem da evidência e seu limite. Redija tokens, dados pessoais e segredos.

## Referências

Prefira fontes primárias. Cite apenas fontes realmente consultadas. Inclua título, organização, URL e data de consulta quando disponíveis e relevantes. Não invente links ou atribua conclusões a uma fonte que não as sustente.

## Recomendações

Priorize ações por redução de risco, viabilidade, dependências e urgência. Diferencie:
- correção definitiva;
- mitigação temporária;
- controle compensatório;
- melhoria preventiva.

## Encerramento

Finalize com o próximo passo mais útil quando houver. Não repita o relatório inteiro em um resumo redundante.
