#!/usr/bin/env python3
"""Export RepairWorkshop Git documentation into uploadable project sources.
Run in the local Git repository after fetching origin/main.
Python 3.9+; no third-party packages needed.
"""
import argparse
import hashlib
import subprocess
import zipfile
from collections import defaultdict
from pathlib import Path

GROUPS = {
    '01-discovery': '01-Discovery',
    '02-design': '02-Graphic-Design',
    '02-requirements': '03-Requirements',
    '03-uml': '04-UML',
    '04-architecture': '05-Architecture',
    '05-ux-ui': '06-UX-UI',
}
TEXT = {'.md', '.svg', '.puml', '.json', '.yaml', '.yml', '.txt', '.rst', '.mmd', '.drawio'}
REPO = 'https://github.com/MOuhhaje/RepairWorkshop'

def git(*args):
    return subprocess.check_output(['git', *args])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ref', default='origin/main', help='Git ref to export (default: origin/main)')
    p.add_argument('--out', default='repairworkshop-project-sources', help='New output directory')
    a = p.parse_args()
    sha = git('rev-parse', '--verify', a.ref+'^{commit}').decode().strip()
    paths = git('ls-tree', '-r', '--name-only', '-z', sha).decode('utf-8').split('\0')
    paths = [x for x in paths if x and (x.startswith('docs/') or x.lower().endswith('.md'))]
    if not any(x.startswith('docs/01-discovery/') for x in paths):
        p.error('Expected RepairWorkshop documentation not found in this Git ref.')
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    buckets = defaultdict(list)
    manifest = [f'# RepairWorkshop documentation source index\n\nRepository: {REPO}\n\nCommit: `{sha}`\n\nFiles: {len(paths)}\n', '| Original path | SHA-256 |', '| --- | --- |']
    archive = out/'original-documentation.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in paths:
            data = git('show', f'{sha}:{path}')
            z.writestr(path, data)
            manifest.append(f'| [{path}]({REPO}/blob/{sha}/{path}) | `{hashlib.sha256(data).hexdigest()}` |')
            suffix = Path(path).suffix.lower()
            parts = path.split('/')
            group = GROUPS.get(parts[1], '07-Conception') if path.startswith('docs/') else '00-Repository'
            if suffix in TEXT:
                try:
                    content = data.decode('utf-8-sig')
                except UnicodeDecodeError:
                    content = None
                if content is not None:
                    if suffix != '.md':
                        fence = '```'
                        while fence in content:
                            fence += '`'
                        lang = {'.svg':'xml','.puml':'plantuml','.yaml':'yaml','.yml':'yaml','.json':'json'}.get(suffix,'text')
                        content = f'{fence}{lang}\n{content.rstrip()}\n{fence}'
                    buckets[group].append(f'## Original file: `{path}`\n\n[GitHub source]({REPO}/blob/{sha}/{path})\n\n{content}\n')
                    continue
            target = out/('original-'+path.replace('/', '__'))
            target.write_bytes(data)
    for name, entries in sorted(buckets.items()):
        (out/f'{name}.md').write_text(f'# RepairWorkshop — {name}\n\nGit commit: `{sha}`\n\nOriginal source content, grouped for project import. Relative links in the original text refer to the original repository paths.\n\n'+'\n\n---\n\n'.join(entries), encoding='utf-8')
    (out/'08-Source-Index.md').write_text('\n'.join(manifest)+'\n', encoding='utf-8')
    print(f'Exported {len(paths)} originals from {sha} to {out.resolve()}')
    print('Upload the individual Markdown and DOCX files to Project Sources. The ZIP preserves the original directory structure for offline use.')

if __name__ == '__main__':
    main()
