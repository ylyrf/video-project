"""16. Reprise. The picture in the camera is exposed from the actual laughing
pose. Hold the last shot long enough to hear the wind fall away."""
from memory import *
from boreal import stars,fallstar
from dream import cloud
from lake import loosebag

SHUTTER=15.375
TIMER=(8.29,9.57,10.86,12.15,13.44,14.34,14.97)

def night(c,t,cam,blur=0):
    plate(c,'summit',cam,blur)
    stars(c,t,182,(203,2,1453,339),113)
    for j in range(5):
        x=303+j*377
        mist(c,x+20*sin(t*.39+j),570-48*cos(j*4.62+.24*t),840+37*j,133,t,3+j,.49,-6,-8)
    # The centre of the lantern moves with the swing around its support.
    x,y=1316,519
    amp=1+3*ramp(t,3.27,4.03,4.55,5.81)+7*ramp(t,13.4,14.6,15.3,17.4)
    angle=amp*sin(4.83*t+.5)
    lean=17*si(1.5*angle)
    l=.86+.038*cos(8*t)+.029*sin(12.36*t)+.05*sin(4.3*t)
    brush(c,[(1381,732),(1385,493),(1346,477),(1314,502)],9,0x4b3830,.99)
    line(c,path((1382,729),(1385,476,1330,484,1314,501)),0xedbb76,2.4,.84,.43)
    line(c,path((1314,499),(1307,516,1317,524,1320,511)),0x462d23,7,.99,.33)
    with space(c,x,y-5,angle):
        blot(c,0,109,211,229,0xffc272,.33*l)
        stamp(c,leaf('lamp'),0,87,151,201)
        blot(c,0,114,83,101,0xffdd71,.37*l)
        blot(c,0,117,19,27,0xfff7c8,.81*l)
    blot(c,1318-lean,729,210,39,0xffc067,.53*l)
    dust(c,t,16,687,438,870,263,23,.72,0xffe391)
    fallstar(c,t-24.13,1284,50,552)

def land(c,t):
    cam=track(t,[(0,1.03,848,462),(1.5,1.11,774,505),(3.46,1.19,758,534),
                 (4.88,1.256,819,559),(6,1.36,749,571)])
    night(c,t,cam)
    x,y,z,a=track(t,[(0,-125,461,.83,13),(.94,86,601,.78,8),(1.7,155,652,.78,2),
                (2.43,171,641,.76,0),(2.8,170,660,.74,6),(3.4,73,596,.72,-12),
                (4.38,-361,420,.68,-21),(5,-712,253,.58,-9)])
    if t<4.66:cloud(c,x,y,z,a,t)
    xx,yy,sz,yaw,look,tilt,lean=track(t,[
        (0,-72,461,.43,94,101,7,4),(.9,146,609,.48,74,65,11,7),(1.69,254,663,.52,61,56,12,-4),
        (2.11,332,652,.54,70,59,22,8),(2.32,340,657,.54,63,51,18,9),(2.67,321,656,.535,52,65,-3,-9),
        (2.87,342,664,.54,72,69,-6,15),(3.25,449,552,.55,64,52,-12,10),
        (3.53,524,702,.56,57,43,4,-2),(3.61,541,756,.56,55,51,11,8),(3.87,551,756,.56,68,63,-5,2),
        (4.23,541,756,.56,73,74,-10,-6),(4.63,541,756,.56,76,80,-4,-1),
        (4.99,541,756,.56,59,55,1,-4),(5.29,541,756,.56,38,25,19,4),
        (5.66,541,756,.56,18,13,12,5),(6,541,756,.56,2,-37,1,-3)])
    p=on(t,xx,yy,sz,yaw,look,tilt=tilt,lean=lean)
    test=ramp(t,1.49,1.97,2.38,2.68)
    u=ramp(t,2.8,3.04,3.39,3.62)
    p.feet=((-64-101*u,158-45*u,39*u),
            (68+66*test+103*u,157-39*test+52*pulse(t,2.29,.097)-42*u,-19*test-36*u))
    p.shownear=u>.03
    p.wing=(beat(t,0,121,1.6,145,2.61,93,2.92,184,3.31,207,3.77,58,4.17,119,4.6,102,5.87,39),
             beat(t,0,47,1.63,25,2.3,16,2.74,88,3.33,-55,3.72,45,4.08,73,5.71,97))
    p.blink=max(blink(t,1.65,2.75,4.91,5.8),ramp(t,3.51,3.62,3.74,3.91))
    p.mood=.12+.71*test+.79*pulse(t,4.41,.46)
    p.open=beat(t,0,.57,1.78,.31,2.38,.1,3.23,.8,3.69,.13,4.24,.61,4.76,.37,5.36,.04,6,.52)
    p.camangle+=20*u-12*pulse(t,3.64,.18)
    p.scarfwind=beat(t,0,1,1.82,.39,2.73,.44,3.45,1,4.22,.49,4.94,.88,6,.42)
    p.scarflift+=21*u
    p.hat-=9*u-5*pulse(t,3.66,.18)
    squash(p,.31*pulse(t,2.79,.16)+.41*pulse(t,3.69,.12))
    p.camlift=26*ramp(t,5,5.37,5.62,6)
    reach(p,0,(51,-11),ramp(t,4.97,5.34,5.62,6))
    if t<2.92:contact(c,xx,yy,79,11,0x876988,.64)
    if t>2.93:under(c,p,756,.68*smooth(3.03,3.57,t))
    draw(c,p)
    if t<3.01:mist(c,x+125,y+62,407,116,t,3,.68,8,0)
    sparks(c,540,748,t-3.61,18,171,.76,0xffecaa,4,.56,532)
    screen(c,0x415288,.37*smooth(1.37,0,t))

def device(c,t,x=393,y=675,angle=0,strap=1):
    # Camera body is 61 units wide. Output pixel size varies with lens choice.
    if strap>.01:
        with space(c,x,y,angle,1,strap):
            line(c,path((-21,-6),(-98,45,-47,51,-113,39),(-64,57,-42,62,17,17)),0x452718,5,.98,.63)
            line(c,path((-21,-6),(-98,45,-47,51,-113,39),(-64,57,-42,62,17,17)),0xc18455,2,.91,.52)
    with space(c,x,y,angle):
        stamp(c,parts('cam'),0,0,64,56)
        if t<SHUTTER:
            glow=max(pulse(t,at,.094) for at in TIMER)
            if glow>.01:
                blot(c,16,-11,21,17,0xff6130,glow)
                fill(c,ell(16,-11,3.2,3.2),0xfff9a1,glow)
def set_timer(c,t):
    cam=track(t,[(6,2.1,505,594),(7.51,2.23,461,591),(8.35,2.17,473,589),
                 (9.2,1.72,644,580),(10.76,1.42,771,566),(11.49,1.49,841,578),(13,1.63,950,589)])
    night(c,t,cam,.29*smooth(9.65,8.34,t))
    if t<9:
        x,lean,yaw,look,tilt=track(t,[(6,541,4,19,42,2),(6.47,529,9,55,54,12),
              (7.08,516,8,66,62,17),(7.39,504,17,74,59,14),(7.71,512,6,66,61,-2),
              (7.95,507,12,62,65,10),(8.31,506,20,64,58,19),(8.54,518,6,49,8,6),(9,530,-9,0,-41,-7)])
        p=on(t,x,756,.56,yaw,look,-1,lean=lean,tilt=tilt,camera_on=t<6.64)
        p.wing=(81,beat(t,6,73,6.7,51,7.4,7,7.9,74,8.4,101,8.92,44))
        p.open=beat(t,6,.39,6.83,.16,7.5,.09,7.83,.4,8.25,.05,8.72,.7,9,.57)
        p.blink=blink(t,6.31,7.46,8.31,8.89)
        p.scarfwind=.38+.06*sin(7*t)
        p.camlift=30*smooth(6.21,6.61,t)
        cx,cy,angle=track(t,[(6,513,655,8),(6.35,471,648,5),(6.64,455,640,-6),
                    (6.94,423,612,-17),(7.37,393,675,0)])
        p.camlocal=local(p,(cx,cy))
        if t>=6.64:
            contact(c,393,698,42,7,0x33212a,.73*smooth(7.08,7.37,t))
            device(c,t,cx,cy,angle,smooth(6.83,7.37,t))
        hx,hy=track(t,[(6.65,466,642),(6.95,441,615),(7.36,412,669),(7.71,448,613),
            (8.05,389,627),(8.29,386,653),(8.51,429,615),(8.71,496,600)])
        reach(p,0,local(p,(hx,hy)),ramp(t,6.09,6.53,8.49,8.84))
        reach(p,1,local(p,(cx-2,cy+3)),ramp(t,6.34,6.73,7.38,7.69))
    else:
        contact(c,393,698,42,7,0x33212a,.73)
        device(c,t)
        yaw=beat(t,9,0,9.5,68,10.38,64,10.93,49,11.38,16,11.92,3,12.37,7,13,4)
        look=beat(t,9,41,9.63,63,10.21,49,10.71,24,11.34,-39,11.89,-16,12.57,-5,13,-3)
        p=on(t,530,756,.56,yaw,look,1,camera_on=False)
        q=beat(t,9,0,9.32,.64,9.71,2.12,10.24,4.22,10.68,5.78,11.1,6.58,11.43,7)
        stride(p,q,7,(530,756),(1006,760),41,1.38,heel=1.26,airtime=51)
        p.shownear=9.28<t<11.33
        p.lean+=beat(t,9,9,9.39,5,10.3,6,10.96,-11,11.34,5,11.72,-4,12.18,9,12.58,2,13,3)
        p.wing=tuple(mix(u,v,smooth(11.18,11.72,t)) for u,v in zip(p.wing,(152-41*smooth(11.98,12.66,t),37+35*smooth(11.98,12.66,t))))
        p.tilt+=beat(t,9,-6,9.87,-2,10.49,-5,11.17,-12,11.6,4,11.92,12,12.26,-8,12.73,0,13,2)
        if t>11.42:
            p.flip=-1;p.look=-look
            p.wing=(180-p.wing[1],180-p.wing[0])
            p.tilt*=-1;p.lean*=-1
        p.open=beat(t,9,.67,10.75,.62,11.51,.16,11.92,.34,12.54,.21,13,.22)
        p.blink=blink(t,10.53,11.17,11.9,12.65)
        sit(p,smooth(11.47,11.99,t),(24*pulse(t,11.9,.16),27*pulse(t,12.06,.21)))
        squash(p,.22*pulse(t,11.94,.158))
    if 8.67<t<9.33 or 11.07<t<11.83:
        bend=smooth(8.67,9.33,t) if t<10 else smooth(11.83,11.07,t)
        p.tailside=-p.flip*cos(pi*bend)
        p.scarflift+=29*sin(pi*bend)
    under(c,p,756+4*smooth(9,11.28,t))
    draw(c,p)

def portrait(t):
    # The short held beat before the gust makes the attempt at a formal pose read.
    yaw,look,tilt,lean=track(t,[(13,4,3,-2,1),(13.57,6,6,1,4),(13.91,9,-14,7,1),
        (14.18,8,-19,15,9),(14.51,3,-7,6,4),(14.79,13,6,-8,-3),(15.02,16,15,9,11),
        (15.38,11,7,-15,-5),(15.69,16,6,6,9),(15.89,18,-8,-8,-3),
        (16.24,27,16,9,11),(16.72,26,42,4,17),(17.09,49,53,-10,8),
        (17.44,63,59,10,7),(18.02,71,65,1,3),(18.79,67,59,7,2),
        (19.21,70,64,22,20),(19.61,57,45,15,4),(20,41,37,8,1)])
    p=on(t,1006,760,.56,yaw,look,-1,lean=lean,tilt=tilt,camera_on=False)
    p.blink=max(blink(t,13.28,14.08,16.19,16.89,18.12,19.37),ramp(t,14.37,14.51,15.68,16.08))
    p.smile=beat(t,13,.7,14.06,.48,14.54,.26,14.92,.92,15.36,1,16.43,.9,17.41,.76,20,.84)
    p.open=beat(t,13,.25,13.94,.38,14.31,.8,14.52,.13,14.95,.51,15.12,.21,
        15.37,1,15.63,.42,15.87,.88,16.31,.26,16.95,.68,17.49,.37,18.2,.63,19.23,.12,19.86,.56)
    p.scarfwind=beat(t,13,.65,13.61,.48,14.33,1,15.84,.92,16.73,.59,17.55,.86)
    p.scarflift+=beat(t,13,0,13.85,11,14.66,26,15.37,32,16,26,16.63,-4,17.51,3)
    p.hat+=8*pulse(t,14.39,.31)+5*sin(19*t)*ramp(t,14.41,14.8,15.64,16)
    p.wing=(beat(t,13,106,13.71,112,14.39,165,14.86,134,15.34,205,15.81,139,16.47,78,17.34,136),
        beat(t,13,71,13.91,56,14.44,-22,14.85,13,15.36,-42,15.92,14,16.57,48,17.36,55))
    sit(p,smooth(17.12,16.33,t),(36*pulse(t,15.39,.21),37*pulse(t,14.49,.27)+24*pulse(t,15.86,.16)))
    squash(p,.23*pulse(t,14.65,.15)+.14*pulse(t,15.06,.13)+.22*pulse(t,16.75,.14))
    if t<16.88:
        reach(p,0,p.upper((-51,29+72*smooth(15.93,16.34,t))),ramp(t,15.66,15.98,16.21,16.65))
        scarf_over(p,beat(t,13.89,0,14.25,.37,14.48,1,14.85,.85,15.32,.33,15.96,.74,16.67,0),
                   beat(t,14.22,.61,14.47,1,14.89,.75,15.31,.18,15.92,.51,16.43,0))
    else:
        q=beat(t,16.88,0,17.21,.63,17.62,2.37,18.16,5.07,18.6,6.66,19.11,7)
        stride(p,q,7,(1006,760),(509,756),36,1.3,heel=1.21,airtime=44)
        p.shownear=t<18.99
        reach(p,0,local(p,add(handheld(t)[:2],(18,11))),smooth(18.83,19.24,t))
        if t>19.22:reach(p,1,local(p,handheld(t)[:2]),smooth(19.22,19.6,t))
    return p
def handheld(t):
    return track(t,[(19.22,393,675,0),(19.47,402,633,-16),(19.88,422,595,-17),(20,420,598,-14)])
def laugh(c,t,expose=False):
    cam=track(t,[(13,1.99,985,593),(14.36,2.08,1025,603),(15.38,2.01,1022,589),
                 (16.21,1.95,1009,590),(17.15,1.78,934,567),(18.43,1.76,635,565),
                 (19.1,1.98,484,604),(20,2.11,456,576)])
    night(c,t,cam,.51*ramp(t,12.61,13,16.39,17.53))
    p=portrait(t)
    if not expose:
        contact(c,393,698,42,7,0x33212a,.73*smooth(19.51,19.21,t))
        if t<19.42:device(c,t,*handheld(t),1-.37*smooth(19.21,19.67,t))
    under(c,p,760-4*smooth(17.1,19.1,t))
    draw(c,p)
    if not expose:
        if t>=19.42:device(c,t,*handheld(t),1-.37*smooth(19.21,19.67,t))
        screen(c,0xfff2d1,.82*pulse(t,SHUTTER+.034,.071))
@lru_cache(1)
def snapshot():
    s,c=canvas(1280,720);c.scale(1280/1672,720/941)
    laugh(c,SHUTTER,True)
    return s.makeImageSnapshot()
def final_view(c,t):
    u=smooth(21.59,22.93,t)
    cam=track(t,[(20,1.67,846,493),(21.64,1.625,837,476),(23.58,1.14,788,489),
                 (25.43,1.031,818,469),(28,1.004,836,470)])
    # Moving from the print to the same view. Keep the large screen in physical
    # foreground coordinates so that it exits the frame without a change of lens.
    c.save()
    night(c,t,cam,.51*(1-smooth(21.89,22.99,t)))
    if t>21.64:
        yaw,look,tilt,lean=track(t,[(21.51,117,78,4,3),(22.5,124,102,3,6),(23.02,132,133,-13,1),
               (23.55,144,154,-9,-6),(24.43,151,136,-11,0),(25.07,148,164,-18,-2),
               (25.87,146,162,-13,-4),(27.12,145,151,-11,-2),(28,146,155,-12,-3)])
        p=on(t,666,753,.475,yaw,look,1,tilt=tilt,lean=lean,camera_on=False,bag=False)
        p.wing=(beat(t,22,112,22.94,70,23.56,84,24.89,102,26.17,71,27.31,92),53)
        sit(p,smooth(22.12,22.98,t))
        p.scarfwind=beat(t,21.5,.56,23.87,.69,24.61,.86,25.93,.52,27.3,.067,28,.12)
        p.scarflift+=13*pulse(t,24.73,.68)-17*smooth(25.44,27.13,t)
        place=smooth(22.47,23.26,t)
        cx,cy=lerp((734,627),(790,728),place)
        reach(p,0,local(p,(cx-17,cy-9)),smooth(23.83,23.28,t))
        under(c,p,753)
        draw(c,p)
        loosebag(c,531,700,106,-7,True)
        if t>=22.45:
            contact(c,790,753,33,7,0x533423,.75*place)
            with space(c,cx,cy,4-18*(1-place),-1,1):stamp(c,parts('cam'),0,0,61,52)
    c.restore()
    if t<22.65:
        # A brief in-camera dissolve replaces the overlapping views.
        v=smooth(21.79,22.65,t)
        c.saveLayer(None,sk.Paint(Alphaf=1-v))
        with space(c,0,0):
            plate(c,'summit',(1.82,948,310),1)
            stars(c,t,146,(120,12,1489,321))
            for j in range(3):mist(c,674+j*434,557,811,196,t,8+j,.48)
        memory(c,889+19*sin(t*2.12)+82*u,464+9*sin(t*3.87)+787*u,1013-416*u,2.7*sin(2*t)+14*u,snapshot(),.11*pulse(t,20.06,.2))
        c.restore()
    screen(c,0x0a1020,smooth(26.72,27.94,t))
def shot(c,t):
    if t<6:land(c,t)
    elif t<13:set_timer(c,t)
    elif t<20:laugh(c,t)
    else:final_view(c,t)
