"""Render a character test plate with the same draw routine as the film."""
from render import batches,join
from travel import *

def models():
    return [
        on(.37,0,0,1,34,39,open=.95,tilt=-7,lean=-5,wing=(133,-52),feet=((-77,159,0),(154,86,-47)),camangle=-4,scarfwind=.87,shownear=True,smile=.71),
        on(.12,0,0,1,77,81,open=.14,tilt=3,wing=(102,75),feet=((-8,159,0),(84,142,-3))),
        raise_cam(on(1.42,0,0,1,43,39,open=.88,tilt=-4,feet=((-77,159,0),(76,144,-4))),1),
        on(.75,0,0,1,41,34,open=.96,tilt=4,lean=7,wing=(165,35),wsize=(1.05,.94),feet=((-181,106,61),(154,110,-35)),motion=1,scarfwind=.96,camangle=-7,camoff=9,air=.16),
        on(1.64,0,0,1,37,33,open=.96,tilt=-4,lean=-6,wing=(210,-46),wsize=(.94,.95),feet=((-20,124,-83),(150,98,-50)),toe=(1,.85),sit=.51,air=1,smile=.86,scarfwind=1),
        on(1.51,0,0,1,49,52,open=.24,tilt=-1,lean=-11,wing=(116,68),wsize=(1.15,.76),feet=((-23,116,-96),(154,92,-58)),toe=(1,.95),sit=1,smile=.5,scarfwind=.45)
    ]

def show(c):
    c.clear(0xfffbf6ec)
    fill(c,poly([(0,0),(1920,0),(1920,1540),(0,1540)]),wash('paper',3.68),.22)
    for i,p in enumerate(models()):
        row,col=divmod(i,3)
        x=320+col*640
        y=657+770*row
        h=[0,0,0,36,94,0][i]
        placed=([0,0,0,0,0,24])[i]
        p.x=x;p.y=y-153+placed-h
        p.size=.841 if i==4 else .876
        with space(c,x,y,0,1,1):
            q=closed((-187,3),(-165,-12,-104,-9,-82,-17),
                     (18,-21,131,-13,163,-6),(176,-4,199,4,177,2),
                     (163,4,135,12,85,11),(19,22,-92,15,-187,3))
            fill(c,q,tint('soot'),.12,2.3)
            blot(c,-8,1,136,17,0x4c3628,.19 if h<50 else .10)
            brush(c,[(-183,2),(-142,-2),(-48,8),(90,5)],4,0x78614a,.17)
        if h<16:
            for k,(fx,fy,a) in enumerate(p.feet):
                u,v=p.world((fx,fy))
                if not p.sit and abs(a)<17:
                    blot(c,u,v+14,62,8,0x3a2920,.33)
        draw(c,p)

def perform(t):
    # One unbroken take: the child recognises someone, waves, plants the
    # webbed feet, raises the camera and checks the result with a smile.
    yaw,look,tilt,lean=track(t,[
        (0,74,81,0,2),(.69,73,79,3,2),(1.18,56,35,-6,-3),
        (1.59,36,19,-3,-1),(2.19,32,33,-7,-5),(2.67,34,41,-8,-4),
        (3.14,34,38,-6,-4),(3.64,42,38,7,2),(4.05,46,51,18,4),
        (4.58,47,46,6,1),(5.02,43,41,-6,-2),(5.72,43,39,-2,0),
        (6.18,43,40,-3,2),(6.39,43,39,-5,-1),(6.63,44,41,-1,2),
        (7.1,43,41,5,2),(7.74,45,47,17,4),(8.19,43,43,15,4),
        (8.6,38,22,-6,-5),(9.12,42,28,-5,-3),(9.95,53,56,-3,-1)])
    p=on(t,842,834,1.095,yaw,look,tilt=tilt,lean=lean)
    p.head_dy+=6*pulse(t,4.02,.4)+3*sin(t*4.01)
    p.blink=max(blink(t,.72,3.85,4.9,6.38,7.23,8.29),ramp(t,8.59,8.78,9.04,9.26))
    p.wink=ramp(t,2.26,2.38,2.47,2.61)
    p.open=beat(t,0,.1,.69,.08,1.33,.92,2.41,.94,3.09,.8,4.01,.21,4.6,.46,
                5.18,.74,5.89,.95,6.52,.6,7.78,.2,8.65,1,9.99,.65)
    p.smile=.82
    # Look, open the elbow, wave with a small follow-through, return to
    # the flank. No instant reversals at the top or snap back to a rest cel.
    wave=sweep(t,.89,2.06,.32)-sweep(t,2.88,4.05,.30)
    salute=beat(t,0,0,1.7,0,2.05,-3,2.35,10,2.68,-6,3.02,3,3.35,0)
    lead=beat(t,0,72,.87,74,1.4,67,1.94,61,3.03,62,3.99,71,5.2,70,
                 7.09,70,8.51,72,8.99,71,9.93,72)
    p.wing=(beat(t,0,103,.78,101,1.38,114,1.99,133,2.56,134,3.12,133,3.63,113,
                  4.04,97,4.61,95,7,98,8.46,98,8.76,99,9.1,101,9.92,103),
            lead-111*wave+salute)
    # The shoulder rises first. The tip trails, the downstroke has more
    # weight and the trailing arm counterbalances the turn of the head.
    p.shoulder_delta=((0,3.3*wave),(0,-11*(sweep(t,.80,1.88)-sweep(t,2.78,3.98))))
    p.wsize=(.965,.94-.038*sin(pi*wave))
    p.scarflift=8+10*sin(t*2.88)
    p.hat+=2*sin(t*3.4)+4*pulse(t,1.06,.16)-5*pulse(t,6.5,.1)
    p.eye_x=sin(t*3.44)*.39
    p.eye_y=.68*ramp(t,3.28,3.85,4.14,4.9)+.67*ramp(t,6.7,7.67,8.2,8.54)
    p.camlift=4*sin(t*2.33)
    p.camangle+=5*sin(t*3.33)
    p.feet=((-68,159,0),(75,156,0))
    # Lower the saluting flipper alongside the cheek in a single arc.
    # Let the forearm turn a little towards us as it passes horizontal.
    down=sweep(t,2.73,4.01,.33)
    narrow=ramp(t,2.60,2.86,3.90,4.16)
    if narrow:
        arc=(mix(228,199,down)+41*sin(pi*down),mix(-271,44,down))
        p.anchor=(None,lerp(natural(p,1),arc,narrow))
    photograph(p,t,3.83,4.57,4.66,5.62,6.68,7.62,7.74,8.60)
    # Keep the wrists hanging quietly while the child turns to smile. The
    # little response of the upper body must not send either tip back up.
    if t>=7.62:
        hang=sweep(t,7.62,8.83,.40)
        pts=[]
        for k,home in enumerate(((-128,43),(180,44))):
            f=1-p.reachweight[k]
            start=shutter_grip(p,k)
            if k:
                start=(175,27)
                end=add(home,(3*hang,2*hang))
                fall=sweep(t,7.67,8.60,.33)
                pos=lerp(start,end,fall)
                pos=lerp(shutter_grip(p,k),pos,sweep(t,7.62,8.10,.37))
            else:
                pos=lerp(start,add(home,(-4*hang,2*hang)),f)
                pos=add(pos,(0,10*sin(pi*f)))
            pts.append(pos)
        p.anchor=tuple(pts)
    return p

def shot(c,t):
    c.clear(0xfffdf7eb)
    fill(c,poly([(0,0),(1673,0),(1673,943),(0,943)]),wash('paper',2.96),.27)
    p=perform(t)
    blot(c,842,834,269,24,0x533521,.18)
    blot(c,820,836,190,12,0x352820,.15)
    for x,y,r in p.feet:blot(c,*p.world((x,y+18)),65,10,0x34201b,.41)
    draw(c,p)

def preview(workers=3):
    jobs=[(0,'review','shot',a,a+48,1920,1080,1.3,'character') for a in range(0,240,48)]
    files=batches(jobs,workers)
    join(files,None,ROOT/'qa/小企鹅_挥手与拍照_顺势落手.mp4',15,11000,'fast')

def plate_test():
    (ROOT/'qa').mkdir(exist_ok=True)
    s,c=canvas(1920,1540)
    show(c)
    save(s,'qa/小企鹅_肩背与动作试绘.png')

if __name__=='__main__':
    import sys
    plate_test()
    if '--motion' in sys.argv:preview()
