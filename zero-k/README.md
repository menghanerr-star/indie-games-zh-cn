# Zero-K · 单人战役档案

[返回游戏目录](https://github.com/menghanerr-star/indie-games-zh-cn) · [下载中文补丁](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.3.0/zero-k-zh-cn.zip) · [下载离线档案](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.3.0/Zero-K-Codex.html) · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

你在敌人的要塞里醒来，连谁开了第一枪都不知道。从一颗星球打到下一颗，翻看战后解锁的日志，试着拼出这场战争的来龙去脉。

**部分汉化 · Windows**　译完六类共 **53 篇战役档案**，另有星图、科技、指挥官配置、战绩和存档等界面的 **122 处文字**。英文菜单标签、星球简报、关内对白与战斗提示仍保留原文。适配指定版本的 Chobby 单人战役菜单，未验证 Steam 现行版。

## 查战术或读档案

[战役目标速查与战术建议](GUIDE.md)收录 71 颗星球和 196 项额外目标。用 Ctrl+F 搜星球英文名，或从 [Folsom 教学关](GUIDE.md#folsom) 开始。

解压补丁或单独下载离线档案，用浏览器打开 `Zero-K-Codex.html` 即可，无需安装游戏或 Python。按星球英文名或档案分类查找，点编号定位，再点条目展开。标题和正文默认隐藏，阅读页不读取进度，请按游戏中的解锁顺序阅读。

## 在游戏里使用

1. 准备一份能运行[原版 Zero-K](https://zero-k.info/Wiki/Download) 单人战役的**独立游戏副本**，保留原版和存档。确认副本里有游戏数据、地图、引擎和 `chobby_config.json`。请勿覆盖 Steam 目录里的文件。
2. 安装 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)，保留 Python 启动器或把 Python 加入 PATH。解压中文补丁，建议放在较短的路径下。
3. 下载[指定版本的 Chobby 源码 ZIP](https://github.com/ZeroK-RTS/Chobby/archive/8e0059231abe2ac1804503b2508dae8461c9c995.zip)，保留原名，不要解压。把它放在 `build_zero_k.cmd` 旁，双击脚本。约需 265 MiB 可用空间来生成菜单副本，字体已随包提供。
4. 把新生成的整个 `Chobby.sdd` 文件夹放到游戏**副本**的 `games` 下。若已有同名目录，请先移到别处保存。检查 `games/Chobby.sdd/modinfo.lua` 是否存在。
5. 在游戏副本根目录打开 PowerShell，用下方命令启动。依次进入 **Singleplayer → Campaign → Codex**，标题显示“战役档案”即已生效。拿下 Folsom 后可读《我怎么会在这里？》。

```powershell
$game = (Get-Location).Path
& '.\engine\105.1.1-841-g099e9d0\spring.exe' --isolation --isolation-dir="$game" --write-dir="$game" --menu 'Chobby $VERSION'
```

引擎目录名以本机为准。保留 `'Chobby $VERSION'` 的单引号和美元符号。按原版方式启动可能会加载其他版本的菜单。本补丁只供单人战役使用。

**存档与还原**　游戏副本里的进度在 `Saves/campaign/`，可在 **Profile → 存取进度** 中管理。还原时先退出游戏，备份新进度，移走本次生成的 `games/Chobby.sdd` 并放回先前保留的同名目录，或直接回到原版游玩。

<details>
<summary>版本、校验和常见问题</summary>

- 适配 [Chobby 8e00592](https://github.com/ZeroK-RTS/Chobby/tree/8e0059231abe2ac1804503b2508dae8461c9c995) 和其 [modinfo.lua 指定的引擎](https://github.com/ZeroK-RTS/Chobby/blob/8e0059231abe2ac1804503b2508dae8461c9c995/modinfo.lua)。脚本查找的文件名为 `Chobby-8e0059231abe2ac1804503b2508dae8461c9c995.zip`。它按文件名和内容核对源码，检查字体及许可，拒绝覆盖已有输出目录。
- 档案页为空时，先检查有没有已解锁的条目。找不到战役菜单时，请确认游戏副本内有官方启动器生成的 `chobby_config.json`，其中 `game` 为 `zk`。只下载菜单或引擎还缺少游戏本体和地图。
- 脚本会在旁边生成离线阅读页，已有同名页面时跳过。如需重建，请先移走旧文件。以下命令在补丁目录中运行，第一条只检查素材，第二条可单独生成阅读页。

```powershell
py -3.12 -I -B -X utf8 patch\build.py --check
py -3.12 -I -B -X utf8 patch\reader.py
```

- 补丁只在本机新建一份菜单。请勿上传生成的菜单、游戏文件或存档。反馈问题时请注明版本、窗口大小、界面缩放和出现问题的档案名。

</details>

<details>
<summary>测试范围与字体</summary>

在 Windows 上用指定的 Spring 引擎和隔离的测试入口加载了实际战役配置、Chili 界面和档案控件。六组窗口宽度与界面缩放组合中逐篇打开了全部 53 篇，检查了标题宽度、正文换行和字形缓存。未登录大厅、未进行联机或实机通关。用模拟进度验证了 71 颗星球的奖励与中英文存档往返。离线页包含 71 颗星球的索引，保留原作某篇档案中的藏头线索。

`IndieFrontierCN.otf` 取自 Adobe [思源黑体 CN Medium](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN)，经裁剪、调整字符映射并更名，随附 [SIL OFL 1.1](patch/OFL-Sans.txt)。无须在系统中安装。为适应旧引擎的纹理容量，菜单仅限制这款字体的字形采样尺寸，保留界面字号。补丁所用的文字均有字形，玩家自填姓名中的生僻字可能显示为方框。

</details>

<details>
<summary>原作者与许可</summary>

- [战役档案原作](https://github.com/ZeroK-RTS/Chobby/blob/8e0059231abe2ac1804503b2508dae8461c9c995/campaign/sample/codex.lua#L1)由 **ThornEel** 创作，上游标注 CC BY-NC-SA，未注明版本。[简中档案](patch/codex.zh-CN.json)及离线页中的中文译文由 menghanerr-star/indie-games-zh-cn 翻译整理，按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans) 提供。分享或改编时请保留署名、注明改动、仅作非商业使用并以相同方式共享。
- [原战役界面](https://github.com/ZeroK-RTS/Chobby/tree/8e0059231abe2ac1804503b2508dae8461c9c995/LuaMenu/widgets)由 **GoogleFrog、KingRaptor** 等人制作，相关控件分别标注 GPL v2 或更高版本、LGPL v2.1 或更高版本。[Chili 界面库](https://github.com/ZeroK-RTS/Chobby/tree/8e0059231abe2ac1804503b2508dae8461c9c995/libs/chiliui)保留原许可。脚本只在新副本内调整文字和中文字体加载。
- 本项目的构建脚本、离线页生成器和界面译文按 [GPL v3](https://github.com/menghanerr-star/indie-games-zh-cn/blob/main/LICENSE) 发布。档案译文、字体和游戏原作分别遵循各自的许可。

</details>
