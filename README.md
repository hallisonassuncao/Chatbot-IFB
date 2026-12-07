# Chatbot IFB — Campus São Sebastião
Protótipo acadêmico não oficial baseado no documento de requisitos fornecido.

## Executar no Windows (PowerShell)
Abra a pasta no VS Code e execute:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
cd backend
..\.venv\Scripts\python.exe manage.py makemigrations chatbot
..\.venv\Scripts\python.exe manage.py migrate
..\.venv\Scripts\python.exe manage.py createsuperuser
..\.venv\Scripts\python.exe manage.py runserver
```
Acesse http://127.0.0.1:8000/ e http://127.0.0.1:8000/admin/ para cadastrar Conteudos com opções 1 a 9, resposta e fonte oficial. Digite menu para retornar. Não foram inventados prazos, contatos ou regras de cotas.

## Testes
Na pasta backend: `..\.venv\Scripts\python.exe manage.py test`

## Escopo e pendências
Interface HTML/CSS/JS, Django, API JSON, SQLite, administração de conteúdo e logs sem texto livre ou telefone. O WhatsApp Cloud API, Angular, PostgreSQL, orientação específica de cotas e publicação em produção são etapas futuras. A integração exige credenciais Meta, webhook HTTPS com validação de assinatura e autorização institucional. Antes de publicar, revisar segurança, LGPD, retenção dos logs e conteúdo oficial. O ambiente local não garante disponibilidade contínua.
