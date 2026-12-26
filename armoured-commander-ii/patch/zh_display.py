"""中文显示层。只处理显示文本和换行，不更改战役 ID、存档字段或输入键位。"""
from pathlib import Path
import json, os, re, textwrap, warnings
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import tcod.tileset as tiles
from tcod import libtcodpy as tc
warnings.filterwarnings('ignore',category=FutureWarning, module=r'(__main__|xp_loader|zh_display)')
words=json.loads(Path(__file__).with_name('armcom2.zh.json').read_text('utf8'))
months='January February March April May June July August September October November December'.split()
parts=sorted([k for k in words if len(k)>=4 and '{0}' not in k and not k.startswith(('Rank: ', 'Decoration: ', 'Nation: ', 'Ammo: ', 'Tab: ')) and k not in ('Normal','Clear','Your','After','While','None','The')],key=len,reverse=True)
patterns=[(re.compile('(.+?)'.join(map(re.escape,re.split(r'\{\d+\}',k)))),k,
           'Severity: ' if 'and suffer' in k else 'Injury: ' if ' injury' in k else '')
          for k,v in words.items() if '{0}' in k]
# For the contextual entries match literal causes of loss before the generic attacker.
patterns.sort(key=lambda item: -len(re.sub(r'\{\d+\}', '', item[1])) if item[1].startswith('Infantry: ') else 0)
terms=re.compile(r'(?<![a-zA-Z])(?:'+'|'.join(map(re.escape,parts))+r')(?![a-zA-Z])')
infantry={'Riflemen', 'AT Rifle Team', 'HMG Team', 'Flame Thrower Team', 'Motorcycle MG Team'}
dates=re.compile(r'\b('+'|'.join(months)+r') (\d+), (\d{4})\b')
def injury_label(text):
    # Light and Heavy also describe vehicles and weather.
    return words.get('Injury: '+text,words.get(text,text))

def rank_label(nation, original):
    # Some armies use the same rank name for different grades.
    return words.get('Rank: '+nation+' / '+original,original)

def birthday_label(value):
    # Old saves may contain day 00. Keep the source date untouched and
    # show only the known year and month instead of inventing a birthday.
    if not re.fullmatch(r'\d{4}\.\d{2}\.\d{2}', value):
        return value
    yr, mo, day = map(int, value.split('.'))
    return f'（{yr}年{mo}月' + (f'{day}日' if day else '') + '）'

def recovery_time(low, high):
    if low == high:
        return words['{0} days left'].format(high)
    if low == 0:
        return words['Up to {0} days left'].format(high)
    return words['{0}-{1} days'].format(low,high)

def loading_label(weapon):
    # Use the same selection and fallback order as Unit.Attack.
    ammo = weapon.ammo_type
    if ammo is None:
        return words['No ammo loaded']
    if weapon.using_rr and weapon.ready_rack[ammo] > 0:
        return words['Using ready rack']
    if weapon.ammo_stores[ammo] > 0:
        return words['Fallback to stores' if weapon.using_rr else 'Using main stores']
    return words['Selected source empty']

def weapon_label(text):
    # Preserve calibre, range codes and ammunition IDs.
    name,space,ammo=text.rpartition(' ')
    if space and ammo.strip('()') in ('HE','AP','APCR','APDS','Smoke'):
        return words.get(name,name)+space+ammo.replace('Smoke',words['Smoke'])
    return words.get(text,text)

def journal_page(entries, start, room=50):
    # Scroll by whole entries. A wrapped message and its time share one entry.
    # Count actual rows from the end, including the gap between two entries.
    rows = [(time, wrap(text, 44, subsequent_indent=' ') or ['']) for time, text in entries]
    last = len(rows)
    remaining = room + 1
    while last > 0:
        cost = len(rows[last-1][1]) + 1
        if remaining < cost:
            break
        remaining -= cost
        last -= 1
    first = min(max(0, start), last, max(0, len(rows)-1))
    visible = []
    remaining = room + 1
    for time, lines in rows[first:]:
        if remaining <= len(lines):
            break
        visible.append((time, lines))
        remaining -= len(lines) + 1
    return first, visible

@lru_cache(maxsize=4096)
def translate(value):
    if not isinstance(value,str) or not value.strip(): return value
    key=value.strip()
    if key in words: return value.replace(key,words[key])
    if key.startswith(', ') and key[2:] in words:
        return value.replace(key,'、'+words[key[2:]])
    if not re.search(r'[A-Za-z]{2}',key): return value
    value=dates.sub(lambda m:f'{m[3]}年{months.index(m[1])+1}月{m[2]}日',value)
    for pattern,source,prefix in patterns:
        match=pattern.fullmatch(value.strip())
        if match:
            template=words[source]
            # Identify only the casualty in the visible message. Never infer an unspotted unit.
            target=match[2] if ' was transporting ' in source else match[1]
            if target in infantry:
                template=words.get('Infantry: '+source,template)
            fields=[words.get(prefix+item,weapon_label(item)) for item in match.groups()]
            return value.replace(match[0],template.format(*fields))
    value=re.sub(r'日 to$', '日至', value)
    return terms.sub(lambda m:words[m[0]],value)

def wrap(text,width=70,**kwargs):
    # In the 18-cell action feed, break at field boundaries. A calibre and
    # its range code e.g. 37mm(L) must stay together even with a long model.
    if width == 18 and not kwargs and ' attacks ' in text:
        attack = re.fullmatch(r'(.+?) attacks (.+?) with (.+)\.', text)
        if attack and len(translate(text)) > width:
            unit, target, weapon = map(weapon_label, attack.groups())
            feed = words['{0} attacks {1} with {2}.'].format(unit+'\n', target, weapon+'\n')
            return [line for part in feed.splitlines() for line in wrap(part, width)]
    # A skill can carry an extra suffix. Keep it on a line of its own.
    if not kwargs and text.endswith(' (National Skill)') and width>=12:
        return wrap(text.removesuffix(' (National Skill)'),width)+[words['(National Skill)']]
    # Unit descriptions have hand-set line and paragraph breaks for the
    # narrowest panel. Rejoin short lines when a wider menu has room.
    entry=words.get(text.strip(),'')
    if '\n' in entry and not kwargs and width in (18,19) and max(map(len,entry.splitlines()))<=width:
        return entry.splitlines()
    if '\n' in entry and width>=25 and not kwargs:
        lines=[]
        for block in entry.split('\n\n'):
            if lines:lines.append('')
            if len(block.replace('\n',''))<=width:
                lines.append(block.replace('\n',''))
            else:
                lines.extend(block.split('\n'))
        return lines
    text=translate(text)
    if not re.search(r'[\u4e00-\u9fff]',text) or width<4 or kwargs.keys()-{'subsequent_indent'}:
        return textwrap.wrap(text,width,**kwargs)
    # One grid cell per character. Keep punctuation attached across full lines
    # and avoid breaking a short alphanumeric model number in two.
    rest=' '.join(text.split())
    lines=[]
    while rest:
        pad=kwargs.get('subsequent_indent','')[:width-2] if lines else ''
        end=limit=width-len(pad)
        if len(rest)>limit:
            while end>1 and (rest[end] in '。！？，：、）”％%》' or rest[end-1] in '（“《'):
                end-=1
            token=re.search(r'[A-Za-z0-9./()-]+$',rest[:end])
            if token and token.start()>0 and re.match(r'[A-Za-z0-9./()-]',rest[end]):
                start=token.start()
                if rest[start-1] in '（“《':start-=1
                if rest[:start].strip() and end-start<=limit//2:end=start
            # Prefer the end of a sentence. Give a short final clause its own line.
            # Never move a closing quote or punctuation to the next line.
            for split in range(end, end//2, -1):
                if rest[split] in '。！？，：、）”％%》':continue
                if rest[split-1] in '。！？' or (
                        rest[split-1] in '，：' and
                        (len(rest)-end<6 or 16<=width<=19) and len(rest)-split>=4):
                    end=split
                    break
        lines.append(pad+rest[:end].rstrip())
        rest=rest[end:].lstrip()
    return lines

def chinese_font(px):
    pixel=Path(__file__).with_name("IndiePixel16.ttf")
    candidates=[os.environ.get('ARMCOM_CJK'), pixel if px==16 else None,
        Path(os.environ.get('WINDIR',r'C:\Windows'))/'Fonts/msyh.ttc',
        'simhei.ttf','/System/Library/Fonts/PingFang.ttc',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',pixel]
    for name in candidates:
        if not name:continue
        try:return ImageFont.truetype(str(name),px)
        except OSError:pass
    raise RuntimeError('未找到中文字体，请将 ARMCOM_CJK 设为本机中文字体的路径。')

class Display:
    def command_tabs(self, con, menu, selected):
        # Both panels fit four six-cell tabs. Leave a gutter between tabs.
        for title, number, colour in menu:
            x = (number - 1) * 6
            active = number == selected
            name = words.get('Tab: '+title, words[title])
            bg = colour * 0.62 if active else tc.Color(24, 33, 47)
            tc.console_set_default_background(con, bg)
            tc.console_rect(con, x, 2, 5, 1, True, tc.BKGND_SET)
            tc.console_put_char_ex(con, x, 2, str(number), tc.yellow if active else tc.light_azure, bg)
            tc.console_set_default_foreground(con, tc.white if active else tc.lighter_grey)
            self.print(con, x+2, 2, name)
        tc.console_set_default_background(con, tc.black)
        tc.console_set_default_foreground(con, tc.white)

    def travel_option(self, con, y, title, enabled, available=True):
        # Make active, inactive and unavailable distinguishable without colour.
        colour = tc.lighter_green if enabled else tc.lighter_grey
        tc.console_set_default_foreground(con, colour if available else tc.grey)
        self.print(con, 3, y, title)
        state = ('Option on' if enabled else 'Option off') if available else 'Option unavailable'
        self.print_ex(con, 23, y, tc.BKGND_NONE, tc.RIGHT, state)

    def journal(self, con, entries, start):
        first, visible = journal_page(entries, start)
        y = 6
        for time, lines in visible:
            tc.console_set_default_foreground(con, tc.light_azure)
            self.print(con, 2, y, time)
            tc.console_set_default_foreground(con, tc.lighter_grey)
            for line in lines:
                self.print(con, 11, y, line, literal=True)
                y += 1
            y += 1
        tc.console_set_default_foreground(con, tc.light_grey)
        if visible:
            summary = words['Journal: {0} to {1} of {2}'].format(first+1, first+len(visible), len(entries))
            self.print_ex(con, 31, 56, tc.BKGND_NONE, tc.CENTER, summary)
        else:
            self.print_ex(con, 31, 8, tc.BKGND_NONE, tc.CENTER, 'No journal entries')
        return first

    def load(self,path,flags,cols,rows):
        self.sheet=tiles.load_tilesheet(path,cols,rows,range(cols*rows))
        w,h=self.sheet.tile_width,self.sheet.tile_height
        if w<14:
            # Eight pixels are too few for Chinese. Give the small mode 14 px tiles.
            larger=tiles.Tileset(14,14)
            for code in range(cols*rows):
                img=Image.fromarray(self.sheet.get_tile(code)).resize((14,14),Image.Resampling.NEAREST)
                larger.set_tile(code,np.asarray(img))
            self.sheet=larger
            w=h=14
        self.font=chinese_font(16 if h==16 else h-1)
        self.size=w,h
        self.done=set()
        for char in sorted(set('年月日'.join(words.values()))):
            self.glyph(char)
        tiles.set_default(self.sheet)
    def glyph(self,ch):
        # Native tiles below 288 include line drawing, CP850 and Polish letters.
        # Use a private tile for the Chinese name separator instead of overwriting one.
        code=0xe0b7 if ch=='·' else ord(ch)
        if code<288 or ch in self.done:return code
        w,h=self.size
        mask=Image.new('L',(w,h))
        draw=ImageDraw.Draw(mask)
        # Align the complete 16-row bitmap, including the top stroke.
        draw.text((w//2,h//2),ch,font=self.font,fill=255,anchor='mm')
        self.sheet.set_tile(code,np.asarray(mask))
        self.done.add(ch)
        return code
    def print(self,con,x,y,value,*,literal=False):
        self.print_ex(con,x,y,tc.BKGND_DEFAULT,tc.LEFT,value,literal=literal)
    def print_ex(self,con,x,y,flag,align,value,*,literal=False):
        out=value if literal else translate(value)
        if not isinstance(out,str) or out.isascii():
            return tc.console_print_ex(con,int(x),int(y),flag,align,out)
        # Explicitly place one glyph per console cell to avoid East Asian double-width drift.
        for line_no,line in enumerate(out.split('\n')):
            offset=len(line)//2 if align==tc.CENTER else len(line)-1 if align==tc.RIGHT else 0
            for index,char in enumerate(line):
                tc.console_put_char(con,int(x)-offset+index,int(y)+line_no,self.glyph(char),flag)
display=Display()

