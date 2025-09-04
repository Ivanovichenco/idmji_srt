# Diseño de la Interfaz Gráfica para idmji_srt

## Elementos de la Interfaz

1. **Título de la aplicación**: "Descargador de Subtítulos y Transcripciones de YouTube"
2. **Campo de entrada**: Para la URL del canal o video de YouTube
3. **Botón "Descargar"**: Para iniciar el proceso de descarga
4. **Área de progreso**: Barra de progreso que muestre el avance de las descargas
5. **Área de registro (log)**: Panel de texto para mostrar los mensajes de registro en tiempo real
6. **Botón "Detener"**: Para cancelar el proceso de descarga (opcional)
7. **Indicador de estado**: Muestra si la aplicación está lista, descargando o completado
8. **Botón "Abrir carpeta de descargas"**: Para acceder fácilmente a los archivos descargados

## Diseño Visual

```
+-------------------------------------------------------------+
| Descargador de Subtítulos y Transcripciones de YouTube     |
+-------------------------------------------------------------+
| URL de canal o video: [_______________________________]     |
|                    [ Descargar ]  [ Detener ]               |
+-------------------------------------------------------------+
| Estado: Listo                                               |
| Progreso: [|||||||||||||||||||||||||||||||||||||||    ] 75%  |
+-------------------------------------------------------------+
| Registro de actividades:                                    |
| > Iniciando proceso...                                      |
| > Obteniendo lista de videos...                             |
| > Procesando video 1/10: Título del video                   |
| > Descargando subtítulos...                                 |
| > Descargando transcripción...                              |
| > Completado video 1/10                                     |
|                                                             |
|                                                             |
|                                                             |
|                                                             |
|                                                             |
+-------------------------------------------------------------+
| [ Abrir carpeta de descargas ]                              |
+-------------------------------------------------------------+
```

## Funcionalidades

1. **Validación de URL**: Verificar que la URL ingresada sea válida antes de iniciar el proceso
2. **Progreso detallado**: Mostrar el progreso tanto general como por video
3. **Registro en tiempo real**: Actualizar el panel de registro con mensajes de log
4. **Manejo de errores**: Mostrar mensajes de error amigables al usuario
5. **Apertura de carpeta**: Facilitar el acceso a los archivos descargados

## Interacción del Usuario

1. El usuario ingresa la URL del canal o video en el campo de texto
2. El usuario hace clic en "Descargar" para iniciar el proceso
3. La aplicación muestra el progreso y registros en tiempo real
4. Al finalizar, el usuario puede hacer clic en "Abrir carpeta de descargas" para ver los archivos