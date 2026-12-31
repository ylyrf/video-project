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
           wing=(116+12*smooth(0,27,yaw)-79*ramp(yaw,38,79,111,161)+5*b,65+5*sin(t*2.61)),
           wsize=(.965,.94),feet=((-64,159,0),(69,158,0)),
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
    targets=((-86+90*si(p.yaw),121-kick[0],-84-kick[0]*.34),(87+69*si(p.yaw),120-kick[1],-53-kick[1]*.34))
    p.feet=tuple(tuple(mix(k,d,a) for k,d in zip(f,g)) for f,g in zip(p.feet,targets))
    p.toe=(a*.94,a*.89);p.sit=a
    p.y+=23*p.size*a;p.lean-=a*(4+turnover);p.sy*=1-.057*a;p.pack-=10*a
    return p
def stride(p,q,n,start,end,lift=22,arm=1,stepside=1,heel=1,airtime=0):
    """Cross a painted path, in step units, with alternating heel contacts.

    Contact is a world point for each individual foot. A running stance ends
    BEFORE the other web lands. The same swing curve continues over the next
    beat instead of resetting that foot, or its identity, at the shot boundary.
    """
    q=clip(q,0,n)
    z=p.size
    dx,dy=sub(end,start)
    way=1 if dx*p.flip>=0 else -1
    step=abs(dx)/z/n
    p.step=(start,end,n,q)
    go=smooth(0,.66,q)*smooth(n,n-.69,q)
    dash=max(smooth(21,42,lift),smooth(2,31,airtime))
    p.motion=go
    p.floor=lerp(start,end,q/n)[1]
    i=min(n-1,int(q));r=q-i
    # For an odd total the forward foot starts, so the same feet always
    # finish on the same sides. Backward steps reverse the direction of push.
    lead=(n+(way<0))%2
    def which(k):return (k+lead)%2
    def mark(k):
        side=which(k)
        if k<2 or k>=n:
            ref=start if k<2 else end
            return ref[0]+p.flip*z*(-64 if not side else 69),ref[1]-z*side
        width=(1 if side else -1)*min(12,step*.10)
        x,y=lerp(start,end,(k-.53)/n)
        return x+p.flip*z*width,y-z*side

    # Absorption happens just after touchdown. Takeoff and apex are later
    # in a run than a walk. Keep the drive of the hips through the contact.
    kphase=r-.09
    squash_at=cos(tau*kphase)
    rolling=sin(pi*r)**1.64
    glide=sin(pi*clip((r-.22)/.78))**1.72
    crest=mix(rolling,glide,dash)
    compression=go*(.5+.5*squash_at)**2
    rise=(lift*.67+airtime*.53)*crest-(7+7*dash)*compression
    excursion=si((q+.13)*180)*(1 if lead else -1)
    p.x=mix(start[0],end[0],q/n)+z*p.flip*(1-dash)*9*excursion*go
    p.y=p.floor-z*(177+rise)
    p.sy*=1+.023*crest*go-(.038+.042*dash)*compression
    p.body_x*=1+.018*compression
    p.lean+=way*(3.4+6.5*dash)*go+2.5*excursion*go
    p.tilt+=go*(1.3-4.2*crest+1.86*excursion)-dash*1.7*go
    p.hat+=go*(1.75+1.36*dash)*sin(tau*q-.35)
    p.head_dy+=go*(3.4+2*dash)*cos(tau*q-1.17)
    p.head_dx+=go*2.6*sin(pi*q-.6)
    # First stance after a start and the last one before a stop are longer.
    hold=1.022-.496*dash
    def roll(k):
        j=which(k)
        fr=mark(k)
        dest=mark(k+2)
        release=max(0,k-1+hold)
        plant=k+1
        # The second endpoint is stationary while the partner is brought in.
        if k>=n or q<=release:
            return (*local(p,(fr[0],fr[1]-z*18)),0),0,True
        u=clip((q-release)/(plant-release))
        take=smooth(0,.19,u);land=smooth(1,.79,u)
        flight=take*land
        h=sin(pi*u)
        drive=smooth(.068,.938,u)
        base=lerp(fr,dest,drive)
        rear=sin(pi*clip(u/.49))**1.48
        fore=sin(pi*clip((u-.5)/.50))**1.37
        stride_space=clip(step/140,.41,1.24)
        off=(fore*(44+34*dash)-rear*(39+20*dash))*stride_space
        angle=heel*way*curve(u,[(0,0),(.13,21+14*dash),(.28,36+22*dash),
                                  (.43,18+8*dash),(.57,-8),(.77,-39-7*dash),(.88,-30),(1,0)])
        # Lift the toes on release, roll through the ankle and reach with the heel.
        height=39*h**1.26+5*rear+6*fore
        lateral=(base[0]-p.x)*p.flip/z+way*off*.41
        vertical=(base[1]-p.y)/z-18-height-17*abs(si(angle))
        # On a fast pass, the heel follows the hock through a folded recovery.
        # Keep it just under the line of feathers on the way through. Timing is
        # in steps relative to the partner's touch, so it crosses the beat.
        phase=q-k
        run=flight*dash
        if run>.00001:
            guide=curve(phase,[(-.52,-13),(-.37,-70),(-.21,-138),(-.035,-165),
                        (.135,-144),(.275,-103),(.41,-32),(.555,59),
                        (.699,150),(.81,183),(.914,153),(1,83)])
            high=curve(phase,[(-.52,178),(-.37,149),(-.22,115),(-.044,96),
                        (.15,103),(.31,120),(.45,127),(.596,117),
                        (.73,106),(.815,102),(.91,123),(1,151)])
            tilt=curve(phase,[(-.52,0),(-.36,32),(-.19,61),(.046,70),
                        (.25,45),(.4,19),(.52,-8),(.72,-43),(.84,-39),(.98,-1),(1,0)])
            lateral=mix(lateral,guide*way*clip(.82+.18*stride_space,.85,1.05),run)
            vertical=mix(vertical,high,run)
            angle=mix(angle,way*heel*tilt,run)
        # Heel and toes clear the surface on both an incline and a level track.
        vertical=min(vertical,(base[1]-p.y)/z-18-31*abs(si(angle)))
        if abs(lateral)<122:
            vertical=max(vertical,(min(126,p.sy*124)-.21*max(0,abs(lateral)-63))*flight)
        # A leg is not a telescoping rod. A far-away planted point is preserved,
        # while a free foot folds at the ankle instead of stretching the shank.
        length=hypot(lateral,vertical*.70)
        bound=192+8*dash
        if length>bound:
            lateral*=1-(1-bound/length)*flight
        reveal=clip(.13*h+.32*max(0,-si(angle)))
        return (lateral,vertical,angle),reveal,False

    states=[None,None]
    for k in (i,i+1):
        states[which(k)]=roll(k)
    p.feet=tuple(x[0] for x in states)
    p.toe=tuple(x[1] for x in states)
    p.plants=tuple(x[2] for x in states)
    p.shownear=not p.plants[0] and p.feet[0][1]>=105 and abs(p.feet[0][0])>132
    # Shoulder and hip carry opposite impulses. The flipper on the far
    # shoulder opens in a joyful arc; the near one passes below the cheek.
    counter=-cos(pi*(q-.01))*(1 if lead==0 else -1)*way
    amplitude=clip(arm*.99,0,1.14)
    close=clip(counter*amplitude,-1,1)
    reach=clip((counter+.14)*amplitude,-1,1)
    near=94+(46+4*dash)*close-6*dash
    # The backswing is foreshortened behind the torso. During the pass
    # through neutral the wing is edge-on and covers a shorter arc.
    far=46-(76+5*dash)*(.72*reach+.28*reach**3)
    # During a dash the child balances with outspread flippers. Weight
    # still alternates between shoulders but the recovery no longer looks
    # like two rigid paddles turning through the same full arc.
    near=mix(near,138+27*close+10*crest,dash*.88)
    far=mix(far,44-16*reach-15*crest,dash*.91)
    p.wing=(mix(p.wing[0],near,go),mix(p.wing[1],far,go))
    p.finbend=(8*go*sin(pi*q+.19),-6*go*sin(pi*q+.32))
    p.shoulderroll=7*go*counter
    p.wsize=tuple(mix(s,size,go) for s,size in zip(p.wsize,(.98-.105*(1-abs(close)),.94+.095*max(0,reach))))
    p.camangle+=(8+5*dash)*sin(pi*q-1.23)*go
    p.camlift+=go*(6*sin(tau*q+.51)-20*smooth(.05,-.8,close))
    p.pack+=go*(3+lift*.11)*sin(tau*q-.88)
    p.packangle+=go*4*sin(pi*q-1)
    p.scarfwind=mix(p.scarfwind,1,go);p.scarflift+=go*4*sin(pi*q-.61)
    return p

def sweep(t,a,b,acc=.31):
    """C2 travel with cosine acceleration and a short unhurried cruise.

    A single time parameter drives a movement. Feeding one eased ramp into
    another makes the middle frames sprint while the ends hardly change.
    """
    u=clip((t-a)/(b-a))
    if u<=0 or u>=1:return u
    v=min(u,1-u)
    x=(v-acc*sin(pi*v/acc)/pi)*.5 if v<acc else v-.5*acc
    x/=1-acc
    return x if u<.5 else 1-x

def raise_cam(p,q,hands=None):
    """Lock the shoulder and then solve both tips against the *same* lens.
    q is the actual lens height. The optional weights are hand contacts.
    """
    q=clip(q)
    if hands is None:hands=(smooth(0,.36,q),smooth(0,.32,q))
    p.shotlift=q
    p.shutter=max(q,*hands)
    if p.shutter:
        p.grip=.67*hands[0]
        p.shoulder_delta=tuple(add(d,(12*q,-11*q)) for d in p.shoulder_delta)
        p.botharms=True
        for k,f in enumerate(hands):
            reach(p,k,shutter_grip(p,k),f)
    return p

def photograph(p,t,touch,held,rise,aim,down,rest,loose,free):
    """Reach, take weight, frame, return, release. Stay on the strap
    throughout. The outer hand steadies the grip a little later, then
    lets go first. The palm underneath actually carries the weight.
    """
    lift=sweep(t,rise,aim,.32)*(1-sweep(t,down,rest,.34))
    near=sweep(t,touch,held)*(1-sweep(t,loose,free,.33))
    far=sweep(t,mix(touch,held,.14),held,.37)*(1-sweep(t,rest,mix(loose,free,.88),.37))
    return raise_cam(p,lift,(near,far))

def reach(p,k,target,a=1):
    a=clip(a)
    if a<=0:return p
    pts=list(p.anchor)
    # Guide the end along an arc. Going through the shoulder in a straight
    # chord collapses the wing into a dot on the way up to the brim.
    base=pts[k] if pts[k] is not None else natural(p,k)
    o=p.shoulder(k)
    ab=sub(base,o);at=sub(target,o)
    angle0=degrees(atan2(ab[1],ab[0]));angle1=degrees(atan2(at[1],at[0]))
    da=(angle1-angle0+180)%360-180
    span=mix(hypot(*ab),hypot(*at),a)
    new=add(o,turn((span,0),angle0+a*da))
    # Near opposite directions an angle modulo 360 has two equally short
    # arcs. Give each flipper its own outside path through the ambiguity.
    # It remains on that side as the bill or hat moves past the shoulder.
    other=smooth(98,149,abs(da))
    if other:
        out=1 if k else -1
        bow=turn((0,-out*span*.86*sin(pi*a)),angle0)
        new=lerp(new,add(lerp(base,target,a),bow),other)
    pts[k]=target if a>=1 else new
    p.anchor=tuple(pts)
    w=list(p.reachweight);w[k]=max(a,w[k]);p.reachweight=tuple(w)
    return p
def tip(p,k=0):
    return p.world(fingertip(p,k))
def bow(p,q):
    p.lean+=18*q;p.tilt+=22*q;p.sy*=1-.2*q;p.head_dy+=31*q
    p.blink=max(p.blink,q);p.open*=1-.7*q
    p.wing=tuple(mix(a,b,q) for a,b in zip(p.wing,(134,123)))
    return p
def under(c,p,y=None,a=.71,col=0x332427,w=1):
    if y is None:y=p.floor if p.floor is not None else ground(p)
    distance=clip((y-ground(p))/p.size,0,160)
    contact(c,p.x,y,(161+distance*.24)*p.size*w,(26+distance*.13)*p.size*w,col,a*(1-.54*distance/160))
    for f in p.feet:
        xx,yy=p.world(f[:2]);fac=1-smooth(24,116,(y-yy)/p.size)
        plane=yy+18*p.size if p.step is not None and abs(y-yy-18*p.size)<18*p.size else y
        contact(c,xx,plane-1*p.size,55*p.size,9*p.size,col,min(.92,1.13*a)*fac)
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
