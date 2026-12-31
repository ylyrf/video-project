"""04. From the quay onto a rocking gondola. Both the landing and the drag
traces are calculated in moving frames, with the near gunwale over the feet."""
from travel import *

# The first two pulls carry the boat out of the shadow of the quay.
# It coasts during the water game, then takes the bend under the bridge.
CATCH=(9.28,10.91,20.94,22.64,24.35)
PULL=.79
def impulse(t):
    # Integral of the speed of a hull with linear resistance and a finite
    # drive. A zero slope at the catch prevents a one-frame jolt.
    t=max(0,t)
    return 1-(2.66*exp(-t/2.66)-.34*exp(-t/.34))/(2.66-.34)
def distance_rowed(t):
    return sum(impulse(t-k)*a for k,a in zip(CATCH,(137,148,183,201,187)))

@lru_cache(256)
def nav(t):
    x,y,w=track(t,[(0,1199,751,1284),(1.41,1091,760,1309),(2.97,971,781,1350),(3.63,927,784,1361),(4.76,982,779,1353),(5.7,955,784,1355),(6.42,936,783,1361),(7.58,921,787,1364),(8.49,939,784,1363),(9.82,968,780,1353)])
    if t>8.49:
        d=distance_rowed(t)
        d1=min(d,258)
        into=max(0,d-258)
        # A continuous change in the projection of the direction of travel.
        # The vanishing point pulls in the bow as the boat turns up the canal.
        x=939+21*(1-exp(-1.14*(t-8.49)))+d1+74*(1-exp(-into/93))-.121*into
        water=smooth(11.03,17.82,t)
        depth=1-exp(-into/513)
        y=784-15*sin(d1*pi/205)+2*water-301*depth
        w=1363+44*water-1124*depth
    a=sin(2.6*t)*.55+sin(1.21*t)*.45
    for hit,strength in [(3.72,3.4),(7.56,3.47),(14.05,1.16),(17.53,1.22)]:
        if t>hit:a-=strength*sin((t-hit)*6.8)*exp(-(t-hit)*1.65)
    for hit in CATCH:
        a+=.87*pulse(t,hit+.19,.26)-.72*pulse(t,hit+.82,.29)
        y+=4*pulse(t,hit+.28,.31)-3*pulse(t,hit+.79,.33)
    return x,y+4*sin(2.41*t)+11*pulse(t,7.8,.21),w/1360,a
def fore(t):
    return 1-.23*smooth(20.6,25.8,t)+.015*sin(2.76*t)*ramp(t,9,10,19,21)
def boatpoint(t,pt):
    x,y,z,r=nav(t)
    return add((x,y),mul(turn((pt[0]*fore(t),pt[1]),r),z))
def wake(c,t):
    x,y,z,r=nav(t)
    drift=smooth(8.69,10.23,t)
    speed=clip((distance_rowed(t)-distance_rowed(t-.18))/13)
    # Successive points belong to the water, not the translating stern.
    for k in (-1,1):
        for j in range(6):
            lag=((t-.34*j)*.49)%1
            u=t-1.97*lag
            a,b=boatpoint(u,(-494,3+13*k))
            a-=92*lag
            b+=k*(18*lag+38*lag**2)+3*sin(4*t+9*j)
            sp=.66+.34*speed
            pts=[(a-114*z,b+k*18),(a-70*z,b+k*4+6),(a-29*z,b-5),(a+33*z,b-k*15)]
            brush(c,pts,(2.5+2*speed)*z,0xffedbb,sp*sin(pi*lag)*(.14+.65*drift))
    for u in (.22,.48,.69):
        px,py=boatpoint(t-u*.68,(492-203*u,4+17*u))
        brush(c,[(px-72*z,py+7),(px-49*z,py+5),(px+18*z,py),(px+57*z,py-12)],3.5*z,0xffffe6,.6*speed)
def hull(c,t,front=False):
    x,y,z,r=nav(t)
    if not front:wake(c,t)
    with space(c,x,y,r,z*fore(t),z):
        if front:
            # Inked rim follows the inner curvature of the forward board.
            q=closed((-656,-293),(-615,-114,-503,-78,-186,-67),(31,-60,482,-57,584,-159),(649,-226),(670,29),(-658,39))
            with mask(c,q):stamp(c,load('gondola'),0,-188,1360)
        else:
            contact(c,17,-1,576,29,0x152436,.69)
            with space(c,0,-6,0,1,-.67):
                stamp(c,load('gondola'),0,-188,1360,None,.24)
            stamp(c,load('gondola'),0,-188,1360)
    if front:
        glitter(c,t,(x-530*z,y-5,1020*z,16),370,56,0xffebb6,.79)
def dock(c,t):
    shift=beat(t,0,0,9,0,9.89,-47,12,-837)
    if t>11.89:return
    with space(c,shift,0):
        w=734;h=w*941/1672
        # Solid quay, redrawn edge down to the water.
        with space(c,310,554+h*.43,0,1,-.45):
            stamp(c,load('pier'),0,-h*.43,w,None,.15)
        contact(c,289,728,404,21,0x172633,.69)
        stamp(c,load('pier'),310,554,w)
        # Tether goes taut when the boat swings out, then drops on the pier.
        end=add(boatpoint(t,(-608,-236)),(-shift,0))
        loose=beat(t,0,48,3,79,3.97,36,4.55,11,5.22,5,6.39,44,7.19,35,8,31,8.4,25)
        end=lerp(end,(467,612),smooth(8.64,9.57,t))
        q=path((30,453),(193,493+loose,269,end[1]+loose,*end))
        line(c,q,0x492d1b,8,.94,.87);line(c,q,0xbe8a53,5.1,1,.42)
        line(c,q,0xffedb4,1.3,.9,.33)
def embark(t):
    p=on(t,0,0,.571,68,51)
    q=beat(t,0,0,.61,.71,1.08,1.87,1.61,2.93,2.21,4)
    stride(p,q,4,(93,604),(456,613),17,.71)
    p.yaw=beat(t,0,61,2.6,69,3.6,47,4.27,22,5,39,5.94,61,6.57,71,7.51,54,8.28,62)
    p.look=beat(t,0,56,2.37,68,2.92,47,3.66,56,4.22,8,4.79,-14,5.48,61,6.72,65,7.22,48,7.88,20,8.24,57)
    p.tilt+=beat(t,0,1,1.98,5,2.42,15,3.76,19,4.09,-6,4.66,13,5.06,0,5.48,9,6.45,15,7.24,-6,7.87,9,8.32,-4)
    p.blink=blink(t,.47,1.64,2.74,4.19,5.37,6.8,7.69)
    p.open=beat(t,0,.31,2.5,.61,3.42,.18,3.96,.75,4.19,.88,5.31,.29,6.15,.22,7.58,.72,8.2,.42)
    p.mood=beat(t,0,.26,3.27,-.67,4.28,1,5.4,.55,6.57,-.74,7.73,.9,8.32,.14)
    p.eye_y=.93*ramp(t,1.84,2.16,3.89,4.31)+.76*ramp(t,5.07,5.53,6.88,7.21)
    if t>=1.89:
        prior=(p.lean,p.wing,p.feet)
        ext=beat(t,2.4,0,3.02,.41,3.59,.98,3.84,1,4.11,.74,4.39,.16,4.94,0)
        test=ramp(t,3,3.77,3.9,4.2)
        p.x+=42*ext-11*pulse(t,4.47,.2)
        p.lean=beat(t,2.23,4,2.81,7,3.22,0,3.79,9,4.22,-11,4.57,-6,4.97,2,5.67,10,6.65,7,7.32,13,7.82,-4,8.12,2)
        p.wing=track(t,[(2.3,112,61),(3.41,157,24),(3.93,211,-43),(4.33,174,-51),(4.81,119,61),(5.76,87,63),(6.55,166,-24),(7.33,195,-27),(7.73,148,-37),(8.19,135,32)])
        knee=47*pulse(t,3.21,.24)+83*pulse(t,4.12,.19)
        dst=lerp((493,603),boatpoint(t,(-364,-157)),test)
        p.feet=(localfoot(p,(417,603,0)),localfoot(p,(dst[0]+39*(ext-test),dst[1]-knee,-.56*knee)))
        settle=sweep(t,1.89,2.60)
        p.lean=mix(prior[0],p.lean,settle)
        p.wing=lerp(prior[1],p.wing,settle)
        p.feet=tuple(tuple(mix(a,b,settle) for a,b in zip(leg0,leg1))
                     for leg0,leg1 in zip(prior[2],p.feet))
        p.hat+=11*pulse(t,4.18,.16)
        p.toe=(0,knee/142)
        p.camangle+=19*sin(t*12)*ramp(t,3.72,4.06,4.74,5.32)
        squash(p,.27*pulse(t,6.55,.24))
    if t>6.42:
        d=smooth(6.58,7.74,t)
        land=boatpoint(t,(-202,-84))
        p.x=mix(p.x,land[0],d)
        p.y=mix(p.y,land[1]-p.size*177,d)-95*sin(pi*d)**.81+23*pulse(t,7.76,.16)
        p.feet=(localfoot(p,(*lerp((417,603),boatpoint(t,(-242,-113)),smooth(6.82,7.87,t)),33*sin(d*pi))),
                localfoot(p,(*lerp((493,603),boatpoint(t,(-164,-111)),smooth(6.46,7.59,t)),-34*sin(d*pi))))
        for k in range(2):
            f=list(p.feet);u,v,r=f[k];f[k]=(u,v-(184-38*k)*sin(d*pi),r);p.feet=tuple(f)
        p.feet=tuple((x0,y0+31*d,r) for x0,y0,r in p.feet)
        p.sy*=1-.18*pulse(t,7.74,.18);p.pack+=15*sin(t*10)*ramp(t,6.81,7.26,8.1,8.43)
    p.scarfwind=.83
    return p
def aboard(t):
    x,y,z,a=nav(t)
    xx,yy,scale,lean,tilt,yaw,look=track(t,[
        (8.16,-202,-84,.571,3,-3,61,52),(8.55,-163,-95,.578,9,11,55,47),
        (9.09,-113,-100,.587,3,7,36,27),(9.53,-104,-92,.597,1,8,41,21),
        (9.92,-108,-96,.6,-5,-5,42,49),(10.87,-97,-96,.61,-3,-13,42,73),(11.92,-92,-98,.616,7,6,39,47),
        (12.87,-72,-78,.627,14,9,37,36),(13.64,-43,-64,.641,24,14,32,29),
        (14.09,-31,-48,.645,35,19,39,36),(14.71,-54,-61,.646,20,13,37,48),
        (15.22,-63,-67,.645,9,1,28,26),(15.87,-65,-71,.64,8,7,27,19),
        (16.56,-63,-64,.64,16,11,31,33),(17.21,-37,-55,.65,27,12,44,38),(17.9,-26,-46,.64,32,14,38,40),
        (18.95,-64,-52,.636,26,8,16,-16),(19.68,-102,-66,.636,17,4,12,-44),
        (20.42,-123,-84,.62,6,3,42,47),(21.05,-126,-95,.605,4,-3,45,52),(22.38,-136,-95,.592,-2,3,52,42),(23.79,-127,-98,.588,-4,1,55,61),(25.16,-123,-100,.58,-1,-4,56,61),(26.03,-112,-98,.579,1,-12,55,76)])
    f=1
    yy+=24*smooth(8.16,8.88,t)-6*smooth(9,9.52,t)
    p=on(t,*boatpoint(t,(xx,yy)),z*scale,abs(yaw),look*f,f,tilt=(tilt+a)*f,lean=(lean+a)*f)
    p.tailside=f
    p.scarfwind=.58+.35*smooth(9.03,11.35,t)
    p.scarflift=5+8*sin(2.68*t)
    sit(p,smooth(8.55,9.62,t),(5+6*sin(t*5),9+9*sin(t*4)))
    p.lean+=2*sin(t*2.8)
    p.blink=max(blink(t,8.63,9.67,11.14,12.29,13.48,14.93,15.68,16.83,18.45,19.41,20.87,22.27,23.87,25.1),ramp(t,15.92,16.04,16.24,16.5))
    p.open=beat(t,8,.67,8.97,.27,9.53,.17,9.81,.85,11.63,.71,12.49,.31,13.92,.11,14.55,.33,15.42,.84,16.09,.96,16.8,.31,17.87,.62,19.4,.79,20.9,.27,22,.61,23.3,.29,25.2,.57)
    p.mood=beat(t,8,.29,9.01,-.51,10,.61,13.85,-.51,15.32,.97,16.09,.24,17.38,-.31,18.31,.23,21,.69,22.7,.31)
    p.eye_y=ramp(t,11.53,12.31,15.09,15.62)+.76*ramp(t,16.47,17.02,22.38,23.22)
    p.wing=track(t,[(8,135,32),(8.61,89,61),(9.79,88,76),(10.77,119,39),(11.42,108,51),(13,72,41),(14.61,66,15),(15.43,49,26),(16.49,85,39),(17,39,-21),(19.33,120,-36),(20.07,94,34),(21,108,64),(22.63,113,71),(25.86,86,56)])
    # Press down on the rim before sitting. Slide the far wing up the grip.
    if t<8.96:
        reach(p,0,local(p,boatpoint(t,(xx-59,-158))),ramp(t,8.29,8.56,8.63,8.94))
    if 12.36<t<20.04:
        u,v=waterline(t)
        # Move the chest over the gunwale. The reach comes from rolling the
        # shoulder forward and shifting weight across the seat, not wing length.
        lunge=ramp(t,11.52,13.51,14.21,15.31)
        sweep=ramp(t,15.45,17.17,17.64,18.93)
        trail=ramp(t,18.22,18.96,19.27,20.02)
        lunge*=smooth(12.36,12.97,t)
        p.x+=z*(53*lunge+77*sweep-17*trail+23*ramp(t,14.6,15.4,16.4,17.07))
        p.y+=z*(22*lunge+21*sweep+19*trail)
        p.lean+=10*lunge+11*sweep-4*trail
        p.tilt+=6*lunge+6*sweep
        p.sy*=1-.083*lunge-.084*sweep-.06*trail
        p.head_dy+=17*lunge+23*sweep+9*trail
        weight=ramp(t,12.4,12.94,19.38,19.99)
        low=max(ramp(t,12.71,13.81,14.43,15.16),ramp(t,16.51,17.54,19.29,19.93))
        p.lean=mix(p.lean,54-14*trail,.7*low)
        p.yaw=mix(p.yaw,63-38*trail,.68*low)
        p.camangle-=14*low
        p.camlift+=17*low
        p.camoff-=33*low
        # Lean from the hips over the gunwale. The shoulder stays attached.
        p.shoulder_delta=((0,24*low+12*trail),(0,0))
        target=boatpoint(t,(u,v))
        off=sub(target,p.world(p.shoulder(0)))
        span=hypot(*off)
        if span>p.size*212:
            adjust=mul(off,weight*(1-p.size*212/span))
            p.x+=adjust[0];p.y+=adjust[1]
        p.y=min(p.y,y-p.size*(117-15*low))
        reach(p,0,local(p,target),weight)
        if low>.001:
            # The far wing braces against the seat, behind the rim.
            reach(p,1,add(p.shoulder(1),(-43,58)),low)
    if grip_time(t)>0:rowing_pose(p,t)
    return p
def grip_time(t):
    return max(sweep(t,8.41,8.96)-sweep(t,12.16,12.61),sweep(t,19.89,20.39))
def paddling(t):
    return max(sweep(t,8.91,9.38)-sweep(t,11.78,12.18),sweep(t,20.36,20.94))
def stroke_axis(t):
    # Return a handle and a submerged blade. Pull while the blade is nearly
    # stationary in the water, then feather it back through the air.
    active=paddling(t)
    start=max((k for k in CATCH if k<=t),default=CATCH[0])
    if 12.33<t<20.94:start=CATCH[2]
    dt=t-start
    f=smooth(.008,PULL,dt)
    next_at=min((k for k in CATCH if k>start),default=26.13)
    reset=smooth(PULL,next_at-start,dt)
    swing=clip(f-reset)
    air=sin(pi*reset)
    # Put the toe of the blade into the canal just before the pull.
    wet=ramp(dt,0,.144,.661,.932)
    lift=27*air+43*(1-wet)
    bx=54-75*swing+8*air
    by=36-lift
    dx=mix(58,-62,swing)
    height=sqrt(268*268-dx*dx)
    handle=lerp((-48,-96),(bx-dx,by-height),active)
    # In recovery rotate the oar about its handle, never change its length.
    theta=mix(5.1,degrees(atan2(height,dx)),active)
    if 0<active<1:
        handle=(handle[0],min(handle[1],-7-268*si(theta)+wet*43*active))
    blade=add(handle,turn((268,0),theta))
    return boatpoint(t,handle),boatpoint(t,blade),wet*active
def rowing_pose(p,t):
    g=grip_time(t)
    value=paddling(t)
    drive=sum(pulse(t,k+.05,.29)-.68*pulse(t,k+.78,.34) for k in CATCH)
    p.lean+=12*drive+11*g*(1-value)
    p.tilt+=6*drive+10*(g-value)
    p.head_dy+=8*(1-value)*g
    p.scarflift+=8*drive
    p.camangle+=10*drive
    p.yaw=mix(p.yaw,57,g*.86)
    p.look=mix(p.look,45+8*drive,g*.36)
    top,tail,wet=stroke_axis(t)
    # Lower grip belongs to the near wing. Both grips remain on the shaft
    # even if the boat rolls, pitches, or moves into depth.
    p.botharms=True
    p.grip=g*.64
    p.shoulder_delta=((0,0),(0,8*g))
    for i,d in enumerate((.29,.024)):
        target=lerp(top,tail,d)
        if i==0:
            dist0=sub(target,p.world(p.shoulder(0)))
            n=hypot(*dist0)
            if n>225*p.size:
                p.x+=g*dist0[0]*(1-225*p.size/n)
                p.y+=g*dist0[1]*(1-225*p.size/n)
        reach(p,i,local(p,target),g)
def paddle(c,t,p):
    a,b,wet=stroke_axis(t)
    x,y,z,r=nav(t)
    dx,dy=sub(b,a)
    angle=degrees(atan2(dy,dx))
    with space(c,*a,angle,hypot(dx,dy)/268,z):
        pole=closed((-4,-5),(151,-6),(194,-8),(195,7),(0,6))
        fill(c,pole,wash('ochre',.55));edge(c,pole,2.7,0x522d1c,.95)
        brush(c,[(1,-2),(43,-3),(110,-2),(185,-3)],3.5,0xffdfa4,.88)
        fill(c,ell(0,0,7.5,19),wash('hide',.6));edge(c,ell(0,0,7.5,19),2.7)
        for i in range(4):
            line(c,path((153+5*i,-7),(152+5*i,7)),0x573421,4,.83,.7)
        blade=closed((175,-6),(199,-12,196,-24,224,-23),
                     (259,-25,268,-19,268,0),(268,22,259,25,226,24),
                     (198,23,200,12,175,6))
        fill(c,blade,wash('ochre',.56));edge(c,blade,3.2,0x4d2b19)
        fill(c,blade,shader((181,0),(259,0),[0x32602e14,0x122e1812,0x70321e0c]))
        brush(c,[(177,0),(203,0),(229,-1),(262,0)],2.8,0x82441f,.78)
        brush(c,[(196,-12),(211,-24),(251,-20),(261,-13)],3.1,0xffebba,.8)
        for j in (-1,1):brush(c,[(204,11*j),(218,7*j),(240,5*j),(254,9*j)],1.5,0x8c532b,.72)
        if wet>.03:
            with mask(c,blade):
                fill(c,poly([(268-34*wet,-28),(280,-27),(280,28),(267-34*wet,28)]),0x28635f,.78*wet)
    if wet>.05:
        k=lerp(b,a,.116*wet)
        for j in (-1,0,1):
            x0,y0=add(k,(-11*j,5*j))
            brush(c,[(x0-47*z,y0),(x0-34*z,y0-6),(x0+15*z,y0+5),(x0+36*z,y0-3)],3*z,0xfff6d2,.91*wet)
    # Ripples and lift-off drops stay at their old world-space contacts.
    for k in CATCH:
        for phase in (.093,.49,.731):
            age=t-(k+phase)
            if not 0<=age<1.36:continue
            handle,blade,contact=stroke_axis(k+phase)
            u,v=lerp(blade,handle,.109*contact)
            rings(c,u-age*12,v+age*6,age,93*z,.93,0xffe6a7,1.36,.156)
            sparks(c,u,v,age,6,151,.52*z,0xfff7d9,33,.34,844)
            if phase>.7 and age<.35:
                drop(c,u+22*age,v-153*age+478*age*age,4.4*z,6,1.17)
    if p is not None and grip_time(t)>.001:
        with space(c,p.x,p.y,0,p.size,p.size):
            for k in (1,0):
                pt=fingertip(p,k)
                with mask(c,ell(*pt,64,63)):arm(c,p,k)
def waterline(t):
    return track(t,[(11.33,-99,-123),(12.55,-3,-89),(13.22,69,-49),(13.83,93,5),(14.29,92,12),(14.72,56,-41),(15.21,70,-193),(15.72,88,-167),(16.36,79,-108),(16.96,148,-52),(17.42,121,9),(17.96,79,12),(18.69,-61,8),(19.29,-184,4),(19.9,-198,-67),(20.54,-165,-123)])
def play(c,t,p):
    if t<11.45 or t>=20.72:return
    # Two different strokes. Surface circles live on after the hand has left.
    for i,at in enumerate((13.82,14.05,14.33,17.31,17.68,18.05,18.41,18.84,19.27)):
        q=t-at
        if 0<=q<1.81:
            u,v=waterline(at)
            x,y=boatpoint(at,(u,7))
            rings(c,x-q*72,y+q*9,q,117,.83,0xffefaf,1.41)
            sparks(c,x,y+6,q,11 if i<3 else 7,193,.68,0xfff9dd,i+5,.42,908)
            if i>2:twinkle(c,x-54*q,y+12,t,.89,.87*sin(pi*q/1.8))
    for i,start in enumerate([14.69,14.95,15.29,15.61,19.58,19.77]):
        q=t-start
        if 0<q<.57:
            x,y=boatpoint(start,waterline(start))
            yp=y+879*q*q+23*q
            if yp<792:drop(c,x+42*q,yp,6.9-2.6*q,-11,1.29)
def shot(c,t):
    if t<6:cam=track(t,[(0,1.008,842,472),(1.61,1.09,775,498),(2.61,1.28,672,529),(4.16,1.416,597,494),(6,1.353,630,476)])
    elif t<12:cam=track(t,[(6,1.144,754,498),(7.61,1.198,802,512),(9.21,1.24,876,531),(12,1.19,963,525)])
    elif t<20:cam=track(t,[(12,1.544,1076,575),(14.49,1.504,1115,604),(15.48,1.558,1131,596),(17.24,1.521,1146,611),(19.96,1.491,1109,587)])
    else:cam=track(t,[(20,1.319,1071,552),(21.94,1.216,1008,528),(23.36,1.126,921,489),(25.97,1.008,839,472)])
    plate(c,'lagoon',cam,.76*ramp(t,11.3,12.11,19.56,20.47))
    glitter(c,t,(57,535,1559,381),n=207,alpha=.81)
    glitter(c,t,(1128,491,181,442),n=144,color=0xffffda)
    for i in range(2):
        swift(c,436+57*t-32*i,249-21*sin(.92*t+2*i)+18*i,t+.26*i,-5,.81,0x3d3434,.86)
    if t<2.1:rings(c,781,639,t+.24,176,.88,0xffffd2,1.58)
    if t>19.3:
        a=smooth(19.3,24.41,t)
        for k in range(10):
            u=(t*.55+k*.1)%1
            xx=1129-997*u;yy=671+88*u+25*sin(pi*u)
            brush(c,[(xx-163,yy+21),(xx-58,yy+7),(xx,yy-5),(xx+199,yy-8)],(2+3*a),0xffdf93,.87*sin(pi*u))
        glitter(c,t,(172,694,839,73),n=83,color=0xffeca2,alpha=a)
    hull(c,t)
    if grip_time(t)<=.001:paddle(c,t,None)
    if t<12:dock(c,t)
    p=embark(t) if t<8.17 else aboard(t)
    if t<7.6:under(c,p,614,.73*smooth(7.11,6.54,t))
    else:under(c,p,boatpoint(t,(-145,-92+19*smooth(8.3,9.92,t)))[1],.88)
    # The near gunwale is a solid depth boundary. Only the active flipper
    # crosses it. The seated feet always remain inside the bottom of the boat.
    if t>=7.32:
        with mask(c,poly([boatpoint(t,pt) for pt in [(-830,-1280),(827,-1280),
                             (827,-31),(-830,-31)]])):
            draw(c,p)
    else:draw(c,p)
    if t>7.32:
        # Stern is still behind the dock until the boat departs.
        with mask(c,poly([(676-822*smooth(9.36,12,t),-10),(1950,-10),(1950,1010),(676-822*smooth(9.36,12,t),1010)])):
            hull(c,t,True)
        if grip_time(t)>.001:paddle(c,t,p)
        if 12.38<t<20.03:
            with mask(c,poly([boatpoint(t,q) for q in ((-840,-93),(826,-93),(826,250),(-840,250))])):
                with space(c,p.x,p.y,0,p.size*p.flip,p.size):arm(c,p,0)
            play(c,t,p)
    if t>20:
        # Dark shoulder of the bridge sweeps past, throwing a short shadow across the canal.
        q=smooth(20.17,23.19,t)
        screen(c,0x283036,.28*sin(q*pi))
        with space(c,1782-2521*q,0):
            arch=closed((-122,-66),(1056,-64),(966,35),(486,-12,113,89,88,632),(57,1198),(-112,1272))
            fill(c,arch,wash('hide',3));fill(c,arch,0x251e27,.6);edge(c,arch,8,0x4e3327)
            for i in range(12):
                v=i*105
                line(c,path((-121,v),(56,v-28)),0xb9967b,4,.46,2.1)
            line(c,path((929,11),(452,2,64,89,62,610),(49,1052)),0xb78e68,19,.37,3)
    dust(c,t,5,n=20)
