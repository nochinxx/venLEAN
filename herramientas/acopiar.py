#!/usr/bin/env python3
"""
acopiar.py — descarga fuentes con tope de disco, caché y reanudación.

Etapa 1 del método (`Planes/METODO.md`). Baja documentos, los identifica por
SHA-256 y escribe un manifiesto. **No interpreta nada**: eso es de otra etapa.

## Por qué tiene frenos

Esta máquina tiene ~20 GB libres (90 % de disco ocupado) y ya se quedó sin
memoria una vez durante este proyecto. Así que:

- **tope por archivo** y **tope total**, ambos declarados y comprobados
- **comprobación de disco antes de cada descarga**, con suelo de seguridad
- **caché por URL**: lo ya bajado no se vuelve a bajar
- **reanudable**: se puede matar el proceso y relanzarlo
- **nunca audio ni vídeo** — para un vídeo se busca su transcripción, que pesa
  unas diez mil veces menos

El manifiesto registra URL, hash, tamaño y fecha. Sin eso una cita no es
comprobable: hay que poder decir *de qué copia exacta* salió.

Uso:
    python3 herramientas/acopiar.py --lista fuentes.tsv --destino Planes/caso/fuentes
    python3 herramientas/acopiar.py --url https://… --tipo prensa --destino …

Formato de `fuentes.tsv`:  tipo <TAB> url <TAB> descripción
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
import unicodedata
from datetime import date
from pathlib import Path

TOPE_ARCHIVO_MB = 40          # ningún documento razonable pasa de aquí
TOPE_TOTAL_MB = 600           # tope del acopio completo
SUELO_DISCO_GB = 10           # por debajo de esto no se descarga nada

UA = "venLEAN/0.1 (investigacion civica; https://github.com/nochinxx/venLEAN)"

# Extensiones que NO se descargan nunca: pesan cientos de MB y existe
# alternativa en texto.
PROHIBIDAS = {".mp4", ".mkv", ".avi", ".mov", ".webm", ".mp3", ".wav",
              ".m4a", ".flac", ".zip", ".tar", ".gz", ".iso", ".dmg"}


def disco_libre_gb(ruta: Path) -> float:
    u = shutil.disk_usage(ruta)
    return u.free / 1024**3


def slug(t: str) -> str:
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-").lower()[:70]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 16), b""):
            h.update(b)
    return h.hexdigest()


def cabecera(url: str) -> tuple[int, str]:
    """(bytes, content-type) sin descargar el cuerpo."""
    r = subprocess.run(
        ["curl", "-sIL", "-A", UA, "--connect-timeout", "20", "--max-time", "60",
         "-o", "/dev/null", "-w", "%{size_download} %{content_type} %{http_code}",
         url],
        capture_output=True, text=True)
    # Algunos servidores no dan longitud en HEAD; se usa -w sobre GET parcial.
    r2 = subprocess.run(
        ["curl", "-sL", "-A", UA, "--connect-timeout", "20", "--max-time", "60",
         "-r", "0-0", "-o", "/dev/null",
         "-w", "%{size_upload} %{content_type} %{http_code} %{size_download}", url],
        capture_output=True, text=True)
    tipo = "?"
    for salida in (r.stdout, r2.stdout):
        partes = salida.split()
        if len(partes) >= 2 and "/" in partes[1]:
            tipo = partes[1].split(";")[0]
            break
    return 0, tipo


def descargar(url: str, destino: Path, tope_mb: int) -> tuple[bool, str]:
    tmp = destino.with_suffix(destino.suffix + ".parcial")
    r = subprocess.run(
        ["curl", "-fsSL", "-A", UA, "--connect-timeout", "25",
         "--max-time", "300", "--max-filesize", str(tope_mb * 1024 * 1024),
         "-o", str(tmp), url],
        capture_output=True, text=True)
    if r.returncode != 0:
        tmp.unlink(missing_ok=True)
        motivo = "excede el tope por archivo" if r.returncode == 63 else \
                 f"curl rc={r.returncode} {r.stderr.strip()[:100]}"
        return False, motivo
    tmp.rename(destino)
    return True, "ok"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lista", type=Path, help="TSV: tipo<TAB>url<TAB>descripción")
    ap.add_argument("--url")
    ap.add_argument("--tipo", default="prensa")
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("--tope-archivo-mb", type=int, default=TOPE_ARCHIVO_MB)
    ap.add_argument("--tope-total-mb", type=int, default=TOPE_TOTAL_MB)
    ap.add_argument("--pausa", type=float, default=1.5)
    args = ap.parse_args()

    args.destino.mkdir(parents=True, exist_ok=True)
    mf_path = args.destino / "manifiesto.json"
    manifiesto = json.loads(mf_path.read_text(encoding="utf-8")) \
        if mf_path.exists() else {"fuentes": []}
    ya = {f["url"]: f for f in manifiesto["fuentes"] if f.get("estado") == "OK"}

    objetivos: list[tuple[str, str, str]] = []
    if args.lista:
        for ln in args.lista.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if not ln or ln.startswith("#"):
                continue
            p = ln.split("\t")
            objetivos.append((p[0], p[1], p[2] if len(p) > 2 else ""))
    elif args.url:
        objetivos.append((args.tipo, args.url, ""))
    else:
        ap.error("hace falta --lista o --url")

    usado_mb = sum(f.get("bytes", 0) for f in manifiesto["fuentes"]) / 1024**2
    nuevas = 0

    for tipo, url, desc in objetivos:
        if url in ya:
            print(f"  cache   {url[:70]}")
            continue

        libre = disco_libre_gb(args.destino)
        if libre < SUELO_DISCO_GB:
            print(f"\nPARADA: quedan {libre:.1f} GB de disco, suelo {SUELO_DISCO_GB} GB.",
                  file=sys.stderr)
            print("No se descarga nada más. El acopio es reanudable: "
                  "libera espacio y vuelve a lanzarlo.", file=sys.stderr)
            break

        if usado_mb > args.tope_total_mb:
            print(f"\nPARADA: el acopio lleva {usado_mb:.0f} MB, tope "
                  f"{args.tope_total_mb} MB.", file=sys.stderr)
            break

        ext = Path(url.split("?")[0]).suffix.lower()
        if ext in PROHIBIDAS:
            print(f"  RECHAZO {url[:60]} — extensión «{ext}» no se descarga; "
                  f"para vídeo usa su transcripción")
            manifiesto["fuentes"].append(
                {"url": url, "tipo": tipo, "estado": "RECHAZADO",
                 "motivo": f"extensión {ext} prohibida por política de recursos"})
            continue

        nombre = f"{slug(desc or url)}-{hashlib.sha1(url.encode()).hexdigest()[:8]}"
        destino = args.destino / (nombre + (ext if ext in {".pdf", ".html", ".txt"} else ".bin"))

        ok, motivo = descargar(url, destino, args.tope_archivo_mb)
        if not ok:
            # DESCONOCIDO no es lo mismo que VACÍO.
            #
            # Un 429, un 000 o un timeout son una CAÍDA, no una ausencia. Si se
            # registran como "no existe", el método fabrica un hallazgo
            # negativo: concluye que no hay material sobre alguien cuando lo
            # que hubo fue un servidor caído. En un perfil de persona eso es
            # sesgo por omisión producido por la propia herramienta.
            caida = any(x in motivo for x in ("rc=28", "rc=7", "rc=6", "rc=35",
                                              "timeout", "429", "503"))
            estado = "INACCESIBLE" if caida else "FALLO"
            print(f"  {estado:<7} {url[:58]} — {motivo}")
            manifiesto["fuentes"].append(
                {"url": url, "tipo": tipo, "estado": estado, "motivo": motivo,
                 "nota": ("no se pudo acceder; NO significa que la fuente no "
                          "exista") if caida else None})
            continue

        n = destino.stat().st_size
        usado_mb += n / 1024**2
        nuevas += 1
        manifiesto["fuentes"].append({
            "url": url, "tipo": tipo, "descripcion": desc,
            "archivo": destino.name, "bytes": n, "sha256": sha256(destino),
            "recuperado": date.today().isoformat(), "estado": "OK",
        })
        print(f"  OK      {n/1024:>8.0f} KB  {destino.name}")
        mf_path.write_text(json.dumps(manifiesto, ensure_ascii=False, indent=1),
                           encoding="utf-8")
        time.sleep(args.pausa)

    mf_path.write_text(json.dumps(manifiesto, ensure_ascii=False, indent=1),
                       encoding="utf-8")
    ok_n = sum(1 for f in manifiesto["fuentes"] if f["estado"] == "OK")
    print(f"\n{nuevas} nuevas, {ok_n} en total, {usado_mb:.1f} MB")
    print(f"Disco libre: {disco_libre_gb(args.destino):.1f} GB")
    print(f"Manifiesto -> {mf_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
