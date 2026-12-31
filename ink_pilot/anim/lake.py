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
def satchel(c,w,side=0):
    """Detach the travel pack without replacing its buckles or bedroll.
    Use exactly the same view registered on the back of the standing pose.
    """
    if side:
        p=Pose(yaw=75)
        x,y=pack_centre(p)
        with space(c,0,0,-5*si(p.yaw),w/193,w/200):
            c.translate(-x,-y)
            pack_side(c,p)
    else:
        with space(c,0,0,0,w/276,w/256):backpack(c,Pose(yaw=180,pack=29))

def loosebag(c,x,y,w,angle,tilt=False,z=0):
    contact(c,x,y+w*.49+z,.67*w,.14*w,0x382922,.63)
    with space(c,x,y,angle):
        satchel(c,w,tilt)
def rest(t):
    x=743;y=grass_y(x)
    p=on(t,x,y,.68,beat(t,0,72,1.61,86,2.81,57,3.43,17,4.39,16,5.92,38,9.13,43,10.57,72,11.44,91,12.78,76,13.95,54,14.68,47,15.37,34,16.99,35,20.96,35))
    if t<2.9:
        q=beat(t,-.23,0,.61,1.21,1.32,3.18,1.94,5.12,2.36,6.15,2.82,7)
        stride(p,q*6/7,6,(96,grass_y(96)),(743,grass_y(743)),21,.69)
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
    if t>2.29:
        coming=p.wing
        p.wing=track(t,[(2.33,113,64),(2.78,129,60),(3.12,124,63),(3.91,84,58),(4.49,82,38),(5.21,62,78),(6,6,28),(9,18,34),(10.52,83,47),
                 (11.68,31,54),(12.19,-29,3),(12.91,11,31),(13.74,72,48),(14.78,52,13),(15.32,89,47),(16.48,143,-49),(17.23,141,-45),(19.81,148,-51),(20.62,129,-37),(21,104,21)])
        p.wing=lerp(coming,p.wing,sweep(t,2.29,2.92))
    p.bag=t<2.71
    if 2.39<t<4.73:
        # Release the shoulder strap, carry the base across the belly,
        # and take the opposite side of the roll with the other hand.
        # A hand does not pass through the bag to catch the opposite end.
        u,v,r=bag_at(t)
        g=sweep(t,2.39,2.95)*(1-sweep(t,3.61,4.09))
        f=sweep(t,2.91,3.56)*(1-sweep(t,3.99,4.58))
        p.botharms=True
        p.grip=.87*sweep(t,2.97,3.42)*(1-sweep(t,3.63,4.06))
        near=local(p,add((u,v),turn((-17,36),r)))
        far=local(p,add((u,v),turn((46,23),r)))
        if g:reach(p,0,near,g)
        if f:
            start=natural(p,1)
            o=p.shoulder(1)
            wrist=add(lerp(start,far,f),(0,18*sin(pi*f)))
            wrist=lerp(o,wrist,min(1.,225/max(1,dist(o,wrist))))
            p.anchor=(p.anchor[0],wrist)
            p.reachweight=(g,f)
    if 4.67<t<11.2:
        u=ramp(t,4.75,5.72,9.56,10.22)
        p.camlift=61*u
        if t<6:
            p.tilt+=10*u
            p.head_dy+=5*u
            p.botharms=True
            p.grip=u
            for k in range(2):reach(p,k,shutter_grip(p,k),smooth(4.77,5.39,t))
    if 4.77<t<6 or 14<=t<14.31:
        def front(c,p):
            pos,angle=camera_pose(p)
            camera_body(c,*pos,angle,camwidth(p))
        p.sleeve=front
    if 10.37<t<13.97:
        # Turn the chest back into the same three-quarter position used
        # by the camera sheet; the lens stays in front of both eyes.
        facing=sweep(t,10.51,11.8)*(1-sweep(t,12.31,13.89))
        p.yaw=mix(p.yaw,47,facing)
        p.look=mix(p.look,43,facing)
        photograph(p,t,10.48,11.07,11.11,11.88,12.28,13.04,13.10,13.79)
    if t>=14:
        # Slide the camera off the shoulder, pass it to the outside wing and
        # place it on the turf. The body rolls forward before the release.
        rock=ramp(t,14.18,15.01,15.2,15.74)
        p.lean+=21*rock;p.tilt+=19*rock;p.look+=25*rock
        p.x+=12*rock;p.y+=9*rock
        a=smooth(14.12,15.27,t)
        rr,ss=track(t,[(14,828,630),(14.39,857,603),(14.81,891,648),
                        (15.245,911,727),(15.38,911,723),(15.53,911,727),(21,911,727)])
        p.camlocal=local(p,(rr,ss))
        p.camangle=3*sin(t*5)+13*a+7*pulse(t,15.26,.11)
        if t<15.73:
            g=ramp(t,14,14.32,15.23,15.67)
            p.grip=g*.91
            p.botharms=True
            reach(p,1,add(p.camlocal,(20,-11)),g)
            reach(p,0,add(p.camlocal,(-40,4)),ramp(t,14,14.29,14.52,14.97))
        if t>=14.31:
            p.camera_on=False
            def lay(c,p):
                with space(c,*p.camlocal,13*(1-a)):
                    # The strap falls to the ground, clear of the feet.
                    for offset in (-1,1):
                        start=lerp(sub(p.neck,p.camlocal),(0,23),smooth(14.31,14.88,t))
                        q=path((offset*34,-19),(76*offset,55,offset*31+start[0],start[1]+14,*start))
                        line(c,q,0x492d21,8.4,.95,.83)
                        line(c,q,0xa26c40,4.1,.87,.72)
                    camera_body(c,0,0,-17+18*a,1,.96)
            p.sleeve=lay
    if t>15.29:
        q=smooth(15.29,16.78,t)
        p.y+=8*q
        p.feet=tuple((mix(x0,175+34*k,q),mix(y0,(22 if k==0 else 89)+12*sin(4*t+k*3),q),mix(a,-62,q)) for k,(x0,y0,a) in enumerate(p.feet))
        p.wing=(mix(p.wing[0],35+9*sin(t*2.7),q),mix(p.wing[1],-49+6*sin(t*3.3),q))
        reach(p,0,(46,36+7*sin(3.01*t)),q)
        reach(p,1,(33,-23),q)
    return p,y
def bag_at(t):
    return track(t,[(2.69,609,618,2),(3.01,609,602,-13),(3.43,716,584,6),(3.87,853,616,14),(4.21,986,714,26),(4.67,1001,702,-4),(4.97,1007,704,4),
        (17.34,1007,704,4),(17.96,1011,704,14),(18.32,1009,704,4),(18.85,1046,707,39),(19.42,1162,730,140),(20.07,1387,783,362),(20.98,1826,861,758)])
def review(c,t,pic):
    # The silver camera is a single object, only the little display changes.
    u=smooth(8.64,9.51,t)
    # Two attempts at focusing on the same water, reflected light and birds.
    flash=.12*max(pulse(t,6.81,.13),pulse(t,7.69,.12))
    memory(c,1034+9*sin(3*t),458+812*u,751-218*u,3.19*sin(t*4)+17*u,pic,flash,focus=1-flash*6)
def shot(c,t):
    c.save()
    if t<6:cam=track(t,[(0,1.354,965,468),(.87,1.201,780,463),(2.08,1.071,799,495),(3.33,1.234,748,528),(5.96,1.552,816,587)])
    elif t<14:cam=track(t,[(6,1.552,966,480),(8.6,1.505,952,490),(9.52,1.391,922,518),(10.73,1.203,888,532),(12.16,1.071,891,495),(13.98,1.012,836,475)])
    else:cam=track(t,[(14,1.403,807,569),(15.39,1.432,818,589),(16.86,1.291,790,564),(18.43,1.215,813,533),(19.86,1.143,884,523),(21,1.286,696,548)])
    lake(c,t,cam)
    if 6<=t<9.77:pic=view_sample(c,.875,(.51,.47))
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
    if t>14.9:
        contact(c,911,756,53,9,0x282219,.62*smooth(14.91,15.26,t))
    if t>15.43:
        contact(c,p.x-137,y-28,241,29,0x393522,.63*smooth(15.56,16.89,t))
    if t>=2.71:
        x,y,angle=bag_at(t)
        if 6<=t<10.96:
            x+=314*(1-pull);y+=253*(1-pull)
        if t<3.04:
            with space(c,x,y,angle):satchel(c,127,True)
        elif t<4.06:
            def carrying(c,p):
                with space(c,*local(p,(x,y)),angle):
                    satchel(c,mix(124,134,sweep(t,3.04,3.5))/p.size)
            p.after_body=carrying
        else:loosebag(c,x,y+8*abs(sin(rad(angle*2))),134,angle)
    if 6<=t<10.54:grass(c,t)
    draw(c,p)
    if not 6<=t<10.54:grass(c,t)

    if t>=15.1:
        flutter(c,1.1*t,1738-153*(t-15.11)+67*sin(2*t),486+78*sin(3.5*t),.85)
    c.restore()
    if 6<=t<9.77:review(c,t,pic)
