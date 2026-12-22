"""Restore exact original historical ZIPs from lossless compressed-member deduplication.
No network or extraction of archived code. Original SHA256 and CRC verified on restore.
"""
import argparse,base64,hashlib,json,os,tempfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def load_recipes():
    return json.loads((ROOT/'recipes.json').read_text())['archives']

def archive_chunks(recipe):
    for record in recipe['records']:
        yield base64.b64decode(record['prefix_b64'],validate=True)
        h=record['blob_sha256']
        if len(h)!=64 or any(c not in '0123456789abcdef' for c in h):raise ValueError('invalid blob id')
        with (ROOT/'blobs'/f'{h}.bin').open('rb') as f:
            while True:
                b=f.read(1024*1024)
                if not b:break
                yield b
    yield base64.b64decode(recipe['tail_b64'],validate=True)

def verify_recipe(recipe, sink=None):
    h=hashlib.sha256(); n=0
    for b in archive_chunks(recipe):
        h.update(b);n+=len(b)
        if sink is not None:sink.write(b)
    if h.hexdigest()!=recipe['sha256'] or n!=recipe['bytes']:
        raise ValueError(f"Original archive mismatch: {recipe['archive']}")
    return h.hexdigest()

def hashfile(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def restore(recipe,dest):
    name=recipe['archive']
    if Path(name).name!=name or not name.endswith('.zip'):raise ValueError('invalid archive name')
    dest.mkdir(parents=True,exist_ok=True);p=dest/name
    if p.exists():
        if p.is_file() and p.stat().st_size==recipe['bytes'] and hashfile(p)==recipe['sha256']:
            print(f'Already verified: {p}');return
        raise FileExistsError(f'Will not overwrite mismatching file: {p}')
    fd,tmp=tempfile.mkstemp(prefix='restore_',suffix='.zip',dir=dest)
    try:
        with os.fdopen(fd,'wb') as f:verify_recipe(recipe,f)
        with zipfile.ZipFile(tmp) as z:
            bad=z.testzip()
            if bad is not None:raise ValueError(f'CRC error: {bad}')
        if p.exists():raise FileExistsError(p)
        os.replace(tmp,p);print(f'Restored and verified: {p}')
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def main():
    parser=argparse.ArgumentParser(description=__doc__);group=parser.add_mutually_exclusive_group();group.add_argument('--list',action='store_true');group.add_argument('--all',action='store_true');group.add_argument('--archive',action='append',help='Exact archive filename; repeat to select multiple')
    parser.add_argument('--destination',default=str(ROOT/'restored'));a=parser.parse_args();recipes=load_recipes();by_name={r['archive']:r for r in recipes}
    if not a.all and not a.archive:
        for r in recipes:print(r['archive'],r['bytes'],r['sha256'])
        return
    selected=recipes if a.all else [by_name[n] for n in a.archive]
    for r in selected:restore(r,Path(a.destination))
if __name__=='__main__':main()
