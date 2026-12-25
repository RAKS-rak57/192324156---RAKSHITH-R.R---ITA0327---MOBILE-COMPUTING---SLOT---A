import glob, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
try: F=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",18)
except OSError: F=ImageFont.load_default(18)
for f in sorted(glob.glob("task*.py")):
    out=subprocess.run([sys.executable,f],capture_output=True,text=True,check=True).stdout
    open(f"../outputs/{f[:-3]}.txt","w").write(out)
    lines=[f"$ python {f}"]
    for l in out.splitlines():
        while len(l)>110: cut=l.rfind(" ",0,110); lines.append(l[:cut]); l="    "+l[cut+1:]
        lines.append(l)
    w=int(max(F.getlength(l) for l in lines))+40
    im=Image.new("RGB",(w,len(lines)*24+40),"white"); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines): d.text((20,20+i*24),l,font=F,fill="black")
    d.rectangle([0,0,w-1,im.height-1],outline="black",width=2); im.save(f"../screenshots/{f[:-3]}_output.png")
    print("==",f); 
    if "12" in f or "10" in f: print(out)
