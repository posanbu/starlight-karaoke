# 换机和改谱

公开仓库包含六份跟唱谱、播放器源码、缩谱与校时规则，以及可直接播放的站点。只改跟唱谱、界面和动画，克隆后即可开始。修改完整配器时，另从自己的存储复制原生总谱。

## 首次打开

```sh
git clone --branch main https://github.com/posanbu/starlight-karaoke.git
cd starlight-karaoke
python3 -B tools/build.py --check
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 [本机播放器](http://127.0.0.1:8000/)。也可以直接双击 `docs/index.html`。需要点击播放时按空格。只向浏览器提供 `docs/`，这样本地总谱和中间文件都在站点之外。

- Python 3.9 以上，只需标准库。实际测试使用 3.9.6。Windows 可把 `python3` 换成 `py -3`。运行导出器时请保留 Python 的断言检查。
- 原生谱用 MuseScore Studio 4.7.8 校验。读取 MSCZ 的脚本独立运行，无需安装音源、FFmpeg 或 MuseScore。不同音源会影响总谱回放音色。
- 浏览器使用自带的 VexFlow 4.2.5 Bravura 构建。制谱库和六首已发布音轨直接保存在 `docs/assets/vendor/` 和 `docs/audio/`。常规构建不复制音轨，脚本会验证 SHA-256。
- 可选浏览器回归使用 Node.js 24.16.0、Playwright 1.62.1 和本机 Chrome。播放器运行不依赖 Node。

## 六首入口

| 曲目 | 跟唱谱和器乐缩谱 | 私有原生总谱文件名 | 小节 |
|---|---|---|---:|
| wi(l)d-screen baroque | [01](../scores/01_wild-screen-baroque.json) | `01_wild-screen-baroque.mscz` | 149 |
| わがままハイウェイ | [02](../scores/02_wagamama-highway.json) | `02_wagamama-highway.mscz` | 223 |
| MEDAL SUZDAL PANIC ◎○● | [03](../scores/03_medal-suzdal-panic.json) | `03_medal-suzdal-panic.mscz` | 322 |
| ペン：力：刀 | [04](../scores/04_pen-chikara-katana.json) | `04_pen-chikara-katana.mscz` | 247 |
| 美しき人 或いは其れは | [05](../scores/05_utsukushiki-hito.json) | `05_utsukushiki-hito.mscz` | 328 |
| スーパー スタァ スペクタクル | [06](../scores/06_super-star-spectacle.json) | `06_super-star-spectacle.mscz` | 272 |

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

1. 从自己的存储取回六份 MSCZ，放到仓库内 `private/scores/`。如果有工作包，解压到仓库根目录，使其直接出现 `private/scores/01_wild-screen-baroque.mscz`。首次恢复请在空的 `private/` 目录操作，避免覆盖另行编辑的总谱。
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

### 私有补录版

另有两份可选的原录音补录副本，置于 `private/variants/`。文件名在第 02、03 首的原名末尾、扩展名前加 `_据原录音补录`。运行 `python3 -B tools/from_mscz.py --variants`，然后打开 `build/variants/index.html`。这一版选择了第 02 首第 94–95 小节的钢琴和第 03 首第 239–244 小节的电钢琴、第 252–261 小节的萨克斯。萨克斯按降 E 中萨移调，录音管种待核。公开版沿用当前选编。原声分轨、扫描件、出版社谱面、音源配置和私人校对材料均无需纳入 Git。

## 回归与进度

- 六首共 1,541 小节，1,487 小节有录音时间。保留其余 54 小节的空定位。现行版含 2,947 个人声音符、302 句、644 个双人重叠片段。完整器乐实音表保存在本地导出目录。
- 首次打开十一项显示全部开启，主动关闭的选项会保留。SSS 第 104 小节前同一列给出旧调和新调读法。关闭曲线、直接跳转和系统减少动态效果都要复查。MEDAL 第 260–262 小节核对前导音、转调与进唱的先后顺序。
- 已整理 44 个入唱提示，34 处有器乐参照。其余 10 处暂只提示首唱音。即兴、滑音与混音遮挡的声部仍需复听，部分缩谱只取和弦上音。
- 浏览器回归独立于构建。在已安装 Chrome 的环境里可选运行以下命令。

```sh
npm install --no-save --no-package-lock playwright@1.62.1
node tests/browser.cjs
```

提交前检查 `git status --short`、`git diff --cached --stat`。仓库公开，Pages 的子目录设置只控制网页发布范围。请将个人素材存在已忽略的 `private/`，导出内容留在 `build/`。六首已发布的音轨随仓库提供，新增音频或替换版本先留本地。
