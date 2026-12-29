"""05. A little travelling companion appears when the window goes dark."""
from travel import *
from memory import roundbox
def passby(c,t):
    # Depth planes in the distance travel more slowly than the foreground trees.
    dz=clip((t-4)/19)
    with space(c):
        plate(c,'alps',(1.34-.15*dz,651+275*dz,565-161*dz))
        for k in range(3):mist(c,871+277*k,473+123*k,770,148,t,k+7,.37,-8,-14)
        ribbon_water(c,[(328,386),(366,401),(355,467),(365,523)],t,18,35,.88)
        ribbon_water(c,[(596,354),(625,370),(620,401),(630,456)],t,11,9,.93)
        glitter(c,t,(885,534,403,81),n=68)
        for k in range(2):swift(c,1343-45*t+56*k,293-24*sin(1.26*t+k)+11*k,t*.81+k*.42,7,-.61)
        if t<6:mist(c,866,693,1760,453,t,3,.69,1,-12)
    if t<6:return
    # Passing conifers outside. Foliage is seen through the whole width of the moving gondola.
    for j in range(14):
        u=1805+306*j-371*(t-8.92)
        if -538<u<2234:
            h=beat(j,0,581,3,1003,5,1053,9,1146,11,665,13,418)+107*si(823*j)
            fir(c,u,916,h,22+j,.94)
    if t>18.6:
        for j in range(2):
            u=1811+77*j-390*(t-19.78)
            if 700<u<1790:swift(c,u,364+37*j-14*sin(1.72*t),t+j*.41,8,-1.16,0x292c36,.76)

@lru_cache(24)
def evergreen(seed):
    # Pre-recorded ink brush gestures of a spruce, above and below the window.
    s,c=canvas(688,1460);c.clear(0);rng=Random(seed)
    c.translate(344,1450)
    color=rng.choice([0x213c38,0x2c4c4a,0x214347,0x273f44])
    stroke(c,[(0,0),(5,-675),(0,-1448)],[52,35,2],0x493426,.99,2)
    for j in range(33):
        k=j/33;y=-1440+j*37
        for sign in (1,-1):
            x=sign*rng.uniform(.67,1.17)*(22+265*k**.8)
            q=arcpts((0,y),(x*.46,y+54),(x*.85,y+147*k),(x,y+96*k),13)
            stroke(c,q,[13+85*k*max(0,sin(i*pi/13))**.51 for i in range(14)],color,.94,6)
            for i,(u,v) in enumerate(q):
                a=rng.uniform(.38,1.31)
                col=rng.choice([color,color,0x293c47,0x345354,0x26423e])
                shape=[(u,v-24*k),(u+sign*17,v+12),(u+sign*31,v+70*k),(u+sign*49*a,v+112*k*a)]
                brush(c,shape,29+21*k,col,.89)
                line(c,path((u,v-27*k),(u+sign*36*a,v+51*k)),0x7c9b7e,4,.42,2.6)
    # Outside the focal plane of the bench, the nearest needles soften in motion.
    s2,c2=canvas(688,1460);c2.clear(0)
    q=sk.Paint();q.setImageFilter(sk.ImageFilters.Blur(3.6,1.5))
    c2.drawImage(s.makeImageSnapshot(),0,0,SAMP,q)
    return s2.makeImageSnapshot()
def fir(c,x,y,h,seed,a=1):
    with space(c,x,y,5*si(seed*117)):
        stamp(c,evergreen(seed),0,-h/2,h*(.55+.13*si(267*seed)),h,a)
def boards(c,y0):
    p=poly([(0,y0),(1672,y0),(1672,1100),(0,1100)])
    fill(c,p,wash('hide',3.2));fill(c,p,0xffe3ad,.29)
    for i in range(-7,9):
        x=762+i*148
        line(c,path((x,y0),(x+i*35,976)),0x36231e,5,.92,1.2)
        line(c,path((x+5,y0),(x+i*35+4,976)),0xffda9d,2,.92,.82)
        for j in range(6):
            u=x+j*24
            line(c,path((u,y0),(u+15+14*i,858,u+27*i,958)),0x4c3225,1,.35,.81)
    line(c,path((0,y0),(1672,y0)),0x2a3332,17,.96)
    line(c,path((0,y0+11),(1672,y0+11)),0xe9b151,8,.94,1)
    line(c,path((0,y0+22),(1672,y0+22)),0x68422e,3,.81,.67)
def doors(c,t):
    open=ramp(t,1.5,2.58,4.61,5.54)
    with mask(c,roundbox(398,300,403,601,27)):
        for k in [-1,1]:
            with space(c,202*k*open+(398 if k<0 else 600),299):
                q=roundbox(0,0,202,615,6)
                fill(c,q,wash('red',1.7));edge(c,q,10,0x352d28)
                fill(c,q,0x9e1917,.38)
                frame=roundbox(12,21,178,318,31)
                fill(c,frame,0xffdfb5);edge(c,frame,7,0x4d2324)
                gl=roundbox(26,35,150,292,21)
                fill(c,gl,shader((10,14),(28,326),[0xd4375366,0xa3427f91,0xb635616e]))
                with mask(c,gl):
                    fill(c,poly([(0,274),(90,-8),(139,-8),(44,286)]),0xfffbe3,.28)
                edge(c,gl,8,0x302728)
                line(c,path((14,348),(192,348)),0x682720,6,.96,1)
                line(c,path((19,351),(177,351)),0xffaa76,4,.82,.4)
                line(c,path((46,556),(157,556)),0x99221d,5,.83,.82)
                edge(c,roundbox(66,385,67,23,5),5,0x862b22)
def enter(c,t):
    z=beat(t,0,1.008,2.48,1.065,4.41,1.226,6,1.27)
    stage(c,*camfix(z,beat(t,0,844,2,797,5.17,916,6,994),beat(t,0,464,2.3,494,4,507,6,441)))
    passby(c,t)
    dx=beat(t,0,1428,1.1,1157,1.91,1063,2.49,1044,5.15,1044,5.48,1058,6.24,1238)
    dy=438-31*(dx-1044)/455+5*sin(t*3.9)*smooth(1.86,.03,t)
    for k in [0,9]:
        a=(0,dy-343+(dx*.068)+k);b=(1672,dy-343+((dx-1672)*.068)+k)
        line(c,path(a,b),0x252b30,8,.96,.71);line(c,path(a,b),0xffc375,2.6,.89,.41)
    px=dx-182
    with space(c,dx-836*.79,dy-470.5*.79,0,.79):
        stamp(c,load('tram'),836,470.5,1672,941)
        if t<3.83:doors(c,t)
    underfoot=beat(t,0,861,1.61,828,2.74,816,3.79,736,5.8,736)
    contact(c,dx,794,554,54,0x453128,.74)
    boards(c,774)
    p=on(t,0,0,.574,66,57)
    q=beat(t,-.16,0,.42,1.03,.98,2.21,1.58,3.99,2.48,5)
    stride(p,q,5,(148,861),(626,815),21,.82)
    lift=smooth(2.84,3.74,t)
    if t>=2.46:
        p.size=.574-.061*lift
        p.x=626+(px-626)*lift
        p.y=815-177*p.size-75*lift-94*sin(pi*lift)**.91
        p.feet=((-64-51*sin(lift*pi),159-58*sin(lift*pi),33*sin(lift*pi)),(68+74*sin(lift*pi),159-35*sin(lift*pi),-22*sin(lift*pi)))
        squash(p,.39*pulse(t,2.84,.18)+.34*pulse(t,3.77,.16))
    p.yaw=beat(t,0,66,2.36,95,3.39,117,3.87,54,4.22,32,4.95,5,5.49,8)
    p.look=beat(t,0,52,1.5,78,2.6,83,3.05,91,3.43,86,3.86,21,4.31,-38,4.81,-58,5.27,-13)
    p.tilt+=beat(t,0,4,1.29,-13,2.2,3,2.75,6,3.21,-8,3.66,8,4.12,-6,4.66,-14,5.3,4)
    p.lean+=13*pulse(t,3.22,.33)-6*pulse(t,4.47,.27)
    p.blink=blink(t,.6,1.87,2.81,3.78,4.52,5.14)
    p.scarfwind=.84-.81*smooth(3.12,3.94,t)
    p.scarflift-=29*smooth(3.17,4.04,t)
    p.wing=track(t,[(0,139,56),(1,112,35),(2.21,68,54),(2.82,149,127),(3.36,163,4),(3.68,159,-26),(4.06,109,65),(4.49,53,46),(4.88,112,49),(5.42,124,47)])
    p.packangle+=15*sin(t*11)*ramp(t,3.32,3.6,4.28,4.92)
    p.open=beat(t,0,.47,2.35,.24,3.34,.92,3.8,.3,4.29,.67,4.86,.19,5.5,.56)
    p.mood=beat(t,0,.18,3.81,.16,4.52,.95,5.16,.23)
    if t<3.79:under(c,p,underfoot,.76*(1-sin(lift*pi)))
    if t<4.03:draw(c,p)
    else:
        with mask(c,roundbox(px-158,304,314,454,16)):draw(c,p)
    if t>=3.83:
        with space(c,dx-836*.79,dy-470.5*.79,0,.79):doors(c,t)
    dust(c,t,11,n=17)
def window_actor(t):
    x,y,z,yaw,look,tilt,lean=track(t,[
        (6,439,899,.953,57,31,-7,2),(6.68,461,880,.96,37,-8,4,8),(7.13,487,888,.975,39,44,1,1),(7.93,517,898,1.014,68,78,-16,4),
        (8.79,533,902,1.021,95,114,-7,2),(9.67,526,900,1.021,94,108,12,3),(10.59,535,895,1.02,76,92,-8,7),(11.57,556,899,1.021,61,65,-3,8),
        (12.37,518,896,1.021,51,38,-14,-9),(12.98,521,896,1.022,46,22,14,2),(13.52,553,896,1.019,66,61,5,8),(14.29,545,896,1.018,54,59,-5,3),
        (15.13,531,894,1.018,56,64,-8,-4),(15.94,539,895,1.018,47,45,5,1),(16.62,551,896,1.017,43,48,21,5),
        (17.23,547,896,1.014,46,39,18,5),(17.68,532,894,1.015,48,42,-21,-4),(18.24,538,896,1.017,51,49,-19,-1),
        (18.66,556,894,1.014,66,61,3,6),(19.54,561,896,1.015,79,86,-7,9),(20.34,538,896,1.012,73,76,-9,3),
        (21.1,520,894,1.011,87,94,-11,0),(22,505,898,1.01,118,125,-7,-1)])
    p=on(t,x,y,z,yaw,look,tilt=tilt,lean=lean)
    sit(p,1-smooth(7.08,8.16,t),(6+13*si(331*t),8+11*si(t*331+123)))
    squash(p,.34*pulse(t,7.29,.22)+.27*pulse(t,12.42,.17))
    p.scarfwind=.12;p.scarflift=-18+5*sin(2*t)
    p.packangle=9*sin(9*t)*ramp(t,6,6.12,7.56,8.43)
    p.camangle+=14*sin(7*t)*ramp(t,6,6.14,7.71,8.71)
    p.open=beat(t,6,.4,6.68,.16,7.12,.32,8.76,.82,9.33,.51,10.78,.32,11.39,.09,12.39,.94,13.07,.16,14.58,.68,15.39,.83,16.46,.12,17.26,.19,17.77,.38,18.27,.95,19.63,.27,20.63,.74,21.55,.36)
    p.blink=max(blink(t,6.76,7.39,8.93,10.67,11.41,12.34,12.61,13.57,15.48,17.57,18.79,20.21),ramp(t,17.94,18.21,18.46,18.71))
    p.mood=beat(t,6,.19,10.83,.18,11.37,-.27,12.39,1,13.58,.76,14.42,.23,16.59,-.15,18.14,.14,19.57,.72,20.71,.28)
    p.wing=track(t,[(6,108,68),(6.83,139,84),(7.22,121,73),(7.76,57,29),(8.29,59,22),(9.41,81,19),(10.43,124,67),
       (11.69,74,32),(12.35,117,-3),(12.86,79,21),(13.6,42,48),(14.01,62,64),(14.5,9,43),(14.78,-41,37),(15.01,0,34),(15.28,-42,41),(15.57,-6,46),(15.82,-26,51),(16.29,82,54),(17.48,97,69),(18.33,104,42),(19.13,28,23),(19.71,22,19),(20.02,48,29),(20.39,-21,51),(20.82,-8,57),(21.17,-26,54),(21.77,72,63)])
    p.eye_y=.53*sin(2*t);p.eye_x=.83*cos(3.2*t)
    return p
def view(c,t):
    if t<14:
        cam=track(t,[(6,1.036,850,478),(7.18,1.111,804,515),(8.41,1.029,827,472),(10.84,1.016,840,473),(12.38,1.132,853,497),(14,1.116,868,496)])
    else:cam=track(t,[(14,1.154,839,511),(15.74,1.168,839,517),(17.88,1.151,849,516),(19.64,1.076,865,477),(22,1.01,838,473)])
    stage(c,*camfix(*cam))
    dark=ramp(t,10.24,12.28,17.73,19.5)
    passby(c,t)
    screen(c,0x16333e,.39*dark)
    p=window_actor(t)
    # The virtual image lives at the equivalent distance on the other side of the glass.
    if dark>.01:
        ghost=replace(p,x=1127-(p.x-526)*.84,y=661+(p.y-711)*.84,size=p.size*.84,flip=-1,look=clip(84-.67*p.look,7,71),yaw=35)
        ghost.y-=82
        with mask(c,roundbox(62,128,1548,552,64)):
            c.saveLayer(None,sk.Paint(Alphaf=.64*dark))
            draw(c,ghost)
            c.restore()
            screen(c,0x779295,.09*dark)
    for j in range(4):
        u=(148+411*j-41*t)%1761
        fill(c,poly([(u,40),(u+73,40),(u-230,708),(u-315,708)]),0xfffde1,.067)
    stamp(c,load('cabin'),836,470.5,1672,941)
    screen(c,0x172a39,.14*dark)
    under(c,p,898,.84)
    draw(c,p)
    screen(c,0x1c3547,.068*dark)
    blot(c,1307,93,478,717,0xffe1a0,.42*pulse(t,19.53,.61))
    dust(c,t,4,n=26,alpha=.56)
def shot(c,t):
    if t<6:enter(c,t)
    else:view(c,t)
