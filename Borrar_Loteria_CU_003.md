# <a name="cu-003-borrar-número-de-lotería"></a>CU-003: Borrar Número de Lotería
## <a name="nombre-del-caso-de-uso"></a>Nombre del caso de uso
Borrar Número de Lotería
## <a name="objetivo"></a>Objetivo
Permitir al administrador eliminar un número de lotería registrado.
## <a name="actor-principal"></a>Actor principal
Administrador
## <a name="precondiciones"></a>Precondiciones
- El administrador debe haber iniciado sesión.
- El número de lotería debe existir.
## <a name="flujo-básico"></a>Flujo básico
1. El administrador accede al listado de números de lotería.
1. Selecciona la opción **Eliminar**.
1. El sistema muestra la información del registro y solicita confirmación.
1. El administrador confirma la eliminación.
1. El sistema elimina el registro.
1. El sistema muestra el mensaje: **“Número de lotería eliminado exitosamente”.**
## <a name="flujos-alternos"></a>Flujos alternos
### <a name="fa-1-eliminación-cancelada"></a>FA-1: Eliminación cancelada
1. El administrador cancela la operación.
1. El sistema regresa al listado.
### <a name="fa-2-número-no-encontrado"></a>FA-2: Número no encontrado
1. El sistema no encuentra el registro.
1. Muestra el mensaje: **“El número de lotería no existe”.**
## <a name="postcondiciones"></a>Postcondiciones
- El número de lotería es eliminado del sistema.
## <a name="reglas-de-negocio"></a>Reglas de negocio
- Solo un administrador puede eliminar registros.
