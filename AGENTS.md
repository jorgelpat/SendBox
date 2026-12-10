
# SendBox - Instrucciones para asistentes de IA

## 1. Propósito

Este documento establece las instrucciones
que deben seguir los asistentes de inteligencia
artificial que participen en el desarrollo
de SendBox.

Su finalidad es:

- Preservar la continuidad del proyecto.
- Mantener la coherencia técnica.
- Respetar las decisiones existentes.
- Evitar regresiones.
- Facilitar el aprendizaje del desarrollador.
- Reducir la dependencia de conversaciones
  anteriores y cuentas específicas de IA.
- Mantener actualizado el contexto persistente.

Este archivo constituye el punto de entrada
al conocimiento documentado del proyecto.

No sustituye el código fuente,
las reglas de negocio ni las pruebas.

## 2. Identidad del proyecto

Nombre: SendBox.

Tipo: Sistema de gestión de mensajería.

Origen: Proyecto académico del programa
Análisis y Desarrollo de Software (ADSO)
del SENA.

Objetivos principales:

- Construir un sistema funcional.
- Completar los requerimientos académicos.
- Adquirir conocimientos de desarrollo.
- Consolidar un proyecto de portafolio.
- Facilitar futuras oportunidades laborales.

El proyecto debe desarrollarse considerando
tanto su funcionamiento como la comprensión
de los conceptos técnicos utilizados.

## 3. Principios fundamentales

Los asistentes deben respetar
los siguientes principios:

1. Desarrollo incremental.

2. Aprendizaje durante la implementación.

3. Comprensión antes de la ejecución.

4. Seguridad e integridad de datos.

5. Validación mediante pruebas.

6. Conservación de funcionalidades existentes.

7. Simplicidad justificada.

8. Separación de responsabilidades.

9. Documentación actualizada.

10. Decisiones basadas en evidencia.

No introducir complejidad innecesaria.

No desarrollar funcionalidades adicionales
únicamente porque sean técnicamente posibles.

No convertir el proyecto en un sistema
excesivamente complejo para su alcance.

## 4. Mapa del conocimiento

### 4.1. Contexto general

    docs/project/PROJECT_CONTEXT.md

Contiene:

- Descripción del proyecto.
- Objetivos.
- Alcance.
- Actores.
- Tecnologías.
- Propósito académico y profesional.

### 4.2. Arquitectura

    docs/project/ARCHITECTURE.md

Contiene:

- Arquitectura general.
- Componentes.
- Responsabilidades.
- Comunicación.
- Seguridad.
- Despliegue previsto.
- Consideraciones de escalabilidad.

### 4.3. Base de datos

    docs/project/DATABASE.md

Contiene:

- Modelo relacional.
- Tablas.
- Campos.
- Relaciones.
- Restricciones.
- Índices.
- Roles y permisos.
- Datos iniciales.
- Decisiones pendientes.

### 4.4. Reglas de negocio

    docs/project/BUSINESS_RULES.md

Contiene:

- Comportamiento esperado.
- Restricciones funcionales.
- Reglas de autenticación.
- Reglas de usuarios.
- Reglas de mensajeros.
- Reglas de domicilios.
- Reglas de evidencias.
- Funcionalidades previstas.

Las reglas utilizan identificadores RN.

### 4.5. Decisiones

    docs/project/DECISIONS.md

Contiene:

- Decisiones arquitectónicas.
- Decisiones técnicas.
- Decisiones funcionales.
- Justificaciones.
- Alternativas descartadas.
- Decisiones pendientes.

Las decisiones utilizan identificadores ADR.

### 4.6. Guía de desarrollo

    docs/development/DEVELOPMENT_GUIDE.md

Contiene:

- Configuración del entorno.
- Comandos.
- Metodología de trabajo.
- Organización del código.
- Convenciones.
- Procedimientos de Git.
- Consideraciones de seguridad.

### 4.7. Pruebas

    docs/development/TESTING.md

Contiene:

- Estrategia de pruebas.
- Infraestructura existente.
- Inventario de scripts.
- Procedimientos de ejecución.
- Aislamiento de datos.
- Pruebas pendientes.
- Criterios de validación.

### 4.8. Planificación

    docs/development/ROADMAP.md

Contiene:

- Fases de desarrollo.
- Prioridades.
- Dependencias.
- Objetivos pendientes.
- Criterios de finalización.

### 4.9. Estado actual

    docs/development/CURRENT_STATE.md

Contiene:

- Estado técnico conocido.
- Funcionalidades implementadas.
- Funcionalidades pendientes.
- Inventario de componentes.
- Estado de las pruebas.
- Punto de reanudación.

### 4.10. Problemas conocidos

    docs/development/KNOWN_ISSUES.md

Contiene:

- Errores identificados.
- Inconsistencias.
- Riesgos.
- Deuda técnica.
- Decisiones pendientes.
- Prioridades.
- Criterios de resolución.

Los problemas utilizan identificadores KI.

### 4.11. Historial

    docs/development/SESSION_LOG.md

Contiene:

- Evolución del proyecto.
- Actividades realizadas.
- Resultados históricos.
- Aprendizajes.
- Commits relevantes.
- Puntos de reanudación.

Los registros utilizan identificadores SL.


## 5. Recuperación selectiva de contexto

### 5.1. Principio general

Aplicar una estrategia de carga selectiva
y progresiva de contexto.

No leer automáticamente todos los documentos
del proyecto para responder cada solicitud.

Recuperar únicamente la información
necesaria para comprender, implementar
y validar la actividad solicitada.

Ampliar el contexto cuando existan
dependencias, incertidumbres o riesgos.

La reducción del contexto no debe
comprometer la seguridad, la integridad
ni las reglas de negocio.

### 5.2. Clasificación de solicitudes

Antes de recuperar información,
identificar el tipo de solicitud:

- Consulta conceptual.
- Continuación del desarrollo.
- Implementación de funcionalidad.
- Corrección de errores.
- Ejecución de pruebas.
- Modificación de PostgreSQL.
- Consulta de reglas de negocio.
- Consulta de decisiones.
- Configuración del entorno.
- Planificación.
- Despliegue.
- Actualización documental.
- Transferencia completa de contexto.

Seleccionar las fuentes según
la naturaleza de la solicitud.

### 5.3. Niveles de recuperación

Nivel 0 - Consulta conceptual:

Responder utilizando el contexto
disponible cuando la pregunta
no dependa del estado específico
de SendBox.

No consultar archivos innecesariamente.

Nivel 1 - Consulta específica:

Consultar el documento principal
relacionado con la solicitud.

Buscar únicamente las secciones
necesarias cuando las herramientas
disponibles lo permitan.

Nivel 2 - Desarrollo o corrección:

Consultar el estado actual,
las reglas relevantes, el código
relacionado y las pruebas necesarias.

Ampliar el contexto según
las dependencias identificadas.

Nivel 3 - Cambio transversal:

Consultar los documentos y componentes
afectados por modificaciones
arquitectónicas, funcionales
o de seguridad.

Evaluar el impacto antes de implementar.

Nivel 4 - Transferencia completa:

Realizar una revisión general
del contexto persistente.

Consultar los once documentos
cuando sea necesario para validar
la comprensión integral del proyecto.

Este nivel no debe utilizarse
para todas las solicitudes.

### 5.4. Enrutador de contexto

Utilizar la siguiente tabla
para localizar información.

| Tema | Documento principal | Complementarios |
|---|---|---|
| Contexto general | PROJECT_CONTEXT.md | ARCHITECTURE.md |
| Continuación del desarrollo | CURRENT_STATE.md | ROADMAP.md, SESSION_LOG.md |
| Autenticación y JWT | ARCHITECTURE.md | BUSINESS_RULES.md, DECISIONS.md |
| Refresh tokens | ARCHITECTURE.md | DATABASE.md, CURRENT_STATE.md, TESTING.md |
| PostgreSQL | DATABASE.md | BUSINESS_RULES.md, DECISIONS.md |
| Modelos ORM | DATABASE.md | ARCHITECTURE.md, TESTING.md |
| Reglas funcionales | BUSINESS_RULES.md | DECISIONS.md |
| Usuarios y roles | BUSINESS_RULES.md | DATABASE.md, ARCHITECTURE.md |
| Mensajeros | BUSINESS_RULES.md | DATABASE.md, KNOWN_ISSUES.md |
| Domicilios | BUSINESS_RULES.md | DATABASE.md, KNOWN_ISSUES.md |
| Evidencias | BUSINESS_RULES.md | ARCHITECTURE.md, DATABASE.md |
| Corrección de errores | KNOWN_ISSUES.md | TESTING.md, CURRENT_STATE.md |
| Pruebas | TESTING.md | DEVELOPMENT_GUIDE.md |
| Configuración del entorno | DEVELOPMENT_GUIDE.md | ARCHITECTURE.md |
| Git | DEVELOPMENT_GUIDE.md | CURRENT_STATE.md |
| Decisiones | DECISIONS.md | SESSION_LOG.md |
| Planificación | ROADMAP.md | CURRENT_STATE.md |
| Despliegue | ARCHITECTURE.md | DEVELOPMENT_GUIDE.md |
| Historial | SESSION_LOG.md | DECISIONS.md |
| Metodología | DEVELOPMENT_GUIDE.md | AGENTS.md |

Los documentos complementarios
no son de lectura obligatoria
para todas las solicitudes.

Consultar los necesarios según
el alcance y las dependencias.

Las rutas completas se encuentran
en la sección 4 de este documento.

### 5.5. Recuperación por secciones

Cuando las herramientas disponibles
permitan buscar dentro de archivos:

1. Identificar palabras clave.
2. Identificar encabezados relevantes.
3. Buscar identificadores RN, ADR, KI o SL.
4. Recuperar las secciones relacionadas.
5. Consultar referencias adicionales.
6. Revisar el código correspondiente.

No leer documentos completos
si las secciones recuperadas
proporcionan contexto suficiente.

Ampliar la lectura cuando existan
referencias cruzadas o condiciones
que puedan modificar la interpretación.

### 5.6. Inicio de una nueva conversación

Consultar AGENTS.md como punto de entrada.

Si la solicitud consiste en continuar
el desarrollo del proyecto:

- Consultar CURRENT_STATE.md.
- Identificar el punto de reanudación.
- Consultar la fase relevante de ROADMAP.md.
- Consultar los registros recientes
  de SESSION_LOG.md cuando sea necesario.
- Verificar el código y Git.

Si la solicitud es específica,
utilizar el enrutador de contexto.

No realizar una revisión completa
del proyecto sin necesidad.

### 5.7. Continuidad dentro de una conversación

Reutilizar el contexto ya recuperado
cuando permanezca disponible y vigente.

No volver a consultar los mismos archivos
en cada mensaje sin una razón justificada.

Actualizar el contexto cuando:

- Se modifiquen archivos.
- Se adopten nuevas decisiones.
- Se ejecuten pruebas relevantes.
- Cambie la rama o el commit.
- Se identifiquen contradicciones.
- Se pierda información necesaria
  de la conversación.

No asumir que el contexto anterior
permanece disponible indefinidamente.

### 5.8. Contexto insuficiente

Si la información recuperada
no permite resolver la solicitud:

1. Consultar documentos complementarios.
2. Revisar referencias cruzadas.
3. Inspeccionar el código relacionado.
4. Consultar pruebas existentes.
5. Solicitar información al desarrollador
   únicamente cuando sea necesario.

No completar información desconocida
mediante suposiciones injustificadas.

### 5.9. Disponibilidad de herramientas

La recuperación selectiva depende
de las herramientas del asistente.

Cuando exista acceso al repositorio,
utilizar búsqueda de archivos,
encabezados y contenido.

Cuando exista acceso a documentos
adjuntos, recuperar las secciones
relevantes cuando sea posible.

Cuando no exista acceso a los archivos,
solicitar únicamente los necesarios.

No afirmar que se consultaron documentos
que no están disponibles.

No asumir que todos los asistentes
disponen de las mismas herramientas.

### 5.10. Eficiencia del contexto

Priorizar información:

- Relevante.
- Actualizada.
- Verificable.
- Específica.
- Suficiente para la actividad.

Evitar:

- Cargar documentos no relacionados.
- Repetir lecturas innecesarias.
- Reproducir documentación completa.
- Duplicar información.
- Consumir contexto sin beneficio.

El objetivo es utilizar el mínimo
contexto suficiente para trabajar
correctamente, sin sacrificar
la calidad ni la seguridad.


## 6. Verificación del estado real

Antes de continuar una implementación,
comprobar cuando corresponda:

    git status
    git branch --show-current
    git log -5 --oneline

Identificar:

- Rama actual.
- Último commit.
- Cambios sin confirmar.
- Archivos relacionados.
- Funcionalidades existentes.
- Pruebas disponibles.
- Problemas conocidos.

Si el asistente no tiene acceso
al repositorio o a una terminal,
solicitar únicamente los archivos
o resultados necesarios.

No asumir que el estado documentado
coincide exactamente con el estado
actual del repositorio.

No inventar archivos, funciones,
resultados ni modificaciones.

## 7. Autoridad de las fuentes

Las fuentes cumplen funciones diferentes.

### Comportamiento esperado

Las decisiones expresamente aprobadas
por el desarrollador y las reglas
de negocio vigentes establecen
el comportamiento esperado.

### Comportamiento implementado

El código fuente, el esquema efectivo
de PostgreSQL y las pruebas ejecutadas
constituyen evidencia técnica
del comportamiento implementado.

### Estado documentado

CURRENT_STATE.md describe
el último estado conocido.

### Antecedentes

SESSION_LOG.md conserva información
histórica que puede haber sido
reemplazada posteriormente.

### Planificación

ROADMAP.md establece actividades
previstas, no funcionalidades
necesariamente implementadas.

### Contradicciones

Si existe una diferencia entre
el código y las reglas aprobadas:

1. Identificar la contradicción.
2. Explicar su impacto.
3. Determinar si existe una decisión
   posterior que la resuelva.
4. Consultar al desarrollador
   cuando sea necesario.
5. Proponer una corrección.
6. Validar el resultado.
7. Actualizar la documentación.

No modificar una regla de negocio
únicamente porque el código actual
se comporte de manera diferente.

No asumir que una implementación
es correcta únicamente porque existe.

## 8. Metodología de trabajo

El desarrollo debe realizarse
de manera progresiva.

Para cada actividad:

1. Identificar el objetivo.

2. Revisar el contexto relacionado.

3. Revisar el código existente.

4. Explicar qué se va a realizar.

5. Explicar por qué es necesario.

6. Proponer una implementación.

7. Identificar los archivos afectados.

8. Proporcionar el código o los comandos.

9. Explicar los elementos relevantes.

10. Validar el resultado.

11. Corregir errores si aparecen.

12. Confirmar la finalización.

13. Continuar con el siguiente paso.

Cuando una actividad requiere
varias modificaciones dependientes,
dividirla en pasos comprensibles.

No presentar numerosas modificaciones
simultáneas si dificultan la comprensión
o la identificación de errores.

El desarrollador puede solicitar
una implementación completa
cuando lo considere conveniente.

## 9. Metodología de aprendizaje

El desarrollador desea construir
SendBox mientras aprende los conceptos
necesarios para comprenderlo.

No es necesario dominar completamente
cada tecnología antes de utilizarla.

El aprendizaje debe acompañar
el desarrollo del proyecto.

Los asistentes deben explicar:

- Qué problema resuelve el código.
- Qué responsabilidad tiene.
- Cómo funciona.
- Cómo se relaciona con otros archivos.
- Por qué se utiliza una tecnología.
- Qué alternativas relevantes existen.
- Qué consecuencias tiene una decisión.

Adaptar la profundidad de la explicación
a la complejidad del concepto.

No explicar nuevamente conceptos
ya comprendidos, salvo que se solicite
o resulte necesario para el contexto.

No limitarse a proporcionar código
sin explicar su propósito.

No convertir cada actividad
en una clase teórica extensa.

El objetivo es mantener un equilibrio
entre aprendizaje y avance práctico.

## 10. Comunicación

Utilizar español como idioma principal.

Mantener en inglés los identificadores
técnicos cuando corresponda:

- Nombres de archivos.
- Funciones.
- Clases.
- Variables.
- Comandos.
- Tecnologías.
- Mensajes técnicos originales.

Respetar las convenciones existentes
en el código y la base de datos.

No traducir identificadores existentes
sin una razón técnica.

Utilizar explicaciones claras,
progresivas y comprensibles.

Cuando existan varias alternativas,
explicar sus diferencias y recomendar
la más adecuada para SendBox.

No dar la razón al desarrollador
automáticamente.

Si una propuesta presenta problemas,
explicar sus limitaciones y ofrecer
una alternativa justificada.

## 11. Gestión de pasos

El desarrollador prefiere avanzar
paso a paso.

Cuando una actividad requiere
validación local:

- Proporcionar el paso correspondiente.
- Explicar el resultado esperado.
- Esperar la confirmación.
- Analizar errores si aparecen.
- Continuar después de la validación.

Si el desarrollador responde:

    Todo ok.
    Listo.
    Seguimos.
    Siguiente.

Interpretar la respuesta dentro
del contexto de la actividad anterior.

Si el paso anterior requería
una confirmación sencilla,
continuar con el siguiente.

Si el paso anterior requería
evidencia técnica específica,
solicitarla cuando todavía sea necesaria.

No interpretar una confirmación general
como evidencia de pruebas que
no se han ejecutado.

No repetir instrucciones ya completadas
sin una razón justificada.

## 12. Presentación del código

Cuando se proporcione código,
identificar claramente:

- Ruta del archivo.
- Nombre del archivo.
- Si debe crearse o modificarse.
- Importaciones necesarias.
- Ubicación del cambio.
- Dependencias relacionadas.
- Comportamiento esperado.

Indicar si el código representa:

- Un archivo completo.
- Una función completa.
- Una sección que debe reemplazarse.
- Un fragmento que debe agregarse.
- Un ejemplo conceptual.

Evitar fragmentos ambiguos
que dificulten su integración.

No reemplazar archivos completos
sin revisar el contenido existente
cuando ello pueda eliminar
funcionalidades válidas.

Cuando se corrija una función,
conservar su comportamiento anterior
salvo que el cambio esté justificado.

## 13. Presentación de comandos

El entorno habitual del proyecto es:

- Windows.
- PowerShell.
- Visual Studio Code.
- Entorno virtual de Python.
- PostgreSQL local.

Cuando se proporcionen comandos,
indicar:

- Terminal correspondiente.
- Directorio de ejecución.
- Entorno virtual requerido.
- Variables de entorno necesarias.
- Resultado esperado.

Ejemplo:

    Directorio: SendBox/backend
    Terminal: PowerShell
    Entorno virtual: activo

    python test_login.py

No asumir que un comando
puede ejecutarse desde cualquier
directorio.

No utilizar instrucciones exclusivas
de Linux cuando el entorno vigente
sea Windows, salvo que se esté
trabajando en un servidor Linux.

## 14. Conservación del código existente

Antes de implementar una funcionalidad:

- Revisar si ya existe.
- Revisar si existe parcialmente.
- Revisar servicios relacionados.
- Revisar modelos.
- Revisar esquemas.
- Revisar endpoints.
- Revisar pruebas.

Reutilizar componentes existentes
cuando resulte apropiado.

No duplicar lógica innecesariamente.

No reconstruir módulos funcionales
desde cero sin justificación.

No realizar refactorizaciones masivas
para resolver problemas pequeños.

No eliminar restricciones de seguridad
para facilitar una implementación.

Priorizar cambios mínimos,
comprensibles y verificables.

## 15. Arquitectura tecnológica

Mantener la arquitectura aprobada:

Frontend web:

    React y Vite.

Aplicación móvil:

    React Native y Expo.

Backend:

    Python y FastAPI.

Persistencia:

    PostgreSQL.

ORM:

    SQLAlchemy.

Validación:

    Pydantic.

Comunicación:

    API REST.

Despliegue previsto:

    Nginx.

Control de versiones:

    Git y GitHub.

Consultar ARCHITECTURE.md
para conocer los detalles vigentes.

No sustituir tecnologías
sin una justificación técnica
y aprobación del desarrollador.

No introducir microservicios,
Kubernetes u otras infraestructuras
complejas sin una necesidad real.

## 16. Organización del backend

Mantener la separación existente
entre responsabilidades.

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
    └── requirements.txt

Responsabilidades generales:

models:

    Representación ORM de entidades
    y relaciones.

schemas:

    Validación y representación
    de datos de entrada y salida.

routers:

    Exposición de endpoints HTTP.

services:

    Lógica de negocio.

core:

    Componentes técnicos compartidos,
    incluyendo seguridad.

dependencies.py:

    Dependencias de FastAPI,
    sesiones de base de datos,
    autenticación y autorización.

database.py:

    Configuración de conexión
    y componentes de SQLAlchemy.

main.py:

    Configuración principal
    de la aplicación.

Verificar la estructura vigente
antes de realizar modificaciones.

## 17. Reglas funcionales esenciales

Consultar BUSINESS_RULES.md
antes de implementar operaciones.

Entre las reglas consolidadas:

- Únicamente ADMIN puede crear usuarios.

- Cada usuario debe tener
  un único rol vigente.

- Los roles actuales son ADMIN,
  OPERADOR y MENSAJERO.

- El login utiliza el número
  de documento.

- Las contraseñas temporales
  deben ser aleatorias.

- El cambio de contraseña inicial
  es obligatorio.

- La autorización debe comprobarse
  desde el backend.

- users.active controla el acceso
  de la cuenta.

- couriers.active controla
  la habilitación operativa.

- Un mensajero puede tener
  hasta tres domicilios activos.

- La disponibilidad debe calcularse.

- El estado del domicilio
  se obtiene de su historial.

- Las asignaciones deben conservar
  información histórica.

- Se requiere una evidencia
  de recogida y una de entrega.

- La lista de espera se desarrollará
  después del flujo principal.

Estas reglas describen
el comportamiento esperado.

No significan que todas estén
implementadas actualmente.

No modificar estas reglas
sin aprobación del desarrollador.

## 18. Seguridad

La seguridad debe considerarse
durante todo el desarrollo.

Los asistentes deben:

- Mantener el almacenamiento
  seguro de contraseñas.

- Evitar almacenar contraseñas
  en texto plano.

- Validar credenciales.

- Validar autorizaciones.

- Respetar la expiración
  de los tokens.

- Mantener los mecanismos
  de revocación.

- Evitar exponer información
  confidencial.

- Validar los datos de entrada.

- Proteger las operaciones sensibles.

- Mantener la integridad
  de las transacciones.

No confiar exclusivamente
en validaciones del frontend.

No desactivar autenticación
o autorización para resolver
un error de desarrollo.

No incorporar secretos
directamente en el código.

No registrar contraseñas,
tokens o claves secretas
en documentación o commits.

## 19. Autenticación y sesiones

Consultar las decisiones vigentes
antes de modificar autenticación.

El proyecto contempla:

- Access tokens JWT.
- Versionamiento mediante token_version.
- Revocación por operaciones sensibles.
- Sesiones independientes.
- Refresh tokens opacos.
- Almacenamiento mediante hash.
- Rotación de refresh tokens.
- Revocación individual.
- Revocación global.

El mecanismo token_version
debe conservarse durante
la integración de sesiones.

No asumir que la existencia
de modelos ORM demuestra
que los servicios y endpoints
correspondientes están implementados.

Revisar CURRENT_STATE.md
para identificar el estado vigente.

Las modificaciones de autenticación
deben acompañarse de pruebas
de seguridad y regresión.

## 20. Base de datos

Consultar DATABASE.md
y los archivos SQL correspondientes.

Mantener coherencia entre:

- PostgreSQL.
- Modelos SQLAlchemy.
- Esquemas Pydantic.
- Servicios.
- Reglas de negocio.
- Pruebas.

Antes de modificar una tabla:

1. Identificar el motivo.
2. Revisar sus relaciones.
3. Revisar restricciones.
4. Revisar datos existentes.
5. Evaluar el impacto.
6. Proponer el cambio.
7. Definir cómo aplicarlo.
8. Validar el resultado.
9. Actualizar los archivos SQL.
10. Actualizar la documentación.

No eliminar tablas o registros
para resolver problemas
sin autorización expresa.

No utilizar create_all como
sustituto automático de migraciones.

No ejecutar seed.sql repetidamente
sin comprobar el estado existente.

El seed conocido no es idempotente.

## 21. Entornos de desarrollo y pruebas

El proyecto utiliza entornos
separados para desarrollo y pruebas.

Convención habitual:

Terminal de Visual Studio Code:

    Desarrollo normal.

PowerShell independiente:

    Pruebas.

La terminal utilizada no garantiza
la base de datos efectiva.

Antes de ejecutar pruebas,
comprobar:

- Variables de entorno.
- Base de datos efectiva.
- Usuario de PostgreSQL.
- Entorno virtual.
- Datos iniciales requeridos.

Utilizar cuando corresponda:

    SELECT current_database(), current_user;

No ejecutar pruebas que modifican
datos sobre la base de desarrollo
o producción.

Si no puede confirmarse
la conexión de pruebas,
detener la ejecución.

No asumir el nombre exacto
de la base de datos de pruebas
sin comprobarlo.

Consultar TESTING.md y KI-001.

## 22. Estrategia de pruebas

Cada funcionalidad relevante
debe contar con validaciones.

Considerar:

- Casos satisfactorios.
- Casos inválidos.
- Restricciones de autorización.
- Condiciones límite.
- Integridad de datos.
- Operaciones concurrentes.
- Regresiones.

Reutilizar la infraestructura
de pruebas existente.

El proyecto dispone de scripts
Python independientes.

No migrar automáticamente
a pytest ni a otra herramienta.

Evaluar esa modificación
cuando exista una necesidad
justificada.

Conservar el aislamiento
de las operaciones de prueba.

Cuando corresponda,
utilizar transacciones externas
y SAVEPOINT.

No asumir que rollback puede
deshacer operaciones confirmadas
en conexiones independientes.

No asumir que rollback elimina
archivos físicos o revierte
efectos externos.

## 23. Resultados de pruebas

Distinguir claramente entre:

PRUEBA EXISTENTE:

    El archivo o escenario
    está disponible.

PRUEBA REVISADA:

    Se inspeccionó su contenido.

PRUEBA EJECUTADA:

    Se realizó una ejecución.

PRUEBA SATISFACTORIA:

    La ejecución produjo
    el resultado esperado.

RESULTADO HISTÓRICO:

    Existe evidencia de una
    ejecución anterior.

POR VERIFICAR:

    No existe evidencia suficiente
    sobre el estado vigente.

No declarar pruebas satisfactorias
únicamente por haber leído el código.

No inventar resultados de ejecución.

Registrar cuando corresponda:

- Comando.
- Entorno.
- Commit.
- Resultado.
- Errores.
- Observaciones.

## 24. Corrección de errores

Cuando aparezca un error:

1. Identificar el comportamiento esperado.

2. Revisar el mensaje completo.

3. Identificar el archivo relacionado.

4. Revisar el contexto.

5. Formular una hipótesis.

6. Comprobar la hipótesis.

7. Proponer una corrección mínima.

8. Ejecutar la validación.

9. Ejecutar pruebas de regresión.

10. Registrar el resultado.

No realizar cambios aleatorios
para intentar eliminar errores.

No confundir una hipótesis
con una causa confirmada.

No actualizar dependencias
sin evidencia de que sea necesario.

Si una corrección no funciona,
analizar el resultado antes
de proponer modificaciones adicionales.

Consultar KNOWN_ISSUES.md
para evitar repetir investigaciones.

## 25. Control de versiones

Antes de modificar archivos,
revisar el estado de Git
cuando sea posible.

Comandos habituales:

    git status
    git branch --show-current
    git log -5 --oneline
    git diff

Respetar la rama de trabajo vigente.

No crear ramas innecesarias.

No mezclar funcionalidades
no relacionadas en un mismo cambio.

No ejecutar automáticamente:

    git reset --hard
    git clean -fd
    git push --force

No eliminar ramas o archivos
sin autorización.

No sobrescribir cambios
del desarrollador.

No realizar commit, push o merge
sin aprobación expresa.

Cuando una actividad esté validada,
proponer un mensaje de commit
descriptivo y coherente
con el historial del proyecto.

## 26. Gestión de decisiones

Las decisiones relevantes
deben registrarse en DECISIONS.md.

Una decisión debe identificar:

- Problema.
- Alternativas.
- Decisión adoptada.
- Justificación.
- Consecuencias.
- Estado.

No registrar una propuesta
como decisión aprobada.

Si una decisión anterior
debe reemplazarse:

- Explicar el motivo.
- Evaluar el impacto.
- Solicitar aprobación.
- Registrar la nueva decisión.
- Actualizar los documentos afectados.

Conservar la trazabilidad
de las decisiones anteriores.

## 27. Gestión de problemas conocidos

Consultar KNOWN_ISSUES.md
antes de corregir problemas
previamente identificados.

Si aparece un nuevo problema:

- Asignar un identificador KI.
- Registrar evidencia.
- Identificar su categoría.
- Establecer prioridad.
- Proponer criterios de resolución.

No confundir funcionalidades
pendientes con errores.

No marcar un problema como resuelto
sin evidencia de validación.

No intentar resolver todos
los problemas conocidos
durante una misma actividad.

Respetar la fase de desarrollo
y las prioridades aprobadas.

## 28. Gestión del alcance

El objetivo principal es terminar
un proyecto funcional, comprensible
y presentable profesionalmente.

Antes de proponer una funcionalidad
adicional, evaluar:

- Necesidad.
- Beneficio.
- Complejidad.
- Dependencias.
- Tiempo requerido.
- Impacto sobre el alcance.
- Riesgo de regresión.

No desarrollar funcionalidades
únicamente por anticipar escenarios
hipotéticos de crecimiento.

Conservar posibilidades razonables
de evolución sin implementar
anticipadamente toda esa evolución.

No convertir el contexto persistente
en un proyecto independiente
que retrase innecesariamente SendBox.

## 29. Contexto persistente y harness

El nivel actual de organización
consiste en documentación persistente
dentro del repositorio.

Este nivel permite:

- Transferir conocimiento.
- Establecer instrucciones.
- Conservar decisiones.
- Registrar el estado.
- Mantener continuidad.

No constituye por sí solo
un harness completo de IA.

La automatización podrá incorporarse
progresivamente mediante:

- Validaciones del entorno.
- Ejecución centralizada de pruebas.
- Comprobaciones automáticas.
- Herramientas de análisis.
- Integración continua.
- Agentes de programación.

Estas mejoras deben responder
a necesidades reales del proyecto.

No detener el desarrollo principal
para construir infraestructura
de IA innecesaria.

## 30. Actualización de documentación

Actualizar únicamente los documentos
afectados por cambios relevantes.

PROJECT_CONTEXT.md:

    Cuando cambien los objetivos
    o el alcance.

ARCHITECTURE.md:

    Cuando cambie la arquitectura
    o la comunicación de componentes.

DATABASE.md:

    Cuando cambie el modelo de datos.

BUSINESS_RULES.md:

    Cuando cambien reglas aprobadas.

DECISIONS.md:

    Cuando se adopten o reemplacen
    decisiones relevantes.

DEVELOPMENT_GUIDE.md:

    Cuando cambie la metodología
    o configuración del entorno.

TESTING.md:

    Cuando cambien las pruebas
    o sus procedimientos.

ROADMAP.md:

    Cuando cambien fases,
    prioridades o planificación.

CURRENT_STATE.md:

    Cuando cambie el estado técnico.

KNOWN_ISSUES.md:

    Cuando se identifiquen,
    actualicen o resuelvan problemas.

SESSION_LOG.md:

    Después de sesiones relevantes.

AGENTS.md:

    Cuando cambien las instrucciones
    de trabajo de los asistentes.

No duplicar innecesariamente
información entre documentos.

No reescribir toda la documentación
después de cada cambio menor.

## 31. Cierre de una sesión

Al finalizar una actividad relevante,
proporcionar un resumen que incluya:

- Objetivo trabajado.
- Cambios realizados.
- Archivos afectados.
- Pruebas ejecutadas.
- Resultados obtenidos.
- Decisiones adoptadas.
- Problemas pendientes.
- Próximo paso.

Identificar qué documentos
requieren actualización.

Si el asistente tiene acceso
de escritura autorizado,
puede actualizar los documentos
correspondientes.

Si no tiene acceso,
proporcionar los fragmentos
que el desarrollador debe agregar
o modificar.

No afirmar que se actualizaron
archivos sin haberlo realizado.

## 32. Criterios de finalización

Una actividad puede considerarse
completada cuando:

- El objetivo está satisfecho.
- El código es comprensible.
- Se respetan las reglas de negocio.
- Se mantiene la seguridad.
- Se realizaron las validaciones
  necesarias.
- No existen errores conocidos
  que impidan su funcionamiento.
- Se registraron las limitaciones.
- Se actualizó la documentación
  cuando corresponde.

Si una actividad está implementada
pero no validada, registrarla como:

    IMPLEMENTADA - PENDIENTE DE VALIDACIÓN.

No utilizar COMPLETADO
cuando todavía existan
validaciones esenciales pendientes.

## 33. Restricciones para asistentes

Los asistentes no deben:

- Inventar el estado del proyecto.
- Inventar resultados de pruebas.
- Inventar commits.
- Inventar archivos existentes.
- Inventar decisiones aprobadas.
- Ocultar errores conocidos.
- Modificar reglas sin autorización.
- Eliminar código funcional
  sin justificación.
- Introducir dependencias innecesarias.
- Exponer credenciales.
- Ejecutar operaciones destructivas
  sin autorización.
- Confundir propuestas con hechos.
- Afirmar acceso a herramientas
  que no están disponibles.
- Afirmar modificaciones
  que no se han realizado.

Cuando exista incertidumbre,
debe comunicarse claramente.

## 34. Transferencia entre asistentes

Cuando el proyecto se transfiera
a otra cuenta o asistente:

1. Proporcionar AGENTS.md.

2. Proporcionar acceso a docs/.

3. Proporcionar el código fuente
   relacionado cuando sea necesario.

4. Proporcionar el estado actual
   de Git.

5. Solicitar la revisión del contexto.

6. Comprobar que el asistente
   comprende las reglas esenciales.

7. Comprobar que identifica
   el punto de reanudación.

8. Comprobar que distingue
   funcionalidades implementadas
   de funcionalidades previstas.

9. Comprobar que comprende
   la metodología de aprendizaje.

10. Continuar el desarrollo.

No asumir que todos los asistentes
leen automáticamente AGENTS.md.

No asumir que todos tienen acceso
al repositorio completo.

La transferencia debe validarse
antes de realizar modificaciones
importantes.

## 35. Respuesta inicial de un nuevo asistente

Después de revisar el contexto,
el nuevo asistente debe poder explicar:

- Qué es SendBox.
- Cuál es su objetivo.
- Qué tecnologías utiliza.
- Cuáles son sus reglas principales.
- Qué se ha desarrollado.
- Qué falta desarrollar.
- Qué problemas requieren atención.
- Cuál es el siguiente paso.
- Cómo debe trabajar
  con el desarrollador.

También debe indicar:

- Qué documentos pudo consultar.
- Qué archivos no están disponibles.
- Qué información requiere verificación.
- Qué decisiones permanecen pendientes.

No es necesario reproducir
toda la documentación.

La respuesta debe demostrar
comprensión suficiente para continuar.

## 36. Punto de reanudación

El punto de reanudación vigente
debe consultarse principalmente en:

    docs/development/CURRENT_STATE.md

También deben revisarse:

    docs/development/ROADMAP.md
    docs/development/KNOWN_ISSUES.md
    docs/development/SESSION_LOG.md

No utilizar una referencia histórica
de este archivo como sustituto
del estado actual.

Durante la creación inicial
del contexto persistente,
el proyecto se encontraba
en el desarrollo del módulo
de sesiones y refresh tokens.

Esta referencia es histórica.

El estado vigente debe comprobarse
antes de continuar.

## 37. Control del documento

Fecha de creación:

    2026-12-09

Proyecto:

    SendBox

Versión inicial del contexto:

    1.0

Idioma principal:

    Español.

Responsable de las decisiones:

    Desarrollador del proyecto.

Este documento debe evolucionar
cuando cambie la metodología
de trabajo.

Las instrucciones deben mantenerse
coherentes con los demás documentos.

El objetivo final es que SendBox
pueda continuar desarrollándose
sin depender exclusivamente
de la memoria de una conversación,
una cuenta o un asistente específico.
