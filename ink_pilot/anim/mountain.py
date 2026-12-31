"""Zhangjiajie sequence. The cameras and particle emitters share world coordinates with the actor."""
from air import *
from action import *
def village_water(c,t):
    for k,(a,b,d,e,w,n) in enumerate([
      ((1391,740),(1353,735),(1323,760),(1308,811),68,23),
      ((1310,813),(1273,826),(1232,828),(1226,889),105,29),
      ((1234,886),(1194,896),(1176,928),(1144,952),126,20),
      ((1163,817),(1163,816),(1149,836),(1139,849),41,10),
      ((879,867),(909,843),(970,911),(992,906),60,14)]):
        ribbon_water(c,(a,b,d,e),t,n,w,.78,k)
        for j in range(7):
            dt=(t+.193*j)%.32
            sparks(c,e[0]+w*.11*(j-3),e[1]-sin(t*4.7+j)*3,dt,3,61,1,seed=j,life=.3,gravity=450)
    for j in range(38):
        life=(j*.22+t*.82)%1
        x=1324+154*sin(7*j)-135*life
        y=857+68*sin(j)
        fill(c,ell(x,y,3.2+4.1*life,.9+.4*sin(j)),0xfff8d5,.82*sin(life*pi)**2)
def highwater(c,t):
    for k,coords in enumerate([[(242,415),(213,421),(168,443),(154,486)],[(163,485),(149,494),(156,511),(107,535)],[(112,535),(112,556),(76,544),(52,593)]]):
        ribbon_water(c,coords,t,18,38,.77,k+5)
def valley(c,t,p):
    z,x,y=track(t,[(0,1.20,703,542),(1.36,1.091,778,500),(2.34,1.014,832,474),(3.01,1.028,835,481),
                   (4.18,1.18,745,528),(5.61,1.30,786,485),(6.94,1.45,900,421),(8.24,1.55,1044,357),(9.14,1.57,1112,342)])
    z,x,y=camfix(z,x,y)
    stage(c,z,x,y)
    stamp(c,load('valley'),836,470.5,1672)
    for j in range(4):
        mist(c,753+337*j,210+122*(j%2),719,174,t,j,.42,-6,-14)
    village_water(c,t)
    # little morning dew leaving the overhead leaves
    for j,(u,v) in enumerate(((46,365),(125,375),(207,363),(91,262))):
        life=(t+.47*j)%3.6
        if life<.53:drop(c,u+life*6,v+1450*life*life,4.8-life*2,aspect=1.75)
    for k in range(3):swift(c,786+66*t-27*k,260-53*sin(t*.76)-14*t+19*sin(k*4),t+.31*k,-14,.57+k*.12,alpha=.76)
    # Painterly contact wash on the individual steps.
    _,_,sz,ground,k,q=gait(t)
    jump=(ground-p.y)/sz-184
    contact(c,p.x,ground,161*sz,30*sz,0x291d21,.62-.0031*jump)
    for i,(t0,xx,yy,fs) in enumerate(STEPS):
        dt=t-t0
        if -.07<dt<.23 or (i==4 and t0<=t<3.04) or (i==3 and t0<=t<2.82):
            contact(c,xx,yy,57*fs,10*fs,0x291f1c,.91)
        if i in (2,3,5,6,7,10,12,17):
            sparks(c,xx,yy,dt,11,138,fs*1.47,seed=i,life=.38)
    draw(c,p)
    # At the bend he passes behind the posts, not over their tops.
    if t>5.27:
        near=poly([(681,938),(635,765),(701,691),(704,641),(729,634),(730,676),(798,674),(831,617),(833,538),(856,535),(859,499),(865,478),(881,477),(883,492),(920,470),(922,451),(939,451),(940,462),(1016,436),(1019,419),(1035,416),(1037,433),(1115,404),(1118,393),(1133,393),(1134,421),(1184,409),(1210,418),(1361,481),(1332,941)])
        with mask(c,near):stamp(c,load('valley'),836,470.5,1672)
    dust(c,t,n=27)
    blossom_fall(c,t,seed=68,num=5,rect=(0,0,1600,922),alpha=.71)
    shrub(c,'flowers',1793-1.45*(x-836),1031-.68*(y-470),579,5+1.9*sin(t*2.32))
    shrub(c,'flowers',-90-1.11*(x-698),997-.7*(y-470),372,6+2*sin(t*1.56),True)
    shrub(c,'pine',1872-.57*(x-836),-151,673,5+1.8*sin(t*1.65),False,(.98,.07))
def shelf(c,t,p):
    z,x,y=track(t,[(0,1.039,811,488),(.9,1.112,762,510),(2.62,1.163,740,487),
       (3.28,1.114,765,444),(4.47,1.084,861,351),(5.39,1.166,953,363),(6.78,1.173,943,345),(7.82,1.151,931,300),(8.04,1.15,930,294)])
    # Far away cliffs scarcely shift as the rocks are tracked by the camera.
    with space(c):
        stage(c,1.02+(z-1)*.16,838+.135*(x-836),455+.111*(y-392))
        stamp(c,soft('range',1.38),836,470.5,1672)
        mist(c,682,416,1350,310,t,4,.47,0,-21)
        mist(c,1208,454,1160,380,t,7,.54,-3,-17)
    stage(c,z,x,y)
    # Separate the railing layer exactly along its upper silhouette.
    fence=poly([(-1,579),(143,528),(145,504),(205,497),(209,514),(530,418),(537,377),(558,366),(602,366),(613,377),(617,394),
       (1202,213),(1206,168),(1271,160),(1291,165),(1294,187),(1673,89),(1673,942),(-1,942)])
    with mask(c,fence):
        stamp(c,load('step'),836,470.5,1672)
    # Edge highlights trace a few leaves in the back
    mist(c,1331,307,716,145,t,5,.19,-4,-10)
    shrub(c,'pine',1778,-189+.17*(y-384),779,-6+1.57*sin(t*1.7),False,(.932,.076))
    contact(c,clip(p.x,258,587),818,226,43,0x2c1a1b,.57*smooth(4.13,3,t))
    contact(c,633,748,55,14,0x42211b,.91*ramp(t,2.73,2.92,3.68,3.93))
    if t>1.0:
        for xx,yy,ta,tb in [(807,534,1.24,4.08),(884,514,1.21,3.78),
                     (1009,501,4.22,4.42),(1054,533,4.77,4.89),
                     (1192,535,5.43,6.91),(1390,496,4.98,6.98),(1141,523,7.32,7.56)]:
            q=ramp(t,ta-.148,ta,tb,tb+.123)
            if q>0:contact(c,xx-14,yy,44,9,0x331f1a,.78*q)
    if t>3.2:
        with mask(c,poly([(723,551),(742,531),(1496,474),(1494,550),(772,576)])):
            contact(c,max(p.x,811),530,263,42,0x342227,.72*smooth(3.28,4.49,t))
            contact(c,1228,514,130,25,0x392327,.49*ramp(t,4.78,5.02,6.83,7.21))
    for xx,yy,when,n in [(356,804,.13,8),(498,826,.55,9),(814,529,1.22,5),(502,819,1.97,5),(633,748,2.96,5),(1029,527,5.058,9)]:
        sparks(c,xx,yy,t-when,n,132,.93,seed=n+xx,life=.4)
    draw(c,p)
    dust(c,t,127,n=23)
    shrub(c,'flowers',1855-.59*(x-836),1023+1.56*(y-480),507,-2+1.7*sin(t*1.42))
    shrub(c,'flowers',-137-.89*(x-836),966+.69*(y-470),467,3*sin(t*.98),True)
def rain(c,t,p):
    # Hanging tip of the ink pine is (345,913) in the overlay's coordinates.
    theta=1.94*sin(t*1.8+.43)+.9*sin(3.51*t)
    u=1115+4*sin(2.01*t-.4)
    v=301+6*sin(2.91*t)
    scale=.407
    with space(c,u,v,theta,-scale,scale):
        stamp(c,leaf('pine'),836-345,470.5-913,1672)
    if t<5.48:
        r=6+6*smooth(3.54,5.48,t)
        drop(c,u-.65,v+r*.86,r,4,1.2+.43*smooth(5.1,5.45,t))
        twinkle(c,u+2,v+4,t,.94,pulse(t,4.29,.18))
    if 2.58<=t<3.028:
        q=(t-2.58)/.448
        drop(c,1264-q*4,154+151*q*q,9,3,1.58)
    sparks(c,1259,306,t-3.028,8,124,.91,seed=17,life=.33,gravity=840)
    if t>=5.48:
        tx,ty=p.beak()
        beak=(tx+3,ty-9)
        if t<5.79:
            q=clip((t-5.48)/.31)
            xx=mix(1111,beak[0],q*q);yy=mix(314,beak[1],q*q)
            drop(c,xx,yy,11,3,1.48)
        elif t<6.389:
            w=(t-5.79)
            drop(c,*beak,12,11*si(w*790),.86+.25*sin(w*32)*exp(-w*4.0))
            twinkle(c,beak[0]+3,beak[1]-5,t,1.1,pulse(t,6.19,.112))
        else:
            q=(t-6.389)
            if q<.6:drop(c,1162-493*q,432-183*q+1510*q*q,11-q*12,-35,1.28)
            sparks(c,1162,432,q,5,180,1,seed=35,life=.36)
def tree(c,t,p):
    z,x,y=track(t,[(0,1.21,975,532),(.79,1.104,902,487),(1.79,1.02,847,475),(2.48,1.04,864,471),(3.25,1.167,946,462),(4.1,1.6,1143,434),
                   (5.26,1.846,1197,428),(6.14,1.943,1226,444),(6.59,1.896,1200,457),(7,1.711,1175,465)])
    stage(c,*camfix(z,x,y))
    stamp(c,load('lookback'),836,470.5,1672)
    if t>2.8:stamp(c,soft('lookback',2.06),836,470.5,1672,941,.93*smooth(2.8,4.84,t))
    highwater(c,t)
    for k in range(3):mist(c,340+201*k,472-111*k,822,175,t,k+2,.39,4,-22)
    contact(c,1288,784,217,34,0x291923,.84)
    contact(c,1182,775,85,20,0x281a17,.54*clip((p.feet[1][1]-86)/33))
    draw(c,p)
    rain(c,t,p)
    dust(c,t,12,n=32)
    shrub(c,'flowers',1672+(836-x)*.32,988+(y-473)*.31,460,1.36*si(t*161))
    shrub(c,'pine',1093+.5*(836-x),-133,738,1.37*si(t*188),False,(.81,.022),opacity=.92)
def vista(c,t,p):
    z,x,y=track(t,[(0,1.52,562,618),(.72,1.458,578,606),(1.52,1.348,622,570),(2.9,1.116,755,515),(4.75,1.017,829,472),(6,1.003,836,470.5)])
    stage(c,*camfix(z,x,y))
    stamp(c,load('mist'),836,470.5,1672)
    ribbon_water(c,[(1429,442),(1429,476),(1419,485),(1415,515)],t,24,7,.93)
    for j in range(5):
        u,v,w,l=[(330,485,739,202),(702,482,897,307),(1094,352,826,318),(1624,477,810,244),(1408,763,1174,219)][j]
        mist(c,u-t*(40+9*j),v-24*t,w,l,t,j+6,.76-.41*smooth(.6,4,t),-7,-12)
    for j in range(2):mist(c,1278+150*j,732+27*j,962,186,t,j+1,.5,-5,18)
    for j in range(3):
        swift(c,456+92*t-41*j,391-38*t+28*si(t*64+j*91)+6*j,t+.46*j,-11,.78-.09*j,0x27393f,.81)
    contact(c,p.x,829,93,18,0x221811,.69)
    draw(c,p)
    # A few petals cross the camera after the hero has settled.
    blossom_fall(c,t,92,6,.82,(30,160,1600,730),.92)
    dust(c,t,3,n=27,alpha=.46)
    shrub(c,'flowers',1783+1.4*(836-x),1017+(y-470)*.7,561,-4+sin(1.96*t)*2.12)
    shrub(c,'pine',-83+.39*(836-x),-71-(y-470)*.39,535,-3+2.1*si(t*126),True,(.95,.09))
def shot(c,t):
    p=pose(t)
    if t<9:valley(c,t,p)
    elif t<17:shelf(c,t-9,p)
    elif t<24:tree(c,t-17,p)
    else:vista(c,t-24,p)
