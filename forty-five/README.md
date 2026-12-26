# .Forty-Five · 西部卡牌冒险

[返回游戏目录](https://github.com/menghanerr-star/indie-games-zh-cn) · [下载中文补丁](https://github.com/menghanerr-star/indie-games-zh-cn/releases/latest/download/forty-five-zh-cn.zip) · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

你手里的每张牌都是一颗子弹。先装哪一格，弹巢往哪边转，都会改变下一枪。水弹镇的行商忙着推销咒弹，塞勒姆的女巫只想夺回家园。

**部分汉化 · Windows**　推荐使用作者发布的 [v1.0 便携版（rc240227）](https://github.com/blueUserRed/forty-five/releases/tag/v1.0)。这是早期版本，缺少部分地区和设置。未验证 [Steam 现行版](https://store.steampowered.com/app/2691350/FortyFive/)。

## 用原版 ZIP 新建中文副本

1. 安装 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)，保留 Python 启动器或把 Python 加入 PATH。
2. 将中文补丁解压到新文件夹。下载作者的 [forty-five-v1.0.zip](https://github.com/blueUserRed/forty-five/releases/download/v1.0/forty-five-v1.0.zip)，**保持原文件名，不要解压**，放到 `build_forty_five.cmd` 旁边。请选发行附件，源码 ZIP 缺少游戏资源。
3. 双击 `build_forty_five.cmd`。首次运行要联网安装[依赖](patch/requirements.txt)。脚本核对原版压缩包，随后在旁边新建 `FortyFive-ZH`。请保留整个 `patch` 文件夹。
4. 以后双击 **`FortyFive-ZH\zh-cn\play.cmd`** 开始游戏。它会用游戏自带的 Java 加载中文动态提示。直接启动 `forty-five.exe` 会漏掉这部分翻译。

新副本有独立进度，不会导入旧档。退出游戏后，备份整个 `FortyFive-ZH` 可同时保留存档和旅途中的地图。回到英文版时，启动原来的游戏，或另行解压原版 ZIP。再次生成时请用新目录，已有副本不会被覆盖。

<details>
<summary>已有解压好的原版，怎样安装和还原？</summary>

1. 退出游戏，备份整个游戏目录。把补丁解压到游戏目录之外，启动脚本旁不要放同名原版 ZIP。
2. 双击 `build_forty_five.cmd`，选择 `forty-five-rc240227` 或含有 `config/cards.onj`、`maps`、`screens` 和 `fonts` 的资源目录。脚本只读原版，在补丁旁生成 `FortyFive-ZH/zh` 和 `FortyFive-ZH/original`。
3. 将 `zh` **里面的内容**复制到游戏副本的资源目录，合并文件夹并替换对应文件。若包含 `zh-cn`，请用里面的 `play.cmd` 启动，否则使用游戏原有入口。请保留 `original` 里的原版文件。
4. 还原时先退出游戏，把同一版本的 `original` 内容复制回去，移走这次新增的 `zh-cn` 文件夹。游戏更新后请用匹配的干净副本重新生成，勿把旧备份覆盖到新版。

如提示版本不符，请检查是否已经打过补丁，或混入了不同版本的配置。工具会核对 20 份原版配置。只有通过程序校验且带有原版 Java 的 rc240227 才会生成 `zh-cn`。

</details>

<details>
<summary>在 PowerShell 中检查版本和指定输出目录</summary>

在启动脚本所在目录执行。第一行只检查原版配置和显示文本。如果输入原版 ZIP，`--check` 只校验压缩包，不解压。

```powershell
py -3.12 patch\forty_five.py "D:\Games\forty-five-rc240227" --check
.\patch\prepare.cmd
.\patch\.venv\Scripts\python.exe patch\forty_five.py ".\forty-five-v1.0.zip" --output ".\FortyFive-ZH-new"
```

</details>

## 汉化范围

| 适配版本 | 配置译文 | 替换位置 | 卡牌 | 关键词 |
| --- | ---: | ---: | ---: | ---: |
| [v1.0 便携版](https://github.com/blueUserRed/forty-five/releases/tag/v1.0) | 361 条 | 404 处 | 58 张 | 11 个 |
| [公开配置 9ab0d85](https://github.com/blueUserRed/forty-five/tree/9ab0d85eb94876d5a554208460cf91e3fedb5868) | 429 条 | 484 处 | 75 张 | 12 个 |

两版分别统计。工具按版本选择译表。例如亡灵弹离开弹巢后，4 号位的子弹在便携版增加 10 点伤害，在后一版增加 6 点。

- 原图上的英文牌名仍然保留。**鼠标移到牌上**可看中文牌名、效果和短文。状态图标与卡牌说明共用同一份中文解释。教程同时标出原画上的 Shoot（射击）和 Holster（收枪）。
- 便携版另有 **76 条动态界面译文**，包括开始与继续旅程、放弃本局、清空进度、休整点、地图事件、背包和部分敌人行动。部分贴图、排序项与程序提示仍为英文。
- 行商会说“瞧见那边的铺子没？我开的，专卖咒弹。棺材嘛，也能预订。”女巫的控诉则是“你们来之前，这里是我们的家。是你们把它抢走了。”

## 测试与限制

在独立的 rc240227 副本中，使用自带的 Java 和隐藏窗口进行图形测试。测试程序跳过全屏片头，通过游戏事件打开界面。已打赢教程首战，检查 58 张卡的悬浮框、6 组人物的 28 段对白、行商的选项、两种休整界面和测试存档读写。退出、放弃本局和清空进度均只检查提示及取消操作。未使用玩家存档，未完整通关。

两版都验证了字体生成及 30 个文件的还原。9ab0d85 仅做配置和字体测试，使用与索引匹配的 v1.0 字体底图，未运行该版完整游戏。

## 许可

补丁代码和译文按 [GPL v3](https://github.com/menghanerr-star/indie-games-zh-cn/blob/main/LICENSE) 发布。原作版权归各自作者。动态文字包 `zh-cn/text.jar` 在本机从经校验的原版生成，原程序保持不变。请勿上传生成的游戏副本、字体图集、备份或存档。

`IndieSansCN.otf` 是经过裁剪与更名的 Adobe [思源黑体 CN Medium](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN)，按 [SIL OFL 1.1](patch/OFL-Sans.txt) 分发，无需安装到系统。
