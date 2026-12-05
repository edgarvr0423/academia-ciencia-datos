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
from concurrent.futures import ThreadPoolExecutor
import re
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

# Voz por defecto: Alonso (español neuronal súper rápido, arranca en < 1 segundo).
# Otras opciones rápidas: "es-MX-JorgeNeural", "es-DO-EmilioNeural", "es-MX-DaliaNeural"
# Nota: las voces "Multilingual" (como Andrew) tardan ~10x más en generar audio.
VOZ_POR_DEFECTO = "es-US-AlonsoNeural"
VELOCIDAD_POR_DEFECTO = "+15%"


def dividir_en_frases(texto: str) -> list[str]:
    """
    Divide un texto largo en frases cortas para empezar a reproducir
    la primera frase en menos de 1 segundo mientras se generan las siguientes.
    """
    partes = re.split(r"(?<=[.!?])\s+", texto.strip())
    frases = [p.strip() for p in partes if p.strip()]
    return frases if frases else [texto.strip()]


def iniciar_reproductor_windows() -> subprocess.Popen:
    """
    Inicia un único proceso de PowerShell con Windows MediaPlayer que escucha
    rutas de archivos MP3 por stdin y los reproduce uno tras otro sin demoras.
    """
    script_ps = (
        "Add-Type -AssemblyName PresentationCore; "
        "$p = New-Object System.Windows.Media.MediaPlayer; "
        "$p.Volume = 1.0; "
        "while (($ruta = [Console]::In.ReadLine()) -ne $null) { "
        "  if ([string]::IsNullOrWhiteSpace($ruta)) { continue }; "
        "  $p.Open([Uri]$ruta); "
        "  $t = 0; "
        "  while (-not $p.NaturalDuration.HasTimeSpan -and $t -lt 60) { "
        "    Start-Sleep -Milliseconds 40; $t++ }; "
        "  $p.Play(); "
        "  if ($p.NaturalDuration.HasTimeSpan) { "
        "    Start-Sleep -Milliseconds ([int]$p.NaturalDuration.TimeSpan.TotalMilliseconds + 150) "
        "  } else { Start-Sleep -Seconds 4 }; "
        "  $p.Close(); "
        "  [Console]::Out.WriteLine('OK'); "
        "  [Console]::Out.Flush() "
        "}"
    )
    return subprocess.Popen(
        ["powershell", "-NoProfile", "-STA", "-Command", script_ps],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )


def generar_archivo_sincrono(
    texto: str, ruta_salida: Path, voz: str, velocidad: str
) -> Path:
    """Genera un MP3 de forma síncrona (pensado para ejecutarse en hilos en paralelo)."""
    asyncio.run(generar_audio_natural(texto, ruta_salida, voz, velocidad))
    return ruta_salida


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
    Función principal: divide el texto en frases, genera los audios en paralelo
    y empieza a hablar en ~1 segundo mientras prepara las siguientes frases.
    Si falla internet, activa automáticamente el respaldo local de Windows.
    """
    texto_limpio = texto.strip()
    if not texto_limpio:
        print("No se recibió texto para hablar.")
        return

    frases = dividir_en_frases(texto_limpio)
    rutas_temporales: list[Path] = []
    reproductor: subprocess.Popen | None = None

    try:
        reproductor = iniciar_reproductor_windows()
        assert reproductor.stdin is not None and reproductor.stdout is not None

        with ThreadPoolExecutor(max_workers=3) as pool:
            futuros = []
            for frase in frases:
                ruta = Path(tempfile.gettempdir()) / f"profesor_{uuid.uuid4().hex}.mp3"
                rutas_temporales.append(ruta)
                futuros.append(
                    pool.submit(generar_archivo_sincrono, frase, ruta, voz, velocidad)
                )

            for futuro in futuros:
                ruta_lista = futuro.result()
                reproductor.stdin.write(str(ruta_lista.resolve()) + "\n")
                reproductor.stdin.flush()
                respuesta = reproductor.stdout.readline().strip()
                if respuesta != "OK":
                    raise RuntimeError("El reproductor de audio se cerró inesperadamente.")

        reproductor.stdin.close()
        reproductor.wait(timeout=5)
    except Exception as error:
        print(f"[Aviso] Usando voz local de Windows porque falló la voz online: {error}")
        hablar_respaldo_windows(texto_limpio)
    finally:
        if reproductor is not None and reproductor.poll() is None:
            reproductor.kill()
        for ruta in rutas_temporales:
            if ruta.exists():
                try:
                    ruta.unlink()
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
