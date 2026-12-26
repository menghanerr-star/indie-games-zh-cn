"""Armoured Commander II 3.0.2 简中补丁构建器。GPL-3.0-or-later。"""
import sys, shutil, hashlib, io, tempfile, zipfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = '9d719b69f07ead5c11e690b651cc2efef77072ca'
URL = 'https://codeload.github.com/sudasana/armcom2/zip/' + REV

def patch(source):
    # Use the current Python package rather than the old platform-specific DLL bindings.
    start = source.index("if sys.platform == 'darwin':")
    stop = source.index('from configparser import', start)
    source = source[:start] + 'from tcod import libtcodpy as libtcod\nfrom zh_display import display\n' + source[stop:]
    source = source.replace('from textwrap import wrap', 'from zh_display import wrap')
    source = source.replace('libtcod.console_set_custom_font(', 'display.load(')
    source = source.replace('libtcod.console_print_ex(', 'display.print_ex(')
    source = source.replace('libtcod.console_print(', 'display.print(')
    source = source.replace('libtcod.RENDERER_OPENGL2', 'libtcod.RENDERER_SDL2')
    # A clear sky and the Delete key use the same English label.
    a = source.index('def DisplayWeatherInfo(console):')
    b = source.index('\ndef ', a + 1)
    weather = source[a:b]
    for label in ('Cloud Cover', 'Ground'):
        match = "campaign_day.weather[" + repr(label) + "])"
        if weather.count(match) != 1:
            raise ValueError('天气显示函数与预期不一致')
        weather = weather.replace(match, repr(label + ': ') + ' + ' + match)
    source = source[:a] + weather + source[b:]
    return '# Modified for Simplified Chinese and Python tcod 16.2.3 under GPLv3+\n' + source

def build(origin, target):
    import json
    manifest = json.loads((ROOT/'armcom2.sha256.json').read_text('utf8'))
    if target.exists():
        raise FileExistsError('目标目录已存在。请保留原存档并指定一个新的空路径。')
    if origin == '--download':
        print('正在读取作者的公开源码包…')
        with urlopen(URL, timeout=50) as response:
            origin = io.BytesIO(response.read(16_000_000))
    with zipfile.ZipFile(origin) as archive, tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        folder = Path(tmp)/'ArmCom2'
        first = archive.namelist()[0].split('/')[0]
        for name, checksum in manifest.items():
            raw = archive.read(first + '/' + name)
            if not (folder/name).resolve().is_relative_to(folder.resolve()):
                raise ValueError('路径错误')
            if hashlib.sha256(raw).hexdigest() != checksum:
                raise ValueError(f'上游文件版本不匹配：{name}')
            if name == 'armcom2.py':
                raw = patch(raw.decode('utf8')).encode('utf8')
            if name == 'xp_loader.py':
                text = raw.decode('utf8')
                raw = (text[:text.index('from sys import platform')] +
                       'from tcod import libtcodpy as libtcod\n' + text[text.index('import binascii'):]).encode('utf8')
            out = folder/name
            out.parent.mkdir(exist_ok=True, parents=True)
            out.write_bytes(raw)
        (folder/'saved_campaigns').mkdir(exist_ok=True)
        for name in ('zh_display.py', 'armcom2.zh.json', 'IndiePixel16.ttf', 'OFL-Pixel.txt'):
            shutil.copyfile(ROOT/name, folder/name)
        compile((folder/'armcom2.py').read_bytes(), 'armcom2.py','exec')
        folder.rename(target)
    print('构建完成。请切换到目录运行 python armcom2.py：',target)

if __name__ == '__main__':
    if len(sys.argv) not in (2,3):
        sys.exit('用法：python armcom2.py 源码包.zip [新目录名]，或 python armcom2.py --download')
    build(sys.argv[1], Path(sys.argv[2] if len(sys.argv)>2 else 'ArmCom2-zh').resolve())

