#!/usr/bin/env python3
"""Generate typed sync facades from the authoritative async resource signatures."""
import ast
from pathlib import Path
import sys
sdk = Path(__file__).resolve().parents[1]
parts = ['# Generated from resources.py and artifacts.py; do not edit.\nfrom __future__ import annotations\nfrom typing import Any, Generic, TypeVar\nfrom collections.abc import Iterator\nfrom pathlib import Path\nfrom . import models\nfrom .resources import Observation\nfrom .sse import Event, StreamOptions\nfrom .artifacts import Destination, DownloadResult\nT = TypeVar("T")\n\nclass _Service:\n    def __init__(self, runner, service):\n        self._runner, self._service = runner, service\n']
for filename in ['resources.py','artifacts.py']:
    tree = ast.parse((sdk/'src/orbitspace'/filename).read_text())
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef) or cls.name not in {'Execution','Tasks','Invocations','Goals','Approvals','Artifacts'}:
            continue
        name = cls.name
        base = 'Generic[T], _Service' if name == 'Execution' else ('Execution[models.' + {'Tasks':'Task','Invocations':'Invocation','Goals':'Goal'}[name] + ']' if name in {'Tasks','Invocations','Goals'} else '_Service')
        parts.append(f'\nclass {name}({base}):\n')
        count = 0
        for method in cls.body:
            if not isinstance(method, ast.AsyncFunctionDef) or method.name.startswith('_'):
                continue
            args = ast.unparse(method.args)
            returns = ast.unparse(method.returns).replace('AsyncIterator[', 'Iterator[') if method.returns else 'Any'
            callargs = [v.arg for v in method.args.args[1:]] + [f'{v.arg}={v.arg}' for v in method.args.kwonlyargs]
            call = 'self._service.' + method.name + '(' + ', '.join(callargs) + ')'
            drive = 'iterate' if returns.startswith('Iterator[') else 'run'
            parts.append(f'    def {method.name}({args}) -> {returns}:\n        return self._runner.{drive}({call})\n')
            count += 1
        if not count:
            parts.append('    pass\n')
output = ''.join(parts)
p = sdk/'src/orbitspace/sync_resources.py'
if '--check' in sys.argv:
    assert p.read_text() == output, 'Sync facades drifted from async signatures'
else:
    p.write_text(output)
