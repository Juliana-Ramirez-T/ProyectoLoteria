# CU-001: Registrar Número de Lotería

## Nombre del caso de uso

Registrar Número de Lotería

## Objetivo

Permitir al administrador registrar un nuevo número de lotería en el
sistema, almacenando la información correspondiente para su posterior
consulta, actualización o eliminación.

## Actor principal

Administrador

## Precondiciones

-   El administrador debe haber iniciado sesión en el sistema.
-   El sistema debe estar disponible.
-   El número de lotería a registrar no debe existir previamente.

## Flujo básico

1.  El administrador accede a la opción **Registrar Número de Lotería**.

2.  El sistema muestra el formulario de registro.

3.  El administrador ingresa la información del número de lotería:

    -   Número de lotería.
    -   Fecha del sorteo.
    -   Premio (si aplica).
    -   Estado.

4.  El administrador selecciona la opción **Guardar**.

5.  El sistema valida que los campos obligatorios estén completos.

6.  El sistema verifica que el número de lotería no se encuentre
    registrado.

7.  El sistema almacena la información en la base de datos.

8.  El sistema muestra un mensaje de confirmación indicando que el
    número de lotería fue registrado exitosamente.

## Flujos alternos

### FA-1: Campos obligatorios vacíos

1.  El sistema detecta que existen campos obligatorios sin diligenciar.
2.  El sistema resalta los campos faltantes y solicita al administrador
    completar la información.

### FA-2: Número de lotería ya registrado

1.  El sistema encuentra un registro con el mismo número de lotería.
2.  El sistema muestra el mensaje: **"El número de lotería ya se
    encuentra registrado."**
3.  El proceso finaliza sin guardar la información.

## Postcondiciones

-   El nuevo número de lotería queda almacenado en la base de datos.
-   Se registra la información de auditoría (usuario y fecha de
    creación).

## Reglas de negocio

-   El número de lotería debe ser único.
-   Todos los campos obligatorios deben estar diligenciados.
-   La fecha del sorteo debe ser válida.
