from django.contrib import admin
from .models import Auditoria, NumeroLoteria


@admin.register(NumeroLoteria)
class NumeroLoteriaAdmin(admin.ModelAdmin):
    list_display = (
        'numero',
        'fecha_sorteo',
        'estado',
        'premio',
        'creado_por',
        'fecha_creacion',
        'modificado_por',
        'fecha_modificacion',
    )
    search_fields = ('numero', 'premio')
    list_filter = ('estado', 'fecha_sorteo', 'fecha_creacion')
    readonly_fields = ('fecha_creacion', 'creado_por', 'fecha_modificacion', 'modificado_por')
    fieldsets = (
        ('Información del Número', {
            'fields': ('numero', 'fecha_sorteo', 'premio', 'estado')
        }),
        ('Auditoría', {
            'fields': ('creado_por', 'fecha_creacion', 'modificado_por', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        """Asigna automáticamente el usuario al crear o modificar."""
        if not change:
            obj.creado_por = request.user
        obj.modificado_por = request.user
        super().save_model(request, obj, form, change)


@admin.register(Auditoria)
class AuditoriaAdmin(admin.ModelAdmin):
    list_display = ('numero_loteria', 'accion', 'usuario', 'fecha')
    list_filter = ('accion', 'fecha')
    search_fields = ('numero_loteria__numero', 'usuario__username', 'observacion')
    readonly_fields = ('numero_loteria', 'accion', 'usuario', 'fecha', 'observacion')
    ordering = ('-fecha',)
