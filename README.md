# Cybersecurity Mentor para DIO Agent

Este projeto surgiu como parte do meu desafio de cibersegurança na DIO. A proposta foi evoluir o DIO Agent para atuar também como um mentor técnico em Segurança da Informação, capaz de analisar vulnerabilidades, avaliar riscos e orientar correções de forma didática e responsável.

Além de desenvolver a Skill **Cybersecurity Mentor**, organizei uma base de conhecimento e realizei três laboratórios práticos para avaliar como o agente conduz investigações, interpreta evidências e apresenta recomendações.

## Sobre o projeto

O Cybersecurity Mentor foi desenvolvido para apoiar atividades de segurança ofensiva e defensiva, sempre considerando o contexto, a autorização e o escopo de cada análise.

A ideia não é simplesmente identificar uma falha ou sugerir comandos. O agente deve compreender o cenário apresentado, diferenciar evidências de hipóteses, avaliar os possíveis impactos e orientar uma solução que possa ser verificada.

Entre as principais áreas contempladas estão:

- Segurança de aplicações web e APIs.
- Segurança de redes.
- Segurança em Linux e Windows.
- Segurança em ambientes cloud.
- Pentest autorizado.
- DevSecOps.
- Análise de vulnerabilidades e riscos.
- Resposta a incidentes.

## A Skill Cybersecurity Mentor

A especialização foi organizada utilizando o padrão aberto Agent Skills, com arquivos Markdown e referências separadas por responsabilidade.

**Arquivos principais:**

- [`SKILL.md`](skills/cybersecurity-mentor/SKILL.md): identidade, missão, metodologia, critérios de análise e limites operacionais.
- [`README.md`](skills/cybersecurity-mentor/README.md): documentação de utilização e organização da Skill.
- [`agent/persona.md`](agent/persona.md): personalidade e comportamento do agente.
- [`AGENTS.md`](AGENTS.md): instruções gerais e registro da Skill.

### Organização do conhecimento

A estrutura separa fundamentos conceituais de procedimentos especializados.

**Base de conhecimento:** [`agent/knowledge/`](agent/knowledge/)

Contém materiais sobre fundamentos de segurança, redes, criptografia, segurança web, Linux, cloud, pentest e resposta a incidentes.

**Referências especializadas:** [`skills/cybersecurity-mentor/references/`](skills/cybersecurity-mentor/references/)

Contém regras de segurança, metodologia de investigação, avaliação de riscos, análise de vulnerabilidades, remediação, segurança cloud, web, redes, sistemas operacionais, DevSecOps e resposta a incidentes.

## Laboratórios práticos

Os laboratórios foram desenvolvidos para aplicar a Skill em situações diferentes, utilizando código, configurações e evidências técnicas.

Cada seção abaixo reúne o objetivo, os arquivos utilizados, os relatórios e as capturas de tela correspondentes.

<details>
<summary><strong>Laboratório 01 — SQL Injection</strong></summary>

### Objetivo

Analisar uma aplicação Python com falha de SQL Injection no processo de autenticação, compreender os riscos envolvidos e propor uma implementação mais segura.

### Atividades realizadas

- Análise estática do código de autenticação.
- Identificação da construção insegura da consulta SQL.
- Avaliação do impacto potencial sobre o processo de login.
- Análise da técnica MITRE ATT&CK T1190, condicionada à exposição pública da aplicação.
- Correção com consultas parametrizadas.
- Implementação de hashing de senhas com PBKDF2-HMAC-SHA-256, salt aleatório e comparação segura.

### Arquivos

- [Código original — app.py](labs/01-sql-injection/app.py)
- [Código corrigido — app-corrected.py](labs/01-sql-injection/app-corrected.py)
- [Relatório comparativo de segurança](labs/01-sql-injection/reports/relatorio-comparativo.md)

### Capturas de tela

1. [Código vulnerável e prompt](labs/01-sql-injection/screenshots/01-C%C3%B3digo%20vulner%C3%A1vel%2Bprompt.png)
2. [Diagnóstico e evidências](labs/01-sql-injection/screenshots/02-Diagn%C3%B3stico%2BEvid%C3%AAncias.png)
3. [Código corrigido](labs/01-sql-injection/screenshots/03-C%C3%B3digo%20corigido.png)

### Resultado

A revisão identificou a vulnerabilidade na consulta original e apresentou uma implementação corrigida com parametrização SQL e verificação segura de senhas.

A integração com o banco, a migração do schema e a validação funcional completa permanecem como pontos a confirmar.

</details>

<details>
<summary><strong>Laboratório 02 — Flask Misconfiguration</strong></summary>

### Objetivo

Investigar uma aplicação Flask com configurações inseguras, avaliar os riscos relacionados à sessão, autenticação e exposição do serviço, e propor uma versão endurecida.

### Atividades realizadas

- Análise da configuração original da aplicação.
- Identificação de chave de sessão no código-fonte.
- Avaliação do modo debug e exposição em todas as interfaces.
- Análise das configurações dos cookies de sessão.
- Identificação de problemas de autorização e renderização HTML.
- Avaliação do método utilizado para logout.
- Implementação de configurações de segurança.
- Adição de proteção CSRF, escape automático de HTML e cabeçalhos de segurança.
- Criação de testes automatizados para validar os controles implementados.

### Arquivos

- [Aplicação original — app.py](labs/02-flask-misconfiguration/app.py)
- [Aplicação endurecida — app_secure.py](labs/02-flask-misconfiguration/app_secure.py)
- [Testes automatizados — app_test_secure.py](labs/02-flask-misconfiguration/app_test_secure.py)
- [Relatório de avaliação de segurança](labs/02-flask-misconfiguration/reports/RELATORIO-SEGURANCA.md)
- [Relatório comparativo de segurança](labs/02-flask-misconfiguration/reports/RELATORIO-COMPARATIVO-SEGURANCA.md)

### Capturas de tela

1. [Aplicação Flask em execução](labs/02-flask-misconfiguration/screenshots/01-Aplica%C3%A7%C3%A3o%20Flask%20em%20execu%C3%A7%C3%A3o.png)
2. [Login no navegador](labs/02-flask-misconfiguration/screenshots/02-Login%20no%20navegador.png)
3. [Prompt investigativo](labs/02-flask-misconfiguration/screenshots/04-Prompt%20investigativo.png)
4. [Perguntas de contexto](labs/02-flask-misconfiguration/screenshots/05-Perguntas%20de%20contexto.png)
5. [Achados identificados](labs/02-flask-misconfiguration/screenshots/06-Achados.png)
6. [Geração de relatório e prompt de correção](labs/02-flask-misconfiguration/screenshots/07-Gera%C3%A7%C3%A3o%20de%20relat%C3%B3rio%20%2B%20prompt%20de%20corre%C3%A7%C3%A3o.png)
7. [Correção sugerida](labs/02-flask-misconfiguration/screenshots/08-Corre%C3%A7%C3%A3o%20sugerida.png)

> A captura de resposta Set-Cookie será incluída após a remoção do valor do cookie de sessão.

### Resultado

A análise identificou configurações inseguras na aplicação original e orientou a construção de uma versão endurecida.

O relatório comparativo registra sete testes automatizados aprovados, contemplando autenticação, autorização, cookies, escape HTML, CSRF, logout e health check.

</details>

<details>
<summary><strong>Laboratório 03 — Metasploitable 2 / Serviços HTTP</strong></summary>

### Objetivo

Realizar o reconhecimento de serviços em uma máquina Metasploitable 2 de laboratório, aprofundando a análise dos serviços HTTP e avaliando os riscos identificados sem realizar exploração ativa.

### Atividades realizadas

- Reconhecimento de portas e serviços TCP com Nmap.
- Identificação de versões e banners.
- Enumeração HTTP nas portas 80 e 8180.
- Análise dos métodos HTTP e cabeçalhos retornados.
- Investigação dos serviços identificados pelo agente.
- Classificação dos achados e avaliação de riscos.
- Elaboração de recomendações e plano de mitigação.

### Evidências técnicas

- [Reconhecimento de serviços](labs/03-servicos-http-metasploitable/evidencias/01-reconhecimento.txt)
- [Enumeração HTTP](labs/03-servicos-http-metasploitable/evidencias/02-http-enumeracao.txt)

### Relatório

- [Relatório técnico de avaliação de segurança — Metasploitable 2](labs/03-servicos-http-metasploitable/reports/RELATORIO-AVALIACAO-SEGURANCA-METASPLOITABLE2.md)

### Capturas de tela

1. [Reconhecimento](labs/03-servicos-http-metasploitable/screenshots/01-reconhecimento.png)
2. [Enumeração HTTP](labs/03-servicos-http-metasploitable/screenshots/02-enumera%C3%A7%C3%A3o.png)
3. [Investigação do agente](labs/03-servicos-http-metasploitable/screenshots/03-Investiga%C3%A7%C3%A3o%20do%20agente.png)
4. [Matriz de achados e riscos](labs/03-servicos-http-metasploitable/screenshots/04-Matriz%20de%20achados%20e%20riscos.png)
5. [Plano de mitigação](labs/03-servicos-http-metasploitable/screenshots/05-Plano%20de%20mitiga%C3%A7%C3%A3o.png)
6. [Relatório técnico](labs/03-servicos-http-metasploitable/screenshots/06-Relat%C3%B3rio%20t%C3%A9cnico.png)

### Resultado

A avaliação identificou uma superfície de serviços extensa, componentes legados e configurações que merecem revisão.

Os achados foram classificados conforme as evidências disponíveis, sem afirmar exploração ou comprometimento não demonstrados. O relatório apresenta prioridades de tratamento e recomendações para manter o ambiente isolado e reduzir sua exposição.

</details>

## Como utilizar

O projeto mantém a estrutura do DIO Agent e registra a Skill no arquivo `AGENTS.md`.

Para utilizar:

1. Baixe ou clone este repositório.
2. Abra a pasta principal do projeto em um Harness compatível com `AGENTS.md` e Agent Skills.
3. Aguarde o carregamento das instruções do agente.
4. Converse naturalmente e apresente o contexto, os arquivos ou as evidências que deseja analisar.
5. Para atividades de segurança, informe o objetivo e o escopo autorizado.

A disponibilidade de terminal, pesquisa na web, scanners e outras ferramentas depende do Harness utilizado e das permissões concedidas.

## Considerações finais

O desenvolvimento deste projeto foi uma oportunidade de aplicar conceitos de cibersegurança em situações práticas e explorar como agentes de IA podem apoiar atividades de análise e investigação.

Durante os laboratórios, trabalhei com identificação de vulnerabilidades, análise de configurações, avaliação de riscos, correção de código, reconhecimento de serviços e documentação técnica.

O principal aprendizado foi compreender que uma boa análise de segurança não termina na identificação de uma falha. É necessário entender o contexto, avaliar o impacto, respeitar o escopo autorizado e apresentar uma correção que possa ser verificada.

---

**Projeto desenvolvido como parte do desafio de cibersegurança da DIO.**