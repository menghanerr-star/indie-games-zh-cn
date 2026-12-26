# 独立游戏汉化 · 简体中文补丁

[下载补丁包（ZIP）](https://github.com/menghanerr-star/indie-games-zh-cn/archive/refs/heads/main.zip) · [反馈错译或显示问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

这里收录值得慢慢玩的单机游戏。挑选作品时看重完整战役、人物和玩法，也在意中文放进原画面后，读起来是否舒服。仓库只提供非官方汉化工具、译文和配套字体。请先解压到一个可写的新目录。

## 装甲指挥官 II ｜ Armoured Commander II

在坦克里，一条“弃车”命令背后是几名跟着你一路打过来的乘员。选择从哪一方出发，也就选择了从哪一侧看这场战争。

**战役与界面预览版**　适配 Gregory Adam Scott 的 [公开源码 v3.0.2](https://github.com/sudasana/armcom2/tree/9d719b69f07ead5c11e690b651cc2efef77072ca)，与 [Steam 现行版](https://store.steampowered.com/app/1292020/) 分开运行。不要把这些文件覆盖到 Steam 目录。

- 798 条译文，覆盖本版本 10 场战役的名称、简介和阶段标题，以及主要菜单、乘员命令、技能、任务和天气等。保留原版快捷键。
- 在 Windows 的 Python 3.12 环境下用 SDL 无窗口模式测试了主菜单、设置、切换十场战役、选车、生成乘员和首日战役日历。未逐场通关。部分战斗消息、装备资料和图片标题仍为英文。
- 建议选 16×16 字号，使用随包的点阵字体。小字号模式会尝试调用系统中文字体。需要换字体时可将环境变量 `ARMCOM_CJK` 指向本机字体文件。

### Windows 快速开始

安装带有 py 启动器的 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)，双击 `play_armcom2.cmd`。首次运行会在当前目录建立独立的 Python 环境、安装依赖、从作者的 GitHub 下载指定源码并校验文件。以后双击同一个文件即可启动。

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

## 来源与许可

补丁代码与译文按 [GPL v3](LICENSE) 发布，原作版权归各自作者。对原作的修改在本地生成，包括适配新版 tcod、中文换行和逐格显示。游戏资源未打包。字体单独按 SIL OFL 1.1 授权，已按所需字符裁剪并更名，无需安装到系统。

- `IndiePixel16.ttf` 来自 yzdnn 的[秋叶圆体 16](https://github.com/yzdnn/QiuYeYuanTi-16/tree/45d831c5cf2e27c19907a7edf02fc2aa1183ce7d)，见 [OFL-Pixel.txt](OFL-Pixel.txt)。

反馈时请注明游戏版本、所在界面、操作步骤和上下文。截图请先遮住用户名等个人信息。

