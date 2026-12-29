"""14. Revisiting the first frame. The unpressed shutter and a runaway rucksack."""
from memory import *

def grass_y(x):return 573+.182*x+43*sin(x*.00194)
def grass(c,t,seed=66):
    rng=Random(seed)
    for j in range(117):
        x=rng.uniform(4,1664);depth=rng.uniform(48,171)
        y=grass_y(x)+depth
        if y>1018:continue
        h=rng.uniform(9,79)
        s=sin(3.31*t+x*.019)*.16+.37+.59*pulse(t,9.06+(1500-x)*.00065,.93)+.42*pulse(t,17.71+(x-400)*.00091,.84)
        f=h*(s+.23*sin(j*144))
        u=x+f*.59;v=y-h/(1+.33*abs(s))
        col=rng.choice([0x475d28,0xbaab4c,0x829143,0x98a343,0xffed91,0x626b2f])
        brush(c,[(x,y),(x-2,y-h*.19),(x+3,y-h*.63),(u,v)],rng.uniform(1.21,3.97),col,.93)
        if j%7==1:
            with space(c,u,v,s*36,.67):
                for k in range(8):
                    with space(c,0,0,k*45):fill(c,ell(9.,0,7,2.78),0xfffaeb,.98)
                fill(c,ell(0,0,4.3,4.3),0xfdbf46,.99)
def lake(c,t,camera):
    plate(c,'lake',camera,ramp(t,5.99,6,8.79,10.69))
    glitter(c,t,(253,432,1372,145),n=96,color=0xfffee4)
    for k in range(5):
        mist(c,619+235*k,207-37*k,537,139,t,k+3,.22,-2,14)
    for k in range(2):
        swift(c,1442-t*46+42*k,288+17*k-35*sin(.67*t+.31*k),t+.26*k,11,-.77,0x203748,.83)
    wind=ramp(t,8.48,10.83,13.67,16.39)
    if wind>0:
        rng=Random(664)
        for k in range(153):
            x=rng.uniform(275,1809)-(t-11)*51
            y=rng.uniform(433,624)
            if y>526+x*.13:continue
            v=max(0,sin(t*3.87+k))
            ll=rng.uniform(17,89)
            brush(c,[(x-ll,y),(x-ll*.51,y-3),(x+ll*.5,y+2),(x+ll,y+2)],1.86+v,0x26747e,.61*wind*v)
            brush(c,[(x-ll,y+1),(x-ll*.51,y),(x+ll*.5,y+4),(x+ll,y+5)],1.66,0xfffdf4,.83*wind*v)
        for k in range(4):
            rings(c,801+193*k,507+27*k,(t-9-.44*k)%2.72,276,.65*wind,0xe4fff5,2.29,.137)
    for k in range(2):dust(c,t,4+k*17,x=91,y=381,w=1415,h=476,n=21,alpha=.78)
def loosebag(c,x,y,w,angle,tilt=False,z=0):
    contact(c,x,y+w*.49+z,.67*w,.14*w,0x382922,.63)
    with space(c,x,y,angle):
        stamp(c,parts('pack' if tilt else 'back'),0,0,w,1.11*w)
def rest(t):
    x=743;y=grass_y(x)
    p=on(t,x,y,.68,beat(t,0,72,1.61,86,2.81,57,3.43,17,4.39,16,5.92,38,9.13,43,10.57,72,11.44,91,12.78,76,13.95,54,14.68,47,15.37,34,16.99,35,20.96,35))
    if t<2.9:
        q=beat(t,-.23,0,.61,1.21,1.32,3.18,1.94,5.12,2.36,6.15,2.82,7)
        stride(p,q,7,(96,grass_y(96)),(743,grass_y(743)),24,.93)
        y=grass_y(p.x)
    p.look=beat(t,0,63,.67,83,1.57,114,1.89,79,2.56,33,2.89,-17,3.32,-33,4.13,8,4.47,39,4.97,13,5.83,31,
                         9,34,9.61,47,10.25,82,10.95,103,11.59,78,12.37,71,13.21,74,13.84,49,14.68,56,15.36,17,16.51,26,17.43,12,19.61,7,20.04,33,20.97,62)
    p.tilt+=beat(t,0,-6,.93,-21,1.76,-7,2.37,9,3.02,-14,3.72,14,4.18,4,4.71,12,5.38,6,6.03,17,9.11,11,9.65,13,10.01,-7,10.65,-14,11.48,-17,12.42,-7,13.33,-11,14.32,5,14.83,14,15.68,-16,16.73,-74,17.26,-83,19.62,-86,20.34,-69,21,-45)
    p.lean+=beat(t,0,1,2.56,4,3.02,-4,3.57,11,4.43,9,5.1,11,5.9,3,9.32,3,10.63,2,11.92,7,12.81,4,13.64,-6,14.64,12,15.07,9,15.73,-21,16.82,-74,17.13,-67,17.47,-72,20.14,-71,21,-49)
    p.scarfwind=beat(t,0,.73,4.61,.42,9.22,.32,10.12,.95,11.86,.87,15.01,.64,17.7,.19,18.63,.46,20.81,.74)
    p.scarflift=6*sin(3.21*t)+15*pulse(t,10.16,.37)-22*smooth(15.09,16.32,t)
    p.blink=max(blink(t,1.26,2.29,3.72,4.68,5.44,9.71,10.47,11.95,13.11,14.49,15.41),ramp(t,16.04,16.48,20.17,20.55))
    p.wink=ramp(t,19.92,20.04,20.47,20.96)
    p.open=beat(t,0,.41,1.44,.66,2.74,.43,3.66,.32,4.11,.66,4.73,.58,5.86,.19,9.06,.21,9.66,.13,10.67,.85,11.46,.69,12.33,.14,13.68,.61,14.9,.32,15.67,.78,17.59,.22,19.98,.11,20.54,.56,20.93,.73)
    p.mood=beat(t,0,.27,3.37,-.42,4.47,.17,5.94,.22,9.42,-.17,10.47,.79,11.83,.2,14.67,.14,17.19,.06,19.91,.08,20.56,.92)
    sit(p,smooth(3.78,4.78,t),(19+11*sin(t*6),11+16*sin(t*6+2)))
    if t>2.78:
        p.wing=track(t,[(2.78,111,63),(3.12,158,22),(3.91,84,58),(4.49,82,38),(5.21,62,78),(6,6,28),(9,18,34),(10.52,83,47),
                 (11.68,31,54),(12.19,-29,3),(12.91,11,31),(13.74,72,48),(14.78,52,13),(15.32,89,47),(16.48,143,-49),(17.23,141,-45),(19.81,148,-51),(20.62,129,-37),(21,104,21)])
    p.bag=t<2.71
    if 2.71<=t<4.73:
        u,v,r=bag_at(t)
        reach(p,0,add(local(p,(u,v)),(-14,14)),ramp(t,2.71,3.01,3.51,3.9))
        if 3.12<t<4.46:
            p.botharms=True
            reach(p,1,add(local(p,(u,v)),(-31,-5)),ramp(t,3.13,3.47,4.03,4.44))
    if 4.67<t<11.2:
        u=ramp(t,4.75,5.72,9.56,10.22)
        p.camlift=114*u
        reach(p,0,(59,-89),u)
    if 11<t<13.88:raise_cam(p,ramp(t,11.13,11.92,12.22,13.37))
    if t>14:
        a=smooth(14.11,15.29,t)
        rr,ss=track(t,[(14,838,636),(14.49,862,619),(15.27,922,719),(16.36,893,718),(17.46,898,720),
                          (18.43,901,720),(19.31,951,727),(19.62,969,728),(19.91,907,719),(20.23,916,724),(21,919,717)])
        p.camlocal=local(p,(rr,ss))
        p.camangle=8*sin(t*5)+16*a+9*pulse(t,19.72,.17)
        if t<15.66:reach(p,0,add(p.camlocal,(-21,-11)),ramp(t,14.01,14.26,15.16,15.59))
    if t>15.29:
        q=smooth(15.29,16.78,t)
        p.y-=8*q
        p.feet=tuple((mix(x0,175+34*k,q),mix(y0,(22 if k==0 else 89)+12*sin(4*t+k*3),q),mix(a,-62,q)) for k,(x0,y0,a) in enumerate(p.feet))
        p.wing=(mix(p.wing[0],35+9*sin(t*2.7),q),mix(p.wing[1],-49+6*sin(t*3.3),q))
        reach(p,0,(46,36+7*sin(3.01*t)),q)
        reach(p,1,(33,-23),q)
    return p,y
def bag_at(t):
    return track(t,[(2.69,639,634,-5),(3.01,625,601,-21),(3.43,717,554,9),(3.87,867,592,18),(4.21,986,714,26),(4.67,1001,702,-4),(4.97,1007,704,4),
        (17.34,1007,704,4),(17.96,1011,704,14),(18.32,1009,704,4),(18.85,1046,707,39),(19.42,1162,730,140),(20.07,1387,783,362),(20.98,1826,861,758)])
def review(c,t):
    # The silver camera is a single object, only the little display changes.
    u=smooth(8.64,9.51,t)
    pic=load('spring') if t<6.81 else load('lagoon') if t<7.69 else None
    flash=.51*max(pulse(t,6.81,.09),pulse(t,7.69,.09))
    memory(c,1034+9*sin(3*t),458+812*u,751-218*u,3.19*sin(t*4)+17*u,pic,flash)
def shot(c,t):
    c.save()
    if t<6:cam=track(t,[(0,1.354,965,468),(.87,1.201,780,463),(2.08,1.071,799,495),(3.33,1.234,748,528),(5.96,1.552,816,587)])
    elif t<14:cam=track(t,[(6,1.552,966,480),(8.6,1.505,952,490),(9.52,1.391,922,518),(10.73,1.203,888,532),(12.16,1.071,891,495),(13.98,1.012,836,475)])
    else:cam=track(t,[(14,1.403,807,569),(15.39,1.432,818,589),(16.86,1.291,790,564),(18.43,1.215,813,533),(19.86,1.143,884,523),(21,1.286,696,548)])
    lake(c,t,cam)
    p,y=rest(t)
    pull=smooth(8.68,10.96,t) if t>=6 else 1
    if pull<1:
        # Lower the screen under the lens, then follow the same seated penguin.
        # The camera foreground already supplies its two flippers. Keep both
        # shoulder joints below the frame edge until the hands have gone.
        p.x=mix(536,p.x,pull);p.y=mix(1057,p.y,pull)
        p.size=mix(1.55,p.size,pull)
        p.yaw=mix(153,p.yaw,pull)
        p.look=mix(143,p.look,pull)
        p.tilt=mix(12-19*smooth(8.61,9.67,t),p.tilt,pull)
        p.camera_on=t>=9.42
        p.camlift*=smooth(9.46,10.11,t)
        if t<10.34:
            f=smooth(9.51,10.34,t)
            p.wing=(mix(72,p.wing[0],f),mix(69,p.wing[1],f));p.anchor=(None,None)
    under(c,p,y,.67*pull,0x2d3e23,1.19)
    if t>15.43:
        contact(c,p.x-137,y-28,241,29,0x393522,.63*smooth(15.56,16.89,t))
    if t>=2.71:
        x,y,angle=bag_at(t)
        if 6<=t<10.96:
            x+=314*(1-pull);y+=253*(1-pull)
        if t<3.09:loosebag(c,x,y,132,angle,True)
        elif t<4.06:
            def carrying(c,p):
                with space(c,*local(p,(x,y)),angle):
                    stamp(c,parts('back'),0,0,197,211)
            p.after_body=carrying
        else:loosebag(c,x,y+8*abs(sin(rad(angle*2))),134,angle)
    if 6<=t<10.54:grass(c,t)
    draw(c,p)
    if not 6<=t<10.54:grass(c,t)

    if t>=15.1:
        flutter(c,1.1*t,1738-153*(t-15.11)+67*sin(2*t),486+78*sin(3.5*t),.85)
    c.restore()
    if 6<=t<9.77:review(c,t)
