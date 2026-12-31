"""Paint library for the travelling penguin.

All eight source sheets stay byte-for-byte as supplied. Paths and registration
points are specified in their native 1344 x 756 coordinate system. They are
used for the pigments, individual optical/mechanical parts and costume.
"""
from paint import *

SHEETS=('views','faces','step','photo','seat','slide','run','leap')

def cel(c,name,q,x,y,a=0,sx=1,sy=None,amount=1):
    """Paint only the specified region onto an independently posed part."""
    if amount<.002:return
    with space(c,0,0,a,sx,sy):
        c.translate(-x,-y)
        with mask(c,q):
            c.drawImage(load('penguin_'+name),0,0,SAMP,sk.Paint(Alphaf=clip(amount)))

# Mirror small swatches in object space. Dark flipper and down have slightly
# different granulation. Highlights and shadow move with the articulated parts.
@lru_cache(None)
def tint(name):
    src,x,y,w,h,mag,ang={
     'snow':('views',210,536,94,47,1.44,17),
     'pearl':('step',668,289,72,41,1.24,-26),
     'soot':('views',621,270,53,56,1.37,25),
     'wing':('photo',573,413,58,39,1.46,-16),
     'rust':('views',1045,497,23,24,1.73,-17),
     'vermilion':('views',235,383,63,23,1.19,-6),
     'sun':('views',1056,136,26,73,1.31,19),
     'wheat':('photo',519,143,31,34,1.77,-13),
     'tangerine':('step',812,556,19,25,1.72,33),
    }[name]
    img=segment(load('penguin_'+src),x,y,w,h)
    matrix=sk.Matrix.Scale(mag,mag)
    matrix.postRotate(ang)
    matrix.postTranslate(-w*.5,-h*.5)
    return img.makeShader(sk.TileMode.kMirror,sk.TileMode.kMirror,SAMP,matrix)

def contour(c,q,color=0x432d22,w=3.8,amount=1):
    # A light broken boundary plus ink caught in paper fibres, not a uniform keyline.
    line(c,q,color,w*1.6,.19*amount,1.74)
    line(c,q,color,w*.8,.48*amount,1.15)
    line(c,q,color,w*.48,.17*amount,.63)

def rim(c,pts,w=3.5,col=0x332722,amount=.69):
    brush(c,pts,w,col,amount,.4)
    p=path(pts[0],(*pts[1],*pts[2],*pts[3]))
    line(c,p,col,w*.44,amount*.52,1.59)

def featherpaint(c,q,lum=.21):
    fill(c,q,tint('soot'))
    fill(c,q,wash('ink',.64),.18)
    with mask(c,q):
        b=q.getBounds()
        fill(c,q,shader((b.centerX(),b.top()),(b.centerX()-22,b.bottom()),
              [0x61322b29,0x20201b21,0x08816c5e,0x47736861],[0,.47,.61,1]))
        blot(c,b.left()+b.width()*.35,b.top()+b.height()*.92,b.width()*.41,b.height()*.43,0xf2e0d0,lum*.66)

def china(c,q):
    fill(c,q,tint('snow'))
    fill(c,q,tint('pearl'),.23)
    line(c,q,0xfce3cb,6,.24,2.17)

def backwash(c,q,weight=1):
    """Continuous feather pigment from the back through the upper wing."""
    fill(c,q,tint('soot'),weight)
    fill(c,q,shader((-111,-96),(-165,86),[0x95282726,0x712b2829,0x193b3733]),weight)
