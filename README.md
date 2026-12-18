[English](README.en.md)

像素方块是一套方块感十足的像素风主题：直角卡片、硬边框、方形勾选框，配上草地纹理与草绿点缀，像回到最初的存档点。

包含浅色「白昼」与深色「地底」两套配色、23 个替换图标、像素中文字体、低饱和像素石砖背景，以及勾选完成、解锁事项、清空清单三种 8-bit 音效。

v1.2.0：背景改为低饱和的像素石砖，退成安静的舞台，不抢任务内容；移除空状态宝石图与页头条带，把点缀转移到交互高频处——选中行、左栏选中项与按下按钮现在有草绿选中底色，点缀跟着注意力走。v1.1.0 则统一了侧栏/内容/卡片的色阶与清晰度。

## 使用

在 NextTodo 的「设置 → 外观」里选择「像素方块」。勾选完成时要响，需要在「设置 → 完成音效」里选「主题音效」；解锁与清空「接下来」的音效，需要在完成音效下面打开「主题的其他音效」，默认关。

主题基于内置的 plain，深浅色、系统字号和界面语言都会自动跟随。

## 开发

须安装 Node.js 22.12 或更新的版本。

1. `npm install`
2. `npm run build` 打出 `dist/nexttodo-pixel-blocks-1.2.0.zip`（文件名随 `plugin.json` 的 `version` 自动变；同时生成 `dist/plugin.zip` 给发布流程用）
3. 在「设置 → 插件 → 添加插件 → 从文件安装」里选带版本号的那个包试用
4. `npm run dev` 常开，并在「设置 → 插件」底部打开「开发者模式」，改完几秒内重新加载；手机上每次改动都要重新打包安装

`npm run check -- --strict` 检查安装条件和社区列表的规范，主题的对比度不合会在这里报出来。

主题值集中在 `plugin.json` 的 `themes` 里；素材在 `assets/`：`icons/` 是替换图标，`images/` 只有背景图，`sounds/` 是音效，`fonts/` 是字体。素材由 `tools/generate-assets.py` 按点阵生成，改图标或纹理后重跑即可。

## 发布

仓库须公开，其他人才能从 GitHub 安装。

1. 改 `plugin.json` 的 `version`，提交；`package-lock.json` 保留并一起提交。
2. 打标签并推送，标签的说明就是更新说明：`git tag -a v1.0.0 -m "像素方块首版"`，`git push origin v1.0.0`。
3. GitHub Actions 检查后发 Release，附上 `plugin.zip`。别人在「添加插件」里贴仓库地址就能安装，之后每天自动更新。
4. 想进社区列表，打标签前先用 `npm i -D @nexttodo/plugin@latest` 升到最新的检查工具，`npm run check -- --strict` 没有提示再发布，然后给 [nexttodo-plugins](https://github.com/JunieXD/nexttodo-plugins) 提 PR。

## 命令

| 命令 | 做什么 |
|---|---|
| `npm run dev` | 改了文件就重新打包，在 `http://127.0.0.1:5174` 给 NextTodo 的开发者模式用 |
| `npm run build` | 检查类型，打出 `dist/nexttodo-pixel-blocks-<版本>.zip` 和发布用的 `dist/plugin.zip` |
| `npm run check` | 检查插件包；加上 `-- --strict` 时不合开发规范也算不过，社区列表就这样查 |

## 许可

主题自身素材为原创。随包分发的字体是方舟像素字体（Ark Pixel 12px Prop zh-Hans），依据 SIL Open Font License 1.1 使用，许可证见 `assets/fonts/OFL.txt`。
