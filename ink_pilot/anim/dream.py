"""15. Keep the bag on board. A rolling bag lands on an island of mist.
The cloud pitches as the centre of gravity shifts and coasts after each stroke."""
from travel import *
from lake import grass_y,grass,loosebag,satchel
from boreal import stars,fallstar

PADDLES=(13.72,15.54,16.57,17.56,18.57,19.55,20.53)
def sail(t):
    # centre of the load line, size, rotation of the raft
    x,y,z,a=track(t,[(0,1057,899,1,-4),(1.08,1039,787,1,-6),(1.82,1051,762,.99,6),(2.39,1032,739,.98,1),
        (3.04,1030,754,.99,-7),(3.58,1020,729,.99,-3),(4.34,986,684,.985,-8),(5.14,937,624,.985,2),(6,898,613,.99,5),
        (6.87,859,635,1,12),(7.67,836,588,1,2),(8.62,823,605,1,-13),(9.34,816,626,.98,-7),
        (10.09,815,602,.97,7),(10.82,824,603,.96,-3),(11.64,837,589,.963,1),(12.99,848,618,.96,0),
        (13.84,850,646,.96,5),(14.58,886,597,.938,-5),(15.54,903,555,.925,1),(16.01,907,546,.91,4),
        (16.86,795,606,.822,2),(18.03,670,548,.767,-6),(19.42,633,468,.69,-1),(20.05,627,482,.664,1),
        (21.16,681,566,.653,5),(22.07,837,534,.568,-8),(23.2,1024,411,.464,-13),(24,1143,356,.373,-6)])
    for k,at in enumerate(PADDLES):
        d=t-at
        x+=14*smooth(at,at+.68,t)
        if d>=0:
            a+=(-1)**k*4*sin(d*6.97)*exp(-d*2.6)
            y+=8*sin(d*6.21)*exp(-d*2)
    return x,y+7*sin(t*2.16),z,a
def aboard(t,u,v):
    x,y,z,a=sail(t)
    return add((x,y),mul(turn((u,v),a),z))
def cloud(c,x,y,z,a,t):
    with space(c,x,y,a,z):
        # surface of the cloud is 0.23 of its height above its middle
        stamp(c,leaf('cloud'),-53,87,896+11*sin(3.4*t),295+13*sin(3.26*t))
        mist(c,-292,131,507,152,t,3,.36,7,0)
        mist(c,259,106,308,126,t,7,.27,-7,0)
        for j in range(7):
            u=(t*.94+.14*j)%1
            mist(c,-366-271*u,98+53*sin(t*1.83+j),221*u,176*u,t,1+j,.57*sin(pi*u),-8,0)
def weight(t):
    x,y,z,a=sail(t)
    bx,by,r=track(t,[(0,-680,-284,33),(.8,-430,-168,211),(1.41,-145,-115,315),(1.94,-50,-58,387),(2.49,-47,-72,347),
             (3.13,-41,-78,354),(3.89,-42,-73,362),(4.62,-59,-117,370),(5.37,-55,-133,357),(6,-71,-139,354),
             (6.83,14,-125,371),(7.48,85,-137,365),(8.21,147,-160,378),(8.74,87,-142,351),(9.46,-12,-123,356),(10.16,-33,-126,367),
             (10.91,17,-118,363),(11.65,35,-67,361),(14,38,-67,357),(18.56,47,-71,362),(20.79,57,-71,362),(21.16,24,-118,372),
             (21.43,-54,-155,344),(21.74,-138,-154,362),(22.14,-178,-114,372)])
    return (*aboard(t,bx,by),r+a)
def voyager(t):
    x,y,z,a=sail(t)
    dx,dy,k,lean,tilt,yaw,look=track(t,[(0,-1183,-97,.691,17,6,71,58),(.6,-893,-43,.671,23,6,62,74),
        (1.35,-604,22,.618,41,14,64,53),(2.15,-338,17,.643,78,29,66,58),(2.62,-257,11,.66,69,29,51,42),
        (3.26,-229,18,.656,62,17,51,33),(3.86,-219,2,.658,35,8,42,33),(4.73,-195,-34,.675,16,13,33,28),
        (5.66,-141,-12,.679,8,-16,34,31),(6.25,-126,3,.687,1,-9,35,61),(6.83,-47,7,.695,-6,12,32,6),
        (7.51,44,9,.69,3,-9,17,-41),(8.16,87,7,.69,9,4,12,-17),(8.81,42,6,.691,-15,-9,16,-31),
        (9.41,-67,7,.69,-7,-11,31,19),(10.04,-91,9,.69,6,5,47,54),(10.83,-73,9,.677,19,13,39,33),
        (11.52,-74,17,.662,17,13,39,29),(12.27,-81,12,.677,0,-8,22,11),(12.92,-84,6,.677,4,12,21,43),
        (13.76,-102,3,.689,13,12,46,57),(14.29,-128,7,.7,-3,-7,49,38),(15.31,-127,8,.697,4,-9,58,74),(16.03,-118,9,.691,-6,-9,51,57),
        (17.11,-87,3,.69,3,2,42,59),(18.71,-64,7,.683,9,-5,42,49),(19.97,-67,6,.685,-6,-14,57,74),(20.75,-63,4,.683,8,1,64,83),
        (21.39,-57,3,.667,7,-11,53,34),(21.94,-57,7,.665,11,7,63,57),(22.96,-33,4,.67,1,-7,113,121),(23.97,0,0,.662,0,-11,117,122)])
    xx,yy=aboard(t,dx,dy)
    if t<1.96:
        xx,yy=track(t,[(0,-74,659),(.53,114,673),(.97,276,695),(1.38,463,725),(1.96,*aboard(1.96,-381,16))])
    yy+=15*ramp(t,3.91,4.84,6.01,7.1)
    p=on(t,xx,yy,z*k,yaw,look,lean=lean+a,tilt=tilt+a,bag=t>=22.15)
    p.blink=max(blink(t,.72,1.61,2.36,3.31,4.91,6.14,6.84,8.63,10.01,11.09,11.83,13.52,14.06,15.18,17.05,18.11,20.39,21.66,22.23),
                ramp(t,2.63,2.79,3.17,3.31),ramp(t,12.03,12.21,12.42,12.61),ramp(t,18.47,18.59,19.04,19.31))
    p.open=beat(t,0,.72,1.44,.91,2.39,.21,2.86,.29,3.49,.77,4.59,.24,5.54,.93,6.56,.47,7.53,.89,8.9,.57,9.79,.33,11.41,.14,12.21,.63,13.32,.32,14.05,.18,14.76,.95,15.89,.57,17.08,.87,18.41,.57,18.78,.96,19.56,.62,20.53,.83,21.42,.21,22.39,.81)
    p.mood=beat(t,0,.77,1.11,.91,2.13,-.86,3.36,.56,4.33,-.44,5.74,.95,8.32,.83,10.68,-.31,11.52,-.63,12.31,.31,13.46,-.33,14.78,.97,16.12,.31,20.48,.69,21.71,-.28,22.42,.41)
    p.scarfwind=.91+.07*sin(2.83*t);p.scarflift=15+16*sin(3.2*t)
    if t<1.86:
        q=beat(t,-.14,0,.31,.91,.72,2.05,1.13,3.27,1.51,4.43,1.83,5)
        saved=(p.x,p.y)
        stride(p,q,5,(-61,663),(594,751),31,.85,airtime=19)
        # Blend to the position of the drifting cloud beneath the lead foot.
        p.x,p.y=lerp((p.x,p.y),saved,smooth(.99,1.84,t))
    lying=ramp(t,1.09,1.96,3.21,4.62)
    if lying:
        # One heel rises above the other on the belly slide. Both stay
        # tucked behind the bib while the hands catch the runaway bag.
        legs=((-185,89+14*sin(t*9),67),(-164,-8+17*sin(8.4*t+1),56))
        p.feet=tuple(tuple(mix(a,b,lying) for a,b in zip(src,dst)) for src,dst in zip(p.feet,legs))
        p.shownear=False
        p.y+=35*lying
        p.camoff-=41*lying;p.camlift+=46*lying
    sit(p,smooth(4.09,5.13,t),(8+15*sin(5.81*t),11+14*sin(5.01*t+.92)))
    run_wing=p.wing
    p.wing=track(t,[(0,113,12),(.48,41,122),(1.12,137,31),(1.72,1,-14),(2.57,18,4),(4.07,11,4),(6.38,73,58),(7.12,141,-21),
            (8.81,178,43),(10.12,97,58),(11.76,88,17),(12.41,121,57),(13.66,92,32),(15.06,157,-31),(16.43,145,46),
            (18.19,149,21),(20.12,111,34),(21.71,182,52),(22.68,144,-21),(24,76,21)])
    p.wing=lerp(run_wing,p.wing,smooth(1.05,1.81,t))
    p.camangle+=15*cos(9*t)*ramp(t,5.7,6.51,10.17,11.91)
    bx,by,r=weight(t)
    if t<22.33:
        def grab(c,p):
            with space(c,*local(p,(bx,by)),r):
                satchel(c,127*z/p.size,t>=21.65)
        p.botharms=2.24<t<11.79 or 20.88<t<21.6
        if 2.17<t<21.79:p.after_body=grab
        # First catch the near strap, then draw the satchel in against the
        # belly. The outside wing lets go before it passes around the shoulder.
        for k in (0,1):
            first=ramp(t,1.96+.48*k,2.46+.77*k,11.43+.08*k,12.11)
            # One palm supports the bottom as the opposite hand releases
            # the loop. The second hand never needs to fold under its root.
            second=(sweep(t,20.67+.05*k,21.16)*(1-sweep(t,21.58-.39*k,22.28-.58*k)))
            hold=max(first,second)
            if hold>.001:
                turnback=sweep(t,21.07,21.72)
                along=mix((-36,35)[k],(32,46)[k],turnback)
                under=5+turnback*(44 if not k else 32)
                if k:under+=21*ramp(t,4.36,5.23,10.91,11.72)
                grip=turn((along*z,under*z),r)
                target=local(p,add((bx,by),grip))
                shoulder=p.shoulder(k)
                short=lerp(shoulder,target,min(1.,225/max(1,dist(shoulder,target))))
                if not k or t<20:
                    reach(p,k,short,hold)
                else:
                    a=natural(p,k)
                    wrist=add(lerp(a,short,hold),(0,20*sin(pi*hold)))
                    p.anchor=(p.anchor[0],wrist)
                    p.reachweight=(p.reachweight[0],hold)
                p.grip=max(p.grip,.83*hold)
    # The far palm catches the *back* of the pack during the belly
    # slide. Its front edge only rolls into view as the child sits up.
    if t<3.8:p.far_under=True
    if 3.8<=t<4.94:
        p.reachweight=(p.reachweight[0],p.reachweight[1]*sweep(t,3.8,4.94))
    for j,at in enumerate(PADDLES):
        dt=t-at
        if not -.68<dt<.81:continue
        # Dip a flipper into the vapour, sweep it backwards, then fold it
        # up for recovery. The other wing stays clear of the backpack.
        k=j%2
        q=sweep(dt,-.68,-.10,.32)*(1-sweep(dt,.25,.81,.33))*(1-sweep(t,20.53,20.92))
        pressure=ramp(dt,-.22,-.03,.26,.48)
        p.tilt+=8*pulse(dt,0,.18)
        p.lean+=5*pulse(dt,-.1,.21)-9*pulse(dt,.34,.19)
        p.y+=14*z*pressure
        p.sy*=1-.12*pressure
        v,h=track(dt,[(-.68,7,1),(-.42,22,42),(-.17,61,78),(0,34,108),
               (.22,-39,122),(.39,-91,72),(.55,-127,7),(.77,-115,-54)])
        target=(v+(163 if k else -47),h)
        o=p.shoulder(k)
        target=lerp(o,target,min(1.,224/max(1,dist(target,o))))
        reach(p,k,target,q*(1-p.reachweight[k]))
    return p
def spinout(c,t):
    # Meadow followed in the same direction as the outgoing pack from the lake.
    dx=-429-165*t
    with space(c,dx,41+237*smooth(1.39,4.19,t)):
        outline=[(u,485+.198*u+4*sin(u*.26)) for u in range(0,1730,8)]
        cut=poly(outline+[(1699,1060),(0,1060)])
        with mask(c,cut):
            stamp(c,load('lake'),836,470.5,1672,941)
            grass(c,t+21)
    for j in range(4):
        mist(c,829-163*j-123*t,690+39*j+95*smooth(2,5,t),1128,243,t,3+j,.68+ .2*si(j*70+t*13),11,-12)
def island(c,t,x,y,w,f=1,glow=1):
    with space(c,x,y,0,w/1536*f,w/1536):
        stamp(c,leaf('isle'),0,0,1536,1024)
        ribbon_water(c,[(-193,-116),(-263,-87),(-221,96),(-241,323)],t,16,29,.81)
        blot(c,-79,-254,177,188,0xffbb47,(.55+.073*sin(t*4.73))*glow)
        twinkle(c,-56,-262,t,2.6,glow,0xffef9d)
def shot(c,t):
    if t<6:cam=track(t,[(0,1.348,677,583),(1.79,1.206,802,535),(3.19,1.289,897,560),(4.52,1.172,912,512),(6,1.069,885,484)])
    elif t<16:cam=track(t,[(6,1.277,866,511),(7.84,1.206,856,469),(9.28,1.218,832,484),(11.76,1.291,808,460),(14.59,1.279,862,478),(16,1.195,931,452)])
    else:cam=track(t,[(16,1.057,874,464),(17.77,1.063,807,467),(19.81,1.018,843,473),(21.88,1.045,867,454),(24,1.281,1017,396)])
    plate(c,'dream',cam)
    stars(c,t,88,(401,0,1194,318))
    # Layered travel. Distant tops change position over tens of seconds, the near
    # pine crosses in less than four. The lamp is always ahead on screen right.
    world=beat(t,0,0,5,112,8,243,11.7,310,13.71,351,16,674,18.88,1398,21.55,2051,24,2304)
    for j in range(5):
        mist(c,442+j*398-.31*world,396+j*52,792,149,t,j+1,.55,4,-14)
    island(c,t,1517-world*.61,539+21*sin(t*.64),524,-1,.46)
    if t<9:spinout(c,t)
    if t>15.45:
        u=smooth(18.83,24.94,t)
        island(c,t,1689+235*smooth(18.42,15.45,t)-275*u,364+85*u,381+561*u,1,smooth(18.99,20.41,t))
        twinkle(c,1663-293*u,299-15*u,t,2.84,smooth(18.86,20.72,t),0xffe594)
    x,y,z,a=sail(t)
    cloud(c,x,y,z,a,t)
    p=voyager(t)
    if t>=1.34:contact(c,p.x,p.y+152*p.size,150*p.size,21*p.size,0x86678b,.61)
    draw(c,p)
    if t<=2.17 or 21.79<=t<22.15:
        bx,by,r=weight(t)
        loosebag(c,bx,by,129*z,r,t>21)
    if t>1.63:
        for k in (0,1):
            mist(c,x+z*(129-198*k),y+49,453*z,103*z,t,4+k,.51,2,0)
    for j,at in enumerate(PADDLES):
        dt=t-at
        if .03<dt<.93:
            # Pin the little cloud curl to the earlier wrist contact.
            touch=tip(voyager(at),j%2)
            pos=add(touch,(-132*dt,22-40*sin(pi*dt)))
            mist(c,*pos,193*dt,127*dt,t,j+3,.89*sin(dt*3.32),2,0)
            sparks(c,*pos,dt,8,143,.84,0xfff5e6,49+j,.63,496)
    if 12.37<t<23.8:
        u=beat(t,12.34,2411,15.81,1943,17.83,1376,19.44,478,21.91,-712)
        island(c,t,u,827+83*sin(.42*t),1269,-1)
    for k in range(5):
        xx=475*k-156-world*1.24
        if -811<xx<2280:mist(c,xx,884+34*cos(k),982,323,t,k+2,.83,-4,-3)
    blossom_fall(c,t,19,12,.9,(0,0,1672,933),1.09)
    dust(c,t,15,n=52,alpha=.91)
    fallstar(c,t-5.03,1348,49)
    screen(c,0x193564,.29*smooth(19.23,24.73,t))
    if t<1.38:mist(c,947,343,2985,1289,t,8,.93*smooth(1.38,0,t),-11,-155)
