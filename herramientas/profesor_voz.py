r"""
=============================================================================
HERRAMIENTA: PROFESOR CON VOZ NATURAL EN ESPAÑOL
=============================================================================
Objetivo:
  Permitir que tu PC te hable en voz alta con una voz neuronal natural en
  español mientras estudias tus clases en Visual Studio Code.

  - Si tienes internet: usa 'edge-tts' (voz natural tipo profesor humano).
  - Si NO tienes internet: usa automáticamente la voz local de Windows
    (Microsoft Sabina) como respaldo para que nunca deje de funcionar.

Ejemplos de uso desde la terminal de VS Code:
  1) Decir una frase directamente:
     .venv\Scripts\python.exe herramientas\profesor_voz.py "Hola Edgar, bienvenido a tu clase."

  2) Leer un texto largo desde un archivo:
     .venv\Scripts\python.exe herramientas\profesor_voz.py --archivo nota.txt

  3) Cambiar de voz (ej. voz femenina Dalia o voz dominicana Emilio):
     .venv\Scripts\python.exe herramientas\profesor_voz.py --voz es-DO-EmilioNeural "Vamos a empezar."
=============================================================================
"""

import argparse
import asyncio
import ctypes
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

# Voz por defecto: Andrew Multilingual (conversacional de última generación;
# habla español muy natural y pronuncia perfecto términos técnicos en inglés).
# Otras opciones: "en-US-AvaMultilingualNeural", "es-DO-EmilioNeural", "es-US-AlonsoNeural"
VOZ_POR_DEFECTO = "en-US-AndrewMultilingualNeural"
VELOCIDAD_POR_DEFECTO = "+0%"


def _mci(comando: str) -> int:
    """
    Envía un comando multimedia nativo a Windows (winmm.dll).
    Esto nos permite reproducir MP3 sin abrir ventanas externas del reproductor.
    """
    return ctypes.windll.winmm.mciSendStringW(comando, None, 0, 0)


def reproducir_mp3_windows(ruta_mp3: Path) -> None:
    """Reproduce un archivo MP3 en Windows y espera a que termine de hablar."""
    # Creamos un alias único para evitar choques si se llama varias veces seguidas
    alias = f"profesor_{uuid.uuid4().hex[:8]}"
    ruta_texto = str(ruta_mp3.resolve())

    try:
        # 1. Abrimos el archivo MP3 como flujo de audio interno
        codigo = _mci(f'open "{ruta_texto}" type mpegvideo alias {alias}')
        if codigo != 0:
            raise RuntimeError(f"No se pudo abrir el audio MP3 (código MCI: {codigo})")

        # 2. Reproducimos y esperamos ('wait') hasta que el profesor termine de hablar
        codigo = _mci(f"play {alias} wait")
        if codigo != 0:
            raise RuntimeError(f"Error al reproducir el audio MP3 (código MCI: {codigo})")
    finally:
        # 3. Siempre cerramos el alias para liberar el archivo en Windows
        _mci(f"close {alias}")


def hablar_respaldo_windows(texto: str) -> None:
    """
    Plan B sin internet: usa el sintetizador de voz integrado en Windows
    (Microsoft Sabina Desktop en español).
    """
    # Escapamos comillas simples para pasar el texto de forma segura a PowerShell
    texto_seguro = texto.replace("'", "''")
    script_ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "try { $s.SelectVoice('Microsoft Sabina Desktop') } catch {}; "
        f"$s.Speak('{texto_seguro}')"
    )
    subprocess.run(
        ["powershell", "-NoProfile", "-Command", script_ps],
        check=False,
    )


async def generar_audio_natural(
    texto: str, ruta_salida: Path, voz: str, velocidad: str
) -> None:
    """Genera un archivo MP3 con voz natural usando la librería edge-tts."""
    import edge_tts

    comunicador = edge_tts.Communicate(text=texto, voice=voz, rate=velocidad)
    await comunicador.save(str(ruta_salida))


def hablar(
    texto: str,
    voz: str = VOZ_POR_DEFECTO,
    velocidad: str = VELOCIDAD_POR_DEFECTO,
) -> None:
    """
    Función principal: convierte el texto en voz y lo reproduce en los parlantes.
    Si falla la conexión a internet, activa automáticamente el respaldo de Windows.
    """
    texto_limpio = texto.strip()
    if not texto_limpio:
        print("No se recibió texto para hablar.")
        return

    # Guardamos el audio en la carpeta temporal del sistema para no ensuciar el repositorio
    ruta_temporal = Path(tempfile.gettempdir()) / f"profesor_{uuid.uuid4().hex}.mp3"

    try:
        # Ejecutamos la generación asíncrona del audio natural
        asyncio.run(generar_audio_natural(texto_limpio, ruta_temporal, voz, velocidad))
        # Reproducimos el MP3 generado
        reproducir_mp3_windows(ruta_temporal)
    except Exception as error:
        # Si no hay internet o falla edge-tts, usamos la voz local de Windows
        print(f"[Aviso] Usando voz local de Windows porque falló la voz online: {error}")
        hablar_respaldo_windows(texto_limpio)
    finally:
        # Borramos el archivo temporal cuando termina de reproducirse
        if ruta_temporal.exists():
            try:
                ruta_temporal.unlink()
            except OSError:
                pass


def main() -> None:
    """Lee los argumentos desde la terminal y llama a la función hablar()."""
    parser = argparse.ArgumentParser(
        description="Hace que tu profesor Senior te hable en voz alta en español."
    )
    parser.add_argument(
        "texto",
        nargs="*",
        help="Texto que quieres que el profesor diga en voz alta.",
    )
    parser.add_argument(
        "--archivo",
        type=str,
        help="Ruta a un archivo .txt para leerlo completo en voz alta.",
    )
    parser.add_argument(
        "--stdin",
        action="store_true",
        help="Leer el texto desde la entrada estándar (útil para textos largos).",
    )
    parser.add_argument(
        "--voz",
        type=str,
        default=VOZ_POR_DEFECTO,
        help=f"Nombre de la voz neuronal (por defecto: {VOZ_POR_DEFECTO}).",
    )
    parser.add_argument(
        "--velocidad",
        type=str,
        default=VELOCIDAD_POR_DEFECTO,
        help="Velocidad al hablar, por ejemplo '+5%' o '-10%'.",
    )

    args = parser.parse_args()

    # Elegimos de dónde viene el texto según la opción usada
    if args.archivo:
        contenido = Path(args.archivo).read_text(encoding="utf-8")
    elif args.stdin:
        contenido = sys.stdin.read()
    else:
        contenido = " ".join(args.texto)

    hablar(contenido, voz=args.voz, velocidad=args.velocidad)


if __name__ == "__main__":
    main()
