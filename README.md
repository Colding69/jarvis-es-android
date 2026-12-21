# JARVIS ES para Android

APK **release firmado** de JARVIS ES (adaptación al español de JARVIS v3.2.0), solo para teléfonos **arm64-v8a**.

## Descarga

- **APK (release firmado):** [jarvis-es-development-arm64-release.apk](https://github.com/Colding69/jarvis-es-android/releases/download/v3.2.0-es/jarvis-es-development-arm64-release.apk)
- **Repositorio:** https://github.com/Colding69/jarvis-es-android
- **Suma SHA-256:**
  `6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce`

## Datos del APK

| Campo | Valor |
|---|---|
| Archivo | `jarvis-es-development-arm64-release.apk` |
| Tamaño | 56.902.621 bytes (54,3 MiB) |
| Paquete | `com.jarvis.es.dev` |
| Versión | 3.2.0 (versionCode 3020007) |
| Android mínimo | 7.0 (API 24) |
| Android objetivo | 16 (API 36) |
| ABI incluida | Solo `arm64-v8a` |
| Firma | APK Signature Scheme v2 (release, Gradle) |
| Certificado | `CN=JARVIS Release, OU=Android, O=JARVIS, C=MX` |
| SHA-256 del certificado | `59d3d01647835736fdf1ea7593c4e9d47469389e94d95231c9be31618606bae5` |

Verificado offline con `apksigner verify` (v2 válido, no debuggable), `zipalign -c` correcto y `aapt` (solo `arm64-v8a`). No se probó en un dispositivo físico.

## Requisitos obligatorios para considerarse utilizable en Android

Un APK solo puede presentarse como utilizable en Android si cumple todos los puntos de [REQUISITOS_ANDROID.md](REQUISITOS_ANDROID.md): compilación release arm64, firma release v2 con el certificado esperado, `zipalign` 4 y 16 KB, manifiesto sin `debuggable`/`testOnly`, integridad ZIP/CRC, descarga pública con SHA-256 coincidente y publicación coherente. También es obligatorio verificar la instalación y el arranque en un teléfono Android real (Android 7.0+, `arm64-v8a`, «instalar apps desconocidas» permitido).

Antes de instalar, verifica que la descarga esté íntegra (un archivo con otro SHA-256 o con CRC incorrecto está corrupto: bórralo y descárgalo de nuevo):

```bash
sha256sum jarvis-es-development-arm64-release.apk
# Debe mostrar: 6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce
unzip -t jarvis-es-development-arm64-release.apk | tail -n 1
```

Verificación completa con Android build-tools:

```bash
python3 verificar_apk_android.py \
  --url https://github.com/Colding69/jarvis-es-android/releases/download/v3.2.0-es/jarvis-es-development-arm64-release.apk \
  --sha256 6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce \
  --version-code 3020007
```

Estado build 3020007: requisitos 1 a 7 cumplidos y verificados sobre la URL pública; requisito 8 (instalación y arranque real) pendiente de confirmación del usuario.

## Instalación

1. Descarga el APK en un teléfono Android arm64 (Android 7.0 o superior).
2. Permite instalar aplicaciones desconocidas para el navegador o gestor de archivos y abre el APK.
3. Concede los permisos que solicite el onboarding. Accesibilidad y acceso a notificaciones son opcionales; el resto es necesario para el funcionamiento completo.
4. Configura tu clave de DeepSeek en el onboarding o en Ajustes (se guarda en el almacén seguro de Android; nunca se incluye en la app).

## Funciones principales

- **DeepSeek principal por defecto**, con Gemini, Vertex, Groq, OpenRouter, NVIDIA y Mistral disponibles.
- **Agente más directo:** comandos directos, palabras de unión y detección de complejidad/tarea de un paso en español; las lecturas simples omiten la revisión extra de finalización.
- **Interfaz y voz en español** (`es-CO`), TTS solo con voces masculinas españolas (si no hay voz masculina disponible, no habla), lectura de dominios a 1.4× y sin leer URLs completas.
- **Modo voz con DeepSeek:** la entrada de voz usa el reconocimiento nativo de Android si no hay clave de Groq/Vertex, así que funciona solo con la clave de DeepSeek; con Groq/Vertex sigue usando Whisper/Chirp.
- **Robot flotante persistente** sobre otras apps, arrastrable, con burbuja de estado; se oculta solo cuando JARVIS está delante o cuando la pantalla está bloqueada con la opción de bloqueo activa (desactivada por defecto).
- **Orquestador** con cola de tareas, cancelación por voz/texto, progreso hablado y aclaraciones de contactos.
- **Confirmaciones solo para pagos y acciones peligrosas**; mensajes, llamadas, búsquedas y archivos rutinarios se ejecutan directamente.
- **Envío de imágenes** por lotes (máximo 5), cantidad exacta solicitada, búsqueda Openverse, deduplicación dHash y auto-envío en WhatsApp mediante Accesibilidad cuando está disponible.
- **Español total:** interfaz, documentación, notificaciones, errores, voz y textos nativos en español; los errores de cuota muestran la causa real (saldo DeepSeek) sin ruido de modelos gratuitos.
- **Sin «Manos libres»:** interruptor eliminado de Ajustes ▸ Voz y forzado desactivado; los gestos y actividades se conservan.
- **Accesibilidad y acceso a notificaciones opcionales:** ambos pueden omitirse en el onboarding; JARVIS funciona en segundo plano sin Accesibilidad.
- **Modo lite** para dispositivos de gama baja y logo nuevo.

## Limitaciones conocidas

- Requiere conexión a internet para voz en la nube y proveedores de IA.
- El detector acústico de wake word usa el modelo inglés `hey_jarvis.onnx`; el saludo «Oye/Hola/Hey Jarvis» se acepta por transcripción, pero el despertar acústico en español no está verificado.
- El auto-envío de imágenes en WhatsApp necesita el permiso de Accesibilidad; sin él, la imagen queda adjunta y la app avisa de que no se envió. El acceso a notificaciones es opcional y puede omitirse en el onboarding.
- Las pruebas en dispositivo (robot flotante, permisos, TTS real, rendimiento en Tecno Spark Go 1 KL4 y DeepSeek real) quedan a cargo del usuario; la validación de este APK fue offline.
- La clave de firma release no se publica en este repositorio.

## Verificar la descarga

```bash
sha256sum jarvis-es-development-arm64-release.apk
# Debe mostrar: 6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce
```
