from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import redirect, render, get_object_or_404
from django.http import Http404

from .forms import NumeroLoteriaForm
from .models import Auditoria, NumeroLoteria


def index(request):
    return render(request, 'index.html')



def registrar_numero_loteria(request):
    """Vista para registrar un nuevo número de lotería (CU-001)."""
    if request.method == 'POST':
        form = NumeroLoteriaForm(request.POST)
        if form.is_valid():
            numero_loteria = form.save(commit=False)
            numero_loteria.creado_por = request.user
            numero_loteria.modificado_por = request.user
            numero_loteria.save()
            messages.success(request, 'Número de lotería registrado exitosamente.')
            return redirect('app_loteria:listar_numeros_loteria')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = NumeroLoteriaForm()

    return render(request, 'app_loteria/registro_loteria.html', {'form': form})



def listar_numeros_loteria(request):
    """Vista para listar todos los números de lotería registrados."""
    numeros = NumeroLoteria.objects.all()
    contexto = {
        'numeros': numeros,
    }
    return render(request, 'app_loteria/lista_numeros_loteria.html', contexto)



def editar_numero_loteria(request, id):
    """Vista para editar un número de lotería existente (CU-002)."""
    # Obtener el número de lotería o lanzar error 404
    numero_loteria = get_object_or_404(NumeroLoteria, pk=id)

    if request.method == 'POST':
        form = NumeroLoteriaForm(request.POST, instance=numero_loteria)
        if form.is_valid(): 
            obj = form.save(commit=False)
            obj.modificado_por = request.user
            obj.save()
            messages.success(request, 'Número de lotería actualizado exitosamente.')
            return redirect('app_loteria:listar_numeros_loteria')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = NumeroLoteriaForm(instance=numero_loteria)

    contexto = {
        'form': form,
        'numero_loteria': numero_loteria,
        'es_edicion': True,
    }
    return render(request, 'app_loteria/editar_numero_loteria.html', contexto)




def eliminar_numero_loteria(request, id):
    """Vista para confirmar y eliminar un número de lotería (CU-003)."""
    numero_loteria = get_object_or_404(NumeroLoteria, pk=id)

    if request.method == 'POST':
        Auditoria.objects.create(
            usuario=request.user,
            numero_loteria=numero_loteria,
            numero_texto=numero_loteria.numero,
            accion=Auditoria.ACCION_ELIMINACION,
            observacion=f'Eliminación confirmada por {request.user.get_username()}',
        )
        numero_loteria.delete()
        messages.success(request, 'Número de lotería eliminado exitosamente.')
        return redirect('app_loteria:listar_numeros_loteria')

    return render(
        request,
        'app_loteria/confirmar_eliminacion_loteria.html',
        {'numero_loteria': numero_loteria},
    )
