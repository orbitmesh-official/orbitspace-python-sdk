#!/usr/bin/env python3
"""Compare actual PyPI package bytes with the qualified local wheel and sdist."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError


def verify(dist,version):
    if not re.fullmatch(r'0\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)',version): raise ValueError('Expected stable SDK version')
    with urlopen(Request('https://pypi.org/pypi/orbitspace-sdk/'+version+'/json',headers={'User-Agent':'OrbitSpace-SDK-verification'}),timeout=30) as response:
        raw=response.read(1<<20)
    meta=json.loads(raw)
    assert meta['info']['name']=='orbitspace-sdk' and meta['info']['version']==version
    assert meta['info']['project_urls']['Repository']=='https://github.com/orbitmesh-official/orbitspace-python-sdk'
    published={entry['filename']:entry for entry in meta['urls']}
    local={p.name:p for p in dist.iterdir() if p.suffix=='.whl' or p.name.endswith('.tar.gz')}
    assert len(local)==2 and set(local)==set(published)
    result={}
    for name,path in local.items():
        entry=published[name]
        assert entry['url'].startswith('https://files.pythonhosted.org/') and not entry['yanked']
        with urlopen(entry['url'],timeout=30) as response: actual=response.read(path.stat().st_size+1)
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        assert hashlib.sha256(actual).hexdigest()==entry['digests']['sha256']==digest
        result[name]=digest
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--dist',type=Path,required=True);parser.add_argument('--version',required=True)
    args=parser.parse_args()
    for attempt in range(30):
        try:
            result=verify(args.dist,args.version);print(json.dumps({'schema':'orbitspace.python-sdk-pypi-receipt/v1','version':args.version,'files':result,'status':'verified'}));break
        except HTTPError as error:
            if error.code not in {404,429,500,502,503,504} or attempt==29: raise
        except (URLError,TimeoutError):
            if attempt==29: raise
        time.sleep(10)
