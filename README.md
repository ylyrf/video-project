# 小企鹅的环球旅行日记 · 风在哪里

小企鹅想拍一张风的照片。第一张照片里有晨光、有雪峰，风却不见了。走过十六站，它才发现，风把自己的红围巾吹起来的那一刻，答案已经留在相机里了。

| 影片 | 时长 | 大小 | 画面 |
| --- | ---: | ---: | --- |
| [张家界样片](ink_pilot/out/小企鹅的环球旅行日记_张家界样片.mp4) | 00:30 | 43.6 MB | 从溪边一路爬到松树下，4 个镜头 |
| [风在哪里 · 整片](ink_pilot/out/小企鹅的环球旅行日记_风在哪里.mp4) | 06:26 | 350.2 MB | 16 个章节，55 个镜头 |

两条影片均为 1920 × 1080、24 fps、H.264 High、AAC 48 kHz 双声道。整片用五段原创器乐和十一条环境与物件录音配声，无旁白、字幕或水印。

![小企鹅正面、侧面和背面](ink_pilot/art/penguin_views.png)

本版以八张水彩原画统一角色。挥手后，翅尖沿外侧弧线落回身旁。拍照时，翅膀和机身一起移动，放回胸前才松手。可在[角色原画与动作](ink_pilot/notes/角色原画与动作.md)里对照原图和试镜时刻。

## 把影片带回家

MP4 由 Git LFS 保存。准备好 Git 和 Git LFS，在 PowerShell 中执行下列命令。只看视频不需要 Python 或渲染工具。

```powershell
git lfs install
git clone https://github.com/ylyrf/video-project.git
Set-Location video-project
git lfs pull
Start-Process -FilePath ".\ink_v01\水墨旅行画册.html"
```

在画册顶部选整片或样片。展开逐镜表，点击“从这站开始看”可以直接跳转。也可用播放器打开 `ink_pilot/out` 内的 MP4。若只拿到了很小的指针文件，在仓库根目录执行 `git lfs pull`。以后在这份工程中运行 `git pull --ff-only` 和 `git lfs pull` 即可取回更新。

| 起点 | 旅行片段 | 起点 | 旅行片段 |
| --- | --- | --- | --- |
| 00:00 | 雪山日出 · 风从哪儿来 | 03:09 | 冰岛 · 跟极光转个圈 |
| 00:24 | 欧洲小镇 · 面包香 | 03:35 | 美国大峡谷 · 迟到的回声 |
| 00:46 | 京都樱花 · 和影子赛跑 | 03:57 | 纽约 · 雨里的小合奏 |
| 01:12 | 威尼斯 · 捞一把碎金 | 04:20 | 圣托里尼 · 把日落捧住 |
| 01:38 | 阿尔卑斯山 · 窗那边的朋友 | 04:43 | 张家界 · 爬到那棵松树下 |
| 02:00 | 撒哈拉 · 借风滑下去 | 05:13 | 瑞士湖畔 · 漏拍的一张 |
| 02:24 | 热带雨林 · 谁敲了三下 | 05:34 | 奇幻云端 · 把背包变成船 |
| 02:47 | 马尔代夫 · 慢半步的浪 | 05:58 | 星空山顶 · 风已经在照片里 |

## 在家重新渲染

本次使用 Windows 64 位、Python 3.12 和提供 libx264、AAC、ebur128 的 FFmpeg。确保终端能直接调用 `python`、`ffmpeg` 和 `ffprobe`。建议给中间帧、混音与输出预留至少 8 GB 空间。以下命令在仓库根目录运行。

```powershell
python 制作.py checksum
python -m pip install -r ink_pilot/requirements.txt --target ink_pilot/deps
python 制作.py check
python 制作.py all --workers 3
```

- `checksum` 用 Python 标准库核对 91 个交付文件。适合下载后第一次使用。自行渲染或编辑过的文件摘要可能不同。
- `check` 检查素材、依赖、分镜帧号和声音长度，并对每个镜头试绘一帧。
- `python 制作.py motion` 单独生成 10 秒静音角色试镜，检查右侧翅膀的落手轨迹、肩部遮挡、石沿支撑、握桨和举相机。结果放在 `ink_pilot/qa`。
- `pilot` 仅制作样片。用 `feature` 制作整片，包含张家界。`all` 会先出样片再出整片，复用这 720 帧。
- 渲染在本地 CPU 上运行，`--workers` 控制进程数。已完成的片段保存在 `ink_pilot/render`，中断后重复原命令即可续跑。渲染完成会更新 `ink_pilot/out` 下相应的 MP4。
- 渲染缓存按程序依赖和画面素材自动区分。需要在独立缓存里重做时，可运行 `python 制作.py all --fresh`。改过的音轨每次合成时重新读取。
- `python 制作.py verify` 对两条影片完整解码并检查帧数、时间戳、响度和章节，生成的抽帧和报告位于 `ink_pilot/qa/checks`。`python 制作.py timing` 重建声音时间表。
- 只在本地重做影片时，已有制作图层和原始声音足够，不需要在线模型、账号或 API 密钥。

## 工程索引

| 文件或目录 | 内容 |
| --- | --- |
| [水墨旅行画册](ink_v01/水墨旅行画册.html) · [逐镜分镜](ink_v01/十六站分镜.md) · [剪辑时间表](ink_v01/剪辑时间表_24fps.csv) | 这部影片的设计图、动作和剪辑帧号。HTML 请下载后打开。 |
| [三视图](ink_pilot/art/penguin_views.png) · [表情](ink_pilot/art/penguin_faces.png) · [全身动作与验收](ink_pilot/notes/角色原画与动作.md) | 本版的八张角色原画与表演检查。 |
| [动画程序](ink_pilot/anim) · [制作图层](ink_pilot/art) · [无损音轨](ink_pilot/sound) | 角色、16 站动画、45 张制作图、16 条 FLAC 音轨。 |
| [素材清单](ink_pilot/notes/素材清单.csv) · [制作与验收](ink_pilot/notes/制作与验收.md) | 规格、用途、文件校验值和检查记录。 |
| [动作与声音](ink_pilot/notes/动作与声音.csv) · [配乐起音](ink_pilot/notes/配乐起音.csv) · [配乐分析](ink_pilot/notes/配乐分析.csv) | 各站的动作、音效、乐句和局部节奏标记。 |
| [制作图与配乐记录](ink_pilot/原画与声音制作记录.md) · [前期设定提示词](ink_v01/原画提示词.md) | 图像生成描述、参考图文件名和声音设计。 |

仓库只收录本次《风在哪里》水墨彩绘制作。前期设定与分镜存于 `ink_v01`，样片及整片共用 `ink_pilot`。本地工作目录里的其他版本、下载缓存、渲染中间件和依赖均不随工程上传。
