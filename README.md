<h1 align="center">Starlight Karaoke</h1>

<p align="center">
  劇場版 少女☆歌劇 レヴュースタァライト<br>
  六首插曲的分声部跟唱与器乐缩谱
</p>

<p align="center">
  <a href="https://posanbu.github.io/starlight-karaoke/"><strong>▶ 打开播放器</strong></a>
  · <a href="https://posanbu.github.io/starlight-karaoke/#sss121">华恋的答句</a>
  · <a href="https://posanbu.github.io/starlight-karaoke/#u7">木管的两次接话</a>
</p>

[![華恋与ひかり的双声部跟唱，随录音显示首调、转调和音高曲线](guide/duet.png)](https://posanbu.github.io/starlight-karaoke/#sss105)

## 选一首开始

曲名从头播放，最右一列直接跳到选段。选好声部后，可以跟着原曲练习，也可以打开导唱，为一条旋律加上提示音。

| 曲目 | 角色 | 时长 | 值得听的一句 |
|:--|:--|--:|:--|
| [wi(l)d-screen baroque](https://posanbu.github.io/starlight-karaoke/#track-01) | なな | 04:20 | [两组 la 的换气](https://posanbu.github.io/starlight-karaoke/#b106) |
| [わがままハイウェイ](https://posanbu.github.io/starlight-karaoke/#track-02) | 香子・双葉 | 08:06 | [两人交换起唱顺序](https://posanbu.github.io/starlight-karaoke/#j156) |
| [MEDAL SUZDAL PANIC ◎○●](https://posanbu.github.io/starlight-karaoke/#track-03) | まひる・ひかり | 08:30 | [蓝调的 6](https://posanbu.github.io/starlight-karaoke/#m60) |
| [ペン：力：刀](https://posanbu.github.io/starlight-karaoke/#track-04) | 純那・なな | 09:56 | [同拍落在不同的字上](https://posanbu.github.io/starlight-karaoke/#p145) |
| [美しき人 或いは其れは](https://posanbu.github.io/starlight-karaoke/#track-05) | 真矢・クロ | 10:51 | [钢琴和双簧管的应答](https://posanbu.github.io/starlight-karaoke/#u74) |
| [スーパー スタァ スペクタクル](https://posanbu.github.io/starlight-karaoke/#track-06) | 華恋・ひかり | 08:51 | [光的主句与华恋的答句](https://posanbu.github.io/starlight-karaoke/#sss121) |

## 跟唱与合奏

- **找自己的声部**　两条色带对应两位角色。点色带选择乐段，拖动细线微调，按空格播放或暂停。
- **听转调**　小调和指定蓝调段以 6 为主音。同一个音左上标旧调、右下标新调，唱到时只换字号主次。[手机转调对照](guide/diagonal/)中可看两首的换调前、当拍和入唱。在[第 104 小节](https://posanbu.github.io/starlight-karaoke/#sss104)，G 大调转 G 小调，`New 1 = Old ♭3` 表示新调的 1 就是原调的降 3。
- **看下一句**　首次打开时十一项显示全部开启。关掉曲线，`Next` 仍在原位预告下一句的角色与歌词。
- **跟器乐**　独奏从合奏中亮起，同音延音线与符头一同高亮。下图中，小提琴和钢琴走三连音，中提琴与木管在下一行走八分音符。

[![スーパー スタァ スペクタクル 第 171 小节的合奏缩谱](guide/ensemble.png)](https://posanbu.github.io/starlight-karaoke/#sss163)

## 总谱与制作资料

[六首总谱与 PDF](成品/) · [原始资料与小节查页](原始资料/) · [器乐分谱](成品/器乐分谱/) · [资料目录与取舍](guide/资料说明.md) · [校对工程](转录工程/校对/) · [制作时间轴](转录工程/KTV素材_20261215/时间轴/) · [历史谱稿](阶段谱/)

听[《わがままハイウェイ》第 94–101 小节](https://posanbu.github.io/starlight-karaoke/#j94)的钢琴即兴，跟着[钢琴、贝斯和鼓组合奏谱](转录工程/校对/绝交即兴_20261215/02_H_合奏_m94-101.pdf)读到弦乐进入。[长段分谱、最新合并谱与听辨记录](转录工程/校对/绝交即兴_20261215/)

听[《わがままハイウェイ》第 183 小节](https://posanbu.github.io/starlight-karaoke/#j183)，从钢琴和小提琴开始，听竖琴、圆号、钟琴与低铜管先后进入。[逐小节对照与补录总谱](转录工程/校对/绝交配器_20261215/) · [六首唱段低音与低人声](转录工程/校对/唱段低音_20261215/)

## 换机与编辑

从 `main` 克隆，打开 [docs/index.html](docs/index.html) 即可离线使用。六首音轨随站点提供。浏览器拦截自动播放时，按空格或点播放。

[完整交接说明](guide/WORKFLOW.md) · [六份可编辑跟唱谱](scores/) · [播放器](player/) · [选编和校时](config/) · [原生谱导入](tools/from_mscz.py)

| 曲目 | 改谱入口 | 曲目 | 改谱入口 |
|---|---|---|---|
| Baroque | [01](scores/01_wild-screen-baroque.json) | ペン：力：刀 | [04](scores/04_pen-chikara-katana.json) |
| わがままハイウェイ | [02](scores/02_wagamama-highway.json) | 美しき人 | [05](scores/05_utsukushiki-hito.json) |
| MEDAL | [03](scores/03_medal-suzdal-panic.json) | スーパー スタァ スペクタクル | [06](scores/06_super-star-spectacle.json) |

用 Python 3.9 以上的标准库构建。修改 `scores/` 或 `player/` 后，在仓库根目录执行以下命令，打开 [本机播放器](http://127.0.0.1:8000/) 检查。

```sh
python3 -B tools/build.py
python3 -B tools/build.py --check
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

编辑完整配器请打开[原生 MSCZ](成品/)，运行 `python3 -B tools/from_mscz.py`。在 `build/index.html` 对照录音，再按曲更新 `scores/`。GitHub Pages 仅发布 `main /docs`。

<sub>非官方同人练习项目。分唱与配字参考录音，器乐谱按乐句选编。原作、录音、歌词及图案归各自权利人所有。制谱使用 [VexFlow](https://www.vexflow.com/) 和 Bravura，许可随[制谱库](docs/assets/vendor/vexflow-bravura.js)保留。图案来源见[角色卡](https://revuestarlight.bushiroad.com/assets/images/common/index/img_character_aijo.png)与[皇冠](https://revuestarlight.bushimo.jp/wp-content/themes/revuestarlight/assets/images/common/footer_icn-crown.png)。</sub>
