# Relatório de avaliação de segurança — Flask Misconfiguration

**Data:** 14/12/2026  
**Ativo avaliado:** laboratório local `labs/02-flask-misconfiguration`  
**Tipo de avaliação:** revisão estática do código-fonte  
**Autorização e limites:** avaliação autorizada, restrita ao laboratório. Nenhum dado foi alterado.

## Resumo executivo

A revisão identificou configurações e controles inseguros relacionados a sessões, autenticação, cookies e modo de depuração. O risco geral é **MÉDIO no laboratório isolado**. Caso a aplicação seja iniciada em uma rede acessível ou reutilizada fora do laboratório, o risco potencial é **ALTO**, principalmente pela chave de sessão no código e pelo servidor em modo debug escutando em todas as interfaces.

A análise não confirma que a aplicação esteja rodando ou acessível pela rede. Não foram realizados testes de exploração nem validação dinâmica.

## Escala e confiança

- **Severidade:** impacto técnico potencial do achado.
- **Risco contextual:** considera o contexto informado (laboratório local) e a exposição que foi possível verificar.
- **Confirmado no código:** a condição está diretamente evidenciada no código, sem implicar que tenha sido explorada em execução.
- **Potencial:** o impacto depende de condições ainda não verificadas.

Não foi atribuída pontuação CVSS porque faltam dados sobre exposição efetiva, ambiente de execução e controles de rede.

## Achados

### F-01 — Chave de sessão no código e validação insuficiente da sessão

**Severidade técnica:** Alta  
**Risco contextual:** Médio no laboratório; Alto se reutilizado em ambiente acessível  
**Estado:** Confirmado no código

**Evidências:** `app.py:6`, `app.py:12-13`, `app.py:40-41` e `app.py:54-57`.

A chave usada para assinar sessões e as credenciais de demonstração estão definidas no código-fonte. A rota administrativa permite acesso quando existe um valor `username` na sessão, sem verificar uma função ou privilégio específico. Como as sessões padrão do Flask são assinadas no cliente, alguém com acesso à chave pode, em princípio, fabricar uma sessão aceita pela aplicação e contornar o fluxo normal de login.

**Impacto potencial:** acesso não autorizado à área administrativa. A exposição da chave também pode permitir a manipulação de valores armazenados na sessão.

**Observação:** os valores da chave e das credenciais foram omitidos deste relatório.

### F-02 — Servidor de desenvolvimento em modo debug e vinculado a todas as interfaces

**Severidade técnica:** Alta, caso acessível pela rede  
**Risco contextual:** Médio no laboratório isolado; Alto se acessível por terceiros  
**Estado:** Configuração confirmada; exposição em execução não verificada

**Evidências:** `app.py:73-78`.

A aplicação inicia com `debug=True` e `host="0.0.0.0"`. Isso configura o servidor para escutar em todas as interfaces de rede disponíveis. Se o serviço estiver acessível a terceiros, o debugger de desenvolvimento pode expor capacidades perigosas, incluindo execução de código em determinadas condições.

**Limitação:** não foi confirmado que o servidor esteja ativo, que a porta esteja acessível pela rede ou que o debugger possa ser acionado. Portanto, não se afirma execução remota de código como resultado observado.

### F-03 — Proteções do cookie de sessão desativadas ou não definidas explicitamente

**Severidade técnica:** Média  
**Risco contextual:** Médio, especialmente se houver acesso por HTTP  
**Estado:** Configuração confirmada

**Evidências:** `app.py:8-10`.

`SESSION_COOKIE_SECURE` e `SESSION_COOKIE_HTTPONLY` estão desativados. O atributo `Secure` ajuda a impedir o envio do cookie por conexões HTTP sem TLS; `HttpOnly` impede que scripts no navegador leiam o cookie diretamente. `SESSION_COOKIE_SAMESITE` está como `None`, portanto a política não é definida explicitamente pela aplicação.

**Impacto potencial:** maior exposição do cookie a interceptação em conexões sem TLS ou a roubo por JavaScript caso exista uma vulnerabilidade de script no navegador.

### F-04 — Valor da sessão interpolado em HTML sem escape

**Severidade técnica:** Média  
**Risco contextual:** Médio; o impacto pode aumentar em combinação com F-01  
**Estado:** Ponto de saída inseguro confirmado; caminho de exploração não validado

**Evidências:** `app.py:17-24`.

O valor `username`, obtido da sessão, é inserido diretamente em uma string HTML. O fluxo normal de login limita o nome ao usuário de demonstração, mas uma sessão fabricada — possibilidade associada a F-01 — pode tornar esse valor controlável e levar à execução de script no navegador de quem visitar a página.

**Limitação:** não foi enviado payload nem validado comportamento em navegador.

### F-05 — Rota de logout altera a sessão por uma requisição GET

**Severidade técnica:** Baixa  
**Risco contextual:** Baixo  
**Estado:** Confirmado no código

**Evidências:** `app.py:64-67`.

A rota `/logout` limpa a sessão e pode ser acionada por uma requisição GET. Isso pode permitir que uma página externa tente forçar o logout de um usuário. O impacto observado no código é limitado à interrupção da sessão.

### O-01 — Arquivo local não rastreado com possível conteúdo sensível

**Severidade:** Não determinada  
**Risco:** Potencial, dependente do conteúdo  
**Estado:** Não confirmado

**Evidência:** foi observado um arquivo local não rastreado chamado `cookies.txt` na raiz do repositório. O conteúdo não foi aberto nem analisado por poder conter cookies ou tokens de sessão.

Se o arquivo contiver cookies reais, eles podem permitir o uso indevido de sessões. O conteúdo deve ser tratado como sensível até que seja verificado pelo responsável, sem compartilhá-lo ou adicioná-lo ao controle de versão. Se houver tokens reais expostos, considere revogá-los.

## Recomendações prioritárias

1. Remover segredos e credenciais do código; utilizar configuração segura fora do repositório e trocar quaisquer valores que possam ter sido compartilhados.
2. Garantir que a área administrativa valide autorização explícita no servidor, e não apenas a presença de um nome na sessão.
3. Desativar o modo debug fora de desenvolvimento local e limitar o serviço a interfaces e redes estritamente necessárias.
4. Configurar cookies com `Secure` e `HttpOnly`, além de uma política `SameSite` explícita adequada ao fluxo da aplicação; usar HTTPS quando houver acesso por rede.
5. Renderizar conteúdo dinâmico com escape contextual do mecanismo de templates do Flask/Jinja, em vez de interpolá-lo diretamente em HTML.
6. Usar um método apropriado para logout que não altere estado por GET e avaliar proteção CSRF para operações que alteram estado.
7. Verificar `cookies.txt` localmente sem expor seu conteúdo. Não o incluir no repositório se contiver tokens ou dados de sessão.

## Validação e limitações

- A avaliação foi baseada na leitura de `app.py` e `requirements.txt`.
- Não foram alterados arquivos ou dados do laboratório.
- Não foi iniciado o servidor e não foram executados testes de rede, autenticação ou exploração.
- Uma tentativa de verificação local não foi concluída por erro interno da ferramenta de terminal; por isso, não há resultados dinâmicos reportados.
- A exposição de rede, a versão efetivamente instalada do Flask e a presença de controles externos (por exemplo, firewall) não foram verificadas.
