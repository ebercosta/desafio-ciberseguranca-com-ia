# Relatório técnico de avaliação de segurança — Metasploitable 2

**Data do relatório:** 15/12/2026  
**Ativo:** `192.168.0.7`  
**Ambiente declarado:** laboratório Metasploitable 2 em Ubuntu antigo  
**Base da avaliação:** resultados Nmap fornecidos e análise documental; nenhum teste adicional foi realizado.

## 1. Resumo executivo

O reconhecimento TCP identificou 23 portas abertas entre os 1.000 ports TCP mais comuns examinados. Entre elas estão serviços HTTP nas portas 80 e 8180, além de serviços de FTP, Telnet, RPC, SMB, RSH, bancos de dados, VNC, X11, IRC e AJP. O Nmap identificou a porta 1524 como `Metasploitable root shell`; isso confirma o fingerprint do serviço reportado, mas não valida acesso efetivo ou privilégios.

As respostas HTTP divulgam Apache 2.2.8 e PHP `5.2.4-2ubuntu5.10` na porta 80 e indicam Apache Tomcat 5.5 na porta 8180. As versões reportadas pertencem a linhas antigas e fora de suporte. Foram observados HTTP sem evidência de TLS nas portas examinadas, divulgação de banners e ausência de alguns cabeçalhos de segurança na resposta `HEAD` capturada. O token `DAV/2` não prova que operações WebDAV de escrita estejam habilitadas; os métodos reportados foram `GET`, `HEAD`, `POST` e `OPTIONS`.

A exposição de diversos serviços legados, em especial a identificação de um serviço como shell na porta 1524, representa um risco técnico elevado se o host puder ser alcançado fora de uma rede de laboratório isolada. A exposição real, a possibilidade de acesso, os dados hospedados e a eficácia dos controles de rede não foram avaliados. Não é possível atribuir risco contextual definitivo nem confirmar CVEs específicos apenas com os banners.

A postura observada é inadequada para uso operacional ou exposição a redes não confiáveis. Se o objetivo for manter o Metasploitable 2 como laboratório didático, a condição essencial é mantê-lo isolado e sem encaminhamento de portas para redes externas.

## 2. Objetivo e escopo da avaliação

O objetivo foi caracterizar os serviços reportados pelo Nmap, identificar configurações que merecem revisão, relacionar versões e tecnologias a riscos potenciais e propor medidas de mitigação sem exploração.

Escopo analisado:

- Host `192.168.0.7`.
- Reconhecimento de serviços e versões em ports TCP comuns.
- Enumeração HTTP nas portas 80 e 8180, usando os scripts informados no arquivo de evidência.
- Interpretação dos riscos gerais dos serviços identificados, distinguindo fingerprints observados de condições não verificadas.

Não foram realizados testes de autenticação, revisão de configuração local, validação de CVEs, varredura UDP, varredura de todos os ports, exploração ou verificação de acessibilidade a partir de outras redes.

## 3. Metodologia e ferramentas utilizadas

Foram analisados os seguintes arquivos fornecidos:

- `evidencias/01-reconhecimento.txt`
- `evidencias/02-http-enumeracao.txt`

Ferramenta registrada: **Nmap 7.992**.

O primeiro arquivo registra a execução:

`nmap -sV --top-ports 1000 -oN .evidencias01-reconhecimento.txt 192.168.0.7`

Esse comando solicita detecção de versão (`-sV`) nos 1.000 ports TCP mais comuns. O caminho `-oN .evidencias01-reconhecimento.txt` parece ter um erro de concatenação no registro do comando. O conteúdo do arquivo de evidência foi analisado; a inconsistência deve ser corrigida em futuras coletas para melhorar a rastreabilidade.

O segundo arquivo registra:

`nmap -sV -p 80,8180 --script http-title,http-server-header,http-methods,http-headers -oN 02-http-enumeracao.txt 192.168.0.7`

Essa execução limita a enumeração HTTP às portas 80 e 8180 e coleta títulos, banners, métodos e cabeçalhos. Os scripts auxiliares que registraram erros não foram considerados evidência de vulnerabilidade ou de segurança.

Os resultados foram interpretados como fingerprints do scanner. A confirmação de build, patches retroportados e configuração efetiva exige inventário e revisão do host.

## 4. Caracterização do ambiente

- O alvo respondeu como ativo, com latência reportada de aproximadamente 0,00092 s no reconhecimento e 0,00040 s na enumeração HTTP.
- O campo `Service Info` informa Unix/Linux e os nomes `metasploitable.localdomain` e `irc.Metasploitable.LAN`.
- O contexto informado pelo responsável é Metasploitable 2 em Ubuntu antigo. Os resultados não estabeleceram a versão exata do sistema operacional.
- O reconhecimento foi TCP e limitado aos 1.000 ports mais comuns. A evidência não cobre UDP nem todos os ports TCP.
- Não foram fornecidos inventário de pacotes, configurações do host, topologia, regras de firewall, aplicações implantadas, dados hospedados ou resultados de autenticação.

## 5. Serviços identificados

A tabela reproduz os serviços e versões reportados pelo Nmap. “Reportado” não equivale à confirmação da versão completa do pacote instalado.

| Porta TCP | Serviço reportado | Versão/banner reportado |
|---:|---|---|
| 21 | FTP | vsftpd 2.3.4 |
| 22 | SSH | OpenSSH 4.7p1 Debian 8ubuntu1 (protocol 2.0) |
| 23 | Telnet | Linux telnetd |
| 25 | SMTP | Postfix smtpd |
| 53 | DNS | ISC BIND 9.4.2 |
| 80 | HTTP | Apache httpd 2.2.8 ((Ubuntu) DAV/2) |
| 111 | RPC | rpcbind |
| 139 | SMB/NetBIOS | Samba smbd 3.X–4.X (workgroup: WORKGROUP) |
| 445 | SMB/NetBIOS | Samba smbd 3.X–4.X (workgroup: WORKGROUP) |
| 512 | RSH/exec | netkit-rsh rexecd |
| 513 | Login remoto | login |
| 514 | Serviço TCP | tcpwrapped; versão não identificada |
| 1099 | Java RMI | GNU Classpath grmiregistry |
| 1524 | Shell | bindshell; fingerprint `Metasploitable root shell` |
| 2049 | RPC/NFS | rpcbind |
| 2121 | FTP | ProFTPD 1.3.1 |
| 3306 | Banco de dados | MySQL 5.0.51a-3ubuntu5 |
| 5432 | Banco de dados | PostgreSQL 8.3.0–8.3.7 |
| 5900 | VNC | protocolo 3.3 |
| 6000 | X11 | acesso negado pelo serviço na resposta do scan |
| 6667 | IRC | UnrealIRCd; versão não informada |
| 8009 | AJP | Apache JServ Protocol v1.3 |
| 8180 | HTTP | Apache Tomcat/Coyote JSP engine 1.1; título `Apache Tomcat/5.5` |

### Detalhes HTTP observados

- Porta 80: título `Metasploitable2 - Linux`; `Server: Apache/2.2.8 (Ubuntu) DAV/2`; `X-Powered-By: PHP/5.2.4-2ubuntu5.10`; `Content-Type: text/html`.
- Porta 8180: título `Apache Tomcat/5.5`; `Server: Apache-Coyote/1.1`; `Content-Type: text/html;charset=ISO-8859-1`.
- Métodos reportados nas duas portas: `GET`, `HEAD`, `POST` e `OPTIONS`. A saída não lista `PUT` ou `DELETE`.
- Os cabeçalhos listados são relativos às respostas `HEAD` capturadas. Não aparecem, nessa resposta, `Content-Security-Policy`, `X-Frame-Options` ou `X-Content-Type-Options`.
- A porta 443 não aparece como aberta no resultado do reconhecimento dos 1.000 ports TCP mais comuns. Isso não exclui TLS em outro port, interface ou proxy.

## 6. Achados de segurança

### A-01 — Ampla superfície de serviços legados, incluindo serviço identificado como shell

**Classificação:** serviço/fingerprint observado; acesso e impacto efetivos não validados.  
**Evidência:** 23 ports TCP reportados abertos, incluindo 1524 (`Metasploitable root shell`), 23 (Telnet), 512/513 (RSH/login remoto), 21/2121 (FTP), 8009 (AJP), serviços de banco de dados, SMB, RPC, VNC, X11, RMI e IRC.

**Impacto potencial:** quanto maior o número de serviços alcançáveis, maior a superfície disponível para erros de configuração e falhas nos componentes. Se o fingerprint da porta 1524 corresponder a um shell privilegiado alcançável, o impacto potencial é crítico. O scan não comprovou acesso ao shell, nível de privilégio ou alcance a partir de redes externas.

**Estado:** necessidade de contenção e investigação confirmada; comprometimento não confirmado.

### A-02 — Componentes web antigos e sem suporte

**Classificação:** banners/versões reportados; CVEs específicas não confirmadas.  
**Evidência:** Apache 2.2.8, PHP `5.2.4-2ubuntu5.10` e Tomcat 5.5.

**Impacto potencial:** software fora de suporte deixa de receber correções regulares e pode manter falhas conhecidas ou futuras. O impacto depende da build, de correções retroportadas, dos módulos ativos, da configuração e das aplicações hospedadas.

Candidatos condicionais a verificar:

- **Apache CVE-2007-6750:** a NVD descreve negação de serviço em versões Apache 2.x até 2.2.14, relacionada a requisições parciais e à ausência de `mod_reqtimeout` em versões anteriores a 2.2.15. A versão reportada está na faixa histórica, mas módulo, pacote e configuração não foram confirmados.
- **Apache CVE-2012-3499:** envolve XSS em módulos específicos do Apache, entre eles `mod_status` e `mod_proxy_ftp`. A versão reportada está na faixa histórica, mas a presença dos módulos e das rotas necessárias não foi verificada.
- **Tomcat CVE-2012-0022:** aplicável, segundo a NVD, a versões Tomcat 5.5 anteriores à 5.5.35 sob condições específicas. O título revela apenas “5.5”, sem versão de manutenção completa.
- **PHP:** o banner contém uma revisão de pacote Ubuntu. Como distribuições podem retroportar correções sem alterar a versão upstream, a aplicabilidade de CVEs não pode ser inferida somente de `5.2.4`.

**Estado:** risco de ciclo de vida confirmado pelas linhas reportadas; vulnerabilidades específicas permanecem hipóteses até conferir pacote, advisories, módulos e configuração.

### A-03 — HTTP sem TLS observado nas portas enumeradas

**Classificação:** HTTP observado nas portas 80 e 8180; ausência global de TLS não confirmada.  
**Evidência:** Nmap identificou HTTP nas portas 80 e 8180; nenhuma porta HTTPS foi listada como aberta no conjunto examinado.

**Impacto potencial:** credenciais, cookies de sessão e dados transmitidos em texto claro podem ser interceptados ou alterados por quem consiga observar o caminho de rede. O impacto depende do uso real dessas aplicações e de controles de rede.

### A-04 — Divulgação de produto e versão nos banners

**Classificação:** confirmado nas respostas capturadas.  
**Evidência:** Apache, PHP e DAV divulgados na porta 80; Coyote na porta 8180; título que identifica Tomcat 5.5.

**Impacto potencial:** facilita reconhecimento da pilha e associação com falhas conhecidas. A divulgação isolada não comprova vulnerabilidade e tem impacto geralmente menor que a atualização e a redução de exposição dos serviços.

### A-05 — WebDAV não confirmado

**Classificação:** potencial, não confirmado.  
**Evidência:** `DAV/2` no banner do Apache; métodos reportados `GET`, `HEAD`, `POST` e `OPTIONS`, sem `PUT` ou `DELETE` listados.

**Impacto potencial:** se WebDAV e permissões de escrita estiverem habilitados sem controles adequados, conteúdo poderia ser alterado indevidamente. O banner, por si só, não comprova operações WebDAV de escrita.

### A-06 — Cabeçalhos de segurança não vistos na resposta HTTP capturada

**Classificação:** ausência observada somente na resposta `HEAD` fornecida; estado global não confirmado.  
**Evidência:** a resposta listada não inclui CSP, X-Frame-Options ou X-Content-Type-Options.

**Impacto potencial:** dependendo do conteúdo e do comportamento da aplicação, controles ausentes podem ampliar impactos relacionados a enquadramento da página, interpretação de conteúdo ou XSS. Nenhuma dessas vulnerabilidades foi demonstrada pelos resultados disponíveis.

### A-07 — Serviços de alto impacto fora do escopo detalhado de enumeração

**Classificação:** serviços/fingerprints observados; exposição e configuração não validadas.  
**Evidência:** FTP, Telnet, RSH/login remoto, SMB, RPC/NFS, MySQL, PostgreSQL, RMI, VNC, X11, UnrealIRCd e AJP constam no primeiro resultado.

**Impacto potencial:** acesso remoto, compartilhamento de arquivos, serviços de banco de dados e interfaces gráficas podem expor dados ou ampliar o impacto de uma falha se estiverem acessíveis sem controles suficientes. Não houve enumeração específica desses protocolos; não se conclui que estejam vulneráveis apenas pela presença no scan.

## 7. Matriz de riscos

As categorias abaixo são qualitativas e condicionais. “Risco contextual” permanece incerto porque exposição, dados e controles compensatórios não foram informados. Não foram atribuídas pontuações CVSS.

| ID | Achado | Confiança da evidência | Severidade técnica potencial | Risco contextual | Prioridade sugerida |
|---|---|---|---|---|---|
| A-01 | Superfície ampla e serviço identificado como shell em 1524 | Serviço reportado pelo Nmap; acesso/privilégio não validados | Crítica se confirmado shell privilegiado alcançável; caso contrário, alto risco a investigar | Crítico se acessível de rede não confiável; indeterminado no laboratório isolado | P0: confirmar isolamento e restringir alcance imediatamente |
| A-02 | Apache/PHP/Tomcat antigos | Banners observados; pacote completo e CVEs não confirmados | Alta potencial por ciclo de vida e exposição; CVEs condicionais | Alto se exposto ou com dados; menor se estritamente isolado | P1: planejar substituição/migração |
| A-03 | HTTP sem TLS observado em 80/8180 | HTTP confirmado nessas portas; outros listeners não verificados | Alta se transmite credenciais ou dados sensíveis | Elevado em redes compartilhadas/não confiáveis; desconhecido sem contexto | P1: mapear fluxo e implantar TLS suportado |
| A-07 | Outros serviços legados expostos | Ports e fingerprints reportados; configuração não verificada | Alta potencial, variável por serviço e configuração | Alto se acessíveis sem segmentação; indeterminado no laboratório | P0/P1: inventariar necessidade e restringir serviços |
| A-05 | WebDAV indicado por DAV/2 | Potencial; escrita não demonstrada | Média se escrita estiver ativa e mal controlada | Indeterminado | P2: revisar módulo, configuração e permissões |
| A-06 | Cabeçalhos não observados na resposta HEAD | Confirmado apenas para a resposta registrada | Baixa a média, conforme aplicação e controles ausentes | Indeterminado | P2: verificar rotas e aplicar controles compatíveis |
| A-04 | Divulgação de banners | Confirmado nas respostas registradas | Baixa isoladamente | Baixo isoladamente; auxilia reconhecimento | P3: reduzir divulgação após atualizar |

## 8. Recomendações de mitigação

1. **Conter o laboratório:** confirmar isolamento na rede virtual, remover encaminhamento de portas e restringir acesso aos segmentos e máquinas autorizados. Se houver uso operacional, não reutilizar essa VM; construir uma substituta suportada.
2. **Substituir os componentes fora de suporte:** priorizar uma VM nova com sistema operacional suportado e versões mantidas de servidor web, runtime e aplicações. Testar compatibilidade em homologação antes da migração.
3. **Reduzir a superfície:** identificar a função de cada serviço e desabilitar/remover os que não forem necessários na cópia endurecida. A porta 1524 e os serviços de acesso remoto merecem prioridade especial. Restringir bancos, RPC, SMB, RMI, VNC, X11 e AJP às origens estritamente necessárias.
4. **Proteger o transporte:** implantar TLS em um ponto suportado da arquitetura, revisar certificados, redirecionamento e cookies. Não confiar em banners ou no estado da porta 443 como substitutos da revisão de listeners, proxies e fluxos reais.
5. **Revisar WebDAV:** confirmar se o módulo está ativo e se há necessidade operacional. Desabilitar se não for necessário; se for, restringir diretórios, métodos, autenticação e permissões.
6. **Endurecer respostas web:** revisar os cabeçalhos por rota e virtual host. Introduzir CSP de forma gradual e testar compatibilidade. Considerar `X-Content-Type-Options`, proteção contra enquadramento e política de referência conforme a aplicação. HSTS somente depois de HTTPS validado.
7. **Reduzir banners:** configurar divulgação mínima compatível com o suporte e a operação. Isso é defesa complementar, não substitui atualização ou restrição de acesso.
8. **Validar CVEs com contexto:** conferir versão completa do pacote, advisories da distribuição, módulos, configuração e exposição. Não classificar os CVEs candidatos como confirmados apenas por correspondência de banner.

## 9. Plano de ação priorizado

### P0 — Imediato: limitar exposição

- Confirmar que a VM está em rede isolada e sem NAT/port forwarding para redes externas.
- Restringir acesso à VM no hypervisor e nos controles de rede ao menor conjunto necessário.
- Investigar a porta 1524 e confirmar a função do serviço por revisão de configuração e inventário local, sem exploração.
- Revisar a necessidade e o alcance dos serviços de Telnet, RSH/login remoto, FTP e AJP.

**Critério de conclusão:** somente as origens autorizadas alcançam o laboratório; os serviços desnecessários não estão expostos; o estado da porta 1524 está documentado.

### P1 — Curto prazo: decidir entre laboratório isolado e substituição

- Se o uso for didático: preservar snapshot da imagem original, documentar seu caráter intencionalmente vulnerável e mantê-la isolada.
- Se houver uso operacional: construir uma VM nova e suportada; não planejar a atualização direta da instalação antiga sem análise de compatibilidade e suporte da distribuição.
- Inventariar aplicações, dados, integrações, pacotes e versões completas. Planejar a migração e o rollback.
- Mapear tráfego HTTP e implantar TLS suportado onde haja credenciais, sessões ou dados sensíveis.

**Critério de conclusão:** arquitetura-alvo aprovada, dependências e dados identificados, testes de migração aprovados e exposição de rede documentada.

### P2 — Antes de colocar a substituta em serviço

- Revisar módulos e virtual hosts do Apache, configurações PHP, aplicações implantadas e conectores/controles do Tomcat.
- Confirmar se WebDAV é necessário; aplicar menor privilégio e regras adequadas se for mantido.
- Revisar os demais serviços e manter apenas os necessários, com restrição de origem.
- Testar cabeçalhos e transporte em rotas representativas; aplicar políticas compatíveis com as aplicações.

**Critério de conclusão:** serviços e métodos necessários documentados; funcionalidades não necessárias removidas; respostas e configuração verificadas em homologação.

### P3 — Validação e acompanhamento

- Fazer novo inventário de serviços e versões dentro do escopo aprovado, comparando com a baseline.
- Confirmar que os serviços removidos não aparecem como listeners e que os serviços necessários só estão disponíveis às origens previstas.
- Executar testes funcionais de regressão e validar TLS, cookies, cabeçalhos e autenticação com dados de teste.
- Registrar exceções, risco residual, responsável e data de revisão.

**Critério de conclusão:** evidências pós-mitigação anexadas; cada achado classificado como corrigido e validado, mitigado, parcialmente corrigido ou não verificável.

Nenhuma mudança foi executada como parte desta avaliação ou deste plano.

## 10. Limitações da avaliação

- A avaliação depende exclusivamente de dois resultados Nmap fornecidos; não houve coleta independente ou acesso autenticado ao host.
- O reconhecimento é TCP e cobre somente os 1.000 ports mais comuns, não todos os ports nem UDP.
- A enumeração HTTP cobre somente 80 e 8180 e os scripts informados; não houve inventário de rotas, autenticação, cookies, aplicações ou respostas de todos os virtual hosts.
- O resultado de método e cabeçalhos representa as respostas capturadas, não necessariamente todas as rotas.
- Erros de scripts auxiliares Nmap foram tratados como verificações indisponíveis, não como achados.
- Banners não confirmam build, correções retroportadas ou configuração efetiva.
- Não foi obtida a versão exata do Ubuntu, configurações locais, módulos carregados, topologia, dados hospedados, criticidade do ativo ou controles de rede.
- Não foi validado acesso à porta 1524, nível de privilégio, exploração de CVEs ou impacto em dados e disponibilidade.
- A linha de comando registrada no primeiro arquivo contém um caminho de saída aparentemente malformado; a evidência foi lida, mas a origem precisa ser corrigida em coletas futuras.

## 11. Conclusão

O Nmap identificou uma superfície de rede extensa e componentes legados, incluindo dois serviços HTTP com versões antigas, diversos serviços remotos e uma porta reportada como shell do Metasploitable. Esses resultados justificam contenção imediata caso o host não esteja comprovadamente isolado e um plano de substituição dos componentes sem suporte para qualquer uso operacional.

A evidência confirma serviços e banners, mas não comprova acesso privilegiado, exposição fora do laboratório, presença de CVEs específicos ou falhas de configuração em todas as rotas. WebDAV, ausência global de cabeçalhos e inexistência de TLS em toda a máquina permanecem pontos a validar.

**Avaliação geral da postura:** fraca e de alto risco potencial para qualquer ambiente compartilhado, exposto ou com dados reais. Para um laboratório intencionalmente vulnerável, a postura só é aceitável se houver isolamento efetivo, controle de acesso à rede, ausência de dados sensíveis e separação de ambientes de produção. O isolamento não foi verificado nesta avaliação.

## Referências

Fontes consultadas em 15/12/2026:

- Evidências Nmap: `evidencias/01-reconhecimento.txt` e `evidencias/02-http-enumeracao.txt`.
- Apache HTTP Server, “Apache HTTP Server 2.2 vulnerabilities”: https://httpd.apache.org/security/vulnerabilities_22
- Apache Tomcat, “End of life for Apache Tomcat 5.5.x”: https://tomcat.apache.org/tomcat-55-eol.html
- Apache Tomcat, “Apache Tomcat 5 vulnerabilities”: https://tomcat.apache.org/security-5
- PHP, “Unsupported Branches”: https://www.php.net/eol.php
- NVD, CVE-2007-6750: https://nvd.nist.gov/vuln/detail/CVE-2007-6750
- NVD, CVE-2012-3499: https://nvd.nist.gov/vuln/detail/CVE-2012-3499
- NVD, CVE-2012-0022: https://nvd.nist.gov/vuln/detail/CVE-2012-0022
- Ubuntu Launchpad, pacote `php5 5.2.4-2ubuntu5.10`: https://launchpad.net/ubuntu/+source/php5/5.2.4-2ubuntu5.10
