
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:064E3B,50:15803D,100:22C55E&height=200&section=header&text=Chatbot%20IFB&fontSize=50&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38" width="100%"/>

# 🤖 Chatbot — Processo Seletivo IFB

### Sistema de Atendimento e Orientação Acadêmica

**Tecnologia • Educação • Automação • Inovação**

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&pause=1000&color=22C55E&center=true&vCenter=true&width=700&lines=Chatbot+de+Atendimento+Acad%C3%AAmico;Automatiza%C3%A7%C3%A3o+de+Informa%C3%A7%C3%B5es;Tecnologia+aplicada+%C3%A0+Educa%C3%A7%C3%A3o"/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

![API](https://img.shields.io/badge/API-JSON-009688?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Protótipo-22C55E?style=for-the-badge)
![WhatsApp](https://img.shields.io/badge/WhatsApp-Integração%20Futura-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)

---

[Sobre](#-sobre-o-projeto) •
[Funcionalidades](#-funcionalidades) •
[Tecnologias](#-tecnologias-utilizadas) •
[Arquitetura](#-arquitetura-do-sistema) •
[Instalação](#-instalação-e-execução) •
[Roadmap](#-roadmap) •
[Autoria](#-autoria)

</div>

---

## 📋 Sobre o projeto

O **Chatbot-IFB** é um protótipo acadêmico de atendimento automatizado, desenvolvido para auxiliar na disponibilização de informações relacionadas ao processo seletivo do Instituto Federal de Brasília (IFB).

A aplicação oferece uma interface conversacional integrada a um backend Django, permitindo que os usuários consultem informações previamente cadastradas por meio de um menu interativo.

O projeto busca facilitar o acesso às informações acadêmicas, reduzir dúvidas recorrentes e demonstrar a aplicação de tecnologias web na automação de serviços educacionais.

> [!IMPORTANT]
> Este projeto possui caráter acadêmico e experimental. Não representa um canal oficial de atendimento do Instituto Federal de Brasília.

---

## 🎯 Objetivos

- Automatizar o atendimento de dúvidas recorrentes.
- Facilitar o acesso às informações do processo seletivo.
- Centralizar conteúdos e orientações acadêmicas.
- Disponibilizar uma interface intuitiva e acessível.
- Permitir a atualização administrativa das informações.
- Aplicar boas práticas de desenvolvimento Full Stack.
- Preparar a evolução para futuros canais de atendimento.
- Promover a privacidade e a proteção dos dados.

---

## 🚀 Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 🤖 Chatbot Web | Interface de atendimento automatizado. |
| 📋 Menu Interativo | Navegação por opções numeradas de 1 a 9. |
| 💬 Respostas Automatizadas | Consulta de conteúdos previamente cadastrados. |
| 🔄 Navegação | Retorno ao menu principal por comando. |
| ⚙️ Painel Administrativo | Gerenciamento de conteúdos pelo Django Admin. |
| 📚 Fontes Oficiais | Associação das respostas às respectivas fontes. |
| 🔌 API JSON | Comunicação entre frontend e backend. |
| 🗄️ Banco de Dados | Persistência das informações com SQLite. |
| 📊 Logs | Registro de operações sem texto livre ou telefone. |
| 🧪 Testes | Testes automatizados com Django. |

---

## 🛠️ Tecnologias utilizadas

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,django,html,css,js,sqlite,powershell,git,github,vscode&perline=10"/>
</p>

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do backend. |
| Django | Framework de desenvolvimento web. |
| HTML5 | Estrutura da interface. |
| CSS3 | Estilização da aplicação. |
| JavaScript | Interatividade e comunicação com a API. |
| SQLite | Banco de dados relacional. |
| JSON | Formato de comunicação entre componentes. |
| Django Admin | Administração dos conteúdos. |
| PowerShell | Configuração do ambiente Windows. |
| Git e GitHub | Controle de versão. |
| Visual Studio Code | Ambiente de desenvolvimento. |

---

## 🏗️ Arquitetura do sistema

```mermaid
flowchart TD
    A[Usuário] --> B[Interface Web]
    B --> C[JavaScript]
    C --> D[API JSON]
    D --> E[Backend Django]
    E --> F[Processamento da Consulta]
    F --> G[(SQLite)]
    G --> F
    F --> H[Resposta]
    H --> B

    I[Administrador] --> J[Django Admin]
    J --> G

    E --> K[Registro de Logs]
```

A arquitetura funcional é organizada em camadas, separando a interface de atendimento, o processamento das consultas, a administração de conteúdo e a persistência dos dados.

---

## 🔄 Fluxo de atendimento

```mermaid
flowchart TD
    A[Início do Atendimento] --> B[Menu Principal]
    B --> C[Usuário seleciona uma opção]
    C --> D{Opção válida?}
    D -->|Sim| E[Consultar conteúdo cadastrado]
    D -->|Não| B
    E --> F[Apresentar resposta]
    F --> G[Apresentar fonte oficial]
    G --> H[Usuário digita menu]
    H --> B
```

O atendimento utiliza opções numeradas e respostas previamente cadastradas, permitindo maior controle sobre as informações apresentadas.

O diagrama representa conceitualmente o fluxo de atendimento.

---

## 💬 Funcionamento do chatbot

O usuário acessa a interface web e seleciona uma das opções disponíveis no menu.

O backend consulta o conteúdo correspondente no banco de dados e retorna a resposta cadastrada.

Para retornar ao menu principal, utilize:

```text
menu
```

As informações devem ser cadastradas e atualizadas com base em documentos e fontes oficiais.

> [!WARNING]
> O sistema não inventa prazos, contatos, regras de cotas ou informações institucionais.

---

## ⚙️ Pré-requisitos

Antes de executar o projeto, instale:

- Python.
- Git (opcional).
- Windows PowerShell.
- Visual Studio Code (recomendado).
- Navegador web atualizado.

---

## 💻 Instalação e execução

### 1. Configurar o ambiente virtual

Abra o terminal do VS Code na pasta principal do projeto.

```powershell
python -m venv .venv
```

### 2. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Acessar o backend

```powershell
cd backend
```

### 4. Criar as migrações

```powershell
..\.venv\Scripts\python.exe manage.py makemigrations chatbot
```

### 5. Configurar o banco de dados

```powershell
..\.venv\Scripts\python.exe manage.py migrate
```

### 6. Criar o administrador

```powershell
..\.venv\Scripts\python.exe manage.py createsuperuser
```

Informe o nome de usuário, e-mail e senha solicitados pelo Django.

### 7. Iniciar o servidor

```powershell
..\.venv\Scripts\python.exe manage.py runserver
```

---

## 🖥️ Ambiente de execução

| Serviço | Endereço |
|---|---|
| Chatbot Web | http://127.0.0.1:8000/ |
| Painel Administrativo | http://127.0.0.1:8000/admin/ |

<div align="center">

<a href="http://127.0.0.1:8000/">
  <img src="https://img.shields.io/badge/Acessar-Chatbot-15803D?style=for-the-badge&logo=googlechrome&logoColor=white"/>
</a>

<a href="http://127.0.0.1:8000/admin/">
  <img src="https://img.shields.io/badge/Painel-Administrativo-092E20?style=for-the-badge&logo=django&logoColor=white"/>
</a>

</div>

> [!NOTE]
> Os endereços acima funcionam somente quando o servidor local estiver em execução.

---

## ⚙️ Painel administrativo

O Django Admin permite gerenciar os conteúdos disponibilizados pelo chatbot.

### Configuração dos conteúdos

1. Acesse `/admin/`.
2. Entre com as credenciais do superusuário.
3. Localize a seção de conteúdos.
4. Cadastre as opções de 1 a 9.
5. Informe a resposta correspondente.
6. Adicione a fonte oficial da informação.
7. Salve o conteúdo.

O painel possibilita a atualização das respostas sem a necessidade de modificar diretamente o código-fonte.

---

## 🗄️ Banco de dados

O projeto utiliza SQLite integrado ao ORM do Django para armazenamento das informações.

### Organização conceitual dos dados

```mermaid
flowchart LR
    A[(SQLite)] --> B[Conteúdos]
    A --> C[Usuários Administrativos]
    A --> D[Logs]

    B --> E[Opção do Menu]
    B --> F[Resposta]
    B --> G[Fonte Oficial]
```

O diagrama representa os principais grupos de informações do sistema, não necessariamente os nomes físicos das tabelas.

### Regras de negócio

- Os conteúdos são associados às opções do menu.
- As respostas são previamente cadastradas.
- As informações devem possuir fontes oficiais.
- O gerenciamento dos conteúdos ocorre pelo painel administrativo.
- Os logs não armazenam texto livre ou números de telefone.

---

## 📡 Comunicação entre frontend e backend

A interface utiliza JavaScript para comunicação com o backend Django por meio de uma API JSON.

```mermaid
sequenceDiagram
    participant U as Usuário
    participant F as Frontend
    participant B as Backend Django
    participant D as SQLite

    U->>F: Seleciona opção
    F->>B: Envia consulta
    B->>D: Consulta conteúdo
    D-->>B: Retorna informações
    B-->>F: Resposta JSON
    F-->>U: Exibe resposta
```

A separação entre interface e processamento facilita a manutenção e a evolução da aplicação.

---

## 📱 Integração futura com WhatsApp

<div align="center">

<img src="https://img.shields.io/badge/WhatsApp-Cloud%20API-25D366?style=for-the-badge&logo=whatsapp&logoColor=white"/>

<img src="https://img.shields.io/badge/Meta-Developers-0467DF?style=for-the-badge&logo=meta&logoColor=white"/>

</div>

A integração com o WhatsApp Cloud API está prevista como uma etapa futura do projeto.

### Arquitetura proposta

```mermaid
flowchart LR
    A[Usuário WhatsApp] --> B[WhatsApp Cloud API]
    B --> C[Webhook HTTPS]
    C --> D[Validação de Assinatura]
    D --> E[Backend Django]
    E --> F[(Banco de Dados)]
    E --> B
    B --> A
```

### Requisitos para integração

- Configuração na plataforma Meta Developers.
- Credenciais de acesso à API.
- Número de telefone configurado.
- Webhook público com HTTPS.
- Validação de assinatura das requisições.
- Proteção das credenciais.
- Autorização institucional.
- Adequação às políticas da plataforma.

> [!IMPORTANT]
> A integração com o WhatsApp ainda não está implementada. O atendimento atual ocorre pela interface web.

---

## 🔐 Segurança e privacidade

O projeto considera práticas de proteção das informações e minimização da coleta de dados.

- Autenticação administrativa.
- Gerenciamento de conteúdos pelo Django Admin.
- Logs sem armazenamento de texto livre.
- Ausência de números de telefone nos logs.
- Utilização de fontes oficiais.
- Proteção das credenciais administrativas.

Antes da publicação em produção, devem ser realizadas revisões relacionadas à:

- Lei Geral de Proteção de Dados (LGPD).
- Política de retenção de logs.
- Configuração de HTTPS.
- Segurança das variáveis de ambiente.
- Permissões de acesso.
- Proteção do banco de dados.
- Atualização das dependências.

Nunca publique senhas, tokens ou chaves de acesso no GitHub.

---

## 🧪 Testes automatizados

Na pasta `backend`, execute:

```powershell
..\.venv\Scripts\python.exe manage.py test
```

Os testes automatizados auxiliam na identificação de falhas e na validação do comportamento da aplicação.

### Verificação do Django

```powershell
..\.venv\Scripts\python.exe manage.py check
```

### Validações recomendadas

| Verificação | Finalidade |
|---|---|
| Menu principal | Verificar as opções disponíveis. |
| Consulta de conteúdo | Validar as respostas cadastradas. |
| Retorno ao menu | Verificar o comando `menu`. |
| Administração | Validar o gerenciamento dos conteúdos. |
| API JSON | Verificar a comunicação entre componentes. |
| Logs | Confirmar a ausência de dados desnecessários. |
| Segurança | Revisar autenticação e configurações. |

---

## 🔧 Solução de problemas

| Problema | Solução |
|---|---|
| Python não reconhecido | Verifique a instalação e o PATH. |
| Django não encontrado | Instale as dependências do projeto. |
| manage.py não encontrado | Acesse a pasta `backend`. |
| Banco de dados indisponível | Execute as migrações. |
| Painel administrativo inacessível | Verifique as credenciais do superusuário. |
| Chatbot sem respostas | Confira os conteúdos cadastrados no admin. |
| Página não abre | Verifique se o servidor está em execução. |
| Porta 8000 ocupada | Utilize outra porta disponível. |

Para iniciar em uma porta alternativa:

```powershell
..\.venv\Scripts\python.exe manage.py runserver 8001
```

Acesse:

```text
http://127.0.0.1:8001/
```

---

## 📐 Decisões de projeto

- Utilização do Django para desenvolvimento do backend.
- SQLite para simplificar a execução local.
- Interface web desenvolvida com HTML, CSS e JavaScript.
- Comunicação entre componentes utilizando JSON.
- Administração de conteúdos pelo Django Admin.
- Atendimento baseado em opções predefinidas.
- Utilização de fontes oficiais para as respostas.
- Minimização dos dados armazenados nos logs.
- Evolução planejada para novos canais de atendimento.

---

## 📈 Roadmap

### Funcionalidades atuais

- [x] Interface web de atendimento.
- [x] Backend Django.
- [x] Menu interativo.
- [x] Respostas previamente cadastradas.
- [x] API JSON.
- [x] Banco de dados SQLite.
- [x] Painel administrativo.
- [x] Registro de logs.
- [x] Testes automatizados disponíveis.

### Melhorias futuras

- [ ] Integração com WhatsApp Cloud API.
- [ ] Implementação de webhook HTTPS.
- [ ] Migração do frontend para Angular.
- [ ] Migração do banco de dados para PostgreSQL.
- [ ] Orientações específicas sobre cotas.
- [ ] Revisão de segurança e LGPD.
- [ ] Validação institucional dos conteúdos.
- [ ] Implantação em ambiente de produção.
- [ ] Monitoramento da disponibilidade do serviço.

---

## 📊 Escopo do projeto

| Componente | Situação |
|---|---|
| Interface HTML/CSS/JS | Implementado |
| Backend Django | Implementado |
| API JSON | Implementado |
| Banco de dados SQLite | Implementado |
| Administração de conteúdo | Implementado |
| Registro de logs | Implementado |
| WhatsApp Cloud API | Planejado |
| Angular | Planejado |
| PostgreSQL | Planejado |
| Publicação em produção | Pendente |
| Homologação institucional | Pendente |

---

## ⚠️ Limitações

- Protótipo acadêmico não oficial.
- Atendimento dependente dos conteúdos cadastrados.
- Não possui integração ativa com WhatsApp.
- Não fornece orientação específica sobre cotas.
- Não garante disponibilidade contínua em ambiente local.
- Necessita de revisão de segurança antes da publicação.
- Não substitui os canais oficiais de atendimento do IFB.

---

## 🎓 Contexto acadêmico

**Instituto Federal de Brasília — IFB**

Projeto desenvolvido para aplicação de conhecimentos relacionados a:

- Desenvolvimento Full Stack.
- Engenharia de Software.
- Desenvolvimento de Sistemas Web.
- Banco de Dados.
- Integração de APIs.
- Automação de Atendimento.
- Segurança da Informação.
- Tecnologia aplicada à Educação.

---

## 👨‍💻 Autoria

<div align="center">

### Hallison Assunção

**Full Stack Developer | Cybersecurity | AI**

<a href="https://github.com/hallisonassuncao">
  <img src="https://img.shields.io/badge/GitHub-Hallison%20Assunção-181717?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<a href="https://www.ifb.edu.br/">
  <img src="https://img.shields.io/badge/Instituto%20Federal%20de%20Brasília-15803D?style=for-the-badge"/>
</a>

---

**Instituto Federal de Brasília — IFB**

Desenvolvido para fins acadêmicos e educacionais.

### 🤖 Tecnologia • Educação • Automação • Inovação

*Desenvolvendo soluções para conectar pessoas e informações.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:064E3B,50:15803D,100:22C55E&height=120&section=footer" width="100%"/>

</div>
