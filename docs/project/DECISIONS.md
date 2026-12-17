
# SendBox - Registro de decisiones

## 1. Propósito

Este documento registra las decisiones técnicas,
arquitectónicas, funcionales y metodológicas
adoptadas durante el desarrollo de SendBox.

Su finalidad es preservar el razonamiento detrás
de las decisiones y evitar modificaciones
innecesarias sobre aspectos previamente analizados.

Las decisiones pueden evolucionar cuando existan
nuevos requerimientos, problemas técnicos o
necesidades justificadas.

Este documento no sustituye las reglas de negocio
ni la documentación de arquitectura.

## 2. Clasificación de decisiones

Cada decisión posee un identificador ADR
(Architecture Decision Record).

Los estados utilizados son:

- ACEPTADA: decisión vigente.
- PLANIFICADA: decisión adoptada cuya ejecución
  permanece pendiente.
- PROPUESTA: alternativa pendiente de aprobación.
- SUSTITUIDA: decisión reemplazada por otra.
- DESCARTADA: alternativa que no forma parte
  del alcance actual.

El estado de una decisión no representa
necesariamente su estado de implementación.

Una decisión aceptada puede tener componentes
pendientes de desarrollo.

Las justificaciones de este documento incluyen
razonamientos técnicos reconstruidos a partir
de las decisiones adoptadas.

Cuando no exista confirmación suficiente,
la decisión deberá identificarse como propuesta
o pendiente de revisión.

## 3. Decisiones generales del proyecto

### ADR-001. SendBox como proyecto académico y portafolio

Estado: ACEPTADA.

Contexto:

SendBox se desarrolla como proyecto académico
del programa de Análisis y Desarrollo de Software
del SENA.

Decisión:

Desarrollar un sistema funcional que permita
demostrar competencias en análisis, diseño,
programación, bases de datos, seguridad,
pruebas y despliegue.

El proyecto también se utilizará como parte
del portafolio profesional del desarrollador.

Justificación:

- Aplicar los conocimientos adquiridos.
- Comprender el ciclo completo de desarrollo.
- Demostrar competencias mediante un proyecto realista.
- Facilitar futuras oportunidades laborales.

Consecuencias:

El proyecto debe priorizar funcionalidades
completas, calidad del código, documentación
y comprensión de la implementación.

Su posible utilización como proyecto de etapa
productiva requiere aprobación independiente
por parte del SENA.

### ADR-002. Desarrollo y aprendizaje simultáneos

Estado: ACEPTADA.

Contexto:

El desarrollador necesita completar el proyecto
dentro de los tiempos de formación y adquirir
competencias técnicas durante su construcción.

Decisión:

Desarrollar SendBox de manera incremental,
aprendiendo las tecnologías y conceptos
necesarios durante cada etapa.

No esperar a dominar completamente todas
las tecnologías antes de comenzar el proyecto.

Justificación:

- Aprovechar el tiempo disponible.
- Relacionar los conceptos con problemas reales.
- Comprender la integración de las tecnologías.
- Construir un mapa mental del desarrollo
  completo de un sistema.

Consecuencias:

Cada implementación debe acompañarse de
explicaciones técnicas suficientes.

El aprendizaje de algoritmia y programación
debe complementarse con ejercicios independientes.

### ADR-003. Control del alcance

Estado: ACEPTADA.

Decisión:

Priorizar las funcionalidades necesarias para
completar el flujo principal de mensajería.

No incorporar funcionalidades adicionales
sin requerimientos que las justifiquen.

Justificación:

Evitar que el crecimiento innecesario del alcance
retrase la finalización del proyecto.

Consecuencias:

Las funcionalidades complementarias podrán
implementarse posteriormente.

Se aplicará el principio YAGNI:

You Aren't Gonna Need It.

Diseñar para permitir la evolución no significa
implementar anticipadamente todas las posibles
necesidades futuras.

## 4. Decisiones de arquitectura

### ADR-004. Arquitectura cliente-servidor

Estado: ACEPTADA.

Decisión:

Utilizar una arquitectura cliente-servidor
con interfaces independientes, una API central
y una base de datos relacional.

Componentes:

- Frontend web.
- Aplicación móvil.
- Backend.
- Base de datos.

Justificación:

Separar las responsabilidades de presentación,
procesamiento y almacenamiento.

Consecuencias:

Las interfaces deben comunicarse con el backend
mediante la API.

Los clientes no deben acceder directamente
a PostgreSQL.

### ADR-005. React para el frontend web

Estado: ACEPTADA.

Decisión:

Utilizar React, Vite y React Router para
la aplicación web.

Justificación:

- Desarrollo mediante componentes reutilizables.
- Separación de vistas y funcionalidades.
- Ecosistema ampliamente utilizado.
- Integración con APIs REST.
- Utilidad para el portafolio profesional.

Consecuencias:

La aplicación web será utilizada principalmente
por administradores y operadores.

Las validaciones críticas no deben depender
exclusivamente de React.

### ADR-006. React Native y Expo para la aplicación móvil

Estado: ACEPTADA.

Decisión:

Utilizar React Native con Expo para desarrollar
la aplicación móvil de mensajeros.

Justificación:

- Reutilizar conocimientos del ecosistema React.
- Desarrollar interfaces móviles.
- Facilitar las pruebas durante el desarrollo.
- Acceder a funcionalidades del dispositivo,
  como la cámara.

Consecuencias:

La aplicación móvil tendrá una estructura
independiente del frontend web.

Ambas aplicaciones consumirán la API de SendBox.

### ADR-007. Python y FastAPI para el backend

Estado: ACEPTADA.

Decisión:

Utilizar Python y FastAPI para desarrollar
la API del sistema.

Justificación:

- Sintaxis accesible.
- Validación de datos.
- Documentación automática de endpoints.
- Integración con bases de datos relacionales.
- Organización modular.
- Utilidad para el aprendizaje profesional.

Consecuencias:

FastAPI centralizará las reglas de negocio,
la autenticación, la autorización y el acceso
a PostgreSQL.

### ADR-008. PostgreSQL como base de datos

Estado: ACEPTADA.

Decisión:

Utilizar PostgreSQL como sistema gestor
de bases de datos.

Justificación:

- Integridad referencial.
- Transacciones.
- Restricciones de datos.
- Consultas relacionales.
- Tipos de datos adecuados.
- Posibilidad de crecimiento.

Consecuencias:

Las operaciones críticas deben aprovechar
las garantías de integridad de PostgreSQL.

No se contempla sustituir PostgreSQL sin
una necesidad técnica justificada.

### ADR-009. API REST

Estado: ACEPTADA.

Decisión:

Utilizar una API REST sobre HTTP para
la comunicación entre las interfaces
y el backend.

El intercambio habitual de datos utilizará JSON.

La carga de archivos podrá utilizar formatos
apropiados, como multipart/form-data.

Justificación:

- Independencia entre frontend y backend.
- Reutilización de endpoints.
- Facilidad de integración.
- Posibilidad de realizar pruebas independientes.

Consecuencias:

Los endpoints deben mantener contratos claros,
validaciones y códigos de respuesta apropiados.

### ADR-010. Monolito modular

Estado: ACEPTADA.

Decisión:

Mantener un único backend organizado
en módulos funcionales.

No implementar microservicios dentro
del alcance actual.

Justificación:

- Reducir la complejidad operativa.
- Facilitar el aprendizaje.
- Simplificar las pruebas y el despliegue.
- Evitar infraestructura innecesaria.

Consecuencias:

La modularidad debe mantenerse dentro
del código fuente.

La separación futura en servicios independientes
solo deberá evaluarse si existen necesidades
reales que la justifiquen.

### ADR-011. SQLAlchemy, Pydantic y Psycopg

Estado: ACEPTADA.

Decisión:

Utilizar:

- SQLAlchemy para el acceso a datos y ORM.
- Pydantic para los esquemas y validaciones.
- Psycopg como controlador de PostgreSQL.

Justificación:

Separar la representación de datos persistidos,
la validación de información y la comunicación
con la base de datos.

Consecuencias:

Los modelos ORM no deben confundirse con
los esquemas de entrada y salida de la API.

Los servicios deben respetar las reglas
de negocio independientemente de las
validaciones de Pydantic.

### ADR-012. Nginx para el despliegue final

Estado: PLANIFICADA.

Decisión:

Incorporar Nginx al finalizar el desarrollo
e integración de los componentes principales.

Se contempla utilizar un único servidor
dentro del alcance actual.

Justificación:

- Aprender conceptos de despliegue.
- Servir el frontend web compilado.
- Utilizar un proxy inverso para la API.
- Centralizar el acceso HTTP y HTTPS.
- Aproximar el proyecto a un entorno real.

Consecuencias:

Nginx no debe convertirse en un requisito
que bloquee el desarrollo funcional.

Si no es posible completar su implementación
dentro del plazo académico, deberá documentarse
como parte del diseño pendiente de ejecución.

### ADR-013. Vercel no es un requisito actual

Estado: ACEPTADA.

Contexto:

Durante el desarrollo del frontend se realizaron
pruebas de despliegue mediante Vercel.

Decisión:

No priorizar la corrección de problemas
específicos de Vercel mientras su utilización
no sea un requisito académico o funcional.

Justificación:

El objetivo principal es completar el sistema
y mantener un código funcional.

Consecuencias:

Los problemas específicos de Vercel no deben
desviar innecesariamente el desarrollo.

Esto no significa ignorar errores reales
del frontend ni problemas de compilación.

## 5. Decisiones del modelo de datos

### ADR-014. Separación de identidad y acceso

Estado: ACEPTADA.

Decisión:

Separar la información personal del usuario
de sus credenciales de acceso.

Tablas principales:

- user_profiles.
- users.

Justificación:

Diferenciar los datos de identificación
de la información relacionada con
autenticación y acceso.

Consecuencias:

Las operaciones sobre usuarios deben mantener
la consistencia entre ambas entidades.

### ADR-015. Username independiente del documento

Estado: ACEPTADA.

Decisión:

Mantener el username como un identificador
independiente del número de documento.

El inicio de sesión utilizará el número
de documento.

Justificación:

Evitar que el identificador interno dependa
directamente de un dato personal que podría
requerir correcciones posteriores.

Consecuencias:

El username no debe utilizarse como sustituto
del documento en el inicio de sesión actual.

La estrategia exacta de generación del username
debe contrastarse con el código existente.

### ADR-016. Modelo de roles y permisos

Estado: ACEPTADA.

Decisión:

Utilizar un modelo de control de acceso
basado en roles y permisos (RBAC).

Tablas relacionadas:

- users.
- user_roles.
- roles.
- roles_permissions.
- permissions.

Justificación:

Separar los usuarios, sus responsabilidades
y las operaciones autorizadas.

Consecuencias:

El modelo permite reutilizar permisos
y contemplar nuevos roles en el futuro.

Se debe priorizar la autorización mediante
permisos cuando corresponda.

Las restricciones específicas del negocio
deben mantenerse independientemente
de los permisos asignados.

### ADR-017. Un único rol vigente por usuario

Estado: ACEPTADA.

Fecha de confirmación: 2026-12-09.

Decisión:

Cada usuario debe tener exactamente un rol
vigente dentro del alcance actual.

Roles disponibles:

- ADMIN.
- OPERADOR.
- MENSAJERO.

Justificación:

Las responsabilidades actuales del sistema
se encuentran claramente diferenciadas.

Consecuencias:

La estructura relacional puede admitir
múltiples roles, pero esta posibilidad
no forma parte de las reglas actuales.

Debe garantizarse la asignación de un único rol.

La implementación de una restricción UNIQUE
sobre user_roles.user_id permanece pendiente
de evaluación.

Esta decisión no impide incorporar nuevos
roles al catálogo en el futuro.

### ADR-018. Creación de usuarios exclusiva de ADMIN

Estado: ACEPTADA.

Fecha de confirmación: 2026-12-09.

Decisión:

Únicamente el administrador puede crear
usuarios del sistema.

El operador no puede realizar esta operación.

Justificación:

Centralizar la administración de cuentas
y la asignación de responsabilidades.

Consecuencias:

El permiso USERS_CREATE debe permanecer
asociado exclusivamente a ADMIN dentro
del alcance actual.

Los documentos anteriores que atribuyan
esta responsabilidad al operador quedan
desactualizados.

El archivo seed.sql es consistente
con esta decisión.

### ADR-019. Roles predefinidos mediante ENUM

Estado: ACEPTADA.

Decisión:

Mantener el tipo ENUM user_role
en el esquema actual de PostgreSQL.

Justificación:

El catálogo de roles es conocido y limitado
dentro del alcance actual.

Consecuencias:

Incorporar nuevos roles requiere modificar
el ENUM y posiblemente adaptar el backend
y las interfaces.

No se contempla una interfaz de creación
dinámica de roles.

Una migración futura a un catálogo basado
en texto podrá evaluarse si se requiere
mayor flexibilidad.

### ADR-020. Separación de cuenta y registro de mensajero

Estado: ACEPTADA.

Decisión:

Mantener el registro operativo del mensajero
en la tabla couriers.

Cada registro debe estar asociado
a un usuario existente.

Justificación:

No todos los usuarios desempeñan funciones
de mensajería.

Los mensajeros poseen condiciones operativas
independientes de las credenciales de acceso.

Consecuencias:

La cuenta y el registro de mensajero
pueden gestionarse de manera independiente.

Las asignaciones se relacionan con
el registro operativo del mensajero.

### ADR-021. Estados de acceso y operación independientes

Estado: ACEPTADA.

Decisión:

Utilizar dos campos independientes:

- users.active.
- couriers.active.

Justificación:

Un mensajero puede dejar de recibir nuevos
domicilios sin perder inmediatamente
el acceso necesario para finalizar
sus servicios pendientes.

Consecuencias:

users.active controla el acceso al sistema.

couriers.active controla la habilitación
para nuevas operaciones de asignación.

La reactivación de una cuenta no debe
habilitar automáticamente al mensajero.

### ADR-022. Disponibilidad calculada

Estado: ACEPTADA.

Decisión:

No almacenar un campo independiente
de disponibilidad del mensajero.

Calcular la disponibilidad según:

- Estado de la cuenta.
- Estado operativo.
- Rol y autorización.
- Cantidad de domicilios activos.

Justificación:

Evitar inconsistencias entre una disponibilidad
almacenada y la situación real del mensajero.

Consecuencias:

La disponibilidad debe calcularse cuando
sea necesaria.

La validación debe contemplar operaciones
concurrentes.

### ADR-023. Separación de clientes y usuarios

Estado: ACEPTADA.

Decisión:

Registrar los clientes como entidades
independientes de las cuentas de usuario.

Justificación:

Los clientes solicitan servicios de mensajería,
pero no necesitan acceder al sistema
dentro del alcance actual.

Consecuencias:

No se requiere autenticación de clientes.

No se contempla registro público,
portal de clientes ni pagos en línea.

### ADR-024. Direcciones históricas del domicilio

Estado: ACEPTADA.

Decisión:

Almacenar los datos de origen y destino
directamente en shipments.

Mantener las direcciones reutilizables
de clientes en addresses.

Justificación:

Conservar la información correspondiente
al momento en que se solicitó el servicio.

Consecuencias:

Modificar una dirección del cliente
no debe alterar los domicilios anteriores.

El cliente solicitante puede ser diferente
de la persona que entrega o recibe el envío.

### ADR-025. Historial de estados como fuente principal

Estado: ACEPTADA.

Decisión:

Registrar los estados de los domicilios
en shipment_status_history.

No almacenar una columna independiente
de estado_actual en shipments.

Justificación:

- Conservar la trazabilidad.
- Identificar responsables de cambios.
- Evitar duplicación de información.
- Reducir inconsistencias entre estado e historial.

Consecuencias:

El estado actual debe obtenerse del historial
mediante una consulta determinista.

Las consultas e índices deberán revisarse
si el volumen de datos lo requiere.

### ADR-026. Tabla independiente de asignaciones

Estado: ACEPTADA.

Decisión:

Mantener assignments como entidad
independiente de shipments y couriers.

Justificación:

Conservar el historial de asignaciones
y permitir registrar cambios de mensajero
sin perder información anterior.

Consecuencias:

Un domicilio puede poseer varias asignaciones
históricas, pero como máximo una asignación
activa simultáneamente.

Esta decisión refleja el esquema SQL vigente.

Las condiciones funcionales de reasignación
todavía requieren confirmación.

### ADR-027. Evidencias mediante referencias a archivos

Estado: ACEPTADA.

Decisión:

Almacenar en shipment_evidences la referencia
al archivo y sus metadatos.

No almacenar directamente las fotografías
como contenido binario en PostgreSQL.

Justificación:

Separar la información relacional
del almacenamiento de archivos.

Consecuencias:

El backend debe gestionar la validación
y autorización de las evidencias.

La estrategia definitiva de almacenamiento
de archivos permanece pendiente de implementación.

### ADR-028. Conservación de registros históricos

Estado: ACEPTADA.

Decisión:

Priorizar la desactivación y conservación
de registros sobre su eliminación física.

Justificación:

Preservar la trazabilidad y las relaciones
entre usuarios, mensajeros, domicilios,
asignaciones y evidencias.

Consecuencias:

La salida de un trabajador no debe provocar
la eliminación de su historial.

Las operaciones deben respetar las claves
foráneas existentes.

## 6. Decisiones de autenticación y seguridad

### ADR-029. Inicio de sesión mediante documento

Estado: ACEPTADA.

Decisión:

Autenticar al usuario mediante su número
de documento y contraseña.

Justificación:

Utilizar un identificador conocido por
el usuario y único dentro del sistema.

Consecuencias:

El número de documento debe mantenerse único.

El username interno cumple una función
independiente.

### ADR-030. Contraseña temporal aleatoria

Estado: ACEPTADA.

Contexto:

Inicialmente se contempló utilizar el número
de documento como contraseña temporal.

Decisión:

Generar una contraseña temporal aleatoria
al crear una cuenta o restablecer sus
credenciales administrativamente.

Justificación:

El número de documento es un dato predecible
y no constituye una contraseña segura.

Consecuencias:

La propuesta de utilizar el documento como
contraseña temporal queda sustituida.

La contraseña temporal debe protegerse
durante su generación y entrega.

### ADR-031. Cambio obligatorio de contraseña

Estado: ACEPTADA.

Decisión:

Utilizar must_change_password para exigir
el cambio de la contraseña temporal.

Justificación:

Garantizar que el usuario establezca
sus propias credenciales antes de acceder
a las funcionalidades habituales.

Consecuencias:

El backend debe restringir las operaciones
permitidas mientras exista un cambio
obligatorio pendiente.

### ADR-032. Almacenamiento seguro de contraseñas

Estado: ACEPTADA.

Decisión:

Almacenar únicamente hashes seguros
de las contraseñas.

No almacenar contraseñas en texto plano.

Justificación:

Reducir el impacto de una exposición
no autorizada de la base de datos.

Consecuencias:

La verificación debe realizarse mediante
el mecanismo de hashing correspondiente.

El algoritmo y la biblioteca utilizados
deben verificarse en el código actual.

No sustituir el mecanismo existente sin
una evaluación técnica justificada.

### ADR-033. Access tokens JWT

Estado: ACEPTADA.

Decisión:

Utilizar JWT como credencial de acceso
a los endpoints protegidos.

La duración prevista del access token
es de 30 minutos.

Justificación:

Permitir que las interfaces web y móvil
realicen solicitudes autenticadas
mediante la API.

Consecuencias:

El backend debe verificar la validez,
expiración y autorización de cada solicitud.

La validez criptográfica del JWT no sustituye
la comprobación de revocación y estado
de la cuenta.

### ADR-034. Versionado de tokens

Estado: ACEPTADA.

Decisión:

Utilizar token_version para invalidar
credenciales de acceso anteriores.

Justificación:

Un JWT puede permanecer criptográficamente
válido hasta su expiración, incluso después
de que cambien las condiciones de seguridad
de una cuenta.

Consecuencias:

Los cambios relevantes de seguridad deben
invalidar las credenciales anteriores.

El backend debe verificar la versión
correspondiente durante la autorización.

Los eventos exactos de revocación deben
contrastarse con los servicios y pruebas.

### ADR-035. Refresh tokens opacos

Estado: ACEPTADA.

Implementación: en desarrollo.

Decisión:

Utilizar refresh tokens aleatorios y opacos,
asociados a sesiones de autenticación.

Almacenar su hash y no su valor original.

El diseño contempla SHA-256 para el hash
de refresh tokens de alta entropía.

Justificación:

Facilitar la renovación de credenciales
sin almacenar directamente los secretos
de renovación en PostgreSQL.

Consecuencias:

El flujo debe contemplar expiración,
rotación y revocación.

No confundir el hashing de refresh tokens
aleatorios con el hashing de contraseñas.

El flujo completo todavía no está finalizado.

### ADR-036. Sesiones independientes

Estado: ACEPTADA.

Implementación: en desarrollo.

Decisión:

Utilizar las tablas auth_sessions
y refresh_tokens para gestionar
sesiones independientes.

La duración prevista de la sesión
es de siete días.

Justificación:

Permitir la gestión individual de sesiones
y mejorar el control sobre las credenciales.

Consecuencias:

Se contempla:

- Revocación individual.
- Revocación global.
- Rotación de refresh tokens.
- Asociación de tokens a sesiones.
- Invalidación de credenciales anteriores.

Los modelos ORM han sido incorporados.

Precisión aprobada el 2026-12-16 (SL-031): separar la creación y futura gestión de sesiones en app/services/auth_session_service.py, en lugar de ampliar auth_service.py. Se elige por separación de responsabilidades, sin duplicar las funciones criptográficas ni los modelos existentes.

Contrato aprobado: create_auth_session(db, user) retorna (AuthSession, str con el token original). Comprueba usuario existente, activo, versión autenticada vigente y cambio de contraseña cumplido bajo bloqueo del usuario. Persiste el hash y la sesión de siete días en una misma transacción, mediante flush; el invocador conserva la versión autenticada y realiza commit o rollback. La implementación de F05-04 y sus pruebas fueron confirmadas por el desarrollador.

La integración con login, asociación sid, renovación, rotación, revocación y pruebas restantes permanece en desarrollo.

### ADR-037. Rotación de refresh tokens

Estado: ACEPTADA.

Implementación: en desarrollo.

Decisión:

Sustituir el refresh token utilizado
por uno nuevo durante una renovación válida.

Justificación:

Reducir las posibilidades de reutilización
de credenciales de renovación anteriores.

Consecuencias:

La renovación debe ser transaccional.

Una sesión no debe tener más de un refresh
token sin utilizar simultáneamente.

El comportamiento exacto ante reutilización
debe verificarse antes de cerrar el módulo.

### ADR-038. Autorización centralizada en el backend

Estado: ACEPTADA.

Decisión:

FastAPI debe ser responsable de comprobar
los permisos y restricciones de acceso.

Justificación:

Los controles visuales del frontend
pueden ser omitidos mediante solicitudes
directas a la API.

Consecuencias:

Ocultar botones no constituye un mecanismo
de autorización suficiente.

Las operaciones deben comprobar permisos,
estado del usuario y reglas de negocio.

Se debe evitar duplicar innecesariamente
la lógica de autorización.

### ADR-039. Protección de secretos

Estado: ACEPTADA.

Decisión:

Utilizar variables de entorno para gestionar
credenciales y configuraciones sensibles.

Justificación:

Evitar que los secretos formen parte
del código fuente versionado.

Consecuencias:

No deben incorporarse al repositorio:

- Contraseñas de PostgreSQL.
- Claves secretas de JWT.
- Tokens de acceso.
- Refresh tokens.
- Archivos .env con valores reales.

La documentación debe utilizar ejemplos
sin información confidencial.

## 7. Decisiones operativas

### ADR-040. Simplificación de estados de domicilios

Estado: ACEPTADA.

Decisión:

Utilizar los siguientes estados:

- CREADO.
- ASIGNADO.
- RECOGIDO.
- ENTREGADO.
- CANCELADO.

Flujo principal:

CREADO -> ASIGNADO -> RECOGIDO -> ENTREGADO

Justificación:

Simplificar el seguimiento del servicio
y evitar estados intermedios que generen
expectativas difíciles de verificar.

Consecuencias:

No se contemplan estados independientes
como EN_CAMINO_RECOGIDA o EN_CAMINO_ENTREGA.

Las transiciones especiales deben definirse
antes de su implementación.

### ADR-041. Capacidad máxima del mensajero

Estado: ACEPTADA.

Decisión:

Limitar a tres la cantidad de domicilios
activos simultáneamente por mensajero.

Justificación:

Controlar la carga operativa y evitar
asignaciones excesivas.

Consecuencias:

La capacidad debe comprobarse tanto
en asignaciones administrativas como
en la toma de domicilios.

La validación debe contemplar concurrencia.

### ADR-042. Asignación administrativa y autoasignación

Estado: ACEPTADA.

Decisión:

Permitir que los domicilios sean asignados
por administradores u operadores.

Permitir también que los mensajeros
habilitados tomen domicilios disponibles.

Justificación:

Combinar el control administrativo
con la autonomía operativa del mensajero.

Consecuencias:

Ambos mecanismos deben respetar
las mismas restricciones de capacidad,
disponibilidad y estado del domicilio.

### ADR-043. Dos evidencias fotográficas

Estado: ACEPTADA.

Decisión:

Exigir una evidencia fotográfica de recogida
y una evidencia fotográfica de entrega.

Justificación:

Respaldar las operaciones principales
del servicio y conservar su trazabilidad.

Consecuencias:

Cada domicilio puede tener como máximo
una evidencia de cada tipo.

La obligatoriedad de las evidencias debe
validarse en el backend.

### ADR-044. Desactivación progresiva del mensajero

Estado: ACEPTADA.

Decisión:

Desactivar primero la habilitación operativa
del mensajero y posteriormente su cuenta,
una vez resueltos los domicilios pendientes.

Justificación:

Evitar que el mensajero reciba nuevos
servicios sin impedir la finalización
de los que ya tiene asignados.

Consecuencias:

El sistema debe distinguir entre
desactivación operativa y desactivación
de acceso.

Los detalles de implementación deben
contrastarse con las reglas de negocio.

### ADR-045. Lista de espera como funcionalidad posterior

Estado: PLANIFICADA.

Decisión:

Implementar la lista de espera después
de completar el flujo principal de domicilios.

La lista utilizará un orden de llegada
de tipo FIFO.

Justificación:

La lista de espera complementa el sistema,
pero no es necesaria para completar
el flujo principal de mensajería.

Consecuencias:

No debe bloquear el desarrollo de las
funcionalidades esenciales.

El esquema actual todavía no contiene
una tabla específica para esta funcionalidad.

## 8. Decisiones de desarrollo y pruebas

### ADR-046. Control de versiones mediante Git

Estado: ACEPTADA.

Decisión:

Utilizar Git y GitHub para mantener
el historial del código fuente.

Organizar el desarrollo mediante ramas
según funcionalidades y necesidades
de integración.

Justificación:

- Preservar el historial de cambios.
- Facilitar la integración.
- Aislar modificaciones.
- Reducir el riesgo sobre versiones estables.

Consecuencias:

Las modificaciones deben registrarse
mediante commits descriptivos.

Los cambios deben verificarse antes
de integrarse en ramas estables.

### ADR-047. Integración de los frontends

Estado: ACEPTADA.

Contexto:

El frontend web y la aplicación móvil
se desarrollaron inicialmente en ramas
independientes.

Decisión:

Integrar ambos componentes mediante
una rama intermedia antes de incorporarlos
a main.

Ramas utilizadas:

- feature/frontend-web.
- feature/frontend-mobile.
- integration/frontend.
- main.

Justificación:

Resolver conflictos y comprobar la
integración antes de modificar main.

Consecuencias:

El procedimiento fue utilizado durante
la integración inicial de los frontends.

No debe interpretarse como una obligación
de recrear permanentemente esas ramas.

### ADR-048. Desarrollo del backend en rama independiente

Estado: ACEPTADA.

Decisión:

Desarrollar FastAPI en la rama:

feature/backend-fastapi.

Justificación:

Aislar el desarrollo del backend mientras
se construyen y verifican sus componentes.

Consecuencias:

La integración con main deberá realizarse
cuando exista una versión suficientemente
validada.

El estado actual de la rama debe comprobarse
mediante Git.

### ADR-049. Entorno virtual de Python

Estado: ACEPTADA.

Decisión:

Utilizar un entorno virtual independiente
para las dependencias del backend.

Ubicación habitual:

backend/.venv

Justificación:

Evitar conflictos entre dependencias
de diferentes proyectos de Python.

Consecuencias:

El entorno virtual no debe versionarse.

Las dependencias necesarias deben quedar
registradas en requirements.txt.

### ADR-050. Separación de bases de datos

Estado: ACEPTADA.

Decisión:

Utilizar una base de datos de desarrollo
y una base de datos independiente
para las pruebas.

Justificación:

Evitar que las pruebas alteren o eliminen
información utilizada durante el desarrollo.

Consecuencias:

Las pruebas automatizadas deben ejecutarse
contra la base de datos de pruebas.

Debe verificarse la configuración efectiva
antes de ejecutar operaciones destructivas.

Utilizar terminales diferentes puede facilitar
la organización, pero no constituye por sí solo
una garantía de aislamiento.

### ADR-051. Pruebas automatizadas del backend

Estado: ACEPTADA.

Decisión:

Desarrollar pruebas automatizadas para
validar los servicios y endpoints.

Se contempla utilizar:

- TestClient de FastAPI.
- Dependencias de base de datos controladas.
- Sesiones de prueba.
- Rollback cuando corresponda.
- Pruebas de regresión.

Justificación:

Detectar errores y evitar que modificaciones
posteriores dañen funcionalidades existentes.

Consecuencias:

Las funcionalidades críticas deben contar
con pruebas apropiadas.

El resultado de una prueba anterior no
garantiza que continúe funcionando después
de nuevas modificaciones.

### ADR-052. Cambios controlados del esquema

Estado: ACEPTADA.

Decisión:

Mantener un control explícito de las
modificaciones del esquema PostgreSQL.

Conservar los archivos SQL de referencia:

- schema.sql.
- seed.sql.

Justificación:

Facilitar la reproducción y comprensión
de la estructura de la base de datos.

Consecuencias:

Las modificaciones deben mantener la
consistencia entre PostgreSQL, modelos ORM
y servicios del backend.

Alembic es una alternativa contemplada
para gestionar migraciones.

Su adopción definitiva debe verificarse.

## 9. Decisiones de documentación e inteligencia artificial

### ADR-053. Contexto persistente dentro del repositorio

Estado: ACEPTADA.

Fecha: 2026-12-09.

Decisión:

Almacenar la documentación del contexto
de SendBox dentro del repositorio Git.

Justificación:

Evitar que el conocimiento acumulado
dependa exclusivamente de una cuenta
o conversación de ChatGPT.

Consecuencias:

La documentación debe poder consultarse
desde diferentes entornos y asistentes.

Debe actualizarse conforme avance el proyecto.

### ADR-054. Separación de documentos por responsabilidad

Estado: ACEPTADA.

Fecha: 2026-12-09.

Decisión:

Organizar la documentación en:

docs/project/
docs/development/
AGENTS.md

Justificación:

Evitar concentrar todo el conocimiento
del proyecto en un único documento.

Consecuencias:

Cada archivo debe cumplir una función
específica.

La información debe mantenerse consistente
sin duplicaciones innecesarias.

### ADR-055. Identificadores de reglas y decisiones

Estado: ACEPTADA.

Fecha: 2026-12-09.

Decisión:

Identificar las reglas de negocio mediante RN
y las decisiones mediante ADR.

Justificación:

Facilitar la trazabilidad entre:

- Requerimientos.
- Decisiones.
- Implementación.
- Pruebas.
- Documentación.

Consecuencias:

Los identificadores deben mantenerse estables.

Las nuevas reglas y decisiones deben recibir
identificadores independientes.

No reutilizar identificadores eliminados
o sustituidos.

### ADR-056. Contexto persistente antes de un harness completo

Estado: ACEPTADA.

Fecha: 2026-12-09.

Decisión:

Comenzar por un nivel básico de contexto
persistente y documentación reutilizable.

No desarrollar todavía un harness completo
de agentes autónomos.

Justificación:

La prioridad actual es completar SendBox
y preservar el conocimiento acumulado.

Consecuencias:

El proyecto podrá incorporar posteriormente
automatizaciones, validaciones y herramientas
adicionales.

La documentación persistente no debe
confundirse con un harness completo.

### ADR-057. Desarrollo incremental asistido por IA

Estado: ACEPTADA.

Decisión:

Trabajar mediante pasos pequeños,
explicaciones y validaciones sucesivas.

Justificación:

Permitir que el desarrollador comprenda
las implementaciones y mantenga el control
sobre las decisiones.

Consecuencias:

La IA debe:

- Consultar el contexto existente.
- Revisar el código antes de modificarlo.
- Explicar las implementaciones.
- Identificar riesgos y contradicciones.
- Evitar cambios innecesarios.
- No avanzar sobre decisiones pendientes
  sin autorización.
- Distinguir propuestas de hechos confirmados.

La IA no debe sustituir la comprensión
técnica del desarrollador.

### ADR-058. Verificación de documentación y código

Estado: ACEPTADA.

Decisión:

No considerar una funcionalidad implementada
únicamente porque aparezca documentada.

Justificación:

El diseño, el código y las pruebas pueden
encontrarse en diferentes etapas de avance.

Consecuencias:

La implementación debe verificarse mediante:

- Código fuente.
- Esquema de base de datos.
- Pruebas.
- Historial de Git.
- Resultados de ejecución.

Las contradicciones deben comunicarse
antes de modificar el sistema.

## 10. Decisiones pendientes de aprobación

### ADR-059. Cambio de rol y reincorporación

Estado: PROPUESTA.

Fecha: 2026-12-09.

Propuesta:

Permitir que un usuario cambie de rol
sin crear una nueva cuenta.

Conservar su identidad y sus operaciones
históricas.

Si un mensajero pasa a desempeñar un cargo
administrativo, mantener su registro
en couriers desactivado.

Justificación:

La identidad de una persona no debe depender
del cargo que desempeñe en un momento dado.

Consecuencias previstas:

- Sustitución del rol vigente.
- Conservación del historial.
- Revocación de sesiones anteriores.
- Resolución de domicilios pendientes.
- Reutilización del registro de mensajero
  en una futura reincorporación.

Pendientes:

- Aprobación definitiva de las reglas.
- Verificación de los servicios existentes.
- Definición de restricciones adicionales.
- Implementación y pruebas, si corresponde.

### ADR-060. Restricción de rol único en PostgreSQL

Estado: PROPUESTA.

Contexto:

La tabla user_roles permite actualmente
múltiples asociaciones por usuario.

La regla de negocio establece exactamente
un rol vigente.

Propuesta:

Evaluar una restricción UNIQUE sobre user_id.

Justificación:

Impedir que se almacenen múltiples roles
vigentes para un mismo usuario.

Consecuencias:

La restricción garantizaría como máximo
un rol por usuario.

La existencia obligatoria de un rol debe
garantizarse mediante mecanismos adicionales.

Una futura ampliación a múltiples roles
podría requerir retirar esta restricción.

No modificar el esquema hasta revisar
la implementación existente.

### ADR-061. Actualización automática de updated_at

Estado: PROPUESTA.

Fecha: 2026-12-09.

Contexto:

El esquema actual utiliza DEFAULT now()
para establecer el valor inicial de updated_at.

Esta definición no actualiza automáticamente
el campo durante un UPDATE.

Alternativas:

- Configuración onupdate en SQLAlchemy.
- Trigger en PostgreSQL.
- Actualización explícita desde los servicios.

Propuesta:

Evaluar un mecanismo consistente
de actualización automática.

Justificación:

Garantizar que updated_at represente
la última modificación del registro.

Consecuencias:

Debe revisarse primero la configuración
de los modelos ORM.

La solución definitiva todavía no ha
sido seleccionada.

### ADR-062. Historial específico de roles

Estado: PROPUESTA.

Contexto:

La tabla user_roles almacena la asociación
vigente entre usuarios y roles.

No almacena un historial específico
de cambios de cargo.

Propuesta:

No incorporar una tabla adicional de historial
de roles mientras no exista un requerimiento
que la justifique.

Justificación:

Evitar complejidad adicional dentro
del alcance actual.

Consecuencias:

El sistema puede conservar las operaciones
históricas de un usuario sin conocer
necesariamente las fechas exactas de sus
cambios de rol.

Esta propuesta deberá reconsiderarse si
aparecen requerimientos de auditoría.

## 11. Alternativas sustituidas o descartadas

### ALT-001. Número de documento como contraseña temporal

Estado: SUSTITUIDA.

Motivo:

El número de documento es predecible.

Decisión vigente: ADR-030.

### ALT-002. Creación de usuarios por operadores

Estado: DESCARTADA.

Motivo:

La administración de cuentas corresponde
exclusivamente al administrador.

Decisión vigente: ADR-018.

### ALT-003. Disponibilidad almacenada del mensajero

Estado: DESCARTADA.

Motivo:

Puede generar inconsistencias respecto
a la carga operativa real.

Decisión vigente: ADR-022.

### ALT-004. Estado actual independiente en shipments

Estado: DESCARTADA.

Motivo:

Se decidió utilizar el historial de estados
como fuente principal.

Decisión vigente: ADR-025.

### ALT-005. Estados intermedios de desplazamiento

Estado: DESCARTADA.

Motivo:

Aumentan la complejidad del seguimiento
y pueden generar expectativas operativas
difíciles de garantizar.

Decisión vigente: ADR-040.

### ALT-006. Registro público y acceso de clientes

Estado: DESCARTADA.

Motivo:

El alcance actual corresponde a un sistema
interno de gestión de mensajería.

Decisión vigente: ADR-023.

### ALT-007. Microservicios e infraestructura distribuida

Estado: DESCARTADA.

Motivo:

No existe una necesidad que justifique
su complejidad dentro del alcance actual.

Decisión vigente: ADR-010.

### ALT-008. Gestión dinámica de roles

Estado: DESCARTADA PARA EL ALCANCE ACTUAL.

Motivo:

Los roles y permisos se encuentran
predefinidos.

Esta alternativa puede reconsiderarse
si aparecen nuevos requerimientos.

Decisiones relacionadas:

- ADR-016.
- ADR-017.
- ADR-019.

## 12. Procedimiento para modificar decisiones

Cuando se proponga modificar una decisión:

1. Identificar la decisión existente.
2. Explicar el problema o nuevo requerimiento.
3. Evaluar las alternativas.
4. Identificar los componentes afectados.
5. Evaluar los riesgos.
6. Solicitar aprobación cuando corresponda.
7. Registrar la nueva decisión.
8. Actualizar los documentos relacionados.
9. Implementar las modificaciones.
10. Ejecutar las pruebas correspondientes.

Las decisiones anteriores no deben eliminarse
únicamente porque hayan sido sustituidas.

Deben conservarse como parte del historial
de evolución del proyecto.

Cuando una decisión sea reemplazada,
debe indicarse cuál es la nueva decisión
vigente.

## 13. Plantilla para nuevas decisiones

### ADR-XXX. Título de la decisión

Fecha:

Estado:

Contexto:

Decisión:

Justificación:

Alternativas consideradas:

Consecuencias:

Componentes afectados:

Reglas de negocio relacionadas:

Pruebas relacionadas:

Pendientes:

## 14. Control de la documentación

Fecha de creación: 2026-12-09.

Fuentes de referencia:

- Conversaciones de planificación de SendBox.
- Conversaciones de desarrollo del backend.
- Conversaciones de integración de frontends.
- Documentación académica.
- Esquema PostgreSQL.
- Archivo seed.sql.
- Decisiones confirmadas el 2026-12-09.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DEVELOPMENT_GUIDE.md.
- TESTING.md.
- ROADMAP.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.
- AGENTS.md.

Las decisiones más recientes y confirmadas
prevalecen sobre las decisiones anteriores.

La documentación debe contrastarse con
el código fuente y el estado real del proyecto.

No se deben inventar decisiones históricas
ni presentar propuestas como decisiones
confirmadas.

Las justificaciones reconstruidas deben
revisarse cuando exista información adicional
sobre el contexto original de una decisión.
