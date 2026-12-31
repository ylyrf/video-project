"""12. A moving patch of evening sun, two shuffles on the wall, a boat
and an almost subjective view through the tips of the traveller's flippers."""
from travel import *
def petals(c,t,w=1):
    for j in range(13):
        u=(t*.21+.19*j)%1
        x=208+1046*u+85*sin(j*2+4*u);y=-9+901*u+57*sin(j*2+17*u)
        petal(c,x,y,.81+j%3*.28,135*j+330*u,w*sin(pi*u)**.52,0xe84c6b)
def alley(c,t):
    cam=track(t,[(0,1.156,744,524),(1.69,1.09,779,508),(3.36,1.145,767,520),(4.94,1.371,755,511),(6.98,1.992,784,504)])
    plate(c,'alley',cam)
    glitter(c,t,(1079,451,114,79),n=24)
    dust(c,t,77,n=54,color=0xffeca9)
    p=on(t,0,0,beat(t,0,.642,1.71,.584,3.29,.547,4.79,.451,5.73,.367,6.97,.309),
        beat(t,0,56,1.76,57,2.41,21,3.18,42,3.78,71,4.9,113,5.79,144,6.91,112))
    if t<3.41:
        q=beat(t,-.1,0,.63,2.08,1.5,4.76,2.21,6.81,2.8,7.71,3.14,8)
        stride(p,q*7/8,7,(-47,880),(574,804),24,.71,airtime=10)
        y=mix(880,804,q/8)
    else:
        q=beat(t,3.41,0,4.37,1.29,5.06,2.65,5.63,4.31,6.33,5.84,6.93,7)
        stride(p,q*5/7,5,(574,804),(762,654),23,.69,airtime=7)
        y=mix(804,654,q/7)
    p.look=beat(t,0,42,.79,57,1.63,62,2.36,9,2.97,42,3.68,68,4.18,87,5.41,114,5.94,94,6.36,67,6.91,93)
    p.tilt+=beat(t,0,-8,1,3,1.7,8,2.12,13,2.48,4,2.86,-9,3.52,-12,4.1,4,5.13,1,6.41,-18)
    p.blink=max(blink(t,.77,1.78,2.96,3.42,4.83,5.97),ramp(t,2.18,2.41,2.64,2.83))
    p.scarfwind=.61+.29*sin(t*1.92);p.smile=.97
    p.open=beat(t,0,.56,1.83,.87,2.08,.32,2.57,.72,3.49,.86,4.07,.46,5.61,.24,6.56,.89)
    p.wing=(p.wing[0]-94*pulse(t,2.41,.48),p.wing[1]-49*pulse(t,2.41,.63))
    if t>5.9:p.wing=(mix(p.wing[0],-28,smooth(5.91,6.75,t)),p.wing[1])
    under(c,p,y,.62,0x654040)
    draw(c,p)
    # He disappears through the gate. Only the blue door should obscure his right side.
    if t>5.99:
        with mask(c,closed((868,289),(951,252),(975,385),(963,694),(859,679),(863,436))):
            stamp(c,load('alley'),836,470.5,1672,941)
    shade(c,815,637,678,350,0xffd992,.16+.29*smooth(5.72,7,t))
    petals(c,t)
    screen(c,0xffefc3,.51*smooth(6.57,7.09,t))
def sail(c,t):
    if t<=13.92:return
    x=beat(t,13.81,488,15.13,666,16.53,826,17.59,958,18.68,1087,20.03,1292,21.75,1484,23.41,1621)
    y=beat(t,13.81,593,16.78,584,18.52,562,20.11,541,22.77,512)+1.8*sin(t*3.16)
    scale=beat(t,13.81,1.27,16.31,1.08,18.23,.86,20.53,.57,22.83,.28)
    op=ramp(t,13.96,14.98,21.91,23.03)
    with space(c,x,y,2.84*sin(2.9*t),scale):
        boat=closed((-61,-13),(58,-16),(47,-3,32,4),(-38,5),(-54,1,-61,-13))
        fill(c,boat,0x553332,op)
        line(c,path((-17,-4),(-17,-136)),0x543e3c,3.81,op,.27)
        for i in [0,1]:
            q=closed((-12,-135),(8,-106,48,-45,48,-24),(-12,-22)) if not i else closed((-24,-119),(-66,-75,-55,-49,-70,-29),(-24,-24))
            fill(c,q,wash('paper',.75),op)
            fill(c,q,0xffce82,(.51 if i else .2)*op)
            edge(c,q,1.64,0x9c6356,op)
        brush(c,[(-18,-129),(-33,-144),(-46,-128),(-67,-135)],9.4,0xcc4638,op)
        for k in range(8):
            u=sin(2.71*t+k*43)*10
            brush(c,[(-44-u,7+4*k),(-31,6+6*k),(-11+2*u,11+6*k),(u+14,9+4*k)],3.6,0xffebce,op*(.91-k*.08))
        brush(c,[(-246,13),(-187,8),(-56,14),(76,-2)],3.2,0xfff1d7,.94*op)
def evensong(c,t,cam):
    plate(c,'aegean',cam)
    x=1044;y=beat(t,7,375,15,417,18,438,23,469)
    r=49
    with mask(c,poly([(0,0),(1672,0),(1672,495),(0,495)])):sun(c,x,y,t,r)
    for j in range(4):
        mist(c,861+144*j,315+j*54,870,79,t,j+2,.16,-6,-5)
    glitter(c,t,(908,510,296,247),n=181,color=0xfffac9)
    glitter(c,t,(691,501,919,222),n=94,color=0xffd097,alpha=.61)
    for k in range(4):
        u=t-7
        xx=1045+17*k+32*sin(.81*t+k)+53*u
        if xx<1672:
            swift(c,xx,187+28*k-6*u-9*sin(t*1.69+k),t+k*.26,7,.78-.084*k,0x5c5158,.69)
    sail(c,t)
    return x,y
def shuffle(c,t):
    cam=track(t,[(7,1.051,824,471),(8.24,1.105,885,495),(9.41,1.196,929,536),(10.37,1.297,971,542),(11.58,1.294,963,525),(13.26,1.337,975,513),(14.98,1.433,1021,513)])
    sx,sy=evensong(c,t,cam)
    x,yaw,look,a,b=track(t,[(7,410,68,73,-4,3),(7.62,505,81,81,-11,7),(7.97,558,62,57,4,2),(8.31,581,59,61,-7,-4),(8.76,592,83,86,-16,-6),(9.41,598,99,101,-13,6),
        (10.29,596,86,81,-11,9),(10.81,598,71,52,12,-1),(11.24,596,66,54,4,-11),(11.69,677,82,81,-5,6),(12.13,682,93,91,-9,7),
        (12.64,681,71,59,8,-8),(13.03,803,85,79,-11,7),(13.47,809,87,81,-12,3),(14.96,815,91,87,-9,4)])
    p=on(t,x,810,.873,yaw,look,tilt=a,lean=b)
    p.y-=13*pulse(t,11.46,.147)+15*pulse(t,12.92,.14)+69*pulse(t,7.61,.26)
    p.y+=64*smooth(7.9,7.13,t)
    sit(p,smooth(7.51,8.14,t),(15+12*sin(t*4.13),7+13*sin(t*4.5+3)))
    p.scarfwind=.81+.11*si(263*t);p.scarflift=2.2+6*si(211*t)
    p.open=beat(t,7,.82,7.91,.24,8.39,.84,9.16,.56,10.51,.21,10.87,.42,11.58,.56,12.31,.27,13.14,.73,14.57,.59)
    p.blink=blink(t,7.87,8.76,9.73,10.64,11.6,12.49,13.7)
    p.mood=beat(t,7,.81,9.47,.18,10.38,-.38,11.56,.24,12.61,-.21,13.74,.74)
    p.eye_y=si(a*6)
    p.wing=(beat(t,7,42,7.63,152,8.08,124,8.81,63,9.63,-21,10.43,-21,11.08,99,12.02,-16,12.79,64,13.59,-26,14.98,-13),beat(t,7,-21,7.63,29,8.67,61,9.6,-52,10.58,-41,11.22,24,12.21,-37,12.62,17,13.53,-37,14.97,-29))
    p.wsize=(1.01,1.13)
    # Perspective adjustment. A distant object is placed in the gap between the
    # two tips by moving the seat of the body rather than translating the sun.
    u=beat(t,8.6,0,9.67,1,10.32,.91,10.98,.03,11.87,.96,12.12,1,12.78,.28,13.59,1)
    # Let the upper tip meet the left edge and the lower one cradle the
    # sun. The first two reaches fall short until the final shift on the wall.
    for k,ref in enumerate(((sx+4,sy+67),(sx-48,sy-9))):
        o=p.shoulder(k)
        direction=sub(local(p,ref),o)
        span=(202+12*k)*(1+.064*smooth(12.54,13.52,t))
        reach(p,k,add(o,mul(direction,span/max(span,hypot(*direction)))),u)
    under(c,p,798,.71,0x805456)
    draw(c,p)
    screen(c,0xf67841,.069)
    petals(c,t,.54)
    screen(c,0xffefc3,.46*smooth(7.54,6.96,t))
def opening(c,t):
    cam=track(t,[(15,1.64,1038,422),(16.76,1.591,1036,432),(18.22,1.511,1046,463),(20,1.321,1028,488),(21.46,1.16,944,493),(23,1.07,890,497)])
    sx,sy=evensong(c,t,cam)
    # Reverse angle past both flippers. Body and arms pull away in one crane back.
    u=smooth(17.02,19.04,t);v=smooth(18.12,21.69,t)
    dx=64+183*u+6*sin(t*3.11);cy=sy-9+53*u+809*v
    for k in (-1,1):
        pt=(sx+k*(dx+4.1*sin(t*4.7+k)),cy+6*sin(t*3.24+k))
        with space(c,*pt,-k*(9+12*u),k,1):
            shape=closed((0,0),(-38,111,-63,347,-38,541),(168,587),(221,302,121,125,37,-11),(24,-32,6,-23,0,0))
            fill(c,shape,wash('ink',1.68))
            fill(c,shape,shader((4,11),(47,262),[0x66784d3b,0x2aab6961,0x012a2320]));edge(c,shape,4.33,0x52231e)
            brush(c,[(2,6),(-9,48),(-41,166),(-41,229)],6.95,0xffc46f,.87)
            brush(c,[(14,-14),(41,-17),(58,32),(93,93)],4.7,0xe1703c,.71)
    fade=smooth(19.17,21.83,t)
    if t>19.17:
        p=on(t,269+181*fade,810+614*(1-fade),.766,146,133,lean=1,tilt=-11+7*sin(t*1.39))
        p.feet=((-34,112,23),(60,101,-11));p.y+=9;p.sy=.926
        p.wing=(73,49);p.scarfwind=.97
        under(c,p,798,.64*smooth(.82,1,v));draw(c,p)
    dust(c,t,61,n=22,color=0xffcd85)
    screen(c,0xf68246,.047)
    for j in range(4):
        u=smooth(21.46+.12*j,23.46,t)
        if u>0:mist(c,1552-176*j,507+24*j,1512,196+377*u,t,j,.67*u,2,-4)
def shot(c,t):
    if t<7:alley(c,t)
    elif t<15:shuffle(c,t)
    else:opening(c,t)
