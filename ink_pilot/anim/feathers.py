"""Weight bearing and the flippers. All coordinates here are local to the bird.
Hand holds have a real end point. A free wing sweeps in a shallow arc and presents
less of its span as it passes in front of us. Both have the same rounded elbow.
"""
from mantle import *

def natural(p,n):
    a=p.wing[n]
    if p.yaw>116:
        back=smooth(116,159,p.yaw)
        a=mix(a,(121 if n else 59)+.33*(a-(71 if n else 115)),back)
    legato=(1-p.motion)*smooth(3,83,si(a)*90)
    side=smooth(29,83,p.yaw)*smooth(157,121,p.yaw)
    relax=mix(57 if n else 125-31*side,124 if n else 56,smooth(98,131,p.yaw))
    a=mix(a,relax,legato*(.138+.118*side))
    span=p.wsize[n]*(172+25*abs(co(a)))
    span*=1-.051*legato-.049*co(p.yaw)**2
    return add(p.shoulder(n),turn((span,0),a))

def fingertip(p,n):
    if p.anchor[n] is not None:return p.anchor[n]
    return natural(p,n)

def arm(c,p,n):
    profile(c,p,n,fingertip(p,n))

def web_pose(p,k):
    x,y,roll=p.feet[k]
    lift=clip(p.toe[k])
    sole=smooth(.26,.78,lift)
    push=max(smooth(10,70,roll)*smooth(53,-94,x),p.contact*smooth(24,-96,x))
    angle=roll+48*push*(1-smooth(71,118,abs(roll)))
    web=max(sole,push*.77,smooth(7,31,-roll)*.70)
    front=smooth(53,6,min(p.yaw,180-p.yaw))*(1-web)*(1-p.contact)
    return angle,web,front

def bridgeleg(c,p,k):
    """A small arc of plumage rounds the thigh into a load-bearing ankle."""
    x,y,a=p.feet[k]
    side=-1 if k==0 else 1
    # The ankle is nearer the heel in profile. In front view both webs splay.
    profile=abs(si(p.yaw))
    heel=mix(-side*7,-18,profile)
    rotation,web,front=web_pose(p,k)
    e=add((x,y),turn((mix(heel,0,front),-7),rotation))
    base=turn((side*(51+20*co(p.yaw))-5*si(p.yaw),67*p.sy),p.lean)
    o=lerp(base,(x*.55,62*p.sy),smooth(22,148,abs(x))*(1-p.contact))
    dl=sub(e,o);d=hypot(*dl)
    if d<15:return
    r=clip(19+.052*d,20,25)
    with space(c,*o,degrees(atan2(dl[1],dl[0]))):
        shank=closed((d-39,-17),(d+5,-20,d+12,-12,d+13,1),
                     (d+14,21,d-16,19,d-40,16))
        fill(c,shank,tint('tangerine'))
        contour(c,shank,0x713515,2.5,.95)
        hock=closed((-10,-56),(.38*d,-58,.77*d,-49,d-11,-r*1.1),
                     (d+9,-13,d+9,13,d-11,r*1.21),
                     (.74*d,49,.28*d,57,-16,57))
        fill(c,hock,tint('wing'))
        flank=1-smooth(8,58,p.yaw)
        fill(c,hock,tint('snow'),.65*flank)
        fill(c,hock,shader((d,-28),(d,38),[0x88272527,0x15363230,0x7059524d]))
        line(c,hock,0x433328,2.6,.98,.59)
        with mask(c,hock):
            blot(c,d-15,-24,33,39,0xf7e0c5,.2)
            brush(c,[(d-18,-r*1.21),(d-6,-13),(d+4,12),(d-18,r)],3.2,0x362821,.86)

def shoe(c,p,k):
    """One attached web, including the frames between toe-off and landing.
    Loft the three toe lobes in a fixed order. A heel never dissolves into a
    second foot when the underside comes into view.
    """
    x,y,roll=p.feet[k]
    angle,web,front=web_pose(p,k)
    w=(1-.045*k)*(1+.066*web)
    # Profile, sole and the foreshortened front footprint. The three
    # ridges and their two webs are registered across the three drawings.
    def pt(a,b,d):
        u,v=lerp(lerp(a,b,web),d,front)
        return u+(1 if k else -1)*front*(v+4)*.23,v
    v=[
        pt((-48,0),(-49,0),(-5,-19)),
        pt((-47,-13),(-47,-22),(12,-18)),
        pt((-35,-16),(-25,-34),(22,-12)),
        pt((-14,-16),(-2,-34),(32,-10)),
        pt((6,-16),(17,-35),(42,-7)),
        pt((42,-6),(52,-31),(51,4)),
        pt((47,1),(37,-22),(38,4)),
        pt((49,4),(35,-19),(30,4)),
        pt((43,5),(26,-15),(20,8)),
        pt((36,5),(26,-14),(17,10)),
        pt((45,8),(28,-11),(14,15)),
        pt((46,16),(67,-1),(11,23)),
        pt((28,13),(48,5),(7,20)),
        pt((24,12),(40,9),(1,18)),
        pt((20,12),(32,10),(-6,11)),
        pt((18,11),(29,14),(-11,11)),
        pt((24,17),(34,23),(-19,13)),
        pt((12,21),(40,30),(-39,21)),
        pt((-3,17),(24,31),(-39,14)),
        pt((-31,15),(-13,34),(-45,8)),
        pt((-51,11),(-49,19),(-32,-19)),
        pt((-48,0),(-49,0),(-5,-19))]
    with space(c,x,y,angle,w,1):
        q=closed(v[0],*[(*v[j+1],*v[j+2],*v[j+3]) for j in range(0,21,3)])
        fill(c,q,tint('tangerine'))
        with mask(c,q):
            fill(c,q,shader(v[3],v[18],[0x76fff0bc,0x08f48122,0x849e3812],[0,.52,1]))
            blot(c,*v[0],33,22,0x7e3016,.25)
            for j in (9,15):
                inside=lerp(v[j],v[0],.34)
                brush(c,[v[j],lerp(v[j],inside,.33),lerp(v[j],inside,.66),inside],1.9,0x9c4617,.58)
            brush(c,[lerp(pos,(0,0),.22) for pos in v[1:5]],2.46,0xffedbd,.8)
        contour(c,q,0x804319,2.65,.95)
