"""Offline production entry point. Examples and project layout are in README.md."""
from render import *
from math import ceil
SCENES=[
 ('snow','雪山日出',[6,7,6,5]),
 ('bakery','欧洲小镇',[6,7,9]),
 ('sakura','京都樱花',[6,6,9,5]),
 ('venice','威尼斯',[6,6,8,6]),
 ('alpine','阿尔卑斯山',[6,8,8]),
 ('dune','撒哈拉',[5,5,9,5]),
 ('jungle','热带雨林',[6,9,8]),
 ('ocean','马尔代夫',[6,7,9]),
 ('boreal','冰岛',[6,6,8,6]),
 ('echoes','美国大峡谷',[6,9,7]),
 ('manhattan','纽约',[6,9,8]),
 ('sunset','圣托里尼',[7,8,8]),
 ('mountain','张家界',[9,8,7,6]),
 ('lake','瑞士湖畔',[6,8,7]),
 ('dream','奇幻云端',[6,10,8]),
 ('stars','星空山顶',[6,7,7,8])]
MOVIE='小企鹅的环球旅行日记_风在哪里.mp4'
LENGTHS=[sum(row[2]) for row in SCENES]
DEFAULT_QUALITY=19
DEFAULT_MAXRATE=7750
DEFAULT_PRESET='slow'
REVISIONS=[1]*16
REVISIONS[3]=2
REVISIONS[5]=2
REVISIONS[6]=2
REVISIONS[13]=3
def scene_jobs(sid,width,scale,prefix):
    name,label,durations=SCENES[sid-1]
    tag=prefix+('-%02d'%REVISIONS[sid-1])
    if sid==13 and prefix=='feature' and width==1920 and scale==1.25:tag='pilot'
    jobs=[];offset=0
    for secs in durations:
        blocks=ceil(secs/3)
        for k in range(blocks):
            a=round(k*secs*FPS/blocks);b=round((k+1)*secs*FPS/blocks)
            jobs.append((sid,name,'shot',offset+a,offset+b,width,width*9//16,scale,tag))
        offset+=secs*FPS
    if sid==13:
        stops=[0,3,6,9,11.5,14.5,17,20,22,24,27,30]
        jobs=[(sid,name,'shot',round(k*FPS),round(v*FPS),width,width*9//16,scale,tag) for k,v in zip(stops,stops[1:])]
    return jobs
def production(ids,width=1920,scale=1.25,prefix='feature',workers=3):
    assert width>=320 and width%32==0
    collection=[]
    for sid in ids:
        print('%02d'%sid,SCENES[sid-1][1],flush=True)
        collection.extend(batches(scene_jobs(sid,width,scale,prefix),workers))
    return collection
def chapters():
    start=0
    for (_,label,_),duration in zip(SCENES,LENGTHS):
        yield (start,start+duration,label)
        start+=duration
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--scenes',type=int,nargs='+',choices=range(1,17),default=list(range(1,17)))
    parser.add_argument('--width',type=int,default=1920)
    parser.add_argument('--scale',type=float,default=1.25)
    parser.add_argument('--tag',default='feature')
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--encode',action='store_true')
    parser.add_argument('--quality',type=int,default=DEFAULT_QUALITY)
    parser.add_argument('--maxrate',type=int,default=DEFAULT_MAXRATE)
    parser.add_argument('--output',type=Path,default=ROOT/'out'/MOVIE)
    args=parser.parse_args()
    if args.encode and args.scenes!=list(range(1,17)):parser.error('Encoding needs the complete set of scenes.')
    files=production(args.scenes,args.width,args.scale,args.tag,args.workers)
    if args.encode:
        from soundtrack import mix_film
        wav=mix_film()
        join(files,wav,args.output,args.quality,args.maxrate,DEFAULT_PRESET,chapters=list(chapters()))
        print('Finished',args.output,flush=True)
if __name__=='__main__':main()
