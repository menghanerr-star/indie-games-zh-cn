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

## 第一次出击

保留原版快捷键。下表按默认键盘布局说明，其他布局请看画面中的高亮按键。

| 所在界面 | 常用操作 |
| --- | --- |
| 战役日历 | 按 1 至 4 切换继续、车组、日志和医院。日志里用 W / S 上下翻阅，A / D 切换日期。 |
| 弹药装载 | X 默认装载，C 切换弹种，R 在车内备弹和待发弹架之间切换。D 装入，A 卸下。超装会增加战车被击毁时乘员受伤的风险。 |
| 作战地图 | 按 3 进入行军菜单。按图上的字母键选方向，查看耗时和支援选项。再按同一个字母键取消选择。 |
| 战斗 | 空格结束阶段。射击阶段用 W / S 选择武器，A / D 切换目标，F 开火。留意我车是否暴露、弹药来源和再射概率。 |

建议使用随包的 16×16 点阵字体。14×14 小字号优先调用系统中文字体，找不到时使用随包字体。要指定字体，可把环境变量 `ARMCOM_CJK` 设为本机字体文件的路径。

## 汉化范围

**部分汉化**　译表有 1,411 个条目，含 119 个动态模板。图片标题、部分缩写和零散提示仍为英文。起名提示已翻译，输入仍受原版字符范围限制。

| 内容 | 已汉化部分 |
| --- | --- |
| 战役 | 10 场战役的名称、简介、阶段标题、任务、天气和行军指令。支援开关会显示当前状态。 |
| 车组 | 8 国军衔、24 种勋章、28 项技能、17 条乘员命令，以及晋升、养伤、归队和调任提示。 |
| 单位 | 120 个单位中，93 个有原文简介，去重后的 90 段全部译出，涵盖 40 种可选座车。保留原车型号，补译“萤火虫”“黑豹”等绰号。 |
| 战斗 | 侦察、射界限制、穿甲判定、火力修正、伤情、弃车救援和当日战果。装甲栏按正面 / 侧面列数值，射击栏的“半数、全额、双倍”指实际生效的火力。 |

战役结束后，游戏会在运行目录生成 `ArmCom2_Campaign_Log_*.txt`。中文战报按日期记录战果与事件，保留人名、座车型号和自定车名。导出使用 UTF-8，存档里的日志保留原文。

## 测试与已知限制

在 Windows、Python 3.12 和 SDL 无窗口模式下做了界面与流程测试，未逐场通关，未验证 Steam 现行版。修复了点阵字上沿裁切、中文弹窗编码、长日志翻页和部分会中断游戏的界面错误，包括战友阵亡后请求补给时的报错。未改动命中、伤亡和救援概率。

<details>
<summary>查看测试范围</summary>

- 用两种字号检查了 124 个战役日历阶段、54 个选车项、40 种座车的日历页和 120 个单位的资料窗。随包字体及小字号回退字体的 1,125 个非 ASCII 字形均做了图块对照。
- 检查 56 个军衔显示项、48 次晋升显示和 36 个授勋门槛。测试了学习技能与取消操作、无人住院时的菜单、三种休养时长、伤员补缺和替换在岗乘员。
- 用独立的波兰战役测试档进入作战地图、装弹、补给并恢复战斗。按设定的敌军、伤情和判定值核对 7 个战斗阶段、射击与穿甲结果、离车救援、五种当日结局及战报导出。
- 另用测试数据检查侦察与支援开关的 48 种组合、敌军已识别和未识别时的信息、69 条日志的翻页与跨日切换。没有使用玩家的存档。

</details>

## 译文选读

| 场景 | 原文或语境 | 简体中文 |
| --- | --- | --- |
| 战役日历 | 坦克陷车，脱困失败 | 坦克仍未脱困。 |
| 战斗报告 | 弹片擦伤炮手，造成眩晕 | 炮手被擦伤，陷入眩晕。 |
| 侦察报告 | 敌方反坦克步枪组发现玩家的座车 | 我车已被反坦克步枪组发现！ |

## 许可

代码与译文按 [GPL v3](https://github.com/menghanerr-star/indie-games-zh-cn/blob/main/LICENSE) 发布。原作版权归各自作者。中文字体已裁剪并更名，无需安装到系统。

`IndiePixel16.ttf` 来自 yzdnn 的[秋叶圆体 16](https://github.com/yzdnn/QiuYeYuanTi-16/tree/45d831c5cf2e27c19907a7edf02fc2aa1183ce7d)，见 [OFL-Pixel.txt](patch/OFL-Pixel.txt)。
