"""09. Dance on the shore of an Arctic lagoon. A drifting emission curtain,
its compressed, broken reflection, tracks in the snow, one unsteady landing."""
from travel import *

@lru_cache(1)
def axes():
    x=np.arange(1152,dtype='f')[None,:]*np.float32(1672/1152)
    y=np.arange(346,dtype='f')[:,None]*np.float32(505/346)-70
    return x,y
def aurora(t):
    # Two moving veils made from filaments of different wavelengths. Energy is
    # concentrated along the low hem and hazes into violet at high altitude.
    x,y=axes()
    light=np.zeros((y.shape[0],x.shape[1],4),np.float32)
    swell=beat(t,0,.34,3.76,.57,6,.73,8.4,1,12,.93,15,.97,17.48,.86,22,.89,26,1)
    for k in (0,1):
        u=x*.0047+t*.294+k*2.22
        drift=t*24+40*cos(t*.61)
        d=x+drift+4.5*np.sin(.041*x+1.33*t)
        wave=np.sin(u)*64+np.cos(x*.002-.38*t)*54+32*np.sin(2*u+.88*np.sin(u*2.7))+13*np.sin(.0133*x-.19*t)
        hem=189+wave*(1-.29*k)+47*k+21*cos(1.16*t+k)
        length=127+50*np.sin(u*1.47-1.1)+29*np.cos(.00773*x+t*.4)
        # brightness, length and hue vary independently along a beam
        fine=.48+.27*np.sin(d*.042+.61*np.sin(.61*t))+.15*np.sin(d*.069)+.13*np.sin(d*.143)+.07*np.cos(d*.315)
        broad=.55+.29*np.sin(x*.0064-.52*t+k*7.4)+.1*np.cos(x*.0187-.3*t)
        amp=(.79+.44*fine)*broad*swell
        z=(hem-y)/length
        reach=np.exp(-np.maximum(z,0)*1.28+np.minimum(z,0)*8.7)
        mist=np.exp(-np.square(z*1.14))
        hi=np.exp(-np.abs(z+.036)*22)
        bands=reach*(.69+.43*fine)+hi*.38
        if k==0:
            g=amp*(bands+.33*mist)
            light[:,:,0]+=amp*(.25*bands+.13*mist)
            light[:,:,1]+=g
            light[:,:,2]+=amp*(.69*bands+.5*mist)
            light[:,:,3]+=g
        else:
            a=.57*amp*(bands+.33*mist)
            light[:,:,0]+=a*(.42+.54*np.clip(z,0,1))
            light[:,:,1]+=a*(.95-.74*np.clip(z,0,1))
            light[:,:,2]+=a*1.25
            light[:,:,3]+=a
    rgba=np.zeros_like(light,dtype=np.uint8)
    rgba[:,:,:3]=np.uint8(np.minimum(255,light[:,:,:3]*235/(.16+light[:,:,3:4])))
    rgba[:,:,3]=np.uint8(255*(1-np.exp(-light[:,:,3]*1.82))*np.clip((421-y)/61,0,1))
    return bitmap(rgba)
def stars(c,t,amount=178,rect=(0,0,1672,360),seed=122):
    rng=Random(seed);x,y,w,h=rect
    for j in range(amount):
        u=x+rng.random()*w;v=y+rng.random()*h
        lum=(.51+.49*si(t*rng.uniform(60,182)+j*117))
        rad=rng.uniform(.51,1.86)
        fill(c,ell(u,v,rad,rad*.9),0xfff9e1,.33+.61*lum)
        if j%13==6:twinkle(c,u,v,t,.68+.36*lum,.35+.65*lum,0xc7eeff)
def fallstar(c,t,x,y,dist=401):
    u=clip(t/1.25)
    if 0<u<1:
        xx=x-dist*u;yy=y+dist*(.22*u+.19*u*u)
        a=sin(pi*u)
        line(c,path((xx+116,yy-44),(xx+73,yy-30,xx,yy)),shader((xx+112,yy-31),(xx,yy),[0x007be2fa,0xfff6fcef]),2.8,a)
        twinkle(c,xx,yy,t,.91,a)
def sky(c,t):
    stars(c,t,148,(54,3,1582,277))
    img=aurora(t)
    sky_edge=closed((0,-11),(1680,-11),(1680,395),(1403,404),(1125,421),(801,404),(588,371),(498,346),(391,272),(291,302),(79,369),(0,381))
    with mask(c,sky_edge):
        stamp(c,img,836,182.5,1672,505)
    with mask(c,poly([(0,498),(1672,502),(1672,658),(1430,687),(901,707),(442,693),(0,651)])):
        with space(c,0,637,0,1,-.35):
            stamp(c,img,836+26*sin(t*1.6),182.5,1672,505,.57)
        for k in range(4):
            x=beat(t,0,906,2.61,854,4,529,5.1,236,6,41,9,-80)+k*8
            blot(c,x,588+17*sin(t*.93)+k*6,171,8,0x73ffcf,.39)
        glitter(c,t,(38,554,1556,98),n=84,color=0xbff8ee,alpha=.58)
    # ice blocks and sharp ridge remain in front of the luminous reflection
    for outline in [[(907,557),(972,535),(1027,542),(1071,542),(1114,523),(1181,517),(1201,524),(1246,528),(1347,545),(1356,559),(1324,576),(1188,574),(1038,568),(1027,554)],[(1426,608),(1499,599),(1534,614),(1510,626),(1368,621)]]:
        with mask(c,poly(outline)):stamp(c,load('iceland'),836,470.5,1672,941)
    fallstar(c,t-8.53,1414,48,301)
    for k in range(3):twinkle(c,1338+117*k,479-6*k,t+k,.74,.53+.33*si(104*t+k*27),0xffcd8f)

def arcx(t):return beat(t,9.45,1169,10.07,1096,10.64,1004,11.24,917,12.13,856,13.15,834,13.68,805,14.21,796,14.94,595,15.36,527,16.09,517,17.85,474,20.16,443,22.97,407,25.98,399)
def arcy(x):return 829-98*sin((x-411)/774*pi)+21*sin(x*.009)
def spin(t):
    x=arcx(t);y=arcy(x)
    z=beat(t,0,.574,3,.558,7,.548,9.7,.553,12,.586,14.23,.612,15.74,.628,18.8,.604,21.1,.529,26,.492)
    yaw,look,bend,ang=track(t,[(0,-81,-69,6,0),(1.82,-82,-79,9,8),(2.54,-71,-56,18,16),(3.39,-68,-73,15,13),
       (4.08,-75,-85,13,5),(4.78,-59,-62,5,1),(5.13,-46,-41,-3,-11),(5.91,-84,-102,-5,-24),
       (6.64,-113,-121,-6,-14),(7.66,-77,-72,-8,-17),(8.57,-68,-47,-5,-22),(9.16,-52,-35,1,-12),
       (9.6,-72,-76,2,8),(10.82,-59,-41,8,11),(11.78,-41,-28,3,-7),(12.66,-28,-37,9,3),
       (13.49,-58,-56,-11,-23),(14.04,-68,-37,10,6),(14.47,-41,-25,1,-14),(14.67,10,13,-7,-5),
       (14.93,51,65,-6,-21),(15.24,66,73,6,9),(15.69,45,21,18,13),(16.01,18,-13,-9,-14),
       (16.47,21,36,18,17),(16.86,18,-6,-7,-14),(17.49,26,13,-2,-8),(18.57,33,26,3,5),(19.43,18,35,-2,-13),
       (20.47,53,63,2,5),(21.57,78,74,8,11),(22.26,105,82,4,14),(23.41,117,131,-3,-13),(24.75,130,161,0,-7),(26,142,154,0,-3)])
    flip=-1 if yaw<0 else 1
    p=on(t,x,y,z,abs(yaw),flip*look,flip,tilt=ang,lean=bend)
    if t<2.29:
        q=beat(t,-.3,0,.2,.88,.89,2.44,1.57,4.39,2.27,6)
        stride(p,q*5/6,5,(1652,872),(1169,arcy(1169)),20,.71)
        y=mix(872,arcy(1169),q/6)
    if t<5.51:
        squash(p,.36*ramp(t,1.85,2.75,4.19,5.27))
        frame=ramp(t,1.68,2.59,4.31,5.36)
        p.look=mix(p.look,44,frame)
        p.yaw=mix(p.yaw,51,frame)
    if 4.62<t<14.7:
        default=p.wing
        p.wing=track(t,[(4.62,115,63),(5,115,62),(5.74,129,32),(6.61,119,48),(7.02,82,43),(7.47,-7,29),(7.96,-61,2),
                      (8.54,-28,-18),(9.09,36,-29),(9.57,121,53),(10.5,137,21),(11.55,87,24),(12.32,127,56),(12.98,200,-6),
                      (13.59,169,-54),(14.05,147,31),(14.38,128,24),(14.68,204,-42)])
        p.wing=lerp(default,p.wing,sweep(t,4.62,5.55))
    if t<5.51:
        photograph(p,t,1.97,2.50,2.54,3.17,3.91,4.57,4.64,5.36)
    if 9.45<=t<12.3:
        q=(1169-x)/(1169-856)*4
        dest=arcy(856)
        stride(p,q,4,(1169,arcy(1169)),(856,dest),25,.73)
        p.y+=y-mix(arcy(1169),dest,q/4)
    if t>=14.21:
        u=clip((t-14.21)/1.116)
        flight=(4*u*(1-u))**1.14
        p.y-=flight*218;p.head_dy-=flight*10
        if t<15.36:
            square=smooth(42,3,abs(yaw))
            p.feet=((-64-88*flight,159-(49+17*square)*flight,(32+12*square)*flight),
                    (71+79*flight,159-(83-17*square)*flight,(-54+10*square)*flight))
            p.shownear=False;p.toe=((.39+.08*square)*flight,(.57-.1*square)*flight)
            air=sweep(t,14.21,14.67)*(1-sweep(t,14.86,15.37))
            p.air=air
            p.wing=(mix(136,202,air),mix(29,-31+9*square,air))
            p.sy+=flight*.05
        else:
            h=ramp(t,15.52,15.87,16.88,17.54)
            p.feet=((-64-94*h,159-64*h-18*h*sin(16*t),44*h),p.feet[1])
            p.shownear=h>.1;p.toe=(h*.73,0)
            p.wing=track(t,[(15.37,136,29),(15.80,199,-34),(16.13,153,0),(16.42,222,-20),(16.83,151,-41),(17.56,147,25),(18.11,82,61),(18.93,153,-4),(19.44,137,-21),(20.45,97,68),(21.97,39,34),(23.63,104,71),(26,104,67)])
        p.camangle+=26*sin(9*t)*ramp(t,13.91,14.64,16.22,17.55)
        p.packangle+=13*sin(9.31*t)*ramp(t,14.21,14.55,16.32,17.55)
        p.hat+=12*sin(16*t)*ramp(t,15.14,15.42,16.52,16.91)
    if t>=12.3:
        # First compress at the ankle, then push up and absorb the landing
        # with both feet still at the same snow level.
        squash(p,.22*pulse(t,12.57,.3)+.37*pulse(t,14.1,.19)+.34*pulse(t,15.43,.157)+.12*pulse(t,16.42,.15))
        p.head_dy+=4*sin(t*5)
    p.tailside=-flip
    p.scarfwind=.81+.18*sin(3.32*t);p.scarflift=15+8*sin(3.13*t)
    p.blink=max(blink(t,1.14,2.74,4.72,5.35,7.11,9.48,10.69,11.54,13.02,14.09,15.47,16.49,17.31,19.85,21.96),
                ramp(t,14.45,14.68,14.86,15.06),ramp(t,17.41,17.57,18.21,18.58),ramp(t,18.89,19.13,19.31,19.56))
    p.mood=beat(t,0,.28,2.91,-.48,4.68,.84,6.41,.43,10.14,.23,12.41,-.41,13.48,.22,14.04,-.56,14.75,.27,15.68,.95,17.26,.67,17.96,.17,20.48,.31)
    p.open=beat(t,0,.29,2.59,.12,4.11,.11,4.69,.83,5.94,.95,7,.67,9.34,.53,10.92,.2,11.69,.76,12.73,.48,13.66,.87,14.13,.19,14.81,.99,15.37,.24,15.94,.86,16.63,.43,17.09,.51,17.64,.99,18.14,.51,18.47,.92,18.93,.49,19.3,.91,20.19,.43,21.84,.56,23.19,.71)
    p.smile=.93;p.eye_y=si(3.2*ang)
    p.y+=5*sin(18*t)*ramp(t,17.39,17.62,18.49,19.48)
    return p,y
def shot(c,t):
    p,y=spin(t)
    if t<6:cam=track(t,[(0,1.65,729,622),(1.31,1.555,999,628),(2.96,1.529,1085,609),(4.71,1.524,1022,585),(6,1.27,962,546)])
    elif t<12:cam=track(t,[(6,1.157,948,491),(7.49,1.067,881,447),(9.04,1.013,843,469),(10.72,1.066,866,483),(12,1.19,861,533)])
    elif t<20:cam=track(t,[(12,1.36,829,548),(13.99,1.442,804,526),(14.78,1.274,738,443),(15.76,1.348,676,572),(17.67,1.398,608,576),(19.96,1.299,654,557)])
    else:cam=track(t,[(20,1.172,714,536),(21.81,1.15,735,521),(23.14,1.081,791,486),(26,1.005,836,471)])
    plate(c,'iceland',cam)
    sky(c,t)
    for i,(at,xx) in enumerate([(.3,1523),(.78,1440),(1.24,1357),(1.65,1270),(2.16,1178),(9.46,1155),(10.04,1079),(10.65,992),(11.31,908),(12.09,848),(13.48,805),(14.19,781),(14.28,747),(15.35,536),(16.29,516),(17.54,476),(20.38,440)]):
        if t>at:
            yy=arcy(xx) if xx<=1180 else mix(872,arcy(1169),clip((1652-xx)/483))
            yy+=8*(-1)**i
            snowprint(c,xx,yy,.98 if 10<=i<=13 else .71,.99,(-1)**i*11)
            if i in (9,10,11,13,14,15):
                sparks(c,xx,yy,t-at,16+(i==13)*20,207,.73,0xe5f8fc,i,.54,898)
    under(c,p,y,.76,0x183561)
    if t<14:breath(c,*p.beak(),t-4.72,-1,.77)
    draw(c,p)
    screen(c,0x102d61,.16)
    blot(c,p.x,p.y-169,212,147,0x71f4d9,.079)
    powder(c,t,t*.51,54,656,.78,0xb7f6ff)
