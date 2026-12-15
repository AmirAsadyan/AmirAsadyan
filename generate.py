from PIL import Image, ImageEnhance
import pathlib
OUT=pathlib.Path.home()/"workspace/github-profile"
FONT={
'A':["01110","10001","10001","11111","10001","10001","10001"],
'M':["10001","11011","10101","10101","10001","10001","10001"],
'I':["01110","00100","00100","00100","00100","00100","01110"],
'R':["11110","10001","10001","11110","10100","10010","10001"],
' ':["00000"]*7}
def name_svg(dark):
    word="AMIR"; cell=14; gap=4; cols=len(word)*6-1; rows=7
    w=cols*(cell+gap); h=rows*(cell+gap)+70
    bg="#0d1117" if dark else "#ffffff"; empty="#161b22" if dark else "#ebedf0"
    greens=["#0e4429","#006d32","#26a641","#39d353"]
    sub="#8b949e" if dark else "#57606a"
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    idx=0
    for li,ch in enumerate(word):
        for r,row in enumerate(FONT[ch]):
            for c,bit in enumerate(row):
                x=(li*6+c)*(cell+gap); y=r*(cell+gap)
                if bit=="1":
                    delay=round(idx*0.03,2); idx+=1
                    parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{empty}">'
                                 f'<animate attributeName="fill" values="{empty};{greens[idx%4]};{greens[3]}" '
                                 f'begin="{delay}s" dur="0.6s" fill="freeze"/></rect>')
                else:
                    parts.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{empty}" opacity="0.55"/>')
    parts.append(f'<text x="{w//2}" y="{rows*(cell+gap)+38}" text-anchor="middle" font-family="monospace" '
                 f'font-size="17" fill="{sub}">Amir Asadyan — building Rayvesta</text>')
    parts.append('</svg>')
    return "\n".join(parts)
def portrait_svg(dark):
    img=Image.open(OUT.parent/"profile-images/user-profile-reference.jpg").convert("RGB")
    w,h=img.size; s=min(w,h); img=img.crop(((w-s)//2,0,(w+s)//2,s))
    img=ImageEnhance.Brightness(img).enhance(1.9); img=ImageEnhance.Contrast(img).enhance(1.15)
    img=ImageEnhance.Color(img).enhance(1.25)
    n=36; img=img.resize((n,n)); cell=11; gap=2; w=n*(cell+gap); h=w
    bg="#0d1117" if dark else "#ffffff"
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    px=img.load()
    for y in range(n):
        for x in range(n):
            r,g,b=px[x,y]; delay=round((x+y)*0.02,2)
            parts.append(f'<rect x="{x*(cell+gap)}" y="{y*(cell+gap)}" width="{cell}" height="{cell}" rx="2" '
                         f'fill="rgb({r},{g},{b})" opacity="0">'
                         f'<animate attributeName="opacity" values="0;1" begin="{delay}s" dur="0.4s" fill="freeze"/></rect>')
    parts.append('</svg>')
    return "\n".join(parts)
for dark,suffix in [(True,"dark"),(False,"light")]:
    (OUT/f"name-{suffix}.svg").write_text(name_svg(dark))
    (OUT/f"portrait-{suffix}.svg").write_text(portrait_svg(dark))
print("SVG_OK")

def grid_svg(dark):
    import random
    random.seed(82)
    cols, rows, cell, gap = 52, 7, 11, 3
    w, h = cols*(cell+gap), rows*(cell+gap)
    bg = "#0d1117" if dark else "#ffffff"
    empty = "#161b22" if dark else "#ebedf0"
    greens = ["#0e4429", "#006d32", "#26a641", "#39d353"]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    for x in range(cols):
        for y in range(rows):
            level = random.choices([0,1,2,3,4], weights=[35,25,20,12,8])[0]
            fill = empty if level == 0 else greens[level-1]
            delay = round(x*0.04 + y*0.02, 2)
            parts.append(f'<rect x="{x*(cell+gap)}" y="{y*(cell+gap)}" width="{cell}" height="{cell}" rx="2" '
                         f'fill="{fill}" opacity="0"><animate attributeName="opacity" values="0;1" '
                         f'begin="{delay}s" dur="0.35s" fill="freeze"/></rect>')
    parts.append('</svg>')
    return "\n".join(parts)

for dark, suffix in [(True, "dark"), (False, "light")]:
    (OUT/f"grid-{suffix}.svg").write_text(grid_svg(dark))
print("GRID_OK")
