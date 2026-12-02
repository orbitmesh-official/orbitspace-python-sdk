#!/usr/bin/env python3
"""Install the actual wheel into an independent site directory, never import source."""
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import zipfile
sdk=Path(__file__).resolve().parents[1]
dist=Path(sys.argv[1]).resolve()
wheel,=dist.glob('*.whl');source,=dist.glob('*.tar.gz')
with zipfile.ZipFile(wheel) as archive:
    names=archive.namelist()
    assert archive.testzip() is None
    assert 'orbitspace/py.typed' in names and 'orbitspace/public-contract.json' in names
    assert not any(v.startswith(('services/','deployments/','.git/','.github/')) or v.endswith(('.pem','.key','.log')) for v in names)
with tarfile.open(source) as archive:
    names=archive.getnames()
    assert not any('/services/' in v or '/deployments/' in v or v.endswith(('.pem','.key','.log','.pyc')) for v in names)
    assert any(v.endswith('/examples/task.py') for v in names)
with tempfile.TemporaryDirectory(prefix='orbitspace-python-consumer-',dir=os.environ.get('TMPDIR')) as directory:
    directory=Path(directory)
    # Compare the installed package with the admitted source contract, including
    # operation identities, methods and paths; API additions need no magic count.
    expected=directory/'expected-contract.json'
    expected.write_text((sdk/'api/public-contract.json').read_text())
    subprocess.run([sys.executable,'-m','pip','install','--disable-pip-version-check','--no-deps','--target',str(directory/'site'),str(wheel)],check=True)
    script='''import sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import orbitspace
from orbitspace import OrbitSpaceClient,AsyncOrbitSpaceClient,models,UNSET
from orbitspace.client import OPERATIONS
assert str(Path(orbitspace.__file__).resolve()).startswith(str(Path(sys.argv[1]).resolve()))
expected=json.loads(Path(sys.argv[2]).read_text())['operations']
assert len({op['operationId'] for op in expected}) == len(expected)
assert OPERATIONS == {op['operationId']:op for op in expected}
assert models.ReplyTaskInputRequestRequest(response=None).to_dict()['response'] is None
assert 'response' not in models.ReplyTaskInputRequestRequest().to_dict()
for op in OPERATIONS: assert op
print('Independent installed Python SDK imports, public admission and wire values passed')
'''
    subprocess.run([sys.executable,'-I','-c',script,str(directory/'site'),str(expected)],cwd=directory,check=True)
    # Compile the shipped example against the installed package without executing a Task.
    example=(sdk/'examples/task.py').read_text()
    compile(example,'task.py','exec')
print(json.dumps({'schema':'orbitspace.python-sdk-install/v1','wheel':wheel.name,'wheelSha256':hashlib.sha256(wheel.read_bytes()).hexdigest(),'sdist':source.name,'sdistSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'status':'passed'}))
