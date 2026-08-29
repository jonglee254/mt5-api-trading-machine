import subprocess
import sys
import os
import time
import signal
import webbrowser
from pathlib import Path
from backend.config import settings

ROOT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT_DIR / "frontend"

def find_npm():
    """Locate npm executable across PATH and common install directories."""
    # Check if npm is directly in PATH
    for path_dir in os.environ.get("PATH", "").split(os.path.pathsep):
        npm_cmd = Path(path_dir) / ("npm.cmd" if sys.platform == "win32" else "npm")
        if npm_cmd.exists():
            return str(npm_cmd)
    
    # Common Windows paths
    common_paths = [
        Path(r"C:\Program Files\nodejs\npm.cmd"),
        Path(r"C:\Program Files (x86)\nodejs\npm.cmd"),
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "nodejs" / "npm.cmd",
        Path(os.environ.get("APPDATA", "")) / "npm" / "npm.cmd",
    ]
    for p in common_paths:
        if p.exists():
            return str(p)
    return "npm"

if __name__ == "__main__":
    print("=" * 65)
    print("  🚀 FX-SCALPER-APP — MT5 Multi-Asset Quant Engine")
    print(f"  Backend API:  http://localhost:{settings.PORT}")
    print(f"  API Docs:     http://localhost:{settings.PORT}/docs")
    print(f"  Dashboard UI: http://localhost:3000")
    print(f"  Mode:         {'LIVE' if settings.AUTO_TRADING else ('PAPER' if settings.PAPER_TRADING else 'MANUAL')}")
    print("=" * 65)

    npm_exe = find_npm()
    frontend_process = None

    try:
        # 1. Launch Vite Frontend Dev Server in background
        print("[1/2] Starting Frontend Dashboard...")
        frontend_process = subprocess.Popen(
            [npm_exe, "run", "dev"],
            cwd=str(FRONTEND_DIR),
            shell=(sys.platform == "win32")
        )

        # 2. Wait 1 second and launch browser
        time.sleep(1.5)
        print("[2/2] Opening Dashboard in your browser: http://localhost:3000")
        try:
            webbrowser.open("http://localhost:3000")
        except Exception:
            pass

        # 3. Run FastAPI Backend Server on main thread
        import uvicorn
        uvicorn.run(
            "backend.app:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=False
        )

    except KeyboardInterrupt:
        print("\n🛑 Shutting down FX-SCALPER-APP platform...")
    finally:
        if frontend_process and frontend_process.poll() is None:
            print("Stopping Frontend...")
            frontend_process.terminate()
            try:
                frontend_process.wait(timeout=3)
            except Exception:
                frontend_process.kill()
        print("Platform stopped cleanly.")

