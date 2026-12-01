from __future__ import annotations
import importlib.util
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOK = ROOT / "QHAPAQ_TRAVEL_INTEGRADO.ipynb"
REQUIREMENTS = ROOT / "requirements.txt"

def ensure_dependencies() -> None:
    missing = [name for name in ("voila", "ipywidgets", "ipykernel")
               if importlib.util.find_spec(name) is None]
    if missing:
        print("Instalando dependencias necesarias...", flush=True)
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(REQUIREMENTS)])
    subprocess.check_call([sys.executable, "-m", "ipykernel", "install", "--user",
                           "--name", "python3", "--display-name", "Python 3"])

def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]

def main() -> int:
    if not NOTEBOOK.is_file():
        print("No se encuentra QHAPAQ_TRAVEL_INTEGRADO.ipynb en esta carpeta.")
        return 1
    ensure_dependencies()
    port = free_port()
    url = f"http://127.0.0.1:{port}/"
    print("\nIniciando Qhapaq Travel...", flush=True)
    print(f"Abriendo: {url}", flush=True)
    process = subprocess.Popen([sys.executable, "-m", "voila", str(NOTEBOOK),
                                f"--port={port}", "--no-browser"], cwd=ROOT)
    try:
        for _ in range(40):
            if process.poll() is not None:
                print("Voilà terminó antes de iniciar. Revisa los mensajes anteriores.")
                return int(process.returncode or 1)
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.25):
                    break
            except OSError:
                time.sleep(0.5)
        webbrowser.open(url)
        print("\nLa aplicación está activa. No cierres esta ventana para seguir usándola.\n", flush=True)
        return process.wait()
    except KeyboardInterrupt:
        print("\nCerrando Qhapaq Travel...", flush=True)
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
        return 0

if __name__ == "__main__":
    raise SystemExit(main())
