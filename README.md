# 清华统计系综合学习笔记 · Stat Hub

在线访问：**https://Sonnette51.github.io/stat_notes_sonnette/**

基于 **MkDocs Material + MathJax v3 + GitHub Pages** 构建的清华大学统计与数据科学系综合学习网站，收录四门核心课程的精修讲义、推导手册与做题实战版：

- **初等概率论**：14 讲完整课堂讲义 + 7 大期末专题模块与记忆要点汇总
- **数据科学编程**：全套 8 讲统一 Markdown 精排版（附原版 PDF 下载）
- **统计推断**：核心理论讲义（Topic 1–7 + 线性回归补充 + 高维 Lasso 选读）+ 做题版全套 & 期末速通讲义
- **线性回归分析**：14 讲精修新版主讲义 + 14 份独立补充推导与查阅手册

## 本地可视化管理台

双击仓库根目录的 `启动笔记管理台.command`（或在终端运行 `node manager/server.js`），浏览器会自动打开 `http://127.0.0.1:3847`，支持：

- 可视化课程/章节导航树（新建讲义、导入 `.md`、上下调序、重命名、删除并自动同步 `mkdocs.yml`）
- Markdown + KaTeX 公式 + 折叠块实时双栏编辑与图片上传
- 一键从桌面 Obsidian 源目录同步最新讲义（自动转换 Obsidian Callout、`[[双链]]`、压缩引用图片）
- 一键启停本地 `mkdocs serve` 预览（`http://127.0.0.1:8000`）
- 一键 `mkdocs build` 校验并 `git commit & push` 部署至 GitHub Pages
