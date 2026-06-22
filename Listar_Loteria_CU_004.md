# <a name="cu-004-listar-números-de-lotería"></a>CU-004: Listar Números de Lotería
## <a name="nombre-del-caso-de-uso"></a>Nombre del caso de uso
Listar Números de Lotería
## <a name="objetivo"></a>Objetivo
Permitir al administrador consultar los números de lotería registrados.
## <a name="actor-principal"></a>Actor principal
Administrador
## <a name="precondiciones"></a>Precondiciones
- El administrador debe haber iniciado sesión.
## <a name="flujo-básico"></a>Flujo básico
1. El administrador accede a la opción **Listar Números de Lotería**.
1. El sistema consulta los registros almacenados.
1. El sistema muestra el listado de números de lotería.
1. El administrador puede seleccionar:
   - Registrar.
   - Editar.
   - Eliminar.
## <a name="flujos-alternos"></a>Flujos alternos
### <a name="fa-1-no-existen-registros"></a>FA-1: No existen registros
1. El sistema no encuentra números de lotería registrados.
1. El sistema muestra el mensaje: **“No existen números de lotería registrados”.**
## <a name="postcondiciones"></a>Postcondiciones
- El administrador visualiza el listado de números de lotería.
## <a name="reglas-de-negocio"></a>Reglas de negocio
- El listado debe mostrar únicamente registros existentes.
