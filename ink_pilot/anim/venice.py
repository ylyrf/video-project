"""04. From the quay onto a rocking gondola. Both the landing and the drag
traces are calculated in moving frames, with the near gunwale over the feet."""
from travel import *

def nav(t):
    x,y,w=track(t,[(0,1199,751,1284),(1.41,1091,760,1309),(2.97,971,781,1350),(3.63,927,784,1361),(4.76,982,779,1353),(5.7,955,784,1355),(6.42,936,783,1361),(7.58,921,787,1364),(8.49,939,784,1363),(9.82,968,780,1353),(11.99,1083,772,1329),
                     (12,1084,772,1329),(14.03,1097,766,1362),(16.11,1117,778,1402),(19.99,1117,771,1431),(21.06,1056,789,1344),(22.47,1091,745,1183),(24.01,1144,705,1014),(26.1,1232,645,848)])
    a=sin(2.6*t)*.63+sin(1.21*t)*.5
    for hit,strength in [(3.72,3.4),(7.56,3.02),(9.35,1.22),(14.05,1.16),(17.53,1.22)]:
        if t>hit:a-=strength*sin((t-hit)*6.8)*exp(-(t-hit)*1.65)
    return x,y+5*sin(2.41*t)+9*pulse(t,7.8,.21),w/1360,a
def boatpoint(t,pt):
    x,y,z,r=nav(t)
    return add((x,y),mul(turn(pt,r),z))
def hull(c,t,front=False):
    x,y,z,r=nav(t)
    with space(c,x,y,r,z):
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
        for j in range(6):
            u=t-.23*j
            k=(u*1.13)%1
            ox,oy=boatpoint(t,(-410-300*k,-4+j*7))
            brush(c,[(ox-164,oy+j*1.4),(ox-65,oy+13),(ox,oy+6),(ox+61,oy-4)],2.7,0xfff3c7,.67*sin(k*pi))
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
    if t>=2.2:
        ext=beat(t,2.4,0,3.02,.41,3.59,.98,3.84,1,4.11,.74,4.39,.16,4.94,0)
        test=ramp(t,3,3.77,3.9,4.2)
        p.x+=42*ext-11*pulse(t,4.47,.2)
        p.lean=beat(t,2.23,4,2.81,7,3.22,0,3.79,9,4.22,-11,4.57,-6,4.97,2,5.67,10,6.65,7,7.32,13,7.82,-4,8.12,2)
        p.wing=track(t,[(2.3,112,61),(3.41,157,24),(3.93,211,-43),(4.33,174,-51),(4.81,119,61),(5.76,87,63),(6.55,166,-24),(7.33,195,-27),(7.73,148,-37),(8.19,135,32)])
        knee=47*pulse(t,3.21,.24)+83*pulse(t,4.12,.19)
        dst=lerp((493,603),boatpoint(t,(-364,-157)),test)
        p.feet=(localfoot(p,(417,603,0)),localfoot(p,(dst[0]+39*(ext-test),dst[1]-knee,-.56*knee)))
        p.hat+=11*pulse(t,4.18,.16)
        p.toe=(0,knee/142)
        p.camangle+=19*sin(t*12)*ramp(t,3.72,4.06,4.74,5.32)
        squash(p,.27*pulse(t,6.55,.24))
    if t>6.42:
        d=smooth(6.58,7.74,t)
        land=boatpoint(t,(-202,-104))
        p.x=mix(p.x,land[0],d)
        p.y=mix(p.y,land[1]-p.size*177,d)-95*sin(pi*d)**.81+23*pulse(t,7.76,.16)
        p.feet=(localfoot(p,(*lerp((417,603),boatpoint(t,(-242,-113)),smooth(6.82,7.87,t)),33*sin(d*pi))),
                localfoot(p,(*lerp((493,603),boatpoint(t,(-164,-111)),smooth(6.46,7.59,t)),-34*sin(d*pi))))
        for k in range(2):
            f=list(p.feet);u,v,r=f[k];f[k]=(u,v-(184-38*k)*sin(d*pi),r);p.feet=tuple(f)
        p.sy*=1-.18*pulse(t,7.74,.18);p.pack+=15*sin(t*10)*ramp(t,6.81,7.26,8.1,8.43)
    p.scarfwind=.83
    return p
def aboard(t):
    x,y,z,a=nav(t)
    xx,yy,scale,lean,tilt,yaw,look=track(t,[
        (8,-202,-104,.571,2,-5,62,51),(8.5,-159,-113,.579,9,10,41,53),
        (9.09,-113,-100,.587,3,7,36,27),(9.53,-104,-92,.597,1,8,41,21),
        (9.92,-108,-96,.6,-5,-5,42,49),(10.87,-97,-96,.61,-3,-13,42,73),(11.92,-92,-98,.616,7,6,39,47),
        (12.87,-72,-78,.627,14,9,37,36),(13.64,-43,-64,.641,24,14,32,29),
        (14.09,-31,-48,.645,35,19,39,36),(14.71,-54,-61,.646,20,13,37,48),
        (15.22,-63,-67,.645,9,1,28,26),(15.87,-65,-71,.64,8,7,27,19),
        (16.56,-63,-64,.64,16,11,31,33),(17.21,-37,-55,.65,27,12,44,38),(17.9,-26,-46,.64,32,14,38,40),
        (18.95,-64,-52,.636,26,8,16,-16),(19.68,-102,-66,.636,17,4,12,-44),
        (20.42,-123,-84,.62,6,3,2,-58),(21.05,-126,-95,.605,4,-3,0,-59),(22.38,-136,-95,.592,-2,3,-32,-67),(23.79,-127,-98,.588,-4,1,-51,-47),(25.16,-123,-100,.58,-1,-4,-41,-68),(26.03,-112,-98,.579,1,-12,-35,-54)])
    f=1 if yaw>=0 else -1
    yy+=18*smooth(8.99,9.9,t)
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
    hold=ramp(t,8.19,8.97,10.13,10.72)
    if hold:reach(p,0,local(p,boatpoint(t,(xx-63,-73))),hold)
    if 11.3<t<20.61:
        u,v=waterline(t)
        # Move the chest over the gunwale. The reach comes from rolling the
        # shoulder forward and shifting weight across the seat, not wing length.
        lunge=ramp(t,11.52,13.51,14.21,15.31)
        sweep=ramp(t,15.45,17.17,17.64,18.93)
        trail=ramp(t,18.22,18.96,19.4,20.47)
        p.x+=z*(53*lunge+77*sweep-17*trail+23*ramp(t,14.6,15.4,16.4,17.07))
        p.y+=z*(22*lunge+21*sweep+19*trail)
        p.lean+=10*lunge+11*sweep-4*trail
        p.tilt+=6*lunge+6*sweep
        p.sy*=1-.083*lunge-.084*sweep-.06*trail
        p.head_dy+=17*lunge+23*sweep+9*trail
        reach(p,0,local(p,boatpoint(t,(u,v))),ramp(t,11.3,12.48,19.85,20.61))
        target=p.anchor[0];shoulder=p.shoulder
        span=dist(shoulder(0),target)
        if span>240:
            root=lerp(target,shoulder(0),240/span)
            p.shoulder=lambda k:root if not k else shoulder(k)
    return p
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
    elif t<20:cam=track(t,[(12,1.557,1063,574),(14.49,1.58,1127,598),(15.48,1.579,1142,576),(17.24,1.581,1158,589),(19.96,1.525,1048,579)])
    else:cam=track(t,[(20,1.294,995,561),(21.94,1.18,940,526),(23.36,1.1,906,499),(25.97,1.008,839,472)])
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
    if t<12:dock(c,t)
    p=embark(t) if t<8.17 else aboard(t)
    if t<7.6:under(c,p,614,.73*smooth(7.11,6.54,t))
    else:under(c,p,boatpoint(t,(-145,-92+19*smooth(8.3,9.92,t)))[1],.88)
    draw(c,p)
    if t>7.32:
        # Stern is still behind the dock until the boat departs.
        with mask(c,poly([(676-822*smooth(9.36,12,t),-10),(1950,-10),(1950,1010),(676-822*smooth(9.36,12,t),1010)])):
            hull(c,t,True)
        if 11.45<t<20.67:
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
