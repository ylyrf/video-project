"""03. A race against an inseparable rival. Silhouette comes from the same live pose."""
from travel import *

def rival(t):
    # Moving toward screen left. The weight crosses feet twice, then there is a
    # quite deliberate stillness before the two-and-a-half second sprint.
    yaw,look,tilt,lean=track(t,[(0,45,59,-4,0),(2.27,38,44,-8,0),(3.14,17,-26,-14,-3),(4.22,18,4,5,2),
          (4.84,41,45,12,7),(5.6,53,59,18,10),(6.49,53,61,17,8),(7.19,53,55,12,-4),(7.62,55,65,12,4),
          (7.89,48,52,18,7),(8.56,22,3,-9,-4),(9.26,29,-26,-3,-3),(9.76,39,43,9,4),(10.19,55,64,11,-9),
          (10.58,54,51,18,1),(11.09,41,50,7,6),(11.76,28,11,1,0),(12.24,46,52,7,4),
          (13.24,66,62,11,13),(14.19,72,65,4,20),(14.63,68,54,-5,13),(15.22,61,58,-1,6),
          (16.05,54,66,3,5),(16.64,69,61,12,8),(17.16,65,53,18,18),
          (17.58,34,63,12,24),(17.97,12,37,-6,-10),(18.34,11,-6,7,13),(18.64,18,-22,-12,-8),
          (19.09,39,12,8,5),(19.73,54,57,17,5),(20.6,23,-7,4,-1),(21.64,30,35,9,2),
          (22.62,53,62,15,5),(23.05,51,52,-5,0),(24.21,37,31,-12,-2),(25.11,19,-29,-19,0),(26,101,122,-3,1)])
    p=on(t,1236,719,.548,yaw,look,-1,lean=lean,tilt=tilt)
    if t<3.5:
        q=beat(t,-.9,0,0,1.7,1.3,4.82,1.89,6,2.47,7,3.02,8)
        stride(p,q,8,(1829,772),(1236,719),20,.72,stepside=-1)
    p.scarfwind=.56+.14*sin(t*2)
    p.open=beat(t,0,.36,3.21,.43,4.16,.26,4.98,.82,5.81,.36,6.79,.11,7.92,.66,8.72,.35,9.53,.1,10.75,.72,11.6,.29,
                12.64,.15,13.24,.07,14.36,.21,14.86,.89,16.82,.92,17.41,.51,17.95,.99,18.44,.6,19.42,.24,20.8,.21,22,.86,23,.39,24.28,.9,25.88,.32)
    p.blink=blink(t,.83,2.45,4.23,5.23,6.45,7.85,8.61,10.59,11.17,12.27,14.29,16.23,17.61,18.97,20.12,21.55,22.62,24.75,25.43)
    p.eye_y=.93*ramp(t,4.12,4.45,7.65,8.51)+.79*ramp(t,9.35,9.78,11.12,11.39)+.9*ramp(t,19.07,19.56,22.87,23.12)
    p.eye_x=beat(t,0,1,2.9,-1,5.2,1,8.2,1,8.8,-1,9.6,1,16.9,1,18,0,18.7,-1,19.4,1,20.3,-1,21.5,1,24.6,-1)
    p.mood=beat(t,0,.23,3.9,.08,5.32,.97,6.28,-.31,6.92,-.71,7.83,.88,8.79,.26,9.69,-.64,10.82,.96,11.64,.46,12.62,-.84,14.1,-.83,14.83,.38,17.24,.89,19.5,.87,21.91,.28,23.43,.3)
    if 5.8<=t<12.51:
        # Only the forward foot plays with the shadow. The heel of the
        # supporting foot rolls on the second tap, never passing through it.
        aa=beat(t,6.32,0,6.79,.06,7.36,.68,7.78,1,7.97,.95,8.61,0)
        bb=beat(t,9.32,0,9.84,.27,10.24,.89,10.54,1,10.68,.91,11.31,0)
        lift1=65*pulse(t,7.23,.301)+31*pulse(t,8.24,.193)
        lift2=75*pulse(t,10.06,.278)+49*pulse(t,10.93,.191)
        touch=pulse(t,7.8,.132)+pulse(t,10.57,.152)
        shift=12*pulse(t,6.94,.32)+16*pulse(t,9.82,.30)-15*aa-24*bb
        p.x+=shift
        ankle=shift/p.size
        toe=22*touch-27*lift1/65-37*lift2/75
        heel=19*pulse(t,10.54,.28)
        p.feet=((-64+ankle+heel*.08,159-heel*.49,heel),
                (69+ankle+113*aa+141*bb,158-lift1-lift2-31*abs(si(toe)),toe))
        p.toe=(.02*heel,.0037*(lift1+lift2))
        p.wing=(110+52*aa+34*bb,70-94*aa-50*bb)
        p.tilt+=3*aa+2*bb
        p.scarflift+=5*aa+9*bb
        squash(p,.081*aa+.071*bb+.055*touch)
        p.blink=max(p.blink,.96*pulse(t,9.14,.08))
    if 12.34<=t<14.12:
        gather=smooth(12.42,13.08,t)
        p.wing=(108+46*gather,72-53*gather)
        squash(p,.36*gather)
    if t>=14.12:
        q=beat(t,14.12,0,14.6,.95,15.07,2.28,15.55,3.32,15.97,4.10,
                   16.52,5.91,16.97,7.15,17.44,8)
        start=smooth(14.49,14.12,t)
        p.wing=(108+46*start,72-53*start)
        stride(p,q,8,(1236,719),(510,752),38,1.02,airtime=19)
        p.y-=44*sin(pi*q/8)**2
        if t<14.49:squash(p,.36*start)
        # A single suspended stride. Hold the flight pose past the apex
        # before folding into the landing. No running in midair.
        jump=sweep(t,15.09,15.47)*(1-sweep(t,15.61,15.98))
        # The arms open before take-off and float down after the feet
        # make contact. Their arc must not follow every running swing.
        hands=sweep(t,14.94,15.48,.36)*(1-sweep(t,15.55,16.37,.40))
        flight=clip((t-15.145)/.775)
        if hands:
            held_a=(206+8*flight,-47+9*flight)
            rest=lerp(p.wing,(132,36),sweep(t,15.02,15.44)*(1-sweep(t,16.08,16.52)))
            p.wing=lerp(rest,held_a,hands)
        if jump:
            height=81*sin(pi*flight)**1.13
            p.y=mix(p.y,p.floor-p.size*181-44*sin(pi*q/8)**2,jump)-height
            p.lean=mix(p.lean,1+6*flight,jump)
            p.look=mix(p.look,42+6*flight,jump)
            p.tilt=mix(p.tilt,-11+13*flight,jump)
            p.air=jump;p.sit=.12*jump
            p.open=mix(p.open,.96,jump)
            p.yaw=mix(p.yaw,37,jump)
            p.scarflift+=14*jump
            held=((-38+32*flight,108+19*flight,-82+9*flight),
                  (166-18*flight,82+37*flight,-57+20*flight))
            p.feet=tuple(tuple(mix(a,b,jump) for a,b in zip(v,w)) for v,w in zip(p.feet,held))
            p.toe=(mix(p.toe[0],.95,jump),mix(p.toe[1],.83,jump))
            p.shownear=jump>.29
            p.sy=mix(p.sy,1.022,jump)
        if t>16.79:
            w=smooth(16.79,17.43,t)
            a,b=track(t,[(16.75,104,49),(17.19,145,-28),(17.55,164,9),(17.94,193,-48),
                     (18.29,141,26),(18.61,173,-22),(18.97,141,31),(19.44,108,64),
                     (20.27,84,51),(21.28,117,56),(22.78,94,75),(24.5,117,62),(25.8,94,41)])
            p.wing=(mix(p.wing[0],a,w),mix(p.wing[1],b,w))
            p.hat+=8*sin(15*t)*ramp(t,17.21,17.51,18.42,18.96)
            p.camangle+=19*sin(t*10)*ramp(t,17.11,17.51,18.53,19.14)
            f=ramp(t,17.26,17.6,18.13,18.48)
            p.feet=(tuple(mix(a,b,f) for a,b in zip(p.feet[0],(-143,92,41))),p.feet[1])
            squash(p,.19*pulse(t,17.56,.23))
            p.scarflift+=17*pulse(t,17.76,.47)
        bow(p,ramp(t,23.06,23.5,23.82,24.41))
    return p
def camera_move(t):
    if t<6:return track(t,[(0,1.47,609,329),(1.73,1.146,801,425),(3.23,1.054,870,483),(5.96,1.301,1028,556)])
    if t<12:return track(t,[(6,1.63,1035,581),(7.56,1.78,1056,593),(8.62,1.696,1046,582),(10.37,1.793,1054,591),(11.92,1.69,1081,583)])
    if t<21:return track(t,[(12,1.46,1061,561),(13.99,1.55,1125,584),(14.66,1.385,1029,536),(15.71,1.21,846,504),(16.84,1.387,709,565),(17.55,1.56,663,590),(18.41,1.545,656,571),(20.97,1.49,665,563)])
    return track(t,[(21,1.214,711,537),(23.08,1.163,724,519),(24.33,1.09,775,493),(26,1.1,835,479)])
def canopy(c,t):
    # Soft wash of dappled shade moves off the paving as the cloud passes.
    x=beat(t,0,110,14.18,91,16.1,332,17.14,476,18.61,595,20.38,641,21.47,563,22.29,175,23.12,-202)
    rng=Random(26)
    with mask(c,poly([(0,596),(1672,510),(1672,998),(0,998)])):
        shade(c,x-117,789,542,265,0x404655,.22)
        for i in range(93):
            u=x-158+rng.uniform(-361,394)+sin(3*t+i)*6;v=779+rng.uniform(-198,163)+cos(t*2.61+i)*6
            blot(c,u,v,rng.uniform(17,80),rng.uniform(13,35),0x39474c,rng.uniform(.04,.178),i*171+sin(t*3+i)*7)
def shot(c,t):
    p=rival(t)
    plate(c,'spring',camera_move(t))
    glitter(c,t,(107,394,1367,99),n=128)
    for k in range(9):
        u=(102+196*k-15*t)%1520+66;v=431+43*sin(k*2+1)+3.8*sin(t*2+k)
        with space(c,u,v,7*sin(2*t+k),1,.41):petal(c,0,0,.96,k*175,.91,0xffb4ae)
    canopy(c,t)
    blossom_fall(c,t,42,39,.93,(-12,-38,1706,932),.88,-1)
    yy=p.floor if p.floor is not None else 719
    if t>14.1:
        u=clip((1236-p.x)/726)
        yy=719+33*u-44*sin(pi*u)**2
    shadeop=1-ramp(t,16.36,17.73,20.95,22.78)
    sy=.312
    skew=-2.37
    glass(c,p,yy,.45*shadeop,0x494657,skew,sy)
    under(c,p,yy,.54,0x54464c)
    if t<5.16:
        x,y=track(t,[(0,227,28),(1.19,557,231),(2.01,716,332),(3.12,1056,510),(3.95,969,661),(4.51,1002,781),(5.16,978,827)])
    else:
        x,y=track(t,[(5.16,978,827),(7.61,974,827),(8.04,907,789),(8.97,908,812),(10.48,883,810),(11.31,798,756),(13.83,741,783),(15.45,483,678),(17,349,562),(19.26,296,706),(22.48,251,812),(23.64,237,822),(24.26,319,519),(24.69,528,334),(25.11,709,444),(25.89,688,448)])
    petal(c,x,y,1.85,23+53*si(t*119)*(1-ramp(t,4.94,5.18,7.51,7.83)),.99,0xf37787)
    if t>7.6:
        for j,(at,u,v) in enumerate([(7.82,1132,719),(10.54,1114,719),(14.6,1140,696),(16.1,609,701),(17.31,449,752)]):
            for k in range(6):
                q=t-at-.03*k
                if 0<q<.91:
                    w=u+sin(k*12+1)*86*q-73*q;h=v-(23+11*k)*sin(pi*q/.91)
                    petal(c,w,h,1+j*.07,326*q+k*154,.94,0xffbbb7)
    draw(c,p)
    if t>25:rings(c,704,445,t-25.09,81,.9,0xfff8dd,.87)
    dust(c,t,7,n=19)
    blossom_fall(c,t,6,13,.81,(-12,-9,1710,977),1.41,-1)
