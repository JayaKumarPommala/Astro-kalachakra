"""Build the static site from source with a pinned browser Python runtime."""
import hashlib
import io
import shutil
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'build'
URL = 'https://registry.npmjs.org/pyodide/-/pyodide-0.27.7.tgz'
SHA256 = '89d5d952675eb08e11286e52c7238f1248ce71726e896db9703e73bef23dc343'
RUNTIME = ('pyodide.asm.js', 'pyodide.asm.wasm', 'pyodide-lock.json',
           'pyodide.js', 'python_stdlib.zip')


def build(archive=None):
    if archive:
        data = Path(archive).read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError('Unexpected Pyodide archive checksum')
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / 'web', OUT, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    (OUT / 'py').mkdir()
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as bundle:
        for name in RUNTIME:
            (OUT / 'py' / name).write_bytes(bundle.extractfile('package/' + name).read())
    with zipfile.ZipFile(OUT / 'engine.zip', 'w') as engine:
        for package in ('chart', 'kalachakra'):
            for path in sorted((ROOT / 'src' / package).glob('*.py')):
                name = path.name if package == 'chart' else 'kalachakra/' + path.name
                engine.writestr(zipfile.ZipInfo(name), path.read_bytes(), zipfile.ZIP_DEFLATED)


if __name__ == '__main__':
    build(*sys.argv[1:])
