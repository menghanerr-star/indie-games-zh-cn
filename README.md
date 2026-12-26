# 独立游戏简中补丁

[全部发行版](https://github.com/menghanerr-star/indie-games-zh-cn/releases) · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

**只下载想玩的那一款。** 正式版点游戏名查看说明，测试版见下方独立分区。补丁不含游戏本体，更新前请备份存档。

## 单机游戏

### 正式版

| 游戏 | 适配版本 | 汉化范围 | 下载 |
| --- | --- | --- | --- |
| [Zero-K](zero-k/) · 即时战略 | Chobby `8e00592` 离线副本 | 53 篇战役档案、部分战役菜单，另附 [71 关中文指南](zero-k/GUIDE.md) | [ZIP](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.3.0/zero-k-zh-cn.zip) |
| [装甲指挥官 II](armoured-commander-ii/) · 回合制战术 | 公开源码 3.0.2 | 10 场战役、车组、单位简介、战斗提示与战报 | [ZIP](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.2.0/armoured-commander-ii-zh-cn.zip) |
| [.Forty-Five](forty-five/) · 西部卡牌冒险 | 便携版 v1.0、公开配置 `9ab0d85` | 卡牌、教程、人物对白和部分动态提示 | [ZIP](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.2.0/forty-five-zh-cn.zip) |

以上三款均为部分汉化。Windows 构建脚本使用 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)。请按对应版本安装，未验证 Steam 现行版。只想读 Zero-K 档案，可直接打开 ZIP 里的 `Zero-K-Codex.html`，含剧情剧透。

### 测试版

**[经典马拉松 · Classic Marathon（1994）](https://alephone.lhowon.org/games/marathon.html)**　·　科幻射击　·　[中文终端补丁](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.4.0-preview.3/classic-marathon-zh-cn.zip)　·　[安装说明](https://github.com/menghanerr-star/indie-games-zh-cn/releases/tag/v0.4.0-preview.3)

初代单人战役的 62 份终端记录和 41 处定位提示已译成简体中文。菜单与操作栏仍为英文。用浏览器离线打开包内的 `Start.html`，选思源黑体或秋叶圆体，再载入原版 `Map.scen` 生成独立地图。

以 Aleph One 1.11.1 的 Windows 独立版为准，已抽查游戏内显示，尚未逐关通关。**中文地图会停用 Steam 成就，需单独开档。**

## 大型剧情模组 · 测试版

[本版安装要求与更新说明](https://github.com/menghanerr-star/indie-games-zh-cn/releases/tag/v0.4.0-preview.2)　·　两款均已做离线检查，尚未在游戏内实测。

| 模组 | 需要准备 | 汉化范围 | 下载 |
| --- | --- | --- | --- |
| [阿克洛斯 · Archolos](https://store.steampowered.com/app/1467450/) | 《哥特王朝 II：黄金版》、Steam 英语版 2.0.1、Gothic TTF | 第一章开篇至取药返家，含支线与共用对白，共 4,270 个配音编号。选项和日志保留英文 | [字幕包](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.4.0-preview.2/archolos-zh-cn.zip) |
| [幽浮档案 · The X-Com Files](https://github.com/SolariusScorch/XComFiles/releases/tag/4.2) | 1994 年《幽浮》、OXCE 8.6、战役 4.2 | 战役词表 9,820 项，另补译或修订 1,065 项引擎文本，附像素字库 | [汉化包](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.4.0-preview.2/x-com-files-zh-cn.zip) |

**单独阅读**　[《幽浮档案》中文外勤手册](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.4.0-preview.2/XCF-Casebook.html) 可以离线打开，按九个分类检索 2,432 份记录，支持收藏、夜间模式和字号调整。默认显示 44 份入门教程，其他分类含剧透。

## 社区战役

| 战役 | 所需游戏 | 汉化范围 | 下载 |
| --- | --- | --- | --- |
| [烈火初啼 · A Fiery Birth](wesnoth/a-fiery-birth/) | 韦诺之战 1.18 或 1.20，战役 2.0.1 | 9 场战斗与尾声、分支对白、教学和成就 | [ZIP](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.3.0/a-fiery-birth-zh-cn.zip) |

《韦诺之战》本体已有简中。先在“附加组件”中安装这部社区战役，再按说明放入一个语言文件，无需 Python。

## 反馈与许可

遇到问题，请在 [Issues](https://github.com/menghanerr-star/indie-games-zh-cn/issues) 写明游戏版本、界面和重现步骤。截图请遮住个人信息。

除各目录和发行包另有说明外，补丁代码与译文按 [GPL v3](LICENSE) 发布。Zero-K 档案译文按 CC BY-NC-SA 4.0 发布，《烈火初啼》译包按 GPL v2 发布。字体采用 SIL OFL 1.1。

《海上来客》译本按 GothicMOD Lizenz 1.0 发布。The X-Com Files 战役译文和外勤手册按 CC BY-NC 4.0 发布，引擎译文和字体映射按 GPL v3 或更高版本发布。原作版权归各自作者，署名与许可见各游戏目录或发行包。

《经典马拉松》为非官方、非商业玩家补丁。游戏内容和衍生译文不适用本仓库默认的 GPL 许可。请自备原版游戏，勿转发生成的完整地图。详见[原作数据说明](https://github.com/Aleph-One-Marathon/data-marathon)。
