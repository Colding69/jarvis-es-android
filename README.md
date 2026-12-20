# JARVIS ES para Android

APK **release firmado** de JARVIS ES (adaptación al español de JARVIS v3.2.0), solo para teléfonos **arm64-v8a**.

## Descarga

- **APK (release firmado):** [jarvis-es-development-arm64-release.apk](https://github.com/Colding69/jarvis-es-android/releases/download/v3.2.0-es/jarvis-es-development-arm64-release.apk)
- **Repositorio:** https://github.com/Colding69/jarvis-es-android
- **Suma SHA-256:**
  `3186db94e1bc68415e898485dd17b3cd5f584a156572f0003ece84a48b5b5827`

## Datos del APK

| Campo | Valor |
|---|---|
| Archivo | `jarvis-es-development-arm64-release.apk` |
| Tamaño | 56.804.317 bytes (55 MiB) |
| Paquete | `com.jarvis.es.dev` |
| Versión | 3.2.0 (versionCode 3020005) |
| Android mínimo | 7.0 (API 24) |
| Android objetivo | 16 (API 36) |
| ABI incluida | Solo `arm64-v8a` |
| Firma | APK Signature Scheme v2 (release, Gradle) |
| Certificado | `CN=JARVIS Release, OU=Android, O=JARVIS, C=MX` |
| SHA-256 del certificado | `59d3d01647835736fdf1ea7593c4e9d47469389e94d95231c9be31618606bae5` |

Verificado offline con `apksigner verify` (v2 válido, no debuggable), `zipalign -c` correcto y `aapt` (solo `arm64-v8a`). No se probó en un dispositivo físico.

## Instalación

1. Descarga el APK en un teléfono Android arm64 (Android 7.0 o superior).
2. Permite instalar aplicaciones desconocidas para el navegador o gestor de archivos y abre el APK.
3. Concede los permisos que solicite el onboarding. Accesibilidad es opcional; el resto es necesario para el funcionamiento completo.
4. Configura tu clave de DeepSeek en el onboarding o en Ajustes (se guarda en el almacén seguro de Android; nunca se incluye en la app).

## Funciones principales

- **DeepSeek principal por defecto**, con Gemini, Vertex, Groq, OpenRouter, NVIDIA y Mistral disponibles.
- **Interfaz y voz en español** (`es-CO`), TTS solo con voces españolas, lectura de dominios a 1.4× y sin leer URLs completas.
- **Robot flotante persistente** sobre otras apps, arrastrable, con burbuja de estado, ocultación en pantalla completa/video y opción de pantalla de bloqueo (desactivada por defecto).
- **Orquestador** con cola de tareas, cancelación por voz/texto, progreso hablado y aclaraciones de contactos.
- **Confirmaciones solo para pagos y acciones peligrosas**; mensajes, llamadas, búsquedas y archivos rutinarios se ejecutan directamente.
- **Envío de imágenes** por lotes (máximo 5), cantidad exacta solicitada, búsqueda Openverse, deduplicación dHash y auto-envío en WhatsApp mediante Accesibilidad cuando está disponible.
- **Acceso a notificaciones opcional:** en el onboarding se puede omitir igual que Accesibilidad; JARVIS funciona sin él (no podrá leer notificaciones).
- **Modo lite** para dispositivos de gama baja y nuevo logo.

## Limitaciones conocidas

- Requiere conexión a internet para voz en la nube y proveedores de IA.
- El detector acústico de wake word usa el modelo inglés `hey_jarvis.onnx`; el saludo «Oye/Hola/Hey Jarvis» se acepta por transcripción, pero el despertar acústico en español no está verificado.
- El auto-envío de imágenes en WhatsApp necesita el permiso de Accesibilidad; sin él, la imagen queda adjunta y la app avisa de que no se envió. El acceso a notificaciones es opcional y puede omitirse en el onboarding.
- Las pruebas en dispositivo (robot flotante, permisos, TTS real, rendimiento en Tecno Spark Go 1 KL4 y DeepSeek real) quedan a cargo del usuario; la validación de este APK fue offline.
- La clave de firma release no se publica en este repositorio.

## Verificar la descarga

```bash
sha256sum jarvis-es-development-arm64-release.apk
# Debe mostrar: 3186db94e1bc68415e898485dd17b3cd5f584a156572f0003ece84a48b5b5827
```
