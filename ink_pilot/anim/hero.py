"""Projected, articulated ink penguin. All face poses, feather shapes, flippers and cloth are drawn for each exposure."""
from paint import *
from dataclasses import dataclass,field
@dataclass
class Pose:
    t:float=0
    x:float=0
    y:float=0
    size:float=1
    yaw:float=43
    look:float=35
    tilt:float=0
    lean:float=0
    sy:float=1
    head_dx:float=0
    head_dy:float=0
    hat:float=0
    lift:float=0
    mood:float=.3 # brow, -1 for effort, 1 for surprise
    smile:float=.4
    open:float=.5
    blink:float=0
    eye_x:float=0
    eye_y:float=0
    blush:float=.8
    wing:tuple=(135,65)
    anchor:tuple=(None,None)
    wsize:tuple=(1,1)
    feet:tuple=((-81,160,0),(80,155,0))
    sit:float=0
    toe:tuple=(0,0)
    scarfwind:float=1
    scarflift:float=0
    tailside:int=1
    wave:float=0
    lag:float=0
    bob:float=0
    camangle:float=0
    camlift:float=0
    camoff:float=0
    pack:float=0
    packangle:float=0
    body_x:float=1
    contact:float=0
    shotlift:float=0
    shownear:bool=False
    nearleft:bool=True
    botharms:bool=False
    flip:int=1
    bag:bool=True
    camera_on:bool=True
    tail_len:float=1
    wink:float=0
    timer:float=0
    after_body:object=None
    sleeve:object=None
    camlocal:object=None
    @property
    def neck(self):
        return turn((0,-121*self.sy),self.lean)
    @property
    def head(self):
        h=turn((0,-126),self.lean*.43+self.tilt*.36)
        return add(self.neck,(h[0]+self.head_dx,h[1]+self.head_dy))
    def world(self,q):
        return self.x+self.flip*self.size*q[0], self.y+self.size*q[1]
    def upper(self,q):return add(self.head,turn(q,self.tilt))
    def beak(self):return self.world(self.upper(beakpos(self.look,self.open)))
    def shoulder(self,n):
        r=-1 if n==0 else 1
        return turn((self.body_x*(r*110*co(self.yaw)-16*si(self.yaw)),(-94-r*9*si(self.yaw))*self.sy),self.lean)
def draw_goggle(c,off):
    if abs(off)>=103:return
    u=si(off);v=co(off)
    x=u*155;y=-148+25*v
    with space(c,x,y,-u*18,max(.21,.25+.75*v)*(1-smooth(90,104,abs(off))*.96),1):
        lens=ell(0,-6,47,33)
        base=closed((-49,-9),(-47,17,-30,32,0,32),(30,34,51,19,48,-9),(46,-40,-42,-38,-49,-9))
        fill(c,base,wash('hide',.45),1);edge(c,base,4.6,0x41251d)
        fill(c,lens,0xdfb789);edge(c,lens,2.8)
        face=closed((-39,-8),(-37,-46,38,-44,39,-7),(42,26,-38,27,-39,-8))
        fill(c,face,shader((0,-37),(0,16),[0xff293344,0xff38475d,0xff526685]));edge(c,face,2.2,0x291f21)
        brush(c,[(-35,-11),(-23,-21),(-13,-24),(-1,-25)],6,0xffeed6,.94)
        brush(c,[(-38,-1),(-28,7),(-24,9),(-5,12)],2.8,0x98abc2,.72)
        fill(c,ell(-22,-16,4.5,3),0xfff5e6,.99)
        brush(c,[(20,27),(36,18),(39,18),(47,7)],4,0xffddab,.65)
def helmet(c,p):
    a=p.look
    with space(c,0,-p.lift,p.hat):
        crown=closed((-182,-66),(-180,-146,-119,-226,-5,-225),(98,-227,172,-156,183,-68),(139,-103, -119,-113,-182,-66))
        fill(c,crown,wash('ochre',.64))
        with mask(c,crown):
            fill(c,crown,shader((-170,-185),(155,-152),[0x53451614,0x00e3b281,0x3dffeed4],[0,.4,1]))
            blot(c,64,-195,130,71,0xffedcd,.48)
            brush(c,[(-150,-158),(-90,-225),(-3,-218),(43,-215)],5.8,0xfff5df,.80)
            brush(c,[(-177,-84),(-139,-222),(-54,-224),(7,-222)],4,0x865137,.42)
            brush(c,[(23,-224),(62,-197),(66,-166),(78,-117)],2.2,0xa06331,.32)
        edge(c,crown,4.4,0x65402f)
        capband=closed((-180,-86),(-88,-107,85,-106,181,-83),(174,-106),(68,-140,-98,-134,-172,-112))
        fill(c,capband,wash('hide',.42),.97)
        edge(c,capband,3.2,0x593524)
        for j in range(7):
            u=-166+j*17
            brush(c,[(u,-123),(u+3,-126),(u+5,-128),(u+8,-142-j*2)],.9,0x71331a,.29)
        brush(c,[(-131,-117),(-80,-127),(-8,-128),(76,-123)],2.8,0xf0c58f,.64)
        brim=closed((-201,-42),(-205,-76,-158,-96,-79,-103),(22,-113,154,-105,190,-70),(204,-61,204,-35,195,-32),(171,-94,-163,-109,-201,-42))
        fill(c,brim,wash('ochre',.7))
        edge(c,brim,3.4,0x563322)
        brush(c,[(-200,-43),(-171,-111),(138,-111),(187,-62)],5,0xfff2d2,.93)
        brush(c,[(-183,-47),(-136,-107),(119,-90),(170,-56)],3.2,0x5f3823,.85)
        x=158*si(a)
        if abs(a)<65:
            bridge=path((x-29,-119),(x,-132,x+26,-119))
            line(c,bridge,0x482722,13,.85,.9);line(c,bridge,0xad724c,6,.8,.5)
        for offset in sorted([a-20,a+20],key=abs,reverse=True):
            draw_goggle(c,offset)
def side_x(y,theta,w=181,h=150,curvepower=.44):
    return w*max(0,1-(abs(y)/h)**2.18)**curvepower*si(clip(theta,-90,90))
def egg(w,h,warp=0):
    return poly([(w*copysign(abs(cos(t))**.886,cos(t))*(1+warp*sin(t)),h*copysign(abs(sin(t))**.89,sin(t))) for t in (pi*i/96 for i in range(192))])
def draw_eye(c,x,y,a,p,which):
    # The iris rotates along a rounded cheek, with a falling upper lid and moving glint.
    visibility=1-smooth(77,88,abs(a))
    if visibility<=0:return
    width=(.78+.22*co(a))*visibility
    closedness=clip(max(p.blink,p.wink if which==-1 else 0))
    ox=p.eye_x*4.5;oy=p.eye_y*4
    with space(c,x+ox,y+oy,-1.8*si(a),width,1):
        inside=(1-closedness)**.76
        if inside>.05:
            e=ell(0,0,14.6*(.8+.2*inside),17.7*inside*(1+.07*p.mood))
            fill(c,e,shader((0,-14),(0,18),[0xff201c1c,0xff282121,0xff4b3a32]),.99,.5)
            edge(c,e,1.5,0x231e20)
            fill(c,ell(-4,-6*inside,4.4,4.7*inside),0xfff6e8,inside)
            fill(c,ell(5.6,8.5*inside,1.9,1.5*inside),0xfad5ad,inside*.65)
        if closedness>.11:
            amt=9*p.smile+1
            brush(c,[(-21,3+amt*.48),(-11,-amt),(9,-amt-2),(21,3+amt*.48)],7.5,0x282122,closedness,.48)
        if abs(p.mood)>.26:
            v=-45-6*p.mood
            with space(c,0,v,-which*max(0,-p.mood)*22):
                brush(c,[(-22,3),(-9,0-12*p.mood),(6,-4-8*p.mood),(21,0)],5.6,0x322326,smooth(.26,.8,abs(p.mood)))
def beakpos(a,op):
    s=abs(si(a))
    f=-1 if a<0 else 1
    reach=1-smooth(95,117,abs(a))
    return (f*(171*s+9*s**5+30*(s**3)*reach),13+op*1.5)
def bill(c,a,p):
    ca=abs(a);s=abs(si(a));face=co(a)
    if ca>=117:return
    fac=1-smooth(94,117,ca)
    gap=clip(p.open)*fac
    x0=171*s+9*s**5
    with space(c,copysign(x0,a),12,0,(-1 if a<0 else 1)*fac,1):
        spread=27-3*s
        left=-spread+10*s;right=32+2*s
        tip=(19*s,9+36*gap)
        lower=closed((left,-2),(left-2,10,tip[0]-9,tip[1],*tip),(tip[0]+10,tip[1]+1,right-3,9,right,-3),(0,-14))
        fill(c,lower,shader((0,0),(0,46),[0xffee761f,0xfff79939]));edge(c,lower,2.4,0xae4817)
        if gap>.13:
            throat=closed((left+2,0),(1,-9,right-8,0),(right-8,5,tip[0]+5,tip[1]-6,tip[0],tip[1]-6),(tip[0]-7,tip[1]-6,left+2,8,left+2,0))
            fill(c,throat,0x882b1b)
            with mask(c,throat):
                fill(c,ell(tip[0]-7,tip[1]-10,21,12),0xe97453)
        cap=closed((left,1),(left-3,-11,-6,-19,3,-18),(16,-18,right+3,-8,right,1),(21,-2,12,2,8,3),(1,5,left+6,6,left,1))
        fill(c,cap,shader((1,-21),(2,3),[0xffffb450,0xfff48722]));edge(c,cap,2.2,0xaf4a13)
        brush(c,[(left+5,-1),(-25,-9),(-14,-19),(-2,-18)],2.7,0xffdea1,.85)
def face(c,p):
    a=p.look
    with space(c,*p.head,p.tilt):
        with space(c,0,-p.lift,p.hat):
            underside=ell(0,-49,201,52)
            fill(c,underside,wash('ochre',.56))
            fill(c,underside,0x874324,.48);edge(c,underside,3.6)
        h=egg(181,150,.038)
        fill(c,h,wash('ink',.69))
        with mask(c,h):
            fill(c,h,shader((0,-100),(0,135),[0x69202028,0x00251917,0x59897666]))
            blot(c,-138,52,104,90,0xd9b7a2,.17)
            # Two rounded lobes project around the forehead toward the beak.
            right=[(0,-29),(7,-52),(16,-78),(25,-89),(35,-88),(43,-80),(52,-58),(58,-29),(61,0),(65,39),(81,85),(94,117),(105,138),(110,150)]
            points=[(side_x(y,a+u*sgn,187+max(0,y-45)*.52),y) for sgn,seq in [(-1,right[::-1]),(1,right[1:])] for u,y in seq]
            points+=[(points[-1][0],175),(points[0][0],175)]
            q=sk.Path();q.moveTo(*points[0])
            for x,y in zip(points[1:],points[2:]):q.quadTo(*x,*lerp(x,y,.5))
            q.lineTo(*points[-1]);q.close()
            if abs(a)<172:
                line(c,q,0xf9dcbd,10,.24,2.7)
                fill(c,q,wash('paper',.59),1,.95)
                fill(c,q,0xfffcf6,.40)
                fill(c,q,shader((0,-88),(0,142),[0x26352936,0x00ffebcf,0x2dc17953],[0,.36,1]))
            for side in (-1,1):
                b=a+side*38
                if abs(b)<91:
                    x=side_x(37,b)
                    blot(c,x,34,38*max(.42,co(b)),24,0xf78c67,p.blush*.64)
                    for j in range(3):
                        u=x-9+8*j
                        brush(c,[(u,29),(u-3,32),(u-5,44),(u-6,45)],2.1,0xd5614a,.36*p.blush)
                b=a+side*23
                draw_eye(c,side_x(-5,b,172),-7+1.7*side*si(a),b,p,side)
            brush(c,[(-147,55),(-134,96),(-123,101),(-90,122)],2.5,0xe3c4a7,.55)
        edge(c,h,2.85,0x302321,.91)
        bill(c,a,p);helmet(c,p)

def body(c,p):
    # round torso in its own coordinate system; one material from chest to belly.
    with space(c,0,0,p.lean,p.body_x,p.sy):
        y=p.yaw
        b=egg(166,161,.12)
        fill(c,b,wash('ink',.82))
        with mask(c,b):
            blot(c,-108,99,147,118,0xc7af9a,.44)
            fill(c,b,shader((-75,-135),(-53,154),[0x67322b36,0x00000000,0x587c6d62]))
            z=[]
            for s,j in [(-1,-1),(1,1)]:
                for i in range(33):
                    yy=160*(2*i/32-1)*j
                    a=clip(y+s*(71+.127*yy),-90,90)
                    h=170*(1+.13*yy/160)*sqrt(max(.002,1-(abs(yy)/166)**2.32))
                    z.append((h*si(a),yy))
            q=poly(z)
            if y<162:
                fill(c,q,wash('paper',.61,11))
                fill(c,q,0xfffcf6,.39)
                line(c,q,0xfef2d7,7,.22,2.2)
                fill(c,q,shader((0,-130),(0,160),[0x74663826,0x09d49d75,0x00ffffff,0x51663b26],[0,.3,.7,1]))
            brush(c,[(-143,-22),(-155,59),(-113,132),(-70,138)],2,0xffdfb9,.48)
            blot(c,137,115,122,71,0xaa6c43,.16)
        edge(c,b,3.2,0x392721)
def foot(c,pt,angle,show=0,s=.95):
    # rounded tiny webbed foot, underside revealed as feet lift toward lens.
    with space(c,*pt,angle,s,s):
        a=clip(show)
        h=19+20*a
        p=closed((-44,5),(-47,-h*.9,-24,-h-4,1,-h),
            (12,-h,30,-h+3,31,-h*.59),
            (42,-h*.49,49,-h*.24,43,0),
            (51,h*.31,44,h*.59,32,h*.61),
            (32,h*.93,13,h*.96,3,h*.94),
            (-26,h*.93,-43,17+10*a,-44,5))
        fill(c,p,wash('ochre',.44))
        fill(c,p,shader((-25,-h),(7,h),[0xebe7731d,0xa4ff9320,0xb6e77819]))
        edge(c,p,2.8,0xac4a14)
        brush(c,[(31,-h*.59),(29,-h*.6),(22,-h*.55),(13,-h*.32)],1.8,0xa14612,.7)
        brush(c,[(43,0),(33,-1),(27,1),(17,4)],2.6,0xb34d19,.76)
        brush(c,[(-31,-h*.69),(-21,-h*1.03),(4,-h*.91),(21,-h*.81)],2.1,0xffe8b7,.9)
def bridgeleg(c,p,k):
    f=p.feet[k]
    # the heel extends out of the belly only on extreme poses
    hs=turn((((-1 if k==0 else 1)*76*co(p.yaw))-11*si(p.yaw),109*p.sy),p.lean)
    toe=add(f[:2],turn((-16,0),f[2]))
    dl=sub(toe,hs);ll=hypot(*dl)
    if ll>55:
        with space(c,*hs,degrees(atan2(dl[1],dl[0]))):
            leg=closed((0,-39),(ll*.34,-31,ll*.62,-17,ll-1,-13),(ll+4,3,ll-3,9),(ll*.58,23,ll*.51,27,0,39))
            fill(c,leg,wash('ink',.53));edge(c,leg,2.2,0x3e332c)
def arm(c,p,n):
    root=p.shoulder(n)
    angle=p.wing[n];span=p.wsize[n]*207
    if p.anchor[n] is not None:
        delta=sub(p.anchor[n],root)
        angle=degrees(atan2(delta[1],delta[0]))
        span=max(36,hypot(*delta))
    h=p.wsize[n]**.26
    if span<125:h*=.82
    with space(c,*root,angle,span/211,h*(1 if n==0 else -1)):
        w=closed((-22,-21),(9,-61,91,-61,162,-35),(186,-25,213,-6,210,0),
            (201,23,166,32,132,37),(66,52,16,48,-14,37),(-29,28,-37,0,-22,-21))
        fill(c,w,wash('ink',.55))
        fill(c,w,shader((0,-65),(23,64),[0x00342d2c,0x86483a35,0x869e9185]),.75)
        if n:fill(c,w,0x302829,.25)
        edge(c,w,2.8,0x2d2522)
        brush(c,[(23,35),(72,52),(175,32),(202,9)],3.4,0xffedcf,.51)
        brush(c,[(162,23),(181,18),(194,10),(210,-1)],1.7,0xfff0d1,.66)
        brush(c,[(77,-48),(107,-50),(149,-45),(175,-31)],2.5,0x47302a,.72)
def backpack(c,p):
    if not p.bag:return
    side=smooth(63,140,p.yaw)
    pos=turn((-(174+30*p.contact)*si(p.yaw)-13*co(p.yaw),-6+p.pack),p.lean)
    with space(c,*pos,p.lean+8*si(p.yaw)+p.packangle):
        if side>.65:blot(c,6,12,87,101,0x301b12,.33)
        stamp(c,parts('pack' if p.yaw<118 else 'back'),0,0,162+17*side,188,1)
def camera(c,p):
    if not p.camera_on:return
    yaw=p.yaw
    if yaw>145:return
    anchor=turn((89*si(yaw)+8,-104*p.sy),p.lean)
    cam=add(anchor,turn((48*si(yaw)+p.camoff,112-p.camlift),.65*p.lean+p.camangle))
    if p.shotlift:cam=lerp(cam,p.upper((195,-3)),p.shotlift)
    if p.camlocal is not None:cam=p.camlocal
    fac=1-smooth(112,145,yaw)
    angle=p.lean*.17+p.camangle*.84+5*si(yaw)
    if 9<=p.t<17:
        # the loose camera slides around the ribcage; project its base above the ledge
        ct=ramp(p.t,12.7,13.39,16.38,16.76)
        cx,cy=p.world(cam)
        cy=mix(cy,481+3*sin(12*p.t),ct*smooth(456,493,cy))
        cx-=39*ct
        if cy>484:cx-=max(0,cx-657)*smooth(484,564,cy)
        cam=((cx-p.x)/p.size,(cy-p.y)/p.size)
        angle=mix(angle,-10+5*sin(11*p.t),ct)
    front=smooth(61,14,yaw)
    with space(c,*cam,angle):
        blot(c,-3,8,63,58,0x3c261a,fac*.39)
    for d in [-1,1]:
        start=turn((d*83*co(yaw)+28*si(yaw),-132*p.sy),p.lean)
        end=add(cam,turn((d*36,-9),angle))
        q=path(start,(*lerp(start,end,.58),*end))
        line(c,q,0x42291f,10,fac*.97,.78)
        line(c,q,0x97562d,5.8,.85*fac,.51)
    with space(c,*cam,angle):
        stamp(c,parts('cam' if p.yaw>24 else 'front'),0,0,98,84,fac)
def sash(c,p):
    with space(c,*p.neck,p.lean*.72,1.04,1.0):
        shape=closed((-141,-21),(-130,-36,-83,-14,-36,-22),(-4,-21,83,-26,112,-35),(148,-44,147,-15,139,-8),(155,2,155,24,128,26),
                     (68,34,37,33,-8,32),(-57,30,-124,44,-138,25),(-158,5,-132,9,-141,-2),(-148,-12,-148,-10,-141,-21))
        fill(c,shape,wash('red',.69));edge(c,shape,2.5,0x932620)
        fill(c,shape,shader((-92,28),(-46,-37),[0x1afa2c10,0x21ff6651,0x81771b14]))
        brush(c,[(-130,-5),(-84,-15),(-51,-2),(-22,-7)],5.3,0x96241a,.8)
        brush(c,[(-131,24),(-81,-2),(97,27),(133,-12)],4.5,0xff9074,.72)
        brush(c,[(56,26),(97,21),(127,27),(142,7)],3,0xffdaba,.86)
        brush(c,[(-133,29),(-94,23),(-87,32),(-46,23)],2.3,0x8f1e16,.75)
def streamer(c,p):
    # Traveling bend along the two loose fabric tails. Length preserved by integrating tangent angles.
    t=p.t
    dd=p.tailside
    a=add(p.neck,turn((-dd*101,-5-30*p.contact),p.lean*.58))
    for idx in [1,0]:
        if idx==0 and p.tail_len<=.02:continue
        x,y=a
        points=[];width=[];upper=[];lower=[]
        n=42;phase=6.0*t+.67*idx+.12*sin(3.6*t)
        for j in range(n+1):
            u=j/n
            speed=clip(p.scarfwind)
            angle=(12-19*idx)*(.46+1.2*u)+p.scarflift*(1-.37*u)
            angle+=sin(phase-u*6.5+.3)*(12+15*u)*(.63+.67*speed)
            angle+=8*sin(t*3.6+1.2-u*4.6)+p.wave*cos(4.5*u-1.1)
            angle-=54*(1-speed)*u**1.6
            length=(317+42*p.contact-42*idx)/n*(p.tail_len if idx==0 else 1)
            dx=-dd*co(angle);dy=-si(angle)
            ww=(42-6*idx)*(1-.23*u)*(.75+.33*sin(pi*u))*(1-.965*smooth(.74,1,u))
            points.append((x,y));width.append(ww)
            upper.append((x+dy*ww*.38,y-dd*dx*ww*.38))
            lower.append((x-dy*ww*.37,y+dd*dx*ww*.37))
            x+=length*dx;y+=length*dy
        stroke(c,points,width,wash('red',.77),.99,.9)
        if idx:stroke(c,points,width,0x9b211c,.34)
        stroke(c,lower,[x*.18 for x in width],0xff8e70,.57,.6)
        stroke(c,upper,[x*.12 for x in width],0x9f1912,.56,.52)
        line(c,poly(lower[17:38],False),0xffceaa,1.8,.56,.6)
        for j in (26,32,38):
            line(c,poly([(x,(y+width[k]*.26)) for k,(x,y) in enumerate(points) if k>j],False),0xf6b99a,1.6,.68,.58)
def draw(c,p):
    with space(c,p.x,p.y,0,p.size*p.flip,p.size):
        farback=p.yaw>97
        tailfront=(p.yaw>=133 and abs(p.lean)<36)
        if not tailfront:streamer(c,p)
        if not farback:backpack(c,p)
        for i in [1,0]:
            bridgeleg(c,p,i)
            if p.sit<.55 and not (p.shownear and i==0):foot(c,p.feet[i][:2],p.feet[i][2],p.toe[i])
        if not p.botharms and p.yaw>29:arm(c,p,1)
        body(c,p)
        if p.sit>=.55:
            for i in [1,0]:foot(c,p.feet[i][:2],p.feet[i][2],p.toe[i])
        elif p.shownear:foot(c,p.feet[0][:2],p.feet[0][2],p.toe[0])
        if p.shotlift==0:camera(c,p)
        if farback:backpack(c,p)
        face(c,p)
        sash(c,p)
        if p.shotlift>0:camera(c,p)
        if tailfront:streamer(c,p)
        if p.after_body:p.after_body(c,p)
        if p.botharms or p.yaw<=29:arm(c,p,1)
        arm(c,p,0)
        if p.sleeve:p.sleeve(c,p)
