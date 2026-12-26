# 独立游戏汉化 · 简体中文补丁

[下载补丁包（ZIP）](https://github.com/menghanerr-star/indie-games-zh-cn/archive/refs/heads/main.zip) · [反馈错译或显示问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

这里收录值得慢慢玩的单机游戏。挑选作品时看重完整战役、人物和玩法，也在意中文放进原画面后，读起来是否舒服。仓库只提供非官方汉化工具、译文和配套字体。请先解压到一个可写的新目录。

| 作品 | 当前版本 | Windows 入口 |
| --- | --- | --- |
| 装甲指挥官 II | 战役与界面预览版，适配公开源码 3.0.2 | 双击 `play_armcom2.cmd` |
| .Forty-Five | 卡牌与对白实验版，需自备匹配的原版游戏 | 双击 `build_forty_five.cmd` |

两个入口共用一个独立的 Python 环境。首次使用需联网安装 [requirements.txt](requirements.txt) 中的依赖。请安装 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)，保留默认的 py 启动器或将 Python 加入 PATH。更新补丁请解压到新目录，避免旧文件或存档被覆盖。

## 装甲指挥官 II ｜ Armoured Commander II

在坦克里，一条“弃车”命令背后是几名跟着你一路打过来的乘员。选择从哪一方出发，也就选择了从哪一侧看这场战争。

**战役与界面预览版**　适配 Gregory Adam Scott 的 [公开源码 v3.0.2](https://github.com/sudasana/armcom2/tree/9d719b69f07ead5c11e690b651cc2efef77072ca)，与 [Steam 现行版](https://store.steampowered.com/app/1292020/) 分开运行。不要把这些文件覆盖到 Steam 目录。

- 896 条译文，含 54 种动态消息。覆盖本版本 10 场战役的名称、简介和阶段标题，以及主要菜单、乘员命令、技能、任务和天气等。保留原版快捷键。
- 这次新增 63 条，补译了行军时间、敌我双方的侦察报告、火力结算、空袭、炮击和部分战斗日志。车组栏用“探身”和“闭舱”表示乘员状态。
- 在 Windows 的 Python 3.12 环境下用 SDL 无窗口模式测试了主菜单、设置、切换十场战役、选车、生成乘员和首日战役日历。另在波兰战役中装载弹药、进入作战地图，在设定敌军强度的测试场景里保存和读取战斗进度，核对了座车、车长、单位数量及战斗阶段。部分战斗消息、装备资料和图片标题仍为英文。未逐场通关，也未验证跨版本存档。
- 建议选 16×16 字号，使用随包的点阵字体。小字号模式会尝试调用系统中文字体。需要换字体时可将环境变量 `ARMCOM_CJK` 指向本机字体文件。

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

**存档与卸载**　先关游戏，备份 `ArmCom2-zh/saved_campaigns`，再移走独立的补丁目录。升级时另建目录，保留旧版和存档。

## .Forty-Five ｜ 西部卡牌冒险

你手里的牌是一颗颗子弹。先装哪一格，弹巢往哪边转，都会改变下一枪。边境上的人也各有说辞，行商忙着推销咒弹，女巫只想夺回家园。

**实验版**　根据 [Four in a Chamber 的公开配置 9ab0d85](https://github.com/blueUserRed/forty-five/tree/9ab0d85eb94876d5a554208460cf91e3fedb5868) 制作。需要自行获取[免费原作](https://store.steampowered.com/app/2691350/FortyFive/)。这是一款有路线与结尾的卡牌游戏，剧情以沿途对话和卡牌短文为主，部分区域仍有开发中的提示。

- 425 条译文在 20 个配置文件中命中 480 处，涉及 75 个卡牌标题、效果、卡牌短文、人物对白、选项、教程、设置、结算和制作名单。数字指令和图标标记保持不变，英文单复数后缀在中文中省略。
- 检查了 12 个悬浮说明关键词与卡牌标签的对应关系。使用原始字体索引与**模拟底图**验证了 5 套字形表、图集边界和备份一致性。公开源码缺少配套字体图片及[部分发行资源](https://github.com/blueUserRed/forty-five/blob/9ab0d85eb94876d5a554208460cf91e3fedb5868/project_setup_and_build.md)，尚未在 Steam 发行版中实测。图片按钮、部分程序内提示仍为英文，窄框中的换行、文字大小与特效还需验证。

### 生成、安装与还原

1. 退出游戏，在 Steam 的本地文件中找到含有 `config/cards.onj`、`maps`、`screens` 和 `fonts` 的资源目录。建议先复制一份游戏，在副本上试用。
2. 双击 `build_forty_five.cmd`，在窗口中选取资源目录。程序只读原版文件，在补丁旁生成 `FortyFive-ZH`。如提示版本不匹配、缺少原版图片或目录已存在，请保留原文件，勿强制覆盖。
3. 确认生成成功后，将 `FortyFive-ZH/zh` **里面的四个文件夹**复制到对应的资源目录，合并文件夹并替换同名文件。请保留 `FortyFive-ZH/original` 中的备份。
4. 还原时退出游戏，用 `original` 中的四个文件夹按相同方式覆盖。只对制作备份时的同一版本这么做。游戏更新后请用 Steam 验证文件完整性，重新生成补丁。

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
| 水弹镇 | 行商介绍自己的生意 | 那边是我的店，卖咒术子弹。棺材嘛，也能预订。 |

战斗消息先交代结果，尽量让人一眼看清下一步。人物对白随身份和处境调整语气。改动术语时，请同时核对技能说明、悬浮提示和教程。

## 来源与许可

补丁代码与译文按 [GPL v3](LICENSE) 发布，原作版权归各自作者。对原作的修改在本地生成，包括适配新版 tcod、中文换行和逐格显示。游戏资源未打包。字体单独按 SIL OFL 1.1 授权，已按所需字符裁剪并更名，无需安装到系统。

- `IndiePixel16.ttf` 来自 yzdnn 的[秋叶圆体 16](https://github.com/yzdnn/QiuYeYuanTi-16/tree/45d831c5cf2e27c19907a7edf02fc2aa1183ce7d)，见 [OFL-Pixel.txt](OFL-Pixel.txt)。
- `IndieSansCN.otf` 来自 Adobe 的[思源黑体 CN Medium](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN)，见 [OFL-Sans.txt](OFL-Sans.txt)。生成的字体图集保留玩家本地原版图像，请勿把本地生成目录和原版文件一并上传。

反馈时请注明游戏版本、所在界面、操作步骤和上下文。截图请先遮住用户名等个人信息。

