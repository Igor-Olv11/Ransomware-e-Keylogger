# Simulação Educacional de Ransomware e Keylogger em Python

> ⚠️ **Aviso importante**
>
> Este projeto foi desenvolvido exclusivamente para fins educacionais, em ambiente 100% controlado (máquina virtual isolada). Nenhum código aqui deve ser usado em sistemas de terceiros.
>
> O objetivo é compreender o funcionamento dessas ameaças para melhor nos defendermos delas.

---

## 📌 Sobre o projeto

Este repositório documenta a implementação e o estudo de dois malwares simulados em Python:

- **Ransomware simulado:** criptografa arquivos de teste e gera uma mensagem de "resgate" fictícia, além de demonstrar o processo reverso de descriptografia.
- **Keylogger simulado:** captura teclas digitadas em um arquivo `.txt` e simula o envio automático das informações por e-mail.

O projeto nasceu como parte de um desafio prático de cibersegurança, cujo objetivo é entender **como essas ameaças funcionam na prática**, quais vulnerabilidades exploram e, principalmente, **como detectá-las, mitigá-las e nos proteger**.

---

## 🎯 Objetivos de aprendizagem

- Compreender o funcionamento prático de Ransomware e Keylogger;
- Identificar como esses malwares exploram vulnerabilidades técnicas e brechas humanas;
- Programar scripts simples em Python simulando ataques reais em ambiente controlado;
- Refletir sobre estratégias de defesa e prevenção;
- Documentar experimentos e utilizar o GitHub como portfólio técnico.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Uso no projeto |
|---|---|
| Python 3.x | Linguagem principal |
| `cryptography` (Fernet) | Criptografia simétrica no ransomware simulado |
| `pynput` | Captura de teclado no keylogger simulado |
| `smtplib` | Envio de e-mail no keylogger simulado |
| `os` / `pathlib` | Manipulação de arquivos e diretórios |

---

## 📂 Estrutura do repositório

```text
Ransomware-e-Keylogger/
│
├── ransomware/
│   ├── encrypt.py          # Script de criptografia de arquivos de teste
│   ├── decrypt.py          # Script de descriptografia (recuperação)
│   └── arquivos_teste/      # Arquivos fictícios usados nos testes
│
├── keylogger/
│   ├── keylogger.py        # Captura de teclas em arquivo .txt
│   └── email_sender.py     # Envio automático do log por e-mail
│
├── images/                  # Capturas de tela dos testes (opcional)
│
└── README.md
```

> Ajuste a estrutura acima conforme os arquivos reais do seu repositório.

---

## 🚀 Como executar

### Pré-requisitos

```bash
python3 --version
pip install cryptography pynput
```

### 1. Ransomware simulado

**Criptografar os arquivos de teste:**

```bash
python ransomware/encrypt.py
```

**Descriptografar e recuperar os arquivos:**

```bash
python ransomware/decrypt.py
```

O script gera uma mensagem de resgate fictícia apenas para fins de demonstração. Nenhum pagamento real é solicitado.

### 2. Keylogger simulado

**Executar o script:**

```bash
python keylogger/keylogger.py
```

As teclas capturadas são gravadas em `keylog.txt`.

O envio por e-mail é opcional e depende de configuração via variáveis de ambiente. Nunca armazene senhas diretamente no código.

**Configurar as variáveis de ambiente:**

```bash
export EMAIL_USER="seu_email@gmail.com"
export EMAIL_PASS="sua_app_password"
```

**Executar o envio do log:**

```bash
python keylogger/email_sender.py
```

> Para Gmail, é necessário utilizar uma App Password (senha de aplicativo), pois o login com senha comum foi descontinuado.

---

## 🧠 Como funciona (visão geral)

### 🔒 Ransomware simulado

1. O script percorre uma pasta de arquivos de teste;
2. Gera uma chave simétrica com Fernet e criptografa cada arquivo;
3. Substitui o conteúdo original pelo conteúdo cifrado;
4. Exibe uma mensagem de "resgate" fictícia;
5. O script de descriptografia utiliza a mesma chave para restaurar os arquivos.

**Limitação didática:** a chave é armazenada localmente para permitir a recuperação. Em um ransomware real, a chave seria protegida pelo atacante — o que reforça a importância de backups offline.

### ⌨️ Keylogger simulado

1. `pynput.keyboard.Listener` intercepta eventos de teclado;
2. As teclas são acumuladas e gravadas em `keylog.txt`;
3. Um script separado lê o log e o envia por SMTP;
4. O envio é periódico e configurável.

**Limitação didática:** o keylogger foi executado apenas em máquina virtual isolada, sem conexão com dados reais.

---

## 🛡️ Reflexão sobre defesa e prevenção

Esta é a parte mais importante do projeto: entender como se proteger.

### Contra Ransomware

- **Backups offline e versionados (regra 3-2-1):** a defesa mais eficaz. Backups conectados permanentemente também podem ser criptografados.
- **Antivírus/EDR:** detectam comportamentos anômalos, como criptografia em massa de arquivos e alteração de extensões.
- **Princípio do menor privilégio:** usuários não devem ter permissão de escrita em pastas críticas.
- **Atualizações de sistema:** muitas variantes exploram vulnerabilidades conhecidas (ex.: SMB).
- **Segmentação de rede:** limita a propagação lateral.
- **Conscientização:** não abrir anexos suspeitos nem executar comandos de páginas falsas de "verificação".

### Contra Keylogger

- **Antivírus/EDR:** hooks de teclado e processos que leem entrada de teclado são monitorados.
- **Sandboxing:** executar softwares suspeitos em ambiente isolado.
- **Gerenciadores de senha:** preenchem credenciais sem digitação, reduzindo a exposição.
- **Autenticação multifator (MFA):** mesmo com a senha capturada, o acesso é dificultado.
- **Firewall/SIEM:** conexões SMTP anômalas para destinatários desconhecidos podem ser detectadas.
- **Conscientização:** desconfiar de softwares baixados de fontes não oficiais.

### Medidas gerais

- Sandboxing para análise de amostras;
- Firewall com regras de saída restritivas;
- Monitoramento de logs e alertas de comportamento;
- Treinamento contínuo de usuários;
- Política de resposta a incidentes documentada.

---

## 📚 Aprendizados

- Entender o funcionamento interno de um ransomware ajuda a reconhecer seus indicadores (criptografia em massa, mensagens de resgate e extensões alteradas).
- Keyloggers são simples de implementar em Python, o que reforça a importância de controles de endpoint e MFA.
- A defesa mais forte contra ransomware continua sendo backup offline; contra keylogger, MFA e gerenciadores de senha.
- Documentar o processo é tão importante quanto codificar: um README claro transforma um script em projeto de portfólio.

---

## 🔮 Próximos passos

- Adicionar detecção de comportamento suspeito (ex.: monitorar número de arquivos modificados por segundo);
- Implementar envio de e-mail com criptografia TLS explícita;
- Criar testes automatizados para os scripts;
- Adicionar capturas de tela dos testes na pasta `/images`.

---

## ⚖️ Licença e uso

Este projeto é de uso exclusivamente educacional.

O autor não se responsabiliza pelo uso indevido do código. Ao utilizar este repositório, você concorda em fazê-lo apenas em ambientes controlados e com autorização.
