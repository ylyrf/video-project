"""Inspect the delivered MP4s, their timestamps and sound. Decode every frame.
No images or sound files outside the current edit are needed.
"""
from feature import SCENES,ROOT,MOVIE,FPS,LENGTHS,chapters
from pathlib import Path
import argparse,json,subprocess,hashlib,re,sys
import numpy as np
import cv2

PILOT='小企鹅的环球旅行日记_张家界样片.mp4'
def probe(f,*args):
    cmd=['ffprobe','-loglevel','error','-of','json',*args,str(f)]
    return json.loads(subprocess.check_output(cmd,encoding='utf-8'))
def spans(frames,min_length=1):
    spans=[]
    for index in frames:
        if spans and index==spans[-1][1]+1:spans[-1][1]=index
        else:spans.append([index,index])
    return [span for span in spans if span[1]-span[0]+1>=min_length]
def verify(f,pilot,folder,contact=True):
    print('Testing',f,flush=True)
    ids=[13] if pilot else range(1,17)
    seconds=sum(LENGTHS[j-1] for j in ids)
    total=seconds*FPS
    info=probe(f,'-show_streams','-show_format','-show_chapters')
    v,=[s for s in info['streams'] if s['codec_type']=='video']
    a,=[s for s in info['streams'] if s['codec_type']=='audio']
    assert [v['codec_name'],v['profile'],v['width'],v['height'],v['avg_frame_rate'],v['pix_fmt'],v['color_space']]==['h264','High',1920,1080,'24/1','yuv420p','bt709']
    assert [a['codec_name'],int(a['sample_rate']),a['channels']]==['aac',48000,2]
    assert all(s['codec_type']!='subtitle' for s in info['streams'])
    assert int(v['nb_frames'])==total
    assert all(abs(float(s['duration'])-seconds)<.001 for s in (v,a,info['format']))
    if not pilot:
        labels=[(float(ch['start_time']),float(ch['end_time']),ch['tags']['title']) for ch in info['chapters']]
        assert labels==list(chapters()),labels
    pts=probe(f,'-select_streams','v:0','-show_entries','packet=pts_time,flags','-show_packets')['packets']
    pts=sorted((float(p['pts_time']),'K' in p['flags']) for p in pts)
    assert len(pts)==total
    err=max(abs(t-i/FPS) for i,(t,k) in enumerate(pts))
    assert err<.000002,err
    if not pilot:assert all(pts[start*FPS][1] for start,_,_ in chapters())
    shots={};samples={};frame=0
    for j in ids:
        start=frame
        for length in SCENES[j-1][2]:
            shots[frame]=j;frame+=length*FPS
        for k in range(12):
            n=start+round((k+.48)*(frame-start)/12)
            samples[n]=(j,k)
    assert total==frame
    # Crop-free reduced frames, in display order. The full-resolution decoder
    # and the audio decoder abort on any corrupted packet.
    folder.mkdir(exist_ok=True,parents=True)
    prefix='pilot' if pilot else 'feature'
    cmd=['ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-threads','3','-i',str(f),
        '-map','0:v:0','-an','-vf','scale=352:198:flags=area:in_color_matrix=bt709,format=bgr24',
        '-fps_mode','passthrough','-threads','1','-f','rawvideo','pipe:1',
        '-map','0:a:0','-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-']
    previous=None;change=[];luma=[];stuck=[];dark=[];white=[]
    log=folder/(prefix+'-decode.txt')
    with log.open('wb') as errfile:
        p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=errfile)
        try:
            for i in range(total):
                raw=p.stdout.read(352*198*3)
                if len(raw)!=352*198*3:raise ValueError('Short frame '+str(i))
                arr=np.frombuffer(raw,'u1').reshape((198,352,3))
                gray=cv2.cvtColor(arr,cv2.COLOR_BGR2GRAY)
                m=float(gray.mean());luma.append(m)
                if gray.max()<=30 or m<15:dark.append(i)
                if m>252:white.append(i)
                if previous is not None:
                    diff=cv2.absdiff(previous,gray)
                    mad=float(diff.mean())
                    if diff.max()<2 or mad<.004:stuck.append(i)
                    if i not in shots:change.append((round(mad,3),i))
                previous=gray
                if contact and i in samples:
                    j,k=samples[i];row,col=divmod(k,4)
                    if k==0:sheet=np.zeros((594,1408,3),'u1')
                    sheet[row*198:row*198+198,col*352:col*352+352]=arr
                    if k==11:cv2.imencode('.png',sheet)[1].tofile(folder/(prefix+'-%02d.png'%j))
                if i%(24*60)==0:print(i,'/',total,flush=True)
            assert not p.stdout.read(1),'Additional frame'
            assert p.wait()==0,log
        finally:
            p.stdout.close()
            if p.poll() is None:p.kill();p.wait()
    report=log.read_text(encoding='utf8',errors='replace')
    loud=float(re.findall(r'I:\s+([-+.\d]+) LUFS',report)[-1])
    peak=float(re.findall(r'Peak:\s+([-+.\d]+) dBFS',report)[-1])
    data={'video':f.name,'bytes':f.stat().st_size,'duration':seconds,'decoded_frames':total,
          'width':v['width'],'height':v['height'],'fps':FPS,'codec':'H.264 High / BT.709',
          'audio':'AAC 48 kHz 2.0','chapters':len(info['chapters']),'shots':len(shots),
          'pts_max_error_s':round(err,8),'loudness_LUFS':loud,'true_peak_dbTP':peak,
          'low_motion_ranges':spans(stuck,4),'dark_ranges':spans(dark),'white_ranges':spans(white),
          'largest_noncut_changes':sorted(change,reverse=True)[:14],
          'sha256':None}
    with f.open('rb') as file:data['sha256']=hashlib.file_digest(file,'sha256').hexdigest()
    print(json.dumps(data,ensure_ascii=False),flush=True)
    (folder/(prefix+'-checks.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    assert -22<loud<-13 and peak<-.4
    assert not [x for x in dark if x<total-24] and not spans(white,3)
    assert not [s for s in spans(stuck,7) if s[0]<total-24]
    return data
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,default=ROOT/'out')
    parser.add_argument('--qa',type=Path,default=ROOT/'qa'/'checks')
    parser.add_argument('--movie',choices=['pilot','feature','both'],default='both')
    parser.add_argument('--no-sheets',action='store_true')
    args=parser.parse_args()
    for typ,filename in [('pilot',PILOT),('feature',MOVIE)]:
        if args.movie in (typ,'both'):
            verify(args.folder/filename,typ=='pilot',args.qa,not args.no_sheets)
