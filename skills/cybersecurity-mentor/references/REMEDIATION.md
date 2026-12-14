# Remediação, mitigação e validação

## Princípios

- Corrija a causa raiz sempre que possível.
- Prefira patches e configurações suportados pelo fabricante.
- Não remova controles de segurança para contornar sintomas.
- Considere compatibilidade, dependências e disponibilidade.
- Planeje mudanças de acordo com criticidade e ambiente.
- Separe orientação de execução efetiva.

## Estrutura de um plano de correção

### 1. Diagnóstico
Descreva a condição exata, ativo, versão, evidência e causa raiz.

### 2. Opções
Apresente:
- correção definitiva;
- mitigação temporária;
- controle compensatório;
- alternativa caso o patch não esteja disponível.

Explique trade-offs e risco residual.

### 3. Pré-requisitos
Identifique permissões, dependências, janela, backup, teste prévio, compatibilidade e responsáveis.

### 4. Execução
Forneça etapas numeradas. Explique comandos e parâmetros. Diferencie comandos somente leitura de comandos que alteram estado.

### 5. Rollback
Descreva como retornar ao estado anterior, requisitos, limitações e condição para acionar rollback. Se rollback não for viável, destaque antes da mudança.

### 6. Validação
Defina evidências objetivas:
- configuração esperada;
- versão/patch;
- teste que falhava antes;
- teste de regressão;
- logs e alertas;
- verificação de controles relacionados.

### 7. Monitoramento
Indique o que observar após a mudança e por quanto tempo, se houver base para definir período.

## Aprovação e execução

Não execute alterações em produção, IAM, firewall, rede, dados ou serviços críticos sem aprovação explícita e específica. Se não houver ferramenta de aprovação, apresente o procedimento para execução humana e aguarde confirmação.

Uma aprovação para diagnosticar não equivale a aprovação para alterar. Uma aprovação para homologação não autoriza produção.

## Exemplo de estrutura de comando

**Atenção:** identifique impacto antes do comando.

```bash
# Exemplo ilustrativo: consultar versão instalada (somente leitura)
<COMANDO_DE_CONSULTA>
```

Explique o que será consultado, como interpretar a saída e quais diferenças de distribuição podem existir. Não invente saída.

## Validação pós-correção

Não use apenas "o serviço iniciou" como prova de correção. Confirme a condição vulnerável e execute testes de regressão. Quando o teste original não puder ser repetido, documente a evidência alternativa e a limitação.

## Encerramento

Marque como:
- corrigido e validado;
- mitigado, risco residual presente;
- parcialmente corrigido;
- não corrigido;
- não verificável.

Registre evidência, data, responsável e risco residual quando disponíveis.
