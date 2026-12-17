
# SendBox - Registro de problemas conocidos

## 1. Propósito

Este documento registra los errores,
inconsistencias, riesgos y mejoras
identificados durante el desarrollo
de SendBox.

Sus objetivos son:

- Evitar la pérdida de problemas identificados.
- Facilitar su seguimiento.
- Establecer prioridades.
- Prevenir regresiones.
- Conservar el contexto de las correcciones.
- Evitar investigaciones repetidas.
- Facilitar la continuidad del desarrollo.

No todos los elementos registrados
representan errores confirmados.

Las funcionalidades pendientes de desarrollo
deben consultarse principalmente en ROADMAP.md.

## 2. Categorías

BUG:
    Defecto identificado en el código
    o en el comportamiento del sistema.

INCONSISTENCIA:
    Diferencia entre el código,
    la base de datos, las pruebas
    o las reglas de negocio.

RIESGO:
    Condición que podría generar
    errores, vulnerabilidades
    o problemas de integridad.

DECISIÓN PENDIENTE:
    Comportamiento que requiere
    una definición antes de implementarse.

DEUDA TÉCNICA:
    Implementación susceptible de mejora
    que no necesariamente impide continuar.

## 3. Prioridades

P0 - Crítica:
    Seguridad, integridad de datos
    o impedimentos críticos.

P1 - Esencial:
    Problemas relacionados con
    funcionalidades principales.

P2 - Consolidación:
    Calidad, mantenimiento,
    estabilidad y documentación.

P3 - Complementaria:
    Mejoras que pueden aplazarse.

Las prioridades deben revisarse
según el impacto real del problema.

## 4. Estados

ABIERTO:
    Problema identificado y pendiente.

POR VERIFICAR:
    Requiere inspección adicional
    o reproducción.

EN ANÁLISIS:
    Se está investigando su causa
    o posible solución.

EN CORRECCIÓN:
    Se está implementando una solución.

PENDIENTE DE DECISIÓN:
    Requiere aprobación del comportamiento.

EN VALIDACIÓN:
    Existe una corrección pendiente
    de comprobar mediante pruebas.

RESUELTO:
    La corrección ha sido validada.

APLAZADO:
    Su resolución se ha pospuesto
    de manera consciente.

DESCARTADO:
    Se comprobó que no requiere
    una corrección.

No marcar un problema como RESUELTO
únicamente porque se haya modificado
el código correspondiente.

## 5. Resumen de problemas conocidos

| ID | Descripción | Categoría | Prioridad | Estado |
|---|---|---|---|---|
| KI-001 | Protección de la base de datos de pruebas | RIESGO | P0 | ABIERTO |
| KI-002 | Revocación individual de sesiones no integrada | RIESGO | P0 | ABIERTO |
| KI-003 | Longitud del documento incompatible | INCONSISTENCIA | P1 | ABIERTO |
| KI-004 | Longitudes durante actualización de perfiles | RIESGO | P1 | POR VERIFICAR |
| KI-005 | Permiso de consulta de usuarios | INCONSISTENCIA | P1 | PENDIENTE DE DECISIÓN |
| KI-006 | Un único rol vigente por usuario | INCONSISTENCIA | P1 | ABIERTO |
| KI-007 | Actualización automática de updated_at | INCONSISTENCIA | P2 | ABIERTO |
| KI-008 | Creación del registro operativo Courier | DECISIÓN PENDIENTE | P1 | PENDIENTE DE DECISIÓN |
| KI-009 | Aislamiento de pruebas antiguas | RIESGO | P1 | POR VERIFICAR |
| KI-010 | Conteos globales en pruebas ORM | DEUDA TÉCNICA | P2 | ABIERTO |
| KI-011 | Pruebas dependientes de inspección manual | DEUDA TÉCNICA | P2 | ABIERTO |
| KI-012 | Manejo de contraseñas temporales | RIESGO | P0 | POR VERIFICAR |
| KI-013 | Endpoints de prueba en producción | RIESGO | P2 | ABIERTO |
| KI-014 | Configuración de CORS | RIESGO | P1 | POR VERIFICAR |
| KI-015 | Verificación de correo electrónico | DECISIÓN PENDIENTE | P1 | PENDIENTE DE DECISIÓN |
| KI-016 | Estrategia de migraciones | DEUDA TÉCNICA | P2 | PENDIENTE DE DECISIÓN |
| KI-017 | Ejecución centralizada de pruebas | DEUDA TÉCNICA | P3 | APLAZADO |
| KI-018 | Duplicación de infraestructura de pruebas | DEUDA TÉCNICA | P3 | APLAZADO |
| KI-019 | Dependencias de TestClient | RIESGO | P2 | POR VERIFICAR |
| KI-020 | Autorización mediante códigos de permisos | DEUDA TÉCNICA | P3 | APLAZADO |
| KI-021 | Control de concurrencia en asignaciones | RIESGO | P0 | ABIERTO |
| KI-022 | Cambio de rol y reincorporación | DECISIÓN PENDIENTE | P2 | PENDIENTE DE DECISIÓN |
| KI-023 | Cancelación y reasignación de domicilios | DECISIÓN PENDIENTE | P1 | PENDIENTE DE DECISIÓN |
| KI-024 | Consistencia de evidencias y PostgreSQL | RIESGO | P1 | ABIERTO |
| KI-025 | Resultado actual de las pruebas | RIESGO | P0 | RESUELTO |

Los problemas registrados corresponden
al estado conocido durante la revisión.

No se han reproducido dinámicamente
todos los escenarios descritos.

## 6. KI-001 - Protección de la base de datos de pruebas

Categoría: RIESGO.
Prioridad: P0.
Estado: ABIERTO.
Fase relacionada: F04 y F05.

### Descripción

La selección de la base de datos
de pruebas depende actualmente
de la configuración del entorno.

El módulo app/database.py utiliza
variables de entorno para construir
la conexión con PostgreSQL.

No se identificó una protección
centralizada que impida ejecutar
las pruebas sobre una base de datos
distinta de la esperada.

### Riesgo

Una configuración incorrecta podría
provocar que los scripts operen
sobre la base de datos de desarrollo
o una futura base de producción.

La utilización de rollback no elimina
todos los riesgos asociados.

### Medida preventiva actual

Antes de ejecutar pruebas:

- Configurar el entorno correspondiente.
- Verificar la base de datos efectiva.
- Verificar el usuario de PostgreSQL.
- Detener la ejecución si no corresponde
  al entorno esperado.

Mitigación confirmada el 2026-12-10: base permanente sendbox_test, verificación efectiva de base y usuario, y comprobación previa del nombre de base en el bloque PowerShell de regresión. No existe aún una protección centralizada en los scripts.

Actualización del 2026-12-16 (SL-031): test_auth_session_service.py incorpora una comprobación local de current_database() antes de crear datos. La ejecución autorizada en sendbox_test fue satisfactoria; no se ejecutó el caso de conexión incorrecta. La mitigación no se ha extendido a los otros scripts y KI-001 sigue ABIERTO.

### Solución propuesta

Incorporar una validación automática
del entorno de pruebas.

La validación debe ejecutarse
antes de realizar operaciones
que modifiquen datos.

No confiar únicamente en el nombre
de la terminal utilizada.

### Criterio de resolución

- Las pruebas pueden ejecutarse
  sobre la base de datos autorizada.
- Las pruebas se detienen antes
  de modificar datos si la conexión
  corresponde a otra base de datos.

## 7. KI-002 - Revocación individual de sesiones no integrada

Categoría: RIESGO.
Prioridad: P0.
Estado: ABIERTO.
Fase relacionada: F05.

### Descripción

El mecanismo actual de autenticación
utiliza token_version para invalidar JWT.

Existen modelos ORM para auth_sessions
y refresh_tokens.

Sin embargo, la dependencia
get_current_user todavía no comprueba
la sesión individual del access token.

El JWT actual tampoco contiene sid.

### Riesgo

Si se implementara la revocación
de sesiones sin actualizar
la validación de access tokens,
un JWT podría continuar siendo válido
hasta su expiración, siempre que
token_version permanezca vigente.

### Consideraciones

No representa una falla de un endpoint
de cierre de sesión ya implementado.

Corresponde a un requisito de seguridad
pendiente del módulo en desarrollo.

### Solución prevista

- Asociar el access token con su sesión.
- Comprobar la existencia de la sesión.
- Comprobar el usuario asociado.
- Comprobar la expiración.
- Comprobar la revocación.
- Mantener token_version.
- Integrar la revocación global.
- Crear pruebas de regresión.

### Criterio de resolución

La revocación individual invalida
las credenciales correspondientes
sin afectar sesiones independientes
que deban permanecer activas.

## 8. KI-003 - Longitud del documento incompatible

Categoría: INCONSISTENCIA.
Prioridad: P1.
Estado: ABIERTO.
Fase relacionada: F05.

### Archivos relacionados

    app/schemas/user_profile.py
    app/models/user_profile.py
    app/services/user_service.py
    backend/database/schema.sql

### Descripción

UserProfileCreate permite documentos
con una longitud máxima de 30 caracteres.

PostgreSQL establece:

    numero_documento varchar(20)

### Riesgo

Una solicitud con un documento
de entre 21 y 30 caracteres podría
superar la validación de Pydantic
y ser rechazada posteriormente
por PostgreSQL.

El código HTTP resultante debe
comprobarse mediante una prueba.

### Solución propuesta

Unificar las restricciones de longitud
entre PostgreSQL, SQLAlchemy y Pydantic.

Se recomienda conservar inicialmente
el límite de 20 caracteres,
salvo que exista un requerimiento
que justifique modificarlo.

### Pruebas requeridas

- Documento con longitud mínima.
- Documento con 20 caracteres.
- Documento con 21 caracteres.
- Documento con 30 caracteres.
- Documento duplicado.
- Actualización de documento inválido.

### Criterio de resolución

Los datos inválidos son rechazados
antes de intentar persistirlos.

No se generan modificaciones parciales
ni errores inesperados de PostgreSQL.

## 9. KI-004 - Longitudes durante actualización de perfiles

Categoría: RIESGO.
Prioridad: P1.
Estado: POR VERIFICAR.
Fase relacionada: F05.

### Descripción

Las restricciones de UserProfileUpdate
deben contrastarse con las restricciones
de PostgreSQL y UserProfileCreate.

Campos relacionados:

- nombre.
- numero_documento.
- telefono.
- correo.

### Riesgo

La creación y actualización podrían
aplicar criterios de validación
diferentes para los mismos campos.

### Solución propuesta

Revisar las restricciones de longitud,
nulabilidad y contenido de cada campo.

Mantener la posibilidad de realizar
actualizaciones parciales.

Distinguir entre:

- Campo omitido.
- Campo enviado con NULL.
- Cadena vacía.
- Cadena con espacios.
- Valor que supera la longitud máxima.

### Criterio de resolución

Las operaciones de creación
y actualización respetan las mismas
restricciones de integridad,
considerando sus diferencias funcionales.

## 10. KI-005 - Permiso de consulta de usuarios

Categoría: INCONSISTENCIA.
Prioridad: P1.
Estado: PENDIENTE DE DECISIÓN.
Fase relacionada: F05.

### Archivos relacionados

    app/routers/users.py
    app/dependencies.py
    backend/database/seed.sql

### Descripción

Los endpoints de consulta de usuarios
permiten ADMIN y OPERADOR.

Sin embargo, el seed no asigna
USERS_VIEW al rol OPERADOR.

Existe una diferencia entre
la autorización efectiva del código
y los permisos registrados en PostgreSQL.

### Decisión requerida

Confirmar si OPERADOR puede:

- Consultar el listado de usuarios.
- Consultar usuarios individualmente.
- Consultar determinados campos
  de los perfiles.

### Alternativas

Alternativa A:

Permitir la consulta y actualizar
los permisos registrados.

Alternativa B:

Restringir la consulta de usuarios
exclusivamente a ADMIN.

Alternativa C:

Permitir consultas limitadas
según necesidades operativas.

### Restricción confirmada

Únicamente ADMIN puede crear usuarios.

Esta decisión no debe modificarse
al resolver el permiso de consulta.

### Criterio de resolución

El comportamiento aprobado coincide
con los routers, las pruebas,
los permisos y las reglas de negocio.

## 11. KI-006 - Un único rol vigente por usuario

Categoría: INCONSISTENCIA.
Prioridad: P1.
Estado: ABIERTO.
Fase relacionada: F03 y F05.

### Descripción

Se ha establecido que cada usuario
debe tener un único rol vigente.

La tabla user_roles utiliza
una clave primaria compuesta:

    PRIMARY KEY (user_id, role_id)

Esta estructura permite almacenar
varios roles diferentes para
un mismo usuario.

### Riesgo

La base de datos no impide
por sí sola que un usuario tenga
varios roles simultáneamente.

### Solución propuesta

Evaluar la incorporación de:

    UNIQUE (user_id)

Esta restricción impediría
más de un rol por usuario.

No garantiza por sí sola
que cada usuario tenga al menos uno.

La creación de usuarios y los cambios
de rol deben gestionarse mediante
operaciones transaccionales.

### Consideraciones

Conservar las tablas:

- roles.
- permissions.
- roles_permissions.
- user_roles.

No eliminar la arquitectura RBAC.

La herencia de autorizaciones
de ADMIN sobre OPERADOR
no requiere almacenar dos roles.

### Criterio de resolución

- Cada usuario tiene un único rol vigente.
- No pueden crearse asociaciones múltiples.
- El cambio de rol sigue siendo posible.
- La autorización permanece consistente.

## 12. KI-007 - Actualización automática de updated_at

Categoría: INCONSISTENCIA.
Prioridad: P2.
Estado: ABIERTO.
Fase relacionada: F03.

### Descripción

Las tablas correspondientes contienen
campos updated_at con:

    DEFAULT now()

Este valor predeterminado se aplica
durante la inserción cuando corresponde.

No garantiza la actualización
automática del campo cada vez
que se modifica un registro.

No se identificaron triggers
de actualización en el esquema revisado.

### Alternativas

- Actualización explícita desde servicios.
- Configuración onupdate de SQLAlchemy.
- Trigger de PostgreSQL.

### Consideraciones

Debe elegirse una estrategia coherente
con los mecanismos utilizados
para modificar los registros.

Un trigger puede cubrir modificaciones
realizadas directamente mediante SQL.

Una configuración ORM puede limitarse
a determinadas operaciones realizadas
a través de SQLAlchemy.

### Criterio de resolución

updated_at refleja correctamente
las modificaciones realizadas
según la política aprobada.

created_at conserva su valor original.

## 13. KI-008 - Creación del registro operativo Courier

Categoría: DECISIÓN PENDIENTE.
Prioridad: P1.
Estado: PENDIENTE DE DECISIÓN.
Fase relacionada: F07.

### Descripción

create_user permite crear usuarios
con rol MENSAJERO.

No se identificó dentro de esa función
la creación automática de un registro
en la tabla couriers.

### Decisión requerida

Definir cuándo debe crearse
el registro operativo Courier.

Alternativas:

- Durante la creación del usuario.
- Durante la habilitación operativa.
- Mediante una operación administrativa
  independiente.

### Consideraciones

users.active controla el acceso.

couriers.active controla
la habilitación operativa.

Un registro Courier debe conservarse
cuando existan asignaciones históricas.

### Criterio de resolución

La creación y habilitación de mensajeros
mantiene una relación consistente
entre users, user_roles y couriers.

No se crean registros operativos
duplicados ni asignaciones indebidas.

## 14. KI-009 - Aislamiento de pruebas antiguas

Categoría: RIESGO.
Prioridad: P1.
Estado: POR VERIFICAR.
Fase relacionada: F04 y F05.

### Descripción

Algunas pruebas utilizan SessionLocal
y rollback convencional.

Las pruebas más recientes utilizan
una transacción externa y SAVEPOINT.

Archivos que requieren revisión:

- test_auth.py.
- test_create_user.py.
- test_login.py.
- test_protected_routes.py.

### Riesgo

Si una operación confirma
la transacción mediante commit,
un rollback posterior no puede
deshacer los cambios confirmados.

No se ha demostrado que estos scripts
estén dejando registros persistidos.

### Solución propuesta

Revisar las operaciones ejecutadas
por cada prueba.

Adaptar al patrón de transacción externa
cuando sea necesario.

No modificar pruebas que ya estén
correctamente aisladas sin justificación.

### Criterio de resolución

Las pruebas pueden repetirse
sin dejar registros de negocio
no deseados en PostgreSQL.

## 15. KI-010 - Conteos globales en pruebas ORM

Categoría: DEUDA TÉCNICA.
Prioridad: P2.
Estado: ABIERTO.
Fase relacionada: F05.

### Archivo relacionado

    test_auth_sessions_orm.py

### Descripción

La prueba utiliza conteos globales
de sesiones y refresh tokens.

Algunas comprobaciones esperan
cantidades exactas de registros.

### Riesgo

La presencia de registros anteriores
puede provocar fallos aunque
las operaciones evaluadas
funcionen correctamente.

### Solución propuesta

Limitar los conteos a los usuarios
y sesiones creados por la prueba.

Mantener las comprobaciones
de aislamiento entre sesiones.

No eliminar registros existentes
únicamente para satisfacer los conteos.

### Criterio de resolución

La prueba puede validar sus propios
registros sin depender de cantidades
globales ajenas a su escenario.

## 16. KI-011 - Pruebas dependientes de inspección manual

Categoría: DEUDA TÉCNICA.
Prioridad: P2.
Estado: ABIERTO.

### Archivos relacionados

    test_orm.py
    test_create_user.py

### Descripción

Estos scripts utilizan principalmente
mensajes impresos para comprobar
los resultados obtenidos.

No contienen assert activos
para todas las condiciones relevantes.

### Riesgo

Una ejecución puede finalizar
sin errores de Python, aunque
el resultado funcional no sea
el esperado.

### Solución propuesta

Incorporar comprobaciones explícitas
mediante assert cuando corresponda.

Conservar mensajes útiles
para comprender el comportamiento.

### Criterio de resolución

Los resultados incorrectos pueden
detectarse automáticamente.

## 17. KI-012 - Manejo de contraseñas temporales

Categoría: RIESGO.
Prioridad: P0.
Estado: POR VERIFICAR.
Fase relacionada: F05 y F10.

### Descripción

Los endpoints administrativos
de creación y restablecimiento
devuelven contraseñas temporales.

El endpoint de restablecimiento
incorpora:

    Cache-Control: no-store

Debe revisarse el tratamiento
de todas las respuestas que contienen
credenciales temporales.

### Riesgo

Las contraseñas podrían quedar
almacenadas innecesariamente
en cachés, registros de aplicación
o componentes del frontend.

### Solución propuesta

- Revisar los encabezados HTTP.
- Evitar registrar contraseñas.
- Restringir el acceso administrativo.
- Evitar almacenamiento innecesario.
- Utilizar HTTPS en producción.
- Definir su presentación en la interfaz.

### Criterio de resolución

Las contraseñas temporales se entregan
únicamente mediante operaciones autorizadas
y no se conservan innecesariamente.

## 18. KI-013 - Endpoints de prueba en producción

Categoría: RIESGO.
Prioridad: P2.
Estado: ABIERTO.
Fase relacionada: F13.

### Descripción

El router de autenticación contiene:

    /auth/test-protected
    /auth/test-operator
    /auth/test-courier
    /auth/test-admin

Estos endpoints facilitan
las comprobaciones de seguridad
durante el desarrollo.

### Consideraciones

No representan necesariamente
una vulnerabilidad por sí mismos.

Sin embargo, debe evaluarse
su necesidad en producción.

### Solución propuesta

Determinar si deben:

- Eliminarse.
- Habilitarse únicamente en desarrollo.
- Sustituirse por pruebas de endpoints
  funcionales equivalentes.

### Criterio de resolución

El entorno de producción no expone
rutas de diagnóstico innecesarias.

Las pruebas de autorización
continúan siendo verificables.

## 19. KI-014 - Configuración de CORS

Categoría: RIESGO.
Prioridad: P1.
Estado: POR VERIFICAR.
Fase relacionada: F10.

### Descripción

No se identificó una configuración
explícita de CORSMiddleware
en app/main.py.

### Riesgo

El navegador podría bloquear
solicitudes del frontend web
cuando este y FastAPI utilicen
orígenes diferentes.

### Consideraciones

La configuración dependerá
de la arquitectura efectiva.

Si Nginx sirve el frontend
y la API bajo el mismo origen,
puede no ser necesario habilitar
acceso entre orígenes diferentes.

### Solución propuesta

Definir los orígenes autorizados
durante la integración.

Evitar configuraciones excesivamente
permisivas en producción.

### Criterio de resolución

El frontend autorizado puede
comunicarse correctamente con la API
sin permitir accesos innecesarios
desde otros orígenes.

## 20. KI-015 - Verificación de correo electrónico

Categoría: DECISIÓN PENDIENTE.
Prioridad: P1.
Estado: PENDIENTE DE DECISIÓN.
Fase relacionada: F05.

### Descripción

El esquema contiene email_verified.

La creación de usuarios establece
el correo como no verificado.

La modificación efectiva del correo
restablece dicha condición.

No se identificó un flujo completo
de verificación de correo electrónico.

### Decisiones requeridas

- Determinar si la verificación
  será obligatoria.
- Determinar cuándo debe realizarse.
- Determinar qué operaciones restringe.
- Definir el mecanismo de verificación.
- Evaluar la necesidad de enviar correos.

### Consideraciones

No implementar infraestructura
de correo electrónico sin confirmar
el alcance de esta funcionalidad.

### Criterio de resolución

El comportamiento de email_verified
está definido, documentado y aplicado
de manera consistente.

## 21. KI-016 - Estrategia de migraciones

Categoría: DEUDA TÉCNICA.
Prioridad: P2.
Estado: PENDIENTE DE DECISIÓN.
Fase relacionada: F03 y F13.

### Descripción

El proyecto dispone de:

    backend/database/schema.sql
    backend/database/seed.sql

Estos archivos permiten documentar
y reproducir una estructura inicial.

No se ha establecido una estrategia
completa de migraciones incrementales.

### Riesgo

Los cambios futuros del esquema
podrían resultar difíciles de reproducir
sobre bases de datos existentes.

### Alternativas

- Scripts SQL versionados.
- Alembic.
- Otra estrategia justificada.

### Consideraciones

El seed actual no es idempotente.

No debe ejecutarse repetidamente
sin comprobar el estado existente.

No utilizar create_all como sustituto
automático de una estrategia
de migraciones.

### Criterio de resolución

Los cambios de estructura pueden
aplicarse de manera controlada,
documentada y reproducible.

## 22. KI-017 - Ejecución centralizada de pruebas

Categoría: DEUDA TÉCNICA.
Prioridad: P3.
Estado: APLAZADO.

### Descripción

Las pruebas se ejecutan actualmente
mediante scripts independientes.

No se identificó un ejecutor centralizado
en los archivos revisados.

### Mejora propuesta

Crear un mecanismo que permita:

- Verificar el entorno.
- Ejecutar los scripts.
- Detectar errores.
- Registrar resultados.
- Generar un resumen.
- Facilitar pruebas de regresión.

### Consideraciones

No es obligatorio migrar a pytest
para implementar esta mejora.

La automatización podrá incorporarse
progresivamente como parte
del futuro harness de SendBox.

### Criterio de resolución

Las pruebas pueden ejecutarse
de manera reproducible y controlada
mediante un procedimiento centralizado.

## 23. KI-018 - Duplicación de infraestructura de pruebas

Categoría: DEUDA TÉCNICA.
Prioridad: P3.
Estado: APLAZADO.

### Descripción

Existen patrones repetidos relacionados
con la preparación de usuarios,
autenticación, sesiones, transacciones
y sustitución de dependencias.

### Mejora propuesta

Evaluar la extracción de funciones
o componentes reutilizables.

### Consideraciones

No realizar una refactorización masiva
únicamente para eliminar duplicación.

Primero deben mantenerse estables
las funcionalidades y pruebas existentes.

### Criterio de resolución

La infraestructura compartida reduce
la repetición sin dificultar
la comprensión de las pruebas
ni introducir regresiones.

## 24. KI-019 - Dependencias de TestClient

Categoría: RIESGO.
Prioridad: P2.
Estado: POR VERIFICAR.

### Descripción

Durante el desarrollo se observaron
errores relacionados con TestClient
y componentes de su infraestructura.

requirements.txt contiene dependencias
relacionadas con:

- FastAPI.
- Starlette.
- HTTPX.
- HTTPX2.
- AnyIO.

La coexistencia de HTTPX y HTTPX2
no demuestra por sí sola
una incompatibilidad.

### Procedimiento

Si el error vuelve a presentarse:

1. Registrar el traceback completo.
2. Identificar el script afectado.
3. Comprobar las versiones instaladas.
4. Reproducir el problema.
5. Determinar su causa.
6. Aplicar una corrección mínima.
7. Ejecutar pruebas de regresión.

### Restricción

No actualizar o eliminar dependencias
sin evidencia de que sea necesario.

### Criterio de resolución

Si se confirma un problema vigente,
las pruebas afectadas deben ejecutarse
sin excepciones inesperadas.

Si no puede reproducirse,
registrar el resultado de la revisión.

## 25. KI-020 - Autorización mediante códigos de permisos

Categoría: DEUDA TÉCNICA.
Prioridad: P3.
Estado: APLAZADO.

### Descripción

La estructura PostgreSQL contiene:

- roles.
- permissions.
- roles_permissions.
- user_roles.

Sin embargo, el mecanismo actual
de autorización utiliza require_roles.

No se identificó una implementación
general de require_permission.

### Consideraciones

La autorización actual mediante roles
puede ser suficiente para el alcance
de los tres roles existentes.

No representa necesariamente
un defecto de seguridad.

### Mejora propuesta

Evaluar una autorización basada
en códigos de permisos cuando
el crecimiento del sistema
justifique esta modificación.

### Criterio de resolución

Si se adopta el nuevo mecanismo,
debe mantener las restricciones
existentes y superar las pruebas
de autorización correspondientes.

## 26. KI-021 - Control de concurrencia en asignaciones

Categoría: RIESGO.
Prioridad: P0.
Estado: ABIERTO.
Fase relacionada: F07 y F08.

### Descripción

Los mensajeros pueden tener
un máximo de tres domicilios activos.

La base de datos contiene
una restricción que impide
varias asignaciones activas
para un mismo domicilio.

Sin embargo, no existe una restricción
directa que limite a tres
los domicilios activos por mensajero.

### Riesgo

Cuando se implemente la asignación,
dos solicitudes concurrentes podrían
comprobar la misma disponibilidad
antes de registrar sus operaciones.

Esto podría permitir superar
la capacidad máxima si no existe
un control transaccional adecuado.

### Ejemplo

Un mensajero tiene dos domicilios activos.

Dos solicitudes comprueban
simultáneamente su disponibilidad.

Ambas observan dos domicilios.

Si ambas completan una asignación,
el mensajero podría terminar
con cuatro domicilios activos.

### Solución prevista

- Diseñar la asignación transaccional.
- Evaluar bloqueos de registros.
- Reutilizar count_active_shipments.
- Verificar la disponibilidad
  dentro de la operación controlada.
- Crear pruebas concurrentes.

### Consideraciones

No se ha identificado una falla
reproducida de asignación concurrente.

La funcionalidad de asignación
todavía está pendiente de desarrollo.

### Criterio de resolución

Las solicitudes concurrentes
no permiten superar la capacidad
ni generar asignaciones duplicadas.

## 27. KI-022 - Cambio de rol y reincorporación

Categoría: DECISIÓN PENDIENTE.
Prioridad: P2.
Estado: PENDIENTE DE DECISIÓN.

### Descripción

Un trabajador puede dejar la empresa
y posteriormente reincorporarse
con un rol diferente.

El modelo actual permite conservar
su identidad y registros históricos.

Sin embargo, el procedimiento
de cambio de rol requiere aprobación.

### Reglas propuestas

- Conservar la cuenta existente.
- Mantener un único rol vigente.
- Resolver domicilios pendientes.
- Inhabilitar el registro Courier
  cuando deje de ser mensajero.
- Conservar asignaciones históricas.
- Revocar las credenciales anteriores.
- Realizar el cambio de forma atómica.

### Consideraciones

No es obligatorio crear una tabla
de historial de roles en esta etapa.

No eliminar registros históricos
para permitir un cambio de rol.

### Criterio de resolución

El procedimiento aprobado permite
cambiar el rol de manera segura
sin perder información histórica.

## 28. KI-023 - Cancelación y reasignación de domicilios

Categoría: DECISIÓN PENDIENTE.
Prioridad: P1.
Estado: PENDIENTE DE DECISIÓN.
Fase relacionada: F08.

### Descripción

El sistema contempla los estados:

- CREADO.
- ASIGNADO.
- RECOGIDO.
- ENTREGADO.
- CANCELADO.

Las condiciones especiales
de cancelación y reasignación
todavía requieren definición.

### Decisiones requeridas

- Cancelación antes de la asignación.
- Cancelación después de la asignación.
- Cancelación después de la recogida.
- Tratamiento de devoluciones.
- Reasignación a otro mensajero.
- Cierre de asignaciones activas.
- Conservación de evidencias.
- Liberación de capacidad.

### Consideraciones

No introducir nuevos estados
sin revisar las reglas de negocio.

No eliminar registros históricos
para corregir una asignación.

### Criterio de resolución

Las transiciones autorizadas
están definidas y pueden comprobarse
mediante pruebas.

## 29. KI-024 - Consistencia de evidencias y PostgreSQL

Categoría: RIESGO.
Prioridad: P1.
Estado: ABIERTO.
Fase relacionada: F09.

### Descripción

Las evidencias se representan
mediante referencias a archivos
almacenadas en PostgreSQL.

El almacenamiento físico y las
transacciones de PostgreSQL
son mecanismos independientes.

### Riesgo

Podrían producirse situaciones como:

- Archivo guardado sin registro asociado.
- Registro asociado a un archivo inexistente.
- Cambio de estado sin evidencia válida.
- Archivo duplicado.
- Archivo abandonado después de un error.

### Solución prevista

Definir una estrategia que coordine:

- Validación del archivo.
- Almacenamiento.
- Registro en PostgreSQL.
- Cambio de estado.
- Limpieza ante errores.
- Recuperación de inconsistencias.

### Consideraciones

Un rollback de PostgreSQL no elimina
automáticamente archivos físicos.

No se ha identificado un defecto
reproducido en el almacenamiento.

La funcionalidad todavía debe desarrollarse.

### Criterio de resolución

Los errores durante la recogida
o entrega no dejan inconsistencias
entre evidencias, estados y archivos.

## 30. KI-025 - Resultado actual de las pruebas

Categoría: RIESGO.
Prioridad: P0.
Estado: RESUELTO.
Fase relacionada: F05.

La revisión documental original no contaba con una regresión vigente.
El 2026-12-10 se estableció una línea base en sendbox_test:
14 scripts satisfactorios y 0 fallidos, seis bloques ORM satisfactorios,
12 tablas operativas vacías y conteos iniciales conservados.
HEAD de referencia: 8d3a0be; commit funcional: f8b218d.

Evidencia: salidas y confirmaciones del desarrollador (TESTING.md y SL-028).
Se resuelve la falta de línea base, no la cobertura completa ni KI-001.
Repetir la regresión cuando se introduzcan cambios relevantes.

## 31. Orden recomendado de resolución

### 31.1. Antes de continuar el backend

Revisar prioritariamente:

- KI-001: protección del entorno de pruebas.
- KI-025: resuelto para la línea base del 2026-12-10; mantenerla vigente.

Aplicar las medidas preventivas necesarias
antes de ejecutar operaciones de prueba.

No es obligatorio completar
la automatización de KI-001
para establecer una línea base segura.

### 31.2. Durante autenticación y seguridad

Revisar:

- KI-002: integración de sesiones.
- KI-003: longitud del documento.
- KI-004: validaciones de actualización.
- KI-005: consulta de usuarios.
- KI-006: único rol vigente.
- KI-009: aislamiento de pruebas.
- KI-012: contraseñas temporales.
- KI-015: verificación de correo.

No resolver simultáneamente
todos los problemas.

Agrupar las correcciones únicamente
cuando exista una relación técnica.

### 31.3. Durante la gestión operativa

Revisar:

- KI-008: registro Courier.
- KI-021: concurrencia.
- KI-022: cambio de rol.
- KI-023: cancelación y reasignación.
- KI-024: consistencia de evidencias.

### 31.4. Durante integración y despliegue

Revisar:

- KI-012: contraseñas temporales.
- KI-013: endpoints de prueba.
- KI-014: CORS.
- KI-016: migraciones.

### 31.5. Mejoras de mantenimiento

Evaluar según necesidad:

- KI-007: updated_at.
- KI-010: conteos globales.
- KI-011: comprobaciones manuales.
- KI-017: ejecución centralizada.
- KI-018: infraestructura compartida.
- KI-019: dependencias.
- KI-020: autorización por permisos.

El orden es una propuesta adaptable.

Un problema reproducido puede
requerir una prioridad diferente.

## 32. Problemas históricos

Durante el desarrollo se presentaron
problemas relacionados con:

- Importación del módulo app.
- Configuración de modelos ORM.
- Relaciones entre entidades.
- Existencia de la base de datos.
- Asociación de roles.
- Configuración de pruebas.
- Conflictos de Git.
- Despliegue inicial en Vercel.

Algunos fueron corregidos
durante las sesiones de desarrollo.

No se registran automáticamente
como problemas abiertos.

Si alguno vuelve a presentarse,
debe investigarse y registrarse
con evidencia actual.

## 33. Procedimiento para registrar un problema

Cuando se identifique un problema:

1. Asignar un identificador.
2. Registrar la fecha.
3. Identificar la categoría.
4. Establecer la prioridad.
5. Registrar el estado.
6. Describir el comportamiento.
7. Identificar los archivos afectados.
8. Registrar la evidencia.
9. Identificar el comportamiento esperado.
10. Proponer una solución.
11. Definir las pruebas necesarias.
12. Establecer criterios de resolución.

No confundir una hipótesis
con una causa confirmada.

No registrar secretos ni datos sensibles.

## 34. Plantilla para nuevos problemas

### KI-XXX - Título

Fecha de identificación:

Categoría:

Prioridad:

Estado:

Fase relacionada:

Commit de referencia:

Archivos relacionados:

Descripción:

Comportamiento esperado:

Comportamiento observado:

Pasos de reproducción:

Evidencia:

Impacto:

Causa identificada:

Solución propuesta:

Decisión aprobada:

Pruebas requeridas:

Criterios de resolución:

Commit de corrección:

Fecha de resolución:

Observaciones:

No todos los campos deben completarse
durante la identificación inicial.

Los campos desconocidos deben
permanecer pendientes de verificar.

## 35. Procedimiento de resolución

Antes de corregir un problema:

- Revisar el código vigente.
- Revisar las reglas de negocio.
- Revisar las decisiones existentes.
- Identificar las pruebas relacionadas.
- Reproducir el problema cuando corresponda.
- Confirmar el alcance de la corrección.

Durante la corrección:

- Realizar cambios mínimos y justificados.
- Evitar modificaciones no relacionadas.
- Mantener la integridad de los datos.
- Conservar las restricciones de seguridad.

Después de la corrección:

- Ejecutar las pruebas correspondientes.
- Ejecutar pruebas de regresión.
- Registrar los resultados.
- Actualizar el estado del problema.
- Registrar el commit.
- Actualizar la documentación afectada.

No eliminar el registro de un problema
después de resolverlo.

Conservar su identificador y
la información necesaria para
comprender la corrección.

## 36. Relación con otros documentos

CURRENT_STATE.md:

Describe el estado técnico actual.

ROADMAP.md:

Establece las fases y prioridades
generales del desarrollo.

BUSINESS_RULES.md:

Define el comportamiento esperado.

DECISIONS.md:

Registra las decisiones aprobadas.

TESTING.md:

Describe la metodología y cobertura
de las pruebas.

SESSION_LOG.md:

Registra las actividades realizadas
durante cada sesión.

AGENTS.md:

Establece las instrucciones de trabajo
para asistentes de inteligencia artificial.

Los problemas conocidos no deben
convertirse automáticamente en nuevas
reglas de negocio.

Las soluciones propuestas deben
aprobarse cuando impliquen cambios
funcionales o arquitectónicos.

## 37. Control de la documentación

Fecha de creación: 2026-12-09.

Commit funcional de referencia:

    f8b218d

Rama de documentación:

    docs/project-context

Fuentes:

- SendBox_backend.zip.
- SendBox_testing.zip.
- schema.sql.
- seed.sql.
- CURRENT_STATE.md.
- TESTING.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- ROADMAP.md.
- Conversaciones de desarrollo.

Total inicial de registros: 25.

Limitaciones:

- No se ejecutó FastAPI.
- No se ejecutaron las pruebas.
- No se verificó PostgreSQL localmente.
- No se inspeccionaron los frontends.
- No se reprodujeron todos los riesgos.
- No se modificó el código fuente.

Las prioridades, soluciones propuestas
y criterios de resolución constituyen
una planificación inicial.

Deben revisarse antes de implementar
cada corrección.

No interpretar los 25 registros
como 25 errores de programación
confirmados.
