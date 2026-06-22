from django import forms
from .models import NumeroLoteria


class NumeroLoteriaForm(forms.ModelForm):
    class Meta:
        model = NumeroLoteria
        fields = ['numero', 'fecha_sorteo', 'premio', 'estado']
        labels = {
            'numero': 'Número de lotería',
            'fecha_sorteo': 'Fecha del sorteo',
            'premio': 'Premio',
            'estado': 'Estado',
        }
        help_texts = {
            'premio': 'Opcional. Añade el premio si aplica.',
            'estado': 'Selecciona el estado del número de lotería.',
        }
        widgets = {
            'numero': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'placeholder': 'Ej. 123456',
                }
            ),
            'fecha_sorteo': forms.DateInput(
                attrs={
                    'class': 'form-input',
                    'type': 'date',
                }
            ),
            'premio': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'placeholder': 'Ej. Primer premio',
                }
            ),
            'estado': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
        }

    def clean_numero(self):
        numero = self.cleaned_data.get('numero')
        if numero:
            # Excluir el registro actual al validar en edición
            queryset = NumeroLoteria.objects.filter(numero__iexact=numero)
            if self.instance.pk:
                queryset = queryset.exclude(pk=self.instance.pk)
            if queryset.exists():
                raise forms.ValidationError('El número de lotería ya se encuentra registrado.')
        return numero
