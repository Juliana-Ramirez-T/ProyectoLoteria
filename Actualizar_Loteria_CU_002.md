# CU-002: Actualizar Número de Lotería

## Nombre del caso de uso

Actualizar Número de Lotería

## Objetivo

Permitir al administrador modificar la información de un número de
lotería previamente registrado.

## Actor principal

Administrador

## Precondiciones

-   El administrador debe haber iniciado sesión.
-   El número de lotería debe existir en el sistema.

## Flujo básico

1.  El administrador accede a la opción **Listar Números de Lotería**.
2.  El sistema muestra los números de lotería registrados.
3.  El administrador selecciona la opción **Editar** de un número de
    lotería.
4.  El sistema muestra el formulario con la información actual.
5.  El administrador modifica la información deseada.
6.  El administrador selecciona la opción **Guardar Cambios**.
7.  El sistema valida los campos obligatorios.
8.  El sistema verifica que el nuevo número no se encuentre registrado
    por otro registro.
9.  El sistema actualiza la información en la base de datos.
10. El sistema muestra el mensaje: **"Número de lotería actualizado
    exitosamente".**

## Flujos alternos

### FA-1: Campos obligatorios vacíos

1.  El sistema detecta campos obligatorios sin diligenciar.
2.  El sistema resalta los campos faltantes.
3.  El administrador corrige la información.

### FA-2: Número de lotería duplicado

1.  El sistema detecta que el nuevo número ya existe.
2.  El sistema muestra el mensaje: **"El número de lotería ya se
    encuentra registrado".**
3.  El proceso finaliza sin realizar cambios.

### FA-3: Número de lotería no encontrado

1.  El sistema no encuentra el registro solicitado.
2.  El sistema muestra el mensaje: **"El número de lotería no existe".**

## Postcondiciones

-   La información del número de lotería queda actualizada.
-   Se registra la auditoría de modificación.

## Reglas de negocio

-   El número de lotería debe ser único.
-   Todos los campos obligatorios deben estar diligenciados.
