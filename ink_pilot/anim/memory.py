"""The two pictures of the wind. Scene 1, 14 and 16 share the scarf gesture and camera."""
from travel import *

def scarf_over(p,up,cover=1):
    # A travelling fold turns over progressively. The knitted tail is caught between the
    # cheek and the near flipper only after it has wrapped across the beak.
    p.tail_len=1-smooth(0,.41,up)
    if up<.003:return
    def fold(c,p):
        q=clip(up);front=clip(cover)
        a=add(p.neck,(-107,0));b=lerp(add(p.neck,(-237,-34)),p.upper((-144,19)),q)
        mid=lerp(add(p.neck,(-376,-68)),p.upper((31,-10-22*front)),q)
        v=lerp(add(a,(-314,-54)),p.upper((227,6-23*front)),q)
        v=add(v,(15*sin(p.t*8),-138*sin(pi*q)+20*sin(p.t*9)))
        shoulder=add(a,(-54,5))
        coords=arcpts(a,shoulder,add(b,(-38,28)),b,14)+arcpts(b,add(b,(42*q,-43)),mid,v,32)[1:]
        pts=[];ww=[]
        for i,(x,y) in enumerate(coords):
            u=i/(len(coords)-1)
            pts.append((x,y+u*13*sin(p.t*7-u*10)))
            ww.append((43+22*sin(pi*u))*(1-.96*smooth(.76,1,u)))
        op=smooth(0,.31,q)
        stroke(c,pts,[i+4 for i in ww],0x912a20,.8*op,.7)
        stroke(c,pts,ww,wash('red',1.06),op,.6)
        for sign,col in [(-1,0xffb38b),(1,0x9e2119)]:
            line(c,poly([(x,y+sign*r*.36) for (x,y),r in zip(pts[9:],ww[9:])],False),col,2.7,.76*op,.42)
    p.after_body=fold

def roundbox(x,y,w,h,r):
    p=sk.Path();p.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r)
    return p

def view_sample(c,scale=.88,at=(.5,.5)):
    """Live still from the current film surface, before the actor is painted.
    The screen has its own aspect, with no stretch and no substitute scenery."""
    image=c.getSurface().makeImageSnapshot()
    ww,hh=image.width(),image.height()
    h=min(round(hh*scale),int(ww*257/407))
    w=round(h*407/257)
    x=round(clip(ww*at[0]-.5*w,0,ww-w))
    y=round(clip(hh*at[1]-.5*h,0,hh-h))
    return segment(image,x,y,w,h)
def memory(c,x,y,w,angle,picture,light=0,focus=0):
    with space(c,x,y,angle,w/580):
        for k in (-1,1):
            lug=roundbox(k*291-12,-138,24,40,8)
            fill(c,lug,wash('hide',.51));edge(c,lug,4)
            line(c,path((k*293,-115),(k*343,75,k*319,218,k*235,313)),0x663b2a,13,.9,1.6)
            line(c,path((k*296,-115),(k*335,75,k*316,218,k*235,313)),0xb07a4d,4,.9,.6)
        dial=roundbox(117,-226,86,48,14)
        fill(c,dial,wash('soft',.54));edge(c,dial,3.7)
        for j in range(8):line(c,path((127+j*9,-216),(127+j*9,-202)),0x6e625e,2.9,.71)
        b=roundbox(-290,-200,580,386,32)
        fill(c,b,wash('soft',1.14));edge(c,b,6.3)
        base=roundbox(-291,-139,582,305,22)
        fill(c,base,wash('ink',1.18));edge(c,base,4.3)
        line(c,path((-272,-188),(-24,-190),(242,-188)),0xffeed7,6,.86,1)
        border=roundbox(-257,-129,435,288,11)
        fill(c,border,0x312a27);edge(c,border,4,0xf4e8d1)
        viewport=roundbox(-243,-113,407,257,4)
        with mask(c,viewport):
            stamp(c,picture,-39.5,15.5,max(408.5,258*picture.width()/picture.height()))
            fill(c,poly([(-210,151),(-42,-125),(-4,-125),(-166,151)]),0xfffcf7,.22)
            fill(c,poly([(-159,151),(8,-125),(24,-125),(-143,151)]),0xfffcf7,.16)
            if focus:
                # Slightly converging focus brackets, aligned with the lens centre.
                for i in (-1,1):
                    for j in (-1,1):
                        with space(c,-39.5,15.5,0,i,j):
                            u=47+15*(1-focus);v=.71*u
                            tick=path((u-16,v),(u,v),(u,v-15))
                            line(c,tick,0x533629,4,.36,1)
                            line(c,tick,0xfffcf1,2.5,.93,.6)
            if light:screen(c,0xfffdf2,light)
        edge(c,viewport,3.4,0x301a15)
        eye=roundbox(-229,-184,117,38,7)
        fill(c,eye,wash('ink',.58));edge(c,eye,2.2)
        fill(c,roundbox(-213,-177,84,23,4),0x323842)
        brush(c,[(-208,-156),(-190,-174),(-157,-177),(-150,-172)],4,0xfffaf2,.8)
        for u,v,r in [(229,-67,23),(231,35,33),(210,111,11),(252,111,11)]:
            fill(c,ell(u,v,r,r),wash('soft',.46));edge(c,ell(u,v,r,r),4)
            fill(c,ell(u,v,r*.68,r*.68),wash('ink',.66))
            fill(c,ell(u-r*.27,v-r*.27,r*.21,r*.18),0xffedd2,.9)
        # hands holding the camera from below
        for k in (-1,1):
            with space(c,k*274,166,17*k,k*1.08,1.08):
                hand=closed((0,301),(-61,134,-94,10,-48,-72),(-28,-101,2,-79,23,-37),(63,14,87,166,90,250))
                fill(c,hand,wash('ink',1.11));edge(c,hand,4.7,0x31241c)
                brush(c,[(-51,-68),(-83,-5),(-54,137),(-19,214)],5.8,0xffdbb9,.53)
