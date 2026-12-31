"""07. Call and response with rain and the bent leaf, then the waterfall."""
from travel import *
RAIN_BEATS=(4.56,5.16,7.94,8.53,10.93,11.24,11.83,12.13)
HAND_BEATS=(6.24,9.02,9.34,9.95,10.25,12.78)
def rainfall(c,t,count,seed=441,rect=(-40,-40,1760,1040),opacity=.61,scale=1,slant=.086):
    rng=Random(seed)
    x,y,w,h=rect
    for k in range(count):
        u=rng.uniform(.56,1.49)
        v=584*scale*u
        xx=x+(rng.random()*w-t*v*slant)%w
        yy=y+(rng.random()*h+t*v)%h
        l=rng.uniform(12,38)*u*scale
        a=rng.uniform(.12,.87)*opacity
        line(c,path((xx,yy),(xx-slant*l,yy+l)),0xd8f2fb,.92*u*scale,a)
def rustle(t,delay):
    dt=t-delay
    return sin(19*dt)*exp(-5.5*dt) if 0<dt<2 else 0
def stems(t):
    # Leaf is rigid at the stem, the distal end lags each impact and rebounds.
    first=sum(rustle(t,v) for v in RAIN_BEATS)
    second=sum(rustle(t,v+.02) for v in HAND_BEATS)
    uncover=smooth(15.27,18.38,t)
    sag=ramp(t,14.14,15.4,15.69,16.41)
    pivot=(1714+422*uncover-21*sag,753-220*uncover+68*sag)
    tilt=1.52+.98*sin(t*2.17)-2.77*first+4.87*second+31*uncover
    u=add(pivot,turn((-1111,-187),tilt))
    return first,second,uncover,pivot,tilt,u
def gesture(t):
    first,second,uncover,pivot,tilt,target=stems(t)
    look,yaw,ang,bend=track(t,[(0,51,42,2,1),(.79,29,31,-9,4),(1.28,67,56,-24,-3),(1.74,61,68,-8,7),
          (2.32,49,56,6,7),(2.83,21,29,-7,2),(3.51,-8,12,8,-6),(4.31,-51,45,-11,0),
          (4.79,-57,48,-16,-3),(5.26,-31,43,13,4),(5.84,-52,37,-7,6),(6.68,-42,31,6,1),
          (7.36,-18,14,11,-1),(8.19,-36,24,-9,-3),(8.77,-51,37,1,5),(9.94,-41,39,7,11),
          (10.59,-62,41,-5,2),(11.37,-26,29,-18,-2),(12.35,-49,38,1,4),(13.37,-18,23,-17,-3),
          (14.18,-63,48,-19,-5),(14.97,-74,56,-8,4),(15.75,-58,51,9,13),(16.51,-76,62,-6,4),
          (17.34,-87,91,2,8),(18.48,-112,99,-4,6),(19.65,-124,121,-11,1),(21.52,-136,138,-14,-2),(23,-150,145,-7,-1)])
    f=-1 if t<3.5 else 1
    p=on(t,431,808,.62,yaw,-look*f,f,tilt=ang if f>0 else -ang,lean=bend)
    p.tailside=1
    if t<3.27:
        q=beat(t,1.3,0,1.81,1.03,2.29,2.59,2.78,3.97,3.21,5)
        stride(p,q*4/5,4,(953,854),(431,808),26,.82,airtime=13)
    if t>15:
        q=beat(t,15.44,0,16.07,.68,16.77,1.76,17.34,2.67,18.34,4)
        stride(p,q,4,(431,808),(796,837),19,.71)
        before=p.size
        p.size*=1-.24*smooth(16.87,19.8,t)
        p.y+=(before-p.size)*177
        p.y+=(.62-p.size)*177
    p.scarfwind=.38+.22*sin(2.92*t)+.36*uncover
    p.scarflift=7*sin(3*t)+11*uncover
    p.blink=max(blink(t,1.27,2.13,3.34,4.77,5.89,7.19,8.49,10.31,11.12,12.63,13.86,14.7,16.18,17.32,18.9),
                ramp(t,.58,.72,.96,1.12),ramp(t,12.87,13.02,13.37,13.57))
    p.mood=beat(t,0,.25,.84,.82,1.46,.94,2.69,-.66,3.54,.67,4.38,.17,5.31,1,6.18,.27,7.42,.93,8.58,.21,10.29,.53,11.26,.88,12.78,.2,14.36,.84,16,-.42,17.29,.73)
    p.open=beat(t,0,.28,.74,.91,1.18,.3,2.67,.63,3.39,.28,4,.12,5.38,.82,6.47,.39,7.48,.12,8.37,.84,9.22,.4,10.41,.91,11.51,.38,12.96,.99,13.42,.63,14.21,.15,14.89,.62,15.87,.27,17.51,.91)
    p.hat+=10*rustle(t,.68)+6*rustle(t,3.05)+3.3*first
    p.eye_y=-.85;p.eye_x=.72*sin(3.14*t)
    squash(p,.31*pulse(t,.77,.13)+.32*ramp(t,2.1,2.68,3.51,4.27))
    p.lift=7*pulse(t,.87,.18)
    if 3.49<t<16.78:
        returning=p.wing
        p.wing=(109+12*sin(3.3*t)-41*uncover,beat(t,3.5,68,4.94,28,5.49,17,6.53,4,7.21,51,8.64,3,10.81,2,11.28,38,12.83,5,13.26,9,14.67,64,15.66,-13))
        p.wing=lerp(returning,p.wing,sweep(t,3.49,3.91)*(1-sweep(t,15.83,16.78)))
        p.far_under=True
        hit=max(pulse(t,j,.155) for j in HAND_BEATS)
        prepare=sum(pulse(t,j-.125,.063) for j in HAND_BEATS)
        p.tilt+=3.8*first+4*second
        p.y+=p.size*(8*prepare-16*hit+5*first)
        setsoles(p,16*hit-8*prepare-5*first)
        p.head_dx+=7*first
        p.lean+=3*hit
        # The leaf rebounds after the contact. Only follow its tip while
        # applying pressure, then bring the wrist back toward the chest.
        touch=local(p,(target[0]+5,target[1]+2));stem=p.shoulder(1)
        goal=lerp(stem,touch,min(1.,228/max(1,dist(stem,touch))))
        # Keep the wrist above the leaf between taps. Only the final
        # few centimetres follow the springing tip on a fast double beat.
        ready=max(ramp(t,5.48,6.07,6.42,6.99),ramp(t,8.33,8.94,10.31,10.98),
                  ramp(t,12.04,12.57,12.96,13.58))
        guide=add(local(p,(604,517)),(0,-21-8*sin(4*t)))
        guide=lerp(stem,guide,min(1.,214/max(1,dist(stem,guide))))
        # Contact is at the leaf position on the beat. Its subsequent
        # recoil is faster than the bird's wrist and should not drag it.
        if hit>0:
            at=min(HAND_BEATS,key=lambda h:abs(t-h))
            aim=local(p,add(stems(at)[-1],(5,2)))
            goal=lerp(stem,aim,min(1.,228/max(1,dist(stem,aim))))
        reach(p,1,lerp(guide,goal,hit),max(ready,hit))
    if 14.8<t<17.28:
        # The far flipper lifts the leaf on the same side as the rain taps.
        # Let go as the stem springs back before crossing the eyes.
        p.far_under=True
        q=local(p,target);root=p.shoulder(1)
        goal=lerp(root,q,min(1.,229/max(1,dist(q,root))))
        reach(p,1,goal,ramp(t,14.87,15.45,15.74,16.48))
    return p

def cascade(c,t):
    # Rills, a main fall and a blossom of spray by the pool.
    for j,(x,y,ex,ey,w) in enumerate([(814,381,776,551,42),(885,309,828,580,61),(955,239,905,583,61),(1038,203,974,599,86),(1088,192,1058,611,77),(1161,187,1111,605,61),(1211,181,1214,602,26),(605,497,659,589,37),(544,484,573,537,35)]):
        ribbon_water(c,[(x,y),(x-37,y+41),(ex-14,ey-101),(ex,ey)],t+.197*j,13 if j>6 else 22,w,.75,34+j)
        if j<7:
            sparks(c,ex,619,(t+.093*j)%.57,12,176,.78,0xf0fffe,j+149,.57,606)
    for j in range(6):mist(c,899+j*123-27*cos(t*2+j),590+27*sin(t*1.11+j),433,174+34*si(t*141+j*94),t,j,.73,-4,0)
    glitter(c,t,(955,667,651,149),n=91,color=0xe0fff5)
    glitter(c,t,(816,637,531,54),n=83,color=0xf7fff3)
    for j in range(8):
        u=(t*1.43+j*.3)%1
        rings(c,932+141*(j%5),670+23*(j//3)+15*sin(19*j),u,49,.74,0xddfcff,.68)
def greenery(c,t,p):
    first,second,uncover,pivot,angle,target=stems(t)
    a=1.37*sin(2.2*t)+2.83*first-15*uncover+1.12*ramp(t,13,13.31,14.53,15.48)
    # A second broad screening leaf at the far side gently opens up.
    shrub(c,'leaf',1851+670*uncover,861-443*uncover,1191,5+23*uncover+1.62*sin(2.15*t),True,(.02,.988))
    # Broad canopy above the traveller.
    shrub(c,'leaf',-21-367*uncover,588-219*uncover,892,a,False,(.029,.975))
    for j,at in enumerate(RAIN_BEATS):
        q=t-at
        if -.48<q<.4:
            x0,y0=add((-21-367*uncover,588-219*uncover),turn((452+(j%2)*147,-405+17*(j%2)),a))
            if q<0:drop(c,x0-73*q,y0+678*q,6.1,11,1.53)
            sparks(c,x0,y0,q,13,216,.62,seed=j+63,life=.39)
    # Overhang in the foreground where the tips collect rain.
    shrub(c,'leaf',*pivot,1152,angle,True,(.024,.975))
    for j,at in enumerate((4.93,5.58,6.28,8.37,9.48,10.08,12.75,13.32,14.13,15.6)):
        q=t-at
        if -.22<q<.84:
            x,y=stems(at)[5];r=max(q,0)
            drop(c,x-27*r,y+1340*r*r,6.3*smooth(-.22,-.02,q),-5,1.21)
            if .32<q<.63:sparks(c,x-12,794,q-.4,6,85,.61,seed=j,life=.24)
    for j,at in enumerate(HAND_BEATS):
        dt=t-at
        if 0<=dt<.38:
            x,y=stems(at)[5]
            sparks(c,x+17,y-7,dt,7,168,.58,seed=33+j,life=.34)
    if 5.47<t<16.82:
        # Fingers cross in front of the end of the leaf.
        with space(c,p.x,p.y,0,p.size*p.flip,p.size):
            arm(c,p,1)
def shot(c,t):
    p=gesture(t)
    a,b,u,piv,theta,target=stems(t)
    if t<6:cam=track(t,[(0,1.923,910,639),(.88,1.851,881,628),(2.53,1.414,607,541),(3.54,1.398,599,532),(5.94,1.428,589,483)])
    elif t<15:cam=track(t,[(6,1.735,553,574),(7.43,1.953,538,591),(9.43,1.867,541,577),(11.24,1.771,543,556),(13,1.71,534,536),(15,1.56,579,513)])
    else:cam=track(t,[(15,1.408,637,539),(16.9,1.324,817,528),(18.59,1.161,900,491),(20.63,1.008,838,473),(23,1.045,866,472)])
    if t<15:
        plate(c,'grove',cam,.68)
        for k in range(3):mist(c,562+k*334,428-32*k,785,154,t,k,.19,-12,-9)
    else:
        plate(c,'jungle',cam,.86*(1-u))
        cascade(c,t)
    screen(c,0x00483f,.15*(1-u))
    wet=beat(t,0,.23,3,.31,6,.38,10,.48,12.48,1,16,.91,20,.55,23,.29)
    rainfall(c,t,342,518,opacity=.72*wet)
    if 15<=t<17.9:shrub(c,'leaf',1720+1172*u,732-99*u,1292,19+2.4*sin(1.4*t),True,(.03,.985))
    yy=854-46*smooth(1.4,3.17,t)+29*smooth(15.44,18.34,t)
    under(c,p,yy,.86,0x132723)
    draw(c,p)
    if t<1.3:
        x,y=gesture(.68).world(gesture(.68).upper((9,-219)))
        if t<.68:drop(c,x+44*(.68-t),y-(.68-t)*617,8,8,1.36)
        sparks(c,x,y,t-.68,15,228,.78,0xf2fffe,33,.42)
    with space(c,0,-641*(1-smooth(1.17,3.18,t))):
        greenery(c,t,p)
    rainfall(c,t,73,872,opacity=.48*wet,scale=1.37)
    dust(c,t,4,n=21,alpha=.57)
    if t>21.63:
        veil=smooth(21.66,23.36,t)
        for j in range(5):mist(c,1095-158*j,644-117*veil+71*sin(j),997+728*veil,233+597*veil,t,2*j+1,veil*.79,-9,0)
