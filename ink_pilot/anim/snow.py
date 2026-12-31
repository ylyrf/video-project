"""01. Blowing a photograph. A canvas flap, delayed tracks, a scarf and a wind-blown sunrise."""
from memory import *

def camp(c,t):
    cam=track(t,[(0,1.019,849,462),(1.7,1.057,808,474),(3.3,1.239,685,531),(5,1.423,591,592),(6,1.426,602,591)])
    plate(c,'snow',cam)
    atmosphere(c,t)
    op=beat(t,0,0,.9,.025,1.22,.25,1.61,.16,2.44,.83,2.93,.78,3.44,1,6,1)
    x,y,k,tilt,look=track(t,[(0,132,685,.45,1,28),(1,207,689,.43,0,26),(1.64,201,684,.44,-3,45),(2.14,273,693,.449,17,48),(2.82,307,692,.46,9,53),(3.29,322,692,.472,-5,7),(3.76,332,695,.49,-8,31),(4.39,326,701,.494,-13,57),(4.84,331,706,.49,-4,64),(5.27,392,726,.541,8,51),(5.59,454,748,.572,2,34),(6.05,561,774,.59,-11,56)])
    p=on(t,x,y,k,56,look)
    p.lean=beat(t,0,2,1.69,11,2.69,16,3.46,1,4.18,-3,4.79,10,6,6)
    p.tilt=tilt;p.blink=blink(t,2.41,3.18,4.44,5.61)
    p.open=beat(t,0,.2,2.58,.15,3.14,.78,3.7,.41,4.07,.7,4.71,.21,5.65,.86)
    p.sy*=1-.22*ramp(t,0,.3,2.59,3.3)
    p.wing=(beat(t,0,117,1.6,181,2.76,182,3.9,155,4.69,119,5.4,83),41+25*sin(4*t))
    p.scarfwind=.49+.49*op
    if t>4.79:
        u=beat(t,4.79,0,5.17,1,5.54,2,6.04,3)
        stride(p,u,3,(331,706),(561,774),19,.73)
        for i in range(3):
            if u>i+.8:snowprint(c,355+i*72,712+21*i,.58)
    under(c,p,y,.53,0x473847)
    emerge=smooth(2.02,3.44,t);letgo=smooth(3.91,5.18,t)
    if t<5.18:
        with mask(c,closed((209-355*letgo,309-94*emerge),(209+362*emerge,309-94*emerge),(505+298*emerge,698),(809,907),(252-360*letgo,887),(215-354*letgo,592))):
            draw(c,p)
    else:draw(c,p)
    # The interior flap, sewn along a fixed seam on the left.
    if t<5.6:
        u=op
        a=484-250*u-8*sin(6*t);b=698-47*u+7*sin(4*t)
        q=closed((211,323),(253+12*sin(t*6),427,406-180*u,583-29*u,a,b),(a-28,687,272,733,241,696),(213,605,221,454,211,323))
        fade=1-smooth(3.52,4.6,t)
        fill(c,q,wash('ochre',1.32),fade)
        fill(c,q,shader((211,395),(267,674),[0x97ad551c,0x4cfff090,0x7999490c]),fade);edge(c,q,2.2,0x704227,fade)
        brush(c,[(224,379),(232,451),(258,595),(a-9,b-6)],5,0xffe99e,.86*fade)
        brush(c,[(219,354),(242,483),(222,622),(277,685-17*u)],12,0x915523,.39*fade)
    if t>3.35:breath(c,*p.beak(),t-3.44,1,.76)
    powder(c,t,t*1.1+1.17*op,n=31,seed=43)
    screen(c,0xf6f0e4,1-smooth(-.13,.83,t))

def atmosphere(c,t):
    for k,(x,y,a) in enumerate([(592,462,.34),(817,521,.31),(1370,552,.29),(1536,469,.23)]):
        mist(c,x+160,y,638,123,t,k+3,a,-6,-10)
    for x,y in [(1191,467),(1229,461),(1515,507),(1447,498)]:
        steam(c,x,y,t+.01*x,.57,1,.83)
    blot(c,1084,260,312,206,0xffdea4,.27+.08*sin(.74*t))
    powder(c,t,t*1.01+4.1*smooth(12.77,15,t),n=116,seed=9,alpha=.8)
def trial(c,t):
    # Planted steps leave shallow footprints. A gust makes him backpedal.
    u=beat(t,5.68,0,6.04,.82,6.37,1.78,6.72,2.81,7.17,4.01,7.61,5.4,7.98,6)
    back=beat(t,8.07,0,8.44,1.02,8.92,2)
    look,tilt,lean,arm,sm=track(t,[(6,56,-8,4,103,.74),(7,65,-12,6,72,.71),(7.58,67,3,-4,51,.56),(7.95,49,-18,-12,-21,.8),(8.46,31,-9,-12,8,.41),(9.04,29,5,0,108,.21),(9.63,7,6,1,103,.16),(10.02,45,0,3,59,.19),(10.62,52,-3,6,-8,.29),(11,65,4,7,-2,.3),(11.58,51,-8,1,-11,.82),(12.07,46,6,7,59,.55),(12.55,59,-12,1,24,.56),(13,62,-9,-3,-18,.32)])
    p=on(t,0,0,.59,62,look)
    if t<8.07:stride(p,u,6,(480,763),(1102,813),32,.93,airtime=6)
    else:stride(p,back,2,(1102,813),(947,807),19,.57)
    p.tilt+=tilt;p.lean+=lean
    if t>=7.25:
        r=sweep(t,7.25,7.99,.35)
        # The outside foot brakes first. Spread the arms for balance in
        # one arc without adding the last running backswing to the gust.
        front=beat(t,7.25,104,7.47,79,7.86,12,8.05,-16,8.46,8)
        front=mix(front,arm,smooth(8.06,8.46,t))
        p.wing=(mix(p.wing[0],front,r),mix(p.wing[1],53+32*cos(t*3)-63*pulse(t,8,.46),r))
    p.blink=max(blink(t,6.22,9.06,9.4,11.16,12.41),ramp(t,7.69,7.91,8.34,8.59))
    p.open=sm;p.mood=.22+.71*ramp(t,8.75,9,10.2,10.69)
    p.scarfwind=beat(t,6,.89,7.83,1,8.52,.92,9.41,.06,10.23,.09,11.49,.58,13,.81)
    p.scarflift+=25*pulse(t,7.94,.54)
    p.eye_y=si(tilt*4);p.eye_x=sin(3*t)
    # His gaze leads, followed by the shoulders, then the actual lens.
    pivot=smooth(11.51,12.89,t)
    p.look=mix(p.look,41,smooth(11.53,12.61,t))
    p.yaw=mix(p.yaw,43,pivot)
    p.open=mix(p.open,.79,pivot)
    p.tilt=mix(p.tilt,-3,pivot)
    photograph(p,t,11.33,11.96,12.02,12.87,14.68,15.27,15.31,15.65)
    p.hat+=8*pulse(t,8.19,.33)
    return p
def alarm(t):
    x,y,tilt,lean,yaw,look=track(t,[(13,947,807,-9,-3,62,62),(13.8,946,807,-16,-5,62,62),(14.25,953,807,-11,1,59,55),(14.62,934,788,-21,-9,46,51),(14.88,923,807,-17,-8,45,42),(15.26,931,807,4,3,31,28),(15.8,934,807,-11,-3,28,11),(16.26,936,807,11,9,19,1),(16.68,941,807,2,7,11,-9),(17.22,943,807,14,8,17,9),(17.55,944,807,-6,-3,22,17),(18,944,807,3,1,34,41),(18.46,944,807,19,8,42,38),(19,944,807,15,3,49,42)])
    p=on(t,x,y,.59,yaw,look,lean=lean,tilt=tilt)
    p.hat+=13*pulse(t,14.73,.26)-6*pulse(t,15.16,.21)+3.5*sin(21*t)*ramp(t,15,15.35,16.2,16.83)
    p.scarfwind=beat(t,13,.81,14.38,1,16,.63,17.24,.24,18.73,.57)
    p.scarflift+=22*pulse(t,14.3,.4)
    p.open=beat(t,13,.32,14,.15,14.54,.97,15.34,.27,15.78,.54,16.33,.15,17.01,.46,17.55,.89,18.5,.11)
    p.blink=max(blink(t,13.52,17.68,18.29,18.54),ramp(t,14.37,14.53,16.67,17.02))
    p.mood=beat(t,13,-.06,14.12,-.6,14.5,1,15.1,-.52,16.74,-.61,17.35,.89,18.95,.41)
    p.wing=(beat(t,13,-18,14.51,-14,15,19,15.43,28,16,-64,16.54,-45,17.15,64,17.53,98,18.61,45),beat(t,13,39,14.64,-36,15.11,45,16.3,-38,17.28,73,18.84,67))
    p.yaw=mix(p.yaw,44,smooth(15.58,14.6,t))
    p.look=mix(p.look,43,smooth(15.43,14.6,t))
    p.camangle+=14*sin(13*t)*ramp(t,14.41,14.9,15.68,16.4)
    photograph(p,t,11.33,11.96,12.02,12.87,14.68,15.22,15.25,15.66)
    p.camlift+=32*smooth(18,18.58,t)
    if t>15.55:reach(p,0,p.upper((-9,3+122*smooth(16.53,17.17,t))),ramp(t,15.56,16.14,17.01,17.68))
    reach(p,1,(82,-29),smooth(18,18.6,t))
    scarf_over(p,beat(t,14.12,0,14.36,.3,14.61,1,15.42,.93,15.95,.98,16.6,.93,17.26,0),1-smooth(16.32,16.81,t))
    return p

SHUTTER=351/24
def looking(c,t):
    # Camera axis follows the peak. A gust lifts the sightline on release.
    cam=track(t,[(13,1.129,888,447),(13.72,1.202,929,419),
                 (14.24,1.233,975,420),(SHUTTER,1.325,1014,357)])
    with space(c):
        plate(c,'snow',cam)
        atmosphere(c,t)

@lru_cache(1)
def first_photo():
    s,c=canvas(1920,1080)
    c.scale(1920/1672,1080/941)
    looking(c,SHUTTER)
    return view_sample(c,.82,(.652,.427))

def finder(c,t):
    looking(c,t)
    pic=view_sample(c,.82,(.652,.427)) if t<SHUTTER else first_photo()
    # Over his left shoulder. Do not add a second pair of hands.
    p=on(t,31,1524,2.03,144,148,lean=6,tilt=2-7*smooth(14.2,14.64,t),camera_on=False)
    draw(c,p)
    j=smooth(14.22,SHUTTER,t)
    memory(c,978+13*sin(t*3),604+13*sin(t*4)-122*j,797+16*j,
           1.6*sin(t*5)-7*j,pic,focus=smooth(13,13.81,t))
    screen(c,0xfffaf0,pulse(t,SHUTTER,.076))

def sky(c,t):
    u=smooth(20.87,22.58,t)
    plate(c,'snow',(mix(1.9,1.37,u),mix(1180,1038,u),mix(487,426,u)),1-u)
    atmosphere(c,t)
    # reverse angle along the photographer's line of sight
    p=on(t,531,1080,1.61,140,148,lean=4,tilt=8-16*u,bag=True,camera_on=False)
    p.x-=92*u;p.y-=44*u
    draw(c,p)
    memory(c,1100-83*u,513+9*sin(3*t)+655*u,542-141*u,5*sin(3*t)*smooth(21.3,19,t)+22*u,first_photo())
    powder(c,t,t*1.36,n=36,seed=12)
    for i in range(3):mist(c,2100-(t-22.8)*(720+92*i),428+112*i,1162,328,t,i+6,.55*smooth(22.8,24,t),3,0)
def shot(c,t):
    if t<6:return camp(c,t)
    if t>=19:return sky(c,t)
    if 13<=t<=SHUTTER:return finder(c,t)
    if t<13:
        p=trial(c,t)
        cam=track(t,[(6,1.17,764,531),(7.61,1.21,945,542),(8.58,1.27,994,554),(9.97,1.326,976,560),(11.08,1.42,1001,577),(13,1.536,1035,601)])
    else:
        p=alarm(t)
        cam=track(t,[(13,2.01,1007,606),(14.54,2.09,1004,600),(14.89,2.01,977,604),(16.25,1.96,941,606),(17.44,1.9,936,608),(19,1.99,997,607)])
    plate(c,'snow',cam,smooth(12.49,13.03,t)*.92)
    atmosphere(c,t)
    for i in range(7):
        if t>5.87+.34*i:snowprint(c,523+i*92,769+i*6.6,.62,.83,6*(i%2))
    if t>=8.45:snowprint(c,1057,810,.71)
    for i in range(6):
        at=6.08+i*.339
        sparks(c,631+90*i,778+6*i,t-at,14,163,.63,seed=i,life=.47)
    for j in range(3):mist(c,1850-694*(t-7.17)-110*j,546+64*j,607,152,t,j+4,.76*ramp(t,7.22,7.67,8.34,8.88),-6,0)
    yy=mix(763,813,clip((p.x-480)/622)) if t<8.08 else 807
    under(c,p,yy,.61,0x5b5370)
    if t<13:glass(c,p,yy,.18,0x6069a9,1.92,.314)
    draw(c,p)
    if t<13:breath(c,*p.beak(),t-9.35,1,.8)
    for f in p.feet:
        u,v=p.world(f[:2])
        if yy-v<17:blot(c,u,yy+3,49,7,0xfff9ef,.6)
    powder(c,t,1.22*t+3*smooth(7.5,8.8,t)+7*smooth(14,15.65,t),n=47,seed=6)
    screen(c,0xfffafa,pulse(t,SHUTTER,.076))
