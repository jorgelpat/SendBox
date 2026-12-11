
# SendBox - Guía de desarrollo

## 1. Propósito

Este documento establece la metodología,
los procedimientos y las convenciones
utilizadas durante el desarrollo de SendBox.

Su finalidad es facilitar:

- La configuración del entorno.
- La continuidad del desarrollo.
- La comprensión del código fuente.
- La incorporación de nuevos desarrolladores.
- El trabajo asistido por inteligencia artificial.
- La prevención de errores y regresiones.
- La transferencia del conocimiento del proyecto.

Esta guía debe mantenerse actualizada
conforme evolucione el sistema.

## 2. Metodología de desarrollo

El desarrollo de SendBox se realiza
de manera incremental.

Cada funcionalidad debe dividirse
en pasos pequeños y verificables.

El procedimiento general es:

1. Identificar la funcionalidad.
2. Consultar las reglas de negocio.
3. Revisar las decisiones existentes.
4. Revisar el código relacionado.
5. Diseñar la implementación.
6. Implementar los cambios necesarios.
7. Ejecutar las pruebas correspondientes.
8. Corregir los errores encontrados.
9. Validar el funcionamiento.
10. Actualizar la documentación.
11. Registrar los cambios mediante Git.

No se debe avanzar sobre una implementación
que todavía presenta errores sin comprender
su origen.

No es necesario completar todo un módulo
en una sola sesión de desarrollo.

## 3. Filosofía de aprendizaje

SendBox es un proyecto académico
y de formación profesional.

El objetivo no consiste únicamente
en obtener un sistema funcional.

El desarrollador debe comprender:

- Qué está implementando.
- Por qué se necesita.
- Cómo funciona.
- Cómo se relaciona con otros componentes.
- Qué problemas resuelve.
- Qué riesgos presenta.
- Cómo puede comprobar su funcionamiento.

Las explicaciones deben acompañar
las implementaciones.

No se debe generar código innecesariamente
complejo cuando exista una alternativa
más sencilla y adecuada.

El aprendizaje de los lenguajes de programación
y la algoritmia debe complementarse con
ejercicios independientes del proyecto.

## 4. Entorno de desarrollo

### 4.1. Sistema operativo

El entorno utilizado actualmente es:

- Windows 11.
- PowerShell.
- Visual Studio Code.

La terminal integrada de Visual Studio Code
puede utilizar PowerShell.

No es obligatorio utilizar una ventana
externa de PowerShell para ejecutar
los comandos del proyecto.

### 4.2. Herramientas principales

- Git.
- GitHub.
- Visual Studio Code.
- Python 3.13.
- Node.js.
- npm.
- PostgreSQL.
- React.
- React Native.
- Expo.
- FastAPI.

Las versiones exactas de las dependencias
deben consultarse en los archivos
correspondientes del repositorio.

No actualizar dependencias únicamente
porque exista una versión más reciente.

### 4.3. Verificación de herramientas

Comandos de referencia:

    git --version
    python --version
    node --version
    npm --version
    psql --version

Si un comando no se reconoce, debe
verificarse la instalación de la herramienta
y su configuración en PATH.

La ausencia de psql en PATH no implica
necesariamente que PostgreSQL no esté instalado.

## 5. Organización del repositorio

Estructura general:

    SendBox/
    ├── backend/
    ├── frontend/
    ├── mobile/
    ├── docs/
    │   ├── project/
    │   └── development/
    ├── AGENTS.md
    └── .gitignore

Responsabilidades:

backend:
    API, reglas de negocio, autenticación,
    autorización y acceso a PostgreSQL.

frontend:
    Aplicación web.

mobile:
    Aplicación móvil de mensajeros.

docs/project:
    Contexto, arquitectura, modelo de datos,
    reglas de negocio y decisiones.

docs/development:
    Guía de desarrollo, pruebas, planificación,
    estado actual, errores y sesiones de trabajo.

AGENTS.md:
    Instrucciones generales para asistentes
    de inteligencia artificial.

La estructura exacta debe comprobarse
en el repositorio antes de crear carpetas
o modificar rutas.

## 6. Configuración del backend

### 6.1. Ubicación de trabajo

Desde la raíz del repositorio:

    cd backend

Los comandos de Python relacionados
con el paquete app deben ejecutarse
desde la ubicación correspondiente.

Ejecutar comandos desde una carpeta
incorrecta puede producir errores
de importación.

### 6.2. Creación del entorno virtual

Si el entorno virtual todavía no existe:

    python -m venv .venv

No es necesario recrearlo cada vez
que se inicia una sesión de trabajo.

### 6.3. Activación en PowerShell

    .\.venv\Scripts\Activate.ps1

Después de activarlo, normalmente aparece
el prefijo (.venv) en la terminal.

Para comprobar el intérprete utilizado:

    python -c "import sys; print(sys.executable)"

Para desactivar el entorno:

    deactivate

### 6.4. Instalación de dependencias

Si existe requirements.txt:

    python -m pip install -r requirements.txt

Durante la configuración inicial
se utilizaron dependencias como:

    python -m pip install "fastapi[standard]"
    python -m pip install sqlalchemy
    python -m pip install "psycopg[binary]"
    python -m pip install python-dotenv

Estas instrucciones representan
la configuración inicial de referencia.

Para reproducir el entorno actual,
debe priorizarse requirements.txt.

No instalar nuevamente todas las
dependencias si ya están disponibles.

### 6.5. Registro de dependencias

Para consultar las dependencias instaladas:

    python -m pip list

Para actualizar requirements.txt,
cuando corresponda:

    python -m pip freeze > requirements.txt

Antes de ejecutar pip freeze debe verificarse
que el entorno virtual correcto esté activo.

También debe revisarse el resultado para
evitar incorporar dependencias innecesarias.

### 6.6. Ejecución del backend

Comando de referencia utilizado
durante el desarrollo:

    fastapi dev app/main.py

Alternativa mediante Uvicorn:

    python -m uvicorn app.main:app --reload

Dirección local habitual:

    http://127.0.0.1:8000

Documentación interactiva:

    http://127.0.0.1:8000/docs

Documentación alternativa:

    http://127.0.0.1:8000/redoc

La opción --reload corresponde
al entorno de desarrollo.

No debe utilizarse como configuración
definitiva de producción.

Para detener el servidor:

    Ctrl + C

## 7. Configuración de PostgreSQL

### 7.1. Separación de entornos

SendBox debe mantener bases de datos
independientes para:

- Desarrollo.
- Pruebas.
- Producción, cuando corresponda.

Las pruebas automatizadas no deben
ejecutarse sobre la base de datos
habitual de desarrollo.

Tampoco deben ejecutarse sobre
una futura base de datos de producción.

### 7.2. Variables de entorno

La conexión utiliza variables
de entorno como:

    DB_HOST
    DB_PORT
    DB_NAME
    DB_USER
    DB_PASSWORD

Ejemplo ilustrativo:

    DB_HOST=127.0.0.1
    DB_PORT=5432
    DB_NAME=sendbox
    DB_USER=usuario_desarrollo
    DB_PASSWORD=contraseña_de_ejemplo

Los valores anteriores son ilustrativos.

No representan las credenciales reales.

La configuración de autenticación JWT
también debe proteger sus valores sensibles.

Los nombres exactos de las variables
adicionales deben verificarse en el código.

### 7.3. Archivo .env

El backend utiliza python-dotenv
para cargar variables de entorno.

El archivo .env debe mantenerse
fuera del control de versiones.

Se recomienda disponer de un archivo
.env.example sin secretos reales.

El archivo .env.example debe servir
como referencia para configurar
un nuevo entorno.

### 7.4. Conexión mediante SQLAlchemy

El módulo database.py centraliza
la configuración de acceso a PostgreSQL.

La implementación utiliza componentes
como:

- URL.create.
- create_engine.
- sessionmaker.
- DeclarativeBase.
- SessionLocal.
- get_db.

El motor utiliza el controlador
postgresql+psycopg.

La configuración debe obtenerse
desde las variables de entorno.

No introducir credenciales directamente
en los modelos, servicios o routers.

### 7.5. Verificación de la conexión

Una consulta de referencia para
comprobar la conexión es:

    SELECT current_database(), current_user;

Esta consulta permite identificar
la base de datos y el usuario
de PostgreSQL utilizados.

Antes de ejecutar pruebas debe comprobarse
la base de datos efectiva.

No confiar únicamente en el nombre
de una terminal o en su ubicación.

### 7.6. Esquema y datos iniciales

Los archivos de referencia son:

    schema.sql
    seed.sql

Su ubicación exacta debe verificarse
mediante el repositorio.

El archivo schema.sql contiene
la estructura de PostgreSQL.

El archivo seed.sql contiene
los roles, permisos y asociaciones
iniciales.

El esquema debe restaurarse antes
de cargar los datos iniciales.

No ejecutar estos archivos sobre
una base de datos existente sin
comprobar previamente su contenido
y el estado del entorno.

El seed actual no debe considerarse
idempotente.

## 8. Configuración del entorno de pruebas

### 8.1. Organización de terminales

Durante el desarrollo se ha utilizado
la siguiente organización:

- Terminal integrada de Visual Studio Code:
  desarrollo habitual.

- Ventana externa de PowerShell:
  ejecución de pruebas.

Esta separación facilita la organización,
pero no garantiza por sí misma
el aislamiento de las bases de datos.

La base de datos utilizada depende
de la configuración efectiva del proceso.

### 8.2. Variables temporales en PowerShell

PowerShell permite establecer variables
de entorno para la sesión actual.

Configuración habitual confirmada el 2026-12-10:

    $env:DB_NAME = "sendbox_test"

La base permanente de pruebas es sendbox_test; la de desarrollo es sendbox. No modificar .env para alternar entre ellas.

Para consultar el valor:

    $env:DB_NAME

Para eliminar la variable temporal:

    Remove-Item Env:DB_NAME -ErrorAction SilentlyContinue

Si python-dotenv utiliza load_dotenv()
sin override=True, las variables
ya existentes en el entorno tienen
prioridad sobre las del archivo .env.

Debe comprobarse la implementación
actual antes de depender de este comportamiento.

### 8.3. Orden de configuración

Antes de ejecutar una prueba:

1. Abrir la terminal correspondiente.
2. Ubicarse en backend.
3. Activar el entorno virtual.
4. Configurar las variables de prueba.
5. Verificar la base de datos efectiva.
6. Ejecutar las pruebas.

Las variables deben configurarse antes
de importar el módulo que crea
el motor de SQLAlchemy.

Cambiar una variable de entorno después
de crear el motor no modifica
automáticamente la conexión existente.

Si se modifica la configuración,
puede ser necesario reiniciar
el proceso de Python.

### 8.3.1. Preparación de la base permanente

La base sendbox_test ya fue creada y validada. No repetir estos
comandos sobre la base existente. Solo para reconstrucción de una
base nueva y vacía, desde backend y tras comprobar su inexistencia:

    psql -h 127.0.0.1 -p 5432 -U postgres -d postgres -c "CREATE DATABASE sendbox_test;"
    psql -h 127.0.0.1 -p 5432 -U postgres -d sendbox_test -X -v ON_ERROR_STOP=1 --single-transaction -f database/schema.sql
    psql -h 127.0.0.1 -p 5432 -U postgres -d sendbox_test -X -v ON_ERROR_STOP=1 --single-transaction -f database/seed.sql

Verificar $LASTEXITCODE después de cada comando y detenerse ante errores.
Confirmar 15 tablas, 3 roles, 19 permisos y 34 asociaciones para el esquema vigente.
Mantener la base entre sesiones; volver a configurar DB_NAME al abrir PowerShell.
Actualizar su esquema cuando cambie el esquema de desarrollo, sin reaplicar el seed indiscriminadamente.
Consultar TESTING.md para verificar la conexión y ejecutar las pruebas.

### 8.4. Protección de los datos

No ejecutar pruebas que realicen:

- Eliminación de registros.
- Truncado de tablas.
- Restauración de esquemas.
- Creación masiva de datos.
- Modificación de usuarios existentes.

Sin verificar previamente que la
conexión corresponde al entorno de pruebas.

Los procedimientos detallados de testing
deben consultarse en TESTING.md.

## 9. Organización interna del backend

La arquitectura de referencia contempla
una organización similar a:

    backend/
    ├── app/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── database.py
    │   ├── models/
    │   ├── schemas/
    │   ├── routers/
    │   ├── services/
    │   └── core/
    ├── .venv/
    ├── .env
    ├── .gitignore
    └── requirements.txt

La ubicación exacta de las pruebas
y otros módulos debe comprobarse
en el repositorio.

Esta estructura es una referencia.

No reorganizar archivos únicamente
para hacerlos coincidir con este ejemplo.

### 9.1. main.py

Responsabilidades:

- Crear la aplicación FastAPI.
- Registrar routers.
- Configurar componentes generales.
- Gestionar configuraciones globales
  cuando corresponda.

No concentrar todas las funcionalidades
del sistema en main.py.

### 9.2. database.py

Responsabilidades:

- Cargar la configuración de conexión.
- Construir la URL de PostgreSQL.
- Crear el motor de SQLAlchemy.
- Configurar las sesiones.
- Definir la base declarativa.
- Proporcionar la dependencia get_db.

### 9.3. models

Contiene los modelos ORM.

Responsabilidades:

- Representar las tablas.
- Definir columnas.
- Representar relaciones.
- Mantener coherencia con PostgreSQL.

Los modelos ORM deben contrastarse
con el esquema real de la base de datos.

No asumir que modificar un modelo ORM
modifica automáticamente una tabla existente.

### 9.4. schemas

Contiene los esquemas de Pydantic.

Responsabilidades:

- Validar datos de entrada.
- Definir estructuras de respuesta.
- Establecer contratos de la API.
- Controlar los datos expuestos.

No devolver información sensible
innecesariamente.

### 9.5. routers

Contiene los endpoints de FastAPI.

Responsabilidades:

- Recibir solicitudes HTTP.
- Validar dependencias.
- Invocar servicios.
- Aplicar controles de autorización.
- Devolver respuestas apropiadas.

Evitar concentrar reglas de negocio
complejas directamente en los endpoints.

### 9.6. services

Contiene la lógica de negocio.

Responsabilidades:

- Aplicar reglas de negocio.
- Ejecutar operaciones sobre datos.
- Coordinar modelos relacionados.
- Gestionar validaciones funcionales.
- Mantener consistencia transaccional.

Los servicios deben poder probarse
independientemente cuando sea posible.

### 9.7. core

Contiene componentes transversales,
según la organización vigente.

Puede incluir:

- Seguridad.
- JWT.
- Configuración.
- Utilidades compartidas.
- Dependencias de autenticación.

No convertir core en una carpeta
genérica para cualquier archivo
sin una responsabilidad definida.

## 10. Convenciones de programación

Las siguientes convenciones constituyen
una guía de referencia.

Deben respetarse las convenciones
ya existentes en el código.

No realizar cambios masivos de nombres
sin una necesidad justificada.

### 10.1. Python

Priorizar:

- snake_case para funciones y variables.
- PascalCase para clases.
- Nombres descriptivos.
- Anotaciones de tipos cuando sean útiles.
- Funciones con responsabilidades claras.
- Importaciones organizadas.

Ejemplos:

    create_user
    authenticate_user
    get_db
    UserProfile
    UserCreate

### 10.2. Dependencias de base de datos

La dependencia get_db debe proporcionar
una sesión de SQLAlchemy y garantizar
su cierre cuando corresponda.

Durante el desarrollo se ha preferido
la anotación Iterator[Session]
para esta dependencia.

Ejemplo conceptual:

    def get_db() -> Iterator[Session]:
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()

Este ejemplo debe contrastarse
con la implementación existente.

No sustituir automáticamente
una implementación funcional.

### 10.3. Nombres en PostgreSQL

El esquema actual combina nombres
en inglés y español.

Ejemplos:

- users.
- user_profiles.
- shipments.
- numero_documento.
- origen_direccion.
- destino_telefono.

No traducir o renombrar campos
existentes únicamente por uniformidad.

Cualquier cambio debe considerar:

- PostgreSQL.
- Modelos ORM.
- Esquemas Pydantic.
- Servicios.
- Endpoints.
- Frontends.
- Pruebas.

### 10.4. Comentarios

Los comentarios deben explicar
aspectos relevantes del código.

Especialmente:

- Decisiones no evidentes.
- Restricciones de negocio.
- Consideraciones de seguridad.
- Operaciones transaccionales.
- Comportamientos especiales.

Evitar comentarios que únicamente
repitan lo que hace una instrucción
evidente.

## 11. Desarrollo de nuevas funcionalidades

### 11.1. Revisión previa

Antes de implementar una funcionalidad:

- Consultar BUSINESS_RULES.md.
- Consultar DECISIONS.md.
- Revisar DATABASE.md si afecta datos.
- Revisar CURRENT_STATE.md.
- Identificar pruebas existentes.
- Revisar el código relacionado.

No comenzar una implementación
desde cero si ya existen componentes
que pueden reutilizarse.

### 11.2. Diseño

Identificar:

- Datos de entrada.
- Datos de salida.
- Usuario autorizado.
- Reglas de negocio.
- Tablas involucradas.
- Validaciones.
- Errores posibles.
- Necesidad de transacciones.
- Pruebas requeridas.

### 11.3. Orden de implementación

Para una funcionalidad del backend,
un orden de referencia es:

1. Revisar el esquema de PostgreSQL.
2. Revisar o crear los modelos ORM.
3. Definir los esquemas Pydantic.
4. Implementar los servicios.
5. Implementar los endpoints.
6. Incorporar autenticación y autorización.
7. Crear o actualizar las pruebas.
8. Verificar la funcionalidad.

Este orden puede adaptarse según
las necesidades de cada funcionalidad.

No modificar todas las capas si
la funcionalidad solo requiere
cambios en una de ellas.

### 11.4. Validación

Una funcionalidad no debe considerarse
terminada únicamente porque el código
no presente errores de sintaxis.

Debe verificarse:

- Comportamiento esperado.
- Datos almacenados.
- Respuestas de la API.
- Restricciones de acceso.
- Casos inválidos.
- Posibles regresiones.

## 12. Gestión de errores

Cuando aparezca un error:

1. Leer el mensaje completo.
2. Identificar el tipo de excepción.
3. Revisar el traceback.
4. Localizar el archivo relacionado.
5. Identificar la causa probable.
6. Revisar el contexto de ejecución.
7. Proponer una corrección específica.
8. Ejecutar nuevamente la operación.
9. Confirmar el resultado.

No realizar modificaciones aleatorias
para intentar eliminar un error.

No sustituir módulos completos
cuando el problema pueda resolverse
mediante una corrección localizada.

Si una modificación introduce
un nuevo error, debe analizarse
su relación con los cambios realizados.

Los errores pendientes relevantes
deben registrarse en KNOWN_ISSUES.md.

## 13. Pruebas del backend

El desarrollo contempla pruebas
de servicios y endpoints.

Se ha utilizado TestClient de FastAPI
para realizar solicitudes de prueba
sin iniciar manualmente un servidor HTTP.

También se han utilizado:

- Sustitución de dependencias.
- Sesiones de prueba.
- Rollback.
- Verificación de respuestas.
- Verificación de registros relacionados.

El procedimiento exacto debe consultarse
en TESTING.md y contrastarse
con los archivos existentes.

No asumir que todas las pruebas
utilizan pytest si todavía no se ha
verificado el mecanismo actual.

Una prueba superada anteriormente
debe ejecutarse nuevamente cuando
los cambios puedan afectar
la funcionalidad correspondiente.

## 14. Frontend web

### 14.1. Ubicación

Desde la raíz del repositorio:

    cd frontend

### 14.2. Dependencias

    npm install

Si existe package-lock.json y se necesita
reproducir exactamente sus dependencias:

    npm ci

npm ci requiere un archivo de bloqueo
compatible con package.json.

### 14.3. Ejecución

    npm run dev

La dirección habitual de Vite es:

    http://localhost:5173

Debe comprobarse la dirección
mostrada en la terminal.

### 14.4. Compilación

    npm run build

Este comando genera la versión
compilada del frontend, según
la configuración del proyecto.

La carpeta de salida habitual
de Vite es dist.

No es necesario ejecutar npm run build
después de cada modificación durante
el desarrollo local.

Debe utilizarse cuando se necesite
validar la compilación o preparar
el despliegue.

### 14.5. Vista previa de compilación

Si package.json contiene el script:

    npm run preview

Este comando permite revisar
la versión compilada localmente.

No sustituye una configuración
definitiva de producción.

## 15. Aplicación móvil

### 15.1. Ubicación

Desde la raíz del repositorio:

    cd mobile

### 15.2. Dependencias

    npm install

### 15.3. Ejecución con Expo

    npx expo start

La aplicación puede probarse
mediante Expo Go cuando exista
compatibilidad con las dependencias
y la versión de Expo utilizadas.

La generación de una APK constituye
un procedimiento diferente.

No debe confundirse la ejecución
mediante Expo Go con la generación
de una aplicación instalable.

### 15.4. Comunicación con el backend

La aplicación móvil debe consumir
la API de FastAPI.

Cuando se ejecuta en un teléfono físico,
127.0.0.1 hace referencia al propio teléfono,
no al computador donde se ejecuta FastAPI.

Durante las pruebas en red local
puede ser necesario:

- Utilizar la IP local del computador.
- Configurar FastAPI para escuchar
  conexiones de red.
- Verificar el firewall.
- Conectar los dispositivos
  a una red compatible.

Ejemplo de ejecución para pruebas
en una red local de confianza:

    python -m uvicorn app.main:app --host 0.0.0.0 --reload

No utilizar esta configuración
para exponer indiscriminadamente
el servidor a Internet.

La configuración definitiva de la URL
de la API debe verificarse durante
la integración del frontend móvil.

## 16. Control de versiones mediante Git

### 16.1. Verificación inicial

Antes de comenzar una sesión:

    git status
    git branch
    git log -5 --oneline

Estos comandos permiten comprobar:

- Rama actual.
- Cambios pendientes.
- Estado del repositorio.
- Últimos commits.

No cambiar de rama sin revisar
si existen modificaciones pendientes.

### 16.2. Ramas utilizadas

Durante el desarrollo se han utilizado:

    main
    feature/frontend-web
    feature/frontend-mobile
    integration/frontend
    feature/backend-fastapi

Para la documentación persistente
se creó:

    docs/project-context

La existencia y el estado actual
de las ramas deben comprobarse
mediante Git.

### 16.3. Creación de ramas

Ejemplo:

    git switch -c feature/nueva-funcionalidad

Este comando crea una rama a partir
del commit actual y cambia hacia ella.

Antes de ejecutarlo debe comprobarse
que la rama de origen sea la correcta.

### 16.4. Cambio de rama

    git switch nombre-de-rama

No utilizar nombres de ramas
sin comprobar previamente su existencia.

### 16.5. Revisión de modificaciones

    git status
    git diff
    git diff --staged

git diff muestra los cambios
que todavía no se han preparado.

git diff --staged muestra los cambios
preparados para el próximo commit.

### 16.6. Preparación de cambios

Ejemplo:

    git add ruta/del/archivo

Se recomienda revisar los archivos
antes de incorporarlos al staging area.

No utilizar git add . de manera
indiscriminada cuando existan cambios
no relacionados o archivos sensibles.

### 16.7. Commits

Ejemplo:

    git commit -m "feat: implementar nueva funcionalidad"

El mensaje debe describir
el propósito del cambio.

Se pueden utilizar prefijos como:

- feat: nueva funcionalidad.
- fix: corrección de errores.
- test: pruebas.
- docs: documentación.
- refactor: reorganización interna.
- chore: tareas de mantenimiento.

El historial existente también
utiliza emojis en algunos commits.

No es obligatorio modificar
los mensajes anteriores.

### 16.8. Publicación de ramas

Para publicar una rama nueva:

    git push -u origin nombre-de-rama

Para una rama que ya tiene
seguimiento remoto configurado:

    git push

Antes de publicar cambios:

- Revisar git status.
- Verificar el commit.
- Comprobar que no contiene secretos.
- Confirmar la rama de destino.

### 16.9. Integración de ramas

Antes de realizar un merge:

- Verificar la rama de destino.
- Revisar cambios pendientes.
- Ejecutar las pruebas correspondientes.
- Identificar posibles conflictos.

Ejemplo conceptual:

    git switch rama-destino
    git merge rama-origen

Después del merge deben ejecutarse
las validaciones necesarias.

No integrar ramas únicamente porque
Git no detecte conflictos.

La ausencia de conflictos no garantiza
el funcionamiento del sistema.

### 16.10. Operaciones de riesgo

No ejecutar sin comprender
sus consecuencias:

    git reset --hard
    git clean -fd
    git push --force

Estas operaciones pueden eliminar
cambios o modificar el historial.

No deben utilizarse como primera
alternativa para resolver errores.

## 17. Gestión de archivos excluidos

El archivo .gitignore debe evitar
el versionado de elementos innecesarios
o confidenciales.

Ejemplos:

- .venv/
- __pycache__/
- node_modules/
- .env
- Archivos temporales.
- Logs.
- Cachés.
- Compilaciones generadas.
- Archivos locales de configuración.

Las exclusiones específicas de Expo,
React y Python deben mantenerse
según las necesidades del repositorio.

No excluir archivos necesarios
para reproducir el proyecto.

Los archivos de bloqueo de dependencias
deben conservarse cuando corresponda.

Si un archivo sensible ya fue versionado,
agregarlo a .gitignore no elimina
automáticamente su contenido del historial.

En ese caso deben evaluarse
las medidas de seguridad correspondientes.

## 18. Cambios en la base de datos

Antes de modificar PostgreSQL:

1. Identificar la necesidad funcional.
2. Revisar DATABASE.md.
3. Revisar BUSINESS_RULES.md.
4. Identificar las tablas afectadas.
5. Evaluar restricciones y relaciones.
6. Revisar los modelos ORM.
7. Evaluar el impacto sobre los servicios.
8. Preparar una modificación controlada.
9. Ejecutar pruebas.
10. Actualizar la documentación.

No eliminar tablas o columnas
sin comprobar sus dependencias.

No utilizar create_all como mecanismo
general de migración de esquemas existentes.

Debe mantenerse la coherencia entre:

- PostgreSQL.
- schema.sql.
- seed.sql.
- Modelos ORM.
- Servicios.
- Pruebas.

La estrategia definitiva de migraciones
debe verificarse antes de establecer
Alembic como herramienta obligatoria.

## 19. Seguridad durante el desarrollo

Las prácticas mínimas incluyen:

- No almacenar contraseñas en texto plano.
- No versionar secretos.
- No publicar tokens reales.
- No exponer datos personales en logs.
- Validar los datos recibidos.
- Comprobar permisos en el backend.
- Utilizar consultas parametrizadas.
- Mantener entornos independientes.
- Revisar las operaciones destructivas.

Los ejemplos utilizados en documentación
deben contener datos ficticios.

No compartir archivos .env reales
con asistentes de inteligencia artificial.

No registrar contraseñas temporales
reales en SESSION_LOG.md.

## 20. Metodología de trabajo con inteligencia artificial

### 20.1. Contexto previo

Antes de continuar el desarrollo,
la IA debe consultar los documentos
relevantes del repositorio.

Especialmente:

- AGENTS.md.
- CURRENT_STATE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.

Debe solicitar los archivos necesarios
cuando no tenga acceso al código.

No debe inventar el contenido
de archivos que no ha inspeccionado.

### 20.2. Explicaciones técnicas

Cuando se proponga código,
la IA debe explicar:

- Qué problema se está resolviendo.
- En qué archivo se trabajará.
- Qué componentes se modificarán.
- Qué hace el código.
- Por qué se utiliza esa solución.
- Cómo se verificará el resultado.

Las explicaciones deben adaptarse
al nivel de aprendizaje del desarrollador.

### 20.3. Instrucciones de ejecución

Cuando se proporcione un comando,
debe indicarse, cuando corresponda:

- Desde qué carpeta ejecutarlo.
- Qué terminal utilizar.
- Si requiere el entorno virtual.
- Qué configuración necesita.
- Qué resultado se espera.
- Qué riesgos puede presentar.

No asumir que el desarrollador
conoce la ubicación correcta
para ejecutar todos los comandos.

### 20.4. Desarrollo paso a paso

La IA debe dividir el trabajo
en pasos manejables.

Cuando una implementación requiera
validación del desarrollador,
debe esperar el resultado antes
de continuar con pasos dependientes.

No entregar múltiples modificaciones
complejas si todavía no se ha
verificado la primera.

### 20.5. Modificaciones de código

La IA debe priorizar la reutilización
y modificación localizada del código
existente.

No debe:

- Reescribir módulos completos
  sin una necesidad justificada.
- Eliminar funcionalidades existentes.
- Cambiar reglas de negocio confirmadas.
- Introducir dependencias innecesarias.
- Modificar la arquitectura por preferencia.
- Ejecutar operaciones destructivas
  sin autorización.

Cuando se necesite una modificación
amplia, debe explicar previamente
su impacto.

### 20.6. Tratamiento de incertidumbres

La IA debe distinguir entre:

- Hechos comprobados.
- Decisiones confirmadas.
- Implementaciones verificadas.
- Diseños planificados.
- Propuestas.
- Suposiciones.
- Pendientes.

Si existe una contradicción entre
el código y la documentación,
debe comunicarla antes de resolverla.

No debe presentar una propuesta
como una decisión previamente aprobada.

### 20.7. Independencia del desarrollador

La IA debe facilitar el aprendizaje
y la comprensión del sistema.

El desarrollador debe poder:

- Explicar el funcionamiento del código.
- Identificar sus componentes.
- Comprender las reglas de negocio.
- Ejecutar las pruebas.
- Interpretar los errores.
- Realizar modificaciones futuras.

La finalidad es reducir la dependencia
de una conversación o cuenta específica.

## 21. Inicio de una sesión de desarrollo

Procedimiento recomendado:

1. Abrir el repositorio.
2. Ejecutar git status.
3. Verificar la rama actual.
4. Consultar CURRENT_STATE.md.
5. Consultar SESSION_LOG.md.
6. Identificar el siguiente objetivo.
7. Activar el entorno correspondiente.
8. Verificar la base de datos utilizada.
9. Revisar los archivos involucrados.
10. Continuar con la implementación.

No repetir configuraciones que ya
se encuentren correctamente establecidas.

## 22. Finalización de una sesión

Antes de terminar una sesión:

1. Revisar las modificaciones.
2. Ejecutar las pruebas necesarias.
3. Identificar errores pendientes.
4. Actualizar CURRENT_STATE.md
   si cambia el estado del proyecto.
5. Actualizar KNOWN_ISSUES.md
   si aparecen o se resuelven errores.
6. Registrar la sesión en SESSION_LOG.md.
7. Actualizar DECISIONS.md
   si se adopta una nueva decisión.
8. Revisar git status.
9. Crear un commit cuando exista
   un conjunto coherente de cambios.
10. Publicar los cambios cuando corresponda.

No es necesario modificar todos
los documentos después de cada
pequeño cambio.

Solo deben actualizarse aquellos
cuyo contenido resulte afectado.

## 23. Criterios de finalización de funcionalidades

Una funcionalidad puede considerarse
terminada cuando, según corresponda:

- Cumple las reglas de negocio.
- Posee una implementación funcional.
- Mantiene la integridad de los datos.
- Aplica los controles de seguridad.
- Gestiona errores esperados.
- Supera las pruebas correspondientes.
- No introduce regresiones conocidas.
- Cuenta con documentación suficiente.
- El desarrollador comprende
  su funcionamiento.

La integración con los frontends
debe comprobarse cuando forme parte
del alcance de la funcionalidad.

No confundir una implementación
parcial con una funcionalidad terminada.

## 24. Despliegue

El despliegue definitivo se abordará
después de completar e integrar
los componentes principales.

Se contempla:

- React compilado.
- FastAPI.
- PostgreSQL.
- Nginx.
- Configuración de HTTPS.
- Almacenamiento de evidencias.
- Configuración por entorno.

La topología definitiva de servidores
debe contrastarse con ARCHITECTURE.md
y las necesidades reales del despliegue.

No utilizar configuraciones de desarrollo
como configuración definitiva
de producción.

Vercel no constituye un requisito
obligatorio dentro del alcance actual.

Los procedimientos definitivos
de despliegue se documentarán
cuando sean implementados y verificados.

## 25. Control de la documentación

Fecha de creación: 2026-12-09.

Fuentes de referencia:

- Conversaciones de desarrollo de SendBox.
- Configuración del backend FastAPI.
- Integración de los frontends.
- Configuración de PostgreSQL.
- Historial de Git.
- Decisiones del proyecto.
- Metodología de trabajo acordada.

Documentos relacionados:

- PROJECT_CONTEXT.md.
- ARCHITECTURE.md.
- DATABASE.md.
- BUSINESS_RULES.md.
- DECISIONS.md.
- TESTING.md.
- ROADMAP.md.
- CURRENT_STATE.md.
- KNOWN_ISSUES.md.
- SESSION_LOG.md.
- AGENTS.md.

Los comandos y ejemplos de esta guía
deben contrastarse con el estado
actual del repositorio.

No todos los procedimientos descritos
representan funcionalidades
ya implementadas.

Algunas convenciones constituyen
recomendaciones para mantener
la calidad y continuidad del desarrollo.

Cuando exista una diferencia entre
esta guía y la configuración real,
debe investigarse su origen antes
de realizar modificaciones.
