"""Registration of the user's shoulder paintings.

Each plate covers the contour from the mantle to the tip and back into
the same feathers. The boundaries through the back are *inside* black
watercolour; there is no closed stroke around the scapula. The free
part of a flipper still has a fully opaque ink edge.
"""
from swatch import *

# Origin, painted outer edge (4 cubics) and a return through the body.
# The seventh point on an edge is the distal contact point.
PANELS={
'photo':((590,419),
  ((551,439),(560,409),(592,393),(628,384),
   (693,366),(760,295),(774,314),(786,329),(722,438),(664,456),
   (645,464),(626,468),(611,463)),
  ((596,480,570,506,537,517),(538,492,545,462,551,439))),
'views':((650,414),
  ((594,417),(610,394),(651,383),(676,402),
   (718,432),(680,534),(637,550),(614,558),(628,522),(621,491),
   (617,473),(618,444),(627,426)),
  ((614,441,605,461,583,467),(585,453,589,432,594,417))),
'step':((644,399),
  ((646,381),(691,382),(696,399),(675,437),
   (650,475),(572,523),(558,513),(543,503),(580,422),(602,403),
   (614,393),(631,387),(646,381)),
  ()),
'run':((637,381),
  ((643,411),(622,425),(597,430),(566,431),
   (494,428),(466,460),(462,440),(463,412),(511,378),(566,365),
   (592,360),(611,349),(631,345)),
  ((652,346,670,359,660,390),(655,407,636,457,570,474),
   (584,455,599,437,619,424),(631,418,641,412,643,411))),
'leap':((611,347),
  ((606,386),(572,377),(544,358),(529,336),
   (511,312),(502,292),(505,286),(512,268),(553,299),(575,307),
   (594,316),(613,318),(619,326)),
  ((636,342,634,410,576,449),(582,418,593,392,606,386))),
'seat':((753,433),
  ((733,429),(743,396),(771,400),(780,430),
   (795,485),(744,563),(706,560),(691,557),(718,542),(724,511),
   (730,486),(727,453),(733,429)),
  ()),
'slide':((648,465),
  ((555,423),(579,406),(637,386),(672,417),
   (722,461),(690,577),(798,640),(842,677),(731,672),(683,637),
   (604,580),(595,545),(604,473)),
  ((580,499,553,488,494,440),(508,437,530,426,555,423))),
}
def affinity(p,a,n,l):
    if n or not p.bag or p.yaw>110:return None
    # Only use a painting for its intended action. A hand is never drawn
    # in two positions when it changes its use or turns a corner.
    if p.bearing[0]:
        f=smooth(.43,.95,p.contact)*ramp(l,100,147,243,310)
        return ('slide',f) if f>.01 else None
    if p.shotlift>.35:
        f=smooth(.43,.84,p.shotlift)*smooth(82,54,p.yaw)*ramp(a,-72,-48,-11,16)
        return ('photo',f) if f>.01 else None
    if p.reachweight[0]>=.45:return None
    face=ramp(p.yaw,7,28,94,109)
    drape=1-smooth(.012,.45,p.reachweight[0])
    tests=[
        ('views',ramp(a,70,92,104,121)*ramp(l,98,132,188,209)),
        ('step',ramp(a,111,125,139,151)*(1-p.sit)*ramp(l,108,130,186,220)),
        ('run',ramp(a,138,155,171,192)),
        ('leap',ramp(a,175,203,223,241)*ramp(l,92,128,188,218)),
        ('seat',ramp(a,95,110,131,148)*p.sit),
    ]
    (tag,f),(_,runner)=sorted(tests,key=lambda item:-item[1])[:2]
    # Return to the continuous drawn contour before the accent changes.
    # The two materials can no longer swap in a single exposure.
    f*=face*drape*smooth(0,.25,f-runner)
    return (tag,f) if f>.001 else None

def registration(panel,ft):
    name,amt=panel
    o,edge,tail=PANELS[name]
    v=sub(edge[6],o)
    angle=degrees(atan2(ft[1],ft[0])-atan2(v[1],v[0]))
    span=hypot(*ft)/hypot(*v)
    guide=[mul(turn(sub(x,o),angle),span) for x in edge]
    return [name,amt,o,edge,tail,angle,span,guide]

def paint_panel(c,p,native,solid):
    name,amount,origin,v,tail,angle,span,_=native
    def arc(i):return (*v[i+1],*v[i+2],*v[i+3])
    q=closed(v[0],arc(0),arc(3),arc(6),arc(9),*tail)
    # The portion inside the coat shares its texture with the flank,
    # without an edge along the registration boundary. Only the tip is
    # kept at full opacity near the rim.
    with mask(c,solid):
        with space(c,0,0,angle,span):
            c.translate(-origin[0],-origin[1])
            bounds=q.getBounds().makeOutset(3,3)
            c.saveLayer(bounds,sk.Paint(Alphaf=amount))
            with mask(c,q):
                c.drawImage(load('penguin_'+name),0,0,SAMP)
            soft=.81 if name in ('step','seat') else .40
            if name=='slide':soft=.51
            fade=radial(origin,64,[0x00ffffff,alpha(0xffffff,1-soft),0xffffffff],[0,.63,1])
            c.drawRect(bounds,sk.Paint(Shader=fade,BlendMode=sk.BlendMode.kDstIn))
            c.restore()
