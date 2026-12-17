
# SendBox - Estrategia y documentación de pruebas

## 1. Propósito

Este documento establece la metodología de pruebas
utilizada durante el desarrollo de SendBox.

Sus objetivos son:

- Verificar el funcionamiento del backend.
- Comprobar las reglas de negocio.
- Validar la integridad de los datos.
- Comprobar los mecanismos de seguridad.
- Detectar errores durante el desarrollo.
- Prevenir regresiones.
- Facilitar la continuidad del proyecto.
- Preservar el conocimiento sobre las pruebas.

Las pruebas deben evolucionar junto con el código.

La existencia de un archivo de pruebas no garantiza
que la funcionalidad correspondiente esté terminada
ni que las pruebas continúen superándose.

## 2. Estado de la estrategia de pruebas

Actualmente, SendBox utiliza scripts independientes
de Python para comprobar el funcionamiento
de diferentes componentes del backend.

Las pruebas utilizan:

- Instrucciones assert.
- Comprobación de excepciones.
- Consultas a PostgreSQL.
- Validaciones de modelos ORM.
- Solicitudes HTTP mediante TestClient.
- Sustitución de dependencias de FastAPI.
- Transacciones controladas.
- Rollback.
- Mensajes de seguimiento mediante print.

No se utiliza pytest como framework establecido
en los archivos revisados.

No se ha identificado una configuración centralizada
de pruebas mediante conftest.py.

La incorporación de pytest podrá evaluarse
posteriormente, pero no constituye un requisito
para continuar el desarrollo actual.

## 3. Herramientas utilizadas

Las versiones registradas en requirements.txt
al momento de esta revisión incluyen:

| Herramienta | Versión |
|---|---|
| FastAPI | 0.162.5 |
| Starlette | 1.10.0 |
| SQLAlchemy | 2.1.8 |
| Pydantic | 2.14.3 |
| Psycopg | 3.3.8 |
| Psycopg-binary | 3.3.8 |
| HTTPX | 0.28.1 |
| HTTPX2 | 2.16.0 |
| AnyIO | 4.16.0 |
| PyJWT | 2.15.1 |
| python-dotenv | 1.2.4 |
| pwdlib | 0.3.1 |
| argon2-cffi | 25.1.0 |

Estas versiones corresponden al archivo revisado.

No representan necesariamente las versiones
que se utilizarán durante todo el proyecto.

La instalación efectiva debe comprobarse
en el entorno virtual correspondiente.

No actualizar dependencias sin evaluar
su impacto sobre las pruebas existentes.

## 4. Organización de las pruebas

Los archivos de pruebas se encuentran directamente
en la carpeta backend.

Estructura actual de referencia:

    backend/
    ├── app/
    │   ├── core/
    │   ├── models/
    │   ├── routers/
    │   ├── schemas/
    │   ├── services/
    │   ├── database.py
    │   ├── dependencies.py
    │   └── main.py
    ├── database/
    │   ├── schema.sql
    │   └── seed.sql
    ├── requirements.txt
    ├── test_auth.py
    ├── test_auth_schemas.py
    ├── test_auth_session_service.py
    ├── test_auth_sessions_orm.py
    ├── test_change_password.py
    ├── test_create_user.py
    ├── test_create_user_endpoint.py
    ├── test_login.py
    ├── test_orm.py
    ├── test_password_required.py
    ├── test_protected_routes.py
    ├── test_refresh_token_security.py
    ├── test_reset_user_password_endpoint.py
    ├── test_roles.py
    ├── test_token_revocation.py
    ├── test_update_user_endpoint.py
    └── test_update_user_status_endpoint.py

Inventario original revisado: 14 archivos. Inventario vigente reportado: 17 scripts.

El número de archivos no equivale al número
de casos de prueba.

Un mismo archivo puede comprobar múltiples
comportamientos y reglas de negocio.

No reorganizar los archivos únicamente
para adoptar una estructura convencional
de otros proyectos.

## 5. Tipos de pruebas

### 5.1. Comprobaciones de modelos ORM

Permiten verificar:

- Configuración de modelos.
- Relaciones entre entidades.
- Persistencia de registros.
- Generación de identificadores.
- Lectura de información.
- Relaciones bidireccionales.

Archivos relacionados:

- test_orm.py.
- test_auth_sessions_orm.py.

test_orm.py funciona principalmente como
una comprobación manual de lectura de datos.

test_auth_sessions_orm.py contiene validaciones
automatizadas mediante assert.

### 5.2. Pruebas de servicios

Permiten comprobar el comportamiento
de funciones de negocio sin realizar
solicitudes HTTP.

Archivos relacionados:

- test_create_user.py.
- test_auth.py.

test_create_user.py incluye comprobaciones
mediante inspección de los resultados impresos.

test_auth.py incorpora assert y comprobaciones
de excepciones esperadas.

### 5.3. Pruebas de integración

Comprueban la interacción entre:

- Servicios.
- Modelos ORM.
- PostgreSQL.
- Dependencias.
- Reglas de negocio.

Las pruebas que utilizan una base de datos
real deben considerarse pruebas de integración,
aunque invoquen directamente un servicio.

### 5.4. Pruebas de endpoints

Utilizan TestClient para comprobar
el comportamiento de la API.

Permiten verificar:

- Solicitudes HTTP.
- Códigos de respuesta.
- Contenido JSON.
- Autenticación.
- Autorización.
- Validaciones de entrada.
- Cambios realizados en PostgreSQL.

### 5.5. Pruebas de regresión

Comprueban que una modificación no afecte
comportamientos previamente establecidos.

Las pruebas de revocación de JWT y las
actualizaciones realizadas sobre las pruebas
de usuarios constituyen ejemplos importantes.

## 6. Entorno de pruebas

### 6.1. Separación de bases de datos

SendBox debe utilizar una base de datos
independiente para ejecutar las pruebas.

No ejecutar pruebas automatizadas
sobre la base de datos de desarrollo.

Tampoco ejecutar estas pruebas sobre
una futura base de datos de producción.

La base de datos de pruebas debe disponer
del esquema necesario y de los datos
iniciales requeridos.

Entorno permanente confirmado el 2026-12-10:

- Desarrollo: sendbox.
- Pruebas automatizadas: sendbox_test.
- sendbox_restore_test fue un entorno temporal histórico, eliminado.

Para reconstruir una base de pruebas vacía, restaurar primero
backend/database/schema.sql y después backend/database/seed.sql.
No repetir el seed sobre una base poblada.

### 6.2. Organización de terminales

Durante el desarrollo se ha utilizado:

Terminal integrada de Visual Studio Code:

- Desarrollo habitual.
- Ejecución de FastAPI.
- Operaciones sobre la base de datos
  de desarrollo.

PowerShell externo:

- Configuración del entorno de pruebas.
- Ejecución de scripts de prueba.

La separación de terminales facilita
la organización, pero no constituye
una garantía técnica de aislamiento.

### 6.3. Configuración efectiva

El módulo app/database.py carga
las variables de entorno mediante:

    load_dotenv()

Las variables utilizadas son:

- DB_USER.
- DB_PASSWORD.
- DB_HOST.
- DB_PORT.
- DB_NAME.

DB_PORT utiliza 5432 como valor
predeterminado.

Como load_dotenv() no utiliza override=True,
las variables existentes en el entorno
tienen prioridad sobre las del archivo .env.

Esto permite configurar temporalmente
una base de datos diferente desde PowerShell.

### 6.4. Configuración de PowerShell

Desde la raíz del repositorio:

    cd backend

Activar el entorno virtual:

    .\.venv\Scripts\Activate.ps1

Configurar la base de datos de pruebas:

    $env:DB_NAME = "sendbox_test"

Si existen credenciales independientes,
también deben configurarse las variables
correspondientes.

No introducir credenciales reales
en este documento.

### 6.5. Verificación de la conexión

Antes de ejecutar pruebas:

    python -c "from app.database import engine; from sqlalchemy import text; c = engine.connect(); print(c.execute(text('SELECT current_database(), current_user')).one()); c.close()"

Este comando permite comprobar
la base de datos y el usuario efectivos.

La ejecución debe detenerse si la base
de datos no corresponde al entorno
de pruebas esperado (sendbox_test).

### 6.6. Restauración de configuración

Para eliminar la variable temporal:

    Remove-Item Env:DB_NAME -ErrorAction SilentlyContinue

Esto permite que un nuevo proceso
de Python vuelva a utilizar la configuración
del archivo .env, siempre que no existan
otras variables que la sustituyan.

Debe verificarse nuevamente la conexión.

## 7. Configuración de SQLAlchemy

El archivo app/database.py contiene:

- DATABASE_URL.
- engine.
- SessionLocal.
- Base.

El controlador utilizado es:

    postgresql+psycopg

El motor se crea con:

    pool_pre_ping=True

La configuración de SessionLocal es:

    SessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

### 7.1. autoflush

autoflush=False evita que SQLAlchemy
realice automáticamente determinados
flush antes de las consultas.

Cuando una prueba necesita sincronizar
los cambios pendientes con PostgreSQL,
puede utilizar:

    db.flush()

Esto no equivale a confirmar
la transacción.

### 7.2. expire_on_commit

expire_on_commit=False evita que los
atributos de los objetos ORM expiren
automáticamente después de un commit.

Esto facilita el acceso posterior
a los objetos utilizados en las pruebas.

Cuando sea necesario comprobar
los valores actuales de PostgreSQL,
se puede utilizar:

    db.refresh(objeto)

También se utiliza:

    db.expire_all()

para invalidar los atributos cargados
y comprobar nuevamente las relaciones.

## 8. Dependencia get_db

La dependencia get_db se encuentra
en app/dependencies.py.

Su implementación revisada es:

    def get_db() -> Iterator[Session]:
        with SessionLocal() as db:
            yield db

Responsabilidades:

- Crear una sesión de SQLAlchemy.
- Proporcionar la sesión al endpoint.
- Cerrar la sesión cuando corresponda.

Durante las pruebas de endpoints,
esta dependencia puede sustituirse
por una sesión controlada.

No es necesario modificar permanentemente
get_db para ejecutar las pruebas.

## 9. Estrategias de aislamiento transaccional

El código revisado contiene diferentes
estrategias de gestión de transacciones.

### 9.1. Sesión convencional

Algunas pruebas utilizan:

    with SessionLocal() as db:
        try:
            # Operaciones de prueba.
            ...
        finally:
            db.rollback()

Esta estrategia aparece en pruebas
como:

- test_auth.py.
- test_create_user.py.
- test_login.py.
- test_protected_routes.py.

El rollback permite revertir los cambios
pendientes de la transacción actual.

Limitación:

Si un servicio ejecuta un commit real,
un rollback posterior no puede deshacer
esa transacción confirmada.

Debe verificarse el comportamiento
de los servicios invocados por estas pruebas.

### 9.2. Transacción externa y SAVEPOINT

Las pruebas más recientes utilizan
una conexión y una transacción externa.

Patrón utilizado:

    with engine.connect() as connection:
        transaction = connection.begin()

        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint",
            expire_on_commit=False,
        )

        try:
            # Operaciones de prueba.
            ...
        finally:
            db.close()
            transaction.rollback()

Esta estrategia permite controlar
una transacción externa mientras
la sesión utiliza SAVEPOINT.

Los commits realizados por la sesión
no deben confirmar la transacción externa.

Al finalizar la prueba, el rollback externo
revierte los cambios contenidos en ella.

### 9.3. Archivos que utilizan transacción externa

Entre los archivos revisados que utilizan
esta estrategia se encuentran:

- test_auth_sessions_orm.py.
- test_change_password.py.
- test_create_user_endpoint.py.
- test_password_required.py.
- test_reset_user_password_endpoint.py.
- test_token_revocation.py.
- test_update_user_endpoint.py.
- test_update_user_status_endpoint.py.

### 9.4. Limitaciones del aislamiento

La transacción externa protege las operaciones
realizadas mediante la conexión controlada.

No garantiza revertir:

- Operaciones realizadas mediante
  conexiones independientes.
- Archivos creados en el sistema.
- Solicitudes a servicios externos.
- Correos electrónicos enviados.
- Cambios externos a PostgreSQL.

Las secuencias de PostgreSQL pueden avanzar
aunque se ejecute un rollback.

Por lo tanto, pueden existir saltos
en los identificadores generados.

Esto no implica necesariamente
una pérdida de integridad.

### 9.5. Estrategia recomendada

Para nuevas pruebas que invoquen servicios
o endpoints que ejecuten commit, se recomienda
reutilizar el patrón de transacción externa
con SAVEPOINT ya existente.

No es necesario modificar inmediatamente
todas las pruebas anteriores.

Su adaptación deberá evaluarse según
el comportamiento de cada prueba.

## 10. TestClient y sustitución de dependencias

### 10.1. TestClient

Las pruebas de endpoints utilizan:

    from fastapi.testclient import TestClient

TestClient permite realizar solicitudes
a la aplicación FastAPI sin iniciar
manualmente un servidor HTTP.

Ejemplo conceptual:

    with TestClient(app) as client:
        response = client.get("/auth/me")

Las solicitudes atraviesan los componentes
correspondientes de la aplicación.

Esto permite comprobar el comportamiento
de los endpoints y sus dependencias.

### 10.2. Dependency overrides

Las pruebas utilizan una función
que proporciona la sesión controlada:

    def override_get_db():
        yield db

La dependencia original se sustituye mediante:

    app.dependency_overrides[get_db] = override_get_db

Esto permite que los endpoints utilicen
la sesión preparada por la prueba.

La sustitución debe realizarse antes
de ejecutar las solicitudes.

### 10.3. Restauración de dependencias

Al finalizar las pruebas debe eliminarse
la sustitución:

    app.dependency_overrides.pop(get_db, None)

Esta operación debe realizarse dentro
del bloque finally cuando corresponda.

De esta manera se evita que la configuración
de una prueba afecte otras operaciones.

### 10.4. Patrón general de referencia

    with engine.connect() as connection:
        transaction = connection.begin()

        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint",
            expire_on_commit=False,
        )

        def override_get_db():
            yield db

        app.dependency_overrides[get_db] = override_get_db

        try:
            with TestClient(app) as client:
                # Preparar datos.
                # Ejecutar solicitudes.
                # Comprobar resultados.
                ...
        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()
            transaction.rollback()

Este ejemplo representa el patrón general
utilizado en las pruebas más recientes.

Debe adaptarse al contexto de cada prueba.

## 11. Inventario de pruebas existentes

### 11.1. test_orm.py

Propósito:

Comprobar la lectura de usuarios
y sus perfiles mediante SQLAlchemy.

Comportamientos:

- Consulta de usuarios.
- Acceso al identificador.
- Acceso al username.
- Consulta del estado activo.
- Acceso a la relación con el perfil.
- Lectura de nombre y documento.

Observación:

Es una comprobación principalmente manual.

No contiene assert.

Si no existen usuarios, informa
la ausencia de registros.

### 11.2. test_create_user.py

Propósito:

Comprobar la creación de usuarios
mediante el servicio correspondiente.

Comportamientos:

- Creación de usuario temporal.
- Obtención de identificadores.
- Asociación con el perfil.
- Asociación con un rol.
- Estado de cambio obligatorio
  de contraseña.

Observación:

La validación depende principalmente
de los resultados impresos.

No contiene assert activos.

### 11.3. test_auth.py

Propósito:

Comprobar directamente el servicio
authenticate_user.

Casos:

- Autenticación correcta.
- Contraseña incorrecta.
- Documento inexistente.
- Usuario inactivo.
- Cambio obligatorio de contraseña.

Excepciones comprobadas:

- CredencialesInvalidasError.
- UsuarioInactivoError.

Observación:

La prueba requiere que existan
roles registrados.

### 11.4. test_login.py

Propósito:

Comprobar el endpoint de inicio de sesión.

Casos:

- Login correcto.
- Obtención de JWT.
- Validación del token.
- Contraseña incorrecta.
- Documento inexistente.
- Usuario inactivo.

Utiliza TestClient y sustitución de get_db.

### 11.5. test_protected_routes.py

Propósito:

Comprobar el acceso a rutas protegidas.

Casos:

- Solicitud sin token.
- Token válido.
- Token alterado.
- Token expirado.
- Usuario desactivado.
- Usuario inexistente.
- Tipo de token incorrecto.

Endpoint de referencia:

    GET /auth/me

### 11.6. test_password_required.py

Propósito:

Comprobar las restricciones relacionadas
con la contraseña temporal.

Casos:

- Login con contraseña temporal.
- Bloqueo de rutas restringidas.
- Cambio obligatorio de contraseña.
- Actualización de must_change_password.
- Incremento de token_version.
- Revocación del JWT anterior.
- Rechazo de la contraseña temporal.
- Login con contraseña nueva.
- Acceso mediante un JWT nuevo.
- Persistencia de la revocación anterior.

### 11.7. test_change_password.py

Propósito:

Comprobar el cambio de contraseña
y sus efectos sobre la autenticación.

Casos:

- Contraseña actual incorrecta.
- Reutilización de contraseña.
- Contraseña demasiado corta.
- Conservación de token_version
  ante solicitudes rechazadas.
- Cambio correcto de contraseña.
- Actualización del hash.
- Actualización del estado de cuenta.
- Incremento de token_version.
- Revocación del JWT anterior.
- Rechazo de la contraseña anterior.
- Login con contraseña nueva.
- Acceso mediante un nuevo JWT.

### 11.8. test_roles.py

Propósito:

Comprobar las restricciones de acceso
asociadas a los roles del sistema.

Roles involucrados:

- ADMIN.
- OPERADOR.
- MENSAJERO.

Las pruebas de roles deben contrastarse
con la implementación de require_roles
y con las reglas de negocio vigentes.

No confundir estas pruebas con una
validación exhaustiva de todos los
permisos registrados en seed.sql.

### 11.9. test_create_user_endpoint.py

Propósito:

Comprobar el endpoint administrativo
de creación de usuarios.

Casos:

- Solicitud sin JWT.
- Administrador con contraseña temporal.
- JWT revocado.
- Creación autorizada por ADMIN.
- Rechazo de OPERADOR y MENSAJERO.
- Creación del perfil.
- Asociación con el rol.
- Documento duplicado.
- Rol inválido.
- Correo omitido.
- Correos inválidos.
- Correos duplicados.
- Normalización del correo.
- Correo inicialmente no verificado.
- Intento de modificar email_verified.
- Login mediante contraseña temporal.
- Versión inicial del usuario.
- Conservación de sesiones no afectadas.

Este archivo es especialmente relevante
para comprobar la regla que establece
que únicamente ADMIN puede crear usuarios.

### 11.10. test_update_user_endpoint.py

Propósito:

Comprobar la actualización administrativa
de usuarios y sus efectos sobre la seguridad.

Casos:

- Solicitud sin JWT.
- Usuario sin autorización.
- Usuario inexistente.
- Datos inválidos.
- Documento duplicado.
- Correo duplicado.
- Correo NULL.
- Actualización de teléfono.
- Actualización de nombre.
- Actualización de documento.
- Actualización de correo.
- Normalización de correo.
- Conservación de campos omitidos.
- Actualización vacía.
- Actualización parcialmente inválida.
- Intento de modificar email_verified.
- Conservación de sesiones ante cambios
  no confidenciales.
- Revocación de JWT ante cambios
  confidenciales.
- Incremento único de token_version
  al cambiar documento y correo
  simultáneamente.
- Restablecimiento de email_verified
  al cambiar el correo.
- Login mediante el documento actualizado.
- Conservación de sesiones de otros usuarios.
- Actualización del correo del administrador.
- Recuperación del acceso mediante nuevo login.

### 11.11. test_update_user_status_endpoint.py

Propósito:

Comprobar la activación y desactivación
de cuentas de usuario.

Casos:

- Solicitud sin JWT.
- Operador sin autorización.
- Mensajero sin autorización.
- Usuario inexistente.
- Autodesactivación del administrador.
- Ausencia del campo active.
- Desactivación de operador.
- Rechazo de login de usuario inactivo.
- Revocación del JWT anterior.
- Desactivación repetida.
- Reactivación.
- Conservación de token_version
  durante la reactivación.
- Rechazo de desactivación de mensajeros
  con domicilios ASIGNADO.
- Rechazo de desactivación de mensajeros
  con domicilios RECOGIDO.
- Desactivación después de la entrega.
- Desactivación con domicilio CANCELADO.
- Conservación de asignaciones históricas.
- Desactivación de mensajero sin domicilios.
- Reactivación de cuenta sin habilitar
  automáticamente couriers.active.
- Conservación de sesiones no afectadas.

Este archivo comprueba reglas importantes
de desactivación progresiva y revocación.

### 11.12. test_reset_user_password_endpoint.py

Propósito:

Comprobar el restablecimiento administrativo
de contraseñas.

La prueba prepara usuarios con diferentes
roles y condiciones de acceso.

Contempla usuarios activos e inactivos,
autenticación administrativa y comprobaciones
de versiones de tokens.

Entre los aspectos que deben verificarse:

- Autorización del administrador.
- Restricción de contraseña temporal.
- Confirmación de credenciales administrativas.
- Restablecimiento de contraseñas.
- Cambio obligatorio posterior.
- Revocación de credenciales anteriores.
- Conservación del estado de acceso.
- Conservación de sesiones no afectadas.

### 11.13. test_token_revocation.py

Propósito:

Comprobar la invalidación de JWT
mediante token_version.

Esta prueba agrupa escenarios relacionados
con cambios de seguridad de las cuentas.

Debe comprobarse que:

- Los tokens anteriores sean rechazados.
- Los nuevos tokens puedan utilizarse
  cuando corresponda.
- Las versiones anteriores no recuperen
  su validez.
- Las operaciones rechazadas no provoquen
  revocaciones injustificadas.
- Los usuarios no afectados conserven
  sus sesiones y permisos.

La prueba constituye una referencia
para futuras pruebas de regresión
del módulo de autenticación.

### 11.14. test_auth_sessions_orm.py

Propósito:

Comprobar los modelos ORM asociados
a sesiones de autenticación y refresh tokens.

La prueba está organizada en seis bloques.

Bloque 1: creación de usuarios.

- Creación de dos perfiles.
- Creación de dos usuarios.
- Identificadores independientes.
- Estado activo.
- Versiones de token.
- Estado de cambio de contraseña.

Bloque 2: creación de sesiones.

- Múltiples sesiones por usuario.
- Sesiones independientes.
- Asociación con usuarios.
- Versionamiento.
- Fecha de expiración.
- Duración de siete días.
- Estado inicial sin revocación.

Bloque 3: creación de refresh tokens.

- Asociación con sesiones.
- Identificadores independientes.
- Hashes simulados de 64 caracteres.
- Estado inicial sin utilizar.
- Conteo de tokens.

Bloque 4: relaciones bidireccionales.

- User hacia AuthSession.
- AuthSession hacia User.
- AuthSession hacia RefreshToken.
- RefreshToken hacia AuthSession.
- Acceso indirecto desde token hasta usuario.
- Aislamiento entre usuarios y sesiones.

Bloque 5: rotación de refresh tokens.

- Primera rotación.
- Segunda rotación.
- Conservación de datos de sesión.
- Aislamiento de otras sesiones.
- Conteo de tokens utilizados.
- Conteo de tokens sin utilizar.

Bloque 6: revocación de sesiones.

- Estado inicial de sesiones.
- Revocación individual.
- Revocación global.
- Nueva sesión después de revocación global.
- Estado final de sesiones y tokens.

La prueba utiliza una transacción externa
con SAVEPOINT y rollback.

Importante:

Esta prueba manipula directamente
los modelos ORM.

Utiliza hashes simulados y una función
local para comprobar la validez de sesiones.

No demuestra por sí sola que los servicios
reales de refresh tokens estén implementados.

Tampoco sustituye las pruebas de endpoints
de renovación y cierre de sesión.

### 11.15. test_auth_schemas.py

Prueba específica de los esquemas Pydantic de autenticación incorporada durante la ampliación de los esquemas de autenticación. Validación satisfactoria reportada por el desarrollador. No acredita funcionamiento de endpoints de renovación. Consultar el script para el detalle exacto de casos.

### 11.16. test_refresh_token_security.py

Prueba unitaria independiente, sin PostgreSQL ni endpoints. Seis bloques: formato del token, 1.000 tokens distintos, formato del hash, determinismo, 1.000 hashes distintos y vector SHA-256 conocido de "abc". Los seis bloques fueron satisfactorios según confirmación del desarrollador. No se imprimen tokens. La prueba no demuestra entropía ni resistencia criptográfica por sí sola.

### 11.17. test_auth_session_service.py

Prueba de integración del servicio real create_auth_session() con PostgreSQL. Usa transacción externa, Session con join_transaction_mode="create_savepoint", expire_on_commit=False, datos ficticios únicos mediante uuid4 y conteos filtrados por usuario. Comprueba current_database() == "sendbox_test" antes de modificar datos; no sustituye la verificación externa ni resuelve KI-001.

Ocho bloques confirmados:

1. Creación de sesión y asociación al usuario y versión vigentes.
2. Persistencia exclusiva del hash del token y un registro inicial sin uso.
3. Duración de siete días y referencia temporal común.
4. Sesiones múltiples independientes.
5. Rechazo de usuario inactivo.
6. Rechazo de cambio obligatorio de contraseña.
7. Versión desactualizada, simulada por UPDATE SQL sin refrescar el objeto ORM.
8. Atomicidad: unittest.mock.patch fuerza un token repetido, PostgreSQL rechaza uq_refresh_tokens_hash, rollback revierte la sesión incompleta y conserva las sesiones previas dentro de la transacción externa.

El rollback externo limpia los registros de prueba. El desarrollador confirmó los ocho bloques, código de salida 0 y cuatro tablas afectadas vacías. No prueba concurrencia real, usuario inexistente ni integración HTTP. No se instalaron dependencias adicionales.

## 12. Autenticación y autorización verificadas en el código

El archivo app/dependencies.py contiene:

- get_db.
- get_current_user.
- require_password_changed.
- require_roles.

### 12.1. get_current_user

Comprueba:

- Existencia de credenciales Bearer.
- Validez del JWT mediante decode_access_token.
- Existencia del usuario en PostgreSQL.
- Estado activo del usuario.
- Coincidencia de token_version.

Si la autenticación no puede validarse,
devuelve HTTP 401.

En el código revisado, la dependencia
obtiene del JWT:

    user_id, token_version

No se observa todavía una comprobación
directa de auth_sessions dentro
de esta dependencia.

La integración de sesiones debe verificarse
cuando se complete el módulo correspondiente.

### 12.2. require_password_changed

Comprueba que el usuario no tenga
pendiente un cambio obligatorio
de contraseña.

Si must_change_password es true,
devuelve HTTP 403.

### 12.3. require_roles

Consulta los roles asociados al usuario
mediante UserRole y Role.

El código actual contempla:

    if "ADMIN" in user_roles:
        user_roles.add("OPERADOR")

Esto significa que ADMIN puede satisfacer
las restricciones de acceso que permiten
el rol OPERADOR.

Esta incorporación ocurre sobre el conjunto
de roles utilizado para la autorización.

No crea una segunda asociación persistida
en user_roles.

Por lo tanto, no contradice necesariamente
la regla de un único rol vigente por usuario.

La dependencia comprueba la intersección
entre los roles efectivos y los permitidos.

Si no existe autorización, devuelve HTTP 403.

### 12.4. Autorización basada en permisos

El esquema de PostgreSQL contiene
roles, permissions y roles_permissions.

Sin embargo, require_roles utiliza
actualmente nombres de roles.

No debe considerarse implementada
una autorización general basada en
códigos de permisos únicamente porque
existan las tablas correspondientes.

La posible incorporación de require_permission
deberá evaluarse posteriormente.

## 13. Versionamiento y revocación de JWT

El versionamiento de tokens constituye
una parte importante de las pruebas actuales.

El campo token_version permite comprobar
si un JWT pertenece a la versión vigente
de las credenciales del usuario.

### 13.1. Operaciones que deben revocar tokens

Las pruebas revisadas contemplan:

- Cambio de contraseña.
- Restablecimiento administrativo.
- Cambio del número de documento.
- Cambio del correo electrónico.
- Desactivación de cuenta.

### 13.2. Operaciones que deben conservar la versión

Las pruebas contemplan la conservación
de token_version ante:

- Cambio de nombre.
- Cambio de teléfono.
- Actualización vacía.
- Documento sin cambios.
- Correo equivalente después
  de normalización.
- Solicitudes inválidas.
- Solicitudes sin autorización.
- Reactivación de cuenta.
- Activación o desactivación repetida
  cuando no exista cambio efectivo.
- Inhabilitación operativa del mensajero
  sin desactivación de su cuenta.

### 13.3. Modificación simultánea

Cuando se modifican simultáneamente
el documento y el correo, las pruebas
esperan un único incremento de token_version.

No debe incrementarse una vez
por cada campo modificado.

### 13.4. Aislamiento entre usuarios

La modificación de las credenciales
de un usuario no debe invalidar
las sesiones de otros usuarios.

Las pruebas deben comprobar
tanto la revocación esperada como
la conservación de credenciales
que no deben resultar afectadas.

### 13.5. Revocación permanente de versiones anteriores

Una cuenta reactivada o un nuevo login
no debe recuperar la validez de JWT
previamente revocados.

Esta condición debe conservarse
durante la futura integración
de sesiones de autenticación.

## 14. Códigos de respuesta HTTP

Las pruebas deben comprobar
los códigos de respuesta definidos
para cada endpoint.

Entre los códigos relevantes:

200 OK:
    Operación completada correctamente.

201 Created:
    Creación exitosa, cuando el endpoint
    utilice este código.

401 Unauthorized:
    Credenciales ausentes, inválidas,
    expiradas o revocadas.

403 Forbidden:
    Usuario autenticado sin autorización
    o con restricciones pendientes.

404 Not Found:
    Recurso inexistente.

409 Conflict:
    Conflicto con el estado o los datos
    existentes, cuando corresponda.

422 Unprocessable Entity:
    Datos de entrada que no cumplen
    las validaciones requeridas.

Los códigos exactos deben contrastarse
con los contratos de cada endpoint.

No modificar un código de respuesta
únicamente para ajustarlo a esta
descripción general.

## 15. Ejecución de pruebas

### 15.1. Preparación

Desde la raíz del repositorio:

    cd backend

Activar el entorno virtual:

    .\.venv\Scripts\Activate.ps1

Configurar la base de datos de pruebas.

Comprobar la conexión efectiva.

Verificar que existan las tablas
y los datos iniciales requeridos.

### 15.2. Ejecución individual

Ejemplos:

    python test_auth.py
    python test_login.py
    python test_roles.py
    python test_create_user_endpoint.py
    python test_change_password.py
    python test_token_revocation.py
    python test_auth_sessions_orm.py

Los scripts deben ejecutarse desde backend.

No es necesario iniciar Uvicorn
para las pruebas que utilizan TestClient.

### 15.3. Ejecución completa

Actualmente se dispone de scripts
independientes.

No se ha identificado un ejecutor
centralizado de toda la suite
en los archivos revisados.

Se validó una ejecución conjunta mediante PowerShell externo,
sin incorporar todavía un ejecutor versionado al repositorio.

```powershell
$database = python -c "from app.database import engine; from sqlalchemy import text; c = engine.connect(); print(c.execute(text('SELECT current_database()')).scalar()); c.close()"
if ($LASTEXITCODE -ne 0 -or "$database".Trim() -ne "sendbox_test") {
    throw "Conexion incorrecta: ejecucion cancelada."
}
$tests = Get-ChildItem -Path . -Filter "test_*.py" -File | Sort-Object Name
if (-not $tests) { throw "No se encontraron pruebas." }
$passed = 0
$failed = 0
foreach ($test in $tests) {
    python $test.FullName
    if ($LASTEXITCODE -eq 0) { $passed++ }
    else { $failed++; Write-Host "ERROR: $($test.Name)" }
}
Write-Host "Total: $($tests.Count); OK: $passed; Fallidas: $failed"
if ($failed -gt 0) { throw "Regresion fallida." }
```

Este ejemplo documental añade una comprobación de inventario vacío y
un error final si hay fallos; esas dos mejoras no se han ejecutado.
La protección no sustituye una validación centralizada dentro de las pruebas.

No utilizar pytest como sustitución
automática de la ejecución actual.

Algunos scripts contienen operaciones
en el nivel superior del módulo.

Importarlos puede ejecutar directamente
sus operaciones de prueba.

### 15.4. Instrucciones assert

Las pruebas utilizan assert
para verificar resultados.

Ejemplo:

    assert response.status_code == 200, response.text

No ejecutar las pruebas mediante:

    python -O

El modo optimizado puede eliminar
las instrucciones assert.

### 15.5. Interpretación de resultados

Una ejecución satisfactoria debe:

- Completar todos los casos previstos.
- No presentar excepciones inesperadas.
- No presentar AssertionError.
- Mostrar los resultados esperados.
- Completar la limpieza correspondiente.

Un código de salida 0 no garantiza
por sí solo que todos los casos
hayan sido ejecutados.

Algunos scripts pueden finalizar
anticipadamente si faltan datos iniciales.

## 16. Datos de prueba

Las pruebas utilizan registros temporales
con datos ficticios.

Entre ellos:

- Nombres de usuarios de prueba.
- Números de documento ficticios.
- Correos de ejemplo.
- Contraseñas de prueba.
- Roles registrados.
- Clientes temporales.
- Mensajeros temporales.
- Domicilios temporales.
- Asignaciones temporales.
- Sesiones temporales.
- Hashes simulados.

No utilizar datos personales reales
cuando no sean necesarios.

No utilizar credenciales reales
de producción.

### 16.1. Datos iniciales

La base de datos de pruebas debe
contener los roles requeridos.

Los archivos de referencia son:

    backend/database/schema.sql
    backend/database/seed.sql

No ejecutar seed.sql repetidamente
sin comprobar el estado de la base
de datos.

El seed actual no es idempotente.

### 16.2. Identificadores fijos

Algunas pruebas utilizan documentos
y correos ficticios predefinidos.

Si existen registros anteriores
con esos valores, pueden producirse
conflictos de unicidad.

La base de datos debe mantenerse
en condiciones controladas.

### 16.3. Conteos globales

test_auth_sessions_orm.py contiene
consultas que cuentan todos los registros
de determinadas tablas.

Algunas validaciones esperan cantidades
exactas de sesiones y refresh tokens.

Por ejemplo, después de crear tres
sesiones se espera un total de tres.

Estas comprobaciones pueden fallar
si existen registros previos en las tablas.

Debe utilizarse una base de datos
con el estado inicial esperado.

Como mejora futura, podrá evaluarse
filtrar los conteos por los usuarios
y sesiones creados durante la prueba.

No eliminar registros automáticamente
para satisfacer estos conteos.

## 17. Trazabilidad con reglas de negocio

Las pruebas deben relacionarse con
las reglas definidas en BUSINESS_RULES.md.

Relaciones iniciales:

| Regla | Archivo relacionado |
|---|---|
| RN-USR-02 | test_create_user_endpoint.py |
| RN-USR-03 | test_create_user_endpoint.py |
| RN-USR-03 | test_update_user_endpoint.py |
| RN-USR-05 | test_update_user_status_endpoint.py |
| RN-USR-06 | test_update_user_status_endpoint.py |
| RN-USR-08 | test_update_user_status_endpoint.py |
| RN-ROL-03 | test_roles.py |
| RN-ROL-04 | test_roles.py |
| RN-ROL-05 | test_roles.py |
| RN-ROL-06 | test_protected_routes.py |
| RN-AUT-01 | test_auth.py |
| RN-AUT-01 | test_login.py |
| RN-AUT-02 | test_create_user_endpoint.py |
| RN-AUT-03 | test_password_required.py |
| RN-AUT-05 | test_change_password.py |
| RN-AUT-06 | test_reset_user_password_endpoint.py |
| RN-AUT-07 | test_update_user_endpoint.py |
| RN-SES-04 | test_auth_sessions_orm.py |
| RN-SES-06 | test_auth_sessions_orm.py |
| RN-SES-07 | test_token_revocation.py |
| RN-SES-07 | test_auth_sessions_orm.py |
| RN-MEN-07 | test_update_user_status_endpoint.py |
| RN-MEN-08 | test_update_user_status_endpoint.py |

Esta relación representa cobertura inicial
identificada durante la revisión.

No implica cobertura completa
de todas las condiciones de cada regla.

Las pruebas ORM de sesiones representan
cobertura del modelo de datos, no del
flujo completo de autenticación.

La trazabilidad deberá ampliarse
conforme se incorporen nuevas pruebas.

## 18. Pruebas pendientes de desarrollo

### 18.1. Sesiones y refresh tokens

El módulo de sesiones de autenticación
se encuentra en desarrollo.

No se ha identificado en los archivos
revisados una prueba integral del endpoint
de renovación de credenciales.

Deben contemplarse pruebas de:

- Creación de sesión durante login.
- Generación de refresh token real.
- Almacenamiento de su hash.
- Asociación del JWT con la sesión.
- Renovación válida.
- Rotación mediante el servicio real.
- Reutilización de refresh token.
- Refresh token inexistente.
- Sesión expirada.
- Sesión revocada.
- Usuario inactivo.
- Cambio obligatorio de contraseña.
- Revocación individual.
- Revocación global.
- Cierre de sesión.
- Múltiples dispositivos.
- Aislamiento entre sesiones.
- Solicitudes concurrentes de renovación.

Los comportamientos exactos deben respetar
el diseño de autenticación aprobado.

No inventar endpoints ni contratos
antes de revisar la implementación.

### 18.2. Clientes y direcciones

Pruebas previstas:

- Creación de clientes.
- Nombre o razón social obligatorios.
- Actualización de clientes.
- Validación de direcciones.
- Asociación de direcciones.
- Autorización administrativa.
- Conservación de datos históricos.

### 18.3. Mensajeros

Pruebas previstas:

- Creación de registro operativo.
- Habilitación operativa.
- Deshabilitación operativa.
- Disponibilidad calculada.
- Capacidad máxima.
- Restricciones de asignación.
- Cambio de rol, cuando se apruebe.

### 18.4. Domicilios

Pruebas previstas:

- Creación de domicilios.
- Estado inicial CREADO.
- Consulta de domicilios.
- Historial de estados.
- Asignación administrativa.
- Autoasignación.
- Prevención de asignaciones duplicadas.
- Límite de tres domicilios activos.
- Recogida.
- Entrega.
- Cancelación.
- Conservación del historial.

### 18.5. Evidencias

Pruebas previstas:

- Carga de fotografía.
- Validación de archivos.
- Evidencia de recogida.
- Evidencia de entrega.
- Prevención de duplicados.
- Autorización de acceso.
- Coherencia con el estado del domicilio.
- Limpieza de archivos temporales.

### 18.6. Lista de espera

Funcionalidad planificada para una
etapa posterior.

Pruebas previstas:

- Registro en la cola.
- Orden FIFO.
- Prevención de registros duplicados.
- Asignación automática.
- Salida de la cola.
- Restricciones de capacidad.
- Desactivación de mensajeros.
- Solicitudes concurrentes.

### 18.7. Frontends

No se han revisado pruebas del frontend
web ni de la aplicación móvil
durante esta etapa de documentación.

Posteriormente deberán contemplarse:

- Inicio de sesión.
- Cambio obligatorio de contraseña.
- Gestión de credenciales.
- Restricciones de navegación.
- Consumo de endpoints.
- Manejo de errores.
- Expiración de sesiones.
- Flujos operativos.
- Integración con FastAPI.

## 19. Prevención de regresiones

Antes de modificar una funcionalidad
existente:

1. Identificar las pruebas relacionadas.
2. Ejecutar las pruebas pertinentes.
3. Registrar el comportamiento inicial.
4. Realizar la modificación.
5. Ejecutar nuevamente las pruebas.
6. Comprobar los casos nuevos.
7. Comprobar las funcionalidades afectadas.

Especialmente durante cambios de autenticación,
deben revisarse:

- Login.
- Cambio de contraseña.
- Rutas protegidas.
- Roles.
- Creación de usuarios.
- Actualización de usuarios.
- Estado de usuarios.
- Restablecimiento de contraseñas.
- Revocación de JWT.

Una modificación del mecanismo de autenticación
puede afectar numerosos endpoints.

No eliminar validaciones existentes
únicamente para conseguir que una prueba pase.

Si cambia una regla de negocio,
debe actualizarse la prueba correspondiente
después de confirmar la nueva decisión.

## 20. Convenciones para nuevas pruebas

Las nuevas pruebas deben utilizar
nombres descriptivos.

Se recomienda conservar el prefijo:

    test_

Cada prueba debe identificar:

- Propósito.
- Regla de negocio relacionada.
- Datos iniciales.
- Operación realizada.
- Resultado esperado.
- Validaciones.
- Procedimiento de limpieza.

Puede utilizarse el patrón AAA:

Arrange:
    Preparar los datos.

Act:
    Ejecutar la operación.

Assert:
    Comprobar el resultado.

Las pruebas deben contemplar
casos satisfactorios y casos rechazados.

Cuando una operación deba fallar,
debe comprobarse también que
no produjo modificaciones indebidas.

## 21. Criterios de aceptación

Una prueba se considera satisfactoria
cuando:

- Se ejecuta sobre el entorno correcto.
- Completa los casos previstos.
- Cumple las condiciones esperadas.
- Comprueba los cambios persistidos.
- Comprueba las restricciones de acceso.
- No presenta excepciones inesperadas.
- Realiza la limpieza correspondiente.
- No modifica datos ajenos a la prueba.

Una funcionalidad no debe considerarse
completamente validada únicamente porque
supere su caso principal.

Deben contemplarse las restricciones,
los errores y los efectos secundarios
relevantes.

## 22. Riesgos y mejoras identificados

### 22.1. Protección automática del entorno

Estado: pendiente de evaluación.

No se ha identificado una protección
centralizada que impida ejecutar
los scripts sobre la base de datos
de desarrollo.

Se recomienda incorporar una validación
explícita de la base de datos efectiva
antes de ejecutar pruebas que modifiquen datos.

### 22.2. Pruebas con rollback convencional

Estado: pendiente de revisión.

Algunas pruebas utilizan SessionLocal
y rollback convencional.

Debe comprobarse si los servicios
invocados realizan commits internos.

Si corresponde, podrán adaptarse
al patrón de transacción externa
con SAVEPOINT.

### 22.3. Comprobaciones manuales

Estado: mejora futura.

test_orm.py y test_create_user.py
dependen principalmente de resultados
impresos.

Podrá evaluarse incorporar assert
para automatizar estas comprobaciones.

### 22.4. Conteos globales

Estado: pendiente de evaluación.

test_auth_sessions_orm.py contiene
conteos globales que dependen del
estado inicial de la base de datos.

Podrá evaluarse limitar las consultas
a los registros creados por la prueba.

### 22.5. Ejecución centralizada

Estado: mejora futura.

Se podrá crear un mecanismo que:

- Verifique el entorno.
- Ejecute los scripts.
- Registre resultados.
- Detecte errores.
- Genere un resumen.

No es necesario migrar inmediatamente
a otro framework para conseguirlo.

### 22.6. Reutilización de infraestructura

Estado: mejora futura.

Las pruebas contienen patrones repetidos
de preparación de usuarios, sesiones,
autenticación y limpieza.

Podrá evaluarse extraer funciones
compartidas cuando la duplicación
justifique una refactorización.

### 22.7. Configuración de dependencias

Estado: pendiente de revisión cuando
exista una necesidad técnica.

requirements.txt contiene HTTPX
y HTTPX2, además de sus dependencias.

Su coexistencia no demuestra por sí sola
un conflicto de compatibilidad.

Si aparecen errores relacionados con
TestClient, Starlette o AnyIO, deberán
revisarse las versiones y el traceback
antes de modificar dependencias.

### 22.8. Autorización basada en roles

Estado: implementación actual identificada.

require_roles comprueba nombres de roles.

La evolución hacia una autorización
basada en códigos de permisos deberá
considerar las pruebas existentes.

No modificar este mecanismo únicamente
para ajustarlo a una arquitectura futura.

## 23. Relación con el futuro harness

La estrategia actual de pruebas
constituye una base para incorporar
automatizaciones posteriores.

Un futuro harness podrá:

- Verificar la configuración del entorno.
- Ejecutar pruebas automáticamente.
- Interpretar resultados.
- Detectar regresiones.
- Relacionar errores con reglas de negocio.
- Registrar cambios y resultados.
- Impedir operaciones inseguras.

La incorporación de estas herramientas
debe realizarse progresivamente.

No debe retrasar la finalización
de las funcionalidades principales
de SendBox.

## 24. Registro de resultados

Cada ejecución relevante debe registrar:

- Fecha.
- Rama.
- Commit.
- Base de datos utilizada.
- Archivos ejecutados.
- Resultado.
- Errores encontrados.
- Correcciones realizadas.
- Pendientes.

Plantilla de referencia:

    Fecha:
    Rama:
    Commit:
    Entorno:
    Base de datos:
    Pruebas ejecutadas:
    Resultado:
    Errores:
    Observaciones:

Los resultados pueden registrarse
en SESSION_LOG.md.

Los errores pendientes relevantes
deben registrarse en KNOWN_ISSUES.md.

El estado general de las funcionalidades
debe actualizarse en CURRENT_STATE.md.

No registrar contraseñas, JWT,
refresh tokens ni datos sensibles.

### 24.1. Línea base anterior (validación del entorno y modelos ORM)

Fecha: 2026-12-10.
Rama: feature/backend-fastapi.
HEAD de referencia: 8d3a0be (documentación).
Commit funcional: f8b218d.
Base de pruebas: sendbox_test.

Resultados reportados por el desarrollador:

- Restauración de schema.sql: código de salida 0, 15 tablas.
- Restauración de seed.sql: 3 roles, 19 permisos y 34 asociaciones.
- Conexiones verificadas: sendbox_test en PowerShell externo y sendbox en VS Code.
- test_auth_sessions_orm.py: seis bloques satisfactorios y rollback reportado.
- Regresión: 14 scripts ejecutados, 14 satisfactorios, 0 fallidos según códigos de salida.
- Limpieza posterior: 12 tablas operativas vacías y conteos iniciales conservados (56 registros).

La evidencia procede de las salidas y confirmaciones del desarrollador;
no de una ejecución independiente del asistente. No acredita cobertura
completa, concurrencia ni igualdad exacta del contenido del seed.

### 24.2. Línea base anterior (esquemas de autenticación)

Fecha: 2026-12-11.
Rama: feature/backend-fastapi.
Base de pruebas: sendbox_test.

Avance confirmado: actualización de esquemas Pydantic de autenticación y validación específica mediante test_auth_schemas.py.
Regresión reportada: 15 scripts satisfactorios de 15, 0 fallidos.
Limpieza posterior de la base de pruebas confirmada por el desarrollador.
Versionamiento del código confirmado; identificador del commit no consignado.
No se ejecutaron pruebas independientemente por el asistente.
No implica implementación de generación, renovación ni revocación individual de sesiones.
KI-001 permanece abierto.

### 24.3. Línea base anterior (generación y hashing de refresh tokens)

Fecha de consolidación: 2026-12-15.
Rama: feature/backend-fastapi.
Base de pruebas: sendbox_test.

Generación y hashing de refresh tokens implementados en app/core/security.py:
- generate_refresh_token(): secrets.token_urlsafe(32), 256 bits aleatorios, 43 caracteres URL-safe.
- hash_refresh_token(token): SHA-256 de los bytes UTF-8, 64 caracteres hexadecimales en minúsculas.
- Funciones de contraseñas existentes conservadas; sin dependencias nuevas ni cambios de base de datos.
- Compilación sintáctica y seis bloques de test_refresh_token_security.py satisfactorios según confirmación del desarrollador.
- Regresión: 16 scripts satisfactorios de 16, 0 fallidos.
- Conexión a sendbox_test, 12 tablas operativas vacías y conteos iniciales 3 roles, 19 permisos y 34 asociaciones confirmados.
- Commit y publicación del código confirmados por el desarrollador; hash no consignado.

No hubo ejecución independiente por el asistente. La muestra de 1.000 tokens y hashes sin duplicados no demuestra seguridad criptográfica ni ausencia absoluta de colisiones. No se ha integrado la persistencia, creación de sesiones, renovación ni revocación individual. KI-001 sigue abierto.

### 24.4. Línea base vigente (creación de sesiones)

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

## 25. Control de la documentación

Fecha de creación: 2026-12-09.

Archivos revisados:

- Los 14 archivos test_*.py del backend.
- app/database.py.
- app/dependencies.py.
- requirements.txt.

Fuente:

SendBox_testing.zip.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- DEVELOPMENT_GUIDE.md.
- ROADMAP.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.
- AGENTS.md.

La revisión realizada corresponde
a una inspección estática del código.

Durante la elaboración original no se ejecutaron pruebas ni se verificó la conexión local. La validación posterior reportada se registra en 24.1.

Los servicios, routers y modelos ORM
completos no formaron parte del archivo
revisado en esta etapa.

Las funcionalidades pendientes deben
contrastarse con el código fuente
antes de su implementación.

Este documento deberá actualizarse
cuando cambie la metodología de pruebas
o se incorporen nuevas funcionalidades.
