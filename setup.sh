#!/bin/sh
set -eu
cd "$(dirname "$0")"
runtime=.runtime/groovy-5.0.3
if [ -x "$runtime/bin/groovy" ]; then
    echo "Groovy jest gotowy: $runtime"
    exit 0
fi
mkdir -p .runtime
curl -fL https://repo.maven.apache.org/maven2/org/apache/groovy/groovy-binary/5.0.3/groovy-binary-5.0.3.zip -o .runtime/groovy.zip
python3 - <<'PY'
import hashlib,zipfile
from pathlib import Path
p=Path('.runtime/groovy.zip')
expected='0272d59e742ee9ab74a65a318d13a2a48bc95b7352e5e2848867a841327fc72f0f8ee6c911b7968a6d635e8f7a3321e72de271931a71bfa1fbb7e564d00b4479'
if hashlib.sha512(p.read_bytes()).hexdigest()!=expected:
    raise SystemExit('Błędna suma kontrolna Groovy. Przerwano instalację.')
with zipfile.ZipFile(p) as z:
    z.extractall('.runtime')
for f in Path('.runtime/groovy-5.0.3/bin').iterdir():
    if f.is_file(): f.chmod(f.stat().st_mode | 0o111)
PY
echo 'Groovy 5.0.3 został pobrany i sprawdzony.'
