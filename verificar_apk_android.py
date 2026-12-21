#!/usr/bin/env python3
"""Verificación obligatoria de un APK release de JARVIS ES para Android.

Comprueba descarga pública/suma SHA-256, integridad ZIP, firma release v2,
zipalign 4 y 16 KB, manifiesto, versión, ABI y ausencia de debug/testOnly.
Uso:
  verificar_apk_android.py --url URL --sha256 HEX --version-code 3020007
  verificar_apk_android.py --apk ruta/app.apk --sha256 HEX --version-code 3020007
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

EXPECTED_PACKAGE = "com.jarvis.es.dev"
EXPECTED_VERSION_NAME = "3.2.0"
EXPECTED_MIN_SDK = "24"
EXPECTED_TARGET_SDK = "36"
EXPECTED_CERT_SHA256 = "59d3d01647835736fdf1ea7593c4e9d47469389e94d95231c9be31618606bae5"
EXPECTED_CERT_DN = "CN=JARVIS Release, OU=Android, O=JARVIS, C=MX"

failures = []


def ok(label, detail=""):
    print(f"[OK] {label}" + (f": {detail}" if detail else ""))


def fail(label, detail=""):
    failures.append(label)
    print(f"[FALLO] {label}" + (f": {detail}" if detail else ""))


def run(cmd, timeout=180):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def find_build_tools(explicit=None):
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    for env in ("ANDROID_BUILD_TOOLS", "ANDROID_HOME", "ANDROID_SDK_ROOT"):
        raw = os.environ.get(env)
        if not raw:
            continue
        base = Path(raw)
        if (base / "aapt2").exists():
            candidates.append(base)
        else:
            bt = base / "build-tools"
            if bt.is_dir():
                candidates.extend(sorted(bt.iterdir(), key=lambda p: p.name, reverse=True))
    for p in Path("/home/codespace/android-sdk/build-tools").glob("*") if Path("/home/codespace/android-sdk/build-tools").is_dir() else []:
        candidates.append(p)
    for c in candidates:
        if (c / "aapt2").exists() and (c / "apksigner").exists() and (c / "zipalign").exists():
            return c
    return None


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--apk")
    src.add_argument("--url")
    ap.add_argument("--sha256", required=True)
    ap.add_argument("--version-code", required=True)
    ap.add_argument("--build-tools")
    args = ap.parse_args()

    tmpdir = None
    try:
        if args.url:
            tmpdir = tempfile.mkdtemp(prefix="jarvis-apk-verify-")
            apk_path = Path(tmpdir) / "app.apk"
            req = urllib.request.Request(args.url, headers={"User-Agent": "JARVIS-verify/1.0"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                status = getattr(resp, "status", 200)
                ctype = resp.headers.get("Content-Type", "")
                with open(apk_path, "wb") as out:
                    shutil.copyfileobj(resp, out)
            if status == 200:
                ok("Descarga pública HTTP 200", f"{ctype}, {apk_path.stat().st_size} bytes")
            else:
                fail("Descarga pública HTTP 200", f"HTTP {status}")
        else:
            apk_path = Path(args.apk)

        if not apk_path.is_file() or apk_path.stat().st_size == 0:
            fail("APK presente y no vacío")
            return finish()
        ok("APK presente", f"{apk_path.stat().st_size} bytes")

        digest = sha256_of(apk_path)
        if digest.lower() == args.sha256.lower():
            ok("SHA-256 coincide con el publicado", digest)
        else:
            fail("SHA-256 coincide con el publicado", f"esperado {args.sha256}, obtenido {digest}")

        # Integridad del ZIP: detecta descargas truncadas/corruptas como las que Android rechaza.
        try:
            with zipfile.ZipFile(apk_path) as z:
                bad = z.testzip()
                if bad is None:
                    ok("Integridad ZIP (CRC de todas las entradas)", "sin errores")
                else:
                    fail("Integridad ZIP (CRC de todas las entradas)", f"entrada corrupta: {bad}")
                names = z.namelist()
                libs = [n for n in names if n.startswith("lib/")]
                abis = sorted({n.split("/")[1] for n in libs if len(n.split("/")) > 2})
                if abis == ["arm64-v8a"]:
                    ok("ABI única", "arm64-v8a")
                else:
                    fail("ABI única", f"encontradas: {abis}")
                if "lib/arm64-v8a/libjarvis_studio_gui_lib.so" in names:
                    ok("Biblioteca nativa principal presente")
                else:
                    fail("Biblioteca nativa principal presente")
                not_stored = []
                with zipfile.ZipFile(apk_path) as z2:
                    for info in z2.infolist():
                        if info.filename.startswith("lib/") and info.compress_type != zipfile.ZIP_STORED:
                            not_stored.append(info.filename)
                if not not_stored:
                    ok("Bibliotecas nativas sin comprimir (extractNativeLibs=false)", "ZIP_STORED")
                else:
                    fail("Bibliotecas nativas sin comprimir", ", ".join(not_stored[:3]))
        except zipfile.BadZipFile as e:
            fail("Integridad ZIP (CRC de todas las entradas)", str(e))
            names = []

        tools = find_build_tools(args.build_tools)
        if not tools:
            fail("Android build-tools", "no se encontró aapt2/apksigner/zipalign (usa --build-tools o ANDROID_HOME)")
            return finish()
        ok("Android build-tools", str(tools))

        r = run([str(tools / "apksigner"), "verify", "--verbose", "--print-certs", str(apk_path)])
        out = r.stdout + r.stderr
        if r.returncode == 0 and "Verifies" in out and "Verified using v2 scheme (APK Signature Scheme v2): true" in out:
            ok("Firma APK válida", "APK Signature Scheme v2")
        else:
            fail("Firma APK válida", out[-400:])
        if f"certificate SHA-256 digest: {EXPECTED_CERT_SHA256}" in out:
            ok("Certificado release esperado", EXPECTED_CERT_SHA256)
        else:
            fail("Certificado release esperado", "SHA-256 del firmante no coincide")
        if f"certificate DN: {EXPECTED_CERT_DN}" in out:
            ok("DN del certificado release", EXPECTED_CERT_DN)
        else:
            fail("DN del certificado release", "no coincide")

        r = run([str(tools / "zipalign"), "-c", "4", str(apk_path)])
        if r.returncode == 0:
            ok("zipalign 4 bytes")
        else:
            fail("zipalign 4 bytes", (r.stdout + r.stderr)[-300:])
        r = run([str(tools / "zipalign"), "-c", "-P", "16", "4", str(apk_path)])
        if r.returncode == 0:
            ok("zipalign 16 KB (páginas de 16 KB)")
        else:
            fail("zipalign 16 KB (páginas de 16 KB)", (r.stdout + r.stderr)[-300:])

        r = run([str(tools / "aapt2"), "dump", "badging", str(apk_path)])
        badging = r.stdout
        first = badging.splitlines()[0] if badging else ""
        want = (
            f"package: name='{EXPECTED_PACKAGE}' versionCode='{args.version_code}' "
            f"versionName='{EXPECTED_VERSION_NAME}'"
        )
        if want in first:
            ok("Paquete y versión", f"{EXPECTED_PACKAGE} · versionCode {args.version_code} · {EXPECTED_VERSION_NAME}")
        else:
            fail("Paquete y versión", first[:250])
        if f"minSdkVersion:'{EXPECTED_MIN_SDK}'" in badging:
            ok("minSdkVersion", EXPECTED_MIN_SDK)
        else:
            fail("minSdkVersion", f"no es {EXPECTED_MIN_SDK}")
        if f"targetSdkVersion:'{EXPECTED_TARGET_SDK}'" in badging:
            ok("targetSdkVersion", EXPECTED_TARGET_SDK)
        else:
            fail("targetSdkVersion", f"no es {EXPECTED_TARGET_SDK}")
        m = re.search(r"native-code: ([^\n]+)", badging)
        if m and m.group(1).strip().strip("'\"") == "arm64-v8a":
            ok("native-code", "arm64-v8a")
        else:
            fail("native-code", m.group(1) if m else "no declarado")

        r = run([str(tools / "aapt2"), "dump", "xmltree", str(apk_path), "--file", "AndroidManifest.xml"])
        manifest = r.stdout
        if re.search(r"debuggable\([^)]*\)=(true|1|-1)\b", manifest):
            fail("Sin android:debuggable=true")
        else:
            ok("Sin android:debuggable=true")
        if re.search(r"testOnly\([^)]*\)=(true|1|-1)\b", manifest):
            fail("Sin android:testOnly=true")
        else:
            ok("Sin android:testOnly=true")
        if "extractNativeLibs(0x010104ea)=false" in manifest:
            ok("extractNativeLibs=false")
        else:
            fail("extractNativeLibs=false", "no encontrado en el manifiesto")

        return finish()
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


def finish():
    if failures:
        print("\nRESULTADO: REQUISITOS OBLIGATORIOS INCUMPLIDOS")
        for f in failures:
            print(f" - {f}")
        return 1
    print("\nRESULTADO: TODOS LOS REQUISITOS OBLIGATORIOS CUMPLIDOS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
