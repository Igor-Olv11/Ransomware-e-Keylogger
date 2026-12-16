# Python Malware Lab — Análise de Ransomware e Keylogger

Laboratório educacional desenvolvido como parte do desafio de Segurança da Informação da DIO, utilizando Python para estudar o funcionamento de ameaças digitais, seus impactos e mecanismos de defesa.

O projeto utiliza como referência um ambiente virtual composto por duas máquinas: Kali Linux, representando a estação de análise e origem dos testes, e Windows 7, representando a estação-alvo.

---

## 1. Introdução

O objetivo deste projeto foi aprofundar meus conhecimentos sobre segurança da informação por meio do estudo de duas categorias de malware bastante conhecidas: ransomware e keylogger.

Durante o desenvolvimento da proposta, busquei compreender como essas ameaças funcionam, quais vulnerabilidades podem explorar e quais consequências podem causar em um ambiente computacional.

Para organizar o estudo, defini um laboratório virtual com duas máquinas distintas, permitindo separar o ambiente de análise do sistema utilizado como referência para os cenários de teste.

As duas ameaças foram abordadas sob perspectivas diferentes:

- **Ransomware:** análise do processo de criptografia de arquivos, bloqueio de acesso e recuperação de dados.
- **Keylogger:** estudo da captura de eventos de teclado, armazenamento de informações e riscos de exposição de credenciais.

Além da análise técnica, o projeto também aborda mecanismos de prevenção, identificação e resposta a incidentes.

## 2. Arquitetura do laboratório

Para estruturar o ambiente de estudo, considerei duas máquinas virtuais, cada uma com uma finalidade específica.

| Máquina | Sistema operacional | Função |
|---|---|---|
| Máquina 01 | Kali Linux | Estação de análise e origem dos cenários de teste |
| Máquina 02 | Windows 7 | Estação-alvo para os estudos |

### 2.1. Kali Linux — Máquina de análise

O Kali Linux foi definido como ambiente utilizado para organizar os estudos de segurança e preparar os exemplos em Python.

Por possuir ferramentas voltadas à segurança da informação, é uma plataforma adequada para compreender técnicas de análise, investigar comportamentos suspeitos e estudar possíveis indicadores de comprometimento.

Entre os recursos considerados estão:

- Python 3.
- Bibliotecas para criptografia.
- Ferramentas de análise de segurança.
- Terminal Linux.
- Recursos de inspeção de processos e conexões.

### 2.2. Windows 7 — Máquina-alvo

O Windows 7 foi escolhido para representar uma estação de trabalho submetida aos cenários educacionais.

A escolha de um sistema operacional antigo também permite discutir os riscos associados à utilização de plataformas desatualizadas e sem suporte de segurança.

Nesse ambiente, o estudo considera dois cenários:

1. Alteração da disponibilidade de arquivos por meio de um processo de criptografia simulado.
2. Exposição de informações digitadas, representada por registros fictícios de eventos de teclado.

### 2.3. Isolamento do ambiente

Um dos principais cuidados considerados na arquitetura foi manter as máquinas virtuais separadas do sistema operacional principal.

O ambiente proposto utiliza uma rede interna de laboratório, evitando exposição desnecessária dos serviços e arquivos pessoais.

Também foram considerados os seguintes cuidados:

- Utilização de arquivos fictícios.
- Ausência de credenciais pessoais.
- Restrição de compartilhamento de pastas.
- Utilização de snapshots para recuperação.
- Isolamento da rede durante os exercícios.

**Observação:** o Windows 7 está fora de suporte e não deve ser utilizado como sistema operacional de uso cotidiano ou conectado a redes de produção.

## 3. Preparação do ambiente

A preparação do laboratório foi dividida em etapas para facilitar a organização dos estudos.

Inicialmente, foi definida a função de cada máquina virtual. Em seguida, foram identificadas as ferramentas e bibliotecas Python relacionadas aos dois tipos de ameaça.

As principais tecnologias consideradas foram:

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Desenvolvimento dos exemplos educacionais |
| Cryptography | Estudo de operações criptográficas |
| Fernet | Referência para criptografia e descriptografia |
| pynput | Estudo de eventos de teclado |
| smtplib | Estudo de comunicação por e-mail |
| Kali Linux | Ambiente de análise |
| Windows 7 | Ambiente-alvo do cenário |

A organização do projeto foi pensada para separar os estudos de ransomware, keylogger e mecanismos de defesa.

## 4. Primeira etapa — Ransomware

### 4.1. Compreendendo o funcionamento

A primeira parte do estudo foi dedicada ao ransomware.

Esse tipo de malware tem como principal característica impedir que a vítima acesse seus próprios arquivos, geralmente utilizando criptografia como mecanismo de bloqueio.

Em um cenário de ataque, o processo pode envolver:

1. Identificação dos arquivos que serão atingidos.
2. Execução do mecanismo de criptografia.
3. Alteração do conteúdo dos arquivos.
4. Impedimento de acesso aos dados originais.
5. Apresentação de uma mensagem exigindo pagamento para recuperação.

O estudo teve como objetivo compreender esse fluxo e identificar os riscos envolvidos.

### 4.2. Simulação conceitual

Para representar o comportamento, foi considerado um conjunto de arquivos fictícios armazenados no ambiente Windows 7.

A proposta utiliza Python e a biblioteca Cryptography, especialmente o recurso Fernet, para demonstrar operações de criptografia e descriptografia em arquivos descartáveis.

O processo educacional foi dividido em três momentos:

**Preparação dos arquivos**

Criação de documentos fictícios para representar dados armazenados em uma estação de trabalho.

**Criptografia**

Estudo de como um arquivo pode ter seu conteúdo transformado utilizando uma chave criptográfica.

**Descriptografia**

Análise do processo inverso, utilizando a chave correspondente para recuperar o conteúdo original.

Essa etapa permitiu compreender a importância do gerenciamento de chaves e os riscos de perder o acesso a elas.

### 4.3. Mensagem de resgate

Outro comportamento característico de ransomware é a apresentação de uma mensagem informando que os arquivos foram bloqueados.

Em um cenário fictício, essa mensagem poderia informar:

```text
=====================================
        SECURITY INCIDENT
=====================================

Seus arquivos foram bloqueados.

Este ambiente representa uma
simulação educacional de ransomware.

Nenhum arquivo pessoal deve ser
utilizado neste experimento.

=====================================
        PYTHON MALWARE LAB
=====================================
```

A mensagem serve para demonstrar como o atacante tenta pressionar a vítima após impedir o acesso aos dados.

### 4.4. Análise do cenário

Ao estudar esse comportamento, percebi que o maior problema do ransomware não está simplesmente na criptografia, mas na indisponibilidade das informações.

Em um ambiente corporativo, a perda de acesso a documentos, bancos de dados e sistemas internos pode interromper atividades essenciais.

Também ficou evidente que pagar um resgate não garante a recuperação dos arquivos.

Por isso, backups isolados e procedimentos de recuperação são fundamentais.

## 5. Segunda etapa — Keylogger

### 5.1. Compreendendo o funcionamento

A segunda parte do projeto foi direcionada ao estudo dos keyloggers.

Um keylogger é um mecanismo capaz de registrar teclas digitadas pelo usuário.

Dependendo de sua finalidade, pode ser utilizado em atividades legítimas de monitoramento autorizado ou de maneira maliciosa para obter informações privadas.

Entre os dados que podem ser expostos estão:

- Senhas.
- Mensagens.
- Informações pessoais.
- Dados financeiros.
- Credenciais corporativas.

### 5.2. Estudo de captura de eventos

Para compreender o funcionamento, foi estudada a biblioteca pynput, que disponibiliza recursos para trabalhar com eventos de teclado.

Em vez de monitorar a digitação real do sistema, o cenário educacional utiliza entradas fictícias previamente preparadas.

Exemplo de representação:

```text
[09:00:01] Tecla: H
[09:00:02] Tecla: O
[09:00:03] Tecla: M
[09:00:04] Tecla: E
[09:00:05] Tecla: ENTER
```

Esse formato demonstra como eventos podem ser organizados em um arquivo de texto para análise.

### 5.3. Armazenamento em arquivo TXT

Um dos pontos estudados foi a possibilidade de armazenar eventos em arquivos de texto.

Esse comportamento é relevante porque registros desse tipo podem conter informações sensíveis.

Em uma análise defensiva, arquivos de registro desconhecidos, processos suspeitos e acessos inesperados devem ser investigados.

### 5.4. Furtividade e riscos

Uma característica preocupante de determinados keyloggers é a tentativa de permanecerem ocultos durante sua execução.

Entre os comportamentos que merecem atenção estão:

- Execução automática com o sistema.
- Processos com nomes suspeitos.
- Arquivos de registro desconhecidos.
- Solicitação de permissões excessivas.
- Comunicação com destinos externos.

O estudo também abordou o conceito de exfiltração, que consiste na transferência não autorizada de informações para terceiros.

### 5.5. Comunicação por e-mail

A biblioteca smtplib, disponível na biblioteca padrão do Python, permite compreender como aplicações realizam o envio de mensagens por e-mail.

No contexto de segurança, esse recurso também pode ser utilizado indevidamente para transmitir informações capturadas.

Por esse motivo, o estudo considera o fluxo de comunicação utilizando dados fictícios, sem transmitir registros reais de teclado ou credenciais.

Essa análise ajudou a compreender por que conexões externas inesperadas podem representar indicadores de comprometimento.

## 6. Análise comparativa dos cenários

Após estudar os dois comportamentos, foi possível identificar diferenças importantes entre as ameaças.

| Característica | Ransomware | Keylogger |
|---|---|---|
| Objetivo | Bloquear acesso aos dados | Registrar informações digitadas |
| Principal impacto | Disponibilidade | Confidencialidade |
| Alvo | Arquivos e diretórios | Eventos de teclado |
| Risco | Perda de acesso às informações | Exposição de credenciais |
| Defesa | Backup e monitoramento | Proteção de endpoint e monitoramento |

Embora tenham objetivos diferentes, ambas as ameaças podem causar prejuízos significativos.

O ransomware pode interromper atividades inteiras, enquanto o keylogger pode permitir que informações privadas sejam utilizadas indevidamente.

## 7. Medidas de prevenção e defesa

Durante o estudo, também foram analisadas medidas que podem reduzir os riscos associados a essas ameaças.

### 7.1. Antivírus e EDR

A utilização de soluções de segurança atualizadas ajuda a identificar arquivos maliciosos, processos suspeitos e comportamentos anormais.

Soluções EDR permitem monitorar atividades nos endpoints e investigar possíveis incidentes.

### 7.2. Firewall

O firewall auxilia no controle das conexões de entrada e saída.

Regras adequadas podem reduzir comunicações não autorizadas e dificultar a transferência de informações para servidores externos.

### 7.3. Sandboxing

A utilização de ambientes isolados permite analisar arquivos suspeitos sem comprometer diretamente o sistema principal.

Máquinas virtuais descartáveis são úteis para esse tipo de estudo.

### 7.4. Backup

Uma política de backup adequada deve considerar:

- Cópias periódicas.
- Armazenamento isolado.
- Controle de acesso.
- Testes de restauração.
- Proteção contra exclusão e alteração não autorizadas.

### 7.5. Conscientização do usuário

Muitos incidentes começam por ações aparentemente simples.

Por isso, é importante:

- Evitar anexos desconhecidos.
- Não executar programas de origem duvidosa.
- Utilizar autenticação multifator.
- Manter sistemas atualizados.
- Utilizar senhas exclusivas.
- Comunicar comportamentos suspeitos.

## 8. Dificuldades e aprendizados

Um dos principais aprendizados deste projeto foi compreender que ferramentas e técnicas isoladas não explicam completamente o comportamento de um malware.

É necessário analisar o contexto em que determinada atividade acontece.

Por exemplo, criptografia é utilizada diariamente em aplicações legítimas, mas também pode ser utilizada como mecanismo de extorsão.

Da mesma forma, o registro de eventos pode fazer parte de aplicações autorizadas, mas também pode representar uma ameaça quando realizado sem conhecimento ou autorização do usuário.

Outro ponto importante foi compreender a diferença entre confidencialidade, integridade e disponibilidade.

Cada ameaça pode afetar essas propriedades de maneira diferente, exigindo estratégias específicas de proteção.

A utilização de duas máquinas virtuais também representa uma abordagem importante para o aprendizado, pois permite separar os ambientes e reduzir os riscos de experimentação.

## 9. Conclusão

A elaboração deste projeto permitiu aprofundar o entendimento sobre duas ameaças relevantes no cenário atual da segurança da informação.

O estudo do ransomware demonstrou a importância da proteção dos arquivos, do gerenciamento de chaves e da existência de backups confiáveis.

Já o estudo dos keyloggers evidenciou os riscos associados à captura de informações digitadas e à exposição de credenciais.

Também foi possível compreender que a segurança de um ambiente não depende exclusivamente de antivírus ou firewall. É necessário combinar diferentes mecanismos de proteção, monitoramento, atualização e conscientização.

Como estudante de Engenharia de Software, considero esse conhecimento importante para desenvolver sistemas mais seguros e compreender melhor os riscos existentes no ambiente tecnológico.

O principal aprendizado foi perceber que conhecer o funcionamento de uma ameaça é uma etapa fundamental para desenvolver estratégias eficazes de prevenção e defesa.

## 10. Referências

- [Python — Documentação oficial](https://docs.python.org/3/)
- [Cryptography — Documentação oficial](https://cryptography.io/en/latest/)
- [Fernet — Documentação](https://cryptography.io/en/latest/fernet/)
- [pynput — Documentação oficial](https://pynput.readthedocs.io/en/latest/)
- [smtplib — Documentação oficial](https://docs.python.org/3/library/smtplib.html)
- [CISA — StopRansomware](https://www.cisa.gov/stopransomware)

---

**Projeto desenvolvido por Igor Oliveira**

**Desafio de Segurança da Informação — DIO**

> Conteúdo desenvolvido para fins educacionais. Os cenários descritos são representações de laboratório e não devem ser utilizados para monitorar pessoas, capturar credenciais ou comprometer sistemas sem autorização. O Windows 7 está fora de suporte e deve permanecer isolado em qualquer laboratório.
