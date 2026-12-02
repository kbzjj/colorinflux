# 方案11 · Influx 官网基线

## 修改日志

| 版本 | 日期 | 修改内容 |
| --- | --- | --- |
| 1.1 | 2026-12-01 | 使用 `theme-overrides.css` 将 7 个页面的整体背景统一为 `#F5F0FA`。 |
| 1.2 | 2026-12-01 | 将网站品牌名称由 Rankup 改为 `Influx`，同步页头、页脚、页脚大字标识、页面标题、运行时代码与站内搜索索引。 |
| 1.3 | 2026-12-01 | 修正品牌大小写：页头、正文、页脚信息与页面标题使用 `Influx`；仅页脚底部超大 LOGO 保持全大写 `INFLUX`。 |
| 1.4 | 2026-12-01 | 按需求移除首页三个整段模块：「Ready to see these kinds of results for your brand?」「Finally, content that doesn’t just look good — it sells...」和「Ready to Unlock your Growth」；同步清理站内搜索索引中的对应文案。 |
| 1.5 | 2026-12-01 | 按需求继续移除首页客户评价模块「Influx didn’t just boost our views — they built a system that actually converts followers into paying customers.」，并同步清理站内搜索索引。 |
| 1.6 | 2026-12-01 | 删除页脚中与官网无关的「Build in Framer by」、TitanStudio logo 和 TitanStudio 署名，并清理站内搜索索引。 |
| 1.7 | 2026-12-01 | 将页脚底部超大 `INFLUX` 字标改为视觉居中，并将字距调整为 `0.03em`，使左右留白对称、字母间距更舒展。 |
| 1.8 | 2026-12-01 | 在「We help brands grow with intention not just trends.」模块下方新增两组 Shinta 参考内容：Performance-driven UGC 与 Creator-led content，包含本地视频、数据卡及两条可绘制的延展线条；字体沿用官网 Inter 规范。 |
| 1.9 | 2026-12-01 | 按 Figma 节点 567:11816 替换首页首屏：紫白渐变背景、INFLUX 大水印、左侧主标题、右侧人物、平台胶囊和 78K 数据卡；其他模块与现有字体规范保持不变。 |
| 1.10 | 2026-12-01 | 按 Figma 最新配色将首屏背景更新为 `#D6BDEF → #F5F0FA`，并取消首屏最大宽度限制，使渐变与底部过渡全宽连续显示，消除矩形边界。 |
| 1.11 | 2026-12-01 | 按 Figma 更新首屏：INFLUX 水印透明度改为 `0.3`，78K 数据卡调整为精确的 192×116 内容框、15/16 内边距、20px 标题与 12/24 副标题，并修复标题右侧被裁切的问题。 |
| 1.0 | 2026-12-01 | 从模板中心复制 Rankup，新增独立预览服务与跨平台启动入口。 |

这是基于模板中心 Rankup 的完整、独立、可编辑副本，网站品牌名已改为 `Influx`；仅页脚底部超大 LOGO 使用全大写 `INFLUX`。来源为
`https://rankup-content-agency.framer.website/`，本地采集范围为站点地图内的 7 页。

本目录不依赖模板中心、`website-replica` skill、上级项目或本机绝对路径。整个
`方案11/` 文件夹可以直接打包分享，同事解压后即可打开并继续官网任务。

## 打开预览

模板使用 Framer 的根路径资源和运行时，不能直接双击 `index.html`。请从本目录启动
自带预览服务；服务同时支持视频分段读取与 `.framercms` CMS 分段读取。

### macOS

双击 `启动方案11预览.command`。浏览器会自动打开
<http://127.0.0.1:4191/>。保留终端窗口，结束时按 Control+C。

### Windows

双击 `打开方案11预览.bat`。需要已安装 Python 3.9 或更新版本。

### 任意系统（手动）

在本目录执行：

```sh
python3 serve-preview.py
```

然后打开 <http://127.0.0.1:4191/>。如果端口被占用：

```sh
python3 serve-preview.py --port 4192
```

不需要安装 npm 依赖。首次运行需要 Python 3.9+；macOS 通常已自带 Python 3。

## 页面入口

- 首页：<http://127.0.0.1:4191/>
- 博客列表：<http://127.0.0.1:4191/blogs/>
- 服务条款：<http://127.0.0.1:4191/terms-policy/terms-and-conditions/>
- 隐私政策：<http://127.0.0.1:4191/terms-policy/privacy-policy/>
- 三篇文章：
  - <http://127.0.0.1:4191/blogs/why-most-campaigns-fail-(and-how-to-fix-them)/>
  - <http://127.0.0.1:4191/blogs/the-modern-marketing-stack-every-agency-needs/>
  - <http://127.0.0.1:4191/blogs/how-smart-agencies-turn-traffic-into-revenue/>

## 继续官网任务时

- 页面与内嵌样式：各目录下的 `index.html`
- 本地图片、视频、字体：`assets/`
- Framer 运行时模块：`runtime/`
- 文章/页面数据：`cms-assets.js` 及 `assets/*.framercms`
- 资源来源与映射：`asset-manifest.json`
- 采集范围：`scope.json`
- 源码学习索引：`STUDY_GUIDE.md`
- 原模板浏览器验收记录与截图：`qa/`

首页预约区保留原站 Cal.com 示例日历，需要联网；示例预约未做提交测试。社交和作者
署名保留原有外链。演示站没有业务后端，表单和预约不应被视为可用的生产提交通道。


## 首页 Hero 素材

- `assets/influx-hero/woman.png`：Figma 首屏人物素材。
- `assets/influx-hero/platform-*.svg`：TikTok、Meta、Google 平台胶囊。
- `assets/influx-hero/avatar-*.png`：数据卡头像。
- `influx-hero.css`、`mount-influx-hero.js`：首屏样式与 Framer 水合完成后的安全挂载逻辑。

## 新增首页模块素材

- `assets/influx-feature-ugc.mp4`：来自模板 Shinta 的 UGC 案例视频。
- `assets/influx-feature-creator.mp4`：来自模板 Shinta 的创作者内容视频。
- `influx-features.css`、`mount-influx-features.js`：首页新增内容区块的样式与挂载/线条绘制逻辑。

## 本次独立化处理

- 完整复制 Rankup 的 7 个页面、素材、运行时、原始快照和学习资料。
- 新增 `serve-preview.py`，让目录可脱离模板中心独立运行。
- 新增 macOS 与 Windows 启动入口。
- `scope.json` 的输出根目录改为相对路径 `"."`，便于换机器和分享后继续使用。
- Rankup 页面内容和视觉未做品牌改写，仍为原模板基线。
