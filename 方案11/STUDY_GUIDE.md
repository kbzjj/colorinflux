# Rankup 学习索引

## 首页与响应式

从 [首页](index.html) 查看 Framer 生成的 CSS、内嵌 SVG、三种布局的组件结构与断点样式。首屏标题使用 Inter。字体声明、设计变量和媒体查询都可在 HTML 的 `<style>` 区域查找。

- 搜索 `our-mission` 与 `case-studies-section`，定位导航锚点、服务介绍和案例区。
- 搜索 `Slideshow pagination controls`，定位首屏和中段的轮播标记。查看对应的预载模块和组件生成代码，可追踪箭头、循环和位移。
- 搜索 `What kind of businesses do you work with?`，定位 FAQ 内容和折叠组件。
- 搜索 `Book a Call`，定位预约锚点。单独加载的 Cal.com 组件保留了原站配置。
- 在 `Appear Animations`、`data-framer-appear-id` 及运行时相关模块中查看初次入场动画的参数。滚动触发与组件状态由原 Framer 运行时恢复。

## 博客与本地适配

[博客列表](blogs/index.html)和[博客详情示例](<blogs/why-most-campaigns-fail-(and-how-to-fix-them)/index.html>)保留原路由，可对照页面中的 Framer 启动数据和本地模块依赖。[资源映射](asset-manifest.json)记录原 URL、本地路径与校验值。原始公开 HTML 和文本依赖保存在 `_source/`，迁移入口为 [mirror.py](scripts/mirror.py)。

[local-routes.js](local-routes.js)处理范围外的原站链接，包括运行时恢复导航后渲染的 404。Framer 编辑组件和第三方日历的网络边界见[验收记录](qa/verification.md)。
