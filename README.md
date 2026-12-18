# NEXUS AI 2.3 — prototipo Android de investigación

## Qué incluye
- Interfaz Kivy para Android.
- Motor local SQLite para guardar investigaciones y dispositivos registrados.
- Generador transparente de preguntas de investigación.
- Registro de módulos y permisos; no instala ni ejecuta código remoto.
- Base de datos guardada en el espacio privado de la aplicación Android.

## Crear el APK desde GitHub (sin PC)
1. Sube **todo el contenido** de esta carpeta al repositorio `NEXUS-AI` (incluida la carpeta oculta `.github`).
2. En GitHub, abre la pestaña **Actions** del repositorio.
3. Selecciona **Build NEXUS AI APK** y pulsa **Run workflow**. También se inicia al subir cambios a `main`.
4. Espera a que el trabajo termine en verde. Si falla, abre el trabajo y revisa el primer paso rojo; no instales un APK incompleto.
5. En la ejecución completada, baja a **Artifacts** y descarga `NEXUS-AI-debug-APK`.

El primer build puede tardar bastante porque descarga Android SDK/NDK. GitHub puede cambiar herramientas o dependencias y un build puede requerir ajustes; esta configuración aún debe validarse en GitHub Actions.

## Pruebas locales
Python 3.10+:

    python -m unittest discover -s tests -v

## Límites y seguridad
Esta versión es un cuaderno local de investigación. No incluye investigación web automática, descubrimiento de dispositivos, Bluetooth, sincronización ni control de hardware. Los conectores futuros deben usar APIs oficiales, identificarse claramente y solicitar permisos explícitos. No se replica ni oculta en otros dispositivos.

No se ha generado ni probado un APK en un dispositivo físico desde este entorno. El workflow prepara una compilación de depuración; no es una publicación firmada para Play Store.
