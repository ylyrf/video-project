"""Rebuild music onset and picture cue tables for this edit.
Use unprocessed, instrumental Sound takes for spectral analysis, not the
finished mix. A transient does not, by itself, imply a metrical downbeat.
"""
from soundtrack import OFFSET,sequence,RAIN_BEATS,HAND_BEATS,CLAPS,RETURNS,TAPS,TIMER,PADDLES,SHUTTER
from mix import SR,ROOT,stem,signal,np
from feature import FPS,SCENES,LENGTHS
import csv

DEST=ROOT/'notes'
SCORES=[(1,4,'dawn'),(5,8,'glide'),(9,12,'lights'),(13,13,'remusic'),(14,16,'home')]
def tc(fr):
    sec,fr=divmod(int(fr),FPS);m,s=divmod(sec,60)
    return f'00:{m:02}:{s:02}:{fr:02}'
def table(name,columns,rows):
    DEST.mkdir(exist_ok=True)
    with (DEST/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.writer(out,lineterminator=chr(10))
        w.writerow(columns);w.writerows(rows)

def onset(y):
    # 16 kHz / 40 ms Hann windows / 10 ms hop, log-compressed positive
    # spectral differences plus a local baseline. Time denotes window centre.
    x=signal.resample_poly(y.mean(axis=1,dtype='f'),1,3)
    windows=np.lib.stride_tricks.sliding_window_view(np.pad(x,(320,320)),640)[::160]
    mag=np.abs(np.fft.rfft(windows*np.hanning(640).astype('f'),axis=-1))[:,2:240]
    d=np.maximum(0,np.diff(np.log1p(mag*10),axis=0,prepend=np.zeros_like(mag[:1]))).mean(axis=1)
    impulse=signal.convolve(d,[.2,.6,.2],mode='same')
    base=signal.medfilt(impulse,61)
    f=np.maximum(0,impulse-base)
    f[:3]=0;f[-3:]=0
    threshold=max(np.percentile(f,91),np.percentile(f,99)*.17)
    pts,_=signal.find_peaks(f,height=threshold,distance=16,prominence=.6*threshold)
    # The peak of a spectral change tends to precede the waveform crest.
    return f,pts

def score_marks():
    cues=[];levels=[]
    for lo,hi,name in SCORES:
        full=stem(name)
        assert len(full)==(OFFSET[hi]-sequence(lo))*SR
        for j in range(lo,hi+1):
            a=sequence(j);label=SCENES[j-1][1];length=LENGTHS[j-1]
            i=SR*(a-sequence(lo));y=full[i:i+SR*length]
            f,peaks=onset(y)
            q=float(f[peaks].max()) if len(peaks) else 1
            for p in peaks:
                secs=a+p/100;frame=round(secs*FPS)
                cues.append((f'{j:02}',label,name,f'{p/100:.2f}',f'{secs:.2f}',frame,tc(frame),round(100*f[p]/q,1)))
            rms=10*np.log10(np.mean(y*y)+1e-12)
            promin=sorted(sorted(peaks,key=lambda p:-f[p])[:4])
            a1=f-f.mean();ac=signal.correlate(a1,a1)[len(f)-1:]
            ac/=max(1.e-8,float(ac[0]))
            # A local pulse estimate is only reported when there is repeatable
            # evidence. Sparse, rubato and sustained passages are left unmarked.
            pk=signal.find_peaks(ac[45:100],distance=4)[0]+45
            key=max(pk,key=lambda p:ac[p],default=0)
            stable=len(peaks)>13 and key and ac[key]>=.19
            levels.append((f'{j:02}',label,name,tc(a*FPS),length,round(float(rms),1),
                          len(peaks),'、'.join(f'{p/100:.2f}' for p in promin),
                          round(6000/key,1) if stable else '',round(float(ac[key]),2) if key else ''))
    table('配乐起音',('站次','地点','音轨','站内秒','全片秒','最近帧','时间码','站内相对强度百分比'),cues)
    table('配乐分析',('站次','地点','音轨','起始时间码','时长秒','原曲均方根dBFS','明显起音数','站内主要起音秒',
                    '局部周期候选BPM','自相关系数'),levels)

def picture_marks():
    events=[]
    def mark(n,description,*times):
        for t in times:
            s=sequence(n)+t;fr=round(s*FPS)
            events.append((f'{n:02}',SCENES[n-1][1],description,round(t,4),round(s,4),fr,tc(fr)))
    mark(1,'帐篷布',1.64);mark(1,'风吹起围巾',7.77,14.33);mark(1,'快门',14.64);mark(1,'拉下围巾',16.76)
    mark(2,'窗铃',10.85);mark(2,'纸袋',11.7,13.45,17.6);mark(2,'掰开面包',18.78)
    mark(3,'试着踩影子',7.82,10.57);mark(3,'追影子',14.16,16.97);mark(3,'水面花瓣',25.09)
    mark(4,'船身晃动',3.72,7.56);mark(4,'鳍尖触水',13.82,17.31);mark(4,'水珠回落',14.65,15.2,15.59,19.49)
    mark(5,'车门和锁扣',1.84,5.49);mark(5,'跳入车厢',3.74)
    mark(6,'脚陷入沙里',5.89);mark(6,'向坡下挪动',7.58,8.52,9.39);mark(6,'扎进沙堆',17.26);mark(6,'抖沙',20.47,21.23)
    mark(7,'帽顶水滴',.68);mark(7,'雨敲芭蕉',*RAIN_BEATS);mark(7,'鳍背回答',*HAND_BEATS);mark(7,'拨开叶子',15.58)
    mark(8,'浪头',2.38,8.41,12.49);mark(8,'坐入水中',13.98);mark(8,'甩水',19.37,19.65,20.04,20.27)
    mark(9,'抬起相机再放下',2.9,4.66);mark(9,'起跳',14.21);mark(9,'落地',15.39)
    mark(10,'拍鳍',*CLAPS);mark(10,'山壁回声',*RETURNS)
    mark(11,'雨刷与舞步的动作点',*TAPS);mark(11,'向橱窗鞠躬',21.63)
    mark(12,'坐在石台上',6.13);mark(12,'移动对齐',10.4,11.62);mark(12,'为小船让路',16.78)
    mark(13,'山脚溪水',.49,3.51);mark(13,'翻过石沿',14.082);mark(13,'松针水滴',20.03,22.79,23.55);mark(13,'峰顶的风',24)
    mark(14,'放下背包',4.12);mark(14,'翻照片',6.81,7.69);mark(14,'按住相机',11.91,13.19);mark(14,'背包滚走',18.67,19.24,19.87,20.33,20.73)
    mark(15,'接住包',2.43);mark(15,'划云',*PADDLES);mark(15,'重新背好',21.48,22.08)
    mark(16,'跳下云',3.61);mark(16,'架相机',7.37);mark(16,'自拍倒数',*TIMER);mark(16,'快门',SHUTTER);mark(16,'放下相机',23.26);mark(16,'流星',24.13)
    table('动作与声音',('站次','地点','动作或音效','站内秒','全片秒','最近帧','时间码'),sorted(events,key=lambda row:row[4]))
if __name__=='__main__':
    score_marks();picture_marks()
