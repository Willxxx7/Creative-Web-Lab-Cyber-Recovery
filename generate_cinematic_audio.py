import math, wave, struct
from pathlib import Path
def generate(path):
    rate=24000
    events=[0,6,12,18,22,26,30,33,37,42,46,46.8,47.6,48.4,49.2,50,51,56]
    data=bytearray()
    for i in range(rate*60):
        t=i/rate
        fade=min(1,t/2,(60-t)/3)
        root=55 if t<22 else 46.25 if t<33 else 55 if t<51 else 65.406
        v=.13*math.sin(math.tau*root*t)+.045*math.sin(math.tau*root*2*t)
        beat=t%0.5
        v+=.09*math.exp(-beat*15)*math.sin(math.tau*65*beat)
        if 22<=t<33:v+=.055*math.sin(math.tau*440*t)*(.5+.5*math.sin(math.tau*2*t))
        if t>=51:v+=.045*math.sin(math.tau*261.626*t)+.035*math.sin(math.tau*329.628*t)
        for e in events:
            dt=t-e
            if 0<=dt<.7:v+=.12*math.exp(-dt*7)*math.sin(math.tau*(660 if e>=46 else 90)*dt)
        data.extend(struct.pack("<h",int(max(-1,min(1,v*fade))*32767)))
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,rate,0,"NONE","not compressed"));w.writeframes(data)
if __name__=="__main__":
    Path("output").mkdir(exist_ok=True)
    generate("output/cinematic.wav")
