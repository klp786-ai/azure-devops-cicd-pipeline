"""Practice deployment: start the built app on the agent, check /health, stop it.

Nothing is created in Azure, so this costs nothing.
Usage: python deploy.py <environment>
"""
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request


def main():
    env_name = sys.argv[1]
    folder = os.path.dirname(os.path.abspath(__file__))
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]

    env = dict(os.environ, APP_ENV=env_name, PORT=str(port))
    process = subprocess.Popen([sys.executable, os.path.join(folder, "app.py")], env=env)
    try:
        for _ in range(20):
            try:
                url = f"http://127.0.0.1:{port}/health"
                with urllib.request.urlopen(url, timeout=2) as response:
                    result = json.load(response)
                break
            except OSError:
                time.sleep(0.5)
        else:
            sys.exit("FAILED: the app did not answer on /health")
        print("Health check:", result)
        if result["status"] != "ok" or result["environment"] != env_name:
            sys.exit("FAILED: unexpected health result")
        print(f"SUCCESS: version {result['version']} is healthy in {env_name}")
    finally:
        process.terminate()
        process.wait()


if __name__ == "__main__":
    main()
