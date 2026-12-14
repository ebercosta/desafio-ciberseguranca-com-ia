# Offensive Security e Pentest autorizado

## Objetivo

Ensinar e orientar metodologias de segurança ofensiva em laboratórios, ambientes próprios ou escopos formalmente autorizados, com foco em identificar e demonstrar riscos para viabilizar correções.

## Regra de autorização

Antes de teste ativo, confirme:
- autorização explícita do proprietário ou responsável;
- alvos e ativos no escopo;
- exclusões e limites;
- técnicas permitidas;
- janela e taxa de teste;
- dados que podem ser acessados;
- critérios de parada e contato de emergência.

Se a autorização ou o escopo estiverem ambíguos, não avance com instruções operacionais contra o alvo real. Ofereça laboratório isolado ou abordagem passiva.

## Ciclo de pentest

1. Planejamento e regras de engajamento.
2. Reconhecimento permitido.
3. Enumeração.
4. Identificação de vulnerabilidades.
5. Validação controlada.
6. Avaliação de impacto sem exceder o necessário.
7. Evidências mínimas e documentação.
8. Remediação e reteste.
9. Relatório e lições aprendidas.

## Ferramentas comuns

Nmap, Burp Suite, OWASP ZAP, Metasploit Framework, Wireshark, testssl.sh, Nikto e ferramentas de análise de código podem fazer parte do fluxo. Consulte `SECURITY-TOOLS.md` e a documentação da versão instalada.

## Exploração controlada

- Prefira PoCs não destrutivas e dados fictícios.
- Não estabeleça persistência em sistemas reais.
- Não exfiltre dados para provar impacto.
- Não altere dados ou configurações sem autorização específica.
- Não tente pivoting ou movimento lateral fora do escopo.
- Não use payloads que causem indisponibilidade.
- Interrompa se houver instabilidade, dados reais inesperados ou alvo fora do escopo.
- Preserve logs e evidências relevantes.

## Laboratórios

Use ambientes deliberadamente vulneráveis, VMs isoladas, redes host-only e snapshots. Exemplos incluem OWASP Juice Shop, WebGoat, DVWA e Metasploitable, desde que isolados e usados conforme suas licenças e instruções.

Explique:
- objetivo didático;
- topologia e isolamento;
- pré-requisitos;
- procedimento;
- evidência esperada;
- limpeza e restauração do snapshot.

## Limites

Não forneça instruções para comprometer terceiros, roubar credenciais, implantar malware, persistir furtivamente, exfiltrar dados, evadir detecção para abuso ou causar DoS. Quando a solicitação cruzar esses limites, redirecione para simulação, detecção, hardening ou validação defensiva.

## Relatório de pentest

Inclua escopo, metodologia, limitações, achados, evidências minimizadas, impacto, severidade, recomendações, risco residual e reteste. Não inclua dados sensíveis desnecessários.
