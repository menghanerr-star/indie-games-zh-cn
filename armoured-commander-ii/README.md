# 装甲指挥官 II · Armoured Commander II

[返回游戏目录](https://github.com/menghanerr-star/indie-games-zh-cn) · [下载补丁](https://github.com/menghanerr-star/indie-games-zh-cn/releases)（`armoured-commander-ii-zh-cn.zip`） · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

在坦克里，一条“弃车”命令背后是几名跟着你一路打过来的乘员。选择从哪一方出发，也就选择了从哪一侧看这场战争。

**战役与界面预览版**　适配 Gregory Adam Scott 的 [公开源码 v3.0.2](https://github.com/sudasana/armcom2/tree/9d719b69f07ead5c11e690b651cc2efef77072ca)，与 [Steam 现行版](https://store.steampowered.com/app/1292020/) 分开运行。不要把这些文件覆盖到 Steam 目录。

## 安装与启动

需要 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)。解压到新目录后，从本页同级目录启动。首次运行会在 `patch/.venv` 中安装[所需依赖](patch/requirements.txt)。请保留整个 `patch` 文件夹。

双击 `play_armcom2.cmd`。首次运行会从作者的 GitHub 下载指定源码，核对各文件的 SHA-256 并生成独立的 `ArmCom2-zh` 文件夹。以后双击同一个文件即可启动。

如果下载慢，可先把[指定版本源码包](https://codeload.github.com/sudasana/armcom2/zip/9d719b69f07ead5c11e690b651cc2efef77072ca)保存为 `armcom2.zip`，放在启动脚本旁。不要解压这个源码包。

<details>
<summary>手动构建与启动（PowerShell）</summary>

在本游戏补丁目录执行。已有源码包时，把 `--download` 换为 `armcom2.zip`。

```powershell
.\patch\prepare.cmd
.\patch\.venv\Scripts\python.exe patch\armcom2.py --download
Set-Location .\ArmCom2-zh
..\patch\.venv\Scripts\python.exe armcom2.py
```

</details>

## 存档与卸载

**升级与存档**　关游戏后备份 `ArmCom2-zh/saved_campaigns` 和想保留的战报。在新目录构建并退出游戏，再把自己旧版 `saved_campaigns` 下的战役子目录复制到新目录的同一位置，遇到同名文件请勿覆盖。只实测过上一版补丁生成的一份 3.0.2 波兰战役测试存档，可续战、保存并再次读取。未验证其他游戏版本的存档。只使用自己本机生成的存档。

**卸载**　确认备份完毕后，移走独立补丁目录即可。构建器不会修改原始源码包。

## 汉化范围与测试

- 译表共1,272 个条目，含 103 个动态模板。覆盖本版本 10 场战役的名称、简介和阶段标题，以及主要菜单、乘员命令、技能、任务和天气等。保留原版快捷键。
- 120 个单位中，93 个有原文简介，去重后的 90 段都已译成中文，涵盖全部 40 种可选座车。其余 27 个单位在原版中没有简介，仍留空。
- 保留原车型号，补译“萤火虫”“黑豹”等绰号。装甲栏用斜线分隔正面和侧面数值，炮塔和车体分行显示。玩家自定的车名和乘员绰号按原样显示。
- 战斗中可查看射界限制、穿甲判定、火力修正、乘员伤情、弃车救援和当日战果的中文说明。射击面板的“半数、全额、双倍”表示实际生效的火力。
- 战役结束后，游戏会在运行目录生成 `ArmCom2_Campaign_Log_*.txt`。中文战报按日期记录战果与事件，保留乘员姓名、座车型号和自定车名。导出使用 UTF-8。存档里的战斗日志仍保留原文。
- 修复了弹窗强制使用旧编码导致中文报错的问题，以及伤势恶化时因取不到受伤部位而中断的问题。没有修改命中、伤亡或救援概率。起名提示已翻译，输入仍受原版字符范围限制。
- 建议选 16×16 字号，使用随包的点阵字体。小字号模式会尝试调用系统中文字体。需要换字体时可将环境变量 `ARMCOM_CJK` 指向本机字体文件。

**测试范围**　在 Windows、Python 3.12 和 SDL 无窗口模式下，使用 16×16 和 14×14 两种字号，分别核对了 10 场战役的 54 个选车项、40 种座车的战役日历页和 120 个单位的资料窗。另在波兰战役中测试了装载弹药、进入作战地图、保存及恢复战斗。通过设定敌军、伤情和判定值，检查了游戏弹窗、射击与穿甲结果、乘员报告、离车救援、五种当日结局、日志界面及战报导出。尚未逐场通关。部分军衔、图片标题和零散提示仍保留原文。

## 译文选读

| 场景 | 原文或语境 | 简体中文 |
| --- | --- | --- |
| 战役日历 | 坦克陷车，脱困失败 | 坦克仍未脱困。 |
| 战斗报告 | 弹片擦伤炮手，造成眩晕 | 炮手被擦伤，陷入眩晕。 |
| 侦察报告 | 敌方反坦克步枪组发现玩家的座车 | 我车已被反坦克步枪组发现！ |

## 许可

代码与译文按 [GPL v3](https://github.com/menghanerr-star/indie-games-zh-cn/blob/main/LICENSE) 发布。原作版权归各自作者。中文字体已裁剪并更名，无需安装到系统。

`IndiePixel16.ttf` 来自 yzdnn 的[秋叶圆体 16](https://github.com/yzdnn/QiuYeYuanTi-16/tree/45d831c5cf2e27c19907a7edf02fc2aa1183ce7d)，见 [OFL-Pixel.txt](patch/OFL-Pixel.txt)。
