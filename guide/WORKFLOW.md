# 换机和改谱

克隆 main 后即可打开全部 MSCZ 并改谱，不再需要另取换机包。[资料索引](资料说明.md)列出各阶段、截图、PDF 和未入库材料。六份原生谱保留当时的配器和手工修订，新补录单独存放。

[原始资料目录](../原始资料/)可按小节检索原书谱页。需要对照原书时，从本人有权使用的备份恢复[清单](../原始资料/原件清单.csv)中的两件文件至仓库根目录的 `原始资料/`，保留原名，然后运行 `python3 -B tools/check_originals.py --files`。只查询页码可直接运行 `python3 -B tools/check_originals.py --bar 4 180`。克隆、编辑、构建和试听不依赖这些本地文件。

## 首次打开

```sh
git clone --branch main https://github.com/posanbu/starlight-karaoke.git
cd starlight-karaoke
python3 -B tools/check_materials.py
python3 -B tools/check_originals.py
python3 -B tools/build.py --check
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 [本机播放器](http://127.0.0.1:8000/)。也可以直接双击 `docs/index.html`。需要点击播放时按空格。只向浏览器提供 `docs/`，这样本地总谱和中间文件都在站点之外。

- Python 3.9 以上，只需标准库。实际测试使用 3.9.6。Windows 可把 `python3` 换成 `py -3`。运行导出器时请保留 Python 的断言检查。
- 原生谱用 MuseScore Studio 4.7.8 校验。读取 MSCZ 的脚本独立运行，无需安装音源、FFmpeg 或 MuseScore。不同音源会影响总谱回放音色。
- 浏览器使用自带的 VexFlow 4.2.5 Bravura 构建。制谱库和六首已发布音轨直接保存在 `docs/assets/vendor/` 和 `docs/audio/`。常规构建不复制音轨，脚本会验证 SHA-256。
- 可选浏览器回归使用 Node.js 24.16.0、Playwright 1.62.1 和本机 Chrome。播放器运行不依赖 Node。

## 六首入口

| 曲目 | 跟唱谱和器乐缩谱 | 原生谱与打印版 | 小节 |
|---|---|---|---:|
| wi(l)d-screen baroque | [01](../scores/01_wild-screen-baroque.json) | [MSCZ](../成品/01_wild-screen-baroque.mscz) · [PDF](../成品/01_wild-screen-baroque.pdf) | 149 |
| わがままハイウェイ | [02](../scores/02_wagamama-highway.json) | [MSCZ](../成品/02_wagamama-highway.mscz) · [PDF](../成品/02_wagamama-highway.pdf) | 223 |
| MEDAL SUZDAL PANIC ◎○● | [03](../scores/03_medal-suzdal-panic.json) | [MSCZ](../成品/03_medal-suzdal-panic.mscz) · [PDF](../成品/03_medal-suzdal-panic.pdf) | 322 |
| ペン：力：刀 | [04](../scores/04_pen-chikara-katana.json) | [MSCZ](../成品/04_pen-chikara-katana.mscz) · [PDF](../成品/04_pen-chikara-katana.pdf) | 247 |
| 美しき人 或いは其れは | [05](../scores/05_utsukushiki-hito.json) | [MSCZ](../成品/05_utsukushiki-hito.mscz) · [PDF](../成品/05_utsukushiki-hito.pdf) | 328 |
| スーパー スタァ スペクタクル | [06](../scores/06_super-star-spectacle.json) | [MSCZ](../成品/06_super-star-spectacle.mscz) · [PDF](../成品/06_super-star-spectacle.pdf) | 272 |

## 最短修改流程

**改播放器**　编辑 [player](../player/) 下的 `index.html`、`player.js`、`player.css` 或 `score.js`。两份 JS 分别负责跟唱和五线谱。转调读法见 `planCues` 和 `exchange`，录音参照音见 `leadIns`。

**只改跟唱谱**　在 [scores](../scores/) 对应 JSON 中按小节或音 ID 搜索。比如 `06.23.51.0` 表示第六首、第 23 谱表、第 51 小节、第 0 tick。每个四分音符有 480 tick。

- 人声的 `notes` 每行一个音。改实音用 `pitch`，如 `C♯5`、`D♭4`。改字用 `display`，开头的空格表示分词，空字符串延续上一个字。起止时间是原录音毫秒。换气可用空音高。连读的末字位置由 `tail` 给出。
- `phrases` 按音 ID 组织每句。每音应当只出现一次。`keys` 依次是起始小节、原谱调号升降数、首调 1 对应的实音、调性中心。小调及指定的蓝调以 6 为主音。
- `staffMusic` 是主奏缩谱，`backing` 是伴奏。`parts[].notes` 各项依次是起 tick、时值 tick、实音名、同音连线、开始毫秒、结束毫秒。连线 1 接前音、2 接后音、3 两端都接。保留实际拼写。修改节奏时同步核对毫秒、`cues` 和小节长度。
- 构建会重算 MIDI、Hz、首调级数、八度、声部音程、分句文字和延长时间。音符增加、删减或移位时要同步调整 ID、分句与录音定位。

```sh
python3 -B tools/build.py
python3 -B tests/test_score.py
python3 -B tools/build.py --check
git diff --stat
```

播放器和跟唱谱的修改都走上面四步。刷新本机页面检查，再把改动的源文件与对应 `docs/` 产物一起提交。页面从 `main /docs` 发布，[原网址](https://posanbu.github.io/starlight-karaoke/)与曲目锚点不变。

## 从完整总谱更新跟唱谱

1. 以本页表中的 MSCZ 为完整配器入口。先确认分支和本地改动。保存谱面后需要更新印刷稿时，用 MuseScore 重新导出对应 PDF。
2. 用 MuseScore 修改原生谱并保存。保留原谱表顺序及小节编号。用 [原谱读取器](../tools/native.py) 读实音、连线、三连音、歌词和声部，用 [缩谱脚本](../tools/from_mscz.py) 对齐并选编。先在本地生成候选。

```sh
python3 -B tools/from_mscz.py
git diff --no-index -- scores build/scores
```

3. 双击 `build/index.html` 试听。比对命令返回 1 表示有差异。生成的六份候选在 `build/scores/`，逐音、双人和声、器乐实音和字幕在 `build/timeline/` 与 `build/字幕/`。这些全留在本机。检查候选保留了之前直接改过的跟唱内容，并确认可公开后，只复制需要更新的那一首到 `scores/`，再执行上面的构建步骤。例如更新第六首。

```sh
cp build/scores/06_super-star-spectacle.json scores/
python3 -B tools/build.py
python3 -B tools/build.py --check
```

### 校时与选编

| 改动 | 需同步核对 |
|---|---|
| 改词、连读、换句 | [分行](../config/分行.txt)、[连读](../config/连读.csv)、[逐音校时](../config/校时.csv) |
| 改节拍、定位、首调 | [基础小节与谱表](../config/native/)、[小节校时](../config/小节校时.csv)、[和声分段](../config/和声分段.csv) |
| 乐器主句、应答、低音 | [器乐选句](../config/器乐选句.csv)、[缩谱编配](../config/缩谱编配.csv)、[独奏提示](../config/独奏提示.csv) |
| 乐器进出与小军鼓 | [器乐跟谱校时](../config/器乐跟谱校时.csv)、[小军鼓奏法](../config/小军鼓奏法.csv) |
| 角色配色 | [代表色](../config/代表色.csv) |

这些配置用于从原生谱生成候选。原谱上的小节数量、拍号、谱表增删、乐器更换、调号或八度线如有变化，请复查 `config/native/NN.json` 的 `length`、`tim`、`names`、`grp`、`instrument_changes` 和 `keys`。导出沿用已校对的录音时钟和原生音符的 pitch、tpc，无法自动听出新录音的拍点或音色。音符读数和实际导唱都要用原录音复核。

### 录音补录和制作工程

- 《绝交》以[连续即兴合并版](../转录工程/校对/绝交即兴_20261215/)补入钢琴第 94–101 小节（谱表 20）、贝斯第 69–101、133–140 小节（谱表 30）、鼓组第 69–76、94–101 和 115 小节（谱表 31）。其余用成品原谱。213–220 的实音待核稿单列。铜管与 183 起的配器见[绝交配器](../config/绝交配器.csv)，低音选择见 [bass.py](../tools/bass.py)。
- 改即兴用[分拍输入](../config/绝交即兴.csv)和[说明](../转录工程/校对/绝交即兴_20261215/)。运行以下命令从[上阶段谱](../转录工程/校对/绝交配器_20261215/)生成候选。第二、三步需设置 `MSCORE`，第三步只生成待核稿。

```sh
python3 -B tools/recording/improv.py
python3 -B tools/recording/improv_parts.py
python3 -B tools/recording/reed_study.py
```

查看 `build/recording/绝交即兴/`。采纳时把合并 MSCZ、PDF、起音表及更新的分谱 PDF 放到 `转录工程/校对/绝交即兴_20261215/`，对应独立 MSCZ 放到 `成品/器乐分谱/`。V 段的待核稿留在校对目录。按上面的完整总谱流程重建并采纳第二首，执行 `python3 -B tools/recording/improv_check.py --roundtrip` 复核重开总谱、九份独立谱与网页，另加 `--listen` 可生成本地听辨 WAV。只核对已入库的分谱与网页时无需参数。直接在合并谱上改音后也要同步分拍输入和起音表，避免下次重建覆盖改动。

- MEDAL 第 239–244 小节电钢琴和 252–261 小节萨克斯保存在[补录副本](../转录工程/校对/器乐补录_20261215/)。用 `python3 -B tools/from_mscz.py --variants` 生成 `build/variants/index.html`。中萨按降 E 记谱，原轨管种待核。
- [六首低音复核](../转录工程/校对/唱段低音_20261215/)有逐曲小节清单，另有 38 小节低音待听，《绝交》已有补录的 7 小节仍需核细节。斜线伴奏不直接转实音。既有手修的 MSCZ 不能靠早期录入脚本无损重建。

在仓库根目录执行所需步骤。结果默认写入被忽略的 `build/`，可重复生成。

```sh
python3 -B tools/rebuild_drafts.py
python3 -B tools/rebuild_ktv.py --check
python3 -B tools/recording/add.py
python3 -B tools/recording/bass_cues.py
python3 -B tools/recording/drum_cue.py
python3 -B tools/recording/brass_audit.py
```

1. 录入初稿在 `build/drafts/中间产物/`，第五、第六首的完整合并稿在其下 `并行转录_20261210/最终源码快照/`。历史脚本各自有写入路径，优先用上述隔离重建入口。转录工程旧检查器按当时的文件名、分谱和音源设置工作。
2. 制作期工程从原始对齐重建 `build/ktv/时间轴/` 和 `build/ktv/字幕/`，检查 22 份时间轴文件和 12 份 ASS。改配置后需要试算可去掉 `--check`。当前版本逐音数据使用 `tools/from_mscz.py` 的 `build/timeline/`。
3. `tools/recording/` 保留补录脚本和音频分析。三步补录按顺序分别使用仓库内前一阶段 MSCZ，输出至 `build/recording/`。先与现存副本比较，确认后再逐份采用。重新导出分谱或重开核验时将 `MSCORE` 指向 MuseScore 4.7.8 可执行文件，或让 `mscore` 在 PATH 可用。执行 `python3 -B tools/recording/excerpts.py` 和 `python3 -B tools/recording/verify.py`。
4. 可选音频复核使用 Python 3.12.7、NumPy 1.26.4、SciPy 1.13.1 和 FFmpeg 8.0.1。先跑 `tools/from_mscz.py`。用装有这些包的 Python 执行 `tools/recording/bass_audit.py` 重建六首低音对照，`full.py` 后运行 `anchor.py` 检查器乐频谱和入唱。录音分析使用原始对齐与六首整轨，频谱峰只供定位。
5. 查看历史校对页时，单独在仓库根目录运行 `python3 -m http.server 8775 --bind 127.0.0.1`，打开[本机校对目录](http://127.0.0.1:8775/转录工程/校对/)。只在可信本机使用，正式站点仍只发布 docs。
6. 更新成品、阶段谱、转录工程或中间产物后，复核文件范围再运行 `python3 -B tools/check_materials.py --update`，提交新清单。`tools/check_materials.py` 无参数只检查。自备素材路径与归档限制见[资料说明](资料说明.md)。

## 回归与进度

- 六首共 1,541 小节，1,487 小节有录音时间。保留其余 54 小节的空定位。现行版含 2,947 个人声音符、302 句、644 个双人重叠片段。完整器乐实音表保存在本地导出目录。
- 首次打开十一项显示全部开启，主动关闭的选项会保留。[SSS 104 和 MEDAL 199](diagonal/) 同一音位的旧调和新调保持斜角固定。关闭曲线、直接跳转和系统减少动态效果都要复查。MEDAL 第 260–262 小节核对前导音、转调与进唱的先后顺序。
- 已整理 44 个入唱提示，34 处有器乐参照。其余 10 处暂只提示首唱音。即兴、滑音与混音遮挡的声部仍需复听，部分缩谱只取和弦上音。
- 浏览器回归独立于构建。在已安装 Chrome 的环境里可选运行以下命令。

```sh
npm install --no-save --no-package-lock playwright@1.62.1
node tests/browser.cjs
node tests/diagonal.cjs
node tests/bass.cjs
node tests/highway.cjs
```

提交前检查 `git status --short`、`git diff --cached --stat`。仓库公开，Pages 的子目录设置只控制网页发布范围。请将个人素材存在已忽略的 `private/`，导出内容留在 `build/`。六首已发布的音轨随仓库提供，新增音频或替换版本先留本地。
