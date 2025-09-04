# Requerimientos para la aplicación idmji_srt

## Requerimientos Funcionales

### RF-1: Identificación y Recopilación de URLs de Videos
- **Entrada de URL de canal**: La aplicación debe aceptar la URL de un canal de YouTube como entrada.
- **Obtención automática de videos**: Debe obtener automáticamente una lista completa de todas las URLs de los videos públicos del canal.
- **Gestión de paginación**: Debe manejar la paginación de YouTube para recopilar todos los videos, independientemente de su antigüedad.

### RF-2: Descarga de Archivos de Subtítulos (.srt)
- **Descarga de subtítulos por video**: Para cada URL de video, la aplicación debe descargar los subtítulos disponibles.
- **Prioridad de idioma**: Debe priorizar la descarga de subtítulos en español. Si no existen, debe descargar los subtítulos autogenerados por YouTube en español.
- **Omisión de videos sin subtítulos en español**: Si no hay subtítulos en español de ningún tipo, el video debe ser omitido y registrado en un log.

### RF-3: Descarga de Transcripciones de Audio (.txt)
- **Descarga de transcripciones**: Para cada URL de video, la aplicación debe descargar una transcripción del audio.
- **Método eficiente**: Se puede configurar yt-dlp para descargar los subtítulos autogenerados y guardarlos en formato .txt sin marcas de tiempo.

### RF-4: Formato y Estructura de los Archivos de Salida
- **Nombres de archivo sanitizados**: Cada archivo .srt y .txt debe llevar el mismo nombre que el título del video, sanitizado para ser válido.
- **Encabezado con metadatos**: Cada archivo descargado debe incluir un encabezado con:
  - Título del Video
  - URL del Video
  - Fecha de Publicación

### RF-5: Organización de Archivos y Carpetas
- **Estructura de carpetas organizada**:
  - Carpeta principal con el nombre del canal
  - Subcarpeta SRT para archivos de subtítulos
  - Subcarpeta TXT para transcripciones
- **Ubicación predeterminada**: Los archivos se organizarán en una estructura tipo: `/Descargas/[Nombre_Canal]/SRT/` y `/Descargas/[Nombre_Canal]/TXT/`

### RF-6: Interfaz de Usuario y Usabilidad
- **Interfaz de línea de comandos (CLI)**: La aplicación debe tener una interfaz CLI simple.
- **Ejecución con URL**: El usuario debe poder iniciar el proceso ejecutando un script y proporcionando la URL del canal.
- **Visualización de progreso**: Debe mostrar el progreso en tiempo real (ej. "Descargando video 5 de 250: [Título del Video]...").

### RF-7: Gestión de Errores y Resiliencia
- **Manejo de errores robusto**: Debe manejar errores comunes como videos sin subtítulos, problemas de red o cambios en la API de YouTube.
- **Sistema de reintentos**: Debe implementar reintentos para descargas fallidas.
- **Registro de errores**: Debe generar un archivo de log (ej. log.txt) que registre los videos que no pudieron ser procesados y el motivo.

## Requerimientos No Funcionales

### RNF-1: Plataforma y Dependencias
- **Lenguaje de programación**: Python 3.7 o superior.
- **Dependencias principales**:
  - yt-dlp: Biblioteca principal para interactuar con YouTube y descargar contenido.
  - Otras posibles bibliotecas: requests (manejo de red), tqdm (barras de progreso).
- **Gestión de dependencias**: Se debe proporcionar un archivo requirements.txt y opcionalmente un script de instalación (setup.sh).

### RNF-2: Mantenibilidad
- **Código bien documentado**: El código debe tener comentarios claros.
- **Estructura modular**: Debe tener una estructura modular (módulos separados para obtención de URLs, descarga y manejo de archivos).

### RNF-3: Rendimiento
- **Eficiencia en el uso de red**: La aplicación debe ser eficiente en el uso de la red.
- **Descarga concurrente**: Se podría explorar la descarga concurrente (usando asyncio o multithreading) para acelerar el proceso.