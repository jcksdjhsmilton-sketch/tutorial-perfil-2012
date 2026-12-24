import ast, json, shutil, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('build')
TL = json.load(open(ROOT / 'timeline.json'))
FPS = TL['fps']
NFRAMES = TL['quadros']
REPLACE = {'s21'}
BASE = ROOT / 'video_sem_legenda.mp4'
BASE_CC = ROOT / 'video_com_legenda.mp4'
assert BASE.exists(), 'Vídeo base v9 sem legendas ausente'
assert BASE_CC.exists(), 'Vídeo base v9 com legendas ausente'

# Carrega apenas as funções de legenda existentes, sem executar a montagem inteira.
tree = ast.parse(Path('src/montar.py').read_text())
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in {'fonte', 'legendas', 'desenhar'}]
ns = {'TL': TL, 'json': json, 'Image': Image, 'ImageDraw': ImageDraw, 'ImageFont': ImageFont}
exec(compile(ast.Module(body=keep, type_ignores=[]), 'src/montar.py', 'exec'), ns)
blocks = ns['legendas']()

frames = ROOT / 'frames_final'
frames_cc = ROOT / 'frames_final_cc'
for directory in (frames, frames_cc):
    shutil.rmtree(directory, ignore_errors=True)
    directory.mkdir(parents=True)

# Mantém dois conjuntos de base: sem legenda e com as legendas integrais da v9.
def extrair(base, destino):
    subprocess.run([
        'ffmpeg', '-y', '-loglevel', 'error', '-i', str(base), '-map', '0:v:0',
        '-vsync', '0', '-start_number', '0', str(destino / 'f%05d.jpg')
    ], check=True)

extrair(BASE, frames)
extrair(BASE_CC, frames_cc)

# Substitui somente os frames renderizados do take final nas duas versões.
for c in TL['cenas']:
    if c['id'] not in REPLACE:
        continue
    for n in range(c['q0'], c['q1']):
        new_frame = ROOT / 'frames' / f'f{n:05d}.jpg'
        if not new_frame.exists():
            raise RuntimeError(f'frame renderizado ausente: {new_frame}')
        name = f'f{n:05d}.jpg'
        shutil.copyfile(new_frame, frames / name)
        shutil.copyfile(new_frame, frames_cc / name)

# Sem legendas: preservar a faixa AAC original sem alterações.
no_cc = Path('video_sem_legenda.mp4')
subprocess.run([
    'ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', '0',
    '-i', str(frames / 'f%05d.jpg'), '-i', str(BASE), '-map', '0:v:0', '-map', '1:a:0',
    '-frames:v', str(NFRAMES), '-c:v', 'libx264', '-preset', 'fast', '-crf', '17',
    '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', str(no_cc)
], check=True)

# A base com legendas preserva as captions de todas as cenas intactas.
# Nos frames novos de s21, reaplicar apenas a legenda sincronizada correspondente.
for c in TL['cenas']:
    if c['id'] not in REPLACE:
        continue
    for n in range(c['q0'], c['q1']):
        p = frames_cc / f'f{n:05d}.jpg'
        im = Image.open(p).convert('RGB')
        now = n / FPS
        for b in blocks:
            if b[0][1] <= now < b[-1][2]:
                ns['desenhar'](im, b, now)
        im.save(p, 'JPEG', quality=95)

with_cc = Path('video_com_legenda.mp4')
subprocess.run([
    'ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', '0',
    '-i', str(frames_cc / 'f%05d.jpg'), '-i', str(BASE), '-map', '0:v:0', '-map', '1:a:0',
    '-frames:v', str(NFRAMES), '-c:v', 'libx264', '-preset', 'fast', '-crf', '17',
    '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', str(with_cc)
], check=True)

for p in (no_cc, with_cc):
    frames_found = int(subprocess.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames',
        '-show_entries', 'stream=nb_read_frames', '-of', 'default=nokey=1:noprint_wrappers=1', str(p)
    ]).decode().strip())
    if frames_found != NFRAMES:
        raise RuntimeError(f'{p}: {frames_found} frames; esperado {NFRAMES}')
    if not subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name', '-of', 'csv=p=0', str(p)]).decode().strip():
        raise RuntimeError(f'{p}: áudio não encontrado')
print(f'OK: {NFRAMES} quadros, áudio presente; legendas preservadas na base e reaplicadas em s21; {NFRAMES/FPS:.3f}s.')
