from PIL import Image, ImageEnhance
import pathlib, random, html
OUT=pathlib.Path.home()/"workspace/github-profile"
FONT={'A':["01110","10001","10001","11111","10001","10001","10001"],'M':["10001","11011","10101","10101","10001","10001","10001"],'I':["01110","00100","00100","00100","00100","00100","01110"],'R':["11110","10001","10001","11110","10100","10010","10001"]}
def esc(s): return html.escape(s)
def build(dark):
    W,H=920,1500
    bg="#0d1117" if dark else "#ffffff"; panel="#161b22" if dark else "#f6f8fa"
    border="#30363d" if dark else "#d0d7de"; text="#e6edf3" if dark else "#1f2328"
    muted="#8b949e" if dark else "#57606a"; empty="#21262d" if dark else "#ebedf0"
    reds=["#5c1414","#8b1e1e","#c62f35","#ff4d4d"]
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    def txt(x,y,s,size=16,fill=None,weight="normal",anchor="start"):
        P.append(f'<text x="{x}" y="{y}" font-family="ui-monospace,Menlo,monospace" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill or text}" text-anchor="{anchor}">{esc(s)}</text>')
    def panel_box(x,y,w,h,title):
        P.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{panel}" stroke="{border}"/>')
        txt(x+22,y+34,title,15,reds[3],"bold")
    # name squares
    cell,gap=17,5; x0,y0=52,44; idx=0
    for li,ch in enumerate("AMIR"):
        for r,row in enumerate(FONT[ch]):
            for c,bit in enumerate(row):
                x=x0+(li*6+c)*(cell+gap); y=y0+r*(cell+gap)
                if bit=="1":
                    d=round(idx*0.025,2); idx+=1
                    P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{empty}">'
                             f'<animate attributeName="fill" values="{empty};{reds[3]};{reds[2]};{reds[3]}" keyTimes="0;0.15;0.5;1" begin="{d}s" dur="4s" repeatCount="indefinite"/></rect>')
                else:
                    P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{empty}" opacity="0.6"/>')
    txt(52,225,"Amir Asadyan",30,text,"bold")
    txt(52,256,"Software developer building Rayvesta",16,muted)
    txt(52,282,"school management platform",16,muted)
    txt(52,308,"Iran · Python · FastAPI · Flutter",15,muted)
    # portrait right
    img=Image.open(OUT.parent/"profile-images/user-profile-reference.jpg").convert("RGB")
    w,h=img.size; s=min(w,h); img=img.crop(((w-s)//2,0,(w+s)//2,s))
    img=ImageEnhance.Brightness(img).enhance(1.9); img=ImageEnhance.Contrast(img).enhance(1.15)
    img=ImageEnhance.Color(img).enhance(1.25); n=30; img=img.resize((n,n)); px=img.load()
    for yy in range(n):
        for xx in range(n):
            r,g,b=px[xx,yy]; d=round((xx+yy)*0.018,2)
            P.append(f'<rect x="{560+xx*11}" y="{36+yy*11}" width="9" height="9" rx="2" fill="rgb({r},{g},{b})" opacity="0">'
                     f'<animate attributeName="opacity" values="0.25;1;1;0.25" keyTimes="0;0.2;0.8;1" begin="{d}s" dur="6s" repeatCount="indefinite"/></rect>')
    # about git log
    panel_box(40,320,840,238,"about  $ git log --graph")
    log=[("a1b2c3d","(HEAD -> main) live online classes: whiteboard, polls, attendance"),
         ("e4f5a6b","parents panel with messenger-bot notifications"),
         ("7c8d9e0","fingerprint staff attendance, panel-only SSO entry"),
         ("f1a2b3c","pyrubikabot published on PyPI"),
         ("4d5e6f7","staging-first deploys, self-hosted git, silent closed ports"),
         ("8a9b0c1","init: software developer, Iran")]
    for i,(sha,msg) in enumerate(log):
        y=392+i*28; txt(66,y,"*",16,reds[3],"bold"); txt(92,y,sha,15,reds[2]); txt(190,y,msg,15)
    # stack
    panel_box(40,582,840,150,"stack  $ ls ~/stack")
    stack=["Python","FastAPI","Flutter","TypeScript","SQLite","PostgreSQL","Linux","Docker"]
    x=66
    for i,sname in enumerate(stack):
        if i in (4,8): x=66
        y=652 if i<4 else (692 if i<8 else 0); bw=190
        if i>=8: continue
        P.append(f'<rect x="{x}" y="{y-24}" width="{bw}" height="36" rx="8" fill="{bg}" stroke="{border}"/>')
        for k in range(3):
            P.append(f'<rect x="{x+10+k*13}" y="{y-13}" width="9" height="9" rx="2" fill="{reds[1+k%3]}"/>')
        txt(x+54,y+2,sname,15)
        x+=bw+16
    # stats + languages
    panel_box(40,756,405,196,"stats")
    stats=[("focus","Rayvesta"),("ships","backend · desktop · Android"),("bots","Rubika · Telegram"),("servers","self-hosted, staging-first")]
    for i,(k,v) in enumerate(stats):
        y=812+i*34; txt(66,y,k,14,muted); txt(150,y,v,14)
    panel_box(475,756,405,196,"languages")
    langs=[("Python",72),("Dart",12),("TypeScript",8),("HTML/CSS",8)]
    for i,(name,pct) in enumerate(langs):
        y=812+i*34; txt(501,y,name,14); 
        P.append(f'<rect x="610" y="{y-12}" width="190" height="12" rx="6" fill="{empty}"/>')
        P.append(f'<rect x="610" y="{y-12}" width="{int(190*pct/100)}" height="12" rx="6" fill="{reds[2]}">'
                 f'<animate attributeName="width" values="0;{int(190*pct/100)};{int(190*pct/100)}" keyTimes="0;0.25;1" begin="{0.3+i*0.15}s" dur="6s" repeatCount="indefinite"/></rect>')
        txt(812,y,f"{pct}%",13,muted)
    # streak heatmap
    panel_box(40,976,840,196,"streak  contributions")
    random.seed(82)
    for cx in range(52):
        for cy in range(7):
            level=random.choices([0,1,2,3,4],weights=[35,25,20,12,8])[0]
            fill=empty if level==0 else reds[level-1]
            d=round(cx*0.03+cy*0.015,2)
            P.append(f'<rect x="{66+cx*15}" y="{1026+cy*15}" width="12" height="12" rx="2" fill="{fill}" opacity="0">'
                     f'<animate attributeName="opacity" values="0;1" begin="{d}s" dur="0.3s" fill="freeze"/></rect>')
    txt(66,1152,"building in public and in production — every square is a shipped day",14,muted)
    # projects
    panel_box(40,1196,840,224,"projects  $ gh repo list --limit 4")
    projects=[("rayvesta","School management platform: teacher app, attendance, panels, online classes","Python · FastAPI · Flutter"),
              ("pyrubikabot","Python library for building Rubika bots, published on PyPI","Python"),
              ("solar-installer","Contract and installation management for solar panel installers","Python · PWA"),
              ("lms-schedule-extractor","Extracts university LMS class schedules","Python")]
    for i,(name,desc,tech) in enumerate(projects):
        y=1252+i*42; txt(66,y,name,16,reds[3],"bold"); txt(300,y,desc,13.5)
        txt(300,y+19,tech,12,muted)
    txt(W//2,1468,"Telegram: t.me/Asadyan",15,muted,"normal","middle")
    P.append('</svg>')
    return "\n".join(P)
for dark,suffix in [(True,"dark"),(False,"light")]:
    (OUT/f"profile-{suffix}.svg").write_text(build(dark))
print("FULL_OK")
