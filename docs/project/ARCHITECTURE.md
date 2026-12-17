
# SendBox - Arquitectura del sistema

## 1. Descripción general

SendBox utiliza una arquitectura cliente-servidor con un
backend centralizado y dos aplicaciones frontend independientes.

La arquitectura busca separar las responsabilidades de
presentación, lógica de negocio y persistencia de datos.

Se utiliza un enfoque monolítico modular en el backend.
No se contempla una arquitectura de microservicios para
el alcance actual del proyecto.

## 2. Diagrama de arquitectura

### Arquitectura durante el desarrollo

```mermaid
flowchart TD
    WEB["React + Vite - Aplicación web"]
    MOBILE["React Native + Expo - Aplicación móvil"]
    API["FastAPI - API REST"]
    DB["PostgreSQL"]

    WEB <-->|HTTP / JSON| API
    MOBILE <-->|HTTP / JSON| API
    API <-->|SQLAlchemy / Psycopg| DB
```

### Arquitectura objetivo de despliegue

```mermaid
flowchart TD
    WEB["Navegador web"]
    MOBILE["Aplicación móvil"]
    NGINX["Nginx - HTTPS y proxy inverso"]
    REACT["Archivos compilados de React"]
    API["FastAPI + Uvicorn"]
    DB["PostgreSQL"]
    FILES["Almacenamiento privado de evidencias"]

    WEB <-->|HTTPS| NGINX
    MOBILE <-->|HTTPS| NGINX
    NGINX --> REACT
    NGINX <--> API
    API <--> DB
    API <--> FILES
```

La arquitectura de despliegue representa el diseño objetivo,
no necesariamente la infraestructura implementada actualmente.

## 3. Frontend web

### Tecnologías

- React.
- TypeScript.
- Vite.
- HTML.
- CSS.

### Ubicación

frontend/

### Usuarios principales

- Administrador (ADMIN).
- Operador (OPERADOR).

### Responsabilidades

- Presentar las interfaces administrativas.
- Capturar los datos ingresados por los usuarios.
- Consumir los endpoints de la API REST.
- Presentar los resultados de las operaciones.
- Gestionar el estado de la interfaz.
- Gestionar el estado de autenticación del usuario.
- Mostrar mensajes de error y validación.
- Restringir visualmente las funcionalidades según el rol.

### Restricciones

El frontend web no debe:

- Conectarse directamente a PostgreSQL.
- Almacenar credenciales de la base de datos.
- Implementar reglas de negocio como única fuente de verdad.
- Sustituir las validaciones de seguridad del backend.
- Autorizar operaciones únicamente mediante restricciones
  visuales.

Las validaciones del frontend mejoran la experiencia del
usuario, pero no sustituyen las validaciones del backend.

## 4. Frontend móvil

### Tecnologías

- React Native.
- TypeScript.
- Expo.

### Ubicación

mobile/

### Usuario principal

- Mensajero (MENSAJERO).

### Responsabilidades

- Permitir el inicio de sesión.
- Consultar domicilios disponibles.
- Consultar domicilios asignados.
- Solicitar la asignación de domicilios.
- Registrar cambios de estado.
- Capturar evidencias fotográficas.
- Enviar evidencias al backend.
- Consultar el resultado de las operaciones.
- Gestionar la sesión del mensajero.

### Restricciones

La aplicación móvil utiliza la misma API REST que la
aplicación web.

No debe conectarse directamente a PostgreSQL ni acceder
directamente al almacenamiento privado de evidencias.

La disponibilidad de domicilios, los permisos y las
restricciones de asignación deben ser validados por
el backend.

El funcionamiento sin conexión no forma parte del alcance
actual.

## 5. Backend

### Tecnologías

- Python.
- FastAPI.
- Uvicorn.
- SQLAlchemy.
- Pydantic.
- Psycopg.
- PostgreSQL.
- JSON Web Tokens (JWT).

### Ubicación

backend/

### Responsabilidades

El backend es el componente central del sistema y la
principal autoridad sobre las operaciones de negocio.

Sus responsabilidades incluyen:

- Exponer los endpoints de la API REST.
- Validar los datos recibidos.
- Autenticar usuarios.
- Autorizar operaciones.
- Aplicar las reglas de negocio.
- Gestionar sesiones de autenticación.
- Gestionar el acceso a la base de datos.
- Controlar las transacciones.
- Gestionar operaciones concurrentes.
- Procesar las evidencias fotográficas.
- Gestionar los errores de las operaciones.
- Garantizar la integridad de los procesos.

## 6. Organización interna del backend

El backend debe mantener una separación clara de
responsabilidades.

La siguiente estructura representa una referencia
arquitectónica. Los nombres y directorios exactos deben
contrastarse con el código fuente actual.

backend/
    app/
        main.py
        database.py
        models/
        schemas/
        routers/
        services/
        core/
    tests/
    requirements.txt
    .env
    .gitignore

### main.py

Punto de entrada de la aplicación FastAPI.

Responsabilidades:

- Inicializar la aplicación.
- Registrar los routers.
- Configurar los componentes generales.
- Gestionar la configuración global de la API.

### database.py

Gestiona la infraestructura de conexión con PostgreSQL.

Responsabilidades:

- Cargar la configuración de conexión.
- Crear el motor de SQLAlchemy.
- Configurar las sesiones de base de datos.
- Proporcionar la dependencia get_db().
- Gestionar el ciclo de vida de las sesiones.

### models/

Contiene los modelos ORM de SQLAlchemy.

Responsabilidades:

- Representar las tablas de PostgreSQL mediante clases.
- Definir columnas y tipos de datos.
- Representar claves primarias y foráneas.
- Definir relaciones entre entidades.
- Facilitar las operaciones sobre la base de datos.

Los modelos ORM no sustituyen las restricciones
implementadas directamente en PostgreSQL.

### schemas/

Contiene los esquemas de Pydantic.

Responsabilidades:

- Definir la estructura de los datos de entrada.
- Validar los datos recibidos por la API.
- Definir la estructura de las respuestas.
- Controlar la información expuesta al cliente.
- Separar los datos de la API de los modelos ORM.

Los esquemas de respuesta no deben exponer contraseñas,
hashes, tokens almacenados ni información confidencial.

### routers/

Contiene los endpoints de la API organizados por módulos.

Responsabilidades:

- Recibir solicitudes HTTP.
- Recibir y validar parámetros.
- Gestionar dependencias.
- Aplicar los controles de acceso correspondientes.
- Invocar los servicios.
- Devolver respuestas HTTP.

Se debe evitar concentrar toda la lógica de negocio
dentro de los routers.

### services/

Contiene la lógica de negocio de la aplicación.

Responsabilidades:

- Ejecutar las operaciones de negocio.
- Aplicar restricciones.
- Consultar y modificar los datos mediante SQLAlchemy.
- Coordinar operaciones sobre múltiples entidades.
- Gestionar las transacciones según corresponda.
- Mantener las reglas de negocio independientes de
  la presentación.

### core/

Contiene componentes transversales del backend.

Puede incluir:

- Configuración de seguridad.
- Generación y validación de JWT.
- Hash de contraseñas.
- Configuración de autenticación.
- Dependencias de seguridad.
- Constantes y configuraciones compartidas.

### tests/

Contiene las pruebas automatizadas del backend.

La estrategia de pruebas y su configuración se
documentan en docs/development/TESTING.md.

## 7. Flujo de una solicitud

Una solicitud normalmente sigue este flujo:

```mermaid
flowchart TD
    CLIENT["Frontend web o móvil"]
    ROUTER["Router - FastAPI"]
    VALIDATION["Validación y dependencias"]
    SERVICE["Servicio - Lógica de negocio"]
    ORM["SQLAlchemy ORM"]
    DB["PostgreSQL"]

    CLIENT --> ROUTER
    ROUTER --> VALIDATION
    VALIDATION --> SERVICE
    SERVICE --> ORM
    ORM <--> DB
```

Ejemplo conceptual de creación de un usuario:

1. El administrador completa un formulario.
2. El frontend envía una solicitud HTTP al backend.
3. FastAPI recibe la solicitud.
4. Pydantic valida la estructura de los datos.
5. Se verifica la autenticación y autorización.
6. El router invoca el servicio correspondiente.
7. El servicio aplica las reglas de negocio.
8. SQLAlchemy ejecuta las operaciones sobre PostgreSQL.
9. El backend devuelve la respuesta correspondiente.
10. El frontend presenta el resultado al usuario.

El orden exacto de las validaciones y dependencias
puede variar según el endpoint.

## 8. Base de datos

### Tecnología

PostgreSQL.

### Acceso desde el backend

- SQLAlchemy como ORM.
- Psycopg como controlador de PostgreSQL.

### Responsabilidades

- Almacenar la información persistente del sistema.
- Garantizar la integridad referencial.
- Aplicar restricciones de unicidad.
- Gestionar claves primarias y foráneas.
- Garantizar la consistencia de las transacciones.
- Facilitar consultas mediante índices.
- Gestionar la concurrencia y los bloqueos necesarios.

La base de datos debe complementar las validaciones
del backend mediante sus propias restricciones.

El frontend web y el frontend móvil no tienen acceso
directo a PostgreSQL.

La estructura detallada se documenta en DATABASE.md.

## 9. Arquitectura de autenticación

SendBox utiliza autenticación basada en tokens y
control de sesiones desde el backend.

### Componentes

- Identificación del usuario mediante su documento.
- Contraseñas almacenadas mediante hash seguro.
- Contraseñas temporales aleatorias.
- Cambio obligatorio de contraseña inicial.
- Access tokens JWT.
- Refresh tokens.
- Versionado de tokens mediante token_version.
- Sesiones de autenticación persistentes.
- Control de usuarios activos e inactivos.
- Autorización basada en roles.

### Access token

El access token permite autenticar solicitudes a
endpoints protegidos.

Su validez debe ser comprobada por el backend.

El diseño aprobado establece una duración de
30 minutos.

La duración efectiva debe verificarse en la
configuración actual del código.

### Versionado de tokens

El sistema utiliza token_version para invalidar
tokens emitidos anteriormente cuando se producen
determinados cambios de seguridad.

La revocación de JWT mediante token_version ya
ha sido implementada y probada.

### Refresh tokens y sesiones

El diseño aprobado contempla:

- Refresh tokens opacos y aleatorios.
- Almacenamiento del hash SHA-256 del refresh token.
- Sesiones con una duración de 7 días.
- Rotación de refresh tokens.
- Sesiones independientes para múltiples dispositivos.
- Revocación individual de sesiones.
- Revocación global de sesiones.
- Restricción de refresh tokens mientras el usuario
  deba cambiar su contraseña inicial.

La estructura relacional definida es:

users
    auth_sessions
        refresh_tokens

El diseño contempla asociar el access token con
su sesión mediante el identificador sid.

Una sesión válida debe considerar:

- Usuario activo.
- Sesión no revocada.
- Sesión no expirada.
- Versionado de tokens correspondiente.
- Cumplimiento del cambio obligatorio de contraseña.

### Estado de implementación

Al momento de redactar este documento:

- La autenticación inicial mediante JWT ha sido probada.
- La revocación mediante token_version ha sido probada.
- El esquema PostgreSQL de sesiones y refresh tokens
  ha sido incorporado.
- Los modelos ORM correspondientes han sido incorporados
  según el commit f8b218d.
- Generación y hashing SHA-256 de refresh tokens implementados en core/security.py (SL-030).
- Servicio independiente services/auth_session_service.py implementado (SL-031): create_auth_session crea la sesión de siete días y el primer registro de hash en la misma transacción. Reutiliza los modelos y funciones criptográficas; el invocador realiza commit o rollback. Ocho bloques específicos y regresión de 17 scripts confirmados por el desarrollador. La integración con login, sid, renovación y revocación individual siguen pendientes.

La existencia de las tablas y modelos ORM no implica
que el flujo completo de refresh tokens esté terminado.

Los servicios y pruebas aún pendientes, endpoints y rotación deben verificarse antes de declararlos implementados.

El desarrollo del flujo completo de refresh tokens
se encuentra actualmente en progreso.

No debe considerarse finalizado hasta completar
su implementación y validar las pruebas correspondientes.

## 10. Autorización

El sistema contempla tres roles principales:

- ADMIN.
- OPERADOR.
- MENSAJERO.

El backend debe verificar los permisos correspondientes
antes de ejecutar operaciones protegidas.

El frontend puede ocultar o deshabilitar funcionalidades
según el rol, pero estas restricciones no constituyen
un mecanismo de seguridad suficiente.

La implementación exacta de roles y permisos debe
contrastarse con el esquema y el código actuales.

Las restricciones específicas de cada rol se
documentan en BUSINESS_RULES.md.

Cada usuario debe tener un único rol dentro del sistema.

Aunque la estructura relacional permite asociar varios
roles a un usuario, la regla de negocio vigente establece
que cada usuario debe pertenecer exclusivamente a uno
de los tres roles disponibles.

La creación de usuarios es una operación reservada
exclusivamente al administrador.

## 11. Gestión de evidencias

SendBox contempla evidencias fotográficas asociadas
a los servicios de mensajería.

El diseño establece dos tipos principales:

- Evidencia de recogida.
- Evidencia de entrega.

La arquitectura prevista utiliza almacenamiento
privado de archivos y referencias a dichos archivos
dentro de PostgreSQL.

El backend debe controlar:

- Recepción de archivos.
- Validación de archivos.
- Asociación con el domicilio correspondiente.
- Almacenamiento.
- Autorización de acceso.
- Recuperación de evidencias.

Los clientes no deben acceder directamente al
almacenamiento privado.

La ubicación física, los límites de tamaño, los
formatos permitidos y la implementación definitiva
deben establecerse y verificarse durante el
desarrollo del módulo de evidencias.

## 12. Gestión de entornos

### Entorno de desarrollo

Utilizado para implementar y verificar manualmente
las funcionalidades del sistema.

Componentes:

- Windows.
- Visual Studio Code.
- PowerShell.
- Entorno virtual de Python.
- PostgreSQL local.
- FastAPI y Uvicorn.
- React y Vite.
- React Native y Expo.

### Entorno de pruebas

Utilizado para ejecutar pruebas automatizadas.

Debe utilizar una base de datos independiente de
la base de datos habitual de desarrollo.

Debe permitir:

- Preparar datos de prueba.
- Ejecutar operaciones controladas.
- Validar resultados.
- Revertir o limpiar los datos generados.
- Ejecutar pruebas de regresión.

La configuración específica se documenta en TESTING.md.

### Entorno de producción

Representa el entorno de despliegue final.

Se contempla:

- Nginx.
- FastAPI.
- Uvicorn.
- PostgreSQL.
- Aplicación web compilada.
- Almacenamiento privado de evidencias.
- Comunicación mediante HTTPS.

Este entorno permanece planificado hasta completar
las funcionalidades principales y su integración.

## 13. Configuración y seguridad

Las credenciales y configuraciones sensibles deben
mantenerse fuera del código fuente.

Se utilizan variables de entorno para configurar
los componentes que lo requieran.

Ejemplos:

- Credenciales de PostgreSQL.
- Claves secretas de JWT.
- Configuración de conexiones.
- Configuración de los entornos.

Los archivos .env con valores reales no deben
incorporarse al repositorio.

Se pueden utilizar archivos .env.example con
valores ficticios para documentar las variables
necesarias.

No se deben incluir secretos en la documentación
destinada a asistentes de inteligencia artificial.

## 14. Arquitectura de pruebas

Las pruebas forman parte del proceso de desarrollo
del backend.

Se utilizan herramientas y mecanismos como:

- TestClient de FastAPI.
- Sustitución de dependencias.
- Sesiones de prueba de SQLAlchemy.
- Base de datos independiente.
- Transacciones y limpieza de datos.
- Validación de respuestas HTTP.
- Validación de operaciones sobre PostgreSQL.

Se contempla ampliar progresivamente las pruebas
unitarias, de integración y de regresión.

La infraestructura de pruebas debe permitir
validar nuevas funcionalidades sin afectar los
datos habituales de desarrollo.

La documentación detallada se mantiene en TESTING.md.

## 15. Despliegue mediante Nginx

Nginx forma parte de la arquitectura objetivo.

Sus responsabilidades previstas son:

- Servir los archivos compilados del frontend web.
- Actuar como proxy inverso hacia FastAPI.
- Gestionar las conexiones HTTPS.
- Centralizar el acceso externo a los componentes.
- Facilitar la configuración del despliegue.

La implementación de Nginx se realizará después
de completar e integrar los componentes principales.

Nginx no debe convertirse en un impedimento para
terminar el proyecto académico.

Si no se alcanza a implementar dentro del plazo
disponible, debe documentarse explícitamente como
un componente planificado y pendiente.

Vercel no constituye una dependencia obligatoria
de la arquitectura final.

## 16. Principios arquitectónicos

- Separación de responsabilidades.
- Backend como autoridad de las reglas de negocio.
- Base de datos como mecanismo de persistencia e integridad.
- Validación de datos en múltiples niveles.
- Seguridad aplicada desde el backend.
- Desarrollo modular.
- Desarrollo incremental.
- Reutilización de componentes.
- Configuración mediante variables de entorno.
- Pruebas automatizadas.
- Documentación versionada.
- Prevención de complejidad innecesaria.

## 17. Límites arquitectónicos

Para el alcance actual no se contempla implementar:

- Microservicios.
- Kubernetes.
- Clústeres de bases de datos.
- Infraestructura distribuida.
- Balanceadores de carga adicionales.
- Funcionamiento móvil sin conexión.

Las notificaciones push y el almacenamiento de
identificadores de dispositivos requieren una
definición posterior.

Cualquier ampliación de la arquitectura debe
evaluarse según su necesidad, complejidad e impacto
sobre los objetivos principales del proyecto.

## 18. Control de la documentación

Fecha de creación: 2026-12-09.

Commit de referencia del backend: f8b218d.

Este documento describe la arquitectura definida,
las responsabilidades de sus componentes y el
diseño objetivo de SendBox.

No constituye una certificación de que todos los
componentes descritos estén implementados.

El código fuente, el esquema PostgreSQL y las
pruebas deben utilizarse para verificar el estado
real de implementación.

Los cambios arquitectónicos importantes deben
registrarse en DECISIONS.md.

El estado actual del desarrollo debe mantenerse
en CURRENT_STATE.md.
