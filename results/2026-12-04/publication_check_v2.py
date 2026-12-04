"""Static overlay checks; no network or mutable frozen source."""
import pathlib,re,sys,hashlib
root=pathlib.Path(sys.argv[1]); overlay=pathlib.Path(sys.argv[2]); errors=[]; n=0; docs=0
for p in sorted(overlay.rglob('*')):
    if not p.is_file(): continue
    rel=p.relative_to(overlay); n+=1
    if p.suffix not in ('.md','.py','.cjs','.json','.csv','.svg'): continue
    s=p.read_text(encoding='utf-8')
    if ('prompt-that-made-'+'my-life-easy') in s or ('projects/sweabs-free-eval/'+'management') in s:
        errors.append(f'private reference: {rel}')
    if p.suffix != '.md': continue
    docs+=1
    for dest in re.findall(r'\]\(([^\s)]+)\)',s):
        if dest.startswith(('https://','http://','#','mailto:')): continue
        dest=dest.split('#',1)[0]
        if not dest: continue
        path=(pathlib.Path(rel).parent/dest)
        import posixpath
        norm=posixpath.normpath(str(path))
        if norm.startswith('../') or not ((overlay/norm).exists() or (root/norm).exists()):
            errors.append(f'{rel}: {dest}')
assert not errors, errors
print(f'{n} overlay files, {docs} Markdown documents, relative links and private repository/path scan passed')
