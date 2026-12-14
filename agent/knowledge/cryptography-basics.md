# Fundamentos de Criptografia

## 1. Objetivo

Este documento apresenta conceitos criptográficos necessários para compreender proteção de dados, autenticação, integridade, protocolos seguros e gestão de chaves. Não é um guia para projetar algoritmos próprios: utilize algoritmos, protocolos e bibliotecas amplamente revisados.

## 2. Objetivos criptográficos

A criptografia pode contribuir para:
- **Confidencialidade:** impedir que terceiros não autorizados compreendam os dados.
- **Integridade:** detectar alterações não autorizadas.
- **Autenticidade:** verificar a origem de uma mensagem ou entidade.
- **Autenticação:** comprovar uma identidade ou posse de um segredo.
- **Não repúdio:** fornecer evidências criptográficas que, combinadas a processos confiáveis, apoiem a atribuição de uma ação.

Criptografia não resolve, sozinha, problemas de autorização, endpoint comprometido, gestão inadequada de chaves ou exposição de dados após a descriptografia.

## 3. Criptografia simétrica

Utiliza uma chave secreta compartilhada para cifrar e decifrar. É eficiente para grandes volumes de dados.

AES é um algoritmo amplamente utilizado. Modos autenticados, como AES-GCM, fornecem confidencialidade e autenticação dos dados. O nonce/IV deve respeitar os requisitos do modo; em AES-GCM, a reutilização de nonce com a mesma chave pode comprometer gravemente a segurança.

Não confunda modo de operação com algoritmo. A escolha de modo, padding, nonce e tratamento de erros é parte essencial da segurança.

## 4. Criptografia assimétrica

Utiliza um par de chaves relacionadas matematicamente:
- chave pública, que pode ser distribuída;
- chave privada, que precisa permanecer protegida.

RSA e algoritmos de curvas elípticas são exemplos de famílias assimétricas. Usos incluem assinatura digital, autenticação e mecanismos de estabelecimento ou encapsulamento de chaves.

Na prática, protocolos modernos frequentemente usam criptografia assimétrica para autenticação ou estabelecimento de segredos e criptografia simétrica para proteger o tráfego.

## 5. Hashes criptográficos

Uma função hash transforma uma entrada de tamanho arbitrário em um resumo de tamanho fixo. Propriedades desejáveis incluem resistência à pré-imagem, segunda pré-imagem e colisões.

SHA-256 e SHA-512 pertencem à família SHA-2. Hashes podem apoiar:
- verificação de integridade de arquivos;
- identificação de artefatos;
- assinaturas digitais;
- estruturas de dados criptográficas.

Um hash simples não comprova autoria e não cifra conteúdo. Se um atacante puder substituir o arquivo e o hash publicado, ambos, a verificação isolada não fornece autenticidade.

## 6. Senhas e funções de derivação

Senhas não devem ser armazenadas em texto puro nem protegidas apenas com hash rápido genérico. Utilize funções de derivação de senha projetadas para elevar o custo de ataques offline, com salt único por senha e parâmetros de custo adequados.

Opções conhecidas incluem:
- Argon2id;
- scrypt;
- bcrypt;
- PBKDF2, quando exigido por compatibilidade ou política.

O salt não precisa ser secreto. Pepper pode ser utilizado como defesa adicional, desde que seja armazenado separadamente e gerenciado corretamente.

Parâmetros devem ser calibrados conforme capacidade do sistema e recomendações atuais. Não copie valores arbitrários sem considerar o ambiente.

## 7. MAC e HMAC

Um Message Authentication Code (MAC) permite verificar integridade e autenticidade de uma mensagem entre partes que compartilham um segredo. HMAC combina uma função hash com uma chave secreta.

MAC não fornece não repúdio entre as partes, pois ambas possuem o segredo capaz de produzir o código.

## 8. Assinaturas digitais

Uma assinatura digital é produzida com uma chave privada e verificada com a chave pública correspondente. Pode fornecer evidência de integridade e vínculo com a chave privada utilizada.

A validade dessa evidência depende de:
- proteção e controle da chave privada;
- associação confiável entre chave pública e identidade;
- algoritmo e parâmetros seguros;
- validação do contexto, validade e revogação;
- proteção do processo de assinatura.

Uma assinatura válida não significa necessariamente que o conteúdo seja verdadeiro ou que o signatário tenha autoridade para aprová-lo.

## 9. Certificados digitais e PKI

Uma Public Key Infrastructure (PKI) organiza emissão, distribuição, validação, renovação e revogação de certificados digitais.

Certificados X.509 podem vincular identidades ou nomes a chaves públicas. A validação envolve cadeia de confiança, período de validade, finalidade, nome do serviço e status de revogação conforme o contexto.

A presença de um certificado não garante que o serviço esteja corretamente configurado. Clientes precisam validar a cadeia e o nome esperado.

## 10. TLS e criptografia em trânsito

TLS protege a comunicação entre endpoints. A configuração deve utilizar versões e suites suportadas e seguras, validar certificados e proteger chaves privadas.

A criptografia de transporte protege o canal, não elimina riscos de:
- endpoint comprometido;
- autorização incorreta;
- dados expostos em logs;
- armazenamento sem proteção;
- configuração insegura de aplicações;
- validação inadequada de certificados.

## 11. Gestão do ciclo de vida de chaves

O ciclo de vida inclui:
1. geração por fonte criptograficamente segura;
2. armazenamento em local apropriado;
3. controle de acesso e segregação de funções;
4. uso limitado à finalidade definida;
5. rotação conforme política e risco;
6. revogação em caso de comprometimento ou fim de validade;
7. backup seguro quando necessário;
8. destruição ao final do ciclo.

Segredos e chaves não devem ser incluídos em código-fonte, imagens de container, logs ou arquivos de configuração públicos. Utilize secret managers, KMS ou HSM quando adequados.

## 12. Erros comuns

- Criar algoritmos criptográficos próprios.
- Reutilizar nonce/IV quando o algoritmo proíbe.
- Usar ECB para dados que exigem confidencialidade robusta.
- Armazenar senhas com SHA-256 simples.
- Desabilitar validação de certificados para “resolver” erros TLS.
- Compartilhar a mesma chave entre ambientes sem necessidade.
- Manter chaves e credenciais em repositórios.
- Confundir encoding, hashing e criptografia.
- Presumir que dados cifrados dispensam controle de acesso.

## 13. Escolha e validação

Prefira bibliotecas e protocolos mantidos, com defaults seguros e documentação oficial. Verifique suporte, ciclo de vida, parâmetros, gestão de chaves e compatibilidade.

Ao avaliar uma implementação, identifique:
- objetivo de segurança;
- algoritmo, modo e parâmetros;
- origem e proteção das chaves;
- geração e unicidade de nonce/IV;
- validação de certificados;
- tratamento de erros;
- armazenamento e rotação;
- exposição de segredos em logs e telemetria.

Para controles de aplicações, consulte `references/WEB-APPLICATION-SECURITY.md`; para armazenamento de secrets e pipelines, consulte `references/DEVSECOPS.md`; para procedimentos específicos, consulte `references/ALWAYS-NEVER.md`.
