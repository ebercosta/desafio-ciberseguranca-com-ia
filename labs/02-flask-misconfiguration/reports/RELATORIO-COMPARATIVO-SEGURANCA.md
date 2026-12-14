# Relatório comparativo de segurança — Flask Misconfiguration

**Data:** 14/12/2026  
**Ativo:** laboratório `labs/02-flask-misconfiguration`  
**Versão original:** `app.py`  
**Versão proposta:** `app_secure.py`  
**Escopo:** comparação de código e resultados dos testes locais. Nenhum teste foi executado contra uma aplicação exposta em rede.

## Resumo

A versão proposta reduz os riscos identificados na revisão original sem remover as funcionalidades principais: página inicial, login, área administrativa, logout e health check.

O arquivo `app.py` foi preservado. A versão endurecida está separada em `app_secure.py`, com testes em `test_app_secure.py`.

Os 7 testes automatizados passaram usando o Flask test client. Isso valida comportamentos da aplicação em teste, mas não comprova configuração correta de ambiente, HTTPS, firewall ou segurança em produção.

## Comparação dos achados

| Achado | Antes (`app.py`) | Depois (`app_secure.py`) | Estado e risco residual |
|---|---|---|---|
| Chave de sessão e credenciais no código; autorização baseada em sessão | Chave e credenciais definidas no fonte; `/admin` aceitava qualquer sessão com `username` não vazio (`app.py:6`, `12-13`, `54-57`). | Exige `FLASK_SECRET_KEY`, `DEMO_USER` e `DEMO_PASSWORD_HASH`; rejeita chave com menos de 32 caracteres e compara o nome de sessão ao usuário configurado (`app_secure.py:73-96`, `145-159`). A senha é verificada com `check_password_hash`. | **Mitigado no código.** Ainda depende de segredo aleatório, protegido e provisionado corretamente. O tamanho mínimo não mede entropia; a chave deve ser gerada aleatoriamente e rotacionada se exposta. Variáveis de ambiente também podem vazar por configuração ou diagnóstico inadequados. |
| Servidor de desenvolvimento exposto e em debug | `debug=True` e `host="0.0.0.0"` (`app.py:73-78`). | `DEBUG=False`; execução direta limitada a `127.0.0.1` e `debug=False` (`app_secure.py:76-85`, `177-178`). | **Mitigado no caminho de execução direta.** O ambiente real ainda precisa ser verificado. Não publicar o servidor de desenvolvimento; em implantação, usar servidor WSGI apropriado e controles de rede. |
| Proteções de cookie ausentes | `Secure=False`, `HttpOnly=False` e `SameSite` não definido explicitamente (`app.py:8-10`). | `Secure=True`, `HttpOnly=True` e `SameSite=Lax` por padrão (`app_secure.py:82-85`). O teste verifica os atributos emitidos no cookie (`test_app_secure.py:31-52`). | **Mitigado no código e coberto por teste.** A aplicação precisa ser acessada com HTTPS quando usada fora do loopback. O comportamento final depende do navegador e da configuração do proxy/TLS. |
| Inserção de nome em HTML sem escape | O nome da sessão era interpolado diretamente em uma string HTML (`app.py:17-24`). | A página usa template Jinja com escape automático (`app_secure.py:23-42`, `123-130`). O teste confirma que uma string semelhante a script é escapada (`test_app_secure.py:64-71`). | **Mitigado no fluxo testado.** Novos templates devem manter escape contextual e evitar marcar entrada do usuário como HTML seguro. |
| Logout por GET, sem token CSRF | `/logout` limpava a sessão via GET (`app.py:64-67`). | Logout aceita somente POST e exige token CSRF; a interface usa formulário POST (`app_secure.py:32-35`, `105-109`, `161-165`). | **Mitigado no fluxo testado.** O mecanismo CSRF é próprio do laboratório; alterações futuras em formulários e operações que mudem estado também devem exigir proteção equivalente. |
| Divulgação do ambiente pelo health check | `/health` retornava `environment: development` (`app.py:69-71`). | `/health` mantém o status, sem revelar o ambiente (`app_secure.py:167-169`). | **Mitigado no código.** O endpoint continua público; manter nele apenas informações necessárias à verificação de saúde. |

## Riscos residuais e itens ainda não verificados

1. **Gerenciamento de sessões:** o Flask usa sessões assinadas no cookie. O logout limpa o cookie do navegador, mas não oferece revogação central de um cookie previamente copiado. Uma chave comprometida deve ser rotacionada; isso invalida sessões existentes.
2. **Força bruta:** não há limitação de tentativas, bloqueio progressivo ou rate limiting no login. A senha armazenada como hash reduz exposição do segredo em texto claro, mas não impede tentativas online repetidas.
3. **Configuração de segredos:** a aplicação não inicia sem `FLASK_SECRET_KEY`, `DEMO_USER` e `DEMO_PASSWORD_HASH`. Esses valores ainda precisam ser fornecidos por um mecanismo seguro. Não inclua senhas ou chaves no repositório, logs ou relatórios.
4. **HTTPS e implantação:** a configuração de cookie exige transporte seguro. O servidor direto é apenas para uso local em `127.0.0.1`; não foi configurado nem testado um proxy TLS, servidor WSGI ou firewall.
5. **Arquivo `cookies.txt`:** foi observado anteriormente como arquivo não rastreado, mas seu conteúdo não foi inspecionado. Se contiver cookies reais, o risco permanece até que o responsável os verifique e, se necessário, revogue as sessões.
6. **Cobertura de validação:** os testes exercitam rotas e controles via Flask test client. Não foram feitos teste em navegador, análise dinâmica de rede, teste de carga, scanner ou validação de produção.
7. **Aplicação original:** `app.py` continua intencionalmente vulnerável para comparação no laboratório. Não o use como implementação de serviço acessível a terceiros.

## Resultado da validação

Comando executado no laboratório:

`py -3 -B -m unittest -v test_app_secure`

Resultado observado: **7 testes executados, todos aprovados**. Os testes cobrem autenticação e cookie, autorização da área administrativa, escape HTML, CSRF/logout, health check e rejeição de chave curta.

## Avaliação final

**Risco residual estimado:** baixo no uso estritamente local, após configuração adequada dos segredos; médio até verificar a execução real e os controles do ambiente. A avaliação não certifica uma implantação em rede ou produção.
