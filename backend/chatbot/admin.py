from django.contrib import admin
from .models import Conteudo, Interacao
admin.site.register(Conteudo)
@admin.register(Interacao)
class InteracaoAdmin(admin.ModelAdmin):
    list_display=('tema','encontrado','data')
    readonly_fields=('tema','encontrado','data')
    def has_add_permission(self, request): return False
