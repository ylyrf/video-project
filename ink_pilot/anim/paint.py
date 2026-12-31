"""Watercolour scene drawing primitives. Coordinates follow the background layout."""
from pathlib import Path
from math import *
from functools import lru_cache
from contextlib import contextmanager
import skia as sk
import numpy as np
import cv2
import os
cv2.setNumThreads(1)
ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/'art'
SAMP=sk.SamplingOptions(sk.FilterMode.kLinear)
LIN=sk.SamplingOptions(sk.FilterMode.kLinear)
HQ=sk.SamplingOptions(sk.CubicResampler.Mitchell())
def clip(x,a=0,b=1):return min(b,max(a,x))
def mix(a,b,f):return a+(b-a)*f
def ease(f):
    f=clip(f);return f*f*(3-2*f)
def smooth(a,b,x):return ease((x-a)/(b-a))
def ramp(t,a,b,c,d):return smooth(a,b,t)*smooth(d,c,t)
def pulse(t,c,w):return exp(-((t-c)/w)**2)
def rad(a):return a*pi/180
def co(a):return cos(rad(a))
def si(a):return sin(rad(a))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b,a[1]*b)
def turn(pt,a):
    c=co(a);s=si(a)
    return (pt[0]*c-pt[1]*s,pt[0]*s+pt[1]*c)
def lerp(a,b,q):return (mix(a[0],b[0],q),mix(a[1],b[1],q))
def keys(t,rows,smoothness=1):
    if t<=rows[0][0]:return rows[0][1]
    for (a,u),(b,v) in zip(rows,rows[1:]):
        if t<=b:
            q=(t-a)/(b-a)
            return mix(u,v,mix(q,ease(q),smoothness))
    return rows[-1][1]
def curve(t,rows):
    # monotone cubic Hermite, no overshoots at extrema
    if t<=rows[0][0]:return rows[0][1]
    def slope(i):
        j=max(0,i-1);k=min(len(rows)-1,i+1)
        if j==i or k==i:return 0.
        a=(rows[i][1]-rows[j][1])/(rows[i][0]-rows[j][0])
        b=(rows[k][1]-rows[i][1])/(rows[k][0]-rows[i][0])
        return 0 if a*b<=0 else 2*a*b/(a+b)
    for i,((a,u),(b,v)) in enumerate(zip(rows,rows[1:])):
        if t<=b:
            q=(t-a)/(b-a)
            return mix(u,v,ease(q))+(b-a)*q*(1-q)*((1-q)*slope(i)-q*slope(i+1))
    return rows[-1][1]
@lru_cache(None)
def load(name):
    return sk.Image.open(str(ART/(name+'.png'))).makeRasterImage().withDefaultMipmaps()
def segment(img,x,y,w,h):
    return img.makeSubset(sk.IRect.MakeXYWH(x,y,w,h)).makeRasterImage().withDefaultMipmaps()
def bitmap(a):
    return sk.Image.fromarray(np.ascontiguousarray(a),colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
@lru_cache(None)
def leaf(name):
    # Alpha response for the overlapping ink branches in the multiplane composite.
    a=load(name).toarray(colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType).copy()
    u=np.clip((a[:,:,3].astype('f')-137)/105,0,1)
    a[:,:,3]=np.uint8(u*u*(3-2*u)*255)
    return bitmap(a).withDefaultMipmaps()
@lru_cache(None)
def parts(name):
    a={'pack':(716,48,517,567),'back':(62,58,530,558),'cam':(735,688,466,410),'front':(83,698,495,386)}[name]
    return segment(load('kit'),*a)
@lru_cache(None)
def pigment(name):
    i=['ink','paper','red','ochre','soft','hide'].index(name)
    return segment(load('materials'),(i%2)*627+12,(i//2)*418+13,600,390)
@lru_cache(120)
def wash(name,sc=.78,dx=0,dy=0):
    return (pigment(name),sc,dx,dy)
def alpha(col,opacity=1):return int(clip(opacity)*255+.5)<<24|col
def shader(a,b,colors,loc=None):
    return sk.GradientShader.MakeLinear([a,b],colors,loc)
def radial(a,r,colors,loc=None):
    return sk.GradientShader.MakeRadial(a,r,colors,loc)
def ink(col,amt=1,w=0,rough=0):
    if isinstance(col,int):q=sk.Paint(AntiAlias=True,Color=alpha(col,amt))
    else:q=sk.Paint(AntiAlias=True,Shader=col,Alphaf=clip(amt))
    if w>0:
        q.setStyle(sk.Paint.kStroke_Style)
        q.setStrokeWidth(w)
        q.setStrokeCap(sk.Paint.kRound_Cap)
        q.setStrokeJoin(sk.Paint.kRound_Join)
    if rough:q.setPathEffect(sk.DiscretePathEffect.Make(max(1.45,rough*2.1),rough,753))
    return q
def path(p,*nodes,seal=False):
    q=sk.Path();q.moveTo(*p)
    for n in nodes:
        if len(n)==2:q.lineTo(*n)
        elif len(n)==4:q.quadTo(*n)
        elif len(n)==6:q.cubicTo(*n)
    if seal:q.close()
    return q
def closed(p,*nodes):return path(p,*nodes,seal=True)
def ell(x,y,w,h):return sk.Path.Oval(sk.Rect.MakeLTRB(x-w,y-h,x+w,y+h))
def poly(d,close=True):
    q=sk.Path();q.addPoly(d,close);return q
def fill(c,p,col,a=1,rough=0):
    if not a>0:return
    if isinstance(col,tuple):
        img,sc,dx,dy=col
        r=p.getBounds()
        sc=max(sc,(r.width()+5)/600,(r.height()+5)/390)
        x=clip(dx,r.right()+1-300*sc,r.left()-1+300*sc)
        y=clip(dy,r.bottom()+1-195*sc,r.top()-1+195*sc)
        with mask(c,p):
            stamp(c,img,x,y,sc*600,sc*390,a)
    else:c.drawPath(p,ink(col,a,0,rough))
def line(c,p,col,w=1,a=1,rough=0):
    if w>0 and a>0:c.drawPath(p,ink(col,a,w,rough))
def edge(c,p,w=2.9,col=0x43312c,a=.9):
    line(c,p,col,w*1.5,.17*a,1.3)
    line(c,p,col,w*.94,.73*a,.85)
    line(c,p,col,w*.44,.38*a,.45)
def blot(c,x,y,u,v,col,a=1,rot=0):
    if a<=0 or v<.01 or u<.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(u,v)
    c.drawCircle(0,0,1.06,ink(radial((0,0),1,[alpha(col,a),alpha(col,a*.6),alpha(col,0)],[0,.55,1])))
    c.restore()
@contextmanager
def space(c,x=0,y=0,ang=0,sx=1,sy=None):
    c.save();c.translate(x,y)
    if ang:c.rotate(ang)
    if sy is None:sy=sx
    if sx!=1 or sy!=1:c.scale(sx,sy)
    try:yield
    finally:c.restore()
@contextmanager
def mask(c,p):
    c.save();c.clipPath(p,True)
    try:yield
    finally:c.restore()
def stamp(c,img,x,y,w,h=None,a=1,samp=SAMP):
    if h is None:h=w*img.height()/img.width()
    q=sk.Paint(Alphaf=clip(a),AntiAlias=True)
    c.drawImageRect(img,sk.Rect.MakeXYWH(x-w/2,y-h/2,w,h),samp,q)
def canvas(w,h):
    s=sk.Surface(w,h)
    return s,s.getCanvas()
def pixels(s):
    return s.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
def save(s,p):
    s.makeImageSnapshot().save(str(ROOT/p),sk.kPNG,100)
def arcpts(a,b,c,d,n=20):
    points=[]
    for i in range(n+1):
        t=i/n;u=1-t
        points.append(tuple(u*u*u*a[j]+3*t*u*u*b[j]+3*t*t*u*c[j]+t*t*t*d[j] for j in (0,1)))
    return points
def stroke(c,points,widths,colour,a=1,rough=.25):
    # Calligraphic varying-width stroke. Round joins from local curve normals.
    up=[];dn=[]
    for i,(x,y) in enumerate(points):
        dx,dy=sub(points[min(i+1,len(points)-1)],points[max(0,i-1)])
        w=widths[i]*.5/max(.001,hypot(dx,dy))
        up.append((x+dy*w,y-dx*w));dn.append((x-dy*w,y+dx*w))
    fill(c,poly(up+dn[::-1]),colour,a,rough)
def brush(c,coords,w,colour,a=1,taper=.6):
    n=20;ps=arcpts(*coords,n)
    stroke(c,ps,[w*(sin(pi*i/n)**taper) for i in range(n+1)],colour,a,min(.6,w*.12))
