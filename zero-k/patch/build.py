"""Build the offline Zero-K campaign menu in a new directory. SPDX-License-Identifier: GPL-3.0-only"""
from pathlib import Path, PureWindowsPath
from zipfile import ZipFile, BadZipFile
import argparse
import hashlib
import json
import re
import shutil
import tempfile

HERE = Path(__file__).resolve().parent
REVISION = '8e0059231abe2ac1804503b2508dae8461c9c995'
PREFIX = 'Chobby-' + REVISION + '/'
# Digest of sorted relative names and contents, independent of ZIP timestamps and compression.
MANIFEST = 'd44246ad9a72a1371dec42d391204498c5e6e3ecb1f54fe92ddb9edf00f336d7'
SOURCE_URL = f'https://github.com/ZeroK-RTS/Chobby/archive/{REVISION}.zip'
CODEX = 'campaign/sample/codex.lua'
WIDGETS = 'LuaMenu/widgets/'
CONFIG = WIDGETS + 'chobby/components/configuration.lua'
FONT_HANDLER = 'libs/chiliui/chili/handlers/fonthandler.lua'
OLD_FONT = 'self.fontName = "LuaMenu/widgets/chili/skins/Evolved/fonts/n019003l.pfb"'
FONT = 'IndieFrontierCN.otf'
NEW_FONT = f'self.fontName = "fonts/{FONT}"'
FONT_ENTRY = 'function FontHandler.LoadFont(fontname, size, outwidth, outweight)'
# Keep the nominal text size and layout intact. At high DPI, rasterizing at
# 36 px or above exhausts this Spring version's CJK glyph atlas.
FONT_LIMIT = FONT_ENTRY + f'''
	-- Local campaign font atlas on Spring 105.1.1-841. Other fonts are unchanged.
	if fontname == "fonts/{FONT}" then
		size = math.min(size, 26)
		if outwidth then outwidth = math.min(outwidth, 4) end
	end'''
FONT_FILES = {
    FONT: '8a8faf5283606953bad9d9cac21b85008e43f803a1a5ae7457ae8b88ab736856',
    'OFL-Sans.txt': 'fcac737e761ec63dbfbdce11030a1780161920d80315edba9c8beff1c2bac5a2',
}
UI_COUNTS = {'gui_campaign_' + name + '.lua': n for name, n in {
    'codex_handler': 2, 'commander_loadout': 10, 'handler': 49,
    'options': 36, 'saveload': 18, 'technology_panel': 7,
}.items()}
TOKEN = re.compile(r'i18n\("[A-Za-z_]+"\)|"(?:[^"\\]|\\.)*"')
FIELDS = re.compile(
    r'(?m)^\s*(?P<id>[a-z_]+) = \{(?: --.*)?\s*\n\s*name = "(?P<name>[^"]+)",'
    r'(?:\s*image = "[^"]+",)?\s*category = "(?P<category>[1-6]\. [^"]+)",(?: --.*)?'
    r'(?:\s*image = "[^"]+",)?(?:\s*--[^\r\n]*)?\s*text = \[\[(?P<text>[\s\S]*?)\]\]'
)
ESCAPES = re.compile(r'\\(?:\d{1,3}|n)')


def read_table(file):
    return json.loads((HERE / file).read_text('utf8'))


def index_archive(z):
    files = {}
    for info in z.infolist():
        if not info.filename.startswith(PREFIX):
            raise ValueError('请使用说明中的官方 Chobby 源码 ZIP，不要解压或改动包内文件。')
        if info.is_dir():
            continue
        rel = info.filename[len(PREFIX):]
        path = PureWindowsPath(rel)
        if (path.drive or path.root or path.as_posix() != rel or '..' in path.parts
                or ':' in rel or rel in files or (info.external_attr >> 28) == 10):
            raise ValueError('压缩包内有重名文件或异常路径，已停止。')
        files[rel] = info
    if len(files) != 2964 or sum(i.file_size for i in files.values()) != 275932517:
        raise ValueError('文件数量或大小与指定版本不符，请重新下载原版源码包。')
    digest = hashlib.sha256()
    for rel in sorted(files):
        with z.open(files[rel]) as fp:
            digest.update(rel.encode() + b'\0' + hashlib.file_digest(fp, 'sha256').digest())
    if digest.hexdigest() != MANIFEST:
        raise ValueError('源码校验未通过。请核对版本并保留未经修改的原始 ZIP。')
    return files


def valid_string(s):
    if not isinstance(s, str) or not s or re.search(r'["\x00-\x1f\x7f]|\]\]', s):
        raise ValueError('译文含有不安全的字符或内容为空。')
    return s


def localize_codex(source, table):
    names = table['categories']
    entries = table['entries']
    if len(names) != 6 or len(entries) != 53:
        raise ValueError('需要完整的六类、53 篇战役档案。')
    changed = set()
    seen = set()

    def replace(match):
        tag = match['id']
        if tag in seen:
            raise ValueError('档案标识重复。')
        seen.add(tag)
        num = int(match['category'][0])
        category = valid_string(names[num - 1])
        if not category.startswith(str(num) + '. '):
            raise ValueError('档案分类序号不匹配。')
        values = {'category': category}
        if tag in entries:
            data = entries[tag]
            if data['original_title'] != match['name'] or data['category'] != num:
                raise ValueError(f'档案标题或分类不匹配：{tag}')
            values['name'] = valid_string(data['name'])
            blocks = ['\n'.join(valid_string(s) for s in p.split('\n')) for p in data['text']]
            values['text'] = '\n \n'.join(blocks)
            if not values['text'] or any('\\' in s for s in values.values()):
                raise ValueError(f'档案文本异常：{tag}')
            if len(values['text'].splitlines()) != len(match['text'].splitlines()):
                raise ValueError(f'档案分行不匹配：{tag}')
            changed.add(tag)
        raw = match[0]
        for field in ('text', 'category', 'name'):
            if field in values:
                a, b = match.span(field)
                raw = raw[:a-match.start()] + values[field] + raw[b-match.start():]
        return raw

    output = FIELDS.sub(replace, source)
    if len(seen) != 53 or changed != seen or changed != set(entries):
        raise ValueError('档案标识不匹配。')
    return output


def localize_interface(source, translations):
    # Addresses are one-based line and token numbers in the pinned, verified source.
    lines = source.splitlines(keepends=True)
    remaining = set(translations)
    for number, line in enumerate(lines, start=1):
        spans = list(TOKEN.finditer(line))
        for index, item in reversed(list(enumerate(spans, start=1))):
            key = f'{number}.{index}'
            if key not in translations:
                continue
            text = valid_string(translations[key])
            if (ESCAPES.findall(item[0]) != ESCAPES.findall(text)
                    or '\\' in ESCAPES.sub('', text)):
                raise ValueError('控件的换行或颜色标记有变化，已停止。')
            line = line[:item.start()] + '"' + text + '"' + line[item.end():]
            remaining.remove(key)
        lines[number - 1] = line
    if remaining:
        raise ValueError('有界面文本未匹配。')
    return ''.join(lines)


def font_assets():
    assets = {}
    for name, digest in FONT_FILES.items():
        data = (HERE / name).read_bytes()
        if name.endswith('.txt'):
            data = data.replace(b'\r\n', b'\n')
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f'字体或其许可文件校验未通过：{name}')
        assets['fonts/' + name] = data
    return assets


def replacements(z, files):
    codex = read_table('codex.zh-CN.json')
    ui = read_table('interface.zh-CN.json')
    if {file: len(mapping) for file, mapping in ui.items()} != UI_COUNTS:
        raise ValueError('需要完整的六份界面译文。')
    changes = {CODEX: localize_codex(z.read(files[CODEX]).decode('utf8'), codex)}
    config = z.read(files[CONFIG]).decode('utf8')
    if config.count(OLD_FONT) != 1 or NEW_FONT in config:
        raise ValueError('菜单字体设置与指定版本不匹配。')
    changes[CONFIG] = config.replace(OLD_FONT, NEW_FONT)
    handler = z.read(files[FONT_HANDLER]).decode('utf8')
    if handler.count(FONT_ENTRY) != 1 or FONT_LIMIT in handler:
        raise ValueError('字体加载函数与指定版本不匹配。')
    changes[FONT_HANDLER] = handler.replace(FONT_ENTRY, FONT_LIMIT)
    for file, mapping in ui.items():
        if not re.fullmatch(r'gui_campaign_[a-z_]+\.lua', file):
            raise ValueError('战役界面文件名异常。')
        rel = WIDGETS + file
        changes[rel] = localize_interface(z.read(files[rel]).decode('utf8'), mapping)
    print(f'已匹配战役档案 {len(codex["entries"])}/53 篇，战役界面 {sum(map(len, ui.values()))} 处。')
    return {name: s.encode('utf8') for name, s in changes.items()}


def build(source, target, check=False):
    target = target.resolve()
    if not check and target.exists():
        raise FileExistsError(f'输出目录已存在，未覆盖。请指定新目录：{target}')
    with ZipFile(source) as z:
        files = index_archive(z)
        changed = replacements(z, files)
        assets = font_assets()
        if set(assets).intersection(files):
            raise ValueError('字体文件与原版冲突。')
        print('已核验随包中文字体和字体许可。')
        if check:
            print('校验通过，未写入文件。')
            return
        with tempfile.TemporaryDirectory(dir=target.parent) as temp:
            stage = Path(temp) / 'Chobby.sdd'
            stage.mkdir()
            for rel, info in files.items():
                dest = stage / rel
                dest.parent.mkdir(exist_ok=True, parents=True)
                with dest.open('xb') as out:
                    if rel in changed:
                        out.write(changed[rel])
                    else:
                        with z.open(info) as data:
                            shutil.copyfileobj(data, out)
            for rel, data in assets.items():
                dest = stage / rel
                dest.parent.mkdir(exist_ok=True, parents=True)
                with dest.open('xb') as out:
                    out.write(data)
            if target.exists():
                raise FileExistsError(target)
            stage.rename(target)
    print(f'已生成本地战役界面副本：{target}')
    print('未改动原版、设置或存档。运行方式见 README.md。')


def main():
    parser = argparse.ArgumentParser(description='生成 Zero-K 单人战役中文档案与界面副本')
    parser.add_argument('source', type=Path, nargs='?', help='经核验的 Chobby 源码 ZIP')
    parser.add_argument('--output', type=Path, default=Path('Chobby.sdd'), help='尚不存在的输出目录')
    parser.add_argument('--check', action='store_true', help='只做校验，不写入文件')
    args = parser.parse_args()
    if args.source is None:
        args.source = Path(PREFIX.rstrip('/') + '.zip')
    try:
        build(args.source, args.output, args.check)
    except (BadZipFile, OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f'未完成：{error}\n官方源码下载地址 {SOURCE_URL}\n')


if __name__ == '__main__':
    main()
