"""Offline deterministic CPU renderer. One frame at a time, bounded memory. No external network calls."""
from pathlib import Path
import os,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'deps'))
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import subprocess,time,argparse,json,importlib,ast,hashlib
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor,as_completed
from paint import canvas,pixels,cv2,np
FPS=24
def frame(fn,t,width,height,scale):
    w=round(width*scale); h=round(height*scale)
    s,c=canvas(w,h)
    c.clear(0xfff9f3e8)
    c.scale(w/1672,h/941)
    fn(c,t)
    data=pixels(s)
    if (width,height)!=(w,h):data=cv2.resize(data,(width,height),interpolation=cv2.INTER_AREA)
    return data
def render_part(job):
    scene,module,fn,lo,hi,width,height,scale,tag=job
    render=getattr(importlib.import_module(module),fn)
    caches=ROOT/'render'/tag;caches.mkdir(parents=True,exist_ok=True)
    stem=f'{int(scene):02}-{lo:04}-{hi:04}'
    target=caches/(stem+'.mkv')
    partial=caches/(stem+'.building.mkv')
    log=caches/(stem+'.txt')
    done=caches/(stem+'.json')
    if target.is_file() and target.stat().st_size>0 and done.is_file() and json.loads(done.read_text())==list(job):return str(target)
    args=['ffmpeg','-v','error','-hide_banner','-y','-f','rawvideo','-pixel_format','bgra','-video_size',f'{width}x{height}','-framerate','24','-i','pipe:0','-an',
          '-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=bicubic+accurate_rnd,format=yuv444p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
          '-c:v','libx264','-threads','1','-preset','ultrafast','-crf','11','-g','48',str(partial)]
    start=time.monotonic()
    with log.open('w',encoding='utf8') as f:
        p=subprocess.Popen(args,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=f)
        try:
            for i in range(lo,hi):
                arr=frame(render,i/FPS,width,height,scale)
                p.stdin.write(memoryview(arr))
                if (i-lo)%12==0:
                    print(i,round(time.monotonic()-start,1),file=f,flush=True)
            p.stdin.close()
            if p.wait()!=0:raise RuntimeError(f'Incomplete chunk {target}')
        except BaseException:
            if not p.stdin.closed:p.stdin.close()
            p.wait()
            raise
        print('done',hi-lo,round(time.monotonic()-start,1),file=f)
    partial.replace(target);done.write_text(json.dumps(job))
    return str(target)
@lru_cache(None)
def art_signature():
    digest=hashlib.sha256()
    for p in sorted((ROOT/'art').glob('*.png')):
        digest.update(p.name.encode())
        with p.open('rb') as fp:digest.update(hashlib.file_digest(fp,'sha256').digest())
    return digest.digest()

@lru_cache(None)
def signature(module):
    """Invalidate a rendered scene when an imported drawing module changes.
    A change to a different station's acting need not invalidate the pilot."""
    pending=[module,'render']
    done=set()
    digest=hashlib.sha256(art_signature())
    while pending:
        stem=pending.pop()
        path=ROOT/'anim'/(stem+'.py')
        if stem in done or not path.is_file():continue
        done.add(stem)
        code=path.read_text(encoding='utf-8-sig')
        digest.update(stem.encode())
        digest.update(code.encode())
        for node in ast.walk(ast.parse(code)):
            if isinstance(node,ast.ImportFrom) and node.module:pending.append(node.module)
            elif isinstance(node,ast.Import):pending.extend(n.name for n in node.names)
    return digest.hexdigest()[:16]

def batches(jobs,workers=3):
    jobs=[(*job[:-1],job[-1]+'-'+signature(job[1])) for job in jobs]
    start=time.monotonic()
    files=[ROOT/'render'/tag/f'{int(num):02}-{lo:04}-{hi:04}.mkv' for num,_,_,lo,hi,_,_,_,tag in jobs]
    missing=[]
    for job,f in zip(jobs,files):
        meta=f.with_suffix('.json')
        if not (f.is_file() and f.stat().st_size>0 and meta.is_file() and json.loads(meta.read_text())==list(job)):
            missing.append(job)
    if not missing:return files
    with ProcessPoolExecutor(max_workers=workers) as pool:
        pending={pool.submit(render_part,job):job for job in missing}
        for f in as_completed(pending):
            print(Path(f.result()).name,round(time.monotonic()-start,1),'s',flush=True)
    return files
def join(infiles,audio,target,quality=17,maxrate=12000,preset='medium',fps=FPS,chapters=None):
    target=Path(target)
    target.parent.mkdir(parents=True,exist_ok=True)
    temp=ROOT/'render'/(target.stem+'-concat.txt')
    temp.write_text(''.join("file '"+str(p.resolve().as_posix()).replace("'","'\\''")+"'\n" for p in infiles),encoding='utf8')
    # Matroska timebases are milliseconds. Restore exact 1/24 spacing after concat.
    cmd=['ffmpeg','-hide_banner','-v','error','-y','-f','concat','-safe','0','-i',str(temp)]
    if audio:cmd+=['-i',str(audio)]
    if chapters:
        sheet=temp.with_suffix('.ffmeta')
        lines=[';FFMETADATA1']
        for at,end,title in chapters:
            lines.extend(['[CHAPTER]','TIMEBASE=1/1000','START='+str(round(at*1000)),
                          'END='+str(round(end*1000)),'title='+title])
        sheet.write_text(chr(10).join(lines)+chr(10),encoding='utf-8')
        cmd+=['-f','ffmetadata','-i',str(sheet),'-map_chapters','2' if audio else '1',
              '-force_key_frames',','.join(str(at) for at,_,_ in chapters)]
    cmd+=['-map','0:v:0']
    if audio:cmd+=['-map','1:a:0','-c:a','aac','-b:a','192k','-ar','48000']
    progress=temp.with_suffix('.progress')
    part=target.with_name(target.stem+'.building'+target.suffix)
    cmd+=['-vf','settb=expr=1/24,setpts=N,format=yuv420p','-r',str(fps),'-fps_mode','cfr','-c:v','libx264','-profile:v','high','-level:v','4.1',
          '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-pix_fmt','yuv420p','-g','72','-bf','3','-preset',preset,
          '-crf',str(quality),'-maxrate',f'{maxrate}k','-bufsize',f'{maxrate*2}k','-threads','3','-movflags','+faststart','-map_metadata',('2' if audio else '1') if chapters else '-1','-progress',str(progress),str(part)]
    subprocess.run(cmd,check=True)
    part.replace(target)
def pilot(width=1920,scale=1.25,tag='pilot',workers=3,compose=True):
    times=[0,3,6,9,11.5,14.5,17,20,22,24,27,30]
    jobs=[(13,'mountain','shot',int(a*FPS),int(b*FPS),width,width*9//16,scale,tag) for a,b in zip(times,times[1:])]
    files=batches(jobs,workers)
    if compose:join(files,ROOT/'render/pilot_mix.wav',ROOT/'out/小企鹅的环球旅行日记_张家界样片.mp4')
    return files
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--width',type=int,default=1920)
    ap.add_argument('--scale',type=float,default=1.25);ap.add_argument('--workers',type=int,default=3)
    ap.add_argument('--tag',default='pilot');ap.add_argument('--no-mix',action='store_true')
    a=ap.parse_args()
    pilot(a.width,a.scale,a.tag,a.workers,not a.no_mix)
