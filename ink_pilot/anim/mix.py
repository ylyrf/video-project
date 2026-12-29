"""Synchronized stereo sound design. Source recordings are the original Sound takes."""
from pathlib import Path
import sys,os
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'deps'))
import numpy as np
import soundfile as sf
from scipy import signal
from math import *
from functools import lru_cache
SR=48000
@lru_cache(8)
def stem(name):
    path=ROOT/'sound'/(name+'.flac')
    if not path.is_file():path=path.with_suffix('.wav')
    a,sr=sf.read(path,dtype='float32',always_2d=True)
    if sr!=SR:a=signal.resample_poly(a,SR,sr)
    if a.shape[1]==1:a=np.repeat(a,2,axis=1)
    return a
def stereo(sec):return np.zeros((round(sec*SR),2),'f')
def add(track,start,clip,gain=1,pan=0,fadein=.01,fadeout=.04):
    if not len(clip):return
    i=round(start*SR);l=min(len(clip),len(track)-i)
    if l<=0:return
    v=clip[:l]*np.float32([sqrt(1-pan),sqrt(1+pan)])
    v*=np.float32(gain)
    for r,sec in ((v,fadein),(v[::-1],fadeout)):
        n=min(len(v),round(sec*SR))
        if n>0:r[:n]*=np.linspace(0,1,n,dtype='f')[:,None]
    track[max(i,0):i+l]+=v[max(-i,0):]
def envelope(a,keys):
    idx=np.float32([t*SR for t,x in keys]);levels=np.float32([x for t,x in keys])
    return a*np.interp(np.arange(len(a)),idx,levels).astype('f')[:,None]
def cue(a,name,at,peak,lo,hi,level,pan=0,speed=1):
    data=stem(name)[round(lo*SR):round(hi*SR)]
    if not len(data):return
    if speed!=1:data=signal.resample_poly(data,100,round(100*speed))
    cur=np.max(abs(data))
    if cur>1.e-5:add(a,at-(peak-lo)/speed,data,level/cur,pan,.009,.047)
def polish(track,gain=2.12):
    y=signal.sosfilt(signal.butter(2,43,fs=SR,btype='highpass',output='sos'),track,axis=0).astype('f')
    return np.tanh(gain*y/.96)*.96
def mountain():
    score=stem('remusic')
    amb=stereo(30)
    add(amb,0,envelope(stem('creek'),[(0,.59),(2.92,.6),(4.31,.47),(6.83,.25),(9.6,.085),(11.95,0)]),1,.34,.31,.35)
    add(amb,0,envelope(stem('wind'),[(0,7.6),(9,8.8),(14,9.5),(16,15),(21,13),(23.62,24),(26,31),(29.94,20)]),1,-.08,.16,.73)
    add(amb,16.82,stem('creek')[:SR*7],.115,-.56,.87,1.23)
    # Brief strap movements follow the swinging bag; a soft flop as the belly clears the rock.
    for at,amp,pan,speed in [(.38,.046,-.77,.94),(1.14,.08,-.64,.81),(2.01,.042,-.54,1.08),(3.11,.078,-.48,.92),(3.58,.036,-.42,1.04),(4.19,.025,-.34,1.2),(6.38,.016,-.09,.91),(9.21,.049,-.56,.95),(9.77,.067,-.47,.87),(10.77,.061,-.32,1.01),(12.32,.032,-.24,.82),(13.15,.05,-.11,.96),(13.64,.074,.06,.79),(15.37,.026,.25,.89),(16.45,.047,.26,.88),(17.83,.032,.49,.96),(21.75,.029,.16,1.04),(23.86,.055,.18,.78),(25.32,.031,-.48,.99),(26.45,.031,-.55,.92)]:
        cue(amb,'foley',at,5.29,4.83,5.62,amp,pan,speed)
    for at,level in [(11.06,.088),(12.82,.046),(13.78,.057),(16.7,.045)]:
        cue(amb,'foley',at,2.37,2.04,2.67,level,-.15,.73)
    cue(amb,'foley',14.082,.79,.1,1.32,.275,.22,.90)
    cue(amb,'foley',14.31,11.53,11.20,11.96,.076,.24,1.28)
    cue(amb,'drops',.49,.366,.02,.85,.047,-.53,.82)
    cue(amb,'drops',3.51,2.31,1.94,2.78,.06,-.4,1.15)
    cue(amb,'drops',10.22,.366,.02,.85,.041,.05,.86)
    cue(amb,'drops',20.03,2.31,1.88,2.84,.175,.37,.91)
    cue(amb,'drops',22.79,4.365,4.01,4.99,.24,-.13,.9)
    cue(amb,'drops',23.55,.366,.02,.85,.071,-.14,1.12)
    score=envelope(score,[(0,.96),(2,.89),(8.0,.9),(9.15,.81),(13.7,.95),(14,1.02),(17.25,1.01),(20,.92),(23.99,.9),(24.5,1.02),(29.92,1)])
    dry=amb+score
    return dry
def mix_pilot():
    f=ROOT/'render'/'pilot_mix.wav'
    f.parent.mkdir(parents=True,exist_ok=True)
    sf.write(f,polish(mountain()),SR,subtype='PCM_24')
if __name__=='__main__':mix_pilot()
