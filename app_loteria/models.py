from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class NumeroLoteria(models.Model):
    ESTADO_PENDIENTE = 'pendiente'
    ESTADO_ACTIVO = 'activo'
    ESTADO_CERRADO = 'cerrado'

    ESTADO_CHOICES = [
        (ESTADO_PENDIENTE, 'Pendiente'),
        (ESTADO_ACTIVO, 'Activo'),
        (ESTADO_CERRADO, 'Cerrado'),
    ]

    numero = models.CharField('Número de lotería', max_length=20, unique=True)
    fecha_sorteo = models.DateField('Fecha del sorteo')
    premio = models.CharField('Premio', max_length=100, blank=True, null=True)
    estado = models.CharField('Estado', max_length=20, choices=ESTADO_CHOICES)
    creado_por = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Creado por',
        related_name='numeros_loteria_creados',
    )
    fecha_creacion = models.DateTimeField('Fecha de creación', auto_now_add=True)
    modificado_por = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Modificado por',
        related_name='numeros_loteria_modificados',
    )
    fecha_modificacion = models.DateTimeField('Fecha de modificación', auto_now=True)

    class Meta:
        verbose_name = 'Número de lotería'
        verbose_name_plural = 'Números de lotería'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f'{self.numero} - {self.fecha_sorteo}'

    def clean(self):
        if self.numero and NumeroLoteria.objects.exclude(pk=self.pk).filter(numero__iexact=self.numero).exists():
            raise ValidationError({'numero': _('El número de lotería ya se encuentra registrado.')})


class Auditoria(models.Model):
    ACCION_ELIMINACION = 'eliminacion'
    ACCION_CREACION = 'creacion'
    ACCION_ACTUALIZACION = 'actualizacion'

    ACCION_CHOICES = [
        (ACCION_CREACION, 'Creación'),
        (ACCION_ACTUALIZACION, 'Actualización'),
        (ACCION_ELIMINACION, 'Eliminación'),
    ]

    usuario = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Usuario',
        related_name='auditorias',
    )
    numero_loteria = models.ForeignKey(
        NumeroLoteria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Número de lotería',
        related_name='auditorias',
    )
    numero_texto = models.CharField('Número registrado', max_length=20, blank=True, null=True)
    accion = models.CharField('Acción', max_length=20, choices=ACCION_CHOICES)
    observacion = models.TextField('Observación', blank=True, null=True)
    fecha = models.DateTimeField('Fecha de acción', auto_now_add=True)

    class Meta:
        verbose_name = 'Auditoría'
        verbose_name_plural = 'Auditorías'
        ordering = ['-fecha']

    def __str__(self):
        usuario = self.usuario.get_username() if self.usuario else 'Sistema'
        numero = self.numero_loteria.numero if self.numero_loteria else self.numero_texto or 'Sin número'
        return f'{self.get_accion_display()} de {numero} por {usuario}'
