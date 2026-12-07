"""準備 Surge 網站檔案；只複製遊戲所需的公開素材。"""
from pathlib import Path
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'build' / 'surge'
FILES = ('index.html', 'app.js', 'race.js', 'play.css', 'data.json', 'art.json')
for name in FILES:
    if not (ROOT / name).is_file():
        raise SystemExit(f'缺少遊戲檔案：{name}')
if not (ROOT / 'art').is_dir():
    raise SystemExit('缺少插圖資料夾。')
if TARGET.exists():
    shutil.rmtree(TARGET)
TARGET.mkdir(parents=True)
for name in FILES:
    shutil.copy2(ROOT / name, TARGET / name)
shutil.copytree(ROOT / 'art', TARGET / 'art')
commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
(TARGET / 'deployment.json').write_text(json.dumps({'commit': commit}) + '\n')
print(f'已準備遊戲檔案：{TARGET}')
