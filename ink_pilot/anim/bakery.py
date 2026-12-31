"""02. Turned by a scent. Glass slides up, soft sneeze, warm bread and a blossom."""
from travel import *

@lru_cache(4)
def bread(n):
    return segment(load('bun'),*[(82,42,474,555),(650,120,555,414),(83,690,449,523),(685,699,491,508)][n])
def bag(c,x,y,w,a=1,ang=0):
    with space(c,x,y,ang):stamp(c,bread(0),0,0,w,None,a)
def aromas(c,x,y,t,op=1):
    for i in range(5):
        q=(t*.36+i*.2)%1
        u=x-780*q;v=y+136*q-76*sin(6*q+.53*i)
        mist(c,u,v,224+87*q,71+48*q,t,i+5,.67*sin(pi*q)**.7*op,-5+19*cos(6*q+.53*i),0)
def plaza(c,t):
    cam=track(t,[(0,1.5,571,321),(1.37,1.31,725,371),(2.74,1.074,827,492),(3.86,1.136,832,533),(4.91,1.413,896,587),(5.33,1.524,971,595),(6,1.484,1153,590)])
    plate(c,'village',cam)
    for j,(x,y) in enumerate([(173,270),(210,252),(294,313),(971,218)]):
        steam(c,x,y,t+j*.74,1.49 if j!=3 else 1,1,.87)
    for j in range(2):
        ribbon_water(c,[(689-j*6,511),(667,513),(665-j*5,565),(666-j*6,588)],t,7,6,.79,seed=21+j)
    glitter(c,t,(633,575,105,20),n=14)
    swift(c,338+t*96,298-33*t+16*sin(t*1.53),t,-12,.61)
    yaw=beat(t,0,-57,2.7,-53,3.43,-26,4.01,0,4.58,42,5.9,61)
    flip=-1 if yaw<0 else 1
    look=beat(t,0,-46,1.5,-63,2.48,-59,2.8,-12,3.29,10,3.91,53,4.34,67,4.69,42,5.76,69)
    p=on(t,728,793,.501,abs(yaw),look*flip,flip)
    if t<3:
        q=beat(t,0,0,.63,.73,1.19,2,1.89,3.6,2.45,5.08,2.98,6)
        stride(p,q,6,(1203,840),(728,793),19,.62)
    if t>=4.45:
        q=beat(t,4.45,0,4.93,1,5.37,2.35,5.87,4.25,6.17,5)
        stride(p,q,5,(728,793),(1179,786),32,.86,airtime=11)
    p.blink=max(blink(t,.61,1.95,2.75,3.98,5.48),ramp(t,3.29,3.43,3.68,3.92))
    p.tailside=flip;p.scarfwind=.58;p.mood=.93*ramp(t,2.47,2.79,3.17,3.4)
    p.tilt+=flip*beat(t,1,.7,2.51,0,2.92,8,3.56,-14,3.89,-9,4.36,-18,4.78,5,5.33,-9,6,-18)
    p.eye_y=-.72;p.open=beat(t,0,.32,2.42,.28,2.82,.72,3.42,.08,4.22,.87,5.39,.58,6,.81)
    p.head_dx+=flip*13*sin(11*t)*ramp(t,3.1,3.29,3.79,4.1)
    # Fly a single high step like the original hello, letting the whole
    # diagonal, from push-off to greeting, arrive together.
    hi=ramp(t,4.31,4.9,5.55,6.01)
    p.look=mix(p.look,38+2*sin(6*t),hi)
    p.yaw=mix(p.yaw,36,hi*.85)
    p.open=mix(p.open,.97,hi)
    p.wing=(mix(p.wing[0],126,.62*hi),mix(p.wing[1],-53,.73*hi))
    p.tilt-=hi*4
    # Let this travelling pose open into the reference silhouette while
    # its supporting ankle keeps the same position on the paving.
    greet=ramp(t,4.978,5.171,5.217,5.365)
    if greet:
        p.tilt=mix(p.tilt,-9.6,greet)
        p.wing=(mix(p.wing[0],133,greet),mix(p.wing[1],-52,greet))
        p.wsize=tuple(mix(x,y,greet) for x,y in zip(p.wsize,(1.04,1.086)))
        p.lean=mix(p.lean,-1.8,greet)
        p.yaw=mix(p.yaw,36,greet)
        p.camangle=mix(p.camangle,-3,greet)
        p.camlift=mix(p.camlift,5,greet)
    under(c,p,p.floor if p.floor is not None else 793,.65)
    draw(c,p)
    if 1.83<t<5.7:aromas(c,1510,447,t-1.13,ramp(t,1.83,2.48,4.23,5.7))
    dust(c,t,2,n=27)
    blossom_fall(c,t,287,6,.83,(0,0,1672,879),.72)
def window(c,t):
    # Service window. Reflections travel with the lifting sash.
    a=smooth(10.77,11.84,t)
    aperture=closed((669,471),(670,212),(781,113,1298,127,1424,207),(1424,471))
    with mask(c,aperture):
        with space(c,0,-322*a):
            fill(c,poly([(664,103),(1428,103),(1428,481),(664,481)]),0xabcacf,.224)
            for x in (638,882,1240):
                for w,d in [(53,0),(14,71)]:
                    k=x+d+16*sin(t*.67)
                    fill(c,poly([(k,489),(k+w,489),(k+w+268,89),(k+276,89)]),0xfff9e3,.19)
            for q in [path((665,469),(1424,469)),path((1077,125),(1077,468))]:
                line(c,q,0x392b1d,19,.86,1.03);line(c,q,0x2a4e4a,14,.96,.76);line(c,q,0xffc976,2,.83,.8)
    if t>10.5:
        q=t-10.84
        twinkle(c,1587,193,t,2.23,pulse(q,.013,.18))
        twinkle(c,1611,171,t,1.28,pulse(q,.24,.15))
    dust(c,t,34,x=623,y=240,w=830,h=278,n=23)
def stepon(c,t):
    z,x,y=track(t,[(6,1.08,800,483),(7.75,1.16,852,509),(8.68,1.32,840,540),(9.62,1.38,797,541),(10.36,1.38,813,540),(11.62,1.076,893,477),(13,1.085,888,487)])
    plate(c,'shop',(z,x,y))
    window(c,t)
    q=beat(t,5.81,0,6.44,1.23,7.04,2.6,7.82,4)
    p=on(t,0,0,.786,beat(t,6,64,7.64,82,8.49,69,9.07,36,9.89,19,10.76,48,12.18,75,13,66))
    stride(p,q,4,(94,838),(603,850),24,.83)
    p.look=beat(t,6,47,6.86,62,7.63,73,8.42,66,8.91,31,9.58,15,10.13,6,10.58,22,11.06,62,11.46,74,12.46,47,13,59)
    p.tilt+=beat(t,6,-6,6.82,-14,7.64,-6,8.28,-11,8.57,-6,9.22,-15,9.8,-21,10.02,14,10.42,5,10.88,-6,11.55,-21,12.55,-6,13,-12)
    p.lean+=beat(t,6,0,7.56,4,8.23,10,8.84,5,9.47,-6,9.83,-8,10.04,9,10.65,2,11.14,-3,12.8,4)
    p.scarfwind=.35+.33*pulse(t,10.08,.34)
    opening=sweep(t,7.29,8.13)*(1-sweep(t,8.48,9.2))
    # Return from the sill along its own front arc. Between sniff and
    # sneeze both hands come to rest slightly ahead of the belly.
    prep=sweep(t,7.05,7.76)*(1-sweep(t,10.65,11.27))
    p.wing=lerp(p.wing,(60,67),prep)
    squash(p,.32*pulse(t,10.06,.16)-.244*opening-.14*pulse(t,9.8,.19))
    p.blink=max(blink(t,6.61,7.71,8.74,10.66,11.89),ramp(t,9.35,9.74,10.38,10.56))
    p.open=beat(t,6,.61,7.33,.31,8,.05,8.76,.15,9.24,.66,9.82,.99,9.99,.21,10.59,.25,11.19,.92,12.06,.38,12.92,.71)
    p.mood=beat(t,8,.1,8.96,.88,9.68,-.7,10.47,-.44,11.01,.94,12.44,.31)
    p.head_dx+=sin(t*28)*5.3*ramp(t,8.41,8.75,9.16,9.32)
    p.hat+=6.3*sin(14*t)*ramp(t,9.85,10,10.3,10.71)
    cover=sweep(t,9.09,9.82,.31)*(1-sweep(t,10.29,11.09,.35))
    # Lift onto the far toes to sniff, one heel curling behind. Both hands
    # come round the beak on the sneeze; the supporting foot bears the weight.
    if opening:
        planted=p.world(p.feet[1][:2])
        p.x+=38*opening;p.y-=16*opening
        p.tilt-=11*opening;p.lean+=6*opening
        curl=ramp(t,7.63,8.06,8.58,9.06)
        f=p.feet[0]
        p.feet=((mix(f[0],-171,curl),mix(f[1],73+12*sin(t*11),curl),mix(f[2],57,curl)),
                (*local(p,add(planted,(-4*opening,-9*opening))),17*opening))
        p.blink=max(p.blink,ramp(t,7.85,8.09,8.5,8.72))
        reach(p,0,local(p,(792,485)),opening)
        reach(p,1,local(p,(832,483)),opening)
    if cover:
        p.look=mix(p.look,4,cover)
        p.yaw=mix(p.yaw,7,cover)
        p.botharms=True
        p.grip=.96*smooth(.02,.64,cover)
        mouth=p.upper(beakpos(p.look,p.open))
        # Bring the wrists together in front of the scarf. On a sneeze
        # the forearms stay in front instead of flying past the ears.
        tips=[]
        for k in (0,1):
            a=natural(p,k)
            b=add(mouth,(-21 if not k else 21,19))
            bias=sin(pi*cover)
            tips.append(add(lerp(a,b,cover),((47 if k==0 else -49)*bias,12*bias)))
        p.anchor=tuple(tips)
        p.reachweight=(cover,cover)
    if t>11.82:
        h=smooth(11.84,12.87,t)
        p.lean+=6*h
        p.look=mix(p.look,54,h)
        p.x+=78*h
        squash(p,-.34*h)
        p.feet=((-64+23*sin(h*pi),159-42*sin(pi*h),26*sin(pi*h)),(69,158-41*sin(2*pi*min(h,.5)),-29*sin(2*pi*min(h,.5))))
        reach(p,0,local(p,(817,469)),h)
        reach(p,1,local(p,(896,470)),smooth(12.16,12.91,t))
    # Birthday-sized bun is slid along the serving ledge into reach
    if t>11.02:
        x,y,w=track(t,[(11.02,1269,436,89),(11.38,1214,402,139),(12.05,904,402,168),(12.28,875,398,174),(12.73,866,396,174)])
        with mask(c,closed((666,475),(668,181),(1433,180),(1439,506),(675,506))):
            contact(c,x,y+w*.57,w*.6,12,op=.75)
            bag(c,x,y,w,smooth(11.02,11.62,t),5*sin(t*11)*smooth(12.49,11.43,t))
        steam(c,x,y-w*.49,t,.75,1,smooth(11.18,12.11,t))
    under(c,p,848)
    draw(c,p)
    dust(c,t,4,n=21)
def lunch(c,t):
    # A third, sustained move goes from the thank-you to tiny crumbs.
    cam=track(t,[(13,1.233,807,518),(14.29,1.25,817,533),(15.92,1.195,818,527),(16.82,1.31,754,559),(18.38,1.47,734,541),(20.58,1.619,745,535),(22,1.546,765,534)])
    plate(c,'shop',cam,.82*smooth(16.12,19.41,t))
    window(c,t)
    p=on(t,681,850,.786,66,54)
    q=beat(t,14.2,0,14.61,.56,15.09,1,15.49,1.47,15.95,2)
    stride(p,q,2,(681,850),(782,780),26,.16,airtime=7)
    squash(p,-.34*smooth(13.66,13.01,t))
    p.yaw=beat(t,13,66,13.91,57,14.68,41,15.9,14,16.79,6,17.83,13,19.36,5,21.37,17,22,25)
    p.look=beat(t,13,54,13.44,68,14.07,65,14.52,43,15.22,8,15.92,-13,16.84,6,18.56,2,19.71,8,20.08,-9,20.74,16,21.39,41,22,69)
    p.tilt+=beat(t,13,-12,13.48,-19,13.84,2,14.34,4,14.96,6,15.64,-5,16.21,11,16.77,-7,17.95,7,18.83,2,19.36,-6,20.09,11,20.48,1,21.58,-12,22,-16)
    p.blink=max(blink(t,13.86,15.59,16.29,17.76,19.26,21.43),ramp(t,20.19,20.36,20.79,21.07))
    p.open=beat(t,13,.46,13.6,.74,13.89,.27,14.54,.35,15.75,.3,16.38,.52,17.48,.13,18.58,.06,19.43,.91,20,.71,20.36,.1,21.02,.51,21.67,.59)
    p.smile=.94;p.mood=-.54*ramp(t,17.94,18.37,18.74,19.16)+.77*pulse(t,19.38,.32)
    sit(p,smooth(15.65,16.25,t),(12+10*si(t*354),13+17*si(t*342+151)))
    p.y+=15*pulse(t,16.29,.12);p.lean+=5*pulse(t,16.33,.17)
    p.lean+=9*smooth(13.76,13,t)
    bow(p,.45*pulse(t,13.87,.22))
    p.hat-=6*pulse(t,13.76,.24);p.lift+=15*pulse(t,13.69,.19)
    p.scarfwind=.38+.12*sin(t*2.66)
    p.botharms=True
    carry=smooth(13,13.82,t);setdown=smooth(16.94,17.87,t)
    center=lerp((866,396),p.world((6+135*si(p.yaw),-54)),carry)
    center=lerp(center,(1015,690),setdown)
    # The paper wrapper opens, the bun is lifted, then pulled into two pieces.
    st=smooth(16.78,17.52,t)
    take=smooth(16.79,17.43,t)
    split=sweep(t,18.55,19.16)
    spread=(113+6*si(t*179))*split
    bx=lerp(add(center,(0,-58)),p.world((8,-88+10*sin(t*4))),take)
    bx=add(bx,(0,-34*pulse(t,17.63,.34)+6*sin(24*t)*ramp(t,18.02,18.25,18.7,18.83)))
    bite=pulse(t,20.38,.36)
    left=lerp(add(bx,(-spread*.62,0)),add(p.beak(),(-43,47)),bite)
    right=add(bx,(spread*.62,7*sin(6*t)-12*split))
    def holding(c,p):
        # Draw in local coordinates, above chest and behind both moving flippers.
        bag(c,*local(p,center),211,1-smooth(16.91,17.34,t),-3+3*sin(t*5))
        if t>16.91:
            with space(c,*local(p,center),9*setdown):
                stamp(c,segment(bread(0),8,127,448,412),0,0,207-44*setdown,180-18*setdown,smooth(16.91,17.34,t))
        if st>.001:
            if split<1:stamp(c,bread(1),*local(p,bx),222,None,st*(1-split))
            for k,target in enumerate((left,right)):
                with space(c,*local(p,target),(-1 if k==1 else 1)*13*split):
                    stamp(c,bread(k+2),0,0,(128+9*k),None,split)
    p.after_body=holding
    # Pick up the bun with the near hand first. The other hand guides the
    # wrapper by its inside lip, releases it, and returns under the bread.
    grip0=add(center,(-49,73-36*carry))
    grip1=add(center,(30+21*carry-96*setdown,74-37*carry-51*setdown))
    src=lerp(grip0,add(left,(-47+62*split,23)),take)
    w=smooth(17.69,18.25,t)
    dst=lerp(grip1,add(right,(47-62*split,23)),w)
    dst=add(dst,(0,-29*sin(w*pi)))
    p.grip=smooth(13.13,13.58,t)
    close=sweep(t,16.9,18.35)
    p.shoulder_delta=((-6*close,-14*close),(8*close,-3*close))
    reach(p,0,local(p,src))
    reach(p,1,local(p,dst))
    under(c,p,mix(850,775,smooth(14,16.15,t)),.75)
    if setdown>.1:
        contact(c,1015,758,92,12,op=.64*setdown)

    draw(c,p)
    if t>16.95:
        for k,target in enumerate((left,right)):
            steam(c,target[0],target[1]-38,t*.93+k,.65,1,.69*st)
    for j in range(13):
        v=t-18.78-.023*j
        if 0<v<.58:
            xx=779+v*(195*sin(j*4));yy=538-137*v+1034*v*v
            fill(c,ell(xx,min(758,yy),2.2+j%3,2.1),0xd88935,.93*smooth(.58,.44,v))
    for j in range(6):
        v=t-18.98-.29*j
        if 0<v<3.4:
            u=1196-236*v+54*sin(v*2.6+j);y=186+135*v+45*sin(v*3.36+2*j)
            petal(c,u,y,1.31+j*.11,t*126+j*172,.92,0xfff9f0)
    dust(c,t,4,n=29)
def shot(c,t):
    if t<6:plaza(c,t)
    elif t<13:stepon(c,t)
    else:lunch(c,t)
