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
parts=sorted([k for k in words if len(k)>=4 and '{0}' not in k and k not in ('Normal','Clear','Your','After','While','None','The')],key=len,reverse=True)
patterns=[(re.compile('(.+?)'.join(map(re.escape,re.split(r'\{\d+\}',k)))),v,
           'Severity: ' if 'and suffer' in k else 'Injury: ' if ' injury' in k else '')
          for k,v in words.items() if '{0}' in k]
terms=re.compile(r'(?<![a-zA-Z])(?:'+'|'.join(map(re.escape,parts))+r')(?![a-zA-Z])')
dates=re.compile(r'\b('+'|'.join(months)+r') (\d+), (\d{4})\b')
def injury_label(text):
    # Light and Heavy also describe vehicles and weather.
    return words.get('Injury: '+text,words.get(text,text))

def weapon_label(text):
    # Preserve calibre, range codes and ammunition IDs.
    name,space,ammo=text.rpartition(' ')
    if space and ammo.strip('()') in ('HE','AP','APCR','APDS','Smoke'):
        return words.get(name,name)+space+ammo.replace('Smoke',words['Smoke'])
    return words.get(text,text)

@lru_cache(maxsize=4096)
def translate(value):
    if not isinstance(value,str) or not value.strip(): return value
    key=value.strip()
    if key in words: return value.replace(key,words[key])
    if key.startswith(', ') and key[2:] in words:
        return value.replace(key,'、'+words[key[2:]])
    if not re.search(r'[A-Za-z]{2}',key): return value
    value=dates.sub(lambda m:f'{m[3]}年{months.index(m[1])+1}月{m[2]}日',value)
    for pattern,template,prefix in patterns:
        match=pattern.fullmatch(value.strip())
        if match:
            fields=[words.get(prefix+item,weapon_label(item)) for item in match.groups()]
            return value.replace(match[0],template.format(*fields))
    value=re.sub(r'日 to$', '日至', value)
    return terms.sub(lambda m:words[m[0]],value)

def wrap(text,width=70,**kwargs):
    # Unit descriptions have hand-set line and paragraph breaks for the
    # narrowest panel. Rejoin short lines when a wider menu has room.
    entry=words.get(text.strip(),'')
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
            token=re.search(r'[A-Za-z0-9./-]+$',rest[:end])
            if token and token.start()>0 and re.match(r'[A-Za-z0-9./-]',rest[end]):
                start=token.start()
                if rest[start-1] in '（“《':start-=1
                if rest[:start].strip() and end-start<=limit//2:end=start
            # A short last line reads better when the whole clause moves together.
            if len(rest)-end<6:
                for split in range(end, max(end//2,len(rest)-limit-1), -1):
                    if rest[split-1] in '，。！？：' and len(rest)-split>=4:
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
        if ord(ch)<288 or ch in self.done:return
        w,h=self.size
        mask=Image.new('L',(w,h))
        draw=ImageDraw.Draw(mask)
        draw.text((w//2,h//2-1),ch,font=self.font,fill=255,anchor='mm')
        self.sheet.set_tile(ord(ch),np.asarray(mask))
        self.done.add(ch)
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
                self.glyph(char)
                tc.console_put_char(con,int(x)-offset+index,int(y)+line_no,ord(char),flag)
display=Display()

