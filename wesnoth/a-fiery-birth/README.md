# 烈火初啼 · A Fiery Birth

[返回游戏目录](https://github.com/menghanerr-star/indie-games-zh-cn) · [下载中文语言包](https://github.com/menghanerr-star/indie-games-zh-cn/releases/download/v0.3.0/a-fiery-birth-zh-cn.zip) · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

《韦诺之战》单人社区战役 **A Fiery Birth 2.0.1** 的非官方简体中文补丁。对应 [1.18 附加组件目录](https://addons.wesnoth.org/1.18/) 和 [1.20 附加组件目录](https://addons.wesnoth.org/1.20/) 中的同一版战役。本体已有简体中文。

光明法师埃拉津向北方群山出发，想亲眼看看龙人究竟从何而来。一位年迈的蜥蜴人史家接待了他，故事从一头身中剧毒、独自守护龙蛋的火龙讲起。

共 9 场可玩战斗，含可跳过的序幕，另有一幕尾声。你要守住沼泽、猎取越冬的口粮，也要决定是让飞行部队独自迎战，还是在山峰之间架桥，让双方都能调动地面部队。

## 安装

1. 启动[《韦诺之战》](https://store.steampowered.com/app/599390/)，在游戏主菜单选择“附加组件”，搜索英文名 A Fiery Birth，先安装原战役。确认版本号是 2.0.1。
2. 将游戏语言切换为“简体中文”。点击主菜单的 **i**，打开“附加组件”目录。如果打开的是“用户数据”目录，再进入 `data/add-ons`。找到 `A_Fiery_Birth` 文件夹，确认里面已有 `_main.cfg`，然后退出游戏。[如何定位用户数据](https://wiki.wesnoth.org/EditingWesnoth)
3. 从补丁中取出 `fiery-birth.mo`，放到下方路径。缺少文件夹时自行新建。如果已有同名中文文件，请先将它备份到游戏目录外。只复制这一个文件，保留原战役目录和其他语言。
4. 重启游戏，在“战役”中选择**烈火初啼**。开场应出现“光明法师埃拉津手记　韦元450年”。联网的附加组件目录仍可能显示英文标题。

```text
用户数据/
└─ data/
   └─ add-ons/
      └─ A_Fiery_Birth/
         ├─ _main.cfg
         └─ translations/
            └─ zh_CN/
               └─ LC_MESSAGES/
                  └─ fiery-birth.mo
```

## 还原与更新

退出游戏，移除上图中新增的 `fiery-birth.mo`。如果之前备份过同名文件，将它放回原处。无需改动本体、战役脚本或存档。更新原战役后，先确认版本号，再检查补丁是否仍在。

## 译文与验证

覆盖菜单、九场战斗、独立尾声、三组新兵教学及九项成就。尾声保留推荐战役的英文名，方便玩家在附加组件管理器里检索。

- 两个发行包均核对了 270 条独立原文、340 处引用。已在隔离目录中验证语言包加载和移除，移除后原文件逐一校验一致。
- 未启动游戏实测，未通关。第 7 幕的归队选项按原文说明可恢复全部兵种的征募，原脚本中未找到本幕重新开放相关兵种的指令。补丁只改文字，实际可选兵种以游戏列表为准。

## 署名与许可

原战役由 Brian Rushton（Mathbrush）和 refumee 创作。简中译文由 indie-games-zh-cn 项目制作，修订于 2026 年 12 月 26 日。译包按 [GNU GPL 第 2 版](COPYING.txt) 提供，内含[可编辑的翻译源文件](fiery-birth.zh_CN.po)和编译后的语言包。原战役脚本、地图、美术、字体和本体均未打包。

如需自行编译，请在解压目录运行 GNU gettext 命令 `msgfmt --check -o fiery-birth-new.mo fiery-birth.zh_CN.po`。[官方翻译说明](https://wiki.wesnoth.org/GettextForTranslators)
