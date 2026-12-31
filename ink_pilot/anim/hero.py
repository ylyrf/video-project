"""Projected, articulated ink penguin. All face poses, feather shapes, flippers and cloth are drawn for each exposure."""
from portrait import *
from feathers import *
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
    shutter:float=0
    shoulder_delta:tuple=((0.,0.),(0.,0.))
    shownear:bool=False
    nearleft:bool=True
    botharms:bool=False
    far_under:bool=False
    flip:int=1
    bag:bool=True
    camera_on:bool=True
    tail_len:float=1
    wink:float=0
    timer:float=0
    motion:float=0
    air:float=0
    reachweight:tuple=(0.,0.)
    shoulderroll:float=0
    finbend:tuple=(0.,0.)
    grip:float=0
    bearing:tuple=(0.,0.)
    floor:object=None
    step:object=None
    plants:tuple=(True,True)
    after_body:object=None
    sleeve:object=None
    camlocal:object=None
    @property
    def neck(self):
        return lerp(turn((0,-146*self.sy),self.lean),(227,-42+.14*self.head_dy),self.contact)
    @property
    def head(self):
        h=turn((0,-134),self.lean*.44+self.pitch*.36)
        up=add(self.neck,(h[0]+self.head_dx,h[1]+self.head_dy))
        return lerp(up,(276+.26*(self.head_dx-59),-151+.52*self.head_dy),self.contact)
    @property
    def pitch(self):return self.tilt+faceline(self.look)
    def world(self,q):
        return self.x+self.flip*self.size*q[0], self.y+self.size*q[1]
    def upper(self,q):return add(self.head,turn(q,self.pitch))
    def beak(self):return self.world(self.upper(beakpos(self.look,self.open)))
    def shoulder(self,n):
        r=-1 if n==0 else 1
        advance=74 if n else (-7+65*max(self.contact,self.bearing[0],.39*self.grip))
        x=r*119*co(self.yaw)+advance*si(self.yaw)+r*self.shoulderroll
        sh=turn((self.body_x*x,(-111-r*3*si(self.yaw))*self.sy),self.lean)
        crawl=(229,-10) if n else (53,-22)
        return add(lerp(sh,crawl,self.contact),self.shoulder_delta[n])

def mass(p):
    # A pear-shaped flank. The side over the swinging foot lifts slightly while
    # the planted side takes the weight. This leaves room to see the little heel.
    a,b=p.feet
    lean=smooth(28,3,abs(p.lean))*(1-p.sit)
    roll=clip((b[1]-a[1])/88,-1,1)*lean
    up=abs(roll)
    l=-17*max(0,roll);r=31*min(0,roll)
    h=4*(1-p.sit)*(1-p.contact)*(1-.45*up)
    return closed((-110,-146),(-125,-107,-149,-54,-157,7),
                 (-176,86+l,-133,140+l-h,-64,140+l-h),
                 (-15,145-h,67,147+r-h,109,118+r-h),
                 (170,86+r,180,27,163,-26),
                 (156,-82,120,-134,101,-155),
                 (54,-166,-87,-174,-110,-146))
def body(c,p):
    with space(c,0,0,p.lean,p.body_x,p.sy):
        b=mass(p)
        backwash(c,b)
        y=p.yaw
        with mask(c,b):
            # The white bib falls from the scarf in a single soft curve.
            def pos(yy,sgn):
                a=sgn*(50+.046*yy)+y*.84
                h=177*sqrt(max(.16,1-(abs(yy-4)/170)**2.5))
                return h*si(clip(a,-90,90))
            left=[(pos(i,-1),i) for i in (-152,-98,-44,0,60,104,144)]
            right=[(pos(i,1),i) for i in (144,87,16,-48,-100,-153)]
            if y<161:
                q=closed(left[0],(*left[1],*left[2],*left[3]),
                         (*left[4],left[5][0]-6,112,*left[6]),
                         (left[-1][0]+7,175,right[0][0]+4,175,*right[0]),
                         (right[1][0]+16,97,right[2][0]+8,21,*right[3]),
                         (*right[4],*right[5]))
                if y>42:
                    line(c,q,0xefd8c5,37,.16*smooth(48,85,y),6.2)
                    blot(c,side_x(26,y-59),43,112,90,0xd7c0a9,.47*smooth(45,81,y),21)
                line(c,q,0xfae7d4,6,.39,1.74)
                china(c,q)
                fill(c,q,shader((0,-127),(0,142),[0x59522c1b,0x03e3a568,0x03ffebd3,0x56a68e86],[0,.21,.70,1]))
                with mask(c,q):
                    # The lower belly is painted on the curve of the body.
                    # The cool reflected wash sits inside the tufted boundary.
                    blot(c,-34,113,99,63,0xe6b65d,.20)
                    blot(c,67,118,69,43,0xd8a04d,.13)
                    line(c,b,0x806155,46,.12,7.34)
                    line(c,b,0x8f7c8d,29,.17,6.34)
                    line(c,b,0xb6afac,21,.2,2.42)
            blot(c,103,122,80,27,0x976c52,.10)
        contour(c,b,0x503828,3.4,.72)
        line(c,b,0x372622,2.6,.84,.91)
        rim(c,[(159,-46),(175,-2),(169,44),(141,71)],4.9,0x4d392b,.64)
        brush(c,[(151,-57),(167,-29),(177,9),(160,44)],3.6,0xfff5e0,.87)
        # Uneven dry ink caught in the underbelly, following the contour.
        with mask(c,b):
            line(c,b,0x442b1e,12,.17,2.12)

def pack_centre(p):
    # At the side, follow the curve of the upper back. In a prone pose
    # the straps wrap around the ribs and the pack tips towards the neck.
    ang=p.yaw
    x=-(167-6*max(p.bearing))*si(ang)-48*si(2*ang)*smooth(4,38,ang)*smooth(104,66,ang)
    return lerp(turn((x,-38+p.pack-13*p.contact),p.lean),(-53,-149+p.pack*.34),p.contact)

def pack_side(c,p,front=False):
    pos=pack_centre(p)
    side=1-.31*smooth(92,114,p.yaw)
    with space(c,*pos,p.lean+5*si(p.yaw)+p.packangle,(1+.062*p.contact)*side,1+.122*p.contact):
        # Spiral roll, front pocket and folded ochre canvas from sheet 4.
        q=closed((458,519),(460,491,467,470,482,459),
                 (460,434,481,399,531,396),(546,395,559,395,566,402),
                 (555,419,544,448,542,479),(531,505,530,536,533,559),
                 (527,577,474,572,461,545),(458,537,457,524,458,519))
        if not front:
            blot(c,0,48,72,79,0x301b12,.23)
            cel(c,'photo',q,511,477,-3,1.25,1.28)
        else:
            q=closed((474,453),(468,437,478,417,493,409),
                   (508,399,533,397,548,396),(556,396,561,396,564,402),
                   (553,414,547,438,540,451),(539,465,484,487,474,453))
            cel(c,'photo',q,511,477,-3,1.25,1.28,front)

def backpack(c,p):
    if not p.bag:return
    y=p.yaw
    if y>87:
        fold=smooth(87,116,y)
        if fold<.002:return
        pos=turn((mix(-163,-153,fold)*si(y),-29+p.pack),p.lean)
        depth=smooth(99,169,y)
        with space(c,*pos,p.lean+p.packangle,1.19*(.44+.04*fold+.52*depth),.91+.09*fold+.21*depth):
            # The rear flap rolls into view from the outer seam. Preserve
            # its weave and buckles rather than squeezing it into a line.
            if fold<1:
                sx=mix(-167,178,fold)
                c.clipPath(closed((-190,-190),(sx,-190),(sx+21,-19,sx-23,74,sx,179),(-190,179)),True)
            blot(c,3,39,124,84,0x231610,.44)
            q=closed((969,412),(969,390,976,375,987,380),
                      (992,345,1018,358,1041,358),(1052,353,1067,357,1085,357),
                      (1113,354,1144,360,1161,355),
                      (1188,353,1186,362,1190,380),
                      (1204,379,1204,398,1202,418),(1196,452,1186,455,1181,482),
                      (1191,503,1192,550,1161,568),(1132,589,1042,589,1004,571),
                      (985,563,975,538,976,511),(976,486,998,482,992,473),
                      (987,445,972,422,969,412))
            cel(c,'views',q,1085,471)


def roll_top(c,p):
    if not p.bag or p.yaw>=116:return
    y=p.yaw
    f=smooth(26,37,y)*smooth(91,66,y)*(1-smooth(33,59,abs(p.lean)))
    # The roll passes behind the shoulder when the child leans onto the ledge.
    f*=1-smooth(.06,.88,p.contact)
    if f>.005:pack_side(c,p,f)
    # The shoulder mantle is part of the dark flank. The strap is a
    # continuous harness that travels up over it and back to the canvas bag.
    with space(c,0,0,p.lean,p.body_x,p.sy):
        side=smooth(6,54,y)
        visible=smooth(116,83,y)
        x,h=turn(p.shoulder(0),-p.lean)
        x/=p.body_x;h/=p.sy
        # Dark feathers inside the loop hide the transition from rib to wing.
        dark=closed((x-63,h+4),(x-43,h-36,x+18,h-55,x+46,h-20),
              (x+77,h+15,x+34,h+114,-152,25),
              (-151,-11,-145,-68,x-63,h+4))
        with mask(c,mass(p)):
            backwash(c,dark,side*visible)
        for i in (-1,1):
            u=visible if i<0 else 1-smooth(5,32,y)
            if u<.002:continue
            with space(c,0,0,0,-i,1):
                z=side if i==-1 else 0
                A=[(-111,-154),(-103,-147),(-112,-126),(-119,-97),
                   (-129,-61),(-140,-41),(-155,-21)]
                B=[(-177,h+83),(x-71,h-50),(x+25,h-64),(x+51,h-14),
                   (x+92,h+56),(x+23,h+110),(-173,29)]
                v=[lerp(a,b,z) for a,b in zip(A,B)]
                if p.contact>0 and i==-1:
                    goals=[(1,-177),(97,-131),(154,-69),(105,1),(58,64),(-79,17),(-140,-138)]
                    def inverse(z):
                        x1,y1=turn(z,-p.lean)
                        return x1/p.body_x,y1/p.sy
                    v=[lerp(k,inverse(g),p.contact) for k,g in zip(v,goals)]
                band=path(v[0],(*v[1],*v[2],*v[3]),(*v[4],*v[5],*v[6]))
                with mask(c,mass(p)):
                    line(c,band,0x271e1b,23+6*z,.93*u,.56)
                    line(c,band,tint('rust'),17+5*z,.99*u,.48)
                    line(c,band,0xdfac66,16+4*z,.53*u,.47)
                    line(c,band,0xf6d59f,7,.36*u,.87)
                    if .26<z<.99:
                        k=ramp(z,.26,.48,.93,.99)
                        pos=arcpts(*v[3:],10)[6]
                        with space(c,*pos,41):
                            buckle=poly([(-13,-7),(12,-7),(12,7),(-13,7)])
                            line(c,buckle,0x52301d,5,.88*k,.4)
                            line(c,buckle,0xd1a670,2,.92*k,.43)

def camera_pose(p):
    yaw=p.yaw
    u=si(yaw)
    anchor=turn((82*u,-118*p.sy),p.lean)
    oblique=smooth(40,86,yaw)
    cam=add(anchor,turn(((87-18*oblique)*u+p.camoff,105+6*oblique-p.camlift),.54*p.lean+p.camangle))
    # At profile the hanging body clears the outside contour before
    # turning behind it. Keep its width and the two strap ends in sync.
    orbit=34*ramp(yaw,79,95,99,125)*(1-p.contact)
    cam=add(cam,turn((orbit,0),p.lean))
    if p.shotlift>0:
        az=longi(p.look)
        # Viewfinder stays below the eyebrow. Index the lens centre from
        # the eye line with clearance for the cheek and lower mandible.
        target=p.upper((si(az)*192+65,71+31*abs(si(az))))
        # Lead with the camera, then settle in against the cheek.
        cam=add(lerp(cam,target,p.shotlift),(14*sin(pi*p.shotlift),0))
    if p.camlocal is not None:cam=p.camlocal
    angle=mix(p.lean*.27+.72*p.camangle-13*si(yaw),-9+.13*p.camangle,p.contact)
    return cam,mix(angle,-9+1.4*si(p.t*167),p.shotlift)

def camwidth(p):
    return (1-(.32*smooth(47,90,p.yaw)+.21*ramp(p.yaw,77,95,108,144))*(1-p.contact))*(1+.34*p.shotlift)
def shutter_grip(p,n):
    cam,ang=camera_pose(p)
    return add(cam,turn((((54 if p.shutter else 50) if n else -39)*camwidth(p),
                  mix((24 if p.shutter else 15) if n else 22,-5 if n else 20,p.shotlift)),ang))
def camera(c,p,part='all'):
    if not p.camera_on:return
    yaw=p.yaw
    cam,angle=camera_pose(p)
    foreshorten=camwidth(p)
    for d in (() if part=='body' else (-1,1)):
        edge=39*ramp(yaw,77,91,96,117)*(1-p.contact)
        x=d*93*co(yaw)+61*si(yaw)+edge
        x=mix(x,min(87,x),smooth(78,97,yaw))
        start=turn((x,-132*p.sy),p.lean)
        start=lerp(start,add(p.neck,(d*84,-1)),p.contact)
        end=add(cam,turn((d*54*foreshorten,-26),angle))
        mid=add(lerp(start,end,.5),(11*d*p.shotlift,97*p.shotlift))
        if d>0 and p.shotlift>.1:
            mid=lerp(mid,add(lerp(start,end,.45),(3,26)),smooth(.1,.63,p.shotlift))
        q=path(start,(*mid,*end))
        opacity=1-smooth(.44,.92,p.shotlift) if d>0 else 1
        line(c,q,0x46291d,10,.99*opacity,.56);line(c,q,0x9d6943,5.9,.98*opacity,.38)
        fill(c,ell(*end,5.8,4.3),0xc99861,.96)
    if part!='strap':camera_body(c,*cam,angle,foreshorten,1+.34*p.shotlift)
def camera_body(c,x,y,angle=0,sx=1,sy=1):
    with space(c,x,y,angle,sx,sy):
        blot(c,-4,12,63,46,0x594235,.21)
        q=closed((211,470),(211,466,213,464,220,463),(221,456,235,458,234,463),
                 (239,463),(244,454),(270,454),(277,462),
                 (283,462),(282,458,298,456,297,463),
                 (305,462,307,467,307,476),(306,517),
                 (305,524,304,526,297,526),(220,525),
                 (213,525,211,522,211,515))
        cel(c,'views',q,259,490,0,1.18,1.16)

def sash(c,p):
    u=si(p.yaw)
    flip=1 if p.tailside>=0 else -1
    with space(c,*p.neck,mix(p.lean*.6-1.9*u,18,p.contact),flip*(1-.018*u),1):
        # The upper edge dips below the cheek, leaving the mouth free.
        q=closed((145,378),(144,365,149,351,157,347),
              (195,373,221,373,259,376),(302,376,327,368,364,346),
              (371,347,372,357,368,366),(379,376,365,386,344,397),
              (291,421,280,425,254,422),(208,417,168,397,145,378))
        cel(c,'views',q,259,388,-1.3,1.211,1.066)

def streamer(c,p):
    # Traveling bend along the two loose fabric tails. Length preserved by integrating tangent angles.
    t=p.t
    dd=p.tailside
    a=add(p.neck,turn((-dd*114,-8-24*p.contact),p.lean*.58))
    for idx in [1,0]:
        if idx==0 and p.tail_len<=.02:continue
        x,y=a
        points=[];width=[];upper=[];lower=[]
        n=42;phase=6.0*t+.67*idx+.12*sin(3.6*t)
        for j in range(n+1):
            u=j/n
            speed=clip(p.scarfwind)
            angle=(10-28*idx)*(.58+1.13*u)+18*cos(3.12*u+.22*idx)+p.scarflift*(1-.37*u)
            angle+=sin(phase-u*6.5+.3)*(9+12*u)*(.67+.63*speed)
            angle+=8*sin(t*3.6+1.2-u*4.6)+p.wave*cos(4.5*u-1.1)
            angle-=(31*(1-speed)*u**1.6+11*smooth(.52,1,u))
            angle+=(29+11*idx)*smooth(.73,1,u)
            length=(142+12*p.contact+51*p.motion-7*idx)/n*(p.tail_len if idx==0 else 1)
            dx=-dd*co(angle);dy=-si(angle)
            ww=(46-9*idx)*(1-.23*u)*(.84+.16*sin(pi*u))*(1-.13*smooth(.8,1,u))
            points.append((x,y));width.append(ww)
            upper.append((x+dy*ww*.38,y-dd*dx*ww*.38))
            lower.append((x-dy*ww*.37,y+dd*dx*ww*.37))
            x+=length*dx;y+=length*dy
        stroke(c,points,[w+2 for w in width],0x723423,.97,.51)
        stroke(c,points,width,tint('vermilion'),1,.52)
        if idx:stroke(c,points,width,0xc12b20,.22)
        stroke(c,lower,[x*.17 for x in width],0xffaf90,.33,.84)
        stroke(c,upper,[x*.14 for x in width],0xb12615,.33,.99)
        line(c,poly(lower[17:38],False),0xffb88a,1.3,.31,1.3)
        # Free ends of the woven scarf taper into three small filaments.
        tangent=mul(sub(points[-1],points[-2]),1/max(.01,hypot(*sub(points[-1],points[-2]))))
        perpendicular=(-tangent[1],tangent[0])
        for j in (-1,0,1):
            start=add(points[-2],mul(perpendicular,width[-1]*j*.25))
            end=add(add(start,mul(tangent,18+5*j*idx)),mul(perpendicular,3*sin(3.8*t+j)+5*j))
            root=add(start,mul(tangent,-3))
            fringe=closed(add(root,mul(perpendicular,5.96)),
                  (*add(start,mul(tangent,8)),*end),
                  (*add(end,mul(tangent,-7)),*add(root,mul(perpendicular,-5.9))))
            fill(c,fringe,tint('vermilion'))
            brush(c,[add(start,mul(perpendicular,5)),add(start,mul(tangent,6)),end,end],1.1,0x854031,.85)
        for j in (22,32,38):
            line(c,poly([(x,(y+width[k]*.26)) for k,(x,y) in enumerate(points) if k>j],False),0xffede0,1.65,.48,1.14)

def draw(c,p):
    with space(c,p.x,p.y,0,p.size*p.flip,p.size):
        back=p.yaw>=98
        tailfront=p.yaw>=131 and abs(p.lean)<36
        if not tailfront:streamer(c,p)
        if p.bag and 7<p.yaw<117:pack_side(c,p)
        # The far wing rests behind the ribcage. Only purposeful gestures bring
        # it round the front. No yaw threshold that flips it across the scarf.
        reachfar=over_chest(p)
        if not reachfar:arm(c,p,1)
        else:cradle(c,p,fingertip(p,1),True)
        if p.yaw>88:
            camera(c,p,'strap' if p.shotlift else 'all')
        for i in [1,0]:
            bridgeleg(c,p,i)
            if not i and p.shownear:continue
            if not p.sit>.44:shoe(c,p,i)
        body(c,p)
        if p.sit>.44:
            for i in [1,0]:shoe(c,p,i)
        elif p.shownear:shoe(c,p,0)
        roll_top(c,p)
        if not back:
            # At the turn the projected camera has already moved out
            # past the belly. Keep both strap ends fastened to the neck.
            if p.yaw>88:
                vis=smooth(98,88,p.yaw)
                c.saveLayer(sk.Rect.MakeLTRB(-225,-320,402,348),sk.Paint(Alphaf=vis))
            camera(c,p,'strap' if p.shotlift else 'all')
            if p.yaw>88:c.restore()
        # Establish the contact of the elbow with the flank before the scarf fold.
        near_low=not (p.bearing[0] or p.after_body or p.shotlift>0 or p.grip or (p.botharms and p.anchor[0] is not None) or p.reachweight[0]>0)
        # Acquire and let go below the same fold. When the camera rises,
        # its body stays behind the wrist and in front of the scarf.
        if p.shutter:near_low=p.shotlift==0
        c.save()
        # The lower face meets the upper fold, even when the head nods.
        h=p.neck
        a=p.lean*.66+4.8-3*si(p.yaw)
        if abs(p.lean)<33:
            polyline=[add(h,turn(pt,a)) for pt in [(-600,-830),(600,-830),(600,192),(181,5),(89,4),(20,10),(-61,9),(-157,10),(-600,271)]]
            c.clipPath(poly(polyline),True)
        face(c,p)
        c.restore()
        if near_low:arm(c,p,0)
        # A relaxed shoulder disappears into the cloth. When the elbow rises it
        # comes past the front fold. The small overlap is local to the shoulder.
        sash(c,p)
        if tailfront:streamer(c,p)
        if p.yaw>87:backpack(c,p)
        if p.after_body:p.after_body(c,p)
        if reachfar:arm(c,p,1)
        if p.shotlift>0:camera(c,p,'body')
        if not near_low:
            # A lower wing moves below the front fold of the scarf. As
            # the camera clears the chest, only its distal end passes in
            # front of the cloth. This keeps the armpit under the collar.
            with space(c):
                below=fingertip(p,0)
                if not p.contact and below[1]>-210 and abs(p.lean)<38:
                    h=p.neck
                    angle=p.lean*.6-1.9*si(p.yaw)
                    ty=turn(sub(below,h),-angle)[1]
                    shift=1.22*max(0,52-ty)
                    def neckpoint(x,y):return add(h,turn((x,y-shift),angle))
                    # Follow the underside of the scarf, with no hard cut
                    # across the moving forearm as the tip comes up.
                    fold=closed(neckpoint(-291,-285),neckpoint(-237,-28),
                         (*neckpoint(-147,-25),*neckpoint(-56,40),*neckpoint(0,37)),
                         (*neckpoint(120,34),*neckpoint(137,-32),*neckpoint(275,-86)),
                         neckpoint(269,-302))
                    c.clipPath(fold,sk.ClipOp.kDifference,True)
                arm(c,p,0)
        if p.sleeve:p.sleeve(c,p)
