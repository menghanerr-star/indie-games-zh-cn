# .Forty-Five · 西部卡牌冒险

[返回游戏目录](https://github.com/menghanerr-star/indie-games-zh-cn) · [下载补丁](https://github.com/menghanerr-star/indie-games-zh-cn/releases)（`forty-five-zh-cn.zip`） · [反馈问题](https://github.com/menghanerr-star/indie-games-zh-cn/issues)

你手里的牌是一颗颗子弹。先装哪一格，弹巢往哪边转，都会改变下一枪。边境上的人也各有说辞，行商忙着推销咒弹，女巫只想夺回家园。

**卡牌与对白预览版**　请自备原作。最容易复现测试环境的是作者发布的 [GitHub v1.0 便携版](https://github.com/blueUserRed/forty-five/releases/tag/v1.0)。下载发行附件 `forty-five-v1.0.zip` 并解压。该版本仍处于早期开发阶段，缺少部分地区和设置。[Steam 版](https://store.steampowered.com/app/2691350/FortyFive/) 更新较多，请先检查版本是否匹配。

## 安装与启动

需要 [Python 3.12（64 位）](https://www.python.org/downloads/windows/)。解压到新目录后，从本页同级目录启动。首次运行会在 `patch/.venv` 中安装[所需依赖](patch/requirements.txt)。请保留整个 `patch` 文件夹。

1. 退出游戏，先备份存档，建议在游戏副本上试用。便携版选择解压出的 `forty-five-rc240227`。其他版本找到同时含有 `config/cards.onj`、`maps`、`screens` 和 `fonts` 的目录。
2. 双击 `build_forty_five.cmd`，在窗口中选取资源目录。程序只读原版文件，在补丁旁生成 `FortyFive-ZH`。如提示版本不匹配、缺少原版图片或目录已存在，请保留原文件，勿强制覆盖。
3. 确认生成成功后，将 `FortyFive-ZH/zh` **里面的四个文件夹**复制到对应的资源目录，合并文件夹并替换同名文件。请保留 `FortyFive-ZH/original` 中的备份。
4. 还原时退出游戏，用 `original` 中的四个文件夹按相同方式覆盖。只对制作备份时的同一版本这么做。游戏更新后，请重新解压匹配的原版或在 Steam 验证文件完整性，再生成补丁。

<details>
<summary>只检查版本，或手动指定输出路径（PowerShell）</summary>

在含有启动脚本的游戏补丁文件夹执行。请把示例路径换成自己的游戏路径。第一行只检查配置、标签和译文匹配情况，跳过字体图片，也不写入游戏目录。

```powershell
py -3.12 patch\forty_five.py "D:\Games\Forty-Five" --check
.\patch\prepare.cmd
.\patch\.venv\Scripts\python.exe patch\forty_five.py "D:\Games\Forty-Five" --output ".\FortyFive-ZH-test"
```
</details>

## 汉化范围与测试

| 匹配的原版| 译文 | 实际替换 | 牌名 | 悬浮说明关键词 |
| --- | ---: | ---: | ---: | ---: |
| [v1.0 源码](https://github.com/blueUserRed/forty-five/tree/v1.0) 对应的便携版 rc240227 | 356 条 | 399 处 | 58 | 11 |
| [公开配置 9ab0d85](https://github.com/blueUserRed/forty-five/tree/9ab0d85eb94876d5a554208460cf91e3fedb5868) | 425 条 | 480 处 | 75 | 12 |

两版共用许多对白，条数分别统计。工具自动选表。比如亡灵弹离开弹巢后，4 号位的子弹在 v1.0 增加 10 点伤害，在后一版增加 6 点。请勿混用两个版本生成的补丁和备份。

- 翻译涵盖卡牌效果、卡面短文、人物对白、选项、教程与部分界面。此次还修订了 51 条旧译，包括寄往塞勒姆的家书、行商的招呼和女巫的警告。保留图标、数值变量和特效标记，省略两处英文单复数后缀。
- 在独立副本中使用便携版程序自带的配置解析器读取 20 份中文配置，按原版规则验证其中 17 份，检查悬浮说明和 5 套字体。用随版示例存档测试了读写，未使用玩家存档。两套方案都验证了生成与还原，修改的 30 个文件还原后与原文件逐字节一致。后一版的测试使用源码中的配置和字体索引，以及与索引匹配的 v1.0 字体底图。
- 已按卡牌说明框宽度检查断行。未启动完整图形流程，未实测 Steam 现行版、真实进度存档或全程通关。图片按钮、部分程序内提示和少量制作名单仍为英文。

## 译文选读

| 场景 | 原文或语境 | 简体中文 |
| --- | --- | --- |
| 巨弹 | 对着塞进左轮的大号子弹发问 | 别问怎么塞进去的。反正塞进去了。 |
| 水弹镇 | 行商介绍自己的生意 | 瞧见那边的铺子没？我开的，专卖咒术子弹。棺材嘛，也能预订。 |
| 塞勒姆 | 女巫拦住来客 | 你们闯进来，抢走了一切。这里原是我们的家。 |

## 许可

代码与译文按 [GPL v3](https://github.com/menghanerr-star/indie-games-zh-cn/blob/main/LICENSE) 发布。原作版权归各自作者。中文字体已裁剪并更名，无需安装到系统。

`IndieSansCN.otf` 来自 Adobe 的[思源黑体 CN Medium](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN)，见 [OFL-Sans.txt](patch/OFL-Sans.txt)。生成的字体图集保留玩家本地原版图像，请勿把本地生成目录和原版文件一并上传。
