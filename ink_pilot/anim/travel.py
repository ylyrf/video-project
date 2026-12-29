"""Common layout, performance and atmospheric animation for the journey.
Stage measurements in painted layout units. q == 1 is one weight transfer.
"""
from action import *
from air import *
from dataclasses import replace

def beat(t,*keys):
    return curve(t,list(zip(keys[::2],keys[1::2])))
def spot(p,x,y):
    return p.world((x,y))
def ground(p):
    return p.y+p.size*178
def setsoles(p,dy=0):
    p.feet=tuple((u,v+dy,r) for u,v,r in p.feet)

def on(t,x,y,z,yaw=38,look=None,flip=1,**kw):
    # Additional motion runs independently of the animated head and gaze.
    b=sin(t*3.97+1)+.3*sin(t*2.06)
    if look is None:look=yaw
    p=Pose(t=t+40,x=x,y=y-177*z,size=z,yaw=yaw,look=look,flip=flip,
           sy=1+.011*b,tilt=1.32*b,hat=.48*sin(t*3.81),head_dy=1.6*b,
           scarfwind=.61+.115*sin(3.57*t),scarflift=5*sin(2.4*t),
           wing=(108+5*b,70+5*sin(t*2.61)),wsize=(.91,.9),feet=((-64,159,0),(69,158,0)),
           camangle=3.6*sin(t*3.21),pack=.8*b,smile=.69,open=.28+.046*b,blush=.9)
    for key,val in kw.items():setattr(p,key,val)
    return p
def squash(p,amount):
    p.y+=amount*102*p.size
    p.sy*=1-amount*.55
    p.body_x*=1+.12*amount
    p.head_dy+=amount*21
    setsoles(p,-amount*102)
    return p
def sit(p,a=1,kick=(0,0),turnover=0):
    a=clip(a)
    targets=((-76+99*si(p.yaw),118-kick[0],-31-kick[0]*.47),(78+61*si(p.yaw),116-kick[1],-24-kick[1]*.43))
    p.feet=tuple(tuple(mix(k,d,a) for k,d in zip(f,g)) for f,g in zip(p.feet,targets))
    p.toe=(a*.94,a*.89);p.sit=a
    p.y+=20*p.size*a;p.lean-=a*(4+turnover);p.sy*=1-.057*a;p.pack-=10*a
    return p
def stride(p,q,n,start,end,lift=22,arm=1,stepside=1,heel=1,airtime=0):
    """Fixed contacts in stage space. q is editorially timed, not a looping sine walk.
    start and end are heel-line centres in layout coordinates. Planted foot stays
    at a specific point until the next support transfer, even with a changing slope.
    """
    q=clip(q,0,n);i=min(n-1,int(q));r=q-i
    z=p.size
    dx,dy=sub(end,start)
    sign=1 if dx*p.flip>=0 else -1
    stride=dx*p.flip/n/z
    def mark(k):
        x,y=lerp(start,end,clip((k-.5)/n))
        edge={0:-64,1:68,n:-64,n+1:68}
        if k in edge and n>1:
            x=(start if k<2 else end)[0]+z*p.flip*sign*edge[k]
            y=(start if k<2 else end)[1]
        return x,y
    x,y=lerp(start,end,q/n)
    busy=smooth(0,.72,q)*smooth(n,n-.71,q)
    b=sin(pi*r)
    dy=lift*b**1.48-7.8*busy*pulse(r,.06,.21)-5*busy*pulse(r,.94,.12)
    p.x=x;p.y=y-z*(177+dy)
    # early release, toe rolls out under the body, followed by the heel
    u=smooth(.035,.964,r)
    m0=lerp(mark(i),mark(i+2),u)
    trail=36*heel*b*sin(pi*2*r+.38)*sign
    m0=(m0[0],m0[1]-z*((49+.71*lift)*b**1.18+17*abs(si(trail))))
    m1=mark(i+1)
    push=sin(pi*clip((r-.1)/.8))**2*airtime
    def f(m,angle,h):return (*local(p,(m[0],m[1]-z*(17+h))),angle)
    feet=(f(m0,trail,0),f(m1,-7*push/40*sign,push))
    swap=((i+(stepside<0))%2)==1
    p.feet=feet[::-1] if swap else feet
    p.sy*=1+.033*b*busy-.055*(1-b)*busy
    sinc=cos(pi*q)*(1 if stepside>0 else -1)*sign*busy
    p.lean+=sign*(5+lift*.12)*busy+3.5*sinc
    p.tilt+=busy*(1.65-3.2*b)+sinc*2.68
    p.hat+=sin(q*tau-.65)*3*busy;p.head_dy+=busy*5*cos(q*tau-.77)
    p.wing=(mix(p.wing[0],97-63*sinc*arm,busy),mix(p.wing[1],78+56*sinc*arm,busy))
    p.camangle+=(16+lift*.14)*sin(pi*q-1.5)*busy
    p.pack+=busy*(lift*.23)*sin(tau*q-.54)
    p.packangle+=busy*6*sin(pi*q-1)
    p.scarfwind=mix(p.scarfwind,1,busy);p.scarflift+=busy*7*sin(pi*q-.4)
    return p
def raise_cam(p,q):
    p.shotlift=q
    if q>0:
        p.anchor=(attached(p.shoulder(0),p.upper((164,26)),p.wing[0],p.wsize[0]*207,q),None)
    return p
def reach(p,k,target,a=1):
    pts=list(p.anchor);a=clip(a)
    pts[k]=attached(p.shoulder(k),target,p.wing[k],p.wsize[k]*207,a)
    p.anchor=tuple(pts)
    return p
def tip(p,k=0):
    if p.anchor[k] is not None:return p.world(p.anchor[k])
    return p.world(add(p.shoulder(k),turn((207*p.wsize[k],0),p.wing[k])))
def bow(p,q):
    p.lean+=18*q;p.tilt+=22*q;p.sy*=1-.2*q;p.head_dy+=31*q
    p.blink=max(p.blink,q);p.open*=1-.7*q
    p.wing=tuple(mix(a,b,q) for a,b in zip(p.wing,(134,123)))
    return p
def under(c,p,y=None,a=.71,col=0x332427,w=1):
    if y is None:y=ground(p)
    contact(c,p.x,y,171*p.size*w,30*p.size*w,col,a)
    for f in p.feet:
        xx,yy=p.world(f[:2]);fac=1-smooth(24,116,(y-yy)/p.size)
        contact(c,xx,y-2*p.size,60*p.size,16*p.size,col,a*fac)
def plate(c,name,cam=(1,836,470.5),blur=0):
    stage(c,*camfix(*cam))
    if blur<1:stamp(c,load(name),836,470.5,1672,941)
    if blur>0:stamp(c,soft(name,1.9),836,470.5,1672,941,blur)
def screen(c,col,a):
    if a>0:c.drawPaint(ink(col,a))
def glass(c,p,y,opacity=.18,col=None,slant=0,sy=.77,dx=0,start=0):
    # Reflected wet floor or cast silhouette projected from the foot-plane.
    if opacity<.006:return
    paint=sk.Paint(Alphaf=clip(opacity))
    if col is not None:paint.setColorFilter(sk.ColorFilters.Blend(alpha(col),sk.BlendMode.kSrcIn))
    c.save()
    c.translate(dx,y+start);c.skew(slant,0);c.scale(1,-sy);c.translate(0,-y)
    c.saveLayer(None,paint)
    draw(c,p)
    c.restore();c.restore()
def shade(c,x,y,a,b,col,amt):
    with space(c,x,y,0,a,b):
        fill(c,ell(0,0,1.01,1.01),radial((0,0),1,[alpha(col,amt),alpha(col,.9*amt),alpha(col,0)],[0,.42,1]))
def sun(c,x,y,t,r=42):
    blot(c,x,y,r*6,r*4,0xffce76,.17+.025*sin(1.9*t))
    blot(c,x,y,r*2,r*1.7,0xfff7cf,.38)
    fill(c,ell(x,y,r,r),0xfff9dc,.97)
    brush(c,[(x-5*r,y+7),(x-3*r,y+8),(x+r,y+6),(x+3*r,y+6)],3.1,0xfffeeb,.68)
def breath(c,x,y,t,dir=1,scale=1):
    for j in range(5):
        u=(t-j*.06)/1.61
        if 0<u<1:
            mist(c,x+dir*scale*(110*u+26*j*u),y-114*scale*u**1.27-j*5,(103+j*11)*scale*(u+.35),(64+9*j)*scale*(u+.45),u,j+1,.72*sin(pi*u),-19*dir,0)
def steam(c,x,y,t,sz=1,left=1,opacity=1):
    for i in range(9):
        f=(t*.39+.113*i)%1
        u=x+left*sz*(11*sin(2.6*t+i)-98*f*f);v=y-sz*(192*f+12*sin(t+i))
        mist(c,u,v,sz*(53+107*f),sz*(84+61*f),f,i%5,opacity*.53*sin(pi*f)**.7,-29*left,0)
def glitter(c,t,rect,seed=32,n=95,color=0xfff5ca,alpha=.87,wind=-1):
    rng=Random(seed)
    x,y,w,h=rect
    for i in range(n):
        s=rng.uniform(.38,1.12)
        u=x+rng.random()*w+s*11*sin(t*1.72+i)*wind;v=y+h*rng.random()+sin(2.52*t+i)*3*s
        life=max(0,sin(t*rng.uniform(1.63,3.19)+i*3.17))**3.5*alpha
        if life>.025:
            ww=rng.uniform(3,17)*s
            brush(c,[(u-ww,v+1),(u-.46*ww,v-3),(u,v+1.8),(u+ww,v-.8)],2.7*s,color,life)
            if s>1.01 and i%2==0:twinkle(c,u,v,t,.84*s,life,color)
def rings(c,x,y,t,r=90,a=.74,col=0xffefb8,age=1.4,asp=.21):
    for i in range(3):
        u=(t-i*.17)/age
        if not 0<u<1:continue
        d=r*(1-(1-u)**1.68)
        for th in [17,102,191,275]:
            pts=[(x+co(th+j*4.4)*d,y+si(th+j*4.4)*asp*d+sin(th*3+j*.5+u*4)*1.1) for j in range(18)]
            line(c,poly(pts,False),col,1.9-i*.32,a*sin(pi*u**.71),.49)
def powder(c,t,force=1,n=70,seed=141,alpha=.84,col=0xfffdf9,rect=(-16,-18,1704,980)):
    rng=Random(seed)
    x,y,w,h=rect
    for i in range(n):
        size=rng.uniform(.73,2.76)
        u=x+(rng.random()*w-53*force*size+17*sin(i+1.9*t))%w
        v=y+(rng.random()*h+t*17.76*size+17*sin(i+1.6*t))%h
        a=alpha*rng.uniform(.36,1)
        fill(c,ell(u,v,size*1.42,size*.91),col,a)
        if size>2.62:blot(c,u,v,5*size,4*size,col,a*.37)
def snowprint(c,x,y,sz=1,opacity=.76,rot=0):
    with space(c,x,y,rot,sz):
        blot(c,0,0,43,13,0x495377,.54*opacity)
        fill(c,ell(0,0,32,8),0x6c7393,opacity*.31,1.5)
        brush(c,[(-32,1),(-18,14),(23,10),(31,-1)],4,0xfffafa,opacity)
def flutter(c,t,x,y,sz=1,col=0xd56b43):
    with space(c,x,y,17*sin(4*t),sz):
        for k in (-1,1):
            with space(c,0,0,5*sin(t*4),k*(.61+.38*cos(21*t)),1):
                w=closed((0,0),(12,-23,29,-17,12,-2),(21,9,6,11,0,0))
                fill(c,w,col,.94);edge(c,w,1.2)
                fill(c,ell(13,-8,3,2),0xffe0a1,.87)
        line(c,path((0,-5),(0,6)),0x392630,2.6)
