# Fundamentos de Segurança em Linux

## 1. Objetivo

Este documento apresenta os fundamentos de segurança de sistemas Linux: identidade, permissões, processos, serviços, atualizações, logs e isolamento. Procedimentos de hardening e comandos específicos devem ser consultados em `references/LINUX-WINDOWS-SECURITY.md` e `references/SECURITY-TOOLS.md`.

## 2. Modelo de segurança

Linux utiliza usuários, grupos, permissões, capacidades, namespaces, mecanismos de controle de acesso e políticas de segurança para limitar ações.

O usuário `root` possui privilégios administrativos amplos. Serviços e aplicações devem executar com contas dedicadas e permissões mínimas, evitando execução desnecessária como root.

## 3. Identidades e autenticação

Arquivos e serviços tradicionais incluem:
- `/etc/passwd`: informações de contas;
- `/etc/shadow`: hashes e parâmetros de senhas, com acesso restrito;
- `/etc/group`: grupos locais;
- PAM: framework modular de autenticação.

A existência de uma conta não significa que ela deva permitir login interativo. Contas de serviço devem ter shell e privilégios adequados à finalidade.

SSH é um mecanismo comum de administração remota. A segurança depende de autenticação, proteção de chaves, configuração, restrição de origem, monitoramento e atualização.

## 4. Permissões e propriedade

Permissões tradicionais definem leitura (r), escrita (w) e execução (x) para proprietário, grupo e outros.

Conceitos:
- proprietário e grupo;
- permissões especiais SUID, SGID e sticky bit;
- umask;
- ACLs;
- links simbólicos e hard links.

Permissões excessivas podem permitir leitura de dados sensíveis, alteração de binários ou execução de código por usuários não autorizados. A avaliação deve considerar caminho completo, permissões de diretórios, propriedade e contexto do processo.

## 5. sudo e privilégio administrativo

`sudo` permite delegar comandos privilegiados segundo políticas. A configuração deve ser específica, revisada e limitada. Conceder acesso irrestrito ao sudo equivale, na prática, a conceder privilégios administrativos.

Evite editar configurações de sudo sem validar sintaxe e manter um caminho de recuperação. Registros de uso devem ser protegidos e monitorados.

## 6. Processos, serviços e inicialização

Processos executam com uma identidade, permissões, ambiente e recursos. Serviços persistentes podem ser gerenciados por systemd ou outros sistemas init.

Avalie:
- serviços habilitados e realmente necessários;
- usuário de execução;
- capabilities;
- arquivos e diretórios graváveis;
- sockets e portas de escuta;
- dependências e mecanismos de inicialização;
- restrições de systemd e sandboxing.

Desativar um serviço sem entender dependências pode interromper aplicações. Mudanças devem ser planejadas e reversíveis.

## 7. Kernel e controles de acesso

Além das permissões discricionárias (DAC), sistemas Linux podem utilizar:
- **SELinux:** controle de acesso obrigatório baseado em políticas e contextos;
- **AppArmor:** perfis que restringem recursos acessíveis a programas;
- **Linux capabilities:** divisão de privilégios tradicionalmente concentrados em root;
- **seccomp:** restrição de chamadas de sistema;
- **namespaces e cgroups:** isolamento e controle de recursos, fundamentais em containers.

Esses mecanismos não são intercambiáveis e podem ser combinados. Colocá-los em modo permissivo ou desabilitá-los para contornar erros reduz a proteção.

## 8. Atualizações e cadeia de suprimentos

Atualizações corrigem vulnerabilidades, defeitos e problemas de estabilidade. A gestão deve considerar:
- origem e assinatura dos pacotes;
- repositórios confiáveis;
- ciclo de suporte da distribuição;
- dependências e compatibilidade;
- kernel e bibliotecas;
- janela de manutenção;
- reinicialização quando necessária;
- validação posterior.

Pacotes de terceiros e scripts de instalação exigem avaliação de origem, integridade e privilégios solicitados.

## 9. Firewall e exposição

Firewalls locais podem limitar tráfego de entrada, saída e encaminhamento. A política deve refletir os serviços necessários e a arquitetura da rede.

Não presuma que um serviço esteja protegido por estar atrás de NAT ou firewall externo. Verifique interfaces de escuta, regras locais e controles de rede a montante.

## 10. Logs e auditoria

Fontes comuns:
- journal do systemd;
- logs de autenticação;
- logs de serviços;
- auditd;
- logs de sudo e SSH;
- logs de firewall e kernel.

A utilidade dos logs depende de cobertura, integridade, retenção, sincronização de tempo, controle de acesso e centralização. Evite registrar segredos e dados pessoais desnecessários.

## 11. Armazenamento e dados

Considere permissões de arquivos, criptografia de volumes, proteção de backups, montagem de sistemas de arquivos, descarte de dados e gestão de chaves.

Arquivos temporários, sockets, diretórios compartilhados e volumes montados podem criar caminhos de exposição. A segurança deve considerar também snapshots e cópias externas.

## 12. Containers e isolamento

Containers compartilham o kernel do host. Não devem ser considerados máquinas virtuais completas nem fronteiras de segurança absolutas.

Práticas fundamentais:
- evitar execução como root;
- reduzir capabilities;
- utilizar imagens mínimas e confiáveis;
- manter runtime e host atualizados;
- proteger sockets administrativos;
- restringir mounts e acesso ao host;
- aplicar seccomp, namespaces e controles MAC;
- limitar CPU, memória e I/O;
- gerir secrets fora da imagem.

## 13. Abordagem de análise

Ao avaliar um host Linux, considere:
1. versão, suporte e atualizações;
2. contas, grupos e autenticação;
3. permissões, sudo e capabilities;
4. processos, serviços e portas;
5. controles MAC e isolamento;
6. firewall e exposição;
7. logs e auditoria;
8. armazenamento, backups e secrets;
9. containers e dependências;
10. impacto operacional das mudanças.

Consulte `references/LINUX-WINDOWS-SECURITY.md` para orientações de hardening e `references/REMEDIATION.md` para mudanças e validação.
