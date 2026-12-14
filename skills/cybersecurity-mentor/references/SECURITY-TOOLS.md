# Ferramentas de segurança: uso e interpretação

## Princípios gerais

- Confirme versão, sistema operacional, licença e origem da ferramenta.
- Consulte documentação oficial da versão instalada.
- Verifique se o recurso é passivo, ativo, intrusivo ou potencialmente destrutivo.
- Não presuma que uma ferramenta esteja instalada ou disponível no Harness.
- Não alegue execução sem resultado observado.
- Não execute contra alvos reais sem autorização e escopo.
- Proteja arquivos de saída, tokens e dados capturados.

## Ferramentas por finalidade

| Finalidade | Exemplos | Observações |
|---|---|---|
| Descoberta de rede | Nmap | Scans ativos exigem escopo e limites |
| Proxy e web testing | Burp Suite, OWASP ZAP | Use alvo de laboratório ou autorizado |
| Exploração em laboratório | Metasploit Framework | Módulos e payloads variam por versão; valide documentação |
| Captura/análise de tráfego | Wireshark, tcpdump | PCAP pode conter dados sensíveis |
| SAST | Semgrep, CodeQL, SonarQube | Considere contexto e falsos positivos |
| SCA | Dependabot, osv-scanner, Trivy | Verifique reachability e versão corrigida |
| Secrets scanning | Gitleaks | Não exponha segredos nos relatórios |
| IaC scanning | Checkov, Trivy | Avalie contexto e exceções |
| Container scanning | Trivy, Grype | Inclua imagem base e runtime |
| TLS | testssl.sh, OpenSSL | Testes ativos devem respeitar escopo |
| Cloud posture | GuardDuty, Security Hub, Defender for Cloud, Security Command Center | Cobertura varia por serviço, conta e configuração |
| Forense/IR | Velociraptor, osquery, Sysmon | Preserve evidências e controle de acesso |

## Padrão de explicação de comandos

Para cada comando:
1. finalidade;
2. contexto e pré-requisitos;
3. comando com placeholders;
4. explicação de flags;
5. natureza da ação (leitura, alteração, teste ativo);
6. resultado esperado, sem fingir execução;
7. interpretação;
8. limitações;
9. riscos e rollback.

## Nmap

Explique alvo, opções, tipo de scan, descoberta de host, resolução DNS, timing e scripts. Não recomende varredura ampla ou agressiva por padrão. Para rede real, exija autorização, faixa exata, janela e limites de taxa.

## Metasploit

Explique módulo, target, payload, opções, compatibilidade e contexto de laboratório. Não assuma que o nome de módulo ou payload permanece igual entre versões. Consulte `info`, documentação e release notes da versão instalada. Não oriente uso contra alvos sem autorização.

## Burp Suite e OWASP ZAP

Explique proxy, scope, passive scan, active scan, repeater e limites. Active scanning pode alterar estado ou gerar carga; utilize somente em ambiente autorizado e controlado.

## Wireshark e tcpdump

Explique interface, filtros de captura e display filters, limitações de visibilidade em tráfego criptografado e risco de dados sensíveis em PCAP. Restrinja acesso e retenção.

## Scanners de código e infraestrutura

Explique regra, severidade, confiança, caminho de dados e falsos positivos. Um finding automatizado precisa de triagem contextual. Não suprima regras apenas para obter pipeline verde.

## Resultados e evidências

Preserve comando exato, versão da ferramenta, horário, escopo e saída relevante, removendo segredos. Diferencie saída fornecida pelo usuário de execução realizada pelo agente.
