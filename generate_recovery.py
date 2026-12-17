import argparse, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CHECKS = ["NETWORK CONNECTIVITY", "FIREWALL PROTECTION", "DATABASE INTEGRITY", "ENDPOINT SECURITY", "AUTHENTICATION", "SYSTEM INTEGRITY"]
def stage(t):
    return sum(t >= x for x in (3,7,12,16,21,26))
def render(t):
    s=stage(t)
    color=["#ff4055","#ffad32","#ffbf45","#38bdf8","#2dd4bf","#4ade80","#4ade80"][s]
    titles=["LOCKDOWN CONFIRMED","SYSTEM DIAGNOSTICS INITIATED","SYSTEM REPAIR IN PROGRESS","RESOLUTION PROTOCOL ACTIVATED","SYSTEM INTEGRITY VERIFICATION","ALL SYSTEMS BACK ONLINE","SYSTEM RECOVERY COMPLETE"]
    im=Image.new("RGB",(1920,1080),"#060d18")
    d=ImageDraw.Draw(im)
    def font(n):
        for p in ("C:/Windows/Fonts/consola.ttf","DejaVuSansMono.ttf"):
            try: return ImageFont.truetype(p,n)
            except OSError: pass
        return ImageFont.load_default(size=n)
    def txt(x,y,v,n=28,c=color,anchor=None):
        d.text((x,y),v,font=font(n),fill=c,anchor=anchor)
    for x in range(0,1920,80): d.line((x,0,x,1080),fill="#102333")
    for y in range(0,1080,80): d.line((0,y,1920,y),fill="#102333")
    d.rectangle((48,48,1872,1032),outline=color,width=2)
    txt(80,80,"CREATIVE WEB LAB // RECOVERY OPERATIONS",30)
    txt(1840,80,f"T+{t:05.2f}s",30,anchor="ra")
    txt(960,170,titles[s],54,anchor="mm")
    cx,cy=540,550
    for r in (110,160,210,260):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline="#254050",width=2)
    for i in range(12):
        a=t*1.2+i*math.tau/12
        d.line((cx+230*math.cos(a),cy+230*math.sin(a),cx+260*math.cos(a),cy+260*math.sin(a)),fill=color,width=7)
    progress=max(0,min(1,(t-7)/5))
    d.arc((cx-190,cy-190,cx+190,cy+190),-90,-90+360*progress,fill=color,width=14)
    if s>=5:
        d.line([(440,550),(510,620),(650,470)],fill=color,width=24,joint="curve")
    else: txt(cx,cy,f"{int(progress*100):03d}%",76,anchor="mm")
    for i,name in enumerate(CHECKS):
        y=300+i*85
        passed=t>=16+i*.8
        status="PASS" if passed else ("ISOLATED" if s==0 else "VERIFYING" if s>=3 else "REPAIRING")
        c="#4ade80" if passed else color
        txt(940,y,name,29,"#c5d6e5")
        txt(1800,y,status,29,c,"ra")
        d.rectangle((940,y+42,1800,y+50),fill="#203445")
        p=1 if passed else max(0,min(.95,(t-3-i*.3)/13))
        d.rectangle((940,y+42,940+860*p,y+50),fill=c)
    msg=["NETWORK ISOLATED // ACCESS DENIED","SCANNING SIMULATED COMPONENTS","RECONSTRUCTING DATA // RESTORING SERVICES","THREAT CONTAINED // RESTORATION ACTIVE","VERIFYING ALL SIX SUBSYSTEMS","ACCESS RESTORED // ALL CHECKS PASSED","RESOLUTION SUCCESSFUL // ACCESS RESTORED"][s]
    txt(960,910,msg,30,anchor="mm")
    txt(960,990,"TRAINING SIMULATION / NO LIVE INCIDENT",24,"#a0b4c5","mm")
    glow=im.filter(ImageFilter.GaussianBlur(8))
    return Image.blend(im,glow,.12)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output",default="output/frames")
    p.add_argument("--preview",action="store_true")
    a=p.parse_args()
    out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    for i in ([0,96,216,336,456,576,672] if a.preview else range(720)):
        render(i/24).save(out/f"source.{i+1:04d}.png")
        if i%48==0: print(f"Frame {i+1}/720",flush=True)
