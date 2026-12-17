
# SendBox - Hoja de ruta del desarrollo

## 1. Propósito

Este documento establece la planificación general
para completar el desarrollo de SendBox.

Sus objetivos son:

- Organizar las etapas de desarrollo.
- Establecer prioridades.
- Identificar dependencias entre funcionalidades.
- Evitar ampliaciones innecesarias del alcance.
- Facilitar la continuidad del proyecto.
- Orientar el desarrollo hacia un sistema funcional.
- Preparar SendBox como portafolio profesional.

La hoja de ruta debe adaptarse conforme
evolucione el proyecto.

No representa un cronograma contractual
ni establece fechas de entrega definitivas.

## 2. Objetivo final

Completar un sistema de gestión de mensajería
que permita administrar y ejecutar el flujo
principal de domicilios mediante:

- Una aplicación web.
- Una aplicación móvil.
- Una API REST.
- Una base de datos PostgreSQL.
- Mecanismos de autenticación.
- Controles de autorización.
- Reglas de negocio.
- Evidencias fotográficas.
- Pruebas automatizadas.
- Documentación técnica.
- Un entorno de despliegue.

El sistema deberá servir como evidencia
de las competencias adquiridas durante
la formación académica y profesional.

## 3. Principios de planificación

El desarrollo debe priorizar:

1. Funcionalidad.
2. Seguridad.
3. Integridad de los datos.
4. Comprensión técnica.
5. Calidad del código.
6. Pruebas.
7. Documentación.
8. Despliegue.

Estos elementos deben desarrollarse
de manera complementaria.

No deben interpretarse como actividades
completamente independientes.

Las funcionalidades críticas deben
incorporar seguridad y pruebas desde
su implementación inicial.

No implementar funcionalidades adicionales
únicamente porque puedan resultar útiles
en el futuro.

## 4. Clasificación de prioridades

### P0 - Crítica

Actividades necesarias para continuar
el desarrollo de manera segura.

Incluye:

- Autenticación.
- Autorización.
- Integridad de datos.
- Protección del entorno de pruebas.
- Corrección de errores bloqueantes.

### P1 - Esencial

Funcionalidades necesarias para completar
el flujo principal de SendBox.

Incluye:

- Gestión de usuarios.
- Gestión de clientes.
- Gestión de mensajeros.
- Gestión de domicilios.
- Evidencias.
- Integración de interfaces.

### P2 - Consolidación

Actividades necesarias para mejorar
la calidad y presentación del sistema.

Incluye:

- Pruebas integrales.
- Mejoras de experiencia de usuario.
- Documentación técnica.
- Despliegue.
- Preparación del portafolio.

### P3 - Complementaria

Funcionalidades que amplían el sistema
sin bloquear su flujo principal.

Incluye:

- Lista de espera.
- Reportes adicionales.
- Automatizaciones complementarias.
- Mejoras arquitectónicas no indispensables.

La prioridad puede cambiar cuando exista
una necesidad técnica o académica justificada.

## 5. Estados de las fases

Los estados utilizados son:

- PENDIENTE.
- EN DESARROLLO.
- EN VALIDACIÓN.
- BASE DESARROLLADA.
- COMPLETADA.
- BLOQUEADA.
- PLANIFICADA.
- APLAZADA.

BASE DESARROLLADA indica que existe
una implementación inicial relevante,
pero pueden quedar ajustes pendientes.

COMPLETADA requiere cumplir los criterios
de aceptación correspondientes.

El estado detallado de las funcionalidades
debe consultarse en CURRENT_STATE.md.

## 6. Resumen de fases

| ID | Fase | Estado inicial |
|---|---|---|
| F01 | Análisis y diseño | BASE DESARROLLADA |
| F02 | Interfaces web y móvil | BASE DESARROLLADA |
| F03 | Base de datos | BASE DESARROLLADA |
| F04 | Fundamentos del backend | BASE DESARROLLADA |
| F05 | Autenticación y seguridad | EN DESARROLLO |
| F06 | Clientes y direcciones | PENDIENTE |
| F07 | Gestión de mensajeros | PENDIENTE |
| F08 | Gestión de domicilios | PENDIENTE |
| F09 | Evidencias fotográficas | PENDIENTE |
| F10 | Integración web y móvil | PENDIENTE |
| F11 | Pruebas integrales | PENDIENTE |
| F12 | Funcionalidades complementarias | PLANIFICADA |
| F13 | Despliegue | PLANIFICADA |
| F14 | Portafolio profesional | PLANIFICADA |

Los estados corresponden al conocimiento
disponible durante la creación del documento.

No sustituyen una auditoría del código fuente.

## 7. F01 - Análisis y diseño

Prioridad: P1.

Estado: BASE DESARROLLADA.

Objetivo:

Definir los requerimientos, componentes
y comportamientos del sistema.

Trabajo desarrollado:

- Identificación de actores.
- Historias de usuario.
- Requerimientos funcionales.
- Reglas de negocio.
- Diseño de interfaces.
- Modelo conceptual.
- Modelo lógico.
- Diseño de arquitectura.
- Documentación académica.

Actividades de mantenimiento:

- Actualizar requerimientos modificados.
- Resolver contradicciones.
- Registrar nuevas decisiones.
- Precisar reglas de negocio pendientes.

Criterios de aceptación:

- Los actores están identificados.
- El alcance se encuentra definido.
- Las funcionalidades principales
  tienen reglas de negocio claras.
- Las decisiones relevantes están documentadas.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.

## 8. F02 - Interfaces web y móvil

Prioridad: P1.

Estado: BASE DESARROLLADA.

Objetivo:

Construir las interfaces necesarias
para los actores del sistema.

### 8.1. Aplicación web

Tecnologías:

- React.
- Vite.

Actividades:

- Revisar las vistas existentes.
- Verificar la navegación.
- Identificar componentes reutilizables.
- Revisar formularios.
- Identificar datos simulados.
- Adaptar las vistas a los contratos
  definitivos de la API.

### 8.2. Aplicación móvil

Tecnologías:

- React Native.
- Expo.

Actividades:

- Revisar las pantallas existentes.
- Verificar la navegación.
- Revisar el flujo del mensajero.
- Identificar datos simulados.
- Preparar el acceso a la cámara.
- Adaptar las pantallas a los contratos
  definitivos de la API.

### 8.3. Consideraciones

Las interfaces existentes constituyen
una base para la integración posterior.

No reconstruir las interfaces desde cero
sin una necesidad justificada.

No considerar una pantalla funcionalmente
terminada únicamente porque pueda visualizarse.

La conexión real con el backend
se verificará durante F10.

## 9. F03 - Base de datos

Prioridad: P0.

Estado: BASE DESARROLLADA.

Objetivo:

Mantener una estructura relacional
consistente con las reglas de negocio.

Trabajo desarrollado:

- Esquema PostgreSQL.
- Tablas principales.
- Claves primarias.
- Claves foráneas.
- Restricciones de integridad.
- Tipos ENUM.
- Índices.
- Roles y permisos iniciales.
- Tablas de sesiones y refresh tokens.

Archivos de referencia:

    backend/database/schema.sql
    backend/database/seed.sql

Actividades pendientes o por verificar:

- Coherencia entre PostgreSQL y modelos ORM.
- Cobertura de modelos ORM requeridos.
- Estrategia de actualización de updated_at.
- Restricción de un único rol vigente.
- Estrategia de migraciones.
- Revisión de índices según las consultas.
- Integridad de operaciones concurrentes.

No modificar el esquema únicamente
para resolver necesidades hipotéticas.

Criterios de aceptación:

- El esquema puede reproducirse.
- Los datos iniciales pueden cargarse.
- Las relaciones son consistentes.
- Los modelos ORM utilizados coinciden
  con las tablas correspondientes.
- Las restricciones protegen la integridad.
- Las modificaciones están documentadas.

Documento relacionado:

DATABASE.md.

## 10. F04 - Fundamentos del backend

Prioridad: P0.

Estado: BASE DESARROLLADA.

Objetivo:

Establecer una API modular y verificable.

Trabajo desarrollado:

- Configuración de FastAPI.
- Entorno virtual de Python.
- Dependencias del backend.
- Conexión con PostgreSQL.
- Configuración de SQLAlchemy.
- Modelos ORM.
- Esquemas Pydantic.
- Routers.
- Servicios.
- Dependencias de autenticación.
- Infraestructura inicial de pruebas.

Actividades de mantenimiento:

- Revisar dependencias.
- Mantener la organización modular.
- Verificar el manejo de sesiones.
- Evitar duplicación innecesaria.
- Mantener la coherencia con PostgreSQL.
- Mejorar la protección del entorno de pruebas.

Criterios de aceptación:

- FastAPI puede ejecutarse localmente.
- PostgreSQL puede conectarse.
- Los modelos requeridos pueden utilizarse.
- Los endpoints pueden probarse.
- El entorno puede reproducirse.
- Los secretos permanecen protegidos.

Documentos relacionados:

- ARCHITECTURE.md.
- DEVELOPMENT_GUIDE.md.
- TESTING.md.

## 11. F05 - Autenticación y seguridad

Prioridad: P0.

Estado: EN DESARROLLO.

Esta fase constituye la prioridad técnica
inmediata del proyecto.

### 11.1. Gestión de usuarios

Existe código y pruebas relacionados con:

- Creación administrativa de usuarios.
- Consulta de usuarios.
- Actualización de perfiles.
- Activación y desactivación.
- Restablecimiento de contraseñas.
- Asociación de roles.

Actividades:

- Verificar el comportamiento actual.
- Ejecutar las pruebas correspondientes.
- Resolver errores pendientes.
- Confirmar las restricciones de acceso.
- Mantener la coherencia con BUSINESS_RULES.md.

Únicamente ADMIN puede crear usuarios.

### 11.2. Autenticación básica

Existe código y pruebas relacionados con:

- Inicio de sesión mediante documento.
- Validación de contraseña.
- Generación de JWT.
- Validación de JWT.
- Rutas protegidas.
- Cambio obligatorio de contraseña.
- Cambio de contraseña.
- Revocación mediante token_version.

Actividades:

- Conservar los comportamientos existentes.
- Verificar las pruebas de regresión.
- Integrar los cambios de sesiones
  sin perder las validaciones actuales.

### 11.3. Sesiones de autenticación

Existe una base de datos y modelos ORM
para representar:

- auth_sessions.
- refresh_tokens.

También existe:

    backend/test_auth_sessions_orm.py

Esta prueba comprueba operaciones
directas sobre los modelos ORM.

No demuestra por sí sola la implementación
completa de los servicios de autenticación.

Actividades prioritarias:

F05-01:
    Revisar el estado actual del código
    relacionado con sesiones y JWT.

F05-02:
    Verificar los modelos ORM y ejecutar
    test_auth_sessions_orm.py.
    Validado el 2026-12-10: seis bloques satisfactorios en sendbox_test.

F05-03:
    Completar la generación segura
    de refresh tokens.
    Completado: generación y hashing SHA-256, seis bloques específicos y regresión 16/16 confirmados (SL-030).

F05-04:
    Completar el almacenamiento de hashes
    y la creación de sesiones.
    Completado técnicamente: servicio independiente, ocho bloques específicos y regresión 17/17 confirmados (SL-031); pendiente sincronización documental.

F05-05:
    Integrar la creación de sesiones
    con el inicio de sesión.

F05-06:
    Asociar los access tokens
    con la sesión correspondiente.

F05-07:
    Completar el mecanismo de renovación
    de credenciales.

F05-08:
    Implementar o completar la rotación
    transaccional de refresh tokens.

F05-09:
    Verificar el tratamiento de sesiones
    expiradas y revocadas.

F05-10:
    Definir y comprobar el comportamiento
    ante reutilización de refresh tokens.

F05-11:
    Completar la revocación individual
    de sesiones.

F05-12:
    Completar la revocación global.

F05-13:
    Completar el cierre de sesión.

F05-14:
    Integrar la revocación de sesiones
    con los cambios de seguridad
    de las cuentas.

F05-15:
    Verificar las restricciones asociadas
    al cambio obligatorio de contraseña.

F05-16:
    Crear pruebas de servicios
    y endpoints de autenticación.

F05-17:
    Ejecutar las pruebas de regresión.
    Línea base previa a la implementación: 14/14 el 2026-12-10.
    La regresión final de F05 sigue pendiente.

F05-18:
    Actualizar la documentación
    del módulo de autenticación.

El orden anterior es una planificación.

Antes de implementar cada actividad,
debe comprobarse si ya existe código
que resuelva total o parcialmente
el comportamiento correspondiente.

No repetir implementaciones existentes.

### 11.4. Autorización

La implementación revisada utiliza
autorización mediante roles.

ADMIN puede satisfacer restricciones
que permiten el rol OPERADOR.

Esto no implica almacenar dos roles
para el administrador.

Actividades:

- Mantener las restricciones existentes.
- Verificar los endpoints administrativos.
- Comprobar las restricciones del mensajero.
- Evaluar el uso de códigos de permisos
  cuando resulte necesario.
- Evitar refactorizaciones innecesarias
  del mecanismo actual.

### 11.5. Verificación de correo electrónico

El esquema contiene email_verified.

El alcance definitivo del proceso
de verificación debe confirmarse.

Actividades posibles:

- Definir el mecanismo de verificación.
- Determinar cuándo debe exigirse.
- Gestionar el cambio de correo.
- Comprobar las restricciones de acceso.
- Evaluar el envío de notificaciones.

No implementar servicios de correo
sin confirmar previamente su necesidad.

### 11.6. Criterios de aceptación

- Los usuarios pueden autenticarse.
- Los usuarios inactivos no pueden acceder.
- Los roles restringen las operaciones.
- El cambio obligatorio funciona.
- Los JWT anteriores pueden invalidarse.
- Las sesiones pueden crearse.
- Las credenciales pueden renovarse.
- Los refresh tokens pueden rotarse.
- Las sesiones pueden revocarse.
- Las operaciones rechazadas no modifican
  indebidamente el estado de seguridad.
- Las pruebas de regresión son satisfactorias.

No considerar terminada esta fase
únicamente porque el login funcione.

## 12. F06 - Clientes y direcciones

Prioridad: P1.

Estado: PENDIENTE.

Objetivo:

Permitir la gestión de los clientes
que solicitan servicios de mensajería.

### 12.1. Gestión de clientes

Actividades:

F06-01:
    Revisar el modelo ORM Client.

F06-02:
    Definir los esquemas Pydantic.

F06-03:
    Implementar la creación de clientes.

F06-04:
    Implementar la consulta de clientes.

F06-05:
    Implementar la actualización.

F06-06:
    Aplicar las restricciones de autorización.

F06-07:
    Crear pruebas de servicios y endpoints.

### 12.2. Gestión de direcciones

Actividades:

F06-08:
    Revisar la tabla addresses.

F06-09:
    Revisar o completar su modelo ORM.

F06-10:
    Definir los esquemas necesarios.

F06-11:
    Implementar las operaciones requeridas.

F06-12:
    Comprobar la relación con los clientes.

F06-13:
    Crear las pruebas correspondientes.

### 12.3. Criterios de aceptación

- ADMIN y OPERADOR pueden realizar
  las operaciones autorizadas.
- Los clientes pueden registrarse.
- Los clientes pueden consultarse.
- Los datos pueden actualizarse.
- Se exige nombre o razón social.
- Las direcciones se relacionan
  correctamente con sus clientes.
- Los datos históricos de domicilios
  permanecen protegidos.
- Las pruebas son satisfactorias.

## 13. F07 - Gestión de mensajeros

Prioridad: P1.

Estado: PENDIENTE.

Objetivo:

Administrar la disponibilidad operativa
de los mensajeros.

Existe una base de datos y un modelo ORM
para representar mensajeros.

También existen pruebas relacionadas
con la desactivación de sus cuentas.

### 13.1. Actividades

F07-01:
    Revisar la creación del registro
    operativo del mensajero.

F07-02:
    Implementar o completar su consulta.

F07-03:
    Implementar las actualizaciones
    operativas autorizadas.

F07-04:
    Gestionar couriers.active.

F07-05:
    Calcular los domicilios activos.

F07-06:
    Calcular la disponibilidad.

F07-07:
    Aplicar el límite de tres domicilios.

F07-08:
    Verificar la desactivación progresiva.

F07-09:
    Verificar la reactivación independiente
    de la cuenta y del registro operativo.

F07-10:
    Crear pruebas específicas.

### 13.2. Consideraciones

users.active y couriers.active representan
condiciones diferentes.

La disponibilidad no debe almacenarse
como un estado independiente.

El cambio de rol y la reincorporación
de trabajadores requieren confirmación
de las reglas definitivas.

La implementación de estas funcionalidades
no debe anticiparse sin aprobación.

### 13.3. Criterios de aceptación

- Los mensajeros pueden consultarse.
- Su habilitación operativa puede gestionarse.
- La disponibilidad se calcula correctamente.
- No se permiten asignaciones por encima
  de la capacidad establecida.
- Los mensajeros inhabilitados no reciben
  nuevos domicilios.
- Los domicilios pendientes pueden resolverse
  según las reglas de negocio.
- El historial permanece protegido.

## 14. F08 - Gestión de domicilios

Prioridad: P1.

Estado: PENDIENTE.

Objetivo:

Completar el flujo principal de mensajería.

Esta fase depende de la gestión
de clientes y mensajeros.

Existe una estructura PostgreSQL
para domicilios, asignaciones
e historial de estados.

También existe:

    backend/app/services/assignment_service.py

Debe revisarse su contenido antes
de implementar nuevas operaciones
relacionadas con asignaciones.

### 14.1. Creación y consulta

Actividades:

F08-01:
    Revisar el modelo Shipment.

F08-02:
    Definir los esquemas Pydantic.

F08-03:
    Implementar la creación de domicilios.

F08-04:
    Registrar el estado inicial CREADO.

F08-05:
    Implementar la consulta administrativa.

F08-06:
    Implementar la consulta de domicilios
    disponibles para mensajeros.

F08-07:
    Implementar la consulta de domicilios
    asignados al mensajero autenticado.

F08-08:
    Implementar las pruebas correspondientes.

### 14.2. Asignación de domicilios

Actividades:

F08-09:
    Revisar assignment_service.py.

F08-10:
    Completar la asignación administrativa.

F08-11:
    Completar la toma de domicilios
    por parte del mensajero.

F08-12:
    Comprobar la disponibilidad.

F08-13:
    Aplicar el límite de capacidad.

F08-14:
    Impedir asignaciones activas duplicadas.

F08-15:
    Registrar el estado ASIGNADO.

F08-16:
    Garantizar la consistencia transaccional.

F08-17:
    Comprobar operaciones concurrentes.

F08-18:
    Crear las pruebas correspondientes.

### 14.3. Recogida

Actividades:

F08-19:
    Validar la asignación del mensajero.

F08-20:
    Validar el estado del domicilio.

F08-21:
    Integrar la evidencia de recogida.

F08-22:
    Registrar el estado RECOGIDO.

F08-23:
    Crear las pruebas correspondientes.

### 14.4. Entrega

Actividades:

F08-24:
    Validar la asignación del mensajero.

F08-25:
    Comprobar el estado RECOGIDO.

F08-26:
    Integrar la evidencia de entrega.

F08-27:
    Registrar el estado ENTREGADO.

F08-28:
    Resolver el cierre de la asignación
    según las reglas definitivas.

F08-29:
    Comprobar la liberación de capacidad.

F08-30:
    Crear las pruebas correspondientes.

### 14.5. Cancelación

Actividades:

F08-31:
    Confirmar las condiciones de cancelación.

F08-32:
    Aplicar los controles de autorización.

F08-33:
    Registrar el estado CANCELADO.

F08-34:
    Impedir la continuación del flujo normal.

F08-35:
    Resolver la asignación activa
    según las reglas definitivas.

F08-36:
    Comprobar la liberación de capacidad.

F08-37:
    Conservar el historial.

F08-38:
    Crear las pruebas correspondientes.

La cancelación después de la recogida,
la devolución y la reasignación requieren
precisar sus reglas antes de implementarlas.

### 14.6. Historial

Actividades:

- Consultar el estado actual.
- Consultar los cambios de estado.
- Identificar responsables.
- Consultar asignaciones históricas.
- Mantener el orden determinista
  de los registros.

No incorporar estado_actual en shipments
sin reconsiderar la decisión correspondiente.

### 14.7. Criterios de aceptación

El sistema permite completar:

    CREADO
       |
    ASIGNADO
       |
    RECOGIDO
       |
    ENTREGADO

También permite cancelar domicilios
bajo las condiciones autorizadas.

Las operaciones:

- Respetan los permisos.
- Respetan la capacidad.
- Conservan el historial.
- Evitan inconsistencias.
- Gestionan los errores esperados.
- Superan las pruebas correspondientes.

La recogida y entrega no pueden considerarse
completadas hasta integrar las evidencias
definidas en F09.

## 15. F09 - Evidencias fotográficas

Prioridad: P1.

Estado: PENDIENTE.

Objetivo:

Registrar las evidencias de recogida
y entrega de cada domicilio.

Esta fase debe desarrollarse conjuntamente
con las operaciones correspondientes de F08.

### 15.1. Actividades

F09-01:
    Revisar shipment_evidences.

F09-02:
    Revisar o completar el modelo ORM.

F09-03:
    Definir la estrategia de almacenamiento.

F09-04:
    Definir las validaciones de archivos.

F09-05:
    Implementar la carga de evidencias.

F09-06:
    Asociar la evidencia con el domicilio.

F09-07:
    Registrar el usuario responsable.

F09-08:
    Impedir evidencias duplicadas.

F09-09:
    Implementar controles de acceso.

F09-10:
    Integrar la recogida.

F09-11:
    Integrar la entrega.

F09-12:
    Gestionar errores de almacenamiento.

F09-13:
    Evaluar la limpieza de archivos
    cuando una operación no se complete.

F09-14:
    Crear las pruebas correspondientes.

### 15.2. Decisiones pendientes

- Ubicación de almacenamiento.
- Formatos permitidos.
- Tamaño máximo de archivos.
- Política de acceso.
- Corrección o reemplazo de evidencias.
- Retención de archivos.
- Copias de seguridad.

### 15.3. Criterios de aceptación

- Cada domicilio puede registrar
  una evidencia de recogida.
- Cada domicilio puede registrar
  una evidencia de entrega.
- No se permiten duplicados.
- Los archivos se relacionan
  correctamente con PostgreSQL.
- Solo usuarios autorizados pueden acceder.
- La evidencia y el cambio de estado
  mantienen una consistencia adecuada.
- Los errores no dejan archivos
  o registros inconsistentes.

## 16. F10 - Integración web y móvil

Prioridad: P1.

Estado: PENDIENTE.

Objetivo:

Conectar las interfaces existentes
con las funcionalidades reales de FastAPI.

La integración puede realizarse por módulos
conforme los endpoints estén disponibles.

No es obligatorio esperar a completar
todo el backend para comenzar
las primeras pruebas de integración.

### 16.1. Preparación

Actividades:

- Revisar los contratos de la API.
- Configurar la URL del backend.
- Configurar CORS cuando corresponda.
- Definir el manejo de solicitudes.
- Definir el manejo de errores.
- Revisar los datos simulados.
- Identificar componentes reutilizables.

### 16.2. Autenticación

Actividades:

- Integrar el login.
- Gestionar access tokens.
- Gestionar refresh tokens.
- Implementar la renovación.
- Gestionar la expiración de sesiones.
- Integrar el cierre de sesión.
- Integrar el cambio obligatorio.
- Restringir la navegación.
- Gestionar la revocación.

La estrategia de almacenamiento
de credenciales debe evaluarse
según cada plataforma.

No asumir que el almacenamiento
adecuado para React Native es
idéntico al de una aplicación web.

### 16.3. Aplicación web

Integrar:

- Administración de usuarios.
- Gestión de clientes.
- Gestión de direcciones.
- Gestión de mensajeros.
- Creación de domicilios.
- Asignación de domicilios.
- Consulta de estados.
- Cancelación.
- Consulta de evidencias.

Las vistas deben respetar
las responsabilidades de cada rol.

### 16.4. Aplicación móvil

Integrar:

- Login.
- Cambio de contraseña.
- Domicilios disponibles.
- Toma de domicilios.
- Domicilios asignados.
- Recogida.
- Captura de evidencia.
- Entrega.
- Consulta del estado.
- Cierre de sesión.

### 16.5. Criterios de aceptación

- Las interfaces consumen la API real.
- Los datos se almacenan en PostgreSQL.
- Los errores se presentan adecuadamente.
- Las credenciales se gestionan de forma segura.
- Las restricciones de acceso se respetan.
- Los cambios pueden consultarse
  desde las interfaces correspondientes.
- Los datos simulados se eliminan
  donde ya exista una integración real.

## 17. F11 - Pruebas integrales

Prioridad: P2.

Estado: PENDIENTE.

Objetivo:

Comprobar el funcionamiento conjunto
de todos los componentes.

Las pruebas individuales deben realizarse
durante cada fase de implementación.

Esta fase consolida la validación
del sistema completo.

### 17.1. Flujo administrativo

Comprobar:

1. Login del administrador.
2. Creación de usuarios.
3. Creación de operador y mensajero.
4. Gestión de clientes.
5. Creación de domicilios.
6. Asignación.
7. Consulta del progreso.
8. Consulta del resultado.

### 17.2. Flujo del mensajero

Comprobar:

1. Login.
2. Cambio obligatorio de contraseña.
3. Consulta de domicilios disponibles.
4. Toma de domicilio.
5. Consulta de asignaciones.
6. Recogida.
7. Registro de evidencia.
8. Entrega.
9. Registro de evidencia.
10. Liberación de capacidad.

### 17.3. Seguridad

Comprobar:

- Usuarios inactivos.
- Roles incorrectos.
- Tokens expirados.
- Tokens revocados.
- Sesiones revocadas.
- Refresh tokens reutilizados.
- Solicitudes sin autorización.
- Acceso indebido a evidencias.

### 17.4. Integridad

Comprobar:

- Documentos duplicados.
- Correos duplicados.
- Asignaciones duplicadas.
- Capacidad máxima.
- Estados inválidos.
- Operaciones concurrentes.
- Evidencias duplicadas.
- Cancelaciones.
- Conservación del historial.

### 17.5. Criterios de aceptación

- El flujo principal puede completarse.
- Los casos inválidos son rechazados.
- Los datos permanecen consistentes.
- Las interfaces reflejan los resultados.
- No existen errores bloqueantes conocidos.
- Las pruebas críticas son satisfactorias.

Documento relacionado:

TESTING.md.

## 18. F12 - Funcionalidades complementarias

Prioridad: P3.

Estado: PLANIFICADA.

Objetivo:

Incorporar funcionalidades adicionales
después de consolidar el flujo principal.

### 18.1. Lista de espera

La lista de espera utilizará
un mecanismo FIFO.

Actividades:

- Confirmar las reglas definitivas.
- Diseñar el modelo de datos.
- Implementar el registro en la cola.
- Implementar la salida de la cola.
- Comprobar la disponibilidad.
- Implementar la asignación automática.
- Gestionar mensajeros inhabilitados.
- Gestionar la capacidad.
- Comprobar operaciones concurrentes.
- Integrar la aplicación móvil.
- Crear las pruebas correspondientes.

Esta funcionalidad forma parte
del alcance planificado.

No debe bloquear el desarrollo
del flujo principal.

### 18.2. Reportes

Evaluar los reportes necesarios
según los requerimientos confirmados.

Posibles reportes:

- Domicilios registrados.
- Domicilios entregados.
- Domicilios cancelados.
- Domicilios por mensajero.
- Actividad operativa.

Los reportes adicionales deben
considerarse propuestas hasta confirmar
su alcance definitivo.

### 18.3. Mejoras técnicas

Evaluar cuando exista una necesidad:

- Automatización de pruebas.
- Ejecución centralizada.
- Protección automática del entorno.
- Reutilización de infraestructura.
- Migraciones de base de datos.
- Optimización de consultas.
- Autorización basada en permisos.
- Mejoras de documentación.

Las mejoras de seguridad o integridad
que sean necesarias para una fase
no deben aplazarse automáticamente
hasta llegar a F12.

## 19. F13 - Despliegue

Prioridad: P2.

Estado: PLANIFICADA.

Objetivo:

Preparar un entorno que permita ejecutar
SendBox fuera del desarrollo local.

Tecnologías contempladas:

- Nginx.
- FastAPI.
- PostgreSQL.
- React compilado.
- Aplicación móvil.

### 19.1. Preparación

Actividades:

- Seleccionar el entorno de alojamiento.
- Definir la topología definitiva.
- Configurar variables de entorno.
- Preparar PostgreSQL.
- Preparar el backend.
- Compilar el frontend web.
- Preparar el almacenamiento de evidencias.

### 19.2. Nginx

Actividades:

- Instalar y configurar Nginx.
- Servir el frontend web.
- Configurar el proxy inverso.
- Configurar las rutas de la API.
- Configurar HTTPS.
- Revisar límites de carga de archivos.
- Verificar el acceso a las evidencias.

### 19.3. Aplicación móvil

Actividades:

- Configurar la URL de producción.
- Revisar la configuración de Expo.
- Verificar permisos del dispositivo.
- Generar una compilación instalable.
- Probar la aplicación en un dispositivo.

### 19.4. Seguridad y mantenimiento

Actividades:

- Proteger credenciales.
- Configurar permisos de archivos.
- Restringir el acceso a PostgreSQL.
- Gestionar registros de aplicación.
- Configurar copias de seguridad.
- Verificar la restauración.
- Documentar la recuperación del servicio.

### 19.5. Criterios de aceptación

- La aplicación web puede utilizarse.
- La API puede recibir solicitudes.
- PostgreSQL permanece protegido.
- La aplicación móvil puede conectarse.
- Las evidencias pueden gestionarse.
- Las credenciales permanecen protegidas.
- El despliegue puede reproducirse
  mediante documentación suficiente.

Nginx se mantiene como objetivo
de aprendizaje y despliegue.

Si no puede implementarse dentro
del plazo académico, deberá documentarse
su estado real.

No presentar una infraestructura
planificada como si estuviera desplegada.

## 20. F14 - Portafolio profesional

Prioridad: P2.

Estado: PLANIFICADA.

Objetivo:

Presentar SendBox como evidencia
de competencias de desarrollo de software.

### 20.1. Repositorio

Actividades:

- Revisar la organización del repositorio.
- Verificar los archivos necesarios.
- Eliminar información confidencial.
- Revisar el historial de Git.
- Preparar un README.
- Documentar la instalación.
- Documentar las tecnologías utilizadas.

### 20.2. Documentación técnica

Preparar o consolidar:

- Descripción del proyecto.
- Arquitectura.
- Modelo de datos.
- Reglas de negocio.
- Decisiones técnicas.
- Documentación de API.
- Estrategia de pruebas.
- Procedimiento de despliegue.

### 20.3. Demostración

Preparar:

- Capturas de la aplicación web.
- Capturas de la aplicación móvil.
- Diagrama de arquitectura.
- Demostración del flujo principal.
- Video de funcionamiento.
- Datos ficticios de demostración.

### 20.4. Preparación profesional

El desarrollador debe poder explicar:

- El problema que resuelve SendBox.
- Las tecnologías seleccionadas.
- La arquitectura.
- El modelo de datos.
- La comunicación entre componentes.
- La autenticación.
- La autorización.
- Las reglas de negocio.
- Las pruebas.
- Los errores encontrados.
- Las decisiones adoptadas.
- Las mejoras futuras.

### 20.5. Criterios de aceptación

- El proyecto puede presentarse.
- El repositorio es comprensible.
- El flujo principal puede demostrarse.
- Las decisiones técnicas pueden explicarse.
- Las limitaciones están identificadas.
- No se exponen datos confidenciales.

La posible utilización de SendBox
como proyecto de etapa productiva
debe confirmarse con el SENA.

## 21. Dependencias entre fases

Dependencias principales:

    F01 - Análisis y diseño
             |
    F03 - Base de datos
             |
    F04 - Fundamentos del backend
             |
    F05 - Autenticación y seguridad
             |
    F06 - Clientes y direcciones
             |
    F07 - Gestión de mensajeros
             |
    F08 - Gestión de domicilios
             |
    F09 - Evidencias fotográficas
             |
    F10 - Integración web y móvil
             |
    F11 - Pruebas integrales
             |
    F13 - Despliegue
             |
    F14 - Portafolio profesional

F02 proporciona las interfaces utilizadas
durante F10.

F08 y F09 deben coordinarse durante
la implementación de recogida y entrega.

F12 puede desarrollarse después
de consolidar el flujo principal.

El diagrama representa un orden general
de trabajo, no dependencias estrictas
entre todas las actividades.

Algunas fases pueden desarrollarse
de manera paralela o incremental.

## 22. Hitos principales

### H01 - Base técnica estable

Incluye:

- Arquitectura.
- Base de datos.
- Backend inicial.
- Interfaces iniciales.

### H02 - Seguridad funcional

Incluye:

- Autenticación.
- Administración de usuarios.
- Autorización.
- JWT.
- Sesiones.
- Refresh tokens.
- Pruebas de regresión.

### H03 - Gestión operativa del backend

Incluye:

- Clientes.
- Direcciones.
- Mensajeros.
- Domicilios.
- Asignaciones.
- Estados.
- Evidencias.

### H04 - Sistema integrado

Incluye:

- Aplicación web conectada.
- Aplicación móvil conectada.
- Backend funcional.
- PostgreSQL.
- Flujo principal completo.

### H05 - Sistema consolidado

Incluye:

- Pruebas integrales.
- Corrección de errores.
- Validación de seguridad.
- Documentación actualizada.

### H06 - Proyecto presentable

Incluye:

- Despliegue según el alcance alcanzado.
- Repositorio organizado.
- Demostración funcional.
- Documentación técnica.
- Presentación profesional.

Los hitos permiten evaluar avances
sin depender exclusivamente del número
de archivos o líneas de código.

## 23. Próximo objetivo inmediato

Fecha de referencia: 2026-12-16.
Rama: feature/backend-fastapi.

F05-04 completado técnicamente; servicio de creación de sesiones y almacenamiento del hash implementado. Regresión 17/17 en sendbox_test y versionamiento del código confirmados. Pendiente versionar y sincronizar esta actualización documental.

F05-05: integrar la creación de sesiones con el inicio de sesión. Solicitar y revisar el código vigente de app/routers/auth.py, app/services/auth_service.py, app/services/auth_session_service.py, app/schemas/auth.py y app/core/jwt.py; conservar el flujo restringido de cambio obligatorio de contraseña, definir commit/rollback y comprobar que la versión autenticada no se sobrescriba antes de crear la sesión. La asociación del access token mediante sid corresponde a F05-06.
No reconstruir funcionalidades existentes ni eliminar token_version.
KI-001 sigue abierto; verificar la conexión antes de ejecutar pruebas.

## 24. Aprendizaje paralelo

El desarrollo de SendBox debe complementarse
con el estudio independiente de tecnologías.

Áreas prioritarias:

- Algoritmia.
- Python.
- JavaScript.
- TypeScript, cuando corresponda.
- SQL.
- PostgreSQL.
- HTML.
- CSS.
- React.
- React Native.
- APIs REST.
- Git.
- Seguridad.
- Pruebas.
- Despliegue.

El aprendizaje debe orientarse
a comprender y aplicar conceptos.

No es necesario dominar completamente
cada tecnología antes de continuar
con la construcción del proyecto.

El desarrollador podrá organizar
ejercicios independientes para fortalecer
los conocimientos utilizados en SendBox.

## 25. Gestión del tiempo y alcance

El tiempo disponible debe utilizarse
prioritariamente para completar
las funcionalidades esenciales.

Cuando exista una limitación de tiempo:

1. Identificar funcionalidades críticas.
2. Resolver errores bloqueantes.
3. Completar el flujo principal.
4. Validar la seguridad.
5. Completar la integración.
6. Preparar una demostración funcional.
7. Documentar las limitaciones.
8. Aplazar mejoras no indispensables.

No reducir controles de seguridad
o integridad únicamente para acelerar
la finalización del proyecto.

Las funcionalidades aplazadas deben
registrarse de manera explícita.

No establecer porcentajes de avance
sin criterios de medición definidos.

## 26. Funcionalidades fuera del alcance actual

No se contempla implementar actualmente:

- Portal público de clientes.
- Registro público de usuarios.
- Pagos en línea.
- Facturación electrónica.
- Seguimiento GPS en tiempo real.
- Optimización automática de rutas.
- Gestión avanzada de vehículos.
- Microservicios.
- Kubernetes.
- Creación dinámica de roles.
- Harness completo de agentes autónomos.

Estas funcionalidades podrán reconsiderarse
si existen nuevos requerimientos.

No deben incorporarse automáticamente
a la hoja de ruta actual.

## 27. Mantenimiento de la hoja de ruta

La hoja de ruta debe actualizarse cuando:

- Se complete una fase.
- Aparezca un nuevo requerimiento.
- Cambie una prioridad.
- Se identifique una dependencia.
- Aparezca un error bloqueante.
- Se modifique el alcance.
- Se adopte una nueva decisión.

Los detalles de cada sesión deben
registrarse en SESSION_LOG.md.

Los errores pendientes deben registrarse
en KNOWN_ISSUES.md.

El estado técnico debe actualizarse
en CURRENT_STATE.md.

Las decisiones nuevas deben registrarse
en DECISIONS.md.

No convertir ROADMAP.md en un historial
detallado de todas las modificaciones.

## 28. Control de la documentación

Fecha de creación: 2026-12-09.

Fuentes de referencia:

- Planificación de SendBox.
- Requerimientos académicos.
- Conversaciones de desarrollo.
- Esquema PostgreSQL.
- Inventario de archivos del backend.
- Revisión de pruebas.
- Reglas de negocio.
- Decisiones arquitectónicas.
- Objetivos profesionales.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- DEVELOPMENT_GUIDE.md.
- TESTING.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.
- AGENTS.md.

La planificación debe contrastarse
con el estado real del código.

Las actividades pendientes no implican
necesariamente ausencia total de código.

Pueden existir implementaciones parciales
que deban revisarse y reutilizarse.

Los estados de las fases deberán
actualizarse después de comprobar
sus resultados.

Las prioridades y el orden detallado
de actividades constituyen una propuesta
de planificación adaptable.
