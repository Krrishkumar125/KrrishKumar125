"""Vector parts shared by the profile's light and dark themes."""
from __future__ import annotations
from base64 import b64encode
from functools import lru_cache
from html import escape
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/profile"
FONTS = ROOT / "scripts/fonts"


@lru_cache(maxsize=64)
def subset_face(mono, chars):
    family = "GeistMono" if mono else "Geist"
    font = TTFont(FONTS / f"{family}-VariableFont_wght.ttf", recalcTimestamp=False)
    opts = subset.Options()
    opts.drop_tables += ["meta"]
    opts.layout_features = ["kern"]
    sub = subset.Subsetter(options=opts)
    sub.populate(text=chars)
    sub.subset(font)
    font.flavor = "woff2"
    stream = BytesIO()
    font.save(stream)
    return b64encode(stream.getvalue()).decode("ascii")


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def pts(coords):
    return " ".join(f"{fmt(x)},{fmt(y)}" for x, y in coords)


class Canvas:
    def __init__(self, w, h, dark, title, radius=22):
        self.w, self.h, self.dark = w, h, dark
        self.title = title
        self.items = []
        self.glyphs = {False: set(" "), True: set(" ")}
        self.paper = "#0a141d" if dark else "#f5f8f8"
        self.ink = "#f2f7f9" if dark else "#10232e"
        self.muted = "#a2b8c9" if dark else "#455f70"
        self.rule = "#233847" if dark else "#cfdee2"
        self.mint = "#60ebce" if dark else "#007561"
        self.fire = "#ff8655" if dark else "#b43c13"
        self.edge = "#314451" if dark else "#ccdcdd"
        self.dust = "#6d889e" if dark else "#668798"
        self.gradient = "#11232e" if dark else "#e4f0ef"
        self.defs = [
            f'<linearGradient id="paper" x1="0" x2="1" y1="0" y2="0.3"><stop stop-color="{self.paper}"/><stop offset="1" stop-color="{self.gradient}"/></linearGradient>',
            f'<clipPath id="cut"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>',
            f'<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="1" fill="{self.dust}" opacity=".35"/></pattern>',
        ]
        self.radius = radius
        self.rect(0,0,w,h,'url(#paper)')

    def add(self, v):
        self.items.append(v)

    def rect(self,x,y,w,h,fill,r=0,extra=""):
        self.add(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{fmt(r)}" fill="{fill}" {extra}/>')

    def text(self,x,y,word,size=20,color=None,weight=500,mono=False,space=0,anchor="start"):
        word = str(word)
        self.glyphs[mono].update(word)
        family = "M" if mono else "G"
        self.add(f'<text x="{fmt(x)}" y="{fmt(y)}" class="{family}" font-size="{size}" font-weight="{weight}" letter-spacing="{space}" text-anchor="{anchor}" fill="{color or self.ink}">{escape(word)}</text>')

    def line(self,coords,color=None,width=1,extra=""):
        self.add(f'<polyline points="{pts(coords)}" stroke="{color or self.rule}" stroke-width="{width}" fill="none" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def poly(self,coords,color,extra=""):
        self.add(f'<polygon points="{pts(coords)}" fill="{color}" {extra}/>')

    def dot(self,x,y,r,color,extra=""):
        self.add(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{r}" fill="{color}" {extra}/>')

    def arrow(self,x,y,size,color=None):
        self.line([(x,y+size),(x+size,y),(x,y)],color or self.ink,2.1)
        self.line([(x+size,y),(x+size,y+size)],color or self.ink,2.1)

    def svg(self):
        css = ['.G{font-family:Geist,Arial,sans-serif}.M{font-family:GeistMono,monospace}',
               '@media(prefers-reduced-motion:no-preference){.pulse{animation:blink 3s ease-in-out infinite}.signal{animation:send 5s linear infinite}}',
               '@keyframes blink{0%,100%{opacity:1}50%{opacity:.35}}@keyframes send{to{stroke-dashoffset:-160}}']
        for mono, chars in self.glyphs.items():
            if len(chars) <= 1:
                continue
            font = subset_face(mono, "".join(sorted(chars)))
            family = "GeistMono" if mono else "Geist"
            css.append(f'@font-face{{font-family:{family};font-weight:100 900;src:url(data:font/woff2;base64,{font}) format("woff2")}}')
        body = "".join(self.items)
        # Let the browser wrap the grid. The transparent gutter keeps the
        # same breathing room even after cards fall onto separate lines.
        pad = 4 if self.w in (400, 266) else 0
        w, h = self.w + 2*pad, self.h + 2*pad
        result = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{-pad} {-pad} {w} {h}" role="img">
<title>{escape(self.title)}</title><defs><style>{''.join(css)}</style>{''.join(self.defs)}</defs>
<g clip-path="url(#cut)">{body}</g>
<rect x=".6" y=".6" width="{self.w-1.2}" height="{self.h-1.2}" fill="none" rx="{self.radius}" stroke="{self.edge}" stroke-width="1.2"/></svg>
"""
        ElementTree.fromstring(result)
        return result


def iso(cx,cy,x,y,z=0):
    return (cx+x-y,cy+(x+y)*.5-z)


def block(c,cx,cy,x,y,w,d,h,z,top,left,right,outline=None):
    # Shallow isometric box, with the two visible faces separate.
    a,b,f,g = [iso(cx,cy,i,j,z+h) for i,j in ((x,y),(x+w,y),(x+w,y+d),(x,y+d))]
    base = lambda point:(point[0],point[1]+h)
    c.poly([g,f,base(f),base(g)],left)
    c.poly([f,b,base(b),base(f)],right)
    c.poly([a,b,f,g],top, f'stroke="{outline}" stroke-width="1"' if outline else '')


def plate(c,x,y,s,h,z,colors):
    block(c,x,y,-s/2,-s/2,s,s,h,z,*colors)


def processor(c):
    # Exploded processor stack. All traces, pins and the pixel K are drawn
    # in the same projected coordinate system as the copper layers.
    x, y = 783, 224
    c.defs.append('<radialGradient id="halo"><stop stop-color="#19dab7" stop-opacity=".2"/><stop offset="1" stop-color="#0dc0a8" stop-opacity="0"/></radialGradient>')
    c.defs.append('<linearGradient id="die" x2=".8" y2=".65"><stop stop-color="#2c5667"/><stop offset="1" stop-color="#112934"/></linearGradient>')
    c.rect(525,0,475,c.h,'url(#dots)')
    c.rect(510,-35,535,429,'url(#halo)')
    for sign in (-1,1):
        for i in range(8):
            x0 = x + sign*(31+14*i)
            y0 = y+59-7*i
            path = [(x0,y0),(x0+sign*63,y0+31.5),(x0+sign*109,y0+8.5),(x0+sign*(225 if sign==1 else 170),y0+(66.5 if sign==1 else 39))]
            c.line(path,c.mint,1.25,'opacity=".32"')
            if i in (1,6):
                c.line(path,c.mint,2.1,'class="signal" stroke-dasharray="17 143"')
            c.dot(*path[2],2.6,c.mint)
        for i in range(4):
            y0=126+i*11
            path=[(x+sign*110,y0),(x+sign*166,y0-28),(x+sign*166,y0-70),(x+sign*255,y0-114.5)]
            c.line(path,c.dust,1.4,'opacity=".55"')
            c.dot(*path[1],2.7,c.fire if i==1 else c.muted)
    # Backplane, bus contacts, orange interposer, milled heat spreader.
    plate(c,x,y+6,149,9,0,('#1e3c49','#112934','#071827','#487383'))
    plate(c,x,y,142,9,2,('#225767','#103c4b','#082530','#6cabae'))
    for i in range(16):
        for side in (False,True):
            a=-66+i*8.5
            x0,y0=(a,67) if side else (67,a)
            block(c,x,y,x0,y0,4 if side else 13,13 if side else 4,3,9,'#91ffe2','#338d89','#53c7b6')
    for lift in [20,48]:
        plate(c,x,y,128,12,lift,('#295061','#183d50','#091d29','#518493'))
        for i in range(20):
            for side in [-1,1]:
                a = 4+i*6.2
                c.line([(x+side*a,y-lift+62-.5*a),(x+side*a,y-lift+55-.5*a)],'#467384',2)
    plate(c,x,y,128,6,35,('#ffb075','#ff6533','#fa4921','#ffa672'))
    plate(c,x,y,121,7,61,('#b0ffe2','#65efce','#16af9f','#d0ffef'))
    plate(c,x,y,135,14,72,('url(#die)','#254653','#132c3b','#79b4bb'))
    for s in [125,104,96]:
        v = [iso(x,y,i,j,86) for i,j in [(-s/2,-s/2),(s/2,-s/2),(s/2,s/2),(-s/2,s/2),(-s/2,-s/2)]]
        c.line(v,'#4f8793',1)
    for side in [-1,1]:
        for i in range(12):
            j=9+i*10
            c.line([(x+side*j,y-20-j*.5),(x+side*(j+4),y-22-j*.5)],'#98f7db' if i%4==0 else '#41717c',2)
    # Monogram is built from individual enamel keys.
    for j,row in enumerate(('1100011','1100110','1101100','1111000','1101100','1100110','1100011')):
        for i,pixel in enumerate(row):
            if pixel=='0':continue
            col=('#aaffea','#3fa69b','#167c7f') if i<2 else ('#ffab79','#e6663a','#cf461d')
            block(c,x,y,i*11-38,j*11-38,10.6,10.6,9,87,*col)
    for dx,dy in [(-115,-86),(0,-28),(113,-86),(0,-143)]:
        c.dot(x+dx,y+dy,3.3,'#0a202f')
        c.dot(x+dx,y+dy,1.55,'#ffbe8b')
    for x0,y0 in [(584,31),(969,31),(584,305),(969,305)]:
        c.line([(x0-5,y0),(x0+5,y0)],c.dust)
        c.line([(x0,y0-5),(x0,y0+5)],c.dust)


def hero(dark):
    c=Canvas(1000,336,dark,"Krrish Kumar • Backend and applied AI engineer")
    processor(c)
    for i in range(3):
        a=46+i*12
        c.poly([(a,56),(a+8,37),(a+15,37),(a+7,56)],c.mint if i<2 else c.fire)
    c.text(103,54,"DELHI NCR  /  INDIA",18,c.muted,570,True,1.3)
    c.text(43,151,"Krrish Kumar",82,c.ink,700,False,-4.6)
    c.rect(517,139,12,12,c.fire,2)
    c.text(47,201,"Backend & applied AI engineer",33,c.ink,500,False,-1.2)
    c.text(48,247,"TypeScript  ·  Node.js  ·  PostgreSQL  ·  Redis",18,c.muted,500,True,-.4)
    c.dot(55,291,10,c.mint,'opacity=".14"')
    c.dot(55,291,5,c.mint,'class="pulse"')
    c.text(73,297,"Open to work",19,c.mint,630)
    c.text(218,297,"/   Co-founder at Parivar AI",19,c.muted,480)
    return c


def activity(dark, stats):
    from datetime import date, timedelta
    from metrics import streak
    days=stats["days"]
    begin=date.fromisoformat(stats["start"])
    end=begin+timedelta(days=364)
    run=streak(days)
    c=Canvas(1000,278,dark,"365 days of GitHub activity")
    c.line([(38,60),(962,60)])
    c.dot(45,34,6,c.mint)
    c.text(65,41,"GITHUB ACTIVITY",19,c.ink,650,True,1)
    c.text(962,41,begin.strftime('%d %b %Y').upper()+'  →  '+end.strftime('%d %b %Y').upper(),18,c.muted,490,True,0,"end")
    x0=39
    active=sum(v>0 for v in days)
    for x,num,lab,offs in [(x0,f"{sum(days):,}","contributions",156),(415,active,"active days",105),(708,f"{run}d","best streak",122)]:

        c.text(x,125,num,min(51,223/len(str(num))) if len(str(num))>5 else 51,c.fire if x==708 else c.ink,650,False,-2.6)
        c.text(x+offs,121,lab,21,c.muted,490)
    for x in [380,675]:
        c.line([(x,87),(x,125)],c.rule,1.5)
    # Bars represent each day, scaled against the busiest day of this year.
    width=920/365
    bottom=229
    peak=max(days) or 1
    record=0
    finish=None
    for i,n in enumerate(days):
        record=record+1 if n>0 else 0
        if record==run:
            finish=i
    for y in [157,191,229]:
        c.line([(39,y),(960,y)],c.rule,1,'stroke-dasharray="3 6"')
    for i,n in enumerate(days):
        day=begin+timedelta(days=i)
        x=40+width*i
        isbest=finish is not None and finish-run<i<=finish
        if day.day==1 and i<352:
            c.text(max(52,min(947,x+27)),257,day.strftime("%b").upper(),16,c.muted,480,True,0,"middle")
        height=2+(72*n/peak) if n>0 else 2
        c.rect(x,bottom-height,1.94,height,c.fire if isbest else c.mint if n else c.dust,.65)

    return c


def project_icon(c,slug,x,y):
    # Small, custom marks keep projects distinguishable without relying on logos.
    teal=('#a4ffde','#42baa6','#177c7e')
    coral=('#ffb68c','#fb7444','#b54924')
    blue=('#b9d4ff','#728df4','#425fbf')
    purple=('#e4caff','#b08be9','#7862c2')
    mint='#6aeacf' if c.dark else '#00806c'
    warm='#ff9769' if c.dark else '#c65721'
    if slug=='parivar':
        plate(c,x,y+18,43,5,0,('#254e58','#122e40','#0c202f','#4e8588'))
        for i,h in enumerate([11,20,30,21,42,30,16]):
            a=(i-3)*5
            block(c,x,y+18,a-2,-a-2,4.7,4.7,h,5,*(coral if i==4 else teal))
    if slug=='retryproof':
        for i,dx in enumerate([-7,0,7]):
            k=x+dx
            shape=[(k-25,y-19-i*2),(k,y-31-i*2),(k+25,y-19-i*2),(k+24,y+3-i*2),(k+18,y+15-i*2),(k,y+31-i*2),(k-18,y+20-i*2),(k-24,y+10-i*2)]
            c.poly(shape,['#984226','#ffa672','#1a3440'][i],f'stroke="{warm}" stroke-width="1.6"')
        c.line([(x-6,y-5),(x+3,y+4),(x+21,y-15)],'#91ffdd',5)
    if slug=='panna':
        for j in [6,3,0]:
            for side in [1,-1]:
                k=x+side*34
                c.poly([(x,y-13+j),(k,y-27+j),(k,y+11+j),(x,y+27+j)],('#243756' if j else '#cedeFF' if side<0 else '#94b4ee'), 'stroke="#6287ce" stroke-width="1"')
        for side in (-1,1):
            for line in range(4):
                dy=7*line
                c.line([(x+side*7,y-6+dy),(x+side*(22 if line==3 else 27),y-14+dy)],'#365185',2)
        c.poly([(x+17,y-20),(x+25,y-24),(x+25,y-8),(x+21,y-10),(x+17,y-4)],'#ff8458')
    if slug=='munshi':
        for k in range(3):
            plate(c,x-6*k+6,y+17-k*13,34,7,0,coral if k<2 else teal)
        for i in range(3):
            a=10*i
            c.line([(x-25+a,y-12+a/2),(x-8+a,y-20+a/2)],'#19676c',2.2)
    if slug=='clipwake':
        for i in range(3):
            k=x-10+i*9
            j=y+5-i*5
            c.poly([(k-24,j-27),(k+24,j-18),(k+24,j+28),(k-24,j+19)],
                   ['#402865','#8961cc','#ba97fc'][i], 'stroke="#d6b9ff" stroke-width="1.3"')
        c.poly([(x,y-15),(x+18,y-1),(x,y+7)],'#31205c')
    if slug=='sprucefolio':
        plate(c,x,y+24,32,4,0,('#3e6254','#284d49','#193944'))
        block(c,x,y+20,-4,-4,8,8,16,0,*coral)
        for i,s in enumerate([31,23,16]):
            a=y+13-i*14
            c.poly([(x-s,a),(x,a-36),(x,a+14)],'#9ef6d0')
            c.poly([(x+s,a),(x,a-36),(x,a+14)],'#1fae90')
            c.poly([(x-s,a),(x,a+14),(x,a+19),(x-s,a+4)],'#358777')
            c.poly([(x+s,a),(x,a+14),(x,a+19),(x+s,a+4)],'#21685a')


def project(dark,slug,info):
    name,a,b,tech,link=info
    c=Canvas(400,161,dark,name+' — '+a+' '+b,15)
    c.rect(286,0,114,125,'url(#dots)')
    project_icon(c,slug,345,53)
    c.text(22,40,name,27,c.ink,665,False,-1)
    c.text(22,70,a,16.2,c.muted,475,False,-.18)
    c.text(22,91,b,16.2,c.muted,475,False,-.18)
    c.line([(22,112),(378,112)])
    c.text(22,141,tech,13.4,c.mint,540,True,-.15)
    c.arrow(362,128,12,c.mint)
    return c


def merge_chart(dark,counts):
    c=Canvas(1000,252,dark,"External pull requests and a maintainer benchmark")
    c.text(36,45,"MERGED UPSTREAM",19,c.mint,650,True,1)
    c.text(36,117,str(counts['merged']),min(64,134/len(str(counts['merged']))),c.ink,675,False,-3)
    c.text(127,111,"pull requests",22,c.muted,540)
    c.text(36,172,str(counts['repos']),42,c.ink,635,False,-1.25)
    c.text(110,169,"repositories",21,c.muted,540)
    c.line([(337,29),(337,220)],c.rule,1.35)
    # Theme-aware commit graph in the lower left corner.
    c.line([(40,209),(283,209)],c.mint,2)
    c.line([(77,209),(93,193),(149,193),(165,209)],c.fire,2)
    for x in (45,76,165,219,283):
        c.dot(x,209,5,c.mint)
    c.dot(120,193,5,c.fire)
    c.text(375,46,"DataContract CLI",27,c.ink,645,False,-.7)
    c.text(614,45,"#1863",20,c.mint,600,True)
    c.arrow(937,28,16,c.mint)
    c.text(375,80,"Maintainer test  ·  1 MAX rule  ·  1M rows  ×  50 columns",18,c.muted,500)
    for i,(name,time,mem,n,col) in enumerate([
        ('Baseline','10.2 s','970 MB',10.2,c.dust),
        ('My PR','1.2 s','211 MB',1.2,c.mint),
        ('With pushdown','0.5 s','208 MB',.5,c.fire),
    ]):
        y=119+i*46
        c.text(375,y+4,name,19,c.ink,530)
        c.rect(542,y-9,180,9,c.rule,4.5)
        c.rect(542,y-9,180*n/10.2,9,col,4.5)
        c.text(808,y+3,time,19,c.ink,550,True,0,"end")
        c.text(957,y+3,mem,19,c.muted,540,True,0,"end")
    return c


def timeline(dark):
    c=Canvas(1000,354,dark,"Krrish Kumar • career and open-source timeline")
    events=[
        ("2022–26","AKGEC","Computer science & engineering",0),
        ("Oct 2025","Rablo","Backend intern  ·  APIs and access control",1),
        ("Dec 2025","Parivar AI","Co-founder  ·  LiveKit, pgvector and voice AI",2),
        ("Oct 2026","MikroORM","First public upstream merge  ·  #8527",0),
        ("Dec 2026","Retryproof","Built an MCP gateway and crash lab",1),
    ]
    cols=[c.mint,c.fire,("#adadff" if dark else "#685cb6")]
    def xy(row,branch):
        return 45+branch*33,54+61*row
    c.line([xy(0,0),xy(4,0)],cols[0],2.5)
    c.line([xy(0,0),(45,75),(78,101),xy(1,1),(78,137),(45,163)],cols[1],2.5)
    c.line([(45,122),(45,133),(111,170),xy(2,2),(111,206),(45,245)],cols[2],2.5)
    c.line([(45,237),(45,255),(78,281),xy(4,1)],cols[1],2.5)
    for i,(year,name,detail,branch) in enumerate(events):
        x,y=xy(i,branch)
        if i: c.line([(153,y-30),(960,y-30)],c.rule)
        c.dot(x,y,10,c.paper,f'stroke="{cols[branch]}" stroke-width="2.7"')
        c.dot(x,y,4,cols[branch])
        c.text(153,y+7,year.upper(),20,c.muted,550,True,-.2)
        c.text(313,y+8,name,25,c.ink,640,False,-.65)
        c.text(514,y+7,detail,20.5,c.muted,485,False,-.25)
    return c


def package(dark, name, purpose, values):
    c=Canvas(266,110,dark,name+" • "+purpose,13)
    c.text(15,28,name,min(16.6,396/len(name)),c.ink,660,True,-.45)
    c.text(15,51,purpose,13.7,c.muted,485,False,-.18)
    # Daily download bars in chronological order. Height is relative to
    # this package's busiest day, so a small package also stays legible.
    peak=max(values) or 1
    for i,value in enumerate(values):
        h=max(1,29*value/peak)
        c.rect(15+4.55*i,93-h,3.1,h,c.fire if value==peak else c.mint,1)
    c.line([(168,68),(168,94)],c.rule)
    c.line([(185,76),(185,88),(181,84)],c.muted,1.6)
    c.line([(185,88),(189,84)],c.muted,1.6)
    total=f"{sum(values):,}"
    c.text(250,89,total,min(19,91/len(total)),c.ink,625,False,-.45,"end")
    return c


def compact(slug, dark, data):
    """Reflow the wide panels for a phone, keeping labels readable."""
    from datetime import date, timedelta
    from metrics import streak
    if slug == "intro":
        c=Canvas(480,235,dark,"Krrish Kumar • Backend and applied AI engineer",17)
        c.defs.append('<clipPath id="chip"><rect x="314" y="0" width="166" height="142"/></clipPath>')
        c.add('<g clip-path="url(#chip)"><g transform="translate(68 0) scale(.42)">')
        processor(c)
        c.add('</g></g>')
        c.text(21,34,"DELHI NCR  /  INDIA",14,c.mint,600,True,.7)
        c.text(19,88,"Krrish Kumar",46,c.ink,710,False,-2.45)
        c.rect(285,81,7,7,c.fire,1)
        c.text(21,123,"Backend & applied AI engineer",21,c.ink,530,False,-.65)
        c.line([(21,142),(459,142)])
        c.text(21,172,"TypeScript · Node.js · PostgreSQL · Redis",17,c.muted,500,True,-.3)
        c.dot(27,204,5,c.mint,'class="pulse"')
        c.text(41,210,"Open to work",17,c.mint,650)
        c.text(165,210,"/  Co-founder at Parivar AI",17,c.muted,505)
        return c
    if slug == "activity":
        c=Canvas(480,214,dark,"My last 365 days on GitHub",17)
        days=data["github"]["days"]
        start=date.fromisoformat(data["github"]["start"])
        end=start+timedelta(days=364)
        c.text(19,30,"GITHUB ACTIVITY",15,c.ink,650,True,.4)
        c.text(461,30,f"{start:%d %b %Y} → {end:%d %b %Y}",14,c.muted,510,True,0,"end")
        c.line([(19,47),(461,47)])
        best=streak(days)
        for i,(v,label) in enumerate([(f"{sum(days):,}","contributions"),(sum(bool(d) for d in days),"active days"),(f"{best}d","best streak")]):
            x=87+153*i
            c.text(x,92,v,min(40,214/len(str(v))),c.fire if i==2 else c.ink,650,False,-1.35,"middle")
            c.text(x,116,label,17,c.muted,510,False,0,"middle")
        run=last=0
        for i,n in enumerate(days):
            run=run+1 if n else 0
            if run==best: last=i
        peak=max(days) or 1
        for i,n in enumerate(days):
            h=2+56*n/peak
            c.rect(20+i*440/365,193-h,1.03,h,c.fire if last-best<i<=last else c.mint if n else c.dust,.3)
        return c
    if slug == "merges":
        c=Canvas(480,270,dark,"Merged PRs and DataContract CLI #1863",17)
        pulls=data["pulls"]
        c.text(20,36,f'{pulls["merged"]} merged PRs  ·  {pulls["repos"]} repositories',22,c.mint,640,False,-.5)
        c.arrow(440,21,14,c.mint)
        c.line([(20,56),(460,56)])
        c.text(20,88,"DataContract CLI  #1863",22,c.ink,660,False,-.35)
        c.text(20,114,"Maintainer test  ·  1 MAX rule  ·  1M rows × 50 columns",16.5,c.muted,480,False,-.1)
        for i,(name,t,mem,n,col) in enumerate([
            ('Baseline','10.2 s','970 MB',10.2,c.dust),
            ('My PR','1.2 s','211 MB',1.2,c.mint),
            ('With pushdown','0.5 s','208 MB',.5,c.fire),
        ]):
            y=154+41*i
            c.text(20,y,name,17,c.ink,550)
            c.rect(156,y-11,113,8,c.rule,4)
            c.rect(156,y-11,113*n/10.2,8,col,4)
            c.text(355,y,t,17,c.ink,560,True,0,"end")
            c.text(459,y,mem,17,c.muted,560,True,0,"end")
        return c
    if slug != "timeline":
        raise ValueError("Unknown panel")
    c=Canvas(480,363,dark,"Education, work and open source",17)
    lilac="#adadff" if dark else "#685cb6"
    c.line([(25,34),(25,311)],c.mint,2.3)
    c.line([(25,66),(48,86),(48,112),(25,130)],c.fire,2.3)
    c.line([(25,136),(48,157),(48,181),(25,203)],lilac,2.3)
    c.line([(25,270),(48,291),(48,306)],c.fire,2.3)
    for i,(date_label,place,note,x,color) in enumerate([
        ("2022–26","AKGEC","B.Tech in computer science and engineering",25,c.mint),
        ("OCT 2025","Rablo","Backend intern  ·  APIs and access control",48,c.fire),
        ("DEC 2025","Parivar AI","Co-founder  ·  Voice AI, LiveKit and pgvector",48,lilac),
        ("OCT 2026","MikroORM","First public upstream merge  ·  #8527",25,c.mint),
        ("DEC 2026","Retryproof","Built an MCP gateway and crash lab",48,c.fire),
    ]):
        y=34+68*i
        if i: c.line([(73,y-22),(457,y-22)])
        c.dot(x,y,8,c.paper,f'stroke="{color}" stroke-width="2.5"')
        c.dot(x,y,3.5,color)
        c.text(73,y+6,place,21,c.ink,665,False,-.4)
        c.text(457,y+5,date_label,16,c.muted,550,True,0,"end")
        c.text(73,y+30,note,16.8,c.muted,490,False,-.2)
    return c
