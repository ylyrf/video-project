"""Shared effects for the ink short. Dynamic ink washes, flight, water and vegetation."""
from paint import *
from random import Random
@lru_cache(30)
def soft(name,blur=1.6):
    a=load(name).toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
    return bitmap(cv2.GaussianBlur(a,(0,0),blur)).makeRasterImage()
@lru_cache(12)
def haze(seed=2):
    # irregular edge, low frequency density plus four scales of wispy eddies
    rng=np.random.default_rng(seed)
    h,w=280,992
    field=np.zeros((h,w),np.float32)
    for i,a in enumerate([.25,.18,.12,.084,.042,.022]):
        z=rng.standard_normal((4*2**i,6*2**i),dtype=np.float32)
        field+=cv2.resize(z,(w,h),interpolation=cv2.INTER_CUBIC)*a
    yy,xx=np.mgrid[0:h,0:w]
    f=np.sqrt(((xx-w/2)/w*2.03)**2+((yy-h/2)/h*2)**2)
    weight=np.clip(1-f+.17*field,0,1)
    alpha=np.uint8(255*weight**.75*np.clip(.68+field*.65,0,1))
    im=np.empty((h,w,4),dtype=np.uint8)
    im[:,:,:3]=(255,250,240);im[:,:,3]=alpha
    return bitmap(im)
def mist(c,x,y,w,h,t,seed,opacity=.52,ang=0,dx=-12):
    with space(c,x+t*dx,y+8*sin(.46*t+seed),ang):
        stamp(c,haze(seed%11),0,0,w,h,opacity)
def dust(c,t,seed=4,x=0,y=0,w=1672,h=900,n=19,alpha=.6,color=0xffefd8):
    rng=Random(seed)
    for i in range(n):
        u=x+(rng.random()*w-t*rng.uniform(11,27)+9*sin(.7*t+i))%w
        v=y+(rng.random()*h+t*rng.uniform(-13,18)+11*sin(.94*t+i))%h
        sz=rng.uniform(1.4,3.4)
        a=alpha*max(.0,sin(t*2.0+i*1.3))**1.4
        if a>.01:
            fill(c,ell(u,v,sz,sz*.92),color,a)
            if sz>2.8:blot(c,u,v,sz*4,sz*4,color,.3*a)
def petal(c,x,y,sz,ang,op=1,col=0xf49189):
    if op<.005:return
    with space(c,x,y,ang,sz):
        pet=closed((-8,0),(-3,-6,7,-6,9,-2),(7,0),(10,1,7,7,-8,0))
        fill(c,pet,col,op,.36)
        line(c,pet,0xba6462,1.1,.69*op)
        brush(c,[(-6,0),(-1,-3),(2,-4),(7,-3)],1.5,0xffece1,.97*op)
def blossom_fall(c,t,seed=3,num=6,alpha=.85,rect=(0,0,1672,941),speed=1,wind=-1):
    rng=Random(seed)
    x,y,w,h=rect
    for i in range(num):
        r=rng.uniform(.59,1.16)
        u=(rng.random()*w+t*speed*wind*rng.uniform(52,135)+31*sin(2*t+i))%w
        v=(rng.random()*h+t*speed*rng.uniform(44,79)+24*sin(t*1.9+i))%h
        angle=35*sin(t*1.55+3*i)+t*70+i*23
        op=alpha*min(1,8*u/w,8*v/h,8-8*u/w,8-8*v/h)
        with space(c,x+u,y+v,angle,r,r*(.27+.69*abs(cos(t*3+i)))):
            petal(c,0,0,1,0,op)
def swift(c,x,y,t,ang,sz,col=0x3c3834,alpha=.81):
    flap=sin(14.8*t+1.8)*ramp(t%3.1,.0,.22,.79,1.17)
    with space(c,x,y,ang,sz):
        tip=-12-12*flap
        brush(c,[(-6,1),(-3,-3),(4,-2),(9,-.6)],3.7,col,alpha)
        brush(c,[(-2,1),(-6,2),(-9,1),(-13,4)],2,col,alpha)
        brush(c,[(-4,.5),(-8,1),(-10,0),(-13,-1)],2,col,alpha)
        brush(c,[(1,1),(8,tip*.3),(3,tip*.77),(-4,tip)],3.8,col,alpha)
        brush(c,[(0,1),(1,tip*.51),(-10,tip*.78),(-12,tip*.79)],3.1,col,alpha)
def drop(c,x,y,r,ang=0,aspect=1.14,seed=0):
    with space(c,x,y,ang,r,r*aspect):
        q=closed((0,-1.29),(-.26,-.56,-1,-.31,-.85,.33),(-.79,.89,-.32,1,.05,1),(.6,1,1,.49,.83,-.03),(.69,-.49,.31,-.64,0,-1.29))
        fill(c,q,shader((0,-1),(0,1),[0x95abc1b7,0x96c4dbd5,0xbf44535b,0x88faf8f1],[0,.43,.79,1]))
        line(c,q,0x574f3d,.076,.8)
        fill(c,ell(.26,-.09,.25,.27),0xfffef7,.99)
        fill(c,ell(-.29,.53,.115,.11),0xfefdf4)
        line(c,path((-.36,-.52),(-.73,-.22,-.85,.26,-.57,.56)),0xffffff,.105,.96)
def sparks(c,x,y,t,amount,dx=64,sz=1,col=0xfdfaf4,seed=10,life=.49,gravity=720):
    if t<0 or t>life or amount<=0:return
    rng=Random(seed)
    for i in range(amount):
        vel=rng.uniform(-dx,dx)*sz;up=rng.uniform(life*.4,life*1.15)*gravity*sz
        xp=x+t*vel;yp=y+t*(t*gravity*sz-up)
        if yp>y:continue
        r=rng.uniform(1.7,5.7)*sz
        op=1-(t/life)**1.8
        with space(c,xp,yp,degrees(atan2(2*t*gravity*sz-up,vel)),1):
            fill(c,ell(0,0,r*1.27,r*.72),col,.9*op)
            line(c,path((-r*3.4,0),(r,0)),col,r*.39,op*.81)
def twinkle(c,x,y,t,sz=1,alpha=1,col=0xffffec):
    if alpha<=0:return
    with space(c,x,y,15*si(t*123),sz):
        blot(c,0,0,14,14,0xffdb83,alpha*.38)
        fill(c,ell(0,0,2,2),col,alpha)
        for a in (0,90):
            with space(c,ang=a):brush(c,[(-10,0),(-4,0),(2,0),(10,0)],2,col,alpha)
def ribbon_water(c,coords,t,n=10,width=58,alpha=.8,seed=7):
    # Water streams accelerate over the lip, different thin ink-white filament lengths.
    rng=Random(seed)
    a,b,d,e=coords
    for j in range(n):
        offset=(rng.random()-.5)*width
        rate=rng.uniform(.68,1.28)
        life=(t*rate*2.3+rng.random())%1.0
        w=rng.uniform(.65,2.75);length=rng.uniform(.085,.48)
        ps=[]
        for k in range(8):
            r=min(1,life+length*(k/7-.5));r=max(0,r)**1.47
            v=1-r
            x,y=tuple(v**3*a[m]+3*v*v*r*b[m]+3*v*r*r*d[m]+r**3*e[m] for m in (0,1))
            ps.append((x+offset*(.51+r*.5)+sin(r*9+offset+t*6)*1.9,y+offset*.07))
        stroke(c,ps,[w*sin(pi*k/7)**.59 for k in range(8)],0xfffcf2,alpha*sin(pi*life)**.65,0)
def contact(c,x,y,w,h=0,col=0x322327,op=.68):
    if not h:h=w*.15
    blot(c,x,y,w*1.56,h*1.47,col,op*.41)
    blot(c,x,y,w,h*.66,col,op)
    brush(c,[(x-w*.89,y+2),(x-.33*w,y-2),(x+.37*w,y+2),(x+w,y)],h*.29,col,op*.76)
def shrub(c,kind,x,y,width,tilt=0,flip=False,anchor=(.92,.91),opacity=1):
    im=leaf(kind)
    h=width*im.height()/im.width()
    with space(c,x,y,tilt,-1 if flip else 1,1):
        stamp(c,im,(.5-anchor[0])*width,(.5-anchor[1])*h,width,h,opacity)
def stage(c,z,x,y):
    c.translate(836,470.5)
    c.scale(z,z)
    c.translate(-x,-y)
def camfix(z,x,y):
    return (z,clip(x,836/z,1672-836/z),clip(y,470.5/z,941-470.5/z))
