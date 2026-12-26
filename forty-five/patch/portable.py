"""Localized display strings for the GPL-3.0 .Forty-Five rc240227 portable build.

Read the player's original files. The optional local classpath overlay changes
only CONSTANT_String text used by the listed UI classes. Keep all instructions,
save keys, names, field references and the original executable intact. A stock
launch ignores the separate zh-cn folder. Do not redistribute the local output.
"""
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

ARCHIVE = 'forty-five-v1.0.zip'
ARCHIVE_ID = '719c18955d5d934d34adcd7271411abb3e73afa37fac60cb1dd6f140cee21293'
EXE_ID = 'd30f4c7d03060843cc4618f3292ab6f793440f790d460e0988215a7e38abca0a'
PACKAGE = 'com/fourinachamber/fortyfive/'
UI = Path(__file__).with_name('portable.zh.json')
LAUNCHER = r"""@echo off
setlocal
cd /d "%~dp0.." || exit /b 1
if not exist "forty-five.exe" goto missing
if not exist "zh-cn\text.jar" goto missing
if not exist "jre\bin\java.exe" goto missing
"jre\bin\java.exe" -Dfile.encoding=UTF-8 -cp "zh-cn\text.jar;forty-five.exe" com.fourinachamber.fortyfive.DesktopLauncher
if errorlevel 1 goto failed
exit /b 0
:missing
echo Please keep zh-cn next to forty-five.exe in the rc240227 directory.
:failed
echo See the patch README for help.
pause
exit /b 1
"""


def check_file(handle, expected):
    if hashlib.file_digest(handle, 'sha256').hexdigest() != expected:
        raise ValueError('文件与预期的 GitHub v1.0 便携版不一致。请核对原版文件和版本。')
    handle.seek(0)


def unpack(source, folder=None):
    # Only accept the exact release ZIP from the project's v1.0 download page.
    with source.open('rb') as handle:
        check_file(handle, ARCHIVE_ID)
        if folder is None:
            return
        prefix = 'forty-five-rc240227/'
        folder = folder.resolve()
        with ZipFile(handle) as archive:
            for item in archive.infolist():
                rel = item.filename.removeprefix(prefix)
                if (rel == item.filename or '\\' in rel or ':' in rel or '..' in Path(rel).parts
                        or not (folder / rel).resolve().is_relative_to(folder)):
                    raise ValueError('原版压缩包目录不符。')
                if not rel:
                    continue
                dest = folder / rel
                if item.is_dir():
                    dest.mkdir(parents=True, exist_ok=True)
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with archive.open(item) as src, dest.open('xb') as out:
                        while chunk := src.read(524288):
                            out.write(chunk)


def table():
    data = json.loads(UI.read_text('utf8'))
    marks = re.compile(r'\{[^{}]*\}|\$[a-zA-Z]+\$|\d+')
    for path, texts in data.items():
        if not re.fullmatch(r'[A-Za-z]+(?:/[A-Za-z]+)+', path):
            raise ValueError('未知界面路径。')
        for original, new in texts.items():
            if (not original.isascii() or not new or '\0' in new or
                    any(ord(c) > 0xffff for c in new) or marks.findall(original) != marks.findall(new)):
                raise ValueError('便携版文本或数值标记不符：' + original)
    return data


def localized(data, translations):
    # JVMS 4.4.3. Append new UTF-8 values instead of editing potentially
    # shared UTF-8 records. Only the matching literal-string indices move.
    # All target characters are in the BMP and none is U+0000.
    sizes = {3: 4, 4: 4, 5: 8, 6: 8, 7: 2, 8: 2, 9: 4, 10: 4, 11: 4,
             12: 4, 15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}
    if data[:4] != b'\xca\xfe\xba\xbe':
        raise ValueError('便携版文件格式不符。')
    count = int.from_bytes(data[8:10], 'big')
    utf8, strings = {}, {}
    index, pos = 1, 10
    while index < count:
        kind = data[pos]
        pos += 1
        if kind == 1:
            length = int.from_bytes(data[pos:pos+2], 'big')
            pos += 2
            utf8[index] = data[pos:pos+length]
            pos += length
        elif kind in sizes:
            if kind == 8:
                strings[pos] = int.from_bytes(data[pos:pos+2], 'big')
            pos += sizes[kind]
            if kind in (5, 6):
                index += 1
        else:
            raise ValueError('便携版文本索引格式不符。')
        index += 1
    head = bytearray(data[:pos])
    hits = set()
    for offset, ref in strings.items():
        value = utf8[ref]
        if not value.isascii() or value.decode('ascii') not in translations:
            continue
        old = value.decode('ascii')
        new = translations[old].encode('utf8')
        head[offset:offset+2] = count.to_bytes(2, 'big')
        head.extend(b'\x01' + len(new).to_bytes(2, 'big') + new)
        hits.add(old)
        count += 1
    head[8:10] = count.to_bytes(2, 'big')
    return bytes(head) + data[pos:], hits


def build_ui(root, out, check=False):
    exe = root / 'forty-five.exe'
    if not exe.is_file() or not (root / 'jre/bin/java.exe').is_file():
        return set()
    if (root / 'zh-cn').exists() or (root / 'zh-cn').is_symlink():
        raise ValueError('原版目录中已有 zh-cn。请在未打补丁的干净副本上操作。')
    mapping = table()
    needed = {(owner, old) for owner, texts in mapping.items() for old in texts}
    changes = {}
    with exe.open('rb') as handle:
        check_file(handle, EXE_ID)
        with ZipFile(handle) as game:
            for name in game.namelist():
                if not name.startswith(PACKAGE) or not name.endswith('.class'):
                    continue
                owner = name[len(PACKAGE):-6].split('$', 1)[0]
                if owner not in mapping:
                    continue
                translated, hits = localized(game.read(name), mapping[owner])
                if hits:
                    changes[name] = translated
                    needed.difference_update((owner, text) for text in hits)
    if needed:
        raise ValueError('便携版界面文本不匹配：' + sorted(needed)[0][1])
    if not check:
        dst = out / 'zh-cn'
        dst.mkdir()
        with ZipFile(dst / 'text.jar', 'x') as z:
            for name in sorted(changes):
                z.writestr(ZipInfo(name), changes[name])
        (dst / 'play.cmd').write_bytes(LAUNCHER.replace('\n', '\r\n').encode('ascii'))
    print(f'便携版动态提示核对通过，共 {sum(map(len, mapping.values()))} 条。')
    return {c for texts in mapping.values() for value in texts.values() for c in value if ord(c) > 127}

