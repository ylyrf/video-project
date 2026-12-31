"""Regression checks on the actual 24 fps performance and the decoded test.
Run after anim/review.py --motion. Never use interpolated frames as evidence.
"""
from review import perform, fingertip, shutter_grip, over_chest, camera_pose, ROOT
from math import dist
import cv2
import numpy as np

def controls():
    poses=[perform(i/24) for i in range(240)]
    tips=np.array([[p.world(fingertip(p,k)) for k in (0,1)] for p in poses])
    body=np.array([p.world(camera_pose(p)[0]) for p in poses])
    dx=np.linalg.norm(np.diff(tips,axis=0),axis=-1)
    dd=np.linalg.norm(np.diff(tips,n=2,axis=0),axis=-1)
    dc=np.linalg.norm(np.diff(body,axis=0),axis=-1)
    print('tip speed [near,far] px/frame',dx.max(axis=0).round(2),
          'change in velocity px/frame^2',dd.max(axis=0).round(2))
    print('wave up, wave down, pickup, release', np.round([
        dx[:48,1].max(),dx[69:96,1].max(),dx[91:111,0].max(),dx[184:209,0].max()],2))
    assert dx[:,0].max()<21 and dx[:,1].max()<27 and dd.max()<6 and dc.max()<20
    # The far flipper drops down one side. No bounce at the horizontal
    # crossing, and no alternating reach after the shoulder has settled.
    for a,b in [(66,96),(160,239)]:
        fall=np.diff(tips[a:b+1,1,1])
        print('largest reverse step during descent',a,b,round(max(0,-min(fall)),2))
        assert min(fall)>-.75
    assert np.ptp(tips[209:,1,0])<2 and np.ptp(tips[209:,0,0])<2
    assert np.diff(tips[185:213,0,0]).max()<.5
    for i,p in enumerate(poses):
        if p.shutter:assert not over_chest(p),i
        if p.shotlift>0:
            assert p.reachweight==(1,1),i
            assert max(dist(fingertip(p,k),shutter_grip(p,k)) for k in (0,1))<.001,i
    return poses

def contacts():
    """Check the actual shot controls in world coordinates before framing."""
    import action, venice, boreal, lake
    from travel import tip, lerp
    fixed=[(0,10.25,13.07,(807,534)),(1,10.22,12.77,(884,514)),
           (0,14.44,15.90,(1192,535)),(1,13.99,15.97,(1390,496))]
    n=0
    for hand,start,stop,point in fixed:
        for i in range(720):
            t=i/24
            if start<=t<=stop:
                coord=tip(action.pose(t),hand)
                assert dist(coord,point)<.005,('rock',i,hand,coord,point)
                n+=1
    print('stationary contacts on ledges',n)
    n=0
    for i in range(26*24):
        t=i/24
        if venice.grip_time(t)<1:continue
        p=venice.aboard(t)
        butt,blade,_=venice.stroke_axis(t)
        for k,s in enumerate((.29,.024)):
            target=lerp(butt,blade,s)
            assert dist(tip(p,k),target)<.005,('paddle',i,k)
        n+=1
    print('frames with both hands locked to the oar',n)
    for name,pose,a,b in [('mountain',action.pose,24,30),
        ('boreal',lambda t:boreal.spin(t)[0],1,6),
        ('lake',lambda t:lake.rest(t)[0],10,14)]:
        checked=0
        for i in range(a*24,b*24):
            p=pose(i/24)
            if p.shotlift<=0:continue
            assert not over_chest(p),(name,i)
            for k in (0,1):
                assert dist(fingertip(p,k),shutter_grip(p,k))<.005,(name,i,k)
            checked+=1
        assert checked>20,name
        print('two-handed camera grip',name,checked)

def video(path):
    cap=cv2.VideoCapture(str(path))
    assert cap.isOpened() and cap.get(cv2.CAP_PROP_FPS)==24
    edges=[]
    points={}
    diffs=[]
    prev=None
    while True:
        ok,bgr=cap.read()
        if not ok:break
        assert bgr.shape==(1080,1920,3)
        # The upper outer edge used to protrude for four frames at the
        # very beginning AND end of the lift, even though the tips moved.
        col=np.nonzero(bgr[518:607,1054:1322,1]<130)[1]
        edges.append(int(col.max()) if col.size else -1)
        # Follow the five outer columns of the visible wing, separately
        # from the mathematical target. Crop below the swinging hat.
        i=len(edges)-1
        if 66<=i<=96 or 160<=i<=239:
            y0=398 if i<76 else (456 if i<176 else 510)
            y,x=np.where(bgr[y0:806,1123:1440,1]<115)
            assert len(x)>0,i
            tipx=x.max()
            points[i]=(int(tipx),float(y[x>=tipx-4].mean())+y0)
        a=bgr[488:753,672:1190,1].copy()
        if prev is not None:diffs.append(cv2.absdiff(prev,a).mean())
        prev=a
    cap.release()
    assert len(edges)==240
    for a,b in [(66,96),(160,239)]:
        screen=np.array([points[i] for i in range(a,b+1)])
        d=np.diff(screen,axis=0)
        apex=int(np.argmax(screen[:,0]))
        # A single outward bow, followed by a return with no second bow.
        # Compression and antialiasing can move the threshold by a pixel.
        assert np.all(d[:apex,0]>=-2) and np.all(d[apex:,0]<=2),(a,apex)
        assert d[:,1].min()>-3.5 and d[:,1].max()<25,(a,d[:,1].min(),d[:,1].max())
        assert screen[-1,1]-screen[0,1]>240
        print('decoded descent',a,b,'horizontal apex',a+apex,'max rise',
              round(max(0,-d[:,1].min()),2))
    for a,b in [(92,100),(192,201)]:
        print('edge, start',a,edges[a:b])
        assert max(abs(np.diff(edges[a:b])))<=12
    print('decoded',len(edges),'largest adjacent mean delta in shoulder ROI',
          round(max(diffs),2),'at',int(np.argmax(diffs)))
    return np.array(diffs)

if __name__=='__main__':
    import sys
    controls()
    contacts()
    video(sys.argv[1] if len(sys.argv)>1 else ROOT/'qa/小企鹅_挥手与拍照_顺势落手.mp4')
