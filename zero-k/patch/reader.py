"""Create a static, script-free Chinese campaign reader. SPDX-License-Identifier: GPL-3.0-only"""
from pathlib import Path
from html import escape
import argparse
import json

DATA = Path(__file__).resolve().with_name('codex.zh-CN.json')
ORIGINAL = 'https://github.com/ZeroK-RTS/Chobby/blob/8e0059231abe2ac1804503b2508dae8461c9c995/campaign/sample/codex.lua'
CC = 'https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans'
HEAD = '''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Zero-K · 单人战役档案</title>
<style>
*{box-sizing:border-box}
:root{--bg:#0c141e;--card:#13202e;--strong:#f0f5fc;--dim:#b2c2d3;--rule:#32465b;--blue:#8adccc;--gold:#efbd78;
font:16px/1.68 "Microsoft YaHei UI","PingFang SC","Noto Sans CJK SC","Source Han Sans CN",sans-serif}
body{margin:0;background:var(--bg);color:var(--strong)}
a{color:var(--blue);text-decoration-thickness:1px;text-underline-offset:.22em}
a:hover,summary:hover{color:#fff}
a:focus-visible,summary:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:4px}
main,footer,.mast{width:min(1120px,92vw);margin:auto}
header{background:linear-gradient(100deg,#102639,#173145 70%,#0d2437);border-bottom:1px solid var(--rule)}
.mast{padding:36px 0 34px;position:relative;isolation:isolate;overflow:hidden}
.mast::after{content:"";position:absolute;z-index:-1;right:6%;top:-15%;width:260px;height:260px;border-radius:50%;
background:radial-gradient(circle at 31% 32%,#84ccc7,#40808f 35%,#1c455f 53%,#102338 72%);
box-shadow:0 0 0 1px #87b7c1,0 0 0 20px #1b3c5100,0 0 0 21px #85bdd43f,0 0 0 60px #30577320,0 0 0 61px #8dc7ca36}
.mast::before{content:"";position:absolute;z-index:-1;right:1%;top:30%;width:410px;height:90px;border:1px solid #92bfbf8f;
transform:rotate(-22deg);border-radius:50%}
.eyebrow{color:var(--blue);font-weight:650;letter-spacing:.16em;font-size:.85rem}
h1{font-size:clamp(2rem,4vw,3rem);letter-spacing:.08em;margin:.15em 0 .1em;line-height:1.35}
.mast p{color:#ccdce9;font-size:.94rem;margin:.3rem 0 0}
main{padding:18px 0 34px}
.lead{max-width:50em;margin:0 0 .55rem;color:var(--dim);font-size:.95rem}
.controls{display:flex;gap:.5rem;align-items:center}
input[type=checkbox]{width:1.04rem;height:1.04rem;margin:.2rem .4rem .1rem 0;accent-color:var(--blue);vertical-align:text-bottom}
label{color:var(--gold);font-size:.94rem;cursor:pointer}
nav{display:flex;flex-wrap:wrap;gap:7px 16px;border-block:1px solid var(--rule);margin:1rem 0 1.35rem;padding:.82rem 0;font-size:.94rem}
nav a{white-space:nowrap;text-decoration:none;font-weight:600}
.columns{display:grid;grid-template-columns:260px minmax(0,1fr);gap:38px;align-items:start}
aside{padding-right:18px;border-right:1px solid var(--rule);position:sticky;top:8px;max-height:calc(100vh - 24px);overflow:auto;scrollbar-color:var(--rule) transparent}
h2{font-weight:650;letter-spacing:.045em;line-height:1.4;font-size:1.25rem;margin:0}
.small{font-size:.83rem;color:var(--dim);line-height:1.65}
aside p{margin:.48rem 0 .8rem}
summary{cursor:pointer;list-style:none}
summary::-webkit-details-marker{display:none}
summary::after{content:"＋";font-size:1.15rem;margin-left:auto;color:var(--blue);line-height:1}
details[open]>summary::after{content:"−"}
.letter{border-top:1px solid var(--rule)}
.letter>summary{color:var(--blue);font-weight:bold;display:flex;align-items:center;padding:7px 2px;font-variant-numeric:tabular-nums}
.letter ul{list-style:none;margin:0 0 10px;padding:0}
.letter li{font-size:.89rem;line-height:1.55;padding:.42rem .1rem;overflow-wrap:anywhere}
.letter li+li{border-top:1px dashed #233647}
.pid,.num,.no,.count{font-family:"Cascadia Mono",Consolas,monospace;font-weight:500;font-size:.85rem;letter-spacing:.03em}
.pid{display:inline-block;color:var(--dim);min-width:2em}
.route{display:flex;gap:.3rem .5rem;align-items:center;flex-wrap:wrap;margin:.22rem 0 0 1.95em}
.route a{text-decoration:none;font-size:.86rem;border:1px solid #3c675f;padding:.04rem .35rem;border-radius:4px}
.route a:hover{border-color:var(--blue)}
.route small{color:var(--dim)}
section{margin:0 0 2.1rem;scroll-margin-top:18px}
.row{display:flex;align-items:center;gap:.7rem;margin:0 0 .7rem}
.num{color:var(--blue);letter-spacing:.1em}
.count{color:var(--dim)}
.row .back{margin-left:auto}
.back{font-size:.86rem;text-decoration:none}
.entry{border:1px solid var(--rule);margin-bottom:.43rem;background:var(--card);border-radius:8px;scroll-margin-top:18px}
.entry:target{outline:2px solid var(--gold);outline-offset:1px}
.entry>summary{display:flex;gap:.75rem;align-items:center;padding:.82rem 1rem;min-height:55px}
.no{color:var(--gold);flex:0 0 2.3em}
.brief{display:flex;align-items:baseline;gap:.55rem;min-width:0;flex-wrap:wrap}
.source{font-size:.89rem;color:var(--dim);overflow-wrap:anywhere}
.title{font-size:1rem;font-weight:650}
#reveal:not(:checked)~.columns .entry:not([open]) .title{display:none}
.entry[open]{border-color:#4b7f7a;overflow:hidden}
.entry[open]>summary{background:#18303b}
article{padding:1.1rem clamp(17px,3vw,40px) .75rem}
article h3{font-size:clamp(1.27rem,3vw,1.63rem);line-height:1.4;margin:.12rem 0 .25rem}
article .en{margin:0 0 .8rem;font:1rem/1.5 Georgia,serif;color:var(--blue)}
.origin{padding:0 0 .75rem;border-bottom:1px solid var(--rule);color:var(--dim);font-size:.88rem;overflow-wrap:anywhere}
.body{max-width:41em;font:1.12rem/1.95 "Source Han Serif SC","Noto Serif CJK SC","Songti SC","Microsoft YaHei",serif;letter-spacing:.028em}
.body p{margin:.98em 0;white-space:pre-line;overflow-wrap:anywhere;line-break:strict}
.end{padding-top:.65rem;margin-top:1rem;border-top:1px solid var(--rule);display:flex;justify-content:space-between}
.progress{padding:1rem 1.15rem;border-left:3px solid var(--blue);background:#11202a;margin-bottom:1.65rem}
.progress p{margin:.4rem 0}
.progress strong{font-size:1rem}
.progress a{margin-right:.8rem}
footer{padding:1.2rem 0 2.5rem;border-top:1px solid var(--rule)}
footer p{margin:.3rem 0}
@media(max-width:820px){
 .columns{grid-template-columns:1fr;gap:1rem}aside{position:static;padding:0 0 .6rem;border:0;max-height:none}
 .letters{display:grid;align-items:start;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 1.2rem}
 .mast::after,.mast::before{right:-120px;opacity:.5}.mast p{font-size:.85rem;max-width:70%}.mast{padding:26px 0}
 nav{gap:.42rem .92rem}.entry>summary{padding:.7rem .8rem;gap:.45rem}
 .body{font-size:1.05rem}.row{gap:.5rem}.row .back{font-size:.8rem}
}
@media(max-width:400px){
 .letters{grid-template-columns:1fr}.entry>summary{padding:.7rem}.no{flex-basis:2em}.mast::after{right:-165px}
}
@media print{body,.entry,header{color:#000;background:#fff}a,.origin,.small,.num,.no,.source,.count,.title{color:#222}
aside,nav,.back,.lead,label,input,.progress,summary::after,.mast::after,.mast::before,details:not([open]){display:none}
.columns{display:block}.entry{border:0}.entry[open]>summary{background:#fff}.body{font-size:11pt}}
</style>
</head>
<body id="top">
<header><div class="mast"><div class="eyebrow">ZERO-K　/　单人战役</div><h1>战役档案</h1><p>53 篇档案　·　6 个分类　·　71 颗星球</p></div></header>
<main>
<p class="lead">建议跟随游戏进度阅读。先在游戏的 Codex 中确认已解锁的档案，再按星球或分类查找。标题与正文默认隐藏，点击条目展开。本页不读取存档。</p>
<input id="reveal" type="checkbox"><label for="reveal">显示所有标题（含剧情线索）</label>
'''


def render(data):
    entries = data['entries']
    planets = {int(k): name for k, name in data['planet_names'].items()}
    flex = data['progress_unlocks']
    categories = [s.split('. ', 1)[-1] for s in data['categories']]
    if len(entries) != 53 or len(categories) != 6 or len(planets) != 71:
        raise ValueError('战役档案或星球索引不完整。')

    def order(tag):
        entry = entries[tag]
        area = entry['planets']
        key = 0 if 69 in area else min(area) if area else 3 + flex.index(tag)
        return entry['category'], key, tag

    serial = {key: f'{n:02d}' for n, key in enumerate(sorted(entries, key=order), start=1)}

    def counter(tag):
        return f'<a href="#e{serial[tag]}" aria-label="定位到档案 {serial[tag]}">{serial[tag]}</a>'

    content = [HEAD, '<nav aria-label="档案索引"><a href="#planets">星球索引</a>']
    for i, title in enumerate(categories, 1):
        content.append(f'<a href="#c{i}">{escape(title)}</a>')
    content.append('<a href="#progress">进度解锁</a></nav><div class="columns">')
    content.append('<aside id="planets"><h2>星球索引</h2><p class="small">按英文首字母展开。星球前为内部编号，不代表路线。点击下方档案号定位，再点条目阅读。</p><div class="letters">')
    initials = {}
    for i, name in sorted(planets.items(), key=lambda pair: pair[1]):
        initials.setdefault(name[0].upper(), []).append((i, name))
    for initial, rows in initials.items():
        content.append(f'<details class="letter"><summary>{escape(initial)}</summary><ul>')
        for i, name in rows:
            refs = [counter(tag) for tag in serial if i in entries[tag]['planets']]
            links = ' '.join(refs) or '<small>无固定档案</small>'
            content.append(f'<li><span class="pid">{i:02d}</span><span lang="en">{escape(name)}</span><div class="route">{links}</div></li>')
        content.append('</ul></details>')
    content.append('</div></aside><div>')
    content.append('<div class="progress" id="progress"><strong>随战役进度解锁</strong><p class="small">当已攻克星球数多于已解锁档案数时，游戏会依序补发以下尚未获得的档案。其中后两篇也能作为星球奖励获得。</p>')
    content.append(' '.join(counter(k) for k in flex) + '</div>')
    for i, label in enumerate(categories, 1):
        tags = [k for k in serial if entries[k]['category'] == i]
        content.append(f'<section id="c{i}"><div class="row"><span class="num">{i:02d}</span><h2>{escape(label)}</h2><span class="count">{len(tags)} 篇</span><a href="#top" class="back">回到目录 ↑</a></div>')
        for key in tags:
            item = entries[key]
            code, name = serial[key], escape(item['name'])
            labels = [escape(planets[p]) for p in item['planets']]
            route = '／'.join(labels[:2])
            if len(labels) > 2:
                route += f' 等 {len(labels)} 颗星球'
            if key in flex:
                route += (' · ' if route else '') + '随进度解锁'
            sources = '、'.join(labels)
            origin = ('攻克任一星球即可解锁　' if len(labels) > 1 else '攻克后解锁　') + sources if labels else ''
            if key in flex:
                origin += ('。也可' if origin else '') + '随战役进度解锁'
            content.append(f'<details class="entry" id="e{code}"><summary><span class="no">{code}</span><span class="brief"><span class="title">{name}</span><span class="source">{route}</span></span></summary>')
            content.append(f'<article><h3>{name}</h3><p class="en" lang="en">{escape(item["original_title"])}</p><div class="origin">{origin}</div><div class="body">')
            for para in item['text']:
                content.append(f'<p>{escape(para)}</p>')
            content.append(f'</div><div class="end"><a class="back" href="#e{code}">回到本篇 ↑</a><a class="back" href="#planets">查找其他星球</a></div></article></details>')
        content.append('</section>')
    content.append('</div></div></main>')
    content.append(f'<footer class="small"><p>Zero-K 单人战役 · 非官方简体中文译本　<a href="{ORIGINAL}">原作 ThornEel</a>　原文标注 CC BY-NC-SA，译文按<a href="{CC}">署名—非商业性使用—相同方式共享 4.0</a>提供。</p>')
    content.append('<p>由 menghanerr-star/indie-games-zh-cn 翻译整理。档案编号仅供本页查找。离线页面无外部资源，点击出处及许可链接会访问网络。</p></footer></body></html>')
    return '\n'.join(content) + '\n'


def generate(target):
    page = render(json.loads(DATA.read_text('utf8')))
    with Path(target).open('x', encoding='utf8', newline='\n') as output:
        output.write(page)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='生成 Zero-K 战役档案离线阅读页')
    parser.add_argument('--output', type=Path, default=Path('Zero-K-Codex.html'))
    args = parser.parse_args()
    try:
        generate(args.output)
    except FileExistsError:
        parser.exit(1, '阅读页已存在，未覆盖。请改用新文件名。\n')
    except (OSError, ValueError, KeyError) as err:
        parser.exit(1, f'未完成：{err}\n')
    print(f'已生成 {args.output}，双击即可离线查阅。')
