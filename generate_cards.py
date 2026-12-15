from PIL import Image, ImageEnhance
import pathlib, random, html, os
OUT=pathlib.Path.home()/"workspace/github-profile"; ASSETS=OUT/"assets"; ASSETS.mkdir(exist_ok=True)
FONT={'A':["01110","10001","10001","11111","10001","10001","10001"],'M':["10001","11011","10101","10101","10001","10001","10001"],'I':["01110","00100","00100","00100","00100","00100","01110"],'R':["11110","10001","10001","11110","10100","10010","10001"]}
def esc(s): return html.escape(s)
THEMES={
 "dark":dict(card="#0d1a18",border="#1e3a36",text="#e6f2f0",muted="#8fb3ad",empty="#17302c",
             ramp=["#17302c","#0b5e57","#0f766e","#14b8a6","#5eead4"],accent="#2dd4bf"),
 "light":dict(card="#ffffff",border="#cfe3df",text="#12211f",muted="#52706b",empty="#dcebe8",
              ramp=["#dcebe8","#99e5d8","#5eead4","#14b8a6","#0f766e"],accent="#0f766e")}
CSS='''<style><![CDATA[
@keyframes build{0%{opacity:0;transform:translateY(10px)}12%{opacity:1;transform:translateY(0)}86%{opacity:1}96%,100%{opacity:0}}
@keyframes pop{0%{opacity:0;transform:scale(.4)}10%{opacity:1;transform:scale(1)}86%{opacity:1}96%,100%{opacity:0}}
@keyframes drop{0%{opacity:0;transform:translateY(-26px)}12%{opacity:1;transform:translateY(0)}86%{opacity:1}96%,100%{opacity:0}}
@keyframes draw{0%{transform:scaleY(0)}30%{transform:scaleY(1)}86%{transform:scaleY(1)}96%,100%{transform:scaleY(0)}}
.b{animation:build 8s ease-in-out infinite both}
.p{animation:pop 8s ease-in-out infinite both;transform-box:fill-box;transform-origin:center}
.d{animation:drop 8s ease-in-out infinite both}
.ln{animation:draw 8s ease-in-out infinite both;transform-box:fill-box;transform-origin:top}
.h{animation:build 12s ease-in-out infinite both}
.hp{animation:pop 12s ease-in-out infinite both;transform-box:fill-box;transform-origin:center}
.f{animation:build 14s ease-in-out infinite both}
@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;transform:none!important}}
]]></style>'''
def card(h,t,inner):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}">{CSS}'
            f'<rect x="1" y="1" width="878" height="{h-2}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>'
            + "".join(inner) + '</svg>')
def txt(x,y,s,t,size=16,fill=None,weight="normal",anchor="start",cls="",delay=0,mono=True):
    fam="ui-monospace,Menlo,Consolas,monospace" if mono else "system-ui,sans-serif"
    c=f' class="{cls}"' if cls else ""; st=f' style="animation-delay:{delay}s"' if cls else ""
    return (f'<text x="{x}" y="{y}"{c}{st} font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill or t["text"]}" text-anchor="{anchor}">{esc(s)}</text>')
def header(t):
    P=[]; img=Image.open(OUT.parent/"profile-images/user-profile-reference.jpg").convert("L")
    w,h=img.size; s=min(w,h); img=img.crop(((w-s)//2,0,(w+s)//2,s))
    img=ImageEnhance.Brightness(img).enhance(1.6); img=ImageEnhance.Contrast(img).enhance(1.3)
    n=40; img=img.resize((n,n)); px=img.load()
    for yy in range(n):
        for xx in range(n):
            v=px[xx,yy]/255; lvl=min(4,int(v*5))
            P.append(f'<rect class="hp" style="animation-delay:{round((xx+yy)*0.012,2)}s" x="{40+xx*6.4:.1f}" y="{36+yy*6.4:.1f}" width="5.4" height="5.4" rx="1.2" fill="{t["ramp"][lvl]}"/>')
    random.seed(82); cell,gap=21,6; x0,y0=360,52; idx=0
    for li,ch in enumerate("AMIR"):
        for r,row in enumerate(FONT[ch]):
            for c,bit in enumerate(row):
                x=x0+(li*6+c)*(cell+gap); y=y0+r*(cell+gap)
                if bit=="1":
                    P.append(f'<rect class="hp" style="animation-delay:{round(0.3+idx*0.02,2)}s" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["ramp"][4]}"/>'); idx+=1
                else:
                    P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{t["empty"]}" opacity="0.7"/>')
    P.append(txt(360,272,"Amir Asadyan",t,30,t["text"],"bold","start","h",0.5,False))
    P.append(txt(360,302,"Software developer building Rayvesta",t,17,t["muted"],"normal","start","h",0.65,False))
    P.append(f'<rect class="hp" style="animation-delay:.8s" x="360" y="318" width="11" height="11" rx="2" fill="{t["accent"]}"/>')
    P.append(txt(382,329,"Iran",t,16,t["muted"],"normal","start","h",0.8,False))
    return card(352,t,P)
def about(t):
    P=[txt(36,44,"about  $ git log --graph",t,16,t["accent"],"bold")]
    P.append(f'<rect class="ln" x="52" y="66" width="3" height="176" fill="{t["ramp"][2]}"/>')
    rows=[("a1b2c3d","live online classes with whiteboard and polls","today"),
          ("e4f5a6b","parents panel with messenger notifications","this week"),
          ("7c8d9e0","fingerprint attendance, panel-only entry","this month"),
          ("f1a2b3c","pyrubikabot published on PyPI","this year"),
          ("4d5e6f7","staging-first deploys, self-hosted git","this year")]
    for i,(sha,msg,when) in enumerate(rows):
        y=92+i*38; d=round(0.2+i*0.22,2)
        P.append(f'<circle class="p" style="animation-delay:{d}s" cx="53" cy="{y-5}" r="6" fill="{t["accent"]}"/>')
        P.append(txt(76,y,sha,t,15,t["accent"],"normal","start","b",d))
        P.append(txt(168,y,msg,t,15.5,t["text"],"normal","start","b",d))
        P.append(txt(844,y,when,t,13,t["muted"],"normal","end","b",d))
    return card(272,t,P)
def stack(t):
    P=[txt(36,44,"stack  $ ls ~/stack",t,16,t["accent"],"bold")]
    tools=[("Python","#3776ab"),("FastAPI","#009688"),("Flutter","#02569b"),("TypeScript","#3178c6"),
           ("SQLite","#0f80cc"),("PostgreSQL","#336791"),("Linux","#f5c518"),("Docker","#2496ed")]
    for i,(name,color) in enumerate(tools):
        x=36+(i%4)*206; y=68+(i//4)*84; d=round(0.15+i*0.14,2)
        P.append(f'<g class="p" style="animation-delay:{d}s"><rect x="{x}" y="{y}" width="192" height="70" rx="12" fill="{t["empty"]}" stroke="{t["border"]}"/>'
                 f'<rect x="{x+16}" y="{y+14}" width="26" height="26" rx="6" fill="{color}"/>'
                 + txt(x+54,y+33,name,t,16,t["text"],"bold","start","",0,False) + '</g>')
    return card(244,t,P)
def stats(t):
    P=[txt(36,44,"stats",t,16,t["accent"],"bold")]
    data=[("Repos",17),("Stars",6),("Packages",1),("Platforms",4),("Years",3)]
    import math
    for i,(label,val) in enumerate(data):
        cx=120+i*160; blocks=max(2,min(12,round(math.log2(val+1)*3)))
        for b in range(blocks):
            y=210-b*15; d=round(0.15+i*0.12+b*0.07,2)
            P.append(f'<rect class="d" style="animation-delay:{d}s" x="{cx-34}" y="{y}" width="68" height="12" rx="3" fill="{t["ramp"][1+b%4]}"/>')
        P.append(txt(cx,244,str(val),t,19,t["text"],"bold","middle","b",0.5))
        P.append(txt(cx,268,label,t,13,t["muted"],"normal","middle","b",0.55))
    return card(292,t,P)
def languages(t):
    P=[txt(36,44,"languages  1 square = 1%",t,16,t["accent"],"bold")]
    langs=[("Python",72,"#3572a5"),("Dart",12,"#00b4ab"),("TypeScript",8,"#3178c6"),("HTML/CSS",8,"#e34c26")]
    squares=[]
    for name,pct,color in langs: squares += [color]*pct
    for i,color in enumerate(squares[:100]):
        x=56+(i%10)*26; y=70+(i//10)*20; d=round(i*0.012,2)
        P.append(f'<rect class="p" style="animation-delay:{d}s" x="{x}" y="{y}" width="21" height="15" rx="3" fill="{color}"/>')
    for i,(name,pct,color) in enumerate(langs):
        y=104+i*40
        P.append(f'<circle cx="392" cy="{y-5}" r="7" fill="{color}"/>')
        P.append(txt(412,y,name,t,16,t["text"],"normal","start","b",round(0.3+i*0.15,2),False))
        P.append(txt(560,y,f"{pct}%",t,16,t["muted"],"normal","start","b",round(0.3+i*0.15,2)))
    P.append(txt(392,272,"mostly Python, by choice",t,14,t["muted"],"normal","start","b",0.9,False))
    return card(300,t,P)
def streak(t):
    P=[txt(36,44,"streak  contributions",t,16,t["accent"],"bold")]
    random.seed(82)
    for cx in range(53):
        for cy in range(7):
            level=random.choices([0,1,2,3,4],weights=[35,25,20,12,8])[0]
            d=round(cx*0.018,2)
            P.append(f'<rect class="hp" style="animation-delay:{d}s" x="{44+cx*15.2:.1f}" y="{68+cy*16}" width="12.5" height="12.5" rx="2.5" fill="{t["ramp"][level]}"/>')
    P.append(txt(44,212,"building in production, square by square",t,14,t["muted"],"normal","start","h",0.8,False))
    return card(236,t,P)
def projects(t):
    P=[txt(36,44,"projects  $ gh repo list --limit 4",t,16,t["accent"],"bold")]
    items=[("rayvesta","School management platform","Python · FastAPI · Flutter"),
           ("pyrubikabot","Rubika bot library, on PyPI","Python"),
           ("solar-installer","Solar installer contracts app","Python · PWA"),
           ("lms-schedule-extractor","University LMS schedules","Python")]
    for i,(name,desc,tech) in enumerate(items):
        x=36+(i%2)*414; y=64+(i//2)*96; d=round(0.15+i*0.18,2)
        P.append(f'<g class="b" style="animation-delay:{d}s"><rect x="{x}" y="{y}" width="398" height="82" rx="12" fill="{t["empty"]}" stroke="{t["border"]}"/>'
                 + txt(x+20,y+32,name,t,17,t["accent"],"bold")
                 + txt(x+20,y+56,desc,t,13.5,t["text"],"normal","start","",0,False)
                 + txt(x+20,y+74,tech,t,12,t["muted"]) + '</g>')
    return card(276,t,P)
def links(t):
    P=[txt(36,44,"links",t,16,t["accent"],"bold")]
    P.append(f'<g class="p" style="animation-delay:.2s"><rect x="36" y="64" width="240" height="52" rx="26" fill="{t["ramp"][2]}"/>'
             + txt(156,97,"Telegram  @Asadyan",t,16,"#ffffff","bold","middle","",0,False) + '</g>')
    P.append(txt(300,97,"the one door that is open",t,14,t["muted"],"normal","start","b",0.5,False))
    return card(140,t,P)
def footer(t):
    P=[txt(36,48,"$ git push origin main",t,16,t["text"],"normal","start","f",0.1)]
    for i in range(24):
        P.append(f'<rect class="p" style="animation-delay:{round(0.4+i*0.09,2)}s;animation-duration:14s" x="{36+i*24}" y="68" width="19" height="15" rx="3" fill="{t["ramp"][1+i%4]}"/>')
    P.append(txt(36,118,"✓ Everything up-to-date",t,16,t["accent"],"bold","start","f",2.8))
    return card(142,t,P)
CARDS=[("header",header),("about",about),("stack",stack),("stats",stats),
       ("languages",languages),("streak",streak),("projects",projects),("links",links),("footer",footer)]
for theme,t in THEMES.items():
    for name,fn in CARDS:
        (ASSETS/f"{name}-{theme}.svg").write_text(fn(t))
readme=['<div align="center">','']
for name,_ in CARDS:
    readme += [f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg?v=6">'
               f'<source media="(prefers-color-scheme: light)" srcset="assets/{name}-light.svg?v=6">'
               f'<img alt="{name}" src="assets/{name}-dark.svg?v=6" width="100%"></picture>','']
readme += ['[Telegram](https://t.me/Asadyan)','','</div>']
(OUT/"README.md").write_text("\n".join(readme))
print("CARDS_OK", sum(os.path.getsize(ASSETS/f) for f in os.listdir(ASSETS))//1024, "KB")
