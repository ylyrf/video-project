"""在项目根目录运行 python 制作.py --help 查看用法。"""
from pathlib import Path
import argparse
import hashlib
import importlib
import json
import os
import shutil
import subprocess
import sys

PROJECT=Path(__file__).resolve().parent
WORK=PROJECT/'ink_pilot'
sys.path.insert(0,str(WORK/'anim'))
sys.path.insert(0,str(WORK/'deps'))
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
if hasattr(sys.stdout,'reconfigure'):
    sys.stdout.reconfigure(encoding="utf-8",errors='replace')

def digest(path):
    with path.open('rb') as fp:
        return hashlib.file_digest(fp,'sha256').hexdigest()

def checksum():
    bad=[]
    lines=(WORK/'notes'/'交付文件.sha256').read_text(encoding='utf8').splitlines()
    for line in lines:
        sha,name=line.split('  ',1)
        p=PROJECT/name
        if not p.is_file() or digest(p)!=sha:
            bad.append(name)
    if bad:
        for file in bad:print('缺失或已修改',file)
        if any(x.endswith('.mp4') for x in bad):
            print('如刚克隆工程，请先在仓库目录运行 git lfs pull。重新编码或本地改过的影片请改用 verify 验证。')
        raise SystemExit(1)
    print(f'已核对 {len(lines)} 个交付文件，SHA-256 全部匹配。')

def ensure_tools():
    if sys.version_info<(3,11):raise SystemExit('请使用 Python 3.12。')
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        raise SystemExit('请把 FFmpeg 和 ffprobe 加入 PATH。')
    try:
        import cv2,numpy,scipy,skia,soundfile
    except ImportError as error:
        raise SystemExit(f'{error}\n请执行 python -m pip install -r ink_pilot/requirements.txt --target ink_pilot/deps')
    encoders=subprocess.check_output(['ffmpeg','-loglevel','error','-encoders'],stderr=subprocess.STDOUT)
    if b'libx264' not in encoders or b' aac ' not in encoders:
        raise SystemExit('请使用含 libx264 和 AAC 编码器的 FFmpeg。')

def check():
    from feature import ROOT,SCENES,LENGTHS,FPS,frame
    from paint import load
    from mix import SR,stem
    from soundtrack import OFFSET
    from timing import SCORES
    import numpy as np
    import soundfile as sf
    import csv
    assert sum(LENGTHS)==386 and sum(len(s[2]) for s in SCENES)==55
    art=sorted((ROOT/'art').glob('*.png'))
    from swatch import SHEETS
    assert len(art)==37+len(SHEETS),'画面素材数量不匹配'
    for key in SHEETS:
        src=load('penguin_'+key)
        assert (src.width(),src.height())==(1344,756),f'{key} 原稿尺寸有变，须校准取样坐标'
    for f in art:
        assert load(f.stem).width()>0
    load.cache_clear()
    audio=sorted((ROOT/'sound').glob('*.flac'))
    assert len(audio)==16,'缺少声音素材'
    for f in audio:
        info=sf.info(f)
        assert (info.samplerate,info.channels)==(SR,2) and info.frames>0
        assert np.isfinite(stem(f.stem)).all()
    for first,last,name in SCORES:
        assert len(stem(name))==SR*(OFFSET[last]-OFFSET[first-1])
    stem.cache_clear()
    with (PROJECT/'ink_v01'/'剪辑时间表_24fps.csv').open(encoding='utf-8-sig') as source:
        rows=list(csv.DictReader(source))
    assert len(rows)==55
    k=0
    at=0
    for n,(module,title,lengths) in enumerate(SCENES,1):
        shot=importlib.import_module(module).shot
        t=0
        for duration in lengths:
            row=rows[k]
            assert (int(row['起始帧']),int(row['结束帧（不含）']))==(at,at+duration*FPS)
            assert n==int(row['站次'])
            image=frame(shot,t+duration*.51,512,288,1.0)
            assert image.shape[:2]==(288,512) and image[:,:,:3].std()>4
            at+=duration*FPS;k+=1;t+=duration
        print(f'{n:02d}  {title}  {t} 秒',flush=True)
    print(f'素材读取正常，{k} 个镜头已分别试绘，共 {at} 帧。')

def main():
    ap=argparse.ArgumentParser(description='《小企鹅的环球旅行日记 · 风在哪里》水墨彩绘制作工具')
    ap.add_argument('mode',nargs='?',default='check',choices=['check','checksum','motion','pilot','feature','all','verify','timing'],
                    help='check 试绘，checksum 交付校验，motion 角色试镜与动作检查，pilot 样片，feature 整片，all 两条影片，verify 解码检查，timing 重建配乐时间表')
    ap.add_argument('--workers',type=int,default=3,help='并行渲染进程数，默认 3')
    ap.add_argument('--fresh',action='store_true',help='使用与常规渲染分开的缓存。两种模式都会核对所用程序和原画，重复执行可以续跑')
    args=ap.parse_args()
    if args.mode=='checksum':return checksum()
    if args.workers<1:ap.error('进程数至少为 1')
    ensure_tools()
    if args.mode=='check':return check()
    if args.mode=='motion':
        from review import plate_test,preview
        from motion_check import controls,contacts,video
        controls()
        contacts()
        plate_test()
        preview(args.workers)
        target=WORK/'qa'/'小企鹅_挥手与拍照_顺势落手.mp4'
        video(target)
        print('试镜与动作检查通过',target)
        return
    if args.mode=='timing':
        from timing import score_marks,picture_marks
        score_marks();picture_marks();return
    from feature import production,chapters,join,MOVIE
    from render import pilot
    from mix import mix_pilot
    from soundtrack import mix_film
    from verify import verify,PILOT
    from feature import DEFAULT_QUALITY,DEFAULT_MAXRATE,DEFAULT_PRESET
    output=WORK/'out'
    qa=WORK/'qa'/'checks'
    if args.mode=='verify':
        verify(output/PILOT,True,qa);verify(output/MOVIE,False,qa);return
    suffix='-fresh' if args.fresh else ''
    if args.mode in ['pilot','all']:
        mix_pilot()
        pilot(tag='pilot'+suffix,workers=args.workers)
        verify(output/PILOT,True,qa)
    if args.mode in ['feature','all']:
        if not suffix:
            files=production(range(1,17),workers=args.workers)
        else:
            files=production(range(1,13),prefix='feature'+suffix,workers=args.workers)
            files+=pilot(tag='pilot'+suffix,workers=args.workers,compose=False)
            files+=production(range(14,17),prefix='feature'+suffix,workers=args.workers)
        audio=mix_film()
        join(files,audio,output/MOVIE,DEFAULT_QUALITY,DEFAULT_MAXRATE,DEFAULT_PRESET,chapters=list(chapters()))
        verify(output/MOVIE,False,qa)
    print('影片已完成并通过解码检查',output)
if __name__=='__main__':main()
