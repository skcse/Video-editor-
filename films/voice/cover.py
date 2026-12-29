"""Which word starts are covered by effects or music? Lowest numbers are the ones to listen to; below about -5 dB is worth a look.
python3 ../voice/cover.py    (run in the film's folder, after sound.py)"""
import sys,re; sys.path.insert(0,'.'); sys.path.insert(1,'../gold')
import numpy as np, subprocess, json, script
from scipy.signal import butter,sosfilt
sr=16000; rd=lambda p: np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar",str(sr),"-"],capture_output=True).stdout,np.float32).astype(float)
v=rd('audio/voice.flac'); m=rd('audio/mix.wav'); n=min(len(v),len(m)); v,m=v[:n],m[:n]
s=butter(4,[250,5000],'band',fs=sr,output='sos'); v,m=sosfilt(s,v),sosfilt(s,m); d=json.load(open('audio/words.json'))['words']
bad=[]
for l in d:
    for (a,b),w in zip(d[l],script.words(int(l))):
        i=int(a*sr); j=i+int(.16*sr); V,M=v[max(0,i-400):j],m[max(0,i-400):j]
        g=(V@M)/max(1e-9,V@V); r=M-g*V; q=10*np.log10((g*g*(V@V)+1e-9)/(r@r+1e-9))
        bad.append((round(q,1),f"{l}:{w[0]}@{a:.2f}"))
bad.sort(); print('lowest voice-over-noise (dB):',bad[:16])
