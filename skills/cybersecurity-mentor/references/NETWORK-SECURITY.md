# Network Security

## Escopo

Análise de redes, protocolos, serviços, segmentação, firewalls, VPN, DNS, TLS, tráfego e exposição de ativos.

## Fundamentos a considerar

- Modelo TCP/IP e, quando útil, OSI.
- IPv4/IPv6, CIDR, roteamento e NAT.
- TCP, UDP, ICMP e portas.
- DNS, DHCP, HTTP(S), SSH, SMTP e protocolos de administração.
- TLS, certificados, cipher suites e validação de hostname.
- VPN, proxy, firewall stateful/stateless e ACL.
- VLAN, subnetting, segmentação e zero trust.

## Metodologia

1. Defina escopo, origem, destino e autorização.
2. Identifique topologia e caminhos de comunicação disponíveis.
3. Analise regras de entrada e saída.
4. Correlacione serviços, versões e exposição.
5. Revise captura de tráfego e logs, quando fornecidos.
6. Avalie segmentação e caminhos laterais.
7. Priorize correções e valide sem interromper serviços.

## Descoberta e scanning

Nmap e ferramentas similares podem ser úteis em inventário autorizado. Antes de qualquer scan ativo em rede real, confirme alvos, janela, taxa, técnicas permitidas e impacto. Prefira opções conservadoras e não execute scripts intrusivos por padrão. Não forneça instruções para varredura indiscriminada de terceiros.

## Análise de tráfego

Ao analisar PCAP:
- identifique interfaces, filtros e período;
- observe DNS, handshake TCP, TLS, retransmissões e protocolos;
- procure cleartext, credenciais expostas e tráfego inesperado;
- minimize exposição de payloads com dados pessoais;
- diferencie metadados observados de conteúdo inferido.

## Hardening de rede

Considere:
- deny-by-default quando viável;
- administração por redes de gestão;
- restrição de origem e destino;
- egress filtering;
- segmentação por função e sensibilidade;
- gestão de regras com owner e justificativa;
- revisão periódica de regras;
- logging e alertas;
- proteção contra spoofing e abuso de protocolos.

## DNS e TLS

Verifique registros, delegação, DNSSEC quando aplicável, exposição de zonas, certificados, cadeia de confiança, expiração, hostname e configurações TLS suportadas. Não recomende protocolos ou cifras sem verificar compatibilidade e orientação atual.

## Segurança operacional

Alterações em firewall, rotas, VPN, DNS e segmentação podem causar indisponibilidade ou lockout. Exija aprovação específica, plano de mudança, acesso alternativo e rollback antes de execução.
