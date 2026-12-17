import math, wave, struct
from pathlib import Path
def generate(path):
    rate=24000
    events=[0,3,7,12,16,16.8,17.6,18.4,19.2,20,21,26]
    data=bytearray()
    for i in range(rate*30):
        t=i/rate
        fade=min(1,t*4,(30-t)*2)
        v=.12*math.sin(math.tau*55*t)+.05*math.sin(math.tau*82.5*t)
        if t<3: v+=.07*math.sin(math.tau*440*t)*(.5+.5*math.sin(math.tau*2*t))
        for e in events:
            dt=t-e
            if 0<=dt<.6:
                v+=.16*math.exp(-dt*9)*math.sin(math.tau*(660 if e>=16 else 110)*dt)
        data.extend(struct.pack("<h",int(max(-1,min(1,v*fade))*32767)))
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,rate,0,"NONE","not compressed")); w.writeframes(data)
if __name__=="__main__":
    Path("output").mkdir(exist_ok=True)
    generate("output/recovery.wav")
