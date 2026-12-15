# Relatório comparativo de segurança — autenticação SQLite

## Resumo executivo

A revisão estática comparou `app.py` (antes) com `app-corrected.py` (depois). A versão original monta a consulta SQL por interpolação direta de usuário e senha e compara a senha diretamente no banco. A versão corrigida usa parâmetros SQL para o nome de usuário e verifica um hash de senha PBKDF2-HMAC-SHA-256 com salt aleatório e comparação em tempo constante.

As duas correções tratam as falhas identificáveis nesses trechos: injeção SQL e armazenamento/comparação de senha em formato não adequado. A correção foi confirmada no código-fonte, mas não foi executada nem testada contra um banco; portanto, a validação de funcionamento e a compatibilidade do schema continuam pendentes.

## Escopo e limitações

- Arquivos analisados: `app.py` e `app-corrected.py`, neste laboratório.
- Método: revisão estática do código, sem executar a aplicação ou enviar entradas de teste.
- Não foram avaliados o schema e o conteúdo do banco, o cadastro/migração de usuários, a configuração de implantação, a camada web, sessões, logs ou controles externos.
- As conclusões abaixo descrevem o comportamento visível nesses arquivos; não demonstram exposição ou exploração em um ambiente implantado.

## Comparativo

| Tema | Antes — `app.py` | Depois — `app-corrected.py` | Resultado |
|---|---|---|---|
| Consulta SQL | `user` e `password` são interpolados na string SQL (`app.py:7`) e executados diretamente (`app.py:9`). | Usa `WHERE username = ?` com valor separado em tupla (`app-corrected.py:56-59`). | A entrada do usuário deixa de ser interpretada como parte da sintaxe SQL nessa consulta. |
| Verificação da senha | A consulta compara `password` diretamente com a coluna `password` (`app.py:7`); isso é compatível com armazenamento em texto claro ou equivalente, embora o schema não tenha sido inspecionado. | Busca `password_hash` e verifica o valor com PBKDF2-HMAC-SHA-256, salt aleatório de 16 bytes e 600.000 iterações (`app-corrected.py:7-10`, `13-25`, `56-64`). | A senha original não é comparada diretamente nem precisa ser armazenada para essa verificação. |
| Comparação do hash | Não se aplica: comparação realizada pelo SQL contra a senha apresentada. | Usa `hmac.compare_digest` para comparar os digests (`app-corrected.py:43-49`). | Evita comparação simples de digest com saída antecipada dependente do primeiro byte diferente. |
| Fechamento da conexão | Fecha a conexão após a consulta (`app.py:11`). | Fecha em `finally`, inclusive se a consulta falhar (`app-corrected.py:54-62`). | Melhora a liberação da conexão nos caminhos de erro. |
| Resposta de autenticação | Retorna “Access permitted” ou “Access denied” (`app.py:13-16`). | Mantém as mesmas respostas para sucesso e falha (`app-corrected.py:64-66`). | Não revela diretamente se o nome de usuário existe na mensagem retornada. |

## Achados e risco

### 1. Injeção SQL — corrigida no código revisado

**Antes:** a consulta é construída incorporando diretamente dados fornecidos pelo chamador. Isso permite que caracteres especiais alterem a estrutura da consulta, podendo contornar a autenticação ou modificar o significado da consulta, conforme o contexto e o schema.

**Depois:** a consulta usa placeholder e binding de parâmetro para `user`. A senha nem sequer é incorporada à instrução SQL: ela é verificada em Python contra o hash obtido.

**Classificação:** confirmado por inspeção estática no código original; não foi feita exploração dinâmica. Correção presente no código substituto; comportamento ainda não validado em execução.

**Risco contextual:** potencialmente alto se essa função estiver acessível a usuários não confiáveis e conectada a dados reais. O impacto concreto depende da exposição da aplicação e das permissões e conteúdo do banco, que não foram examinados.

**Referência MITRE ATT&CK:** T1190 — *Exploit Public-Facing Application* (Initial Access). Esse mapeamento é pertinente somente se a aplicação estiver acessível publicamente e a falha for explorada para obter acesso inicial. A técnica descreve a exploração de uma fraqueza em um sistema ou aplicação exposta à Internet; não é uma classificação específica de SQL Injection nem comprova que houve exploração neste laboratório. No cenário documentado, a aplicação estar exposta publicamente não foi confirmado. [MITRE ATT&CK — T1190](https://attack.mitre.org/techniques/T1190/).

### 2. Senha comparada diretamente com valor do banco — corrigida no código revisado

**Antes:** a função usa a senha recebida diretamente na condição SQL. O trecho não prova como a coluna está armazenada, mas o padrão requer armazenamento em texto claro ou em forma que possa ser comparada diretamente à senha.

**Depois:** `hash_password` cria um salt aleatório e deriva o hash com PBKDF2; `verify_password` valida o formato, recalcula o digest e usa comparação em tempo constante.

**Classificação:** prática insegura confirmada no fluxo de autenticação original; armazenamento efetivo não confirmado por falta de inspeção do banco. A implementação de hashing existe na versão corrigida, mas sua adoção depende de gravar hashes compatíveis na coluna `password_hash`.

**Risco contextual:** uma exposição do banco antigo poderia expor senhas reutilizáveis e permitir comprometimento de outras contas. Não foi determinado se o banco contém senhas reais.

## Riscos residuais e itens a confirmar

1. **Migração e compatibilidade do banco — pendente.** A versão corrigida espera a coluna `password_hash` e hashes no formato produzido por `hash_password`. Os arquivos analisados não mostram criação dessa coluna, migração de contas existentes nem fluxo de cadastro/alteração de senha. Confirmar esses pontos antes de substituir a versão em uso; não converter senhas antigas sem um fluxo seguro de redefinição ou migração apropriado.
2. **Diferença de tempo por usuário inexistente — risco residual.** Para uma conta encontrada, a função executa PBKDF2; para um nome inexistente, retorna sem esse custo (`app-corrected.py:64`). Em um serviço acessível remotamente, essa diferença pode contribuir para enumeração por temporização. Avaliar o contexto e aplicar controles apropriados, como comportamento temporal mais uniforme, limitação de tentativas e monitoramento.
3. **Abuso de tentativas e consumo de CPU — fora do escopo do trecho.** PBKDF2 é deliberadamente custoso. Não há limitação de tentativas, atraso progressivo ou controles contra automação visíveis nesses arquivos. Aplicar rate limiting e monitoramento na camada que recebe as tentativas, considerando o risco de bloqueio indevido de contas.
4. **Gestão e atualização de parâmetros — decisão operacional necessária.** O formato registra algoritmo e iterações, mas `verify_password` rejeita qualquer valor de iterações diferente da constante atual (`app-corrected.py:7-10`, `34-36`). Se o parâmetro for ajustado no futuro, hashes existentes podem deixar de ser aceitos. Planejar migração/atualização gradual e validação segura dos metadados antes de mudar a política.
5. **Política de senha, MFA e segurança de sessão — não avaliadas.** Os arquivos não demonstram requisitos de senha, autenticação multifator, proteção de sessão, recuperação de conta ou controles de autorização após o login. São controles complementares, não cobertos pela correção SQL/hash.
6. **Tratamento de erros e disponibilidade — não avaliado em contexto.** Erros de conexão/consulta são propagados pela função, embora a conexão seja fechada com `finally`. Confirmar que a camada chamadora não expõe detalhes internos e que falhas são registradas e tratadas de modo seguro.
7. **Caminho do arquivo SQLite — depende da implantação.** `sqlite3.connect("database.db")` usa caminho relativo ao diretório de execução. Confirmar que o processo abre o banco esperado e que arquivo e diretório têm permissões restritas.

## Recomendações de validação

- Confirmar o schema de produção/homologação e a existência da coluna `password_hash`.
- Confirmar que cadastro e redefinição geram hashes pelo mesmo formato e que a transição de contas existentes foi planejada.
- Em ambiente de teste autorizado, executar testes de regressão com autenticação válida e inválida e verificar que entradas com caracteres especiais não alteram a consulta nem autenticam indevidamente. Não usar banco ou contas de produção para esses testes.
- Confirmar que conexões são fechadas em caso de erro e que mensagens externas não expõem exceções ou dados sensíveis.
- Revisar rate limiting, monitoramento, tratamento de tentativas repetidas, MFA e proteção de sessão na aplicação completa.
- Registrar evidência dos testes e reavaliar o risco residual após verificar implantação e controles compensatórios.

## Evidências disponíveis no repositório

As capturas de tela anexadas ao laboratório documentam as etapas apresentadas ao agente e a resposta registrada durante a atividade:

1. **Código vulnerável e solicitação de análise:** [`01-Código vulnerável+prompt.png`](../screenshots/01-C%C3%B3digo%20vulner%C3%A1vel%2Bprompt.png). A imagem mostra o trecho de `app.py` com a consulta SQL construída por interpolação e o prompt enviado ao Hermes para identificar a vulnerabilidade, citar MITRE ATT&CK e produzir a versão corrigida.
2. **Diagnóstico, referência MITRE e registro de testes:** [`02-Diagnóstico+Evidências.png`](../screenshots/02-Diagn%C3%B3stico%2BEvid%C3%AAncias.png). A resposta exibida menciona T1190 de forma condicionada à exposição pública, a criação de `app-corrected.py` e afirma que a compilação e testes locais de hash/verificação de senha, login válido e inválido e rejeição de nome de usuário com aspas foram executados e passaram.
3. **Código corrigido:** [`03-Código corrigido.png`](../screenshots/03-C%C3%B3digo%20corigido.png). A imagem documenta a versão corrigida apresentada no editor.

**Limitação e consistência das evidências:** existe uma divergência entre a segunda captura e o método descrito neste relatório. A captura registra uma afirmação do agente de que testes locais foram executados e passaram; já a seção “Escopo e limitações” deste relatório declara que a revisão foi estática, sem execução da aplicação ou entradas de teste. O ZIP não contém saída de terminal, script de testes ou outro artefato independente que permita reproduzir e confirmar esses testes. Por isso, a captura é preservada como evidência visual do registro produzido pelo agente, mas não é tratada aqui como comprovação independente dos resultados. O status técnico permanece: correção identificada no código-fonte, com validação dinâmica pendente.

## Conclusão

A comparação do código mostra correções adequadas para a construção da consulta SQL e para a verificação de senhas. Status: **corrigido no código-fonte revisado; ainda não verificado em execução ou na integração com o banco**. A implantação só pode ser considerada concluída após confirmar schema/migração e executar testes de regressão autorizados. Permanecem os riscos de temporização, abuso de tentativas e controles de autenticação não demonstrados nesses dois arquivos.
