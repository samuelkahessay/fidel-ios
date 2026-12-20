"""Import only course assets from a clean checkout of a Fidel curriculum tag."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

source = Path(sys.argv[1]).resolve()
root = Path(__file__).resolve().parents[1]
version = (source / 'curriculum/VERSION').read_text().strip()
if not re.fullmatch(r'\d+\.\d+\.\d+', version) or sys.argv[2] != 'curriculum-v' + version:
    raise SystemExit('Tag and curriculum version disagree')
paths = subprocess.check_output(['git', '-C', source, 'ls-files', '-z', 'curriculum', 'fixtures'])
files = {}
for name in paths.decode().strip('\0').split('\0'):
    if name == 'curriculum/VERSION':
        continue
    if not re.fullmatch(r'curriculum/(Audio/[\w./-]+\.mp3|Data/[\w-]+\.json|fidel_stroke_data\.json|Noto(Sans|Serif)Ethiopic-Regular\.ttf)|fixtures/[\w-]+\.json', name):
        raise SystemExit(f'Unexpected course file {name}')
    src = source / name
    if src.is_symlink() or not src.is_file() or src.resolve() != src:
        raise SystemExit(f'Unsafe file {name}')
    if src.suffix == '.json':
        json.loads(src.read_text())
    dest = name.replace('curriculum/', 'Fidel/', 1).replace('fixtures/', 'FidelTests/Golden/', 1)
    files[dest] = src
for row in json.loads(files['Fidel/Data/audio_manifest.json'].read_text()):
    if 'Fidel/' + row['file'] not in files:
        raise SystemExit(f"Missing audio for {row['contentId']}")
for folder in ('Fidel/Data', 'Fidel/Audio', 'FidelTests/Golden'):
    for old in (root / folder).rglob('*'):
        if old.is_file() and old.suffix in ('.mp3', '.json') and str(old.relative_to(root)) not in files:
            old.unlink()
for dest, src in files.items():
    target = root / dest
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, target)
revision = subprocess.check_output(['git', '-C', source, 'rev-parse', 'HEAD'], text=True).strip()
(root / 'CURRICULUM_REVISION').write_text(f'{sys.argv[2]} {revision}\n')
