# 独立游戏汉化 · 简体中文补丁

[下载补丁包（ZIP）](https://github.com/menghanerr-star/indie-games-zh-cn/archive/refs/heads/main.zip) · [反馈错译或显示问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

这里收录值得慢慢玩的单机游戏。挑选作品时看重完整战役、人物和玩法，也在意中文放进原画面后，读起来是否舒服。仓库只提供非官方汉化工具、译文和配套字体。请先解压到一个可写的新目录。

| 作品 | 当前版本 | Windows 入口 |
| --- | --- | --- |
| 装甲指挥官 II | 战役与界面预览版，适配公开源码 3.0.2 | 双击 `play_armcom2.cmd` |
| .Forty-Five | 卡牌与对白预览版，支持作者的 GitHub v1.0 和公开配置 9ab0d85 | 双击 `build_forty_five.cmd` |

两个入口共用一个独立的 Python 环境。首次使用需联网安装 [requirements.txt](requirements.txt) 中的依赖。请安装 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)，保留默认的 py 启动器或将 Python 加入 PATH。更新补丁请解压到新目录，避免旧文件或存档被覆盖。

## 装甲指挥官 II ｜ Armoured Commander II

在坦克里，一条“弃车”命令背后是几名跟着你一路打过来的乘员。选择从哪一方出发，也就选择了从哪一侧看这场战争。

**战役与界面预览版**　适配 Gregory Adam Scott 的 [公开源码 v3.0.2](https://github.com/sudasana/armcom2/tree/9d719b69f07ead5c11e690b651cc2efef77072ca)，与 [Steam 现行版](https://store.steampowered.com/app/1292020/) 分开运行。不要把这些文件覆盖到 Steam 目录。

- 译表共 1,272 个条目，含 103 个动态模板。覆盖本版本 10 场战役的名称、简介和阶段标题，以及主要菜单、乘员命令、技能、任务和天气等。保留原版快捷键。
- 本次新增 108 个条目。120 个单位中，93 个有原文简介，去重后的 90 段都已译成中文，涵盖全部 40 种可选座车。其余 27 个单位在原版中没有简介，仍留空。
- 保留原车型号，补译“萤火虫”“黑豹”等绰号。装甲栏用斜线分隔正面和侧面数值，炮塔和车体分行显示。玩家自定的车名和乘员绰号按原样显示。
- 战斗中可查看射界限制、穿甲判定、火力修正、乘员伤情、弃车救援和当日战果的中文说明。射击面板的“半数、全额、双倍”表示实际生效的火力。
- 战役结束后，游戏会在运行目录生成 `ArmCom2_Campaign_Log_*.txt`。中文战报按日期记录战果与事件，保留乘员姓名、座车型号和自定车名。导出使用 UTF-8。存档里的战斗日志仍保留原文。
- 修复了弹窗强制使用旧编码导致中文报错的问题，以及伤势恶化时因取不到受伤部位而中断的问题。没有修改命中、伤亡或救援概率。起名提示已翻译，输入仍受原版字符范围限制。
- 建议选 16×16 字号，使用随包的点阵字体。小字号模式会尝试调用系统中文字体。需要换字体时可将环境变量 `ARMCOM_CJK` 指向本机字体文件。

**测试范围**　在 Windows、Python 3.12 和 SDL 无窗口模式下，使用 16×16 和 14×14 两种字号，分别核对了 10 场战役的 54 个选车项、40 种座车的战役日历页和 120 个单位的资料窗。另在波兰战役中测试了装载弹药、进入作战地图、保存及恢复战斗。通过设定敌军、伤情和判定值，检查了游戏弹窗、射击与穿甲结果、乘员报告、离车救援、五种当日结局、日志界面及战报导出。尚未逐场通关。部分军衔、图片标题和零散提示仍保留原文。

### Windows 快速开始

双击 `play_armcom2.cmd`。首次运行会从作者的 GitHub 下载指定源码，核对各文件的 SHA-256 并生成独立的 `ArmCom2-zh` 文件夹。以后双击同一个文件即可启动。

如果下载慢，可先把[指定版本源码包](https://codeload.github.com/sudasana/armcom2/zip/9d719b69f07ead5c11e690b651cc2efef77072ca)保存为 `armcom2.zip`，放在启动脚本旁。不要解压这个源码包。

<details>
<summary>手动安装与启动（PowerShell）</summary>

在补丁目录执行以下命令。已有本地源码包时，把第三行的 `--download` 换为 `armcom2.zip`。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe armcom2.py --download
cd ArmCom2-zh
..\.venv\Scripts\python.exe armcom2.py
```

下次从补丁目录执行最后两行即可。构建器会拒绝覆盖已有目录。
</details>

**升级与存档**　关游戏后备份 `ArmCom2-zh/saved_campaigns` 和想保留的战报。在新目录构建并退出游戏，再把自己旧版 `saved_campaigns` 下的战役子目录复制到新目录的同一位置，遇到同名文件请勿覆盖。只实测过上一版补丁生成的一份 3.0.2 波兰战役测试存档，可续战、保存并再次读取。未验证其他游戏版本的存档。只使用自己本机生成的存档。

**卸载**　确认备份完毕后，移走独立补丁目录即可。构建器不会修改原始源码包。

## .Forty-Five ｜ 西部卡牌冒险

你手里的牌是一颗颗子弹。先装哪一格，弹巢往哪边转，都会改变下一枪。边境上的人也各有说辞，行商忙着推销咒弹，女巫只想夺回家园。

**卡牌与对白预览版**　请自备原作。最容易复现测试环境的是作者发布的 [GitHub v1.0 便携版](https://github.com/blueUserRed/forty-five/releases/tag/v1.0)。下载发行附件 `forty-five-v1.0.zip` 并解压。该版本仍处于早期开发阶段，缺少部分地区和设置。[Steam 版](https://store.steampowered.com/app/2691350/FortyFive/) 更新较多，请先检查版本是否匹配。

| 匹配的原版 | 译文 | 实际替换 | 牌名 | 悬浮说明关键词 |
| --- | ---: | ---: | ---: | ---: |
| [v1.0 源码](https://github.com/blueUserRed/forty-five/tree/v1.0) 对应的便携版 rc240227 | 356 条 | 399 处 | 58 | 11 |
| [公开配置 9ab0d85](https://github.com/blueUserRed/forty-five/tree/9ab0d85eb94876d5a554208460cf91e3fedb5868) | 425 条 | 480 处 | 75 | 12 |

两版共用许多对白，条数分别统计。工具自动选表。比如亡灵弹离开弹巢后，4 号位的子弹在 v1.0 增加 10 点伤害，在后一版增加 6 点。请勿混用两个版本生成的补丁和备份。

- 翻译涵盖卡牌效果、卡面短文、人物对白、选项、教程与部分界面。此次还修订了 51 条旧译，包括寄往塞勒姆的家书、行商的招呼和女巫的警告。保留图标、数值变量和特效标记，省略两处英文单复数后缀。
- 在独立副本中使用便携版程序自带的配置解析器读取 20 份中文配置，按原版规则验证其中 17 份，检查悬浮说明和 5 套字体。用随版示例存档测试了读写，未使用玩家存档。两套方案都验证了生成与还原，修改的 30 个文件还原后与原文件逐字节一致。后一版的测试使用源码中的配置和字体索引，以及与索引匹配的 v1.0 字体底图。
- 已按卡牌说明框宽度检查断行。未启动完整图形流程，未实测 Steam 现行版、真实进度存档或全程通关。图片按钮、部分程序内提示和少量制作名单仍为英文。

### 生成、安装与还原

1. 退出游戏，先备份存档，建议在游戏副本上试用。便携版选择解压出的 `forty-five-rc240227`。其他版本找到同时含有 `config/cards.onj`、`maps`、`screens` 和 `fonts` 的目录。
2. 双击 `build_forty_five.cmd`，在窗口中选取资源目录。程序只读原版文件，在补丁旁生成 `FortyFive-ZH`。如提示版本不匹配、缺少原版图片或目录已存在，请保留原文件，勿强制覆盖。
3. 确认生成成功后，将 `FortyFive-ZH/zh` **里面的四个文件夹**复制到对应的资源目录，合并文件夹并替换同名文件。请保留 `FortyFive-ZH/original` 中的备份。
4. 还原时退出游戏，用 `original` 中的四个文件夹按相同方式覆盖。只对制作备份时的同一版本这么做。游戏更新后，请重新解压匹配的原版或在 Steam 验证文件完整性，再生成补丁。

<details>
<summary>只检查版本，或手动指定输出路径（PowerShell）</summary>

在补丁目录执行。请把示例路径换成自己的游戏路径。第一行只检查配置、标签和译文匹配情况，跳过字体图片，也不写入游戏目录。

```powershell
py -3.12 forty_five.py "D:\Games\Forty-Five" --check
.\prepare.cmd
.\.venv\Scripts\python.exe forty_five.py "D:\Games\Forty-Five" --output ".\FortyFive-ZH-test"
```

</details>

## 译文选读

| 场景 | 原文或语境 | 简体中文 |
| --- | --- | --- |
| 战役日历 | 坦克陷车，脱困失败 | 坦克仍未脱困。 |
| 战斗报告 | 弹片擦伤炮手，造成眩晕 | 炮手被擦伤，陷入眩晕。 |
| 侦察报告 | 敌方反坦克步枪组发现玩家的座车 | 我车已被反坦克步枪组发现！ |
| 巨弹 | 对着塞进左轮的大号子弹发问 | 别问怎么塞进去的。反正塞进去了。 |
| 水弹镇 | 行商介绍自己的生意 | 瞧见那边的铺子没？我开的，专卖咒术子弹。棺材嘛，也能预订。 |
| 塞勒姆 | 女巫拦住来客 | 你们闯进来，抢走了一切。这里原是我们的家。 |

战斗消息先交代结果，尽量让人一眼看清下一步。人物对白随身份和处境调整语气。改动术语时，请同时核对技能说明、悬浮提示和教程。

## 来源与许可

补丁代码与译文按 [GPL v3](LICENSE) 发布，原作版权归各自作者。对原作的修改在本地生成，包括适配新版 tcod、中文换行和逐格显示。游戏资源未打包。字体单独按 SIL OFL 1.1 授权，已按所需字符裁剪并更名，无需安装到系统。

- `IndiePixel16.ttf` 来自 yzdnn 的[秋叶圆体 16](https://github.com/yzdnn/QiuYeYuanTi-16/tree/45d831c5cf2e27c19907a7edf02fc2aa1183ce7d)，见 [OFL-Pixel.txt](OFL-Pixel.txt)。
- `IndieSansCN.otf` 来自 Adobe 的[思源黑体 CN Medium](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN)，见 [OFL-Sans.txt](OFL-Sans.txt)。生成的字体图集保留玩家本地原版图像，请勿把本地生成目录和原版文件一并上传。

反馈时请注明游戏版本、所在界面、操作步骤和上下文。截图请先遮住用户名等个人信息。

