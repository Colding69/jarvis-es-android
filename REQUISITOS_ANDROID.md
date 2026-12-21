# Requisitos obligatorios para declarar un APK utilizable en Android

Este documento es normativo para JARVIS ES. Un APK **no puede publicarse ni presentarse como «utilizable en Android»** si incumple cualquiera de estos requisitos. El cumplimiento se comprueba con `verificar_apk_android.py` antes de publicar y de nuevo sobre la descarga pública después de publicar.

## Requisitos obligatorios

1. **Compilación release arm64:** APK firmado en release para `com.jarvis.es.dev`, `versionName` `3.2.0`, `minSdk` 24 (Android 7.0+), `targetSdk` 36, solo `arm64-v8a` y `versionCode` nuevo cuando corresponda.
2. **Firma release:** `apksigner verify --verbose --print-certs` debe devolver `Verifies` con APK Signature Scheme v2 y el certificado release `CN=JARVIS Release, OU=Android, O=JARVIS, C=MX`, SHA-256 `59d3d01647835736fdf1ea7593c4e9d47469389e94d95231c9be31618606bae5`. No se acepta firma debug.
3. **Alineación:** `zipalign -c 4` y `zipalign -c -P 16 4` correctos (4 bytes y páginas de 16 KB).
4. **Manifiesto:** sin `android:debuggable=true` ni `android:testOnly=true`, con `extractNativeLibs=false`; bibliotecas nativas sin comprimir (`ZIP_STORED`).
5. **Integridad del archivo:** `unzip -t` / CRC del ZIP sin errores. Un APK con bloques corruptos o CRC incorrecto no debe instalarse.
6. **Descarga pública y suma:** la URL de la release debe ser pública, responder HTTP 200 con `application/vnd.android.package-archive`, tamaño exacto y SHA-256 idéntico al publicado en `SHA256SUMS.txt`, en README y en el digest del asset de GitHub. Si el archivo descargado en el teléfono tiene otro SHA-256 o falla `unzip -t`, se considera descarga corrupta: se borra y se descarga de nuevo; no se instala.
7. **Publicación coherente:** el mismo APK (mismo SHA-256) debe estar en `releases/`, en `main` de `Colding69/Skydive-para-telefono` y en el repo público `Colding69/jarvis-es-android` (README, `SHA256SUMS.txt` y asset de la release `v3.2.0-es`).
8. **Instalación y arranque en Android real:** antes de declararlo utilizable hay que instalar el APK descargado íntegro en un teléfono Android `arm64-v8a` con Android 7.0 o superior (API 24+), con «instalar apps desconocidas» permitido, y abrir la app. Cualquier error del instalador bloquea la declaración de utilizable y debe registrarse con su mensaje exacto y el resultado de `sha256sum` del archivo del teléfono. El agente no instala en el teléfono del usuario por ADB sin autorización expresa; cuando la prueba la hace el usuario, se deja constancia aquí.

## Verificación automática

```bash
python3 verificar_apk_android.py \
  --url https://github.com/Colding69/jarvis-es-android/releases/download/v3.2.0-es/jarvis-es-development-arm64-release.apk \
  --sha256 6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce \
  --version-code 3020007
```

El script exige `aapt2`, `apksigner` y `zipalign` (Android build-tools; usa `--build-tools` o `ANDROID_HOME`). Devuelve código 0 solo si se cumplen todos los requisitos de los puntos 1 a 6.

## Estado de la release actual (build 3020007)

- Puntos 1 a 7: **cumplidos** y verificados sobre la URL pública el 2026-12-21 (SHA-256 `6e5eb73fa448c8f7c204ad6e745cc21fd25693d84054f9e11efa31acc09d0cce`, 56.902.621 bytes).
- Punto 8: **pendiente de confirmación en el teléfono del usuario**. El intento previo falló porque el archivo guardado en el teléfono estaba corrupto (SHA-256 distinto y CRC incorrecto en dos bibliotecas nativas), no por el APK publicado; hay que descargarlo de nuevo completo y verificar el SHA-256 antes de instalar.
