
# 🤖 Chatbot — Processo Seletivo IFB

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![JSON](https://img.shields.io/badge/API-JSON-009688?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Protótipo-15803D?style=for-the-badge)

## 📋 Sobre o projeto

Sistema de atendimento automatizado desenvolvido para auxiliar na disponibilização de informações relacionadas ao processo seletivo do Instituto Federal de Brasília (IFB).

A aplicação utiliza uma arquitetura Full Stack com Python, Django, JavaScript e SQLite, disponibilizando uma interface conversacional integrada a uma API JSON.

O sistema permite consultar informações previamente cadastradas, navegar por opções de atendimento e administrar conteúdos por meio do Django Admin.

> [!IMPORTANT]
> Este projeto é um protótipo acadêmico não oficial, desenvolvido com base no documento de requisitos fornecido. Não representa um canal oficial de atendimento do IFB.

---

## 🎯 Objetivos

- Automatizar o atendimento de dúvidas recorrentes.
- Facilitar o acesso às informações do processo seletivo.
- Centralizar conteúdos e orientações acadêmicas.
- Disponibilizar uma interface de atendimento intuitiva.
- Permitir o gerenciamento administrativo das informações.
- Integrar frontend, backend e banco de dados.
- Aplicar boas práticas de desenvolvimento de software.
- Preparar o sistema para futuras integrações.

---

## 🚀 Funcionalidades

- Interface web de atendimento automatizado.
- Menu interativo com opções de 1 a 9.
- Consulta de conteúdos previamente cadastrados.
- Exibição de respostas e respectivas fontes oficiais.
- Retorno ao menu principal.
- Administração de conteúdos pelo Django Admin.
- Autenticação administrativa.
- Comunicação por meio de API JSON.
- Persistência de dados com SQLite.
- Registro de logs sem texto livre ou telefone.
- Testes automatizados.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do backend |
| Django | Framework de desenvolvimento web |
| JavaScript | Interatividade da aplicação |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização da aplicação |
| SQLite | Banco de dados relacional |
| JSON | Comunicação entre frontend e backend |
| Django Admin | Administração dos conteúdos |
| PowerShell | Configuração e execução do ambiente |
| Git e GitHub | Controle de versão |

---

## 📂 Estrutura do projeto

Principais arquivos e diretórios identificados nas instruções de execução:

```text
chatbot-ifb/
│
├── backend/
│   ├── chatbot/
│   └── manage.py
│
├── .venv/
├── requirements.txt
└── README.md
```

O diretório `.venv` é criado durante a configuração do ambiente virtual e não deve ser versionado.

---

## ⚙️ Pré-requisitos

Antes de executar o projeto, instale:

- Python em versão compatível com as dependências.
- Git (opcional).
- Windows PowerShell.
- Visual Studio Code (recomendado).
- Navegador web atualizado.

---

## 💻 Instalação e execução

### 1. Configurar o ambiente virtual — Windows

Abra o terminal na pasta principal do projeto.

Crie o ambiente virtual:

```powershell
python -m venv .venv
```

Instale as dependências:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Acesse o diretório do backend:

```powershell
cd backend
```

Crie as migrações:

```powershell
..\.venv\Scripts\python.exe manage.py makemigrations chatbot
```

Execute as migrações:

```powershell
..\.venv\Scripts\python.exe manage.py migrate
```

Crie o usuário administrador:

```powershell
..\.venv\Scripts\python.exe manage.py createsuperuser
```

Inicie o servidor:

```powershell
..\.venv\Scripts\python.exe manage.py runserver
```

Sistema disponível em:

http://127.0.0.1:8000/

---

## 🖥️ Ambiente de execução

| Serviço | Endereço |
|---|---|
| Chatbot Web | http://127.0.0.1:8000/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

> [!IMPORTANT]
> O servidor Django deve permanecer em execução durante a utilização da aplicação.

---

## 💬 Funcionamento do chatbot

O atendimento é realizado por meio de um menu interativo com opções numeradas de 1 a 9.

O usuário seleciona uma opção e o sistema consulta o conteúdo correspondente no banco de dados, apresentando a resposta previamente cadastrada e sua fonte oficial.

Para retornar ao menu principal, digite:

```text
menu
```

### Fluxo de atendimento

```mermaid
flowchart TD
    A[Início do atendimento] --> B[Menu principal]
    B --> C[Selecionar opção]
    C --> D{Opção válida?}
    D -->|Sim| E[Consultar conteúdo]
    D -->|Não| B
    E --> F[Apresentar resposta]
    F --> G[Apresentar fonte oficial]
    G --> H[Digitar menu]
    H --> B
```

O diagrama representa conceitualmente o fluxo de atendimento.

---

## ⚙️ Administração de conteúdos

O sistema utiliza o Django Admin para gerenciamento das informações disponibilizadas pelo chatbot.

Acesse:

http://127.0.0.1:8000/admin/

### Cadastro de conteúdos

1. Entre com as credenciais do administrador.
2. Acesse a seção de conteúdos.
3. Cadastre uma opção entre 1 e 9.
4. Informe a resposta correspondente.
5. Adicione a fonte oficial da informação.
6. Salve o registro.

### Informações cadastradas

| Informação | Descrição |
|---|---|
| Opção | Identificador da opção do menu |
| Resposta | Conteúdo apresentado ao usuário |
| Fonte oficial | Referência utilizada para a informação |

O gerenciamento administrativo permite atualizar as respostas sem modificar diretamente o código-fonte.

> [!WARNING]
> Não devem ser cadastrados prazos, contatos, regras de cotas ou informações institucionais sem confirmação em fontes oficiais.

---

## 📡 Comunicação entre frontend e backend

A aplicação utiliza JavaScript para comunicação com o backend Django por meio de uma API JSON.

### Fluxo de comunicação

```mermaid
sequenceDiagram
    participant U as Usuário
    participant F as Frontend
    participant B as Django
    participant D as SQLite

    U->>F: Seleciona uma opção
    F->>B: Envia requisição
    B->>D: Consulta conteúdo
    D-->>B: Retorna informações
    B-->>F: Resposta JSON
    F-->>U: Exibe resposta
```

A comunicação entre os componentes permite separar a interface de atendimento das regras de processamento e persistência dos dados.

---

## 🗄️ Banco de dados

O projeto utiliza SQLite integrado ao ORM do Django.

### Organização conceitual dos dados

```mermaid
flowchart LR
    A[(SQLite)] --> B[Conteúdos]
    A --> C[Usuários administrativos]
    A --> D[Logs]

    B --> E[Opção]
    B --> F[Resposta]
    B --> G[Fonte oficial]
```

### Regras de negócio

- Os conteúdos são associados às opções do menu.
- As respostas são previamente cadastradas.
- As informações devem possuir fontes oficiais.
- O gerenciamento dos conteúdos ocorre pelo painel administrativo.
- Os logs não armazenam texto livre ou números de telefone.
- O sistema não inventa informações institucionais.

O diagrama representa a organização conceitual dos dados, não os nomes físicos das tabelas.

---

## 🏗️ Arquitetura do sistema

```mermaid
flowchart LR
    A[Usuário] --> B[Frontend HTML CSS JS]
    B --> C[API JSON]
    C --> D[Backend Django]
    D --> E[ORM Django]
    E --> F[(SQLite)]

    G[Administrador] --> H[Django Admin]
    H --> E

    D --> I[Registro de Logs]
```

A aplicação utiliza separação de responsabilidades entre interface, processamento das consultas, administração de conteúdos e persistência de dados.

---

## 📱 Integração futura com WhatsApp

![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)
![Meta](https://img.shields.io/badge/Meta-0467DF?style=for-the-badge&logo=meta&logoColor=white)

A integração com o WhatsApp Cloud API está prevista como uma etapa futura do projeto.

### Arquitetura proposta

```mermaid
flowchart LR
    A[Usuário WhatsApp] --> B[WhatsApp Cloud API]
    B --> C[Webhook HTTPS]
    C --> D[Validação de assinatura]
    D --> E[Backend Django]
    E --> F[(Banco de dados)]
    E --> B
    B --> A
```

### Requisitos para integração

- Configuração na plataforma Meta Developers.
- Credenciais de acesso à API.
- Número de telefone configurado.
- Webhook público com HTTPS.
- Validação de assinatura das requisições.
- Proteção dos tokens de acesso.
- Autorização institucional.
- Adequação às políticas da plataforma.

> [!NOTE]
> A integração com o WhatsApp não faz parte da implementação atual. O atendimento é realizado exclusivamente pela interface web.

---

## 🧪 Testes automatizados

Na pasta `backend`, execute:

```powershell
..\.venv\Scripts\python.exe manage.py test
```

Os testes auxiliam na validação das funcionalidades e do comportamento da aplicação.

### Verificação do sistema

```powershell
..\.venv\Scripts\python.exe manage.py check
```

### Validações recomendadas

| Componente | Finalidade |
|---|---|
| Menu principal | Verificar a navegação |
| Conteúdos | Validar as respostas cadastradas |
| API JSON | Verificar a comunicação |
| Banco de dados | Validar a persistência |
| Django Admin | Verificar a administração |
| Logs | Verificar a minimização dos dados |

---

## 🔐 Segurança e privacidade

O projeto adota a minimização dos dados registrados nos logs, evitando o armazenamento de texto livre e números de telefone.

Antes da implantação em produção, devem ser avaliados:

- Segurança das credenciais administrativas.
- Configuração de HTTPS.
- Proteção das chaves e tokens de acesso.
- Controle de permissões.
- Política de retenção dos logs.
- Atualização das dependências.
- Backup do banco de dados.
- Adequação à Lei Geral de Proteção de Dados (LGPD).
- Validação dos conteúdos institucionais.

Senhas, tokens, arquivos de ambiente e chaves de acesso não devem ser publicados no GitHub.

---

## 🔧 Solução de problemas

| Problema | Solução |
|---|---|
| Python não encontrado | Verifique a instalação e o PATH |
| Django não encontrado | Instale as dependências |
| manage.py não encontrado | Acesse a pasta backend |
| Banco de dados indisponível | Execute as migrações |
| Chatbot sem respostas | Cadastre os conteúdos no Django Admin |
| Admin inacessível | Verifique as credenciais administrativas |
| Página não abre | Verifique se o servidor está em execução |
| Porta 8000 ocupada | Utilize outra porta disponível |

Para iniciar o servidor em outra porta:

```powershell
..\.venv\Scripts\python.exe manage.py runserver 8001
```

Acesse:

http://127.0.0.1:8001/

---

## 📐 Decisões de projeto

- Utilização do Django para desenvolvimento do backend.
- SQLite para facilitar a execução local.
- ORM do Django para gerenciamento dos dados.
- Interface desenvolvida com HTML, CSS e JavaScript.
- Comunicação entre componentes utilizando JSON.
- Administração centralizada pelo Django Admin.
- Atendimento baseado em opções predefinidas.
- Respostas vinculadas a fontes oficiais.
- Minimização dos dados armazenados nos logs.
- Evolução planejada para novos canais de atendimento.

---

## 📊 Escopo do projeto

| Componente | Situação |
|---|---|
| Interface HTML/CSS/JS | Implementado |
| Backend Django | Implementado |
| API JSON | Implementado |
| SQLite | Implementado |
| Administração de conteúdos | Implementado |
| Registro de logs | Implementado |
| WhatsApp Cloud API | Planejado |
| Angular | Planejado |
| PostgreSQL | Planejado |
| Orientações específicas de cotas | Pendente |
| Implantação em produção | Pendente |
| Homologação institucional | Pendente |

---

## 📈 Melhorias futuras

- Integração com WhatsApp Cloud API.
- Implementação de webhook HTTPS.
- Desenvolvimento do frontend com Angular.
- Migração do banco de dados para PostgreSQL.
- Ampliação das opções de atendimento.
- Orientações específicas sobre cotas.
- Aprimoramento da acessibilidade.
- Monitoramento da disponibilidade do serviço.
- Containerização com Docker.
- Implantação em ambiente de produção.

Essas funcionalidades representam possibilidades de evolução e não fazem parte do escopo atual.

---

## ⚠️ Limitações

- Protótipo acadêmico não oficial.
- Dependência dos conteúdos previamente cadastrados.
- Ausência de integração ativa com WhatsApp.
- Ausência de orientação específica sobre cotas.
- Necessidade de revisão de segurança e privacidade.
- Disponibilidade limitada ao ambiente de execução.
- Ausência de homologação institucional.

O sistema não substitui os canais oficiais de atendimento do Instituto Federal de Brasília.

---

## 👨‍💻 Autoria

- **Autor:** Hallison Assunção
- **Projeto:** Chatbot do Processo Seletivo
- **Área:** Desenvolvimento de Software Full Stack
- **Instituição:** Instituto Federal de Brasília (IFB)

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/hallisonassuncao)

---

<p align="center">
  <strong>Instituto Federal de Brasília — IFB</strong>
</p>

<p align="center">
  Desenvolvido para fins acadêmicos e educacionais.
</p>

<p align="center">
  🤖 Tecnologia, inovação e automação do atendimento acadêmico.
</p>
