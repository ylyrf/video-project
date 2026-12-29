"""Stereo mix for the feature. Source takes and time ranges are all local.
All cue times below are relative to the first frame of the specified sequence.
Score, room tone and cuts are independent. Atmospheres bridge the picture cuts.
"""
from mix import ROOT,SR,stem,stereo,add,envelope,polish,mountain,np,sf,signal,cue
from feature import LENGTHS
from jungle import HAND_BEATS,RAIN_BEATS
from echoes import CLAPS,RETURNS
from manhattan import TAPS
from dream import PADDLES
from stars import SHUTTER,TIMER
from math import sin,pi
from itertools import accumulate

OFFSET=list(accumulate([0]+LENGTHS))
def sequence(n):return OFFSET[n-1]

class Mix:
    def __init__(self):
        self.track=stereo(OFFSET[-1])
        self.start=0
    def scene(self,n):
        self.start=sequence(n)
    def layer(self,name,at,points,pan=0,edge=(.27,.64),span=(0,None),low=None):
        a=stem(name)
        s,e=span
        a=a[round(s*SR):None if e is None else round(e*SR)]
        if low:
            a=signal.sosfilt(signal.butter(2,low,fs=SR,btype='lowpass',output='sos'),a,axis=0).astype('f')
        a=envelope(a,points)
        add(self.track,self.start+at,a,1,pan,*edge)
    def hit(self,name,at,pk,lo,hi,gain,pan=0,rate=1):
        cue(self.track,name,self.start+at,pk,lo,hi,gain,pan,rate)
    def cloth(self,at,gain=.053,pan=0,speed=1,i=0):
        pk,lo,hi=[(5.31,4.86,5.64),(2.41,2.06,2.73),(3.72,3.36,4.12),(.33,.19,.66),
                  (8.41,7.96,8.75),(9.96,9.17,10.59),(10.76,10.47,11.08)][i]
        self.hit('foley',at,pk,lo,hi,gain,pan,speed)
    def splash(self,at,gain=.11,pan=0,speed=1,kind=0):
        pk,lo,hi=[(.366,.02,.89),(2.31,2.04,2.79),(4.36,4.04,4.96),
                  (1.84,1.63,1.999),(3.38,3.17,3.59),(3.74,3.63,3.95)][kind]
        self.hit('drops',at,pk,lo,hi,gain,pan,speed)
    def bag(self,at,gain,pan=0,rate=1,kind=0):
        pk,lo,hi=[(.78,.05,1.33),(6.89,6.19,7.51),(11.5,11.14,11.98)][kind]
        self.hit('foley',at,pk,lo,hi,gain,pan,rate)
    def shutter(self,at,pan=0):
        self.hit('objects',at,1.2,.66,1.7,.239,pan)
    def beep(self,at,gain=.044,pan=0,rate=1):
        self.hit('objects',at,20.92,20.75,21.12,gain,pan,rate)
    def paper(self,at,gain=.061,pan=0,speed=1,i=0):
        pk,lo,hi=[(8.86,8.59,9.21),(9.54,9.33,10.41),(9.83,9.7,10.19)][i]
        self.hit('objects',at,pk,lo,hi,gain,pan,speed)

def music(m):
    # Leave space for the first and last exposures and for the unanswered beat
    # in the canyon. The lake begins very quietly after the Zhangjiajie cadence.
    m.scene(1)
    m.layer('dawn',0,[(0,1.73),(8.7,1.74),(11.88,1.29),(14.04,1.06),(14.5,.67),
            (15,.68),(16.8,1.03),(22,1.04),(23.81,.81),(33.8,.76),(35.0,.62),
            (36.9,.74),(43.4,.81),(46,.73),(51.5,.78),(56,.84),(60,.77),
            (67,.82),(71.3,.88),(74,1.43),(85,1.45),(91,1.69),(97,1.42)],edge=(.07,.46))
    m.scene(5)
    m.layer('glide',0,[(0,1.3),(4.5,.88),(10,.77),(15,1.14),(21.4,1.26),(24.5,1.19),
            (35,1),(41,1.06),(45,1.22),(49,1.17),(53,.89),(59,.83),(62,.86),
            (65,.88),(68.8,1.03),(72.1,1.35),(83,1.24),(89,1.42)],edge=(.08,.29))
    m.scene(9)
    m.layer('lights',0,[(0,2.64),(3,2.2),(6,1.48),(10,1.82),(13,1.38),(17,1.27),
            (20.54,1.88),(25.75,2.84),(31,3.35),(41,3.11),(46,3.43),(49,3.74),
            (58,2.73),(63,2.35),(68,2.65),(71.59,2.58),(74,3.25),(81,3.21),
            (88,3.81),(92,3.55),(94,2.45)],edge=(.14,.92))
    m.scene(14)
    m.layer('home',0,[(0,3.25),(4,3.37),(9,3.55),(16,3.39),(20,3.07),
            (22,2.91),(24.54,2.12),(31,2.17),(35,2.31),(38.7,1.91),
            (43.3,2.05),(45.5,2.65),(49.4,2.11),(54,1.86),(58,2.05),
            (60.18,1.71),(60.53,1.77),(62,2.81),(66.7,3.41),(69,3.42)],edge=(.16,.97))
    # Reuse the finished short's *pre-master* so that the two versions have the
    # same action sync. It is limited only once, at the very end.
    add(m.track,sequence(13),mountain(),1,0,.075,.13)

def daybreak(m):
    m.scene(1)
    m.layer('wind',0,[(0,6.7),(3,7.5),(7.7,14.9),(9.24,7.4),(12,5.5),(14.5,9.6),
          (17.28,6.8),(22,9.2),(24,3.4),(27,0)],-.12,(.59,.62))
    m.layer('breeze',.91,[(0,7.3),(6,11.2),(10,7.45),(12.02,4.41),(12.91,22),
          (14.45,6.8),(17,3),(21,5),(23,.1)],.36,(1,1),(0,23))
    m.cloth(1.64,.076,-.56,.8,5)
    m.cloth(3.67,.048,-.39,1.08,0)
    m.cloth(7.77,.056,.04,.71,3)
    m.cloth(9.32,.036,.3,.8,1)
    m.cloth(12.78,.051,.12,.92,2)
    m.shutter(14.64,.1)
    m.cloth(14.86,.068,.04,.88,3)
    m.cloth(16.76,.082,-.08,.95,1)
    m.cloth(18.57,.038,.1,1.11)
    m.scene(2)
    m.layer('breeze',-.61,[(0,8),(5,14),(11,6),(14,3),(21,8),(23,5)],-.19,(.8,.95),(0,23.44),2000)
    m.cloth(1.42,.044,-.47,.97)
    m.cloth(5.24,.055,.08,1.11,5)
    m.cloth(10.02,.061,.02,.8,3)
    m.hit('objects',10.85,4.19,3.81,6.16,.103,.47,.93)
    m.paper(11.7,.079,.58,.91,1);m.paper(13.45,.064,.18,.89)
    m.paper(17.6,.07,-.19,.78,2);m.paper(18.78,.112,.04,.83,1)
    m.cloth(20.88,.039,.06,.77,4)
    m.scene(3)
    m.layer('creek',-.56,[(0,.49),(4,.36),(11,.057)],.41,(1.09,1.02),(0,11.85),4200)
    m.layer('wind',-1.36,[(0,8),(6,9),(11,5.4),(16,11),(20,5.9),(27,6)],-.19,(1.32,1.5))
    m.cloth(7.82,.043,-.23,1.15,4);m.cloth(10.57,.046,-.21,1.08,3)
    m.cloth(14.16,.046,-.47,1.03);m.cloth(16.97,.057,.38,1.24,2)
    m.layer('canal',19.2,[(0,2),(2.58,3.3),(4,4),(6,3.5)],-.13,(1,.82),(8,15.32))
    m.splash(25.09,.074,-.23,1.31,2)
    m.scene(4)
    m.layer('canal',-.92,[(0,4.2),(3,6.1),(8,7),(12,3.6),(16,5.1),(19,5.5),
                  (21,4.43),(26,5.32)],.09,(.95,1.22))
    m.layer('creek',11,[(0,.23),(4.1,.32),(6,.26),(8,.43),(11,.095)],.23,(1,.86),(0,11.55),3500)
    m.cloth(3.72,.057,-.2,.77,1);m.cloth(7.56,.045,.14,.75,5)
    for j,(at,v,pan,k) in enumerate([(3.86,.065,.44,3),(7.68,.053,-.12,1),(13.82,.11,.27,2),
              (14.65,.061,.19,0),(15.2,.054,.32,5),(15.59,.051,.26,1),
              (17.31,.084,.1,3),(18.94,.059,-.06,4),(19.49,.074,-.23,2)]):
        m.splash(at,v,pan,.82+.07*(j%4),k)

def play(m):
    m.scene(5)
    m.layer('wind',-1.15,[(0,5),(3,15),(6,3.2),(17,4),(23,10),(25,0)],-.18,(1.1,1),(0,25))
    m.layer('tram',.69,[(0,4.63),(3,6.85),(4.59,7.8),(5.77,9.48),(12,8.7),(17,6.3),(19,5.06)],
             -.02,(.14,1.14))
    m.cloth(3.74,.083,-.07,.87);m.cloth(8.67,.042,.04,.81,5)
    m.cloth(15.62,.042,-.25,.74,1)
    m.scene(6)
    m.layer('breeze',-2.37,[(0,10),(5,14),(10,9),(13,13),(14.2,11.6),(19,18.7),
                 (22.6,7),(25,3)],.19,(1.97,1.16),(0,27.17),4800)
    m.layer('wind',-1,[(0,6.9),(10,5.6),(14,8),(19,11.4),(21,4)],-.22,(1,2.3),(0,24.85),3600)
    m.cloth(5.89,.071,-.27,.65,1)
    for j,t in enumerate([7.58,8.52,9.39]):m.cloth(t,.063,-.15+.12*j,.82+.085*j,[3,1,2][j])
    m.cloth(11.08,.049,-.56,.68,5)
    m.cloth(14.11,.061,.03,.7,2)
    m.bag(17.26,.13,.4,.79)
    m.cloth(17.4,.083,.43,.69,5)
    m.cloth(20.47,.08,.07,1.21,2)
    m.cloth(21.23,.067,.02,1.29,3)
    m.scene(7)
    m.layer('rain',-1.74,[(0,.45),(2,.84),(4,1.02),(7,1.18),(11,1.04),(13,1.24),(15,2.14),
                (17,2.17),(19,1.78),(24,1.46),(26,1.13)],-.11,(1.53,1.94))
    m.layer('creek',11.96,[(0,.14),(3,.4),(6.41,1.05),(9.6,1.33),(11.74,.53)],.31,(1.37,1.22),(0,11.71))
    m.splash(.68,.139,-.23,1.14,1)
    for j,t in enumerate(RAIN_BEATS):
        m.splash(t,.136 if j<4 else .108,(-.29,.35)[j%2],[1.15,.91,1.06,.96][j%4],[0,2,1,3][j%4])
    for j,t in enumerate(HAND_BEATS):
        m.hit('objects',t,12.6,12.41,12.84,.117 if j<4 else .13,-.16+.28*(j%2),1.08+.11*(j%3))
        m.splash(t+.012,.057,.24-.49*(j%2),1.07+.1*(j%2),4 if j%2 else 5)
    m.cloth(15.58,.079,.27,.83,5);m.cloth(16.14,.087,-.27,.97,1)
    m.scene(8)
    # The recorded breakers near 5.2, 12.3, 18.1 and 21.3 seconds take turns
    # with individual close drips. The distant bed is heard before the first cut.
    m.layer('surf',-3.87,[(0,.28),(3.23,.68),(5.14,1.27),(7,1.61),(11,1.94),(13,2.79),
                 (15.45,1.84),(18.24,3.31),(20,1.74),(21.6,2.22),(25.47,1.31),(27,.31)],
                 .03,(2.68,1.98))
    m.cloth(4.4,.041,-.14,.72,1)
    for j,(at,v,k) in enumerate([(2.38,.11,3),(8.41,.118,2),(12.49,.083,4),(13.98,.143,0),
                    (14.16,.074,3),(19.37,.126,0),(19.65,.129,1),(20.04,.121,3),(20.27,.088,5)]):
        m.splash(at,v,(-.32,.27)[j%2],.76+.13*(j%4),k)
    m.bag(13.98,.09,.17,.81,2)

def canyon(m):
    # Mono first reflection on the opposite wall, then a widening, progressively
    # darker fan of shorter paths. Reverb here is made from the same hand sound.
    takes=[(12.6,12.45,12.93),(14.5,14.32,14.83),(17.27,17.13,17.63),(18.69,18.52,19.02)]
    for i,(t,r) in enumerate(zip(CLAPS,RETURNS)):
        pk,l,h=takes[[0,1,2,3,1][i]]
        dry=[.143,.199,.25,.239,.282][i]
        vol=[.07,.117,.168,.182,.195][i]
        m.hit('objects',t,pk,l,h,dry,-.14)
        clap=stem('objects')[round(l*SR):round(h*SR)]
        clap=signal.resample_poly(clap,100,94,axis=0)
        for j,dt in enumerate([0,.034,.082,.165,.222,.317,.439,.563,.702,.879,1.12,1.37]):
            filt=signal.butter(2,4300/(1+j*.43),fs=SR,output='sos')
            a=signal.sosfilt(filt,clap,axis=0).astype('f')
            gain=vol*(1 if j==0 else .343*.78**(j-1))/max(.0001,float(abs(a).max()))
            spread=.61 if j==0 else .65*sin(3.56*j+.82)
            add(m.track,m.start+r-(pk-l)/.94+dt,a,gain,spread,.012,.039)
        # Very short early reflections give the near side a sense of place.
        for j,dt in enumerate([.047,.104,.18]):
            add(m.track,m.start+t-(pk-l)/.94+dt,clap,dry*(.142*.66**j)/abs(clap).max(),.26*(-1)**j)
def lights(m):
    m.scene(9)
    m.layer('breeze',-2.47,[(0,7),(4,12),(10,8),(13,6.1),(15.31,10),(18,7),
           (22,8.5),(26,13.1),(28,16)],-.14,(1.38,1.27),(0,29.68))
    m.layer('canal',-1.57,[(0,3.1),(4,2.61),(11,.84),(16,1.1),(23,1.8),(26,2.79)],-.33,(.82,.91),low=2400)
    m.cloth(2.9,.053,-.19,.94,2);m.cloth(4.66,.046,-.23,.93)
    m.cloth(10.46,.036,-.43,1.12,3);m.cloth(11.83,.05,-.02,.99,5)
    m.cloth(14.21,.055,-.37,.83,2);m.bag(15.39,.133,.16,.77)
    m.cloth(15.62,.061,.18,.85,1)
    m.scene(10)
    m.layer('wind',-3.37,[(0,8.4),(5,10),(9,7.6),(11,6.18),(16,10),(19,10),(22,6.46),
                (25,10.62),(26.83,.1)],.23,(1.56,1.49),(0,26.54))
    m.cloth(1.86,.061,-.33,.88,4)
    canyon(m)
    m.cloth(19.39,.062,-.24,.87,2)
    m.scene(11)
    m.layer('avenue',0,[(0,4.8),(4,4.35),(7.8,2.32),(13,3.2),(16,3.84),(18.64,3.88),
                (19.46,1.56),(20.85,1.09),(21.43,.58),(22.9,.26)],.27,(.61,.7))
    m.layer('rain',-1.96,[(0,.26),(2,.87),(6,1.06),(9,.5),(14.7,.67),(18.12,.72),
              (21,.83),(24,.73),(26,0)],-.27,(1.89,1.92),(0,26.31),5000)
    for i in [0,1,2]:m.splash(2.21+i*.164,.061-i*.009,-.21+i*.1,1.28-.11*i,3+i)
    for i,t in enumerate(TAPS):
        # The roof leaks sporadically, so we hear only some of the visible taps.
        if i in (2,5,7,9,11,14,16,18,19,21):continue
        m.splash(t,.064 if i<10 else .05,.19*sin(1.31*i),1.19-.08*(i%4),[2,4,0,3,5][i%5])
    m.cloth(15.06,.036,-.41,.73,5);m.cloth(18.72,.048,.27,.96,2)
    m.cloth(21.63,.052,-.04,1,4)
    m.scene(12)
    m.layer('surf',-2.5,[(0,.13),(3,.38),(7,.93),(9,1.34),(14,.83),(19,1.33),(23,1.09),
                  (25.83,.21)],-.15,(1.17,1.12),(0,25.84),3300)
    m.layer('breeze',-1.17,[(0,7),(6,10),(12,7),(18,8),(23,11)],.17,(1.22,1.6),(1.5,26))
    m.cloth(2.24,.038,-.27,1.13,0);m.bag(6.13,.098,-.03,.98,2)
    m.cloth(10.4,.067,-.08,.94,1);m.cloth(11.62,.056,.06,1.08,3)
    m.cloth(16.78,.041,-.25,.92,4)
    m.layer('creek',21.16,[(0,.029),(1.71,.44),(2.42,.16)],.34,(1.16,.66),(4.5,7.12),3800)

def home(m):
    m.scene(14)
    m.layer('canal',-1.63,[(0,1.2),(4.24,5.73),(8,3.82),(13,4.54),(18,3.08),(22,.67)],
            .39,(1.4,1.49),(3.4,27.65),4300)
    m.layer('wind',-1.34,[(0,9),(5,4.8),(10,5.5),(13,8.1),(19,6.4),(23,7.1)],-.21,(1.06,2.1),(0,25.4))
    m.cloth(1.09,.038,-.36,.81,2);m.bag(4.12,.171,.12,.89)
    m.cloth(5.6,.069,.06,.83,1)
    for at in (6.81,7.69):
        m.paper(at,.051,.09,1.44,2)
        m.beep(at,.019,.09,.91)
    m.cloth(11.91,.063,.08,.79,1);m.cloth(13.19,.058,.09,.88,2)
    m.bag(15.35,.112,.1,.82,2);m.cloth(16.81,.08,-.32,.61,5)
    for j,t in enumerate([18.67,19.24,19.87,20.33,20.73]):
        m.cloth(t,.059+.004*(j%2),.2+.13*j,.85+.04*j,[2,0,5,4,3][j])
    m.bag(19.64,.082,.31,1.16,2)
    m.scene(15)
    m.layer('breeze',-2.43,[(0,5.71),(4,6),(8,14),(12,6.4),(14.81,11.5),(17,6.5),(21,11),(27,8)],.14,
            (1.4,1.75),(0,27.71),4500)
    m.bag(2.43,.153,-.12,.84,1);m.cloth(3.17,.046,.11,.72,5)
    m.cloth(7.61,.063,.19,.79,4);m.cloth(9.76,.049,-.1,.96,1);m.bag(11.44,.091,-.05,.84)
    for j,t in enumerate(PADDLES):
        m.cloth(t,.046+.013*(j%2),.32*(-1)**j,.73+.07*(j%4),[4,2,1,6][j%4])
    m.cloth(21.48,.094,-.23,.95,0);m.bag(22.08,.103,-.25,1.16,2)
    m.scene(16)
    m.layer('wind',-1.1,[(0,6.8),(5,5.9),(9,5.1),(13,5.43),(15.58,7.61),(17.7,6.02),
            (21.97,8.7),(25.4,12.8),(27.2,9.4),(28.92,0)],-.11,(1,1.31),(0,29.03))
    m.layer('breeze',.86,[(0,5.6),(5,7),(10,5),(12.01,5),(12.93,19.7),(14.37,6.4),
            (16,4),(21,6.73),(24,8.9),(27.1,0)],.24,(1.23,1.22),(0,27.14))
    m.cloth(2.66,.043,-.49,.97,1);m.bag(3.61,.113,-.32,.81,1)
    m.cloth(5.34,.058,-.17,.79,2);m.cloth(6.76,.059,-.14,.78,0)
    m.bag(7.37,.117,-.18,1.19,2)
    for k,t in enumerate(TIMER):
        m.beep(t,.033 if k<2 else .0205,-.34 if k<4 else -.2,1.15)
    m.cloth(9.65,.045,-.24,1.03,1);m.bag(11.94,.098,.15,.84,0)
    m.cloth(14.43,.067,.18,.92,3);m.shutter(SHUTTER,-.18)
    m.cloth(16.11,.064,.08,.87,1);m.cloth(17.29,.048,.08,1.03,2)
    m.cloth(19.39,.067,-.16,.93);m.cloth(21.92,.045,0,.76,4)
    m.cloth(22.76,.068,-.09,.75,5);m.bag(23.26,.074,-.12,.83,2)

def mix_film():
    import time
    start=time.monotonic()
    out=ROOT/'render'/'film_mix.wav'
    out.parent.mkdir(parents=True,exist_ok=True)
    m=Mix()
    for step in (music,daybreak,play,lights,home):
        step(m)
        print(step.__name__,round(time.monotonic()-start,1),'s',flush=True)
    stem.cache_clear()
    y=polish(m.track,2.18)
    y[-int(.36*SR):]*=np.linspace(1,0,int(.36*SR),dtype='f')[:,None]
    assert len(y)==SR*OFFSET[-1] and np.isfinite(y).all()
    with sf.SoundFile(out.with_suffix('.building.wav'),'w',SR,channels=2,subtype='PCM_24') as f:
        f.write(y)
    out.with_suffix('.building.wav').replace(out)
    for k,(u,v) in enumerate(zip(OFFSET,OFFSET[1:]),1):
        a=y[SR*u:SR*v]
        print('%02d  %03d-%03ds  rms %5.1f  max %5.1f dBFS'%(k,u,v,10*np.log10(np.mean(a*a)),20*np.log10(abs(a).max())),flush=True)
    return out
if __name__=='__main__':print(mix_film())
