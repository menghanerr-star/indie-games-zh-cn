"""Build a reversible .Forty-Five translation overlay. GPL-3.0."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import tempfile
import portable

ROOT = Path(__file__).resolve().parent
FONTS = ('red_wing_df', 'roadgeek_df', 'roadgeek_bmp', 'red_wing_bmp', 'card_character_bmp')
MARKER = re.compile(r'\$(?:trigger|trait|keyword|status)\$|\$\d|§§[^§]+§§|slot\.\d|\{[a-zA-Z][^}]*\}')
HAIR = '\u200a'
BASE_STATS = r'基础伤害：{}\n装填消耗：{}点储备\n弹巢默认向右转1格。'
RC_CARDS = '07d87768820af949a96919afc8a5fac3c5ae8a65a34d432dd41c33bacc6c6e58'
# Normalized, path-bound hashes of all 20 input files, in filename order.
# The release and the corresponding source tag differ in one credit.
CONFIGS = {
    '4921b422d6fb51fc47f5c26e26676053f3d63a1b76ab7ddb221540eaf6fd1acb',
    'f1449dfa3f1fadceebdd7dc9d673646afc1c0fa86e9542dd09a3114d52b8f0ad',
    '8dfc903ae83476f8d2bd42fb72412c2fa9a216992a2c9349088b048a4633ad0d',
}
PLURALS = {
    '"{game.cardsInStack} card{game.cardsInStackPluralS} remaining in stack"':
        '{game.cardsInStackPluralS}',
    '"draw {game.remainingCardsToDraw} card{game.remainingCardsToDrawPluralS}"':
        '{game.remainingCardsToDrawPluralS}',
}


def wrap_points(text):
    # AdvancedTextParser only separates parts at whitespace, icons and effects.
    # U+200A has a 1px advance in the generated atlases. Keep tags and numbers intact.
    def parts(match):
        run = match[0]
        result = []
        while len(run) > 5:
            count = 4 if len(run) != 6 else 3
            result.append(run[:count])
            run = run[count:]
        return HAIR.join(result + [run])
    text = re.sub(r'(?<=”)——(?=[\u3400-\u9fff])', HAIR + '——', text)
    text = re.sub(r'(?<=寄往)(?=塞勒姆|旧大陆)', HAIR, text)
    text = re.sub(r'[\u3400-\u9fff]+', parts, text)
    return re.sub(r'(?<=[，。；：、！？…])(?=[“「\u3400-\u9fff])', HAIR, text)


def safe(root, rel):
    p = (root / rel).resolve()
    if not p.is_relative_to(root) or Path(rel).is_absolute() or '..' in Path(rel).parts:
        raise ValueError('路径超出资源目录')
    return p


def replace_fields(rel, source, mappings):
    changes = 0
    for key, new in mappings.items():
        field, old = key.split(': ', 1)
        markers = MARKER.findall(old)
        if field == 'template' and old in PLURALS:
            markers.remove(PLURALS[old])
        if markers != MARKER.findall(new) or old.count('$') != new.count('$'):
            raise ValueError(f'{rel} 动态标记有变化，已停止：{key[:70]}')
        if field in {'description', 'flavourText', 'rawText', 'hoverText', 'text', 'template'}:
            # AdvancedTextParser splits only at whitespace. Preserve effect names and tags.
            new = wrap_points(new)
        pattern = (r'(?m)^([ \t]*' + re.escape(field) + r':[ \t]*)'
                   + re.escape(old) + r'(?=[ \t]*(?:,|//|\r?$))')
        source, n = re.subn(pattern, lambda m: m[1] + new, source)
        if n == 0:
            raise ValueError(f'{rel} 版本不符或已经打过补丁。未找到 {key[:70]}')
        changes += n
    return source, changes


def lookup_aliases(text, mappings):
    # StatusEffectDisplay and live protection bonuses look up English IDs,
    # while highlighted text in a translated card asks for Chinese keywords.
    # Allow both to retrieve the very same translated tooltip.
    for keyword in ('BURNING', 'POISON', 'SHIELD', 'BEWITCHED', 'PROTECTED'):
        original = f'"{keyword}"'
        chinese = mappings['keyword: ' + original]
        pattern = (r'(?m)^([ \t]*\{\s*keyword:\s*)' + re.escape(chinese)
                   + r'(\s*,\s*groupName:\s*"\w+",\s*description:\s*"[^"\n]*",?\s*\},)')
        def both(m):
            return m[0] + '\n' + m[1] + original + m[2]
        text, count = re.subn(pattern, both, text)
        if count != 1:
            raise ValueError('悬浮说明无法关联到状态图标：' + keyword)
    # Use the same heading in combat, card selection, the shop and the pack.
    # The original dark red and blue lose contrast on the black tooltip.
    text = text.replace('color: color.hemoglobin_red,', 'color: color("ff8872"),')
    text = text.replace('color: color.seljuk_blue,', 'color: color("82c1ff"),')
    text = text.replace('color: color.orange,', 'color: color("f6c46d"),')
    effects = ('\n    $Color { indicator: "$zhTitle$", color: color.brightYellow, },'
               '\n    $FontScale { indicator: "$zhTitle$", fontScale: 0.76, },')
    text, count = re.subn(r'defaultTextEffects:\s*\[', lambda m: m[0]+effects, text)
    if count != 1:
        raise ValueError('悬浮说明样式不匹配。')
    return text


def card_headings(text, expected):
    # The large English letters on each card are baked into the art. Read
    # the localized title in the card's own object, not by position in a list.
    pair = re.compile(r'(?m)^[ \t]*title:\s*"([^"\n]+)",\s*'
                      r'flavourText:[^\n]+\n[ \t]*description:\s*"')
    def heading(m):
        label = m[0] + '$zhTitle$' + m[1] + r'$zhTitle$\n'
        if text.startswith('",', m.end()):
            # Both known versions have four blank rules boxes. Take the
            # printed base values from the card, without changing its stats.
            block = text[m.end():].split('\n    },', 1)[0]
            damage = re.search(r'(?m)^\s*baseDamage:\s*(\d+),', block)
            cost = re.search(r'(?m)^\s*cost:\s*(\d+),', block)
            if not damage or not cost or 'rotation: $Right { amount: 1 }' not in block:
                raise ValueError('卡牌基础参数不符：' + m[1])
            label += BASE_STATS.format(damage[1], cost[1])
        return label
    result, count = pair.subn(heading, text)
    if count != expected or text.count('title: "') != count:
        raise ValueError('牌名和说明未能逐一对应。')
    return result


def card_panels(text):
    start = text.index('var cardHoverDetailExtrasWidth =')
    end = text.index('var cardHoverDetail = ', start)
    block = text[start:end]
    # Enlarge the Chinese text and each column by comparable amounts.
    for old, new, expected in [
        ('cardHoverDetailExtrasWidth = 200.0', 'cardHoverDetailExtrasWidth = 218.0', 1),
        ('cardHoverDetailMainWidth = 300.0', 'cardHoverDetailMainWidth = 332.0', 1),
        ('fontScale: 0.6,', 'fontScale: 0.66,', 2),
        ('fontScale: 0.5,', 'fontScale: 0.56,', 1),
    ]:
        if block.count(old) != expected:
            raise ValueError('卡牌悬浮说明框布局不符：' + old)
        block = block.replace(old, new)
    # AdvancedText is measured after the first layout pass. Leave room for a
    # second block whenever the controller shows a flavour quotation.
    layout = (r'(background: "hover_detail_big_background",\s*)'
              r'height: \(cardHoverDetailMainWidth / 1\.2\)#points,'
              r'([^{}]*?justifyContent: justify\.spaceBetween,\s*)\}')
    def panel(m):
        return (m[1] + 'style_priority: 1, height: 180#points,' + m[2]
                + '}, { style_priority: 2, height: 266#points, '
                + 'style_condition: state("hoverDetailHasFlavorText") }')
    block, count = re.subn(layout, panel, block)
    if count != 1:
        raise ValueError('卡牌悬浮说明框布局不符。')
    return text[:start] + block + text[end:]


def reward_button(text):
    # Keep the original click target, listeners, validity and hover rules.
    # Display a label on existing plain backgrounds instead of an English image.
    key = 'name: "acceptButton"'
    if text.count(key) != 1 or text.count('useAssets: [') != 1:
        raise ValueError('休整点按钮配置不符。')
    text = text.replace('useAssets: [', 'useAssets: [ "common_button_default", "common_button_hover",')
    start = text.index(key)
    end = text.index('}', text.index(']', text.index('styles: [', start)))
    box = text[start:end]
    if box.count('background: "heal_or_max_accept"') != 1 or box.count('touchable: touchable.enabled,') != 1:
        raise ValueError('休整点按钮样式不符。')
    box = box.replace('background: "heal_or_max_accept"', 'background: "common_button_default"')
    box = box.replace('background: "heal_or_max_accept_hover"', 'background: "common_button_hover"')
    box = box.replace('background: "heal_or_max_accept_invalid"', 'background: "taupe_gray_rounded"')
    box = box.replace('touchable: touchable.enabled,',
                      'touchable: touchable.enabled, alignItems: align.center, justifyContent: justify.center,')
    label = ('children: [ $Label { text: "确认", font: "red_wing_cm", '
             'fontScale: 0.95, color: color.white, touchable: "disabled", } ], ')
    return text[:start] + box + label + text[end:]


def translate(root):
    base = safe(root, 'config/cards.onj').read_text('utf8')
    early = hashlib.sha256(base.encode('utf8')).hexdigest() == RC_CARDS
    table = 'forty-five.v1.zh.json' if early else 'forty-five.zh.json'
    data = json.loads((ROOT / table).read_text('utf8'))
    result = {}
    total = 0
    chars = {HAIR} | {c for c in BASE_STATS if ord(c) > 127}
    inputs = {rel: safe(root, rel).read_bytes() for rel in data}
    sources = {rel: raw.decode('utf8').replace('\r\n', '\n') for rel, raw in inputs.items()}
    digest = hashlib.sha256()
    for rel in sorted(sources):
        digest.update((rel + '\0' + sources[rel] + '\0').encode('utf8'))
    if digest.hexdigest() not in CONFIGS:
        raise ValueError('配置不属于支持的原版，或已被修改。请使用作者的 v1.0 原版 ZIP 或匹配的干净副本。')
    for rel, mappings in data.items():
        raw, source = inputs[rel], sources[rel]
        if early and rel == 'screens/credits_screen.onj':
            # The tag and its release archive credit different roles here.
            design = 'text: "Special-Graphics Designer"'
            terrain = 'text: "Map Generation Developer"'
            if source.count(design) + source.count(terrain) != 1:
                raise ValueError('制作名单与支持的便携版不符。')
            if design in source:
                mappings = dict(mappings)
                del mappings[terrain]
                mappings[design] = '"特殊图形设计"'
        output, num = replace_fields(rel, source, mappings)
        if rel == 'config/descriptions.onj':
            output = lookup_aliases(output, mappings)
        if rel == 'config/cards.onj':
            output = card_headings(output, 58 if early else 75)
        if rel == 'screens/shared_components.onj':
            output = card_panels(output)
        if rel in ('screens/add_max_hp_screen.onj', 'screens/heal_or_max_screen.onj'):
            output = reward_button(output)
            chars.update('确认')
        if b'\r\n' in raw:
            output = output.replace('\n', '\r\n')
        result[rel] = output
        for text in mappings.values():
            chars.update(c for c in text if ord(c) > 127)
        total += num
    details = result['config/descriptions.onj']
    keys = set(re.findall(r'keyword:\s*"([^"]+)",\s*groupName:\s*"([^"]+)"', details))
    for group, name in re.findall(r'\$(status|trait|keyword)\$(.*?)\$\1\$', result['config/cards.onj']):
        if (name, group) not in keys:
            raise ValueError('卡牌关键词缺少对应说明：' + name)
    print('匹配配置：', 'GitHub v1.0 (rc240227)' if early else '公开源码 9ab0d85 对应字段')
    print(f'已核对 {len(result)} 个配置文件，{sum(map(len, data.values()))} 条译文，'
          f'共命中 {total} 处，{len(keys)-5} 个说明关键词及 5 个状态别名。')
    return result, chars


def draw_mask(font, char, cell, px, sdf):
    import numpy as np
    from PIL import Image, ImageDraw
    ratio = 3 if sdf else 1
    mask = Image.new('L', (cell * ratio,) * 2)
    # Place the ideographic baseline consistently, including Chinese punctuation.
    pad = (cell - px) // 2
    if char != HAIR:
        ImageDraw.Draw(mask).text((pad * ratio, round((pad + px * .88) * ratio)),
                                  char, anchor='ls', fill=255, font=font)
        if not mask.getbbox():
            raise ValueError(f'字形为空：U+{ord(char):04X}')
    if sdf and char != HAIR:
        from scipy.ndimage import distance_transform_edt as distance
        inside = np.asarray(mask) >= 128
        signed = (distance(inside) - distance(~inside)) / ratio
        mask = Image.fromarray(np.clip(127.5 + signed * 37, 0, 255).astype('uint8'))
        mask = mask.resize((cell, cell), Image.Resampling.LANCZOS)
    return mask


def expand(root, out, name, chars):
    from PIL import Image, ImageFont
    fnt, png = [f'fonts/{name}.{ext}' for ext in ('fnt', 'png')]
    source = safe(root, fnt).read_text('utf8')
    info = {k: int(v) for k, v in re.findall(r'\b(size|base|scaleW|scaleH|pages)=(-?\d+)', source)}
    if info.get('pages') != 1 or f'file="{name}.png"' not in source:
        raise ValueError(f'{fnt} 图集格式不匹配')
    size, base = info['size'], info['base']
    w, h = info['scaleW'], info['scaleH']
    if (size, w, h) not in {(32, 512, 512), (128, 1024, 1024)}:
        raise ValueError(f'{fnt} 尺寸与支持版本不符')
    ids = {int(i) for i in re.findall(r'(?m)^char\s+id=\s*(-?\d+)', source)}
    extra = sorted(c for c in chars if ord(c) not in ids)
    sdf = name.endswith('_df')
    px = round(size * .84)
    pad = 4 if sdf else 2
    cell = px + 2 * pad
    side = 2048 if size == 32 else 4096
    cols = side // cell
    if len(extra) > cols * ((side - h) // cell):
        raise ValueError('中文字形超出图集容量')
    font = ImageFont.truetype(str(ROOT / 'IndieSansCN.otf'), px * (3 if sdf else 1))
    canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
    with Image.open(safe(root, png)) as image:
        if image.size != (w, h):
            raise ValueError(f'{png} 与字体索引不符')
        canvas.paste(image.convert('RGBA'), (0, 0))
    entries = []
    for i, c in enumerate(extra):
        x, y = (i % cols) * cell, h + (i // cols) * cell
        mask = draw_mask(font, c, cell, px, sdf)
        block = Image.new('RGBA', mask.size, 'white')
        block.putalpha(mask)
        canvas.paste(block, (x, y))
        # LibGDX measures a part's last glyph by its width, even for invisible spaces.
        extent, xoff, advance = (1, 0, 1) if c == HAIR else (cell, -pad, px + 1)
        yoff = 0 if c == HAIR else base - round(px * .88) - pad
        entries.append(f'char id={ord(c)} x={x} y={y} width={extent} height={extent} '
                       f'xoffset={xoff} yoffset={yoff} xadvance={advance} page=0 chnl=0')
    source = re.sub(r'scale[WH]=\d+', lambda m: m[0][:7] + str(side), source)
    source = source.replace('unicode=0', 'unicode=1')
    source = re.sub(r'chars count=\d+', f'chars count={len(ids)+len(extra)}', source)
    last = list(re.finditer(r'(?m)^char .+$', source))[-1].end()
    source = source[:last] + '\n' + '\n'.join(entries) + source[last:]
    if len(re.findall(r'(?m)^char ', source)) != len(ids) + len(extra):
        raise ValueError(f'{fnt} 有重复字形')
    (out / 'fonts').mkdir(exist_ok=True)
    (out / fnt).write_bytes(source.encode('utf8'))
    canvas.save(out / png)
    return [fnt, png]


def generate(root, stage, in_place=False):
    result, chars = translate(root)
    out = root if in_place else stage / 'zh'
    out.mkdir(parents=True, exist_ok=True)
    if hashlib.sha256(safe(root, 'config/cards.onj').read_text('utf8').encode('utf8')).hexdigest() == RC_CARDS:
        chars.update(portable.build_ui(root, out))
    for rel, text in result.items():
        path = safe(out, rel)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode('utf8'))
    changed = list(result)
    for name in FONTS:
        print('正在生成中文字体', name, flush=True)
        changed.extend(expand(root, out, name, chars))
    if not in_place:
        for rel in changed:
            backup = stage / 'original' / rel
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(safe(root, rel), backup)


def build(root, target, check=False):
    root = root.resolve()
    archive = root.is_file() and root.suffix.lower() == '.zip'
    if archive:
        if check:
            portable.unpack(root)
            print('原版压缩包校验通过，未解压或写入。')
            return
    else:
        if (root / 'assets/config/cards.onj').is_file():
            root = (root / 'assets').resolve()
        if not (root / 'config/cards.onj').is_file():
            raise ValueError('请指定 GitHub v1.0 原版 ZIP 或含 config/cards.onj 的资源目录。')
        if check:
            translate(root)
            if hashlib.sha256(safe(root, 'config/cards.onj').read_text('utf8').encode('utf8')).hexdigest() == RC_CARDS:
                portable.build_ui(root, None, check=True)
            print('只检查译文和配置，未读取字体图片，未写入。')
            return
    target = target.resolve()
    if target.exists() or (not archive and target.is_relative_to(root)):
        raise ValueError('请将输出设为游戏资源目录以外、尚不存在的新目录。')
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp) / 'overlay'
        if archive:
            print('正在验证并解压原版到新目录……', flush=True)
            portable.unpack(root, stage)
            generate(stage, stage, in_place=True)
        else:
            generate(root, stage)
        stage.rename(target)
    if archive:
        print('中文副本已生成。启动游戏请双击：', target / 'zh-cn' / 'play.cmd')
    else:
        print('已生成补丁和备份，未更改游戏目录。请按 README 安装。', target)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='生成 .Forty-Five 简中补丁与原版备份')
    parser.add_argument('source', type=Path, nargs='?', help='GitHub v1.0 原版 ZIP 或原版游戏、资源文件夹')
    parser.add_argument('--output', type=Path, default=Path('FortyFive-ZH'), help='新的输出目录')
    parser.add_argument('--check', action='store_true', help='只检查配置和标记，不生成文件')
    args = parser.parse_args()
    if args.source is None and Path(portable.ARCHIVE).is_file():
        args.source = Path(portable.ARCHIVE)
    if args.source is None:
        from tkinter import Tk, filedialog
        window = Tk()
        window.withdraw()
        folder = filedialog.askdirectory(title='选择 .Forty-Five 原版游戏文件夹', mustexist=True)
        window.destroy()
        if not folder:
            parser.exit(0, '已取消，未生成补丁。\n')
        args.source = Path(folder)
    try:
        build(args.source, args.output, args.check)
    except (OSError, ValueError, ImportError) as error:
        parser.exit(1, f'未完成：{error}\n')

