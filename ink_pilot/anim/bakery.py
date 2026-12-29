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
    cam=track(t,[(0,1.5,571,321),(1.37,1.31,725,371),(2.74,1.074,827,492),(3.86,1.11,885,516),(4.91,1.19,951,534),(6,1.37,1059,568)])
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
    p.blink=max(blink(t,.61,1.95,2.75,3.98,5.22),ramp(t,3.29,3.43,3.68,3.92))
    p.tailside=flip;p.scarfwind=.58;p.mood=.93*ramp(t,2.47,2.79,3.17,3.4)
    p.tilt+=flip*beat(t,1,.7,2.51,0,2.92,8,3.56,-14,3.89,-9,4.36,-18,4.78,5,5.33,-9,6,-18)
    p.eye_y=-.72;p.open=beat(t,0,.32,2.42,.28,2.82,.72,3.42,.08,4.22,.87,5.39,.58,6,.81)
    p.head_dx+=flip*13*sin(11*t)*ramp(t,3.1,3.29,3.79,4.1)
    under(c,p,840-49*smooth(.1,2.9,t),.65)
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
    opening=ramp(t,7.38,8.1,8.59,9.07)
    squash(p,.32*pulse(t,10.06,.16)-.244*opening-.14*pulse(t,9.8,.19))
    p.blink=max(blink(t,6.61,7.71,8.74,10.66,11.89),ramp(t,9.35,9.74,10.38,10.56))
    p.open=beat(t,6,.61,7.33,.31,8,.05,8.76,.15,9.24,.66,9.82,.99,9.99,.21,10.59,.25,11.19,.92,12.06,.38,12.92,.71)
    p.mood=beat(t,8,.1,8.96,.88,9.68,-.7,10.47,-.44,11.01,.94,12.44,.31)
    p.head_dx+=sin(t*28)*5.3*ramp(t,8.41,8.75,9.16,9.32)
    p.hat+=6.3*sin(14*t)*ramp(t,9.85,10,10.3,10.71)
    cover=ramp(t,9.21,9.74,10.41,10.98)
    reach(p,0,local(p,(753,492)),opening)
    for k in (0,1):
        if cover:reach(p,k,p.upper(((34 if k==0 else 67),21)),cover)
    if t>11.83:reach(p,0,local(p,(805,443)),smooth(12.27,12.95,t))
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
    p=on(t,603,850,.786,66,59)
    q=beat(t,14.2,0,14.61,.56,15.09,1,15.49,1.47,15.95,2)
    stride(p,q,2,(603,850),(782,780),46,.16,airtime=16)
    p.yaw=beat(t,13,66,13.91,57,14.68,41,15.9,14,16.79,6,17.83,13,19.36,5,21.37,17,22,25)
    p.look=beat(t,13,59,13.44,74,14.07,65,14.52,43,15.22,8,15.92,-13,16.84,6,18.56,2,19.71,8,20.08,-9,20.74,16,21.39,41,22,69)
    p.tilt+=beat(t,13,-12,13.48,-19,13.84,2,14.34,4,14.96,6,15.64,-5,16.21,11,16.77,-7,17.95,7,18.83,2,19.36,-6,20.09,11,20.48,1,21.58,-12,22,-16)
    p.blink=max(blink(t,13.86,15.59,16.29,17.76,19.26,21.43),ramp(t,20.19,20.36,20.79,21.07))
    p.open=beat(t,13,.46,13.6,.74,13.89,.27,14.54,.35,15.75,.3,16.38,.52,17.48,.13,18.58,.06,19.43,.91,20,.71,20.36,.1,21.02,.51,21.67,.59)
    p.smile=.94;p.mood=-.54*ramp(t,17.94,18.37,18.74,19.16)+.77*pulse(t,19.38,.32)
    sit(p,smooth(15.65,16.25,t),(12+10*si(t*354),13+17*si(t*342+151)))
    p.y+=15*pulse(t,16.29,.12);p.lean+=5*pulse(t,16.33,.17)
    bow(p,.75*pulse(t,13.87,.22))
    p.hat-=6*pulse(t,13.76,.24);p.lift+=15*pulse(t,13.69,.19)
    p.scarfwind=.38+.12*sin(t*2.66)
    p.botharms=True
    carry=smooth(13,13.7,t);setdown=smooth(16.63,17.85,t)
    center=lerp((866,396),p.world((11+166*si(p.yaw),-49)),carry)
    center=lerp(center,(1080,689),setdown)
    # The paper wrapper opens, the bun is lifted, then pulled into two pieces.
    st=smooth(16.78,17.52,t)
    take=smooth(16.9,17.74,t)
    split=smooth(18.64,19.02,t)
    spread=(167+15*si(t*179))*split
    bx=lerp(add(center,(0,-58)),p.world((12,-81+13*sin(t*4))),take)
    bx=add(bx,(0,-34*pulse(t,17.63,.34)+6*sin(24*t)*ramp(t,18.02,18.25,18.7,18.83)))
    bite=pulse(t,20.38,.36)
    left=lerp(add(bx,(-spread*.62,0)),p.beak(),bite)
    right=add(bx,(spread*.62,7*sin(6*t)-30*split))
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
    for k,pt in enumerate((left,right)):
        pos=lerp(center,pt,take if k==0 else smooth(17.59,18.1,t))
        dest=add(pos,((1 if k else -1)*(51-28*split),21))
        reach(p,k,local(p,dest),1 if k==0 else smooth(13.05,13.67,t))
    if t<14.23:reach(p,0,p.upper((-46,-102)),ramp(t,13.21,13.63,13.74,14.17))
    under(c,p,mix(850,760,smooth(14,16.15,t)),.75)
    if setdown>.1:
        contact(c,1080,755,92,12,op=.64*setdown)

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
