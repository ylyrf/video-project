"""Turnable painted head. The modelling space here is the scale of sheet 1.
The eye line runs through y=0. A change of gaze never rotates the whole bird.
"""
from swatch import *

UNIT=1.225

def longi(a):
    return copysign(curve(abs(a),[(0,0),(15,15),(30,26),(39,31.5),(55,40),
                    (69,60),(80,77),(90,90),(180,180)]),a)

def faceline(a):
    return -12.9*si(1.43*clip(a,-118,118))

def side_x(y,a,w=182):
    return w*max(0,1-(abs(y-15)/159)**2.26)**.39*si(clip(a,-90,90))

def goggle(c,longitude,near):
    """Painted rims in orbit around the crown, with a narrow side view."""
    v=longitude
    if abs(v)>107:return
    r=si(v)
    x=130*r-10*r*smooth(53,83,abs(v))
    y=-125+46*r*r
    slope=30*r
    width=(.39+.61*max(0,co(v)))*(1-smooth(73,91,abs(v)))
    if width<.14:return
    with space(c,x,y,slope,width,(.98-.18*abs(r)**3)*smooth(.10,.33,width)):
        q=closed((171,178),(161,155,191,133,214,134),
                 (233,132,246,142,246,160),(246,182,215,200,191,194),
                 (182,191,174,189,171,178))
        with space(c,0,0,0,1 if near else -1,1):
            cel(c,'views',q,207,164,19,1.07,1)

def brim(c,p,az,under):
    # The recessed underside and the top of the brim meet along the same edge.
    # Even a nearly horizontal look still leaves the eyes clear of the brim.
    a=abs(az)
    reverse=smooth(76,152,a)
    tilt=rot_cap(az)
    with space(c,0,-p.lift/UNIT,p.hat+tilt,1 if az>=0 else -1,1):
        yend=-18-23*reverse
        top=-73-11*si(a)**2+(97+11*si(a)**2)*reverse
        edge_l=(-164,yend)
        edge_r=(164,yend)
        middle=(-152,yend-10+reverse*51,-107,top,0,top)
        middle2=(102,top,153,yend+reverse*44-8,*edge_r)
        if under:
            q=closed(edge_l,(-161,-57,-71,-108,0,-108),
                     (91,-108,143,-77,*edge_r),
                     (160,33-10*reverse,-161,33-10*reverse,*edge_l))
            fill(c,q,tint('sun'))
            fill(c,q,shader((3,-64),(-4,23),[0x93704d2e,0x4f946335,0x51ffe6bd]))
            contour(c,q,0x59391e,3.6,.99)
            rim(c,[edge_r,(161,27),(62,20),(-103,16)],1.7,0xffe7bf)
            return
        if reverse>=.999:
            q=closed((923,237),(924,221,957,209,966,190),
                     (980,141,1020,116,1064,109),(1076,97,1095,95,1106,109),
                     (1163,115,1195,157,1205,194),
                     (1214,211,1247,220,1247,240),
                     (1238,277,1157,304,1086,304),
                     (993,304,925,274,923,237))
            cel(c,'views',q,1086,281,0,1,1)
            return
        q=closed(edge_l,(-163,-38,-135,-59,-123,-78),(-122,-128,-73,-169,-22,-173),
                 (-15,-173,-16,-183,0,-183),(14,-183,16,-175,19,-173),
                 (82,-165,115,-125,123,-78),(137,-57,163,-37,*edge_r),
                 (middle2[2],middle2[3],*middle2[:2],0,top),
                 (*middle[2:4],*middle[:2],*edge_l))
        fill(c,q,tint('sun'))
        # The fabric crown, seams and button come from the supplied back view.
        with mask(c,q):
            with space(c,0,-2,0,1.022,1):
                hat=closed((965,202),(965,167,1000,125,1059,111),
                       (1066,110,1073,99,1084,100),(1097,99,1099,105,1107,110),
                       (1166,119,1199,161,1207,202),
                       (1165,231,1152,227,1085,232),
                       (1012,224,989,216,965,202))
                cel(c,'views',hat,1086,280,0,1,1.006)
            # A moving shadow is left under the rolled edge.
            fill(c,q,shader((-150,-152),(71,-104),[0x4e84532d,0x02fff5da,0x0affeece]))
            arc=path(edge_l,middle,middle2)
            line(c,arc,0xb08453,9,.48,.54)
            line(c,arc,0xffefcb,5,.96,.34)
            brush(c,[(-123,-89),(-110,-144),(-67,-170),(-31,-171)],2.8,0xfff2d9,.91)
            for s in (1,-1):
                brush(c,[(s*157,yend-4),(s*143,yend-25),(s*132,-56),(s*121,-76)],2,0x9a6638,.66)
            # A single belt turns away underneath the front edge.
            w=si(a)
            y0=-74-17*w+12*reverse
            ym=-122+21*w+(83-21*w)*reverse
            yr=-73+9*w-3*reverse
            left=(-125,y0)
            right=(125,yr)
            belt=path(left,(-88,y0-16+39*reverse,-60,ym,23*w,ym),
                      (94,ym,112,yr-8+26*reverse,*right))
            line(c,belt,0x4c2e1d,19,.93,.47)
            line(c,belt,0x935d42,14.4,.98,.31)
            line(c,belt,0xb58258,6,.64,.74)
        line(c,q,0x503420,2.56,.96,.43)
        contour(c,q,0x40271c,1.44,.80)
        if a<58:
            w=si(a)
            start=134*si(a-22)
            end=124*si(a+22)-13*smooth(46,58,a)
            link=path((start,-125+39*si(a-22)**2),
                      ((start+end)/2,-137+51*w*w,end,-125+39*si(a+22)**2))
            line(c,link,0x482617,17,.96,1)
            line(c,link,0xa16b44,11,.97,.7)
        goggle(c,a+22,False)
        goggle(c,a-22,True)

def rot_cap(a):
    return -3.15*si(a)*smooth(138,65,abs(a))

def eye(c,x,y,a,p,k):
    edge=1-smooth(61,76,abs(a))
    if edge<.07:return
    close=clip(max(p.blink,p.wink if k<0 else 0))
    tall=(1-close)**.81
    w=(.5+.5*max(0,co(a)))*edge
    express=smooth(.41,.94,p.mood)
    happy=clip(smooth(.48,.93,p.smile)*smooth(.53,.98,p.open)*.63)
    with space(c,x+p.eye_x*3.3,y+p.eye_y*2.7,6*si(a),w,smooth(0,.38,edge)):
        if tall>.06:
            with space(c,0,0,0,1+.054*p.mood,tall*(1+.083*p.mood)):
                q=closed((191,281),(191,272,195,262,205,263),
                         (215,262,218,273,216,282),(215,300,189,300,191,281))
                cel(c,'views',q,203.5,279,-3,1.066,1.03)
                if happy>.025:
                    q=closed((618,547),(617,532,624,526,633,526),
                            (644,526,646,537,646,546),(644,562,620,564,618,547))
                    cel(c,'faces',q,632,543,0,.96,1,happy)
                if express>.04:
                    line(c,path((-16,-6),(-15,-23,1,-30,14,-16)),
                         0x32241c,2.77,.95*express,.51)
                    brush(c,[(-12,-30),(-8,-36),(-5,-38),(0,-38)],2.6,0x51382b,.70*express)
        if close>.03:
            with space(c,0,2.5,0,1,-1 if p.smile<-.1 else 1):
                q=closed((-17,4),(-13,-9,-4,-14,6,-9),(13,-7,16,-2,18,4),
                         (10,0,2,-4,-8,1),(-13,4,-15,5,-17,4))
                fill(c,q,0x2e2725,close,.42)
                brush(c,[(-17,4),(-8,-13),(7,-12),(18,4)],2.7,0x271e1c,close*.9)

def beakpos(a,op):
    a=longi(a)
    return (copysign(UNIT*(133*abs(si(a))-9*abs(si(a))**7),a),UNIT*(19+3*op))

def bill(c,p):
    a=longi(p.look);h=abs(a)
    if h>=112:return
    fac=1-smooth(93,112,h)
    gap=clip(p.open)
    surprise=smooth(.61,.96,p.mood)*smooth(.39,.93,gap)
    profile=smooth(41,87,h)
    x=abs(beakpos(p.look,gap)[0])/UNIT
    with space(c,copysign(x,a),20-6*profile,-2*si(a),(-1 if a<0 else 1)*fac,1):
        # Two halves pivot about the same orange corner. The eye or cheek
        # never changes size with the distance between the mandibles.
        with space(c,0,0,0,1-.14*profile-.28*surprise,1-.10*profile+.12*surprise):
            bottom=closed((228.4,297.4),(239,295,278,295,290,296),
                    (282,307,274,325,261,328),(250,331,233,305,228.4,297.4))
            cel(c,'views',bottom,259.5,298,0,1,.38+.65*gap)
            if gap<.39:
                f=1-smooth(.12,.39,gap)
                q=closed((-30,0),(0,1,29,-2),(21,5,8,14,0,13),
                         (-8,13,-25,7,-30,0))
                fill(c,q,0xe88834,f)
                line(c,q,0x74351e,2,.96*f,.36)
            top=closed((228,298),(237,289,248,278,259,277),
                      (269,277,283,290,291,297),
                      (284,302,276,299,269,301),(257,303,238,301,228,298))
            cel(c,'views',top,259.5,298,0,1,1-.13*profile)
            if surprise>.03:
                open_q=closed((655,210),(655,181,682,169,693,205),
                             (706,246,655,253,655,210))
                cel(c,'faces',open_q,674,209,0,1.22,1.03,surprise)

def headshape(a):
    u=si(a)
    return closed((-125,13),(-125,-71,-86,-110,-6,-111),
                (79,-114,120,-66,125,11),(134+5*u,56,103+5*u,90,59+5*u,98),
                (16,113,-63+6*u,106,-93,81),(-119,65,-129,42,-125,13))

def cheeks(a):
    # Joined lobes set the heart between the white cheeks. At the profile
    # the far lobe is occluded by the bill, not copied to the side.
    half=[(0,9),(6,6),(8,-17),(14,-40),(21,-51),(30,-55),(40,-49),
          (46,-37),(48,-24),(49,-5),(52,8),(55,19),(55,31),
          (54,45),(53,54),(49,65),(43,75),(35,85),(19,97),(0,104)]
    points=[]
    for s,r in [(-1,half[::-1]),(1,half[1:])]:
        for u,y in r:
            yaw=clip(a*(.97-.29*smooth(32,84,abs(a)))*(1-.91*smooth(72,106,y)*smooth(104,44,abs(a)))+s*u,-90,90)
            side=smooth(46,86,abs(yaw))
            w=135+1.8*side
            if y>27:w-=(y-27)**1.59*.014
            x=w*si(yaw)
            if abs(a)>43 and abs(x)>94:
                x+=copysign(16*smooth(43,72,abs(a))*smooth(94,132,abs(x)),x)
            points.append((x,y))
    points.extend([(points[0][0],points[0][1]),points[1]])
    q=sk.Path();q.moveTo(*points[0])
    for m,n in zip(points[1:],points[2:]):q.quadTo(*m,*lerp(m,n,.5))
    q.lineTo(*points[-1]);q.close()
    return q

def face(c,p):
    a=longi(p.look);u=si(a)
    fw=UNIT*(1+.052*abs(si(2*a)))
    with space(c,*p.head,p.pitch,fw,UNIT):
        brim(c,p,a,True)
        q=headshape(a)
        featherpaint(c,q,.24)
        with mask(c,q):
            blot(c,-86,67,77,79,0xa09086,.14)
            if abs(a)<128:
                cheek=cheeks(a if abs(a)<92 else a+copysign(62*smooth(92,128,abs(a)),a))
                line(c,cheek,0xc8b4a7,4,.36,1.3)
                china(c,cheek)
                line(c,cheek,0xfdf6e6,2.4,.57,1.14)
                fill(c,cheek,shader((0,-60),(1,102),[0x25533928,0x00fff4ea,0x05ffedd8,0x22bd7549],[0,.2,.73,1]))
                with mask(c,cheek):
                    for k in (-1,1):
                        z=a+k*37.4
                        if abs(z)>96:continue
                        x=129*si(clip(z-9*u,-65,65))
                        w=(.58+.48*co(z))*(1-smooth(80,96,abs(z)))
                        with space(c,x,30+1.8*k*u+p.eye_y*1.8,-3,w,1):
                            blush=clip(p.blush*1.12)
                            blush_q=closed((616,309),(614,284,664,281,671,304),
                                           (679,330,616,332,616,309))
                            cel(c,'photo',blush_q,644,306,11,.96,1,blush)
                    for k in (-1,1):
                        z=a+k*24
                        xx=135*si(clip(z,-90,90))
                        xx=clip(xx,-104,104) if k*a>=0 else clip(xx,-76,76)
                        if k*a<0:z*=1-.18*smooth(58,93,abs(a))
                        eye(c,xx,.5-1.1*k*u,z,p,k)
            fill(c,q,shader((0,-86),(2,-24),[0x660f0e15,0x000f0e15]))
            line(c,q,0x352727,5,.24,1.01)
        contour(c,q,0x31241e,2.85,.99)
        line(c,q,0x362924,1.65,.87,.36)
        bill(c,p)
        brim(c,p,a,False)
