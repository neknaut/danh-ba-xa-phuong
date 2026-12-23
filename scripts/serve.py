"""Build a local preview using only the Python standard library."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from tempfile import TemporaryDirectory

from common import ROOT


def main():
    with TemporaryDirectory() as tmp:
        shutil.copytree(ROOT / "site", tmp, dirs_exist_ok=True)
        subprocess.run([sys.executable, "scripts/build.py"], cwd=ROOT, check=True)
        shutil.copy(ROOT / "dist/site-data.json", tmp)
        if (ROOT / "exports/downloads.json").exists():
            package = Path(tmp) / "downloads"
            package.mkdir()
            for file in [ROOT / "exports/downloads.json", *(ROOT / "exports").glob("vietadmindata-*.zip")]:
                shutil.copy(file, package)
        url = "http://127.0.0.1:8080"
        subprocess.run([sys.executable, "scripts/build_api.py", tmp + "/api"], cwd=ROOT,
                       env={**os.environ, "API_BASE_URL": url + "/api/v1"}, check=True)
        with ThreadingHTTPServer(("127.0.0.1", 8080), partial(SimpleHTTPRequestHandler, directory=tmp)) as server:
            print(url, flush=True)
            server.serve_forever()


if __name__ == "__main__":
    main()
