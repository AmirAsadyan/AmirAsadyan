from PIL import Image, ImageEnhance
import pathlib, random, html
OUT=pathlib.Path.home()/"workspace/github-profile"
FONT={'A':["01110","10001","10001","11111","10001","10001","10001"],'M':["10001","11011","10101","10101","10001","10001","10001"],'I':["01110","00100","00100","00100","00100","00100","01110"],'R':["11110","10001","10001","11110","10100","10010","10001"]}
def esc(s): return html.escape(s)
def build(dark):
    W,H=880,1240
    bg="#0b1514" if dark else "#f4faf9"; panel="#10201e" if dark else "#ffffff"
    border="#1e3a36" if dark else "#cfe3df"; text="#e6f2f0" if dark else "#12211f"
    muted="#8fb3ad" if dark else "#52706b"; empty="#17302c" if dark else "#dcebe8"
    teals=["#0b5e57","#0f766e","#14b8a6","#5eead4"]
    P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<style><![CDATA[',
       '@keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}',
       '@keyframes wave{0%{transform:translateX(0)}100%{transform:translateX(-220px)}}',
       '@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}',
       '@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}',
       '@keyframes twinkle{0%,100%{opacity:.25}50%{opacity:1}}',
       '.sq{animation:pulse 3.2s ease-in-out infinite}',
       '.panel{animation:rise .8s ease-out both}',
       '.cursor{animation:blink 1.1s steps(1) infinite}',
       '.tw{animation:twinkle 4s ease-in-out infinite}',
       '@media (prefers-reduced-motion:reduce){*{animation:none!important}}',
       ']]></style>',
       f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
       f'<stop offset="0" stop-color="{teals[0]}"/><stop offset=".55" stop-color="{teals[2]}"/>'
       f'<stop offset="1" stop-color="{teals[3]}"/></linearGradient></defs>',
       f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    # animated gradient wave header
    for i,op in enumerate([0.18,0.28,0.4]):
        P.append(f'<g opacity="{op}"><path d="M-220 {26+i*16} Q 110 {2+i*16} 330 {26+i*16} T 770 {26+i*16} T 1210 {26+i*16} '
                 f'V0 H-220 Z" fill="url(#g)"><animateTransform attributeName="transform" type="translate" '
                 f'values="0 0;-440 0" dur="{14+i*4}s" repeatCount="indefinite"/></path></g>')
    def txt(x,y,s,size=16,fill=None,weight="normal",anchor="start",cls=""):
        c=f' class="{cls}"' if cls else ""
        P.append(f'<text x="{x}" y="{y}"{c} font-family="ui-monospace,Menlo,Consolas,monospace" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill or text}" text-anchor="{anchor}">{esc(s)}</text>')
    def panel_box(x,y,w,h,title,delay):
        P.append(f'<g class="panel" style="animation-delay:{delay}s">'
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{panel}" stroke="{border}"/>')
        txt(x+24,y+36,title,16,teals[3] if dark else teals[1],"bold")
    def close_panel(): P.append('</g>')
    # name squares
    cell,gap=18,5; x0,y0=48,72; idx=0
    for li,ch in enumerate("AMIR"):
        for r,row in enumerate(FONT[ch]):
            for c,bit in enumerate(row):
                x=x0+(li*6+c)*(cell+gap); y=y0+r*(cell+gap)
                if bit=="1":
                    P.append(f'<rect class="sq" style="animation-delay:{round(idx*0.06,2)}s" x="{x}" y="{y}" '
                             f'width="{cell}" height="{cell}" rx="4" fill="{teals[2]}"/>'); idx+=1
                else:
                    P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" fill="{empty}" opacity="0.65"/>')
    txt(48,268,"Amir Asadyan",34,text,"bold")
    txt(48,300,"Software developer building Rayvesta",19,muted)
    txt(48,328,"school management, shipped end to end",17,muted)
    txt(48,362,"$ whoami",16,teals[3] if dark else teals[1],"bold")
    P.append(f'<rect class="cursor" x="150" y="346" width="10" height="20" fill="{teals[2]}"/>')
    # portrait
    img=Image.open(OUT.parent/"profile-images/user-profile-reference.jpg").convert("RGB")
    w,h=img.size; s=min(w,h); img=img.crop(((w-s)//2,0,(w+s)//2,s))
    img=ImageEnhance.Brightness(img).enhance(1.9); img=ImageEnhance.Contrast(img).enhance(1.15)
    img=ImageEnhance.Color(img).enhance(1.25); n=26; img=img.resize((n,n)); px=img.load()
    for yy in range(n):
        for xx in range(n):
            r,g,b=px[xx,yy]
            cls=' class="tw"' if (xx+yy)%7==0 else ""
            style=f' style="animation-delay:{round((xx+yy)*0.12,2)}s"' if cls else ""
            P.append(f'<rect{cls}{style} x="{556+xx*11}" y="{64+yy*11}" width="9" height="9" rx="2" fill="rgb({r},{g},{b})"/>')
    # about
    panel_box(40,396,800,222,"about  $ git log --graph",0.1)
    log=[("a1b2c3d","(HEAD -> main) live online classes: whiteboard, polls, attendance"),
         ("e4f5a6b","parents panel with messenger-bot notifications"),
         ("7c8d9e0","fingerprint staff attendance, panel-only SSO entry"),
         ("f1a2b3c","pyrubikabot published on PyPI"),
         ("4d5e6f7","staging-first deploys, self-hosted git, silent closed ports")]
    for i,(sha,msg) in enumerate(log):
        y=464+i*30; txt(68,y,"*",17,teals[2],"bold"); txt(94,y,sha,16,teals[3] if dark else teals[1]); txt(196,y,msg,15.5)
    close_panel()
    # stack
    panel_box(40,642,800,146,"stack  $ ls ~/stack",0.25)
    stack=["Python","FastAPI","Flutter","TypeScript","SQLite","PostgreSQL","Linux","Docker"]
    for i,sname in enumerate(stack):
        x=68+(i%4)*196; y=716+(i//4)*44
        P.append(f'<rect x="{x}" y="{y-26}" width="180" height="38" rx="9" fill="{bg}" stroke="{border}"/>')
        for k in range(3):
            P.append(f'<rect class="sq" style="animation-delay:{round(i*0.2+k*0.15,2)}s" x="{x+12+k*14}" y="{y-14}" width="10" height="10" rx="2" fill="{teals[1+k]}"/>')
        txt(x+60,y+1,sname,16)
    close_panel()
    # heatmap
    panel_box(40,812,800,186,"contributions  every square a shipped day",0.4)
    random.seed(82)
    for cx in range(52):
        for cy in range(7):
            level=random.choices([0,1,2,3,4],weights=[35,25,20,12,8])[0]
            fill=empty if level==0 else teals[level-1]
            cls=' class="tw"' if level>=3 and (cx+cy)%3==0 else ""
            style=f' style="animation-delay:{round(cx*0.08,2)}s"' if cls else ""
            P.append(f'<rect{cls}{style} x="{68+cx*14.6:.1f}" y="{866+cy*15}" width="12" height="12" rx="2" fill="{fill}"/>')
    close_panel()
    # projects
    panel_box(40,1022,800,168,"projects  $ gh repo list --limit 3",0.55)
    projects=[("rayvesta","School management: teacher app, attendance, panels, online classes"),
              ("pyrubikabot","Rubika bot library for Python, on PyPI"),
              ("solar-installer","Contracts and installations for solar panel installers")]
    for i,(name,desc) in enumerate(projects):
        y=1082+i*38; txt(68,y,name,17,teals[3] if dark else teals[1],"bold"); txt(286,y,desc,15)
    close_panel()
    txt(W//2,1224,"Telegram  t.me/Asadyan",16,muted,"normal","middle")
    P.append('</svg>')
    return "\n".join(P)
for dark,suffix in [(True,"dark"),(False,"light")]:
    (OUT/f"profile-{suffix}.svg").write_text(build(dark))
print("V2_OK")
