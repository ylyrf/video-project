"""06. Push over the edge, sink, scoot and finally ride a long arc."""
from travel import *
RIDGE=[(-170,287),(0,295),(102,305),(232,331),(398,385),(578,455),(749,540),(947,612),(1126,666),(1324,694),(1480,693),(1704,661)]
def ridge(x):return curve(x,RIDGE)
def fall(x):return ridge(x)+beat(x,200,11,390,54,527,74,827,79,1066,64,1268,96,1375,100)
def groundmask(c,t):
    roll=91*smooth(4.27,4.92,t)
    return poly([(u,ridge(u)-1+roll*exp(-((u-264)/188)**4)) for u in range(0,1678,8)]+[(1680,1050),(-7,1050)])
def base(c,t,cam,blur=0):
    plate(c,'dune',cam,blur)
    mist(c,1266,266,723,85,t,1,.35,0,-10)
    mist(c,874,315,900,87,t,4,.27,-1,-12)
    blot(c,1368,237,274,166,0xffde7b,.26+.07*sin(t*2))
    for k in range(7):
        x=147+k*248-(t*51%252)
        mist(c,x+107,ridge(x)-6,304,36,t,k,.36,11,0)
    dust(c,t,81,n=42,color=0xffe799)
def pathx(t):
    return beat(t,4,263,5,271,5.83,302,6.88,307,7.58,325,7.94,324,8.48,353,8.8,354,9.35,385,9.84,403,
         10.68,436,11.41,491,12.5,632,13.41,778,14.26,939,15.39,1149,16.37,1284,17.46,1363,18.46,1381,19.14,1383)
def runner(t):
    x=pathx(t)
    y=fall(x)
    z=beat(t,0,.38,3,.405,5,.424,7.5,.426,11.6,.423,14.7,.445,17.6,.478,19,.498)
    yaw,look,tilt,lean=track(t,[
       (0,55,48,-9,5),(1.62,43,31,4,8),(2.1,34,53,9,24),(2.54,38,41,13,11),
       (2.97,45,56,6,7),(3.62,61,69,17,13),(4.31,65,56,16,15),(4.97,53,61,8,4),
       (5.71,58,53,13,9),(6.22,29,21,16,3),(6.74,22,8,18,-6),(7.23,39,46,-7,-5),
       (7.73,51,54,1,3),(8.09,51,61,-13,-9),(8.47,58,51,3,8),(8.83,66,59,-6,-6),
       (9.31,65,63,11,12),(9.71,65,67,-6,-7),(10.71,59,48,1,-1),(11.82,62,59,-7,-8),
       (12.74,69,65,3,-7),(13.37,55,44,-9,-11),(14.08,45,31,4,-2),(14.83,28,16,-13,-9),
       (15.51,41,39,-14,-14),(16.31,64,67,-3,-9),(16.98,46,38,18,12),
       (17.56,24,11,13,22),(18.28,17,24,-8,-3),(19.03,31,17,4,4)])
    if t<5:y=beat(t,0,ridge(x)+303,1.3,ridge(x)+184,1.79,ridge(x)+128,2.19,ridge(x)+134,2.83,ridge(x)+94,3.52,ridge(x)+83,4.33,ridge(x)+67,4.99,fall(x))
    p=on(t,x,y,z,yaw,look,tilt=tilt,lean=lean)
    p.wing=track(t,[(0,111,67),(1.6,39,16),(2.19,64,28),(2.82,87,53),(3.51,79,64),(3.92,48,39),(4.33,51,29),(4.78,4,31),
                 (5.27,157,39),(6.06,185,-14),(6.36,156,3),(6.95,119,41),(7.42,158,101),(8.09,148,17),(8.51,125,58),(9.36,151,49),
                 (10.53,177,-24),(11.65,62,143),(12.39,162,43),(13.04,42,163),(13.81,174,51),(14.68,113,-31),(15.61,165,-47),
                 (16.17,204,-48),(16.73,171,-22),(17.23,38,9),(17.89,52,-12),(18.71,81,52),(19,104,21)])
    p.blink=max(blink(t,1.33,2.24,3.43,4.36,5.63,6.24,7.23,8.36,9.58,12.18,13.68,15.14),ramp(t,16.74,17.08,18.51,18.95))
    p.open=beat(t,0,.18,1.93,.63,2.39,.12,3.76,.87,4.31,.22,5.41,.41,6.12,.98,6.72,.12,7.46,.65,8.58,.23,10.17,.82,12.06,.95,13.63,.51,15.16,1,16.23,.82,17.04,.31,17.46,.17,18.65,.82)
    p.smile=.98;p.mood=beat(t,1,.4,2.31,-.88,3.32,.41,4,.95,4.88,.19,5.87,.16,6.39,.92,7,-.21,8.31,-.43,9.31,-.73,10.36,.91,12.6,.26,16.35,.42,17.36,-.95,19,.37)
    if t<4.84:
        for k,px in enumerate((224,316)):
            up=ramp(t,1.27,1.94,2.83,3.76)
            if k==0:up+=ramp(t,3.73,4.11,4.62,4.82)
            reach(p,k,local(p,(px+96*ramp(t,3.74,4.21,4.59,4.8),ridge(px)+9+33*ramp(t,3.74,4.13,4.62,4.84))),up)
    if 4.84<t<7.48:
        q=ramp(t,5.27,5.91,6.57,7.38)
        footup=57*pulse(t,5.68,.19)
        p.feet=((-69-64*q,159-29*q,8*q),(72+88*q,163+21*q-footup,-.39*footup))
        p.y+=17*q;p.shownear=True
    if t>=6.74:
        sc=smooth(6.76,7.47,t)
        sit(p,sc,(9+15*sin(t*5.2)+31*pulse(t,14.71,.49),14+18*sin(t*5.21+pi)+23*pulse(t,16.17,.34)))
        p.y+=7*sc+4*sin(7*t)*ramp(t,9.5,11.1,17.44,18.02)
        for at in (7.36,8.52,9.39):
            squash(p,.23*pulse(t,at,.145))
        reach(p,0,(18,152),ramp(t,7.49,7.63,7.91,8.11))
        reach(p,0,(-107,158),ramp(t,8.11,8.26,8.51,8.77))
        reach(p,0,(-72,151),ramp(t,8.93,9.13,9.44,9.65))
        reach(p,0,(-165,158),ramp(t,13.88,14.33,15.08,15.49))
        p.head_dy+=5.2*sin(14*t)*ramp(t,11.3,12.13,16.6,17.34)
        p.camangle+=17*sin(7*t)*ramp(t,9,10,17,17.5)
        p.packangle+=11*sin(t*8)*ramp(t,10.4,11.6,16.78,17.72)
    p.scarfwind=.61+.33*smooth(7.78,10.17,t);p.scarflift=13+11*sin(4*t)
    p.hat+=13*pulse(t,17.41,.33)+7*sin(t*13.4)*ramp(t,13.43,14.11,17.51,18.51)
    if t>16.8:p.y+=250*smooth(16.95,18.75,t)
    return p
def furrow(c,x,op=1):
    if x<338:return
    pts=[(mix(331,x,i/98),fall(mix(331,x,i/98))) for i in range(99)]
    for dy,w,col,a in [(-4,39,0xcb6329,.28),(1,22,0x994522,.35),(3,13,0xffd37e,.45),(-16,5,0xffda96,.95),(15,8,0xffefaa,.76),(19,2,0xd77530,.69)]:
        k=[(u,v+dy+1.9*sin(.071*u)) for u,v in pts]
        stroke(c,k,[w*(.65+.35*sin(pi*i/98)) for i in range(99)],col,a*op,1.38)
    for j in range(12):
        x0=360+j*71
        if x0<x-60:
            sg=1 if j%2 else -1
            y0=fall(x0)+sg*19
            brush(c,[(x0-18,y0),(x0-2,y0+12*sg),(x0+17,y0+15*sg),(x0+25,y0+10*sg)],4,0xb95b2b,.61*op)
def sand(c,t,x,y,op,seed=15):
    rng=Random(seed)
    for k in range(77):
        u=(1.84*t+rng.random())%1
        xx=x-rng.uniform(35,212)*u
        yy=y-70*u+(u*u*170-rng.uniform(86,228)*u)
        r=rng.uniform(1.37,3.1)
        a=op*(sin(pi*u)**1.54)
        fill(c,ell(xx,yy,r*1.39,r*.83),0xffdb88 if k%2 else 0xfff3bf,a)
    for k in range(6):
        u=(1.5*t+.16*k)%1
        blot(c,x-169*u,y-79*u,106*u,41*u,0xffcc71,.68*sin(u*pi)*op,20)
def pile(c,x,y,w,h):
    # Broken pigment in a lit crest, individual grains thrown against the light.
    if w<1 or h<1:return
    rng=Random(417)
    def bank(u):
        return -.89*exp(-((u-.065)/.53)**2)+.038*sin(19*u+.7)+.037*sin(9.66*u+1)
    ridgepts=[(x+w*u,y+h*bank(u)) for u in np.linspace(-1.,1.,86)]
    q=poly(ridgepts+[(x+w,y+h*.43),(x-w,y+h*.43)])
    with mask(c,q):
        stamp(c,load('dune'),836,470.5,1672,941)
        fill(c,q,shader((x,y-h*.99),(x,y+.26*h),[0xcfffde94,0x67e57c26,0x00e7852e],[0,.45,1]))
        for j in range(63):
            r=rng.uniform(-.89,.89)
            u=x+w*r;v=y+h*(bank(r)+.82*rng.random())
            tan=2.9*r*exp(-(r/.52)**2)
            wid=rng.uniform(.015,.15)*w
            brush(c,[(u-wid,v-1-tan*.11*h),(u-6,v+1),(u+4,v),(u+wid,v+tan*.11*h)],rng.uniform(.46,1.95),0xffdf98 if j%3 else 0x954619,.58)
    line(c,poly(ridgepts,False),0xffeba9,2,.88,1.27)
    for i in range(88):
        u=rng.uniform(-1.,1.);xx=x+w*u;v=y+h*bank(u)+rng.uniform(-6.,5.)
        fill(c,ell(xx,v,1.22,.92),0xffda8e if i%3 else 0xe28937,.93)
def aftermath(c,t):
    cam=track(t,[(19,1.73,1172,654),(20.21,1.88,1201,680),(21.89,1.91,1223,670),(23.96,1.566,1113,615)])
    base(c,t,cam,.41)
    furrow(c,1381,.9)
    v=beat(t,19,217,19.69,164,20.07,184,20.58,67,20.84,103,21.36,42,22.79,33,24,26)
    shake=ramp(t,20.6,20.87,21.58,21.89)
    angle=sin(18*t)*12*shake
    p=on(t,1344,803+v,.535,beat(t,19,21,20.62,17,21.91,12,22.4,0,23.34,32,24,35),0,1 if t<22.4 else -1)
    sit(p,1)
    p.look=beat(t,19,5,20.57,24,21.29,0,22.03,-21,22.37,-41,22.399,-56,22.4,56,22.88,61,23.72,32)
    p.tilt=angle+beat(t,19,8,20.62,-7,21.78,7,22.57,-12,23.68,-16,24,-5)
    p.hat=angle*.81+14*(1-smooth(20.43,21.52,t));p.lift=11*shake*sin(17*t)
    p.open=beat(t,19,.15,20.68,.42,21.76,.16,22.84,.31,23.14,.93,23.49,.53,23.75,.86)
    p.blink=max(blink(t,20.53,21.97,22.21),shake,ramp(t,23.06,23.27,23.81,24.12))
    p.wing=(135+47*shake,38-61*shake)
    p.scarfwind=.61;p.tailside=p.flip
    p.y+=6*sin(16*t)*ramp(t,23.01,23.26,23.85,24)
    mound=beat(t,19,99,19.83,101,20.47,67,21.91,51,23.87,42)
    with mask(c,poly([(0,0),(1700,0),(1700,816),(0,816)])):draw(c,p)
    pile(c,1358,820,203,mound)
    for j,start in enumerate((20.47,20.93,21.23,21.58)):
        sparks(c,1332+64*j%122,595-j*11,t-start,17,247,.78,0xffda82,seed=j,life=.67,gravity=756)
    for j in range(7):
        u=t-22.76-.14*j
        if 0<u<.86:
            x0,y0=p.world(p.upper((-151,-62)))
            fill(c,ell(x0-34*u,y0+557*u*u,2.9,2.7),0xf4b64a,.94)
def shot(c,t):
    if t>=19:return aftermath(c,t)
    p=runner(t)
    if t<5:cam=track(t,[(0,1.49,561,326),(1.73,1.711,496,281),(3.43,1.828,466,266),(4.99,1.763,481,278)])
    elif t<10:cam=track(t,[(5,2.11,406,303),(6.31,2.23,391,322),(7.78,2.04,446,352),(9.99,1.95,512,365)])
    else:cam=track(t,[(10,1.453,594,401),(11.8,1.182,747,438),(13.36,1.044,812,468),(15.29,1.184,951,513),(17.59,1.42,1076,607),(18.91,1.476,1102,611)])
    base(c,t,cam)
    furrow(c,p.x)
    if t>=4.86:under(c,p,fall(p.x),.63,0x863a20)
    if t>8.7:sand(c,t,p.x-26,fall(p.x),ramp(t,8.83,11.87,16.71,17.97))
    if t>16.31:
        with mask(c,poly([(0,-12),(1690,-12),(1690,822),(0,822)])):draw(c,p)
    else:draw(c,p)
    if t<4.98:
        with mask(c,groundmask(c,t)):
            stamp(c,load('dune'),836,470.5,1672,941)
        for k in [1,0]:
            if t<1.72 or t>4.66:continue
            with mask(c,closed((0,84),(1001,99),(975,566),(0,565))):
                with space(c,p.x,p.y,0,p.size):arm(c,p,k)
        for j in range(19):
            u=t-4.24-j*.023
            if u>0:
                x=338+321*u*u+u*91
                y=ridge(x)+16+sin(j*21)*13+28*u
                fill(c,ell(x,y,2+j%3,1.5),0xe99b34,.92)
    if 5.55<t<8:
        a=ramp(t,5.61,5.94,7.21,7.86)
        if a>0:pile(c,363,fall(318)+27,68,46*a)
        sparks(c,365,fall(325)-4,t-5.89,22,143,.74,0xffde8b,seed=3)
    if t>16.36:
        x,y=1383,fall(1383)+24
        q=smooth(16.53,18.31,t)
        if q>0:pile(c,x,y,188*q,100*q)
        sparks(c,1383,781,t-17.18,47,246,1.14,0xffde91,life=.77)
        sparks(c,1414,788,t-17.59,36,176,1,0xffc155,life=.71)
    dust(c,t,471,n=34,alpha=.89,color=0xffd975)
