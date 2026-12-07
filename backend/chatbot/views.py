import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Conteudo, Interacao
TEMAS=['Editais','Cronogramas e prazos','Matrícula','Documentos','Reservas de vagas','Assistência estudantil','Campus','Estrutura organizacional','Outras dúvidas']
MENU='Olá! Bem-vindo ao protótipo do assistente IFB.\n'+ '\n'.join(f'{i}. {t}' for i,t in enumerate(TEMAS,1))
def responder(mensagem):
    m=mensagem.strip().lower()
    if m in ('oi','olá','ola','menu','0'): return MENU
    opcao=next((str(i) for i,t in enumerate(TEMAS,1) if m in (str(i),t.lower())),None)
    item=Conteudo.objects.filter(opcao=opcao).first() if opcao else None
    Interacao.objects.create(tema=opcao or 'desconhecido',encontrado=bool(item))
    if item: return item.resposta + ('\nFonte: '+item.fonte if item.fonte else '')
    return ('Informação institucional ainda não cadastrada. ' if opcao else 'Não encontrei uma resposta para essa dúvida. ')+ 'Consulte https://www.ifb.edu.br/ e digite menu para voltar.'
def home(request): return render(request,'chatbot/index.html',{'menu':MENU})
@require_POST
def chat(request):
    try:
        m=json.loads(request.body).get('mensagem','')
        if not isinstance(m,str) or not m.strip() or len(m)>1000: raise ValueError()
    except (ValueError,AttributeError): return JsonResponse({'erro':'Mensagem inválida'},status=400)
    return JsonResponse({'resposta':responder(m)})
