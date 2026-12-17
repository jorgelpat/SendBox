
# SendBox - Estado actual del desarrollo

## 1. Propósito

Este documento describe el estado técnico
actual del proyecto SendBox.

Su finalidad es permitir que el desarrollo
pueda retomarse sin perder el conocimiento
sobre las funcionalidades existentes,
las decisiones adoptadas y los pendientes.

Debe permitir identificar:

- Qué está diseñado.
- Qué está implementado.
- Qué está parcialmente implementado.
- Qué ha sido probado.
- Qué está integrado.
- Qué falta desarrollar.
- Qué necesita verificarse.
- Desde dónde debe retomarse el trabajo.

Este documento representa una fotografía
del estado del proyecto.

No sustituye el código fuente.

## 2. Fecha y fuentes de referencia

Fecha de revisión técnica: 2026-12-09.

Fecha de validación documental: 2026-12-10.

Fuentes utilizadas:

- SendBox_backend.zip.
- SendBox_testing.zip.
- schema.sql.
- seed.sql.
- Inventario de archivos registrados en Git.
- Resultado de git status.
- Resultado de git log.
- Conversaciones de desarrollo.
- Documentación persistente de SendBox.
- Resultados de las pruebas de validación
  del contexto persistente del 2026-12-10.

La revisión del backend corresponde
a una inspección estática del código.

No se ejecutó la aplicación durante
la elaboración de este documento.

Tampoco se ejecutaron las pruebas
ni se verificó la conexión local.

## 3. Clasificación de estados

DISEÑADA:
    Existe una definición funcional
    o técnica de la característica.

IMPLEMENTADA:
    Existe código que desarrolla
    el comportamiento correspondiente.

PARCIAL:
    Existe código, pero todavía
    faltan componentes o comportamientos.

PROBADA:
    Existen resultados satisfactorios
    de pruebas identificadas.

INTEGRADA:
    La funcionalidad opera junto
    con los componentes correspondientes.

PENDIENTE:
    Falta desarrollar la funcionalidad.

POR VERIFICAR:
    No existe evidencia suficiente
    para establecer su estado definitivo.

BLOQUEADA:
    Existe un impedimento identificado
    que impide continuar.

PLANIFICADA:
    Se contempla su desarrollo
    en una etapa posterior.

Una funcionalidad implementada
no debe considerarse automáticamente
probada o integrada.

## 4. Estado del repositorio Git

Verificación del 2026-12-10:

- Rama activa: feature/backend-fastapi.
- HEAD: 8d3a0be (contexto persistente integrado).
- Commit funcional: f8b218d.
- Árbol de trabajo limpio en la verificación.
- Publicación en origin/feature/backend-fastapi confirmada por el desarrollador.
- docs/project-context apuntaba a 8d3a0be en el log compartido.

Verificación histórica del 2026-12-10. Versionamiento y publicación posteriores de F05-04 confirmados por el desarrollador; hash del nuevo commit no consignado. Esta actualización documental queda pendiente de commit y sincronización.

## 5. Historial reciente de Git

| Commit | Descripción |
|---|---|
| 8d3a0be | Incorporación del contexto persistente |
| f8b218d | Modelos ORM de sesiones y refresh tokens |
| 22d2cbe | Esquema PostgreSQL y script seed |
| 8e1363f | Pruebas de revocación de JWT |
| ff64f52 | Adaptación de pruebas al versionamiento JWT |
| ff40f2f | Revocación por cambios confidenciales |
| 4030858 | Revocación por desactivación de cuenta |
| 3ecad02 | Revocación por cambio y reset de contraseña |
| f3ad212 | Validación de versiones JWT |
| 96071c4 | Incorporación de token_version |
| 8123da2 | Pruebas de restablecimiento administrativo |

Las descripciones anteriores resumen
los mensajes de los commits.

La existencia de un commit no demuestra
por sí sola que todas las pruebas
se hayan ejecutado satisfactoriamente.

## 6. Estado general del proyecto

| Componente | Estado |
|---|---|
| Análisis y diseño | Base desarrollada |
| Requerimientos | Base desarrollada |
| Reglas de negocio | Documentadas |
| Arquitectura | Diseñada |
| Frontend web | Base desarrollada |
| Aplicación móvil | Base desarrollada |
| PostgreSQL | Esquema desarrollado |
| FastAPI | Base implementada |
| Modelos ORM | Implementación parcial |
| Administración de usuarios | Implementada |
| Autenticación JWT | Implementada |
| Versionamiento JWT | Implementado |
| Autorización mediante roles | Implementada |
| Autorización mediante permisos | Pendiente de evaluación |
| Sesiones de autenticación | Parcial |
| Refresh tokens | Parcial |
| Gestión de clientes | Parcial a nivel de datos |
| Gestión de direcciones | Diseñada |
| Gestión de mensajeros | Parcial |
| Gestión de domicilios | Parcial a nivel de datos |
| Asignaciones | Parcial |
| Evidencias fotográficas | Diseñada |
| Lista de espera | Planificada |
| Integración de frontends | Por verificar |
| Pruebas integrales | Pendientes |
| Despliegue con Nginx | Planificado |
| Portafolio profesional | Planificado |

No se establece un porcentaje
de desarrollo funcional del proyecto.

## 7. Entorno de desarrollo

Entorno utilizado históricamente:

- Windows 11.
- Visual Studio Code.
- PowerShell.
- Python 3.13.
- Entorno virtual .venv.
- PostgreSQL.
- Node.js.
- npm.
- Git.
- GitHub.

Backend:

    backend/

Entorno virtual:

    backend/.venv/

Dependencias:

    backend/requirements.txt

La versión efectiva de las herramientas
debe comprobarse cuando sea necesario.

Durante la revisión de Git,
el entorno virtual estaba activo.

## 8. Estructura actual del backend

    backend/
    ├── app/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── database.py
    │   ├── dependencies.py
    │   ├── core/
    │   │   ├── __init__.py
    │   │   ├── jwt.py
    │   │   └── security.py
    │   ├── models/
    │   │   ├── __init__.py
    │   │   ├── assignment.py
    │   │   ├── auth_session.py
    │   │   ├── client.py
    │   │   ├── courier.py
    │   │   ├── refresh_token.py
    │   │   ├── role.py
    │   │   ├── shipment.py
    │   │   ├── shipment_status_history.py
    │   │   ├── user.py
    │   │   ├── user_profile.py
    │   │   └── user_role.py
    │   ├── routers/
    │   │   ├── __init__.py
    │   │   ├── auth.py
    │   │   └── users.py
    │   ├── schemas/
    │   │   ├── __init__.py
    │   │   ├── auth.py
    │   │   ├── user.py
    │   │   └── user_profile.py
    │   └── services/
    │       ├── __init__.py
    │       ├── assignment_service.py
    │       ├── auth_service.py
    │       ├── auth_session_service.py
    │       └── user_service.py
    ├── database/
    │   ├── schema.sql
    │   └── seed.sql
    ├── requirements.txt
    └── test_*.py

La carpeta app contiene:

- 11 modelos ORM.
- 13 clases de esquemas Pydantic en el inventario original; actualizado el módulo de autenticación durante la ampliación de sus esquemas (recuento total pendiente de verificar).
- 2 módulos de routers funcionales.
- 4 módulos de servicios funcionales.
- 2 módulos principales de seguridad.
- 1 módulo de dependencias.
- 1 módulo de configuración de PostgreSQL.

Existen 17 archivos de pruebas
registrados en el backend.

## 9. Estado del frontend web

Estado: BASE DESARROLLADA.

Tecnologías:

- React.
- Vite.

Existe una implementación inicial
de las interfaces administrativas.

Históricamente se trabajó en:

    feature/frontend-web

Posteriormente se integraron
los frontends mediante:

    integration/frontend

La integración de ramas fue realizada
antes de continuar con el backend.

Pendientes de verificar:

- Estructura actual del frontend.
- Inventario de pantallas.
- Componentes reutilizables.
- Navegación.
- Datos simulados.
- Consumo de endpoints.
- Gestión de credenciales.
- Manejo de errores.
- Integración con FastAPI.

El código del frontend web
no formó parte de la revisión actual.

No considerar completada su integración
sin comprobar el funcionamiento real.

## 10. Estado de la aplicación móvil

Estado: BASE DESARROLLADA.

Tecnologías:

- React Native.
- Expo.

Existe una implementación inicial
de las interfaces del mensajero.

Históricamente se trabajó en:

    feature/frontend-mobile

La aplicación fue desarrollada
para visualizarse y probarse
mediante el entorno Expo.

Pendientes de verificar:

- Estructura actual.
- Pantallas implementadas.
- Navegación.
- Datos simulados.
- Integración con FastAPI.
- Gestión segura de credenciales.
- Acceso a la cámara.
- Carga de evidencias.
- Compilación instalable.

El código de la aplicación móvil
no formó parte de la revisión actual.

## 11. Estado de PostgreSQL

Estado: ESQUEMA DESARROLLADO.

Archivos:

    backend/database/schema.sql
    backend/database/seed.sql

El esquema revisado contiene:

- 15 tablas.
- 15 claves primarias.
- 18 claves foráneas.
- 3 tipos ENUM.
- Restricciones de integridad.
- Índices.
- Relaciones entre entidades.

El seed contiene:

- 3 roles.
- 19 permisos.
- 34 asociaciones entre roles y permisos.

No contiene usuarios reales.

La estructura de PostgreSQL contempla
las principales entidades operativas
y de autenticación.

Pendientes:

- Verificar el esquema efectivo
  de las bases de datos locales.
- Completar los modelos ORM requeridos.
- Revisar restricciones de un único rol.
- Definir actualización de updated_at.
- Revisar la estrategia de migraciones.
- Mantener la coherencia entre
  PostgreSQL, ORM y Pydantic.

Documento relacionado:

DATABASE.md.

## 12. Estado de los modelos ORM

Se identificaron 11 modelos ORM.

| Tabla | Modelo | Estado |
|---|---|---|
| users | User | IMPLEMENTADO |
| user_profiles | UserProfile | IMPLEMENTADO |
| roles | Role | IMPLEMENTADO |
| user_roles | UserRole | IMPLEMENTADO |
| permissions | No identificado | PENDIENTE |
| roles_permissions | No identificado | PENDIENTE |
| clients | Client | IMPLEMENTADO |
| addresses | No identificado | PENDIENTE |
| couriers | Courier | IMPLEMENTADO |
| shipments | Shipment | IMPLEMENTADO |
| assignments | Assignment | IMPLEMENTADO |
| shipment_status_history | ShipmentStatusHistory | IMPLEMENTADO |
| shipment_evidences | No identificado | PENDIENTE |
| auth_sessions | AuthSession | IMPLEMENTADO |
| refresh_tokens | RefreshToken | IMPLEMENTADO |

La existencia de un modelo ORM
no implica que existan servicios
o endpoints para utilizarlo.

No es obligatorio implementar
inmediatamente todos los modelos faltantes.

Deben incorporarse conforme sean
requeridos por las funcionalidades.

## 13. Estado de los esquemas Pydantic

Se identificaron 13 clases en la revisión original. La actualización de autenticación amplió los esquemas de autenticación; el inventario exacto debe contrastarse con el código vigente.

### 13.1. schemas/auth.py

- LoginRequest.
- LoginResponse.
- ChangePasswordRequest.

LoginRequest contiene:

- numero_documento.
- password.

LoginResponse contiene:

- access_token.
- token_type.
- must_change_password.

token_type utiliza bearer
como valor predeterminado.

ChangePasswordRequest contiene:

- current_password.
- new_password.

La contraseña nueva debe tener
entre 12 y 128 caracteres.

Actualización de autenticación: esquemas de autenticación ampliados y validados mediante test_auth_schemas.py. La descripción anterior corresponde al contrato previo; consultar app/schemas/auth.py para los campos vigentes.

### 13.2. schemas/user.py

- UserResponse.
- UserCreate.
- UserCreateResponse.
- UserDetailResponse.
- UserStatusUpdate.
- UserPasswordResetResponse.
- UserPasswordResetRequest.

UserCreate permite los roles:

- ADMIN.
- OPERADOR.
- MENSAJERO.

UserPasswordResetRequest utiliza
SecretStr para representar
la contraseña del administrador.

### 13.3. schemas/user_profile.py

- UserProfileCreate.
- UserProfileResponse.
- UserProfileUpdate.

El correo electrónico utiliza EmailStr.

El correo se normaliza mediante:

    value.strip().lower()

UserProfileUpdate permite
actualizaciones parciales.

El correo puede omitirse,
pero no puede enviarse como NULL.

email_verified aparece en la respuesta,
pero no como campo editable
de los esquemas de creación
y actualización.

### 13.4. Inconsistencias identificadas

UserProfileCreate permite documentos
de hasta 30 caracteres.

PostgreSQL establece un máximo
de 20 caracteres.

También deben revisarse las longitudes
permitidas durante la actualización
de perfiles.

Estas inconsistencias deben registrarse
en KNOWN_ISSUES.md.

## 14. Inventario de endpoints

Se identificaron 14 operaciones HTTP
definidas explícitamente en el código.

No se incluyen las rutas automáticas
de documentación de FastAPI.

### 14.1. Endpoint principal

| Método | Ruta | Acceso |
|---|---|---|
| GET | / | Público |

Devuelve un mensaje de bienvenida.

### 14.2. Autenticación

| Método | Ruta | Acceso |
|---|---|---|
| POST | /auth/login | Público |
| GET | /auth/me | Autenticado |
| POST | /auth/change-password | Autenticado |
| GET | /auth/test-protected | Contraseña cambiada |
| GET | /auth/test-operator | OPERADOR o ADMIN |
| GET | /auth/test-courier | MENSAJERO |
| GET | /auth/test-admin | ADMIN |

Las cuatro rutas test-* se utilizan
para comprobar autenticación
y autorización.

Deberá evaluarse su permanencia
antes del despliegue definitivo.

### 14.3. Administración de usuarios

| Método | Ruta | Acceso |
|---|---|---|
| GET | /users/ | ADMIN, OPERADOR |
| POST | /users/ | ADMIN |
| GET | /users/{user_id} | ADMIN, OPERADOR |
| PATCH | /users/{user_id} | ADMIN |
| PATCH | /users/{user_id}/status | ADMIN |
| POST | /users/{user_id}/reset-password | ADMIN |

Los endpoints administrativos
utilizan require_roles.

require_roles exige autenticación
y cambio obligatorio de contraseña
completado.

### 14.4. Endpoints no identificados

No se identificaron endpoints para:

- Renovación de credenciales.
- Cierre de sesión.
- Consulta de sesiones.
- Revocación individual de sesiones.
- Gestión de clientes.
- Gestión de direcciones.
- Gestión operativa de mensajeros.
- Gestión de domicilios.
- Asignación de domicilios.
- Recogida.
- Entrega.
- Cancelación.
- Evidencias fotográficas.
- Lista de espera.

Estas funcionalidades deberán
desarrollarse según ROADMAP.md.

## 15. Inventario de servicios

### 15.1. auth_service.py

Funciones existentes:

    authenticate_user()
    change_password()

authenticate_user:

- Busca al usuario por documento.
- Consulta el perfil asociado.
- Comprueba la contraseña.
- Comprueba el estado activo.
- Devuelve el usuario autenticado.

change_password:

- Conserva la versión inicial.
- Bloquea el registro del usuario.
- Verifica nuevamente su estado.
- Comprueba token_version.
- Comprueba la contraseña actual.
- Impide reutilizar la contraseña.
- Genera un nuevo hash.
- Desactiva must_change_password.
- Incrementa token_version.
- Ejecuta flush.

El commit se realiza desde el router.

### 15.2. user_service.py

Funciones existentes:

    create_user()
    update_user()
    update_user_status()
    reset_user_password()

create_user:

- Comprueba documento duplicado.
- Comprueba correo duplicado.
- Busca el rol solicitado.
- Genera contraseña temporal.
- Genera el hash.
- Crea el perfil.
- Crea el usuario.
- Asocia el rol.
- Ejecuta flush.
- Devuelve usuario y contraseña temporal.

update_user:

- Bloquea los registros de usuario
  y administrador correspondientes.
- Comprueba la sesión administrativa.
- Bloquea el perfil.
- Identifica campos enviados.
- Valida los campos obligatorios.
- Comprueba duplicados.
- Normaliza los datos correspondientes.
- Detecta cambios confidenciales.
- Actualiza el perfil.
- Incrementa token_version cuando corresponde.
- Ejecuta flush.

update_user_status:

- Comprueba la sesión administrativa.
- Impide la autodesactivación.
- Consulta el registro operativo
  del mensajero cuando existe.
- Comprueba domicilios activos.
- Impide desactivar cuentas
  con domicilios activos.
- Desactiva couriers.active
  cuando corresponde.
- Incrementa token_version
  ante una desactivación efectiva.
- Actualiza users.active.
- Ejecuta flush.

reset_user_password:

- Comprueba la sesión administrativa.
- Verifica la contraseña del administrador.
- Comprueba el usuario objetivo.
- Impide el autorrestablecimiento.
- Genera una contraseña temporal.
- Actualiza el hash.
- Activa must_change_password.
- Incrementa token_version.
- Ejecuta flush.

### 15.3. assignment_service.py

Función existente:

    count_active_shipments()

Esta función recibe:

- Una sesión SQLAlchemy.
- El identificador del mensajero.

Consulta las asignaciones que cumplen:

- courier_id correspondiente.
- unassigned_at es NULL.
- Último estado ASIGNADO o RECOGIDO.

El último estado se determina mediante
el identificador descendente
de shipment_status_history.

Devuelve la cantidad de domicilios activos.

Si no existen resultados,
devuelve cero.

Actualmente se utiliza durante
la desactivación de usuarios.

No implementa todavía:

- Creación de asignaciones.
- Autoasignación.
- Reasignación.
- Límite de tres domicilios.
- Recogida.
- Entrega.
- Cancelación.

Debe reutilizarse cuando corresponda
durante el desarrollo operativo.

### 15.4. auth_session_service.py

Función existente:

    create_auth_session(db, user) -> tuple[AuthSession, str]

Servicio independiente de authenticate_user y change_password. Conserva el identificador y token_version del usuario autenticado antes de recuperar su registro bajo bloqueo. Rechaza usuario inexistente, inactivo o con versión distinta mediante SesionUsuarioInvalidaError, y cambio obligatorio mediante CambioPasswordObligatorioError. Crea AuthSession y RefreshToken con una referencia temporal UTC, duración de siete días (REFRESH_SESSION_DURATION_DAYS) y dos flush; no ejecuta commit ni rollback. Retorna la sesión y el token original; persiste únicamente su hash. Validado mediante test_auth_session_service.py según SL-031. Requiere que el invocador conserve la versión autenticada hasta la creación y confirme o revierta la transacción. Todavía no está conectado al login.

## 16. Estado de la administración de usuarios

Estado: IMPLEMENTADA.

Existen servicios, endpoints,
esquemas y pruebas relacionados.

### 16.1. Creación de usuarios

Comportamiento actual:

- Solo ADMIN puede crear usuarios.
- Se crea un perfil.
- Se crea una cuenta activa.
- Se genera una contraseña temporal.
- Se almacena el hash.
- Se activa must_change_password.
- Se asocia un rol.

El username se genera mediante:

    f"usr_{profile.id}"

Por tanto, el identificador utilizado
para generar username corresponde
al perfil y no necesariamente
al identificador de users.

El username no constituye
el identificador de login.

La autenticación utiliza
numero_documento.

No se observa en create_user
la creación automática de Courier
cuando el rol es MENSAJERO.

Debe definirse o completarse
ese comportamiento durante
la gestión de mensajeros.

### 16.2. Consulta de usuarios

Existen endpoints de listado
y consulta individual.

Actualmente permiten ADMIN y OPERADOR.

Existe una diferencia respecto
a los permisos de seed.sql,
donde OPERADOR no dispone de USERS_VIEW.

La autorización definitiva de consulta
de usuarios requiere confirmación.

### 16.3. Actualización de usuarios

Existe actualización parcial
de los siguientes campos:

- nombre.
- numero_documento.
- telefono.
- correo.

El documento y el correo se comprueban
para evitar duplicados.

Los cambios efectivos de documento
y correo incrementan token_version.

Si ambos cambian simultáneamente,
la versión se incrementa una sola vez.

El cambio de correo restablece:

    email_verified = False

Los cambios de nombre y teléfono
no incrementan token_version.

### 16.4. Activación y desactivación

Existe un endpoint administrativo
para modificar users.active.

La implementación:

- Impide la autodesactivación.
- Impide desactivar mensajeros
  con domicilios activos.
- Desactiva couriers.active
  cuando corresponde.
- Revoca JWT ante desactivación efectiva.
- No reactiva automáticamente
  couriers.active.
- Conserva los registros históricos.

La inhabilitación operativa independiente
del mensajero todavía requiere
su funcionalidad correspondiente.

### 16.5. Restablecimiento de contraseña

Existe un endpoint administrativo.

Requiere:

- ADMIN autenticado.
- Cambio obligatorio completado.
- Contraseña del administrador.

Impide restablecer la propia contraseña.

Genera una contraseña temporal,
actualiza el hash e incrementa
token_version.

Activa must_change_password.

No modifica users.active.

La respuesta incorpora:

    Cache-Control: no-store

La contraseña temporal se devuelve
al administrador autorizado.

Debe protegerse su manejo
en las interfaces y registros.

## 17. Estado de la autenticación JWT

Estado: IMPLEMENTADA.

Archivo:

    app/core/jwt.py

Configuración:

    ALGORITHM = "HS256"
    EXPIRE_MINUTES = 30

La clave secreta se obtiene mediante:

    JWT_SECRET_KEY

Si la variable no está configurada,
el módulo genera RuntimeError.

### 17.1. Creación del access token

Función:

    create_access_token(user_id, token_version)

Contenido del JWT:

- sub.
- exp.
- iat.
- type.
- token_version.

sub contiene el identificador
del usuario representado como texto.

type contiene access.

La expiración es de 30 minutos.

No existe todavía el campo sid.

### 17.2. Decodificación

Función:

    decode_access_token(token)

Comprueba:

- Firma.
- Algoritmo permitido.
- Expiración.
- Campos requeridos.
- Tipo de token.
- Identificador positivo.
- Versión entera no negativa.

Devuelve:

    tuple[int, int]

Correspondiente a:

    user_id, token_version

### 17.3. Login actual

POST /auth/login realiza:

1. Validación de credenciales.
2. Recuperación del usuario.
3. Generación de access token.
4. Devolución de LoginResponse.

No crea auth_sessions.

No genera refresh tokens.

No devuelve un identificador de sesión.

## 18. Estado de la seguridad de contraseñas

Estado: IMPLEMENTADA.

Archivo:

    app/core/security.py

Utiliza:

    PasswordHash.recommended()

Procedente de pwdlib.

Funciones:

    hash_password()
    verify_password()
    generate_temporary_password()
    generate_refresh_token()
    hash_refresh_token(token)

Las dos últimas funciones fueron implementadas y validadas según confirmación del desarrollador: secrets.token_urlsafe(32) y SHA-256 hexadecimal de 64 caracteres, respectivamente. Se reutilizan desde create_auth_session() para almacenar el hash del primer refresh token; aún no se integran con el endpoint de login.

La configuración del algoritmo
se obtiene mediante la recomendación
de la biblioteca.

No se especifica explícitamente
el algoritmo dentro del código revisado.

La contraseña temporal:

- Utiliza secrets.choice.
- Contiene letras y dígitos.
- Tiene 16 caracteres por defecto.
- No permite una longitud inferior a 12.

No utiliza el número de documento
como contraseña temporal.

## 19. Estado de las dependencias

Archivo:

    app/dependencies.py

Funciones existentes:

    get_db()
    get_current_user()
    require_password_changed()
    require_roles()

### 19.1. get_db

Utiliza SessionLocal.

Proporciona una sesión SQLAlchemy
mediante yield.

La sesión se cierra al finalizar
el contexto correspondiente.

### 19.2. get_current_user

Comprueba:

- Credenciales Bearer.
- Validez del JWT.
- Existencia del usuario.
- Estado activo.
- Coincidencia de token_version.

Devuelve HTTP 401
si la autenticación no es válida.

No consulta auth_sessions.

No comprueba revoked_at
ni expires_at de una sesión.

La revocación individual de sesiones
todavía no está integrada.

### 19.3. require_password_changed

Impide continuar cuando:

    must_change_password = True

Devuelve HTTP 403.

El endpoint de cambio de contraseña
utiliza get_current_user directamente
para permitir resolver esta condición.

### 19.4. require_roles

Consulta UserRole y Role.

Obtiene los roles almacenados
para el usuario.

Cuando existe ADMIN, incorpora
OPERADOR al conjunto efectivo.

    if "ADMIN" in user_roles:
        user_roles.add("OPERADOR")

Comprueba la intersección
con los roles autorizados.

Devuelve HTTP 403
si no existe autorización.

La herencia no crea registros
adicionales en PostgreSQL.

No existe una dependencia
require_permission en el código revisado.

## 20. Estado del versionamiento JWT

Estado: IMPLEMENTADO.

users.token_version permite invalidar
access tokens previamente emitidos.

Las operaciones implementadas
que incrementan token_version son:

- Cambio de contraseña.
- Restablecimiento administrativo.
- Cambio efectivo de documento.
- Cambio efectivo de correo.
- Desactivación efectiva de cuenta.

Las operaciones no confidenciales
no incrementan la versión.

La reactivación tampoco incrementa
la versión.

Los JWT anteriores permanecen inválidos
porque su versión ya no coincide
con la versión actual del usuario.

El código utiliza bloqueos de filas
en determinadas operaciones sensibles.

La revocación actualmente corresponde
al mecanismo global de token_version.

Todavía no actualiza necesariamente
los registros auth_sessions.revoked_at.

No confundir revocación mediante versión
con revocación individual de sesiones.

## 21. Estado de las sesiones de autenticación

Estado: PARCIAL.

Componentes existentes:

    app/models/auth_session.py
    app/models/refresh_token.py
    test_auth_sessions_orm.py
    app/services/auth_session_service.py
    test_auth_session_service.py

Tablas existentes en el esquema:

    auth_sessions
    refresh_tokens

### 21.1. AuthSession

Representa una sesión de autenticación.

Contempla:

- Identificador.
- Usuario asociado.
- Versión de token.
- Fecha de creación.
- Fecha de expiración.
- Fecha de revocación.

Contiene relaciones ORM
con User y RefreshToken.

### 21.2. RefreshToken

Representa los refresh tokens
asociados a una sesión.

Contempla:

- Identificador.
- Sesión asociada.
- Hash del token.
- Fecha de creación.
- Fecha de utilización.

La estructura permite conservar
tokens utilizados y no utilizados.

### 21.3. Pruebas ORM

Existe un script que comprueba:

- Creación de usuarios.
- Creación de sesiones.
- Creación de refresh tokens.
- Relaciones ORM.
- Rotación simulada.
- Revocación simulada.

La ejecución del 2026-12-10 reportó los seis bloques satisfactorios.

Las operaciones se realizan
directamente mediante los modelos.

No representan todavía
un servicio de autenticación completo.

### 21.4. Servicio de creación de sesiones

F05-04 implementado y validado según SL-031. Consultar el inventario de servicios y TESTING.md. La creación de sesiones y el almacenamiento del primer hash funcionan a nivel de servicio; no se modifica el flujo HTTP existente.

### 21.5. Componentes pendientes

Pendientes de implementación:
- Creación de sesiones durante login.
- Asociación del access token
  con una sesión.
- Renovación de credenciales.
- Rotación mediante servicios.
- Detección de reutilización.
- Revocación individual.
- Cierre de sesión.
- Validación de sesión durante
  solicitudes autenticadas.

La duración absoluta de siete días se aplica en create_auth_session(). Las demás condiciones diseñadas deben incorporarse conforme a las decisiones del proyecto.

No se debe reconstruir la base ORM
sin identificar una necesidad.

## 22. Estado de clientes y direcciones

Estado: PARCIAL A NIVEL DE DATOS.

Existe:

    app/models/client.py

También existen las tablas:

    clients
    addresses

No se identificaron:

- Modelo ORM Address.
- Esquemas Pydantic de clientes.
- Esquemas Pydantic de direcciones.
- Servicio de clientes.
- Servicio de direcciones.
- Routers correspondientes.
- Pruebas específicas.

La estructura PostgreSQL establece
las restricciones principales.

El desarrollo deberá continuar
después de consolidar la autenticación.

## 23. Estado de mensajeros

Estado: PARCIAL.

Existe:

    app/models/courier.py

También existe:

    count_active_shipments()

Se encuentra incorporada
parte de la lógica de desactivación
de cuentas de mensajeros.

Pendientes:

- Creación del registro operativo.
- Consulta de mensajeros.
- Actualización operativa.
- Gestión independiente de couriers.active.
- Cálculo de disponibilidad.
- Restricción de capacidad.
- Autorización operativa.
- Pruebas específicas.

No se identificó un router
de mensajeros.

No se identificó un servicio
específico de mensajeros.

## 24. Estado de domicilios y asignaciones

Estado: PARCIAL A NIVEL DE DATOS.

Modelos existentes:

- Shipment.
- Assignment.
- ShipmentStatusHistory.

Existe la función:

    count_active_shipments()

El esquema contempla:

- Cliente solicitante.
- Datos de origen.
- Datos de destino.
- Usuario creador.
- Asignaciones.
- Historial de estados.
- Restricciones de integridad.

No se identificaron servicios
ni endpoints para completar
el flujo operativo.

Pendientes:

- Creación de domicilios.
- Consulta administrativa.
- Consulta de disponibles.
- Consulta de asignados.
- Asignación administrativa.
- Autoasignación.
- Capacidad máxima.
- Recogida.
- Entrega.
- Cancelación.
- Historial consultable.
- Control de concurrencia.

Históricamente se realizaron
validaciones del flujo en PostgreSQL.

Estas validaciones no equivalen
a una implementación completa
mediante FastAPI.

## 25. Estado de evidencias fotográficas

Estado: DISEÑADA.

Existe la tabla:

    shipment_evidences

El esquema permite:

- Asociar una evidencia a un domicilio.
- Identificar el tipo de evidencia.
- Registrar la ruta del archivo.
- Registrar el usuario responsable.
- Registrar la fecha.

No se identificó:

- Modelo ORM correspondiente.
- Esquema Pydantic.
- Servicio de almacenamiento.
- Endpoint de carga.
- Endpoint de consulta.
- Validación de archivos.
- Pruebas específicas.

Debe desarrollarse conjuntamente
con las operaciones de recogida
y entrega.

## 26. Estado de la lista de espera

Estado: PLANIFICADA.

La funcionalidad contempla
una cola FIFO de mensajeros.

No se identificó:

- Tabla correspondiente.
- Modelo ORM.
- Esquemas.
- Servicios.
- Endpoints.
- Pruebas.

Su implementación se realizará
después de consolidar
el flujo principal de domicilios.

## 27. Estado de las pruebas

Existen 17 archivos de pruebas:

- test_auth.py.
- test_auth_sessions_orm.py.
- test_auth_session_service.py.
- test_auth_schemas.py.
- test_change_password.py.
- test_create_user.py.
- test_create_user_endpoint.py.
- test_login.py.
- test_orm.py.
- test_password_required.py.
- test_protected_routes.py.
- test_refresh_token_security.py.
- test_reset_user_password_endpoint.py.
- test_roles.py.
- test_token_revocation.py.
- test_update_user_endpoint.py.
- test_update_user_status_endpoint.py.

La metodología actual utiliza:

- Scripts Python independientes.
- TestClient.
- SQLAlchemy.
- PostgreSQL.
- Assert.
- Sustitución de dependencias.
- Rollback.
- Transacciones externas.
- SAVEPOINT.

Fecha de consolidación: 2026-12-16.
Rama: feature/backend-fastapi.
Base de pruebas: sendbox_test.

- F05-04: servicio independiente app/services/auth_session_service.py implementado; create_auth_session(db, user) retorna (AuthSession, refresh_token original).
- Recupera el usuario bajo bloqueo FOR UPDATE y populate_existing=True; verifica existencia, estado activo, token_version original y ausencia de cambio obligatorio de contraseña.
- Crea una sesión con duración absoluta de siete días, fechas UTC y revoked_at nulo; almacena únicamente el hash SHA-256 del token, asociado a la sesión y con used_at nulo.
- Ejecuta dos flush dentro de una misma transacción; commit y rollback corresponden al invocador. Sin cambios de esquema ni dependencias nuevas.
- test_auth_session_service.py: sintaxis e importación del servicio confirmadas, ocho bloques satisfactorios, código de salida 0, rollback externo y cuatro tablas afectadas vacías.
- Regresión: 17 scripts satisfactorios de 17, 0 fallidos; 12 tablas operativas vacías y conteos iniciales 3 roles, 19 permisos y 34 asociaciones conservados.
- Commit y publicación del código confirmados por el desarrollador; hash no consignado.

Resultados basados en confirmaciones del desarrollador, no en ejecución independiente del asistente. Pendientes: integración con login, sid, renovación, rotación y revocación individual; prueba de usuario inexistente y concurrencia real. KI-001 permanece abierto; el nuevo script comprueba current_database() antes de modificar datos.

Líneas base anteriores: SL-028, SL-029 y SL-030. Consultar TESTING.md y SL-031.

## 28. Estado de la integración

Estado: POR VERIFICAR.

No se inspeccionaron los archivos
de las interfaces durante
la revisión actual.

El backend contiene los routers:

- auth.
- users.

No se identificó configuración
explícita de CORS en main.py.

La integración web deberá considerar
CORS cuando el frontend y la API
utilicen orígenes diferentes.

La integración móvil deberá considerar:

- Dirección del backend.
- Acceso desde dispositivos.
- Gestión segura de credenciales.
- Renovación de tokens.
- Manejo de errores.
- Carga de evidencias.

No se debe considerar integrada
una funcionalidad únicamente
porque existan sus pantallas
y endpoints por separado.

## 29. Estado del despliegue

Estado: PLANIFICADO.

Nginx se mantiene dentro
de la arquitectura prevista.

No se ha identificado
una configuración de producción
durante la revisión del backend.

Pendientes:

- Selección del servidor.
- Configuración de PostgreSQL.
- Configuración de FastAPI.
- Configuración de Nginx.
- Compilación del frontend web.
- Configuración HTTPS.
- Almacenamiento de evidencias.
- Copias de seguridad.
- Pruebas de restauración.
- Compilación móvil.

Vercel no constituye actualmente
un requisito obligatorio.

## 30. Inconsistencias y pendientes identificados

Durante la revisión se identificaron:

1. Diferencia entre la longitud máxima
   del documento en Pydantic y PostgreSQL.

2. Restricciones de longitud pendientes
   de revisar en actualizaciones.

3. OPERADOR puede consultar usuarios
   mediante los routers actuales,
   pero no tiene USERS_VIEW en seed.sql.

4. No se observa creación automática
   de Courier en create_user.

5. El esquema permite múltiples roles
   aunque se ha definido un único
   rol vigente por usuario.

6. updated_at requiere revisar
   su mecanismo de actualización.

7. La revocación de JWT todavía
   no integra completamente auth_sessions.

8. No existe protección centralizada
   identificada para impedir pruebas
   sobre una base de datos incorrecta.

9. Algunas pruebas utilizan rollback
   convencional.

10. Algunas pruebas ORM utilizan
    conteos globales.

11. Existen cuatro tablas sin modelo ORM
    identificado.

12. No se ha definido completamente
    la verificación de correo electrónico.

13. Debe evaluarse la permanencia
    de los endpoints test-*.

14. Debe revisarse el manejo de respuestas
    que contienen contraseñas temporales.

15. Debe verificarse la configuración
    de CORS durante la integración.

Estos elementos deben clasificarse
en KNOWN_ISSUES.md.

No todos representan errores confirmados.

Algunos corresponden a funcionalidades
pendientes o decisiones por confirmar.


## 31. Estado de la documentación persistente

Rama:

    docs/project-context

Versión del contexto persistente:

    1.0

### Documentos del proyecto

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.

### Documentos de desarrollo

- DEVELOPMENT_GUIDE.md.
- TESTING.md.
- ROADMAP.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.

### Instrucciones para asistentes

- AGENTS.md.

### Estado documental

Los doce documentos han sido redactados
y guardados por el desarrollador.

Se verificó la existencia y legibilidad
de los doce archivos mediante
SendBox_context.zip.

Se realizó una revisión de consistencia
de las decisiones principales y
de las referencias documentales.

### Validación del contexto persistente

Fecha: 2026-12-10.

Estado: COMPLETADA dentro del alcance evaluado.

Se aplicaron pruebas en un proyecto separado
llamado SendBox - Validación de contexto,
configurado con memoria exclusiva del proyecto,
dentro de la misma cuenta de ChatGPT.

| Prueba | Resultado |
|---|---|
| Aislamiento de memoria | Superado preliminarmente |
| Acceso documental | Superado |
| Comprensión general | 97/100 |
| Recuperación selectiva | 100/100 |
| Conocimiento técnico | 98/100 |
| Continuidad del desarrollo | 100/100 |
| Metodología y seguridad | 100/100 |

Promedio orientativo: 99/100.

Las calificaciones corresponden a una evaluación
cualitativa de las respuestas obtenidas.
No constituyen una medición científica.

Se comprobó la capacidad de recuperar reglas,
decisiones, estado técnico y metodología,
así como de identificar el punto de reanudación.

Las correcciones documentales identificadas
previamente fueron aplicadas por el desarrollador.
No se identificaron deficiencias estructurales
que requieran nuevas correcciones.

La validación corresponde al nivel 1 del harness:
fundamento documental de contexto persistente.
No constituye un harness automatizado completo.

### Limitaciones de la validación

- Las pruebas se realizaron en la misma cuenta.
- Los chats del proyecto de validación pueden
  compartir contexto entre sí.
- No se verificó la transferencia a otra cuenta
  ni a otro proveedor de IA.
- No se midió el consumo efectivo de tokens
  ni se auditaron las operaciones internas
  de recuperación documental.
- No se ejecutaron pruebas del software.

### Actividades pendientes

- Revisar y versionar esta actualización documental.
- Sincronizar los documentos del proyecto de ChatGPT.

La integración inicial y publicación del contexto ya fueron confirmadas.

## 32. Punto exacto de reanudación

### 32.1. Actividad actual

F05-04 completado técnicamente, pruebas y versionamiento del código confirmados. Pendiente: versionar y sincronizar esta actualización documental.

### 32.2. Último avance funcional

Creación segura de sesiones y almacenamiento del primer hash mediante auth_session_service.py; test_auth_session_service.py. Commit confirmado, hash pendiente de consignar.

### 32.3. Próximo objetivo técnico

F05-05: integrar la creación de sesiones con el inicio de sesión. Solicitar y revisar el código vigente de app/routers/auth.py, app/services/auth_service.py, app/services/auth_session_service.py, app/schemas/auth.py y app/core/jwt.py; conservar el flujo restringido de cambio obligatorio de contraseña, definir commit/rollback y comprobar que la versión autenticada no se sobrescriba antes de crear la sesión. La asociación del access token mediante sid corresponde a F05-06.

Completar la implementación
de sesiones y refresh tokens.

No reiniciar la autenticación.

No reconstruir los modelos existentes.

No eliminar el versionamiento JWT.

No sustituir las pruebas actuales
sin una necesidad justificada.

### 32.4. Archivos prioritarios

    app/models/auth_session.py
    app/models/refresh_token.py
    app/models/user.py
    app/core/security.py
    app/core/jwt.py
    app/dependencies.py
    app/services/auth_service.py
    app/services/auth_session_service.py
    app/services/user_service.py
    app/routers/auth.py
    app/schemas/auth.py
    test_auth_sessions_orm.py
    test_auth_session_service.py
    test_token_revocation.py

Estos archivos deben revisarse
al retomar el módulo de autenticación.

## 33. Próximas actividades

### 33.1. Consolidar documentación

Integración inicial, verificación Git, preparación de sendbox_test,
validación ORM y regresión completadas.
Pendiente: revisar, versionar y sincronizar esta actualización.
La transferencia a otra cuenta o proveedor sigue pendiente y no bloquea el backend.

### 33.2. Retomar el backend

1. Revisar el código vigente de autenticación y las decisiones aplicables.
2. Integrar creación de sesiones con login (F05-05), conservando el flujo restringido.
3. Validar incrementalmente sobre sendbox_test.
4. Continuar con asociación del access token a la sesión (F05-06) según ROADMAP.md.

KI-001 permanece abierto; verificar la conexión antes de cada prueba.

## 34. Mantenimiento del estado actual

Este documento debe actualizarse
cuando ocurra alguno de estos eventos:

- Se implemente una funcionalidad.
- Se complete una prueba relevante.
- Se corrija un error importante.
- Se modifique la arquitectura.
- Se incorpore un modelo ORM.
- Se incorpore un servicio.
- Se incorpore un endpoint.
- Se complete una integración.
- Se cambie de fase.
- Se modifique el punto de reanudación.
- Se complete una validación documental relevante.
- Se consolide o versione el contexto persistente.

No es necesario actualizar
todo el documento después
de cada modificación menor.

Debe mantenerse especialmente
actualizada la sección
de punto exacto de reanudación.

El historial detallado de sesiones
debe conservarse en SESSION_LOG.md.

Los problemas pendientes deben
registrarse en KNOWN_ISSUES.md.

La planificación debe mantenerse
en ROADMAP.md.

## 35. Control de la documentación

Fecha de creación: 2026-12-09.

Última actualización documental: 2026-12-15.

Última revisión técnica del backend: 2026-12-09.

Commit funcional de referencia:

    f8b218d

Rama de documentación:

    docs/project-context

Rama de desarrollo:

    feature/backend-fastapi

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- DEVELOPMENT_GUIDE.md.
- TESTING.md.
- ROADMAP.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.
- AGENTS.md.

Limitaciones de la revisión técnica original:

- No se ejecutó FastAPI.
- No se ejecutaron las pruebas.
- No se inspeccionaron los frontends.
- No se verificó la base de datos local.
- Durante la revisión técnica original no se
  inspeccionaron directamente los Markdown guardados.
  Posteriormente se revisó el contexto documental
  y se realizó la validación descrita en la sección 31.
- No se verificó criptográficamente
  que el ZIP corresponda al commit.
- No se comprobaron todas las condiciones
  de concurrencia.

El estado IMPLEMENTADA indica
existencia de código identificado.

No representa una certificación
de funcionamiento correcto.

El código vigente y los resultados
de las pruebas deben prevalecer
sobre afirmaciones desactualizadas
acerca del estado de implementación.

Las reglas de negocio aprobadas
deben prevalecer como definición
del comportamiento esperado.

Si existe una diferencia entre
el código y las reglas aprobadas,
debe registrarse y resolverse.

No modificar silenciosamente
la documentación para ocultar
una inconsistencia.
