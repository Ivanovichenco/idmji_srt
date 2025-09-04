# Actualización sobre las URLs de los canales

Después de realizar pruebas, hemos encontrado que las URLs de los canales de YouTube en el formato `@nombre` pueden no funcionar correctamente con yt-dlp debido a cambios en la estructura de YouTube.

## Formatos recomendados para canales:

1. **URL del canal por ID**:
   ```
   https://www.youtube.com/channel/ID_DEL_CANAL
   ```

2. **URL del canal por nombre personalizado**:
   ```
   https://www.youtube.com/c/NOMBRE_DEL_CANAL
   ```

3. **URL del usuario**:
   ```
   https://www.youtube.com/user/NOMBRE_DE_USUARIO
   ```

## Solución temporal:

Mientras se investiga más a fondo, se recomienda:

1. Usar listas de reproducción específicas en lugar de canales completos
2. Verificar las URLs de los canales en el navegador para obtener el formato correcto
3. Usar el ID del canal cuando esté disponible

## Próximos pasos:

1. Actualizar el scraper de canales para manejar mejor los diferentes formatos
2. Implementar una verificación de URL antes de procesar
3. Agregar más opciones de entrada para diferentes formatos de URL