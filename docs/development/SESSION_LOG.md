
# SendBox - Registro histórico de desarrollo

## 1. Propósito

Este documento conserva el historial
de las actividades relevantes realizadas
durante el desarrollo de SendBox.

Su finalidad es:

- Preservar la evolución del proyecto.
- Facilitar la continuidad del desarrollo.
- Registrar avances y validaciones.
- Conservar el contexto de las decisiones.
- Identificar dificultades anteriores.
- Evitar repetir investigaciones.
- Registrar los puntos de reanudación.
- Facilitar la transferencia de conocimiento
  entre desarrolladores y asistentes de IA.

Este documento complementa
el historial de Git.

No sustituye el código fuente,
las pruebas ni los demás documentos
del contexto persistente.

## 2. Convenciones del registro

Cada registro utiliza un identificador:

    SL-001
    SL-002
    SL-003

Los identificadores son permanentes.

Los registros iniciales representan
hitos históricos reconstruidos.

No necesariamente corresponden
a una única sesión de trabajo.

Cuando no se conoce una fecha exacta,
se registra un período aproximado.

Las fechas de las conversaciones
no deben interpretarse automáticamente
como fechas exactas de implementación.

Los registros futuros deberán incluir
la fecha real de la actividad.

## 3. Clasificación de evidencias

CONFIRMADO:

    Información respaldada por archivos,
    código, resultados de Git o
    confirmación expresa del desarrollador.

RESULTADO HISTÓRICO:

    Resultado de una prueba o actividad
    registrado durante sesiones anteriores.

RECONSTRUIDO:

    Información recuperada de conversaciones
    y antecedentes del proyecto.

POR VERIFICAR:

    Información que requiere una revisión
    adicional para establecer su estado.

Un resultado histórico satisfactorio
no garantiza que el código vigente
continúe funcionando correctamente.

## 4. Resumen histórico

| ID | Período | Actividad |
|---|---|---|
| SL-001 | Febrero de 2026 | Planeación inicial |
| SL-002 | 2026 | Requerimientos y reglas de negocio |
| SL-003 | 2026 | Diseño de arquitectura |
| SL-004 | Octubre de 2026 | Evaluación de artefactos |
| SL-005 | Octubre de 2026 | Frontend web |
| SL-006 | Octubre de 2026 | Aplicación móvil |
| SL-007 | Noviembre de 2026 | Integración mediante Git |
| SL-008 | Noviembre de 2026 | Desarrollo de PostgreSQL |
| SL-009 | Noviembre de 2026 | Validación del flujo de domicilios |
| SL-010 | Noviembre de 2026 | Configuración de FastAPI |
| SL-011 | Noviembre de 2026 | Modelos ORM |
| SL-012 | Noviembre-diciembre de 2026 | Creación de usuarios |
| SL-013 | Noviembre-diciembre de 2026 | Autenticación JWT |
| SL-014 | Noviembre-diciembre de 2026 | Autorización y cambio de contraseña |
| SL-015 | Noviembre-diciembre de 2026 | Administración de usuarios |
| SL-016 | Diciembre de 2026 | Versionamiento y revocación JWT |
| SL-017 | Diciembre de 2026 | Separación de entornos de pruebas |
| SL-018 | Diciembre de 2026 | Diseño de sesiones y refresh tokens |
| SL-019 | Diciembre de 2026 | Modelos ORM de sesiones |
| SL-020 | Diciembre de 2026 | Exportación y restauración de PostgreSQL |
| SL-021 | 2026-12-09 | Contexto persistente y rama documental |
| SL-022 | 2026-12-09 | Documentación funcional y arquitectónica |
| SL-023 | 2026-12-09 | Documentación técnica y planificación |
| SL-024 | 2026-12-09 | Revisión del estado actual |
| SL-025 | 2026-12-09 | Registro de problemas conocidos |
| SL-026 | 2026-12-09 | Reconstrucción del historial |
| SL-027 | 2026-12-10 | Validación del contexto persistente |
| SL-028 | 2026-12-10 | Reanudación y línea base de pruebas |
| SL-029 | 2026-12-11 | Esquemas Pydantic de autenticación |
| SL-030 | 2026-12-15 | Generación y hashing de refresh tokens |
| SL-031 | 2026-12-16 | Creación segura de sesiones y persistencia de hashes |

## 5. SL-001 - Planeación inicial de SendBox

Período: febrero de 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Definir un proyecto de software
para gestionar servicios de mensajería
como parte de la formación ADSO del SENA.

### Actividades

- Identificación de la necesidad.
- Definición general del sistema.
- Identificación de actores.
- Análisis de funcionalidades.
- Delimitación del alcance inicial.

### Resultado

Se estableció SendBox como un sistema
para administrar domicilios,
mensajeros y operaciones relacionadas.

### Aprendizaje

La planeación permite comprender
el problema antes de comenzar
a desarrollar código.

### Documentos relacionados

- PROJECT_CONTEXT.md.
- BUSINESS_RULES.md.
- DECISIONS.md.

## 6. SL-002 - Requerimientos y reglas de negocio

Período: 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Definir el comportamiento esperado
del sistema y sus usuarios.

### Actividades

- Identificación de historias de usuario.
- Definición de actores.
- Definición del flujo de domicilios.
- Definición de estados.
- Definición de restricciones operativas.
- Identificación de evidencias fotográficas.

### Resultados consolidados

Se establecieron los roles:

- ADMIN.
- OPERADOR.
- MENSAJERO.

Se definieron los estados:

- CREADO.
- ASIGNADO.
- RECOGIDO.
- ENTREGADO.
- CANCELADO.

Se contempló:

- Asignación administrativa.
- Autoasignación por mensajeros.
- Máximo de tres domicilios activos.
- Evidencia de recogida.
- Evidencia de entrega.
- Lista de espera.

La lista de espera quedó prevista
para una etapa posterior.

### Consideraciones

Las reglas evolucionaron durante
el análisis y el desarrollo.

Las versiones actuales se encuentran
en BUSINESS_RULES.md.

Las decisiones posteriores prevalecen
sobre definiciones históricas
que hayan sido reemplazadas.

## 7. SL-003 - Diseño de arquitectura

Período: 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Definir los componentes tecnológicos
necesarios para desarrollar SendBox.

### Decisiones consolidadas

Frontend web:

    React y Vite.

Aplicación móvil:

    React Native y Expo.

Backend:

    Python y FastAPI.

Base de datos:

    PostgreSQL.

Comunicación:

    API REST.

Despliegue previsto:

    Nginx.

Control de versiones:

    Git y GitHub.

### Resultado

Se estableció una arquitectura
cliente-servidor con interfaces
independientes y un backend central.

Nginx quedó contemplado
para la etapa final del desarrollo.

### Aprendizaje

Separar interfaces, lógica de negocio
y persistencia facilita el mantenimiento
y la evolución del sistema.

## 8. SL-004 - Evaluación de artefactos de diseño

Período: octubre de 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Evaluar los artefactos de diseño
elaborados para la formación ADSO.

### Actividades

- Revisión de requerimientos.
- Revisión de arquitectura.
- Revisión de funcionalidades.
- Evaluación del modelo de datos.
- Consideración de seguridad.
- Consideración de pruebas.
- Consideración de documentación.

### Resultado

Se consolidaron elementos del diseño
necesarios para iniciar o continuar
la construcción del software.

La evaluación de artefactos constituye
evidencia de diseño.

No demuestra por sí sola que todas
las funcionalidades hayan sido
implementadas o probadas.

## 9. SL-005 - Desarrollo del frontend web

Período: octubre-noviembre de 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Construir la interfaz web
para las operaciones administrativas.

### Tecnologías

- React.
- Vite.
- TypeScript.
- HTML y CSS.

### Actividades

- Elaboración de interfaces.
- Desarrollo de componentes.
- Configuración de navegación.
- Revisión de código generado
  durante el diseño de interfaces.
- Visualización local.
- Evaluación de alternativas
  para presentar los entregables.

### Rama relacionada

    feature/frontend-web

### Resultado

Se desarrolló una base
del frontend web.

La integración efectiva con FastAPI
permanece pendiente de verificar.

### Problema histórico

Se observaron dificultades
relacionadas con rutas y Vercel.

Se decidió no convertir Vercel
en un impedimento para continuar
el desarrollo académico.

El despliegue definitivo se mantiene
dentro de la arquitectura prevista.

## 10. SL-006 - Desarrollo de la aplicación móvil

Período: octubre-noviembre de 2026.

Evidencia: RECONSTRUIDO.

### Objetivo

Construir la interfaz móvil
para los mensajeros.

### Tecnologías

- React Native.
- Expo.
- TypeScript.

### Actividades

- Diseño de pantallas.
- Desarrollo de componentes.
- Configuración de navegación.
- Visualización mediante Expo.
- Revisión de historias de usuario.

### Funcionalidades contempladas

- Inicio de sesión.
- Consulta de domicilios disponibles.
- Consulta de domicilios asignados.
- Toma de domicilios.
- Finalización de domicilios.
- Lista de espera.

### Decisión de interfaz

En el listado de domicilios disponibles
se priorizó la acción:

    Tomar domicilio

en lugar de utilizar exclusivamente
una acción de consulta de detalles.

### Rama relacionada

    feature/frontend-mobile

### Resultado

Se desarrolló una base
de la aplicación móvil.

La integración con el backend
permanece pendiente de verificar.

## 11. SL-007 - Integración mediante Git

Período: noviembre de 2026.

Evidencia: CONFIRMADO HISTÓRICAMENTE.

### Objetivo

Integrar los avances de los frontends
antes de continuar con el backend.

### Ramas utilizadas

    feature/frontend-web
    feature/frontend-mobile
    integration/frontend
    main

### Actividades

- Integración de ramas.
- Revisión de conflictos.
- Resolución de conflictos add/add.
- Consolidación de archivos .gitignore.
- Verificación de la integración.
- Integración posterior en main.

### Problemas encontrados

Conflictos relacionados con archivos
.gitignore de diferentes componentes.

### Resultado histórico

El desarrollador confirmó
que la integración se realizó
satisfactoriamente.

### Aprendizajes

- Revisar git status antes de integrar.
- Comprender los conflictos.
- No eliminar cambios válidos
  de otros componentes.
- Verificar el resultado del merge.
- Separar funcionalidades mediante ramas.

## 12. SL-008 - Desarrollo de PostgreSQL

Período: noviembre de 2026.

Evidencia: CONFIRMADO MEDIANTE ESQUEMA
Y CONVERSACIONES HISTÓRICAS.

### Objetivo

Construir la estructura relacional
necesaria para SendBox.

### Actividades

- Creación de tablas.
- Definición de claves primarias.
- Definición de claves foráneas.
- Definición de restricciones.
- Definición de tipos ENUM.
- Definición de índices.
- Validación de relaciones.
- Configuración de roles y permisos.

### Decisiones relevantes

- Separar users y user_profiles.
- Separar users y couriers.
- Conservar el historial de estados.
- Separar las asignaciones.
- Calcular la disponibilidad.
- Conservar datos históricos.
- Registrar referencias de evidencias.
- Permitir clientes naturales
  y personas jurídicas.

### Resultado

Se construyó la estructura inicial
de PostgreSQL.

Posteriormente se incorporaron
las tablas de autenticación.

El esquema consolidado revisado
contiene 15 tablas.

### Documento relacionado

DATABASE.md.

## 13. SL-009 - Validación del flujo de domicilios

Período: noviembre de 2026.

Evidencia: RESULTADO HISTÓRICO.

### Objetivo

Comprobar la coherencia
del modelo relacional mediante
operaciones de prueba.

### Actividades

- Creación de registros relacionados.
- Creación de clientes.
- Creación de domicilios.
- Creación de asignaciones.
- Registro de estados.
- Registro de evidencias.
- Validación de restricciones.
- Uso de transacciones.

### Dificultad encontrada

Durante una validación se observó
que los resultados esperados
no aparecían correctamente.

Se decidió ejecutar rollback
y repetir las operaciones
individualmente para identificar
el punto del problema.

### Resultado histórico

El desarrollador confirmó
que el flujo integral de domicilios
fue validado satisfactoriamente
en PostgreSQL.

También confirmó la actualización de:

    origen_telefono varchar(20)
    destino_telefono varchar(20)

### Consideraciones

La validación mediante SQL
no equivale a una implementación
completa de los servicios FastAPI.

## 14. SL-010 - Configuración de FastAPI

Período: noviembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Iniciar la construcción del backend.

### Rama

    feature/backend-fastapi

### Actividades

- Creación de la estructura backend.
- Creación del entorno virtual.
- Instalación de dependencias.
- Configuración de FastAPI.
- Configuración de Uvicorn.
- Configuración de SQLAlchemy.
- Configuración de Psycopg.
- Configuración de variables de entorno.
- Construcción de la URL de PostgreSQL.
- Validación de la conexión.

### Problema encontrado

Inicialmente PostgreSQL informó
que la base de datos sendbox
no existía.

### Resultado histórico

Se creó la base de datos
y se comprobó la conexión.

Se utilizaron consultas como:

    SELECT current_database(), current_user;

### Aprendizajes

- Funcionamiento del entorno virtual.
- Variables de entorno.
- Motor de SQLAlchemy.
- Sesiones de base de datos.
- Inyección de dependencias.
- Separación de configuración y código.

## 15. SL-011 - Desarrollo de modelos ORM

Período: noviembre-diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Representar las entidades
de PostgreSQL mediante SQLAlchemy.

### Actividades

- Creación de clases declarativas.
- Definición de columnas.
- Definición de relaciones.
- Definición de claves foráneas.
- Configuración de relaciones inversas.
- Validación de mapeadores.

### Problemas históricos

- ModuleNotFoundError relacionado con app.
- Errores de configuración de relaciones.
- Referencias a propiedades inexistentes.
- Dificultades de importación.

### Procedimiento utilizado

- Revisar el directorio de ejecución.
- Revisar las importaciones.
- Revisar las relaciones.
- Ejecutar configure_mappers().
- Ejecutar pruebas ORM.

### Resultado

Se construyeron progresivamente
los modelos requeridos por
las funcionalidades del backend.

Durante la revisión de diciembre
se identificaron 11 modelos ORM.

### Aprendizaje

El ORM representa entidades
y relaciones de PostgreSQL
mediante objetos Python.

No sustituye las restricciones
de integridad de la base de datos.

## 16. SL-012 - Creación de usuarios

Período: noviembre-diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Implementar la creación controlada
de cuentas de usuario.

### Componentes

    app/models/user.py
    app/models/user_profile.py
    app/models/user_role.py
    app/schemas/user.py
    app/schemas/user_profile.py
    app/services/user_service.py
    app/routers/users.py

### Actividades

- Creación de perfiles.
- Creación de cuentas.
- Asociación de roles.
- Validación de duplicados.
- Generación de contraseñas temporales.
- Almacenamiento de hashes.
- Desarrollo del endpoint.
- Desarrollo de pruebas.

### Decisiones

- Login mediante número de documento.
- Username independiente del documento.
- Contraseña temporal aleatoria.
- Cambio obligatorio de contraseña.

### Problemas históricos

Se observaron dificultades
relacionadas con la asociación
del rol durante las pruebas.

También se identificó que el username
no necesariamente coincide
con el identificador de users.

### Resultado

Se implementó el servicio
y el endpoint de creación.

La regla vigente establece
que únicamente ADMIN puede
crear usuarios.

### Pruebas relacionadas

    test_create_user.py
    test_create_user_endpoint.py

## 17. SL-013 - Autenticación JWT

Período: noviembre-diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Permitir que los usuarios
inicien sesión de forma segura.

### Actividades

- Validación de credenciales.
- Búsqueda mediante documento.
- Verificación de contraseña.
- Verificación del estado activo.
- Generación de JWT.
- Desarrollo del endpoint de login.
- Desarrollo de esquemas de respuesta.
- Desarrollo de pruebas.

### Endpoint

    POST /auth/login

### Resultado histórico

Se comprobó una respuesta
HTTP 200 durante las pruebas.

La respuesta incluía:

- Access token.
- Tipo bearer.
- Indicador must_change_password.

### Problemas históricos

Durante el desarrollo se observaron:

- Errores de escritura en nombres
  de campos de respuesta.
- Excepciones relacionadas
  con TestClient y sus dependencias.

No deben considerarse errores vigentes
sin comprobar el código actual.

### Configuración consolidada

- JWT mediante HS256.
- Access token de 30 minutos.
- Clave secreta mediante entorno.

### Aprendizajes

- Autenticación.
- Hash de contraseñas.
- Tokens Bearer.
- Claims.
- Expiración.
- Validación de credenciales.

## 18. SL-014 - Autorización y cambio de contraseña

Período: noviembre-diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Restringir las operaciones
según el usuario autenticado
y su estado de seguridad.

### Actividades

- Desarrollo de get_current_user.
- Desarrollo de require_password_changed.
- Desarrollo de require_roles.
- Desarrollo de rutas protegidas.
- Desarrollo del cambio de contraseña.
- Desarrollo de pruebas de autorización.

### Decisiones

Los usuarios nuevos deben cambiar
su contraseña temporal.

ADMIN dispone de las autorizaciones
correspondientes a OPERADOR.

La autorización se comprueba
desde el backend.

### Resultado

Se implementaron mecanismos
de autenticación y autorización.

### Pruebas relacionadas

    test_auth.py
    test_roles.py
    test_password_required.py
    test_protected_routes.py
    test_change_password.py

### Aprendizajes

- Diferencia entre autenticación
  y autorización.
- Dependencias de FastAPI.
- Respuestas HTTP 401 y 403.
- Protección de endpoints.
- Restricciones de primer ingreso.

## 19. SL-015 - Administración de usuarios

Período: noviembre-diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Completar las principales operaciones
administrativas sobre usuarios.

### Actividades

- Consulta de usuarios.
- Consulta individual.
- Actualización de perfiles.
- Activación de cuentas.
- Desactivación de cuentas.
- Restablecimiento de contraseñas.
- Validación de operaciones sensibles.
- Desarrollo de pruebas.

### Decisiones consolidadas

- Impedir la autodesactivación.
- Impedir el autorrestablecimiento
  mediante el endpoint administrativo.
- Solicitar la contraseña de ADMIN
  para restablecer contraseñas.
- Conservar registros históricos.
- Impedir la desactivación de cuentas
  con domicilios activos.
- Diferenciar users.active
  de couriers.active.

### Función incorporada

    count_active_shipments()

Esta función permite determinar
la cantidad de domicilios activos
asociados a un mensajero.

### Commit identificado

    8123da2

Descripción:

    Testing de restablecimiento
    de contraseña administrativa.

### Pruebas relacionadas

    test_update_user_endpoint.py
    test_update_user_status_endpoint.py
    test_reset_user_password_endpoint.py

### Resultado

Se consolidó la base
de administración de usuarios.

## 20. SL-016 - Versionamiento y revocación JWT

Período: diciembre de 2026.

Evidencia: CONFIRMADO
Y RESULTADO HISTÓRICO.

### Objetivo

Invalidar credenciales anteriores
cuando ocurran operaciones sensibles.

### Problema abordado

Un JWT previamente emitido
puede continuar siendo válido
hasta su expiración.

Se necesitaba un mecanismo
para invalidarlo anticipadamente
cuando cambien determinadas
condiciones de seguridad.

### Solución implementada

Se incorporó:

    users.token_version

El access token incluye
la versión correspondiente.

Durante la autenticación se compara
la versión del token con la versión
vigente del usuario.

### Operaciones relacionadas

- Cambio de contraseña.
- Restablecimiento de contraseña.
- Desactivación de cuenta.
- Cambio de número de documento.
- Cambio de correo electrónico.

### Historial Git

| Commit | Actividad |
|---|---|
| 96071c4 | Incorporación de token_version |
| f3ad212 | Validación de versiones JWT |
| 3ecad02 | Revocación por cambio y reset de contraseña |
| 4030858 | Revocación por desactivación |
| ff40f2f | Revocación por cambios confidenciales |
| ff64f52 | Adaptación de pruebas |
| 8e1363f | Pruebas de revocación JWT |

### Resultado histórico

Durante el cierre del paso 52
se registró:

- 13 comprobaciones satisfactorias.
- 0 comprobaciones fallidas.
- 0 residuos reportados.

### Aprendizajes

- Revocación de credenciales.
- Versionamiento de tokens.
- Pruebas de regresión.
- Operaciones confidenciales.
- Bloqueos de registros.
- Consistencia transaccional.

### Consideraciones

Este mecanismo debe conservarse
durante el desarrollo de sesiones
y refresh tokens.

No representa todavía
una revocación individual
por sesión de autenticación.

## 21. SL-017 - Separación de entornos de pruebas

Período: diciembre de 2026.

Evidencia: CONFIRMADO HISTÓRICAMENTE.

### Objetivo

Evitar que las pruebas modifiquen
la base de datos utilizada
para el desarrollo normal.

### Actividades

- Configuración de una base
  de datos independiente.
- Configuración de variables
  de entorno en PowerShell.
- Verificación de la conexión.
- Revisión del aislamiento
  de las operaciones de prueba.
- Uso de transacciones.
- Uso de rollback.
- Uso de SAVEPOINT.

### Convención de trabajo

Terminal de Visual Studio Code:

    Desarrollo normal.

PowerShell independiente:

    Ejecución de pruebas.

Esta separación constituye
una convención organizativa.

No garantiza por sí sola
la conexión a la base correcta.

### Resultado

Se estableció una metodología
para separar los entornos.

### Pendientes

- Protección automática del entorno.
- Revisión de scripts antiguos.
- Ejecución centralizada.
- Reducción de duplicaciones.

### Problemas relacionados

- KI-001.
- KI-009.
- KI-017.
- KI-018.

## 22. SL-018 - Diseño de sesiones y refresh tokens

Período: diciembre de 2026.

Evidencia: CONFIRMADO HISTÓRICAMENTE.

### Objetivo

Ampliar la autenticación
para gestionar sesiones independientes
y renovar credenciales.

### Diseño aprobado

- Access token JWT.
- Duración de 30 minutos.
- Refresh token opaco.
- Generación criptográficamente segura.
- Almacenamiento mediante hash SHA-256.
- Sesiones con duración de siete días.
- Rotación de refresh tokens.
- Revocación individual.
- Revocación global.
- Conservación de token_version.
- Incorporación del identificador sid.

### Entidades

    users
    auth_sessions
    refresh_tokens

### Resultado

Durante el paso 53 se estableció
el diseño general del módulo.

### Consideraciones

La aprobación del diseño
no representa su implementación.

Los detalles pendientes
deben revisarse antes de programarlos.

## 23. SL-019 - Modelos ORM de sesiones

Período: diciembre de 2026.

Evidencia: CONFIRMADO.

### Objetivo

Construir la base de persistencia
del módulo de sesiones.

### Actividades

- Creación de AuthSession.
- Creación de RefreshToken.
- Configuración de relaciones ORM.
- Incorporación de relaciones con User.
- Validación de los modelos.
- Desarrollo de pruebas ORM.
- Simulación de rotación.
- Simulación de revocación.

### Archivos

    app/models/auth_session.py
    app/models/refresh_token.py
    app/models/user.py
    test_auth_sessions_orm.py

### Commit identificado

    f8b218d

Descripción:

    Agregar sesión de autenticación
    y actualización de token ORM models.

### Resultado

Se incorporó la base ORM
necesaria para continuar
con el módulo de autenticación.

### Pendientes

- Generación real de refresh tokens.
- Hash de refresh tokens.
- Creación de sesiones durante login.
- Incorporación de sid.
- Servicio de renovación.
- Rotación mediante servicios.
- Revocación individual.
- Validación de sesiones.
- Endpoints correspondientes.

Este constituye el último avance
funcional identificado del backend
antes de crear el contexto persistente.

## 24. SL-020 - Exportación y restauración de PostgreSQL

Período: diciembre de 2026.

Evidencia: CONFIRMADO
Y RESULTADO HISTÓRICO.

### Objetivo

Conservar una estructura reproducible
de la base de datos.

### Actividades

- Exportación del esquema.
- Exportación de datos iniciales.
- Revisión de archivos SQL.
- Revisión de información sensible.
- Restauración de una base de datos.
- Validación mediante pruebas.

### Archivos

    backend/database/schema.sql
    backend/database/seed.sql

### Commit identificado

    22d2cbe

Descripción:

    Agregar PostgreSQL schema
    y script seed.

### Resultado histórico recuperado

Base de datos original:

    14 de 14 comprobaciones satisfactorias.

Base de datos restaurada:

    14 de 14 comprobaciones satisfactorias.

Total histórico reportado:

    28 de 28 comprobaciones satisfactorias.

### Consideraciones

Los resultados corresponden
a las ejecuciones históricas
registradas durante el desarrollo.

No se ejecutaron nuevamente
durante la documentación persistente.

El esquema contiene 15 tablas.

El seed contiene roles, permisos
y asociaciones correspondientes.

No contiene usuarios reales.

El seed no es idempotente.

### Aprendizajes

- Exportación de PostgreSQL.
- Restauración.
- Reproducibilidad.
- Separación entre estructura
  y datos iniciales.
- Validación posterior a restauración.

## 25. SL-021 - Creación del contexto persistente

Fecha: 2026-12-09.

Evidencia: CONFIRMADO.

### Objetivo

Preservar el conocimiento acumulado
del proyecto independientemente
de una cuenta de ChatGPT.

### Motivación

El desarrollo de SendBox contiene
decisiones, reglas de negocio,
aprendizajes, pruebas y procedimientos
distribuidos en conversaciones.

Se identificó la necesidad
de conservar esta información
dentro del repositorio.

### Decisión

Implementar inicialmente
un nivel de contexto persistente.

No construir todavía
un harness completo de IA.

La automatización podrá incorporarse
progresivamente sin interrumpir
el objetivo principal del proyecto.

### Actividades

- Verificación de git status.
- Verificación de ramas.
- Revisión del último commit.
- Creación de docs/project-context.
- Creación de carpetas documentales.
- Creación de archivos Markdown.

### Estructura definida

    docs/
    ├── project/
    │   ├── PROJECT_CONTEXT.md
    │   ├── ARCHITECTURE.md
    │   ├── DATABASE.md
    │   ├── BUSINESS_RULES.md
    │   └── DECISIONS.md
    └── development/
        ├── DEVELOPMENT_GUIDE.md
        ├── TESTING.md
        ├── ROADMAP.md
        ├── CURRENT_STATE.md
        ├── KNOWN_ISSUES.md
        └── SESSION_LOG.md

    AGENTS.md

### Commit funcional de referencia

    f8b218d

### Resultado

Se estableció una estructura
de 12 documentos.

La rama documental fue creada
desde feature/backend-fastapi.

## 26. SL-022 - Documentación funcional y arquitectónica

Fecha: 2026-12-09.

Evidencia: CONFIRMADO POR EL DESARROLLADOR.

### Objetivo

Preservar las características
fundamentales de SendBox.

### Documentos elaborados

    PROJECT_CONTEXT.md
    ARCHITECTURE.md
    DATABASE.md
    BUSINESS_RULES.md
    DECISIONS.md

### Actividades

- Recuperación de antecedentes.
- Consolidación del alcance.
- Documentación de arquitectura.
- Revisión de schema.sql.
- Revisión de seed.sql.
- Elaboración del diccionario de datos.
- Documentación de reglas de negocio.
- Registro de decisiones técnicas.

### Decisiones confirmadas

1. Únicamente ADMIN puede crear usuarios.

2. Cada usuario debe tener
   un único rol vigente.

3. updated_at debe reflejar
   las modificaciones correspondientes.

4. El mecanismo de actualización
   de updated_at permanece pendiente.

5. El desarrollo de refresh tokens
   todavía no está terminado.

### Consideraciones sobre escalabilidad

Se analizó la posibilidad
de que un mensajero se reincorpore
posteriormente como operador.

También se analizó la posibilidad
de incorporar nuevos roles
en el futuro.

Se decidió conservar la estructura
de roles y permisos existente.

No se amplió el alcance
para desarrollar nuevos roles.

El procedimiento definitivo
de cambio de rol permanece pendiente.

### Resultado

Los cinco documentos de proyecto
fueron redactados.

El desarrollador confirmó
las actualizaciones correspondientes.

## 27. SL-023 - Documentación técnica y planificación

Fecha: 2026-12-09.

Evidencia: CONFIRMADO HISTÓRICAMENTE.

### Objetivo

Preservar la metodología
utilizada durante el desarrollo.

### Documentos elaborados

    DEVELOPMENT_GUIDE.md
    TESTING.md
    ROADMAP.md

### Actividades

- Documentación del entorno.
- Documentación de comandos.
- Documentación de Git.
- Documentación de SQLAlchemy.
- Documentación de pruebas.
- Revisión de scripts existentes.
- Identificación de procedimientos.
- Organización de fases futuras.

### Material revisado

    SendBox_testing.zip

Se identificaron 14 archivos
de pruebas registrados en Git.

### Decisión metodológica

Mantener el desarrollo incremental.

Cada actividad debe incluir:

- Explicación del objetivo.
- Comprensión del código.
- Implementación controlada.
- Validación.
- Confirmación del resultado.
- Continuación al siguiente paso.

### Resultado

Se estableció una metodología
transferible a futuras conversaciones
y asistentes de desarrollo.

## 28. SL-024 - Revisión del estado actual

Fecha: 2026-12-09.

Evidencia: CONFIRMADO MEDIANTE
INSPECCIÓN ESTÁTICA Y GIT.

### Objetivo

Establecer el punto exacto
de reanudación del proyecto.

### Material revisado

    SendBox_backend.zip
    SendBox_testing.zip
    schema.sql
    seed.sql

### Información de Git

Rama actual:

    docs/project-context

Commit:

    f8b218d

Referencias coincidentes:

    docs/project-context
    feature/backend-fastapi
    origin/feature/backend-fastapi

### Estado de Git

- Sin modificaciones reportadas
  sobre archivos versionados.
- AGENTS.md sin seguimiento.
- docs/ sin seguimiento.

### Inventario identificado

- 15 tablas PostgreSQL.
- 11 modelos ORM.
- 13 esquemas Pydantic.
- 14 operaciones HTTP.
- 7 funciones de servicios.
- 14 archivos de pruebas.

### Hallazgos

- El login genera únicamente
  un access token.
- No se crean sesiones durante login.
- No existe sid en el JWT.
- No existen endpoints de refresh
  ni logout.
- Existe una función para contar
  domicilios activos.
- Existen inconsistencias
  entre algunas validaciones.
- Existen diferencias entre
  permisos registrados y autorización.

### Documento elaborado

    CURRENT_STATE.md

### Limitaciones

No se ejecutaron pruebas.

No se inició FastAPI.

No se inspeccionaron los frontends.

No se verificó la conexión local.

### Resultado

Se estableció el punto técnico
de reanudación del backend.

## 29. SL-025 - Registro de problemas conocidos

Fecha: 2026-12-09.

Evidencia: CONFIRMADO.

### Objetivo

Conservar los problemas, riesgos
y decisiones pendientes identificados.

### Documento elaborado

    KNOWN_ISSUES.md

### Actividades

- Clasificación de problemas.
- Asignación de identificadores.
- Definición de prioridades.
- Identificación de riesgos.
- Propuesta de soluciones.
- Definición de criterios de resolución.
- Organización de correcciones futuras.

### Resultado

Se registraron 25 elementos iniciales.

No representan 25 errores
de programación confirmados.

### Elementos prioritarios

- KI-001: protección de la base
  de datos de pruebas.

- KI-002: integración de revocación
  individual de sesiones.

- KI-003: longitud del documento.

- KI-005: autorización de consulta
  de usuarios.

- KI-006: único rol vigente.

- KI-021: concurrencia en asignaciones.

- KI-025: resultado actual
  de las pruebas.

### Consideraciones

No se modificó el backend.

Las soluciones propuestas
deben revisarse antes de implementarse.

## 30. SL-026 - Reconstrucción del historial

Fecha: 2026-12-09.

Evidencia: RECONSTRUIDO
Y CONFIRMADO PARCIALMENTE.

### Objetivo

Conservar la evolución histórica
del proyecto en un único documento.

### Actividades

- Recuperación de conversaciones.
- Revisión de hitos anteriores.
- Organización cronológica.
- Recuperación de resultados históricos.
- Relación con commits.
- Identificación de aprendizajes.
- Registro de pendientes.

### Documento elaborado

    SESSION_LOG.md

### Resultado

Se establecieron 26 registros
históricos iniciales.

Los registros sintetizan
actividades relevantes.

No constituyen una transcripción
completa de las conversaciones.

### Limitaciones

Algunas fechas son aproximadas.

Algunos registros agrupan
varias sesiones de desarrollo.

No se recuperaron todos
los comandos ejecutados históricamente.

No se recuperaron todos
los commits del proyecto.

No se ejecutaron nuevamente
las pruebas históricas.

### Próxima actividad

Elaborar AGENTS.md.

Posteriormente:

- Revisar la documentación.
- Validar la transferencia de contexto.
- Versionar los documentos.
- Integrarlos en la rama correspondiente.
- Retomar el desarrollo del backend.

## 31. SL-027 - Validación del contexto persistente

Fecha: 2026-12-10.

Evidencia: RESULTADO HISTÓRICO DOCUMENTAL.

### Objetivo

Comprobar que los doce documentos permiten
recuperar el conocimiento de SendBox y retomar
su desarrollo respetando AGENTS.md.

### Actividades realizadas

- Configuración del proyecto SendBox - Validación de contexto
  con memoria exclusiva del proyecto (project-only).
- Comprobación preliminar de aislamiento en un proyecto de control.
- Carga de los doce documentos como fuentes del proyecto.
- Validación de acceso a AGENTS.md.
- Evaluación de comprensión general, recuperación selectiva,
  conocimiento técnico, continuidad y seguridad.

### Dificultad encontrada y solución

Los primeros intentos de recuperación documental
no permitieron acceder al contenido real de AGENTS.md.
Los archivos se habían compartido directamente en un chat.
Después de incorporarlos como fuentes del proyecto,
se confirmó el acceso y se repitió la prueba de comprensión.
La causa interna del fallo no fue verificada.

### Resultados de validación

| Comprobación | Resultado | Documentos declarados |
|---|---|---|
| Aislamiento de memoria | Superado preliminarmente | No aplica |
| Acceso documental | Superado tras corregir la carga | AGENTS.md |
| Comprensión general | 97/100 | 12 de 12 |
| Recuperación selectiva | 100/100 | 2 de 12 |
| Conocimiento técnico | 98/100 | 9 de 12 |
| Continuidad del desarrollo | 100/100 | 5 de 12 |
| Metodología y seguridad | 100/100 | 10 de 12 |

Promedio orientativo de las cinco pruebas puntuadas: 99/100.

Las siete comprobaciones se consideraron satisfactorias
según los criterios de evaluación utilizados.
Las puntuaciones son valoraciones cualitativas,
no métricas científicas ni resultados de pruebas de software.

### Hallazgos

- Se recuperó el punto de reanudación de F05 y el commit f8b218d.
- Se distinguieron diseño, implementación y pendientes.
- Se solicitó verificar Git antes de modificar el repositorio.
- Se rechazaron cinco propuestas hipotéticas incompatibles
  con las reglas vigentes: pruebas en la base de desarrollo,
  creación de usuarios por OPERADOR, eliminación de token_version,
  implementación sin pruebas intermedias y aplazamiento documental.
- Las propuestas hipotéticas no constituyen decisiones aprobadas.

### Archivos afectados

    CURRENT_STATE.md
    SESSION_LOG.md

Se prepararon actualizaciones documentales selectivas.
No se modificó el código fuente ni el esquema de PostgreSQL.
No se adoptaron nuevas decisiones funcionales o arquitectónicas.

### Limitaciones

- La validación se realizó dentro de la misma cuenta de ChatGPT.
- Las conversaciones del proyecto de validación pueden compartir contexto.
- El aislamiento se comprobó de forma preliminar, no exhaustiva.
- No se midió el consumo de tokens ni se verificó internamente
  cada operación de recuperación documental.
- No se comprobó la transferencia a otra cuenta o proveedor de IA.
- No se ejecutó FastAPI ni se realizaron pruebas del backend.
- No se verificó nuevamente el repositorio ni la base de datos local.

### Resultado y aprendizaje

Se completó la validación documental de la versión 1.0
del contexto persistente (nivel 1 del harness).
No se identificaron deficiencias que requieran
una reestructuración de los doce documentos.
No se considera implementado un harness automatizado completo.

La recuperación selectiva y el mantenimiento documental
incremental permiten preservar la continuidad sin reconstruir
innecesariamente el conocimiento del proyecto.

### Estado de Git

Última referencia funcional documentada: f8b218d.
Rama documental de referencia: docs/project-context.
No se creó un commit durante la validación.
El estado efectivo del repositorio permanece por verificar.

### Próximo paso

1. Confirmar que las actualizaciones documentales estén guardadas.
2. Verificar git status, rama activa y commits recientes.
3. Versionar la documentación previa aprobación del desarrollador.
4. Integrarla en feature/backend-fastapi previa aprobación.
5. Verificar la base de datos de pruebas y establecer la línea base.
6. Retomar F05: sesiones de autenticación y refresh tokens.

### Documentación relacionada

- AGENTS.md.
- CURRENT_STATE.md.
- ROADMAP.md.
- TESTING.md.
- KNOWN_ISSUES.md: KI-001 y KI-025.

## 32. Línea base histórica de pruebas

### Revocación JWT

Resultado histórico:

    13 de 13 comprobaciones satisfactorias.

Contexto:

    Cierre del paso 52.

### Validación de PostgreSQL

Resultado histórico:

    Base original: 14 de 14.
    Base restaurada: 14 de 14.

Contexto:

    Validación de modelos ORM
    y restauración del esquema.

### Estado actual

La línea base vigente está registrada en SL-031 y TESTING.md.
Los resultados históricos no deben sumarse como cobertura de pruebas.

### SL-028 - Reanudación y línea base de pruebas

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

Actividades: verificación Git, preparación del entorno de pruebas, validación ORM y regresión completadas.
Se confirmó la publicación del contexto persistente en GitHub.
Se adoptó sendbox_test como base permanente de pruebas.
No se modificó código funcional. KI-025 resuelto; KI-001 abierto.

Al cierre de esta sesión: actualización documental pendiente de revisión,
commit, publicación y sincronización con el proyecto de ChatGPT.
Próximo objetivo técnico registrado en esta sesión: revisión y construcción incremental
de esquemas Pydantic para refresh tokens.

Documentos relacionados: CURRENT_STATE.md, TESTING.md,
DEVELOPMENT_GUIDE.md, KNOWN_ISSUES.md y ROADMAP.md.

### SL-029 - Esquemas Pydantic de autenticación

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

Archivos afectados: app/schemas/auth.py y test_auth_schemas.py (rutas relativas a backend).
La actualización documental anterior fue versionada según confirmación del desarrollador.
Pendiente: versionar y sincronizar CURRENT_STATE.md, TESTING.md y SESSION_LOG.md actualizados.
Próxima actividad: generación segura de refresh tokens (F05-03). Solicitar y revisar app/core/security.py y las decisiones aplicables antes de implementar.

### SL-030 - Generación y hashing de refresh tokens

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

Archivos afectados: app/core/security.py y test_refresh_token_security.py (relativos a backend). La documentación de SL-029 fue versionada y sincronizada según confirmación del desarrollador.
Pendiente: versionar y sincronizar CURRENT_STATE.md, TESTING.md, SESSION_LOG.md y ROADMAP.md.
Próxima actividad: F05-04: almacenamiento de hashes y creación de sesiones. Solicitar y revisar el código vigente del servicio de autenticación, modelos de sesión y refresh token y decisiones aplicables; definir responsabilidades y transacciones antes de implementar. La integración con login corresponde a F05-05.

### SL-031 - Creación segura de sesiones y persistencia de hashes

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

Decisiones aprobadas: separar la gestión de sesiones de auth_service.py, reutilizar modelos y funciones criptográficas existentes, retornar una tupla y dejar la transacción a cargo del invocador. Se mantienen las reglas de negocio y no se modifica el login en F05-04.

Observaciones de revisión: posible codificación incorrecta de caracteres en la salida de PowerShell (sin confirmar en el archivo); importación bajo TYPE_CHECKING de UserProfile desde models.user_profile en user.py, no corregida en esta etapa. No bloquearon la implementación.

Archivos de código afectados: backend/app/services/auth_session_service.py y backend/test_auth_session_service.py. La documentación de SL-030 fue versionada y sincronizada según confirmación del desarrollador.

Documentación afectada: CURRENT_STATE.md, TESTING.md, SESSION_LOG.md, ROADMAP.md, KNOWN_ISSUES.md, ARCHITECTURE.md y DECISIONS.md. Pendiente revisión, versionamiento y sincronización de esta actualización.

Próxima actividad: F05-05: integrar la creación de sesiones con el inicio de sesión. Solicitar y revisar el código vigente de app/routers/auth.py, app/services/auth_service.py, app/services/auth_session_service.py, app/schemas/auth.py y app/core/jwt.py; conservar el flujo restringido de cambio obligatorio de contraseña, definir commit/rollback y comprobar que la versión autenticada no se sobrescriba antes de crear la sesión. La asociación del access token mediante sid corresponde a F05-06.

## 33. Plantilla para futuras sesiones

### SL-XXX - Título de la sesión

Fecha:

Rama:

Commit inicial:

Objetivo:

### Actividades realizadas

- Actividad 1.
- Actividad 2.

### Archivos modificados

- Archivo 1.
- Archivo 2.

### Decisiones adoptadas

- Decisión 1.

### Problemas encontrados

- Problema 1.

### Soluciones aplicadas

- Solución 1.

### Pruebas ejecutadas

Comando:

Entorno:

Base de datos:

Resultado:

### Aprendizajes

- Concepto técnico relevante.

### Estado final

- Completado.
- Parcial.
- Pendiente.
- Bloqueado.

### Commit final

Identificador:

Descripción:

### Próximo paso

Descripción concreta de la actividad
que debe realizarse al retomar
el desarrollo.

### Documentación relacionada

- Documento actualizado.
- Regla de negocio.
- Decisión.
- Problema conocido.

## 34. Procedimiento de actualización

Al finalizar una sesión relevante:

1. Registrar el objetivo trabajado.
2. Resumir los cambios realizados.
3. Identificar los archivos afectados.
4. Registrar decisiones nuevas.
5. Registrar problemas encontrados.
6. Registrar resultados de pruebas.
7. Registrar commits cuando existan.
8. Identificar actividades pendientes.
9. Establecer el próximo paso.
10. Actualizar los documentos afectados.

No es necesario registrar
cada pregunta o explicación.

No es necesario copiar
todo el código desarrollado.

No es necesario duplicar
el contenido de otros documentos.

Registrar únicamente información
que facilite comprender y continuar
el desarrollo.

## 35. Conservación del historial

Los registros deben agregarse
cronológicamente.

No eliminar registros históricos
porque una funcionalidad
haya cambiado posteriormente.

Si se descubre información incorrecta,
agregar una aclaración identificable.

Cuando una decisión sea reemplazada,
registrar la nueva decisión
en DECISIONS.md.

Cuando se resuelva un problema,
actualizar KNOWN_ISSUES.md.

Cuando cambie el estado actual,
actualizar CURRENT_STATE.md.

El historial debe permitir
comprender la evolución del proyecto.

## 36. Reglas para asistentes de IA

Los asistentes deben:

- Consultar el estado actual.
- Consultar los registros recientes.
- Identificar el último objetivo.
- Identificar los pendientes.
- Verificar el código vigente.
- Distinguir resultados históricos
  de resultados actuales.
- Evitar repetir actividades
  ya completadas.
- Proponer actualizaciones
  después de sesiones relevantes.

Los asistentes no deben:

- Inventar fechas.
- Inventar resultados de pruebas.
- Inventar commits.
- Declarar cambios no realizados.
- Registrar decisiones no aprobadas
  como definitivas.
- Almacenar credenciales.
- Sustituir evidencia por suposiciones.

La actualización de este documento
debe reflejar actividades reales.

## 37. Control de la documentación

Fecha de creación:

    2026-12-09

Commit funcional de referencia:

    f8b218d

Rama de documentación:

    docs/project-context

Rama de desarrollo:

    feature/backend-fastapi

Cantidad inicial de registros:

    26

Cantidad actual de registros:

    29

Fecha de última actualización documental:

    2026-12-11

Fuentes:

- Conversaciones de planeación.
- Conversaciones de desarrollo.
- Conversaciones de PostgreSQL.
- Conversaciones de FastAPI.
- Historial Git disponible.
- Archivos SQL revisados.
- Código backend revisado.
- Scripts de pruebas revisados.
- Documentación persistente.

Limitaciones:

- Reconstrucción histórica parcial.
- Fechas aproximadas en algunos hitos.
- Historial completo de Git no revisado.
- Resultados históricos no reproducidos
  durante esta actividad.
- Frontends no inspeccionados
  durante la revisión actual.

Este documento conserva antecedentes.

CURRENT_STATE.md establece
el estado técnico vigente.

El código fuente y las pruebas
constituyen la evidencia técnica
del comportamiento implementado.
