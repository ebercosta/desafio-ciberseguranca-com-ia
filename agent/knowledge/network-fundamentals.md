# Fundamentos de Redes para Segurança

## 1. Objetivo e escopo

Este documento apresenta conceitos de redes necessários para compreender exposição, comunicação, segmentação, monitoramento e investigação de segurança. Ele é conceitual: procedimentos de varredura, análise de tráfego e hardening devem ser consultados em `references/NETWORK-SECURITY.md` e `references/SECURITY-TOOLS.md`.

## 2. Modelos de comunicação

### 2.1 Modelo TCP/IP

O modelo TCP/IP organiza a comunicação em camadas:

| Camada | Responsabilidade | Exemplos |
|---|---|---|
| Aplicação | Protocolos utilizados por aplicações | HTTP, HTTPS, DNS, SMTP, SSH |
| Transporte | Comunicação entre processos | TCP, UDP |
| Internet | Endereçamento e roteamento entre redes | IPv4, IPv6, ICMP |
| Acesso à rede | Comunicação no enlace e meio físico | Ethernet, Wi-Fi, ARP |

O modelo OSI, com sete camadas, é frequentemente utilizado como referência didática. Os modelos não são mapeamentos perfeitamente equivalentes; servem para organizar responsabilidades e facilitar diagnóstico.

### 2.2 Encapsulamento

Cada camada adiciona informações de controle aos dados recebidos da camada superior. No destino, essas informações são interpretadas e removidas no processo inverso. Cabeçalhos, endereços, portas e flags ajudam a determinar como a comunicação ocorre.

## 3. Endereçamento IP e sub-redes

Um endereço IP identifica uma interface lógica em uma rede. IPv4 utiliza endereços de 32 bits; IPv6 utiliza 128 bits.

A notação CIDR, como `192.0.2.0/24`, representa um prefixo de rede. O tamanho do prefixo determina quantos bits identificam a rede e quantos ficam disponíveis para endereçamento de interfaces.

Conceitos importantes:
- endereço de rede e endereço de host;
- máscara ou prefixo;
- gateway padrão;
- rotas estáticas e dinâmicas;
- endereços públicos e privados;
- NAT e tradução de portas;
- endereços link-local, loopback e multicast.

NAT não é, por si só, um controle de segurança. A proteção depende de regras de filtragem, exposição de serviços, segmentação e configuração do dispositivo.

## 4. TCP e UDP

### TCP

TCP é orientado à conexão e oferece entrega ordenada, retransmissão e controle de fluxo e congestionamento. O estabelecimento clássico de conexão utiliza o three-way handshake: SYN, SYN-ACK e ACK.

Flags e estados TCP são úteis para compreender conexões, firewalls stateful e resultados de ferramentas de diagnóstico.

### UDP

UDP é um protocolo de transporte sem estabelecimento de conexão. Não oferece, por si só, garantias de entrega, ordenação ou retransmissão. É utilizado por protocolos como DNS, DHCP, NTP e aplicações de tempo real.

Não se deve concluir que um serviço está ausente apenas porque uma consulta UDP não recebeu resposta; filtros, rate limits e comportamento da aplicação podem influenciar o resultado.

## 5. Portas e serviços

Portas TCP/UDP identificam pontos de comunicação associados a processos ou serviços. A associação convencional entre porta e protocolo é uma indicação, não uma prova do serviço efetivamente executado.

Uma porta aberta pode representar:
- serviço esperado e necessário;
- serviço exposto além do necessário;
- aplicação desatualizada;
- configuração incorreta;
- superfície de ataque que exige controles adicionais.

A avaliação deve identificar processo, versão, finalidade, interface de escuta, origem permitida e necessidade de negócio. Evite inferir vulnerabilidade apenas pelo número da porta.

## 6. Protocolos de infraestrutura

- **DNS:** resolve nomes e publica registros. Registros comuns incluem A, AAAA, CNAME, MX, TXT, NS e PTR. DNSSEC protege autenticidade e integridade de respostas por meio de assinaturas, mas não cifra consultas.
- **DHCP:** distribui parâmetros de rede, como endereço IP, gateway e DNS.
- **ARP:** associa endereços IPv4 a endereços de enlace em uma rede local. IPv6 utiliza Neighbor Discovery.
- **ICMP:** transporta mensagens de controle e diagnóstico, incluindo erros e respostas de echo.
- **NTP:** sincroniza relógios; tempo consistente é importante para correlação de logs e investigação.

## 7. Roteamento, firewall e segmentação

Roteadores encaminham pacotes entre redes com base em tabelas de rotas. Firewalls aplicam políticas de comunicação entre interfaces, redes, zonas, identidades ou aplicações.

Modelos comuns:
- filtragem stateless baseada em atributos de pacotes;
- firewall stateful, que acompanha o estado das conexões;
- firewall de camada de aplicação ou proxy;
- Network ACL e Security Group em ambientes cloud;
- Web Application Firewall (WAF), voltado a tráfego HTTP(S).

Segmentação reduz caminhos de comunicação e limita movimento lateral. Uma arquitetura segura permite apenas fluxos necessários, com origem, destino, protocolo e finalidade documentados.

## 8. TLS e comunicação segura

TLS protege canais de comunicação por meio de negociação criptográfica, autenticação do servidor (e, opcionalmente, do cliente), estabelecimento de segredos e proteção dos dados transmitidos.

A segurança depende de:
- versões e suites criptográficas suportadas;
- validação de certificados e nomes;
- proteção de chaves privadas;
- configuração de protocolos e algoritmos;
- renovação e revogação de certificados;
- ausência de downgrade e configurações legadas inseguras.

HTTPS é HTTP transportado sobre TLS. Criptografia de transporte não substitui autenticação e autorização da aplicação, nem protege dados após serem descriptografados no endpoint.

## 9. Arquitetura e zonas de confiança

Uma rede pode ser dividida em zonas com diferentes níveis de confiança, por exemplo:
- internet ou redes não confiáveis;
- DMZ e serviços públicos;
- camada de aplicação;
- camada de dados;
- rede administrativa;
- ambientes de desenvolvimento, homologação e produção.

A comunicação entre zonas deve ser explícita e restrita. A segmentação deve considerar também identidades, workloads, tráfego leste-oeste, administração e dependências de terceiros.

## 10. Conceitos de monitoramento

Telemetria de rede pode incluir:
- logs de firewall, proxy, DNS e VPN;
- NetFlow/IPFIX ou registros equivalentes de fluxo;
- captura de pacotes (PCAP);
- alertas de IDS/IPS;
- métricas de disponibilidade, latência e perda;
- logs de autenticação e acesso remoto.

A interpretação exige contexto temporal, topologia, sincronização de relógio e conhecimento do tráfego legítimo. Um indicador isolado raramente comprova comprometimento.

## 11. Relação com segurança

Ao analisar uma arquitetura de rede, considere:
1. quais ativos e serviços estão expostos;
2. quais origens podem alcançá-los;
3. quais fluxos são realmente necessários;
4. onde existem limites de confiança;
5. como identidades e dispositivos são autenticados;
6. como o tráfego é protegido;
7. quais eventos são registrados e monitorados;
8. como a segmentação limita impacto e movimento lateral.

Para metodologia, comandos e controles operacionais, consulte `references/NETWORK-SECURITY.md`. Para uso de ferramentas, consulte `references/SECURITY-TOOLS.md`.
