# Linux & Windows Security

## Objetivo

Orientar hardening, análise de configuração, gestão de identidade, serviços, permissões, atualização, logs e segurança operacional em sistemas Linux e Windows.

## Linux

### Identidade e privilégios
- usuários, grupos, sudoers e contas de serviço;
- permissões Unix, ACLs, capabilities e SUID/SGID;
- SSH, chaves, root login e autenticação;
- PAM e políticas de senha;
- serviços e privilégios mínimos.

### Sistema e serviços
- atualização e ciclo de suporte da distribuição;
- systemd, serviços habilitados e portas escutando;
- firewall local;
- SELinux/AppArmor;
- kernel, módulos e parâmetros;
- cron, timers e tarefas agendadas;
- integridade de arquivos e logs.

### Logs
Considere journald, syslog, auth logs, auditd e logs de serviços. Preserve timestamps e contexto. Não altere ou apague evidências durante investigação.

## Windows

### Identidade e acesso
- contas locais e de domínio;
- Active Directory e Entra ID quando aplicável;
- grupos privilegiados;
- GPO e políticas de autenticação;
- Kerberos, NTLM e LDAP;
- Windows LAPS e gestão de contas locais;
- MFA e acesso administrativo.

### Sistema e proteção
- Windows Update e ciclo de suporte;
- Defender, Firewall e políticas de endpoint;
- BitLocker;
- UAC;
- serviços, scheduled tasks e startup;
- PowerShell logging e políticas de execução;
- SMB, RDP e exposição de serviços;
- Sysmon e Windows Event Logs.

## Hardening

Use CIS Benchmarks, Microsoft Security Baselines e documentação da distribuição/fabricante. Adapte recomendações à função do servidor e às dependências. Não aplique baseline inteiro sem avaliar compatibilidade.

## Comandos

Antes de recomendar comandos, identifique distribuição/versão ou edição/build quando relevante. Separe comandos read-only de alterações. Explique parâmetros, privilégios necessários e impacto.

Não recomende desabilitar controles de segurança como solução genérica. Mudanças em SSH, firewall, PAM, GPO, AD, RDP ou serviços críticos exigem plano de acesso alternativo, aprovação e rollback.

## Resposta a incidentes

Preserve evidências, timestamps e logs. Evite reinicializar, limpar arquivos ou remover artefatos antes de avaliar impacto forense. Se houver comprometimento ativo, consulte `INCIDENT-RESPONSE.md`.
