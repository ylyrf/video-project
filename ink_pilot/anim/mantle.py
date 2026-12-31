"""Open-contour ink drawing for the traveller's flippers.

Coordinates are in a moving frame on the ribs. Each row is a hand-directed
silhouette at a particular sweep, not a joint which is rotated in the image.
The first and last points disappear into the bird, the centre point is the
contact point. No edge is drawn across the feathers at the shoulder.
"""
from plumage import *

# Four cubic arcs from the mantle to the outer edge, tip and underwing.
# Near flipper on the viewer's left in the neutral front view.
FAN=(
 (-116,((-47,15),(-51,-6),(-55,-39),(-58,-63),
     (-65,-101),(-89,-151),(-75,-158),(-52,-171),(-4,-94),(10,-61),
     (27,-20),(21,11),(12,20))),
 (-73,((-41,4),(-28,-30),(-6,-36),(5,-71),
     (19,-104),(21,-155),(46,-160),(68,-164),(80,-70),(53,-21),
     (30,16),(18,34),(-11,45))),
 # Photograph. The top edge blends into the neck below the scarf and
 # emerges again underneath the lens. There is no circular end at the root.
 (-31,((-61,28),(-45,-27),(-3,-33),(43,-48),
     (105,-65),(154,-129),(179,-111),(196,-98),(125,6),(79,24),
     (54,36),(26,43),(4,37))),
 (0,((-53,2),(-29,-35),(-3,-33),(47,-27),
     (109,-26),(165,-46),(188,-14),(197,7),(136,46),(81,51),
     (46,55),(20,52),(-3,38))),
 (33,((-54,15),(-38,-31),(17,-40),(47,2),
      (93,60),(159,60),(157,93),(156,123),(89,130),(39,90),
      (9,66),(-7,51),(-18,24))),
 # Relaxed flipper; the shoulder has a broad contour under the tan strap.
 (65,((-62,-5),(-39,-36),(17,-40),(39,1),
      (57,45),(61,85),(94,137),(113,169),(22,150),(-4,98),
      (-21,66),(-18,44),(-24,9))),
 (97,((-61,-5),(-34,-42),(30,-43),(43,-5),
      (63,58),(24,142),(-19,154),(-48,161),(-29,112),(-37,71),
      (-43,42),(-37,23),(-30,10))),
 (129,((12,-31),(44,-19),(38,8),(18,44),
      (-11,94),(-98,154),(-125,143),(-145,134),(-117,56),(-63,15),
      (-48,4),(-32,-10),(-20,-15))),
 # The outward wing in the running sheet is long on top, almost straight
 # below, with only a sliver of the light underside visible near the end.
 (161,((26,-22),(38,-5),(23,24),(-9,35),
      (-71,57),(-132,43),(-180,65),(-207,68),(-172,12),(-117,-8),
      (-75,-28),(-29,-39),(-9,-42))),
 (183,((24,-11),(19,13),(-17,40),(-49,38),
      (-114,34),(-173,-8),(-178,-20),(-183,-42),(-131,-46),(-88,-41),
      (-57,-38),(-22,-38),(5,-27))),
 (211,((23,23),(-8,38),(-42,27),(-82,4),
      (-120,-18),(-163,-78),(-148,-96),(-137,-114),(-73,-58),(-33,-45),
      (-11,-37),(12,-31),(19,-20))),
 (244,((-47,15),(-51,-6),(-55,-39),(-58,-63),
     (-65,-101),(-89,-151),(-75,-158),(-52,-171),(-4,-94),(10,-61),
     (27,-20),(21,11),(12,20))),
)
# Register the outside and inside of the shoulder with the contour of the
# same half of the torso. The tip is fully constrained to the held object.
WEIGHTS=(0,0,.014,.13,.52,1,1,1,.84,.47,.14,.02,0)

def station(angle):
    for (u,a),(v,b) in zip(FAN,FAN[1:]):
        if u<=angle<=v:
            q=(angle-u)/(v-u)
            t=mix(q,ease(q),.44)
            return [lerp(r,s,t) for r,s in zip(a,b)]
    return list(FAN[0][1])

def brace(p,n,r,t):
    """Rock contact. The tip lies on the ledge and the elbow bears weight.
    Construct this in the ground plane; bending the torso must not move it."""
    x,y=r;u,v=t
    dx,dy=sub(t,r)
    d=max(1,hypot(dx,dy))
    udir=(dx/d,dy/d);normal=(-dy/d,dx/d)
    upright=smooth(.16,.83,dy/d)
    w=(32 if n else 41)*mix(.83,1, smooth(72,165,d))
    # The elbow is a soft bend normal to the support line. It does not
    # acquire a second joint as the shoulder passes over a planted hand.
    bend=-(12+7*(1-upright))*(1-.8*p.contact)
    def at(f,a):
        return add(r,add(mul((dx,dy),f),mul(normal,a*w+bend*sin(pi*clip(f)))))
    tip=(u,v)
    a=[at(-.12,-.66),at(.03,-1.28),at(.20,-1.13),at(.34,-1.02),
       at(.60,-.92),at(.996,-.53),tip,at(.975,.49),at(.62,.97),at(.37,1.03),
       at(.15,1.12),at(.03,1.1),at(-.14,.67)]
    # Compress the lower edge onto the stone without a backward-pointing hook.
    for i in (4,5,7,8):
        u0,v0=a[i]
        a[i]=(u0,min(v-1,v0))
    a[5]=lerp(a[5],(u+7,v-24),.79)
    a[7]=lerp(a[7],(u-22,v+2),.92)
    a[8]=lerp(a[8],(u-60,v-6),.66*(1-upright))
    if n:a=a[::-1]
    return a

def over_chest(p):
    """Single visibility decision shared by the outline and draw order.
    Even a partial camera lift places the far wing behind the body and
    lens. Do not use a second, approximate zero near the ends of the lift.
    """
    if p.shutter or p.shotlift>0 or p.far_under or p.anchor[1] is None:return False
    return p.botharms or p.grip>.01

def profile(c,p,n,target):
    o=p.shoulder(n)
    rev=-1 if n else 1
    tx,ty=turn(sub(target,o),-p.lean)
    tx*=rev
    size=hypot(tx,ty)
    if size<1:return
    a=(degrees(atan2(ty,tx))+116)%360-116
    array=station(a)
    near=not n
    if n:
        if over_chest(p):cradle(c,p,target)
        else:distant(c,p,target)
        return
    see_front=(1-smooth(7,45,p.yaw))+smooth(129,168,p.yaw)
    loose=max(p.grip,max(p.bearing),p.shotlift,p.reachweight[n])
    spread=max(p.air,p.motion*smooth(132,158,a))
    # Edge-on far wing and front view. A foreshortened wing keeps the same
    # width at the shoulder while it curls in toward a shorter wrist.
    flatten=1-(.28*see_front+.08*n)*(1-loose)
    ft=(tx,ty)
    axis=(tx/size,ty/size)
    normal=(-axis[1],axis[0])
    fold=smooth(133,70,size)*loose
    dx,dy=sub(ft,array[6])
    def project(i,z):
        x,y=z
        weight=WEIGHTS[i]
        x+=weight*dx;y+=weight*dy
        d=(x*normal[0]+y*normal[1])*(flatten-1)
        x+=d*normal[0];y+=d*normal[1]
        if i not in (0,1,6,11,12):
            q=(1-abs(i-6)/6)
            bend=18*fold+clip(p.finbend[n],-8,12)
            x+=q*(1-weight)*bend*normal[0]
            y+=q*(1-weight)*bend*normal[1]
        return x,y
    v=[project(i,u) for i,u in enumerate(array)]
    # Retain vertex order as the chest turns from profile to back view.
    # Reverse the control polygon as well as its handedness. Merely
    # negating the x coordinates swaps its two edges in a single frame.
    reverse=smooth(93,140,p.yaw)
    if reverse:
        rear=station((180-a+116)%360-116)
        res=[]
        for i,(rx,ry) in enumerate(rear[::-1]):
            m=WEIGHTS[12-i]
            res.append((-rx+m*(tx+rear[6][0]),ry+m*(ty-rear[6][1])))
        v=[lerp(j,k,reverse) for j,k in zip(v,res)]
    # A free wrist should not hook back in the opposite direction near
    # the bottom of the swing. The tangent at the tip follows the shaft
    # instead of changing from a left to a right hook between two poses.
    wrap=ramp(a,13,44,93,121)*(1-p.bearing[n])*smooth(82,141,size)
    if wrap:
        def edge_at(u,w):
            return add(mul(ft,u),mul(normal,w*flatten))
        hair=[edge_at(.31,-40),edge_at(.57,-46),edge_at(.99,-23),
              ft,edge_at(1.01,22),edge_at(.60,47),edge_at(.36,42)]
        for i,h in enumerate(hair,3):
            v[i]=lerp(v[i],h,wrap*(.56 if i in (3,9) else .92))
    if see_front>.01 and a>84 and a<165:
        # A front-view flipper disappears beneath the shoulder strap, then
        # its pale underside comes out again below it.
        f=see_front*(1-loose)*ramp(a,84,110,142,165)
        guide=((-2,-35),(19,-22),(20,1),(6,24),
               (-20,78),(tx+18,ty+7),ft,(tx-30,ty-7),(tx-2,ty-67),(-58,48),
               (-41,26),(-19,-9),(-2,-35))
        v=[lerp(x,y,f) for x,y in zip(v,guide)]
    if p.grip and not (p.shutter or p.shotlift):
        # A tucked flipper cups bread, the edge of a photograph or the
        # oarlock. The elbow stays outside. No hinged inner sleeve.
        hold=p.grip*smooth(220,144,size)
        lift=smooth(83,-49,ty)
        # A short projected distance is forearm foreshortening. Keep a
        # palm-width elbow below the shoulder even when the tip is high.
        ex=-4-15*lift
        ey=74-24*lift+clip(.44*(ty-50),-14,28)
        direction=atan2(ty-ey+14,max(42,tx-ex+2))
        tangent=(-sin(direction)*26,cos(direction)*26)
        broad=clip((tx+12)/124)
        guide=[(-39,-4),(-35,-47),(23,-49),(29,-13),
            (29+22*broad,7+.26*ty-14*lift),sub(ft,tangent),ft,
            add(ft,tangent),(ex+40+22*broad,ey+18),(ex,ey),
            (ex-36,ey-12),(-42,28),(-39,-4)]
        v=[lerp(x,y,hold) for x,y in zip(v,guide)]
        root=lerp(v[0],v[12],.5)
        seal=smooth(.35,.72,hold)
        for i in (0,12):v[i]=lerp(v[i],root,seal)
    # Raised flippers emerge from under the harness rather than resting
    # over the buckle. Carry the inside end down toward the mantle.
    high_root=ramp(a,135,178,214,242)*smooth(4,34,p.yaw)*(1-p.grip)
    if high_root:
        v[0]=lerp(v[0],(3,29),high_root)
        v[1]=lerp(v[1],(-13,36),high_root)
        v[12]=lerp(v[12],(3,-27),high_root)
    if p.bearing[n]:
        guide=[]
        for pt in brace(p,n,o,target):
            xx,yy=turn(sub(pt,o),-p.lean)
            guide.append((rev*xx,yy))
        v=[lerp(a,b,p.bearing[n]) for a,b in zip(v,guide)]
    panel=affinity(p,a,n,size)
    native=registration(panel,ft) if panel else None
    if native:
        f=native[1]
        v=[lerp(x,y,f) for x,y in zip(v,native[-1])]
        if native[0]=="photo":
            v[0]=lerp(v[0],(-54,28),f)
            v[1]=lerp(v[1],(-37,-12),f)
        elif native[0]=="step":
            v[0]=lerp(v[0],(20,-35),f)
            v[12]=lerp(v[12],(-23,-23),f)
        elif native[0]=="views":
            v[0]=lerp(v[0],(-46,14),f)
    # Align the two outer tangents to the smooth curve of the back.
    if not n and p.yaw<108 and not p.bearing[0]:
        x0,y0=turn(o,-p.lean)
        coat=ramp(a,-75,-28,102,122)*smooth(13,36,p.yaw)*smooth(108,87,p.yaw)*(1-p.grip)
        margin=max(-63,-127*p.body_x-x0)
        if coat:
            v[0]=lerp(v[0],(margin,14),coat)
            v[1]=lerp(v[1],(margin+13,min(-13,v[1][1])),coat)
            v[12]=lerp(v[12],(max(margin+8,v[12][0]),v[12][1]),coat*smooth(45,61,a))
    if not n and p.bearing[0]:
        blend=p.bearing[0]*(1-smooth(.3,.98,p.contact))
        v[0]=lerp(v[0],(-76,12),blend)
        v[1]=lerp(v[1],(-62,-17),blend)
        v[11]=lerp(v[11],(-21,47),blend)
        v[12]=lerp(v[12],(-44,50),blend)
    with space(c,*o,p.lean,rev,1):
        def arc(i):
            return (*v[i+1],*v[i+2],*v[i+3])
        outline=path(v[0],arc(0),arc(3),arc(6),arc(9))
        solid=sk.Path(outline)
        # At the scapula the pigment washes back into the mantle. The
        # axillary line only begins after the flipper leaves the torso.
        under=smooth(77,35,a)*smooth(-99,-38,a)*(1-native[1] if native else 1)
        skin=0 if n or p.yaw>103 else ramp(a,-102,-43,103,124)*ramp(p.yaw,9,35,81,103)*(1-p.contact)*(1-p.grip)
        if skin>.001:
            # Close the fill *through* the torso. The emerging forearm
            # is tangent to the dark back at all points of the sweep.
            qx,qy=turn(o,-p.lean)
            edge=-143*p.body_x-qx
            x=clip(edge,-114,4)
            onto=lerp(v[0],(x,49),skin)
            mid=lerp(v[0],(min(v[0][0]-9,x+1),24),skin)
            t0=lerp(v[0],(v[0][0]-8,v[0][1]+14),skin)
            start=lerp(v[12],(v[12][0]-9,v[12][1]+10),skin)
            solid.cubicTo(*start,*onto,*onto)
            solid.cubicTo(*mid,*t0,*v[0])
        elif under>.005 and not p.grip:
            solid.cubicTo(v[12][0]-20*under,v[12][1]+4*under,
                          v[0][0]-7,v[0][1]+27*under,*v[0])
        if native:
            # Carry the return back into the feathers only. Leather sits
            # outside the feather tract, never under a triangular cutout.
            if native[0]=='photo' and not skin:
                solid.cubicTo(v[12][0]-20,v[12][1]+6,v[0][0]-6,v[0][1]+16,*v[0])
            if native[0]=='step':
                solid.cubicTo(-12,-32,5,-36,*v[0])
        solid.close()
        # Soft contact is confined to the underside. The surface at the root
        # has neither an outline nor an independent drop shadow.
        blend=ramp(p.yaw,5,23,100,143)
        feathering=blend if near else 0
        if feathering>.001:
            # An opaque backing in exactly the flank's texture coordinates
            # occludes the scarf, leather and bag. Only the wash on the wing
            # itself feathers out. No layer behind the bird shows through.
            with mask(c,solid):
                lx,ly=turn(o,-p.lean)
                with space(c,-rev*lx,-ly,0,rev*p.body_x,p.sy):
                    rect=sk.Path.Rect(sk.Rect.MakeLTRB(-569,-591,582,552))
                    backwash(c,rect)
            bounds=solid.getBounds().makeOutset(13,13)
            c.saveLayer(bounds,None)
        if near and not native and not skin:
            with space(c,-1,4):
                line(c,path(v[3],arc(3),arc(6)),0x37291f,7,.093,.6)
        fill(c,solid,tint('soot'))
        fill(c,solid,shader((0,0),ft,[0x09272527,0x951c1d20,0x623b3734],[0,.48,1]))
        with mask(c,solid):
            fill(c,solid,shader(lerp(v[9],v[6],.36),lerp(v[3],v[6],.36),
                  [0x82312926,0x0a453833,0x694d4336]))
            # Actual painted leading and trailing edges from the user's
            # stride and photograph. The open shoulder remains in rib space.
            shade=smooth(0,93,p.yaw)*smooth(156,84,p.yaw)
            blot(c,v[3][0],v[3][1],55,42,0x191823,.39)
            blot(c,v[9][0],v[9][1],76,54,0xf9e4c7,.14+.1*shade)
            if p.contact>.04 and n:
                fill(c,solid,shader(v[3],v[9],[0xddd9d4d0,0x0aeee2dd]),p.contact)
            # The underside is a crescent on a run and an open white plane
            # during a leap. It stops short of the shoulder by construction.
            high=clip(max(p.air,spread*(.16 if near else .72),
                         see_front*(1-loose)*ramp(a,83,110,139,174)))
            high*=smooth(84,111,a)*(1-p.bearing[n])
            if high>.002:
                start=lerp(v[3],v[6],.10)
                dist=(.13+.62*high)
                back=(lerp(v[5],v[7],dist*.6),lerp(v[4],v[8],dist),start)
                q=closed(v[3],arc(3),(*back[0],*back[1],*back[2]))
                op=smooth(0,.23,high)
                fill(c,q,tint('snow'),.85*op,.74)
                fill(c,q,shader(v[3],v[6],[0x73655f68,0x08fff6f2]),op)
            if n:fill(c,solid,0x2b2325,.035)
            # Black ink tapers out at each root, matching the flank colour.
        # A single stroke, open at both ends. Never outline the base.
        for i,u in [(0,smooth(8,62,a)),(3,1),(6,1),(9,1-smooth(102,151,a))]:
            op=.03+.94*u
            if i in (0,9):op*=1-feathering
            feather=path(v[i],arc(i))
            line(c,feather,0x3f2e28,4.8,.26*op,.83)
            line(c,feather,0x241e1b,2.61,.98*op,.4)
        if (a<105 or a>147) and not p.bearing[n]:
            i=3 if a<105 else 6
            pts=[lerp(z,(0,0),.042) for z in v[i:i+4]]
            rim(c,pts,2.3,0xe5d9c8,.75*max(smooth(105,93,a),smooth(147,160,a)))
        if native:paint_panel(c,p,native,solid)
        if feathering>.001:
            # Lose the proximal pigment into the same open wash as the back,
            # while keeping the full outline beyond the armpit.
            a0=mul(axis,14)
            a1=mul(axis,min(size*.78,97))
            feather=shader(a0,a1,[alpha(0xffffff,1-feathering),alpha(0xffffff,1-.88*feathering),0xffffffff],[0,.32,1])
            c.drawRect(bounds,sk.Paint(Shader=feather,BlendMode=sk.BlendMode.kDstIn))
            c.restore()

def distant(c,p,target):
    """Draw the less visible flipper from *inside* the opposite flank.
    The first cross-section always remains hidden behind the chest.
    """
    root=turn((79*co(p.yaw)+36*si(p.yaw),-100*p.sy),p.lean)
    root=lerp(root,p.shoulder(1),p.bearing[1])
    # Its root sinks back under the chest as the bird turns.
    dx,dy=sub(target,root)
    a=degrees(atan2(dy,dx))
    d=max(15,hypot(dx,dy))
    front=(1-smooth(4,45,p.yaw))
    tall=smooth(27,-49,a)
    hold=p.shotlift
    # Do not change the sign of curvature as the hand crosses horizontal.
    # The far elbow hangs to the same side on both the up and down stroke.
    bend=-16+10*tall+7*p.motion
    width=36+7*tall+8*hold-7*front
    with space(c,*root,a):
        # Cross the chest boundary with two gently converging tangent lines.
        # All the closure is at the medial end of the hidden section.
        o=(-18,-width*.95)
        e=(d,0)
        A=(.21*d,bend*.65-width*.83,.39*d,bend-width*1.3,.64*d,bend*.79-width*1.05)
        B=(.83*d,bend*.42-width*.95,d,bend*.065-width*.52,*e)
        C=(d,bend*.07+width*.66,.81*d,bend*.46+width*.72,.65*d,bend*.71+width*.77)
        D=(.41*d,bend*.87+width*.91,.21*d,bend*.3+width*.97,-13,width)
        if p.bearing[1]:
            raw=[o]+[v[i:i+2] for v in (A,B,C,D) for i in (0,2,4)]
            planted=[turn(sub(pt,root),-a) for pt in brace(p,1,root,target)[::-1]]
            verts=[lerp(x,y,p.bearing[1]) for x,y in zip(raw,planted)]
            o=verts[0]
            A,B,C,D=[(*verts[i],*verts[i+1],*verts[i+2]) for i in (1,4,7,10)]
        if p.shutter:
            # The palm cups the *outside* of the camera. Aiming a straight
            # wing at the grip made the elbow disappear behind the lens,
            # then come out above it. Guide both edges in torso coordinates.
            tx,ty=target
            ox,oy=root
            def key(low,mid,high):
                u=hold
                pos=tuple(curve(u,[(0,low[i]),(.48,mid[i]),(1,high[i])]) for i in (0,1))
                return turn(sub(pos,root),-a)
            # Topology stays fixed even when the projected hand is level
            # with the shoulder. The contour turns around the outside edge
            # of the camera; it never folds back through the camera.
            tangent=turn((21,0),mix(168,3,ease(hold)))
            edge=add(target,(22*sin(pi*hold),7*(1-hold)))
            shape=[
                key((ox-12,oy-30),(ox-12,oy-30),(ox-12,oy-30)),
                key((ox+54,oy-32),(ox+60,oy-33),(ox+54,oy-34)),
                key((tx+17,ty-89),(tx-39,ty-44),(tx-57,ty+108)),
                key((tx+26,ty-42),(tx-9,ty-30),(tx-45,ty+76)),
                key((tx+30,ty-22),(tx+9,ty-24),(tx-34,ty+48)),
                turn(sub(sub(edge,tangent),root),-a),
                turn(sub(edge,root),-a),
                turn(sub(add(edge,tangent),root),-a),
                key((tx-32,ty-13),(tx+12,ty+42),(tx+30,ty+43)),
                key((tx-49,ty-27),(tx-14,ty+62),(tx+6,ty+96)),
                key((tx-69,ty-41),(tx-40,ty+79),(tx-15,ty+142)),
                key((ox+25,oy+77),(ox+67,oy+61),(ox+88,oy+55)),
                key((ox-9,oy+38),(ox-9,oy+46),(ox-9,oy+42))]
            raw=[o]+[v[i:i+2] for v in (A,B,C,D) for i in (0,2,4)]
            verts=[lerp(x,y,p.reachweight[1]) for x,y in zip(raw,shape)]
            o=verts[0]
            A,B,C,D=[(*verts[i],*verts[i+1],*verts[i+2]) for i in (1,4,7,10)]
            e=verts[6]
        q=closed(o,A,B,C,D)
        fill(c,q,tint('wing'))
        with mask(c,q):
            fill(c,q,shader((d*.77,bend-width),(d*.72,bend+width),
                       [0x4287796e,0x32393632,0x93363131]))
            reveal=(1-hold)*clip(.76*front+.57*p.motion+.80*p.air+.071*tall)
            if p.bearing[1]:
                fill(c,q,tint('snow'),p.contact*.81)
                reveal*=1-p.bearing[1]
            sheet=closed((-.1*d,width*.44),(.37*d,bend-width*.57,.61*d,bend-width*.44,.82*d,bend*.42),
                         (.92*d,bend*.19,d-6,0,*e),C,D)
            fill(c,sheet,tint('snow'),reveal)
            fill(c,sheet,shader((d*.54,bend-width*.36),(d*.93,bend*.6+width*.51),
                   [0x855c5558,0x02968876]),reveal)
            brush(c,[(d*.51,bend-width),(.72*d,bend-width*.89),(.91*d,-width*.7),(d-3,-3)],3.4,0xf9e7d5,.47*(1-p.shutter))
        line(c,q,0x2c2624,2.82,.98,.54)
        line(c,q,0x443229,4.8,.23,.95)

def feather_envelope(samples):
    """Taper a brush along the line of thrust, including foreshortening.
    Join tangent bands rather than intersecting two sides of a bent polygon.
    """
    path=sk.Path()
    last=None
    for pt,r in samples:
        # A fraction of a pixel of overlap avoids identical tangents
        # in the path union at fractional zooms.
        path.addCircle(*pt,r+.075)
        if last:
            prev,w=last
            v=sub(pt,prev)
            d=hypot(*v)
            if d>abs(r-w)+.0001:
                a=atan2(v[1],v[0]);b=acos(clip((w-r)/d,-1,1))
                u=(cos(a-b),sin(a-b));k=(cos(a+b),sin(a+b))
                path.addPath(poly([add(prev,mul(u,w)),add(pt,mul(u,r)),
                         add(pt,mul(k,r)),add(prev,mul(k,w))]))
        last=pt,r
    try:
        return sk.Simplify(path)
    except RuntimeError:
        # For nearly concentric rings construct the same silhouette as
        # overlapping convex sweeps. Never stroke an unsimplified set of
        # circles, which would put joint lines back inside the flipper.
        from math import tau
        import cv2, numpy as np
        pts=np.array([(cos(tau*i/48),sin(tau*i/48)) for i in range(48)])
        disks=[pts*(r+.075)+pt for pt,r in samples]
        hull=None
        for j,k in zip(disks,disks[1:]):
            contour=cv2.convexHull(np.vstack([j,k]).astype(np.float32))
            section=poly([tuple(pt) for pt in contour.reshape(-1,2).tolist()])
            hull=section if hull is None else sk.Op(hull,section,sk.PathOp.kUnion_PathOp)
        return hull

def cradle(c,p,target,behind=False):
    """One joined envelope from the hidden upper arm round the elbow
    to the object. Render its body-facing side before the chest, and its
    distal section against the foreground with the SAME shape and shading.
    """
    g=smooth(.002,.61,p.reachweight[1])
    if g<.002:
        if behind:distant(c,p,target)
        return
    tx,ty=turn(target,-p.lean)
    start=(79*co(p.yaw)+36*si(p.yaw),-100*p.sy)
    end=(tx,ty)
    reach=dist(start,end)
    curl=max(smooth(312,162,tx)*smooth(173,65,ty),smooth(151,78,reach))
    outer=(181+18*smooth(50,206,tx),-20+.067*ty)
    # A single outward bend on a short reach, swept into a longer arc
    # if the child opens the arm to receive an object.
    low=lerp(lerp(start,end,.52),(outer[0],outer[1]+14),curl)
    natural=add(lerp(start,end,.53),(13,-9))
    joint=lerp(natural,low,g)
    tension=mul(sub(end,start),mix(.316,.132,curl*g))
    mid=lerp(lerp(start,joint,.43),(joint[0]-21,start[1]+4),curl*g)
    cot=lerp(lerp(joint,end,.68),add(end,(28,16)),curl*g)
    def at(u):
        if u<=.54:
            a,b,d,e,v=start,mid,sub(joint,tension),joint,u/.54
        else:
            a,b,d,e,v=joint,add(joint,tension),cot,end,(u-.54)/.46
        return lerp(lerp(lerp(a,b,v),lerp(b,d,v),v),lerp(lerp(b,d,v),lerp(d,e,v),v),v)
    rings=[]
    for j in range(21):
        u=.96*j/20
        pt=at(u)
        r=curve(u,[(0,31),(.19,33),(.42,35),(.59,33),(.82,26),(.946,14),(.976,8)])
        r=min(r,dist(pt,end)+2) if u>.68 else r
        rings.append((pt,max(5,r)))
    rings.append((end,3.3))
    q=feather_envelope(rings if behind else rings[10:])
    with space(c,0,0,p.lean):
        box=q.getBounds().makeOutset(7,7)
        if not behind:c.saveLayer(box,sk.Paint(Alphaf=g))
        fill(c,q,tint('wing'))
        fill(c,q,shader(start,joint,[0x8d172025,0x27352f32]))
        with mask(c,q):
            line(c,q,0x1e1918,18,.35,5.3)
            blot(c,*lerp(joint,end,.61),48,33,0xffebd5,.14)
        line(c,q,0x352725,3.05,.91,.54)
        if not behind:
            # Join the two brush runs in the crook of the elbow.
            # The upper arm is completely masked by the breast.
            c.restore()
