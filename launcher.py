import subprocess
import webbrowser
import time
import sys
import os
import socket
import threading

def is_running(port=8501):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            return s.connect_ex(('localhost', port)) == 0
    except:
        return False

def main():
    if is_running():
        webbrowser.open("http://localhost:8501")
        return

    base_dir = os.path.dirname(os.path.abspath(sys.executable))
    app_path = os.path.join(base_dir, "app.py")

    proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", app_path,
         "--server.headless", "true",
         "--server.port", "8501"],
    )

    for _ in range(30):
        time.sleep(1)
        if is_running():
            break

    webbrowser.open("http://localhost:8501")
    proc.wait()

if __name__ == "__main__":
    main()