#!/usr/bin/env python3
import ast
import hashlib
import json
from pathlib import Path
import re
import tomllib

sdk = Path(__file__).resolve().parents[1]
manifest = json.loads((sdk/'api/public-contract.json').read_text())
assert manifest == json.loads((sdk/'src/orbitspace/public-contract.json').read_text())
assert len(manifest['operations']) == len({o['operationId'] for o in manifest['operations']})
canonical = (sdk/'api/openapi.yaml').read_text()
expected = {o['operationId']:(o['method'],o['path']) for o in manifest['operations']}
assert set(re.findall(r'operationId: (\S+)', canonical)) == set(expected)
actual = {}
for path in (sdk/'src/orbitspace/generated/api').rglob('*.py'):
    if path.name == '__init__.py': continue
    tree = ast.parse(path.read_text(), feature_version=(3,11))
    functions = {node.name:node for node in tree.body if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef))}
    assert {'sync_detailed','asyncio_detailed','sync','asyncio','_get_kwargs'} <= functions.keys(), path
    kwargs = functions['_get_kwargs']
    method, url = None, None
    for node in ast.walk(kwargs):
        if isinstance(node,ast.Dict):
            for key,value in zip(node.keys,node.values):
                if isinstance(key,ast.Constant) and key.value=='method': method=ast.literal_eval(value).upper()
                if isinstance(key,ast.Constant) and key.value=='url':
                    url = ast.literal_eval(value.func.value) if isinstance(value,ast.Call) and isinstance(value.func,ast.Attribute) else ast.literal_eval(value)
    name = re.sub(r'(?<!^)(?=[A-Z][a-z])','_',path.parent.name).lower()
    matches = [o for o in manifest['operations'] if (o['method'],o['path'])==(method,url)]
    assert len(matches)==1, (path,method,url)
    actual[matches[0]['operationId']] = (method,url)
assert actual == expected, 'Generated operation admission drift'
# High-level helper identities are checked against canonical operations too.
for file in ['resources.py','artifacts.py']:
    tree=ast.parse((sdk/'src/orbitspace'/file).read_text())
    for cls in [node for node in tree.body if isinstance(node,ast.ClassDef)]:
        service=None
        for stmt in cls.body:
            if isinstance(stmt,ast.Assign) and isinstance(stmt.value,ast.Tuple) and isinstance(stmt.value.elts[0],ast.Constant):
                service=stmt.value.elts[0].value
        for node in ast.walk(cls):
            if not isinstance(node,ast.Call) or not node.args or not isinstance(node.args[0],ast.Constant) or not isinstance(node.args[0].value,str):
                continue
            if isinstance(node.func,ast.Attribute) and node.func.attr in {'_call','call'}:
                op=(service+'_'+node.args[0].value) if node.func.attr=='_call' and service else node.args[0].value
                assert op in expected, (file,cls.name,op)
for path in (sdk/'src').rglob('*.py'):
    ast.parse(path.read_text(), feature_version=(3,11))
pyproject=tomllib.loads((sdk/'pyproject.toml').read_text())
assert pyproject['project']['name']=='orbitspace-sdk'
assert pyproject['project']['requires-python']=='>=3.11'
assert pyproject['project']['version'] in (sdk/'src/orbitspace/__init__.py').read_text()
print(f'Qualified {len(actual)} typed sync/async public operations and Python 3.11 syntax')
