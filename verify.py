"""Verify three published files offline. Add --replay with the pinned dependencies installed."""
import argparse
from hashlib import sha256
from pathlib import Path
from subprocess import run
import sys
import tempfile
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
STEM = 'PCC-01-v0.1.0'
NOTE = 'PCC-01-Research-Note-v0.1.0.pdf'
RETURN = 'PCC-01-Reading-Copy-v0.1.0.pdf'


def verify(directory, replay=False):
    lines = (BASE / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    expected = {name: digest for digest, name in (s.split('  ', 1) for s in lines)}
    if len(lines) != 3 or set(expected) != {NOTE, RETURN, STEM+'.zip'}:
        raise ValueError('Unexpected manifest')
    for name, digest in expected.items():
        data=(directory/name).read_bytes()
        if sha256(data).hexdigest()!=digest:
            raise ValueError('Changed file '+name)
        print('PASS', name, len(data), flush=True)
    note, reading = [(directory/name).read_bytes() for name in (NOTE, RETURN)]
    if not reading.startswith(note) or len(reading)-len(note)!=24987:
        raise ValueError('Unexpected note prefix or length')
    with ZipFile(directory/(STEM+'.zip')) as package, tempfile.TemporaryDirectory() as work:
        if package.testzip() or len(package.namelist())!=42 or package.read(STEM+'/'+NOTE)!=note:
            raise ValueError('Unexpected ZIP structure or enclosed note')
        package.extractall(work)
        root=Path(work)/STEM
        rows=(root/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
        files={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
        if len(rows)!=41 or files!={s.split('  ',1)[1] for s in rows}|{'SHA256SUMS'}:
            raise ValueError('Unexpected enclosed file list')
        for row in rows:
            val,n=row.split('  ',1)
            if sha256((root/n).read_bytes()).hexdigest()!=val:
                raise ValueError('Changed member '+n)
        print('PASS 42 ZIP entries, 41 internal checksums, exact enclosed note, 24,987-byte append',flush=True)
        if replay:
            for task in ['test','replay']:
                run([sys.executable,'-I','-B','run.py',task],check=True,cwd=root)
            import json
            r=json.loads(run([sys.executable,'-I','-B','run.py','compare',str(directory/NOTE),
                              str(directory/RETURN)],capture_output=True,check=True,cwd=root).stdout)
            if not (r['strict_prefix'] and r['new_profile'] and r['store_in_suffix_bytes']==24294
                    and r['other_suffix_bytes']==693 and all(r['same'][k] for k in
                    ('pixels','text','links','geometry','page_count'))):
                raise ValueError('Note comparison changed')
            print('PASS held-out note comparison')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory',type=Path,default=BASE)
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    verify(args.directory.resolve(),args.replay)
