"""Armoured Commander II 3.0.2 简中补丁构建器。GPL-3.0-or-later。"""
import sys, shutil, hashlib, io, tempfile, zipfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = '9d719b69f07ead5c11e690b651cc2efef77072ca'
URL = 'https://codeload.github.com/sudasana/armcom2/zip/' + REV

def rewrite(text, before, after, count=1):
    if text.count(before) != count:
        raise ValueError('原版显示代码与预期不符：' + before)
    return text.replace(before, after)

def report_patch(source):
    # Localize exported fields individually. Player names and tank designations stay intact.
    a = source.index('def ExportLog():')
    b = source.index('\ndef ', a + 1)
    log = source[a:b]
    log = rewrite(log, "open(filename, 'w')", "open(filename, 'w', encoding='utf-8-sig')")
    for label, count in (("campaign.stats['name']", 1), ("GetDateText(campaign.stats['start_date'])", 1),
                         ("GetDateText(campaign.today)", 1), ('GetDateText(day)', 2),
                         ('position.name', 1), ('record', 1), ('text', 1)):
        log = rewrite(log, label + ' + ', 'translate(' + label + ') + ', count)
    for old, new in ((r"'  [Empty]\n\n'", r"'  [' + translate('Empty') + ']\n\n'"),
                     (r"'  KIA\n'", r"'  ' + translate('KIA') + '\n'"),
                     (r"'  Injuries:\n'", r"'  ' + translate('Injuries') + '：\n'"),
                     (r"'  None\n'", r"'  ' + translate('None') + '\n'"),
                     ("k + ': ' + v", "translate(k) + '：' + injury_label(v)")):
        log = rewrite(log, old, new)
    log = log.replace(" + ': ", " + '：").replace(r" + ':\n'", r" + '：\n'")
    return source[:a] + log + source[b:]

def patch(source):
    # Use the current Python package rather than the old platform-specific DLL bindings.
    start = source.index("if sys.platform == 'darwin':")
    stop = source.index('from configparser import', start)
    source = source[:start] + 'from tcod import libtcodpy as libtcod\nfrom zh_display import display, translate, injury_label\n' + source[stop:]
    source = source.replace('from textwrap import wrap', 'from zh_display import wrap')
    source = source.replace('libtcod.console_set_custom_font(', 'display.load(')
    source = source.replace('libtcod.console_print_ex(', 'display.print_ex(')
    source = source.replace('libtcod.console_print(', 'display.print(')
    source = source.replace('libtcod.RENDERER_OPENGL2', 'libtcod.RENDERER_SDL2')
    # Crew nicknames and tank names entered by the player are literal.
    for call in (
        'print(con, 33, 13, player_tank_name)',
        'print(con, x, y, campaign.player_unit.unit_name)',
        'print(console, x, y+2, self.unit_name)',
        'print(con, 33, 11, self.player_unit.unit_name)',
        """print(crew_con, 0, y+1, '"' + position.crewman.nickname + '"')""",
        """print(console, x, y+3, '"' + position.crewman.nickname + '"')""",
        'print_ex(0, 45, 30, libtcod.BKGND_NONE, libtcod.CENTER, text)',
    ):
        source = rewrite(source, 'display.' + call, 'display.' + call[:-1] + ', literal=True)')
    # The AMD 35 entry spells its model nickname differently in the original data.
    source = rewrite(source, "if self.nick_name != '':",
                     "model_name = self.nick_name or self.GetStat('nickname')\n\t\tif model_name:")
    source = rewrite(source, 'libtcod.RIGHT, self.nick_name)', 'libtcod.RIGHT, model_name)')
    # Each weapon has a separate status colour, so advance by its translated width.
    for offset in ('x1', 'x2'):
        source = rewrite(source, offset + ' += len(text)', offset + ' += len(translate(text))')
    # Keep both armour values intact. The source uses T, U and H as local abbreviations.
    start = source.index('def DisplayMyInfo(self, console, x, y, status=True):')
    stop = source.index('\n\tdef ', start + 1)
    card = source[start:stop]
    for old, new in (("y+12, 'Armoured')", "y+12, 'Armour (front/side)')"),
                     ("text = 'T'", "text = translate('Turret')"),
                     ("text = 'U'", "text = translate('Upper Hull')"),
                     ("text = 'H ' + armour", "text = translate('Hull') + ' ' + armour"),
                     ('x+8, y+13,', 'x+10, y+13,')):
        card = rewrite(card, old, new)
    source = source[:start] + card + source[stop:]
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
    # Both the message window and the input prompt pass translated lines to tcod.
    # Keep the separate IBM850 mapping used for European names in DisplayName.
    source = rewrite(source, "line.encode('IBM850')", 'line', 2)
    # The two fatal wound messages in each injury loop need its actual body-part key.
    source = rewrite(source, " + location + ' injury and ", " + k + ' injury and ", 4)
    source = rewrite(source, 'display.print(crewman_menu_con, x, y+1, v)',
                     'display.print(crewman_menu_con, x, y+1, injury_label(v))')
    source = rewrite(source, 'desc[:17]', "translate('Smoke screen' if desc == 'Smoke' else desc)[:17]")
    # Keep the white probability labels legible on the four coloured bands.
    for shade, rgb, count in [('red', '150, 43, 54', 2), ('green', '22, 105, 71', 2),
                              ('darker_green', '17, 68, 53', 1), ('blue', '38, 60, 155', 1)]:
        bg = 'libtcod.console_set_default_background(attack_con, libtcod.'
        source = rewrite(source, bg + shade + ')', bg + 'Color(' + rgb + '))', count)
    a = source.index('def PlayerBailOut(')
    b = source.index('\n\tdef ', a + 1)
    bail = rewrite(source[a:b], "text = 'OK'", "text = 'Unhurt'")
    bail = rewrite(bail, 'wrap(text, 14)', "wrap(injury_label(text or 'Unhurt'), 14)", 2)
    source = report_patch(source[:a] + bail + source[b:])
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

