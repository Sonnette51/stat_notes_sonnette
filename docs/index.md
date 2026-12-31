---
title: 首页
hide:
  - toc
---

<div class="stat-hero" markdown="1">

# 清华统计系综合学习站 · Stat Hub

系统整理清华大学统计与数据科学系四门核心本科课程的**精修讲义、推导手册、做题实战与代码指南**，统一排版、公式与折叠推导体验，方便日常查阅与期末速通。

</div>

## 课程总览

<div class="stat-grid">

  <div class="stat-card">
    <div>
      <span class="stat-card-tag">2026 春 · 概率基础</span>
      <h3>初等概率论</h3>
      <p>覆盖样本空间、随机向量、条件期望、生成函数、三大极限定理与多元正态分布，含 14 讲完整课堂讲义与 7 大期末专题模块汇总。</p>
    </div>
    <div class="stat-card-links">
      <a href="初等概率论/">进入课程 →</a>
      <a href="初等概率论/期末记忆要点汇总/">期末要点</a>
    </div>
  </div>

  <div class="stat-card">
    <div>
      <span class="stat-card-tag">2026 春 · 编程实战</span>
      <h3>数据科学编程</h3>
      <p>从 NumPy、Pandas、SQL 数据库到网页采集、文本正则、数据可视化与 LLM 工作流，全套 8 讲统一为 Markdown 精排版并附原版 PDF 下载。</p>
    </div>
    <div class="stat-card-links">
      <a href="数据科学编程/">进入课程 →</a>
      <a href="数据科学编程/NumPy讲义/">从 NumPy 开始</a>
    </div>
  </div>

  <div class="stat-card">
    <div>
      <span class="stat-card-tag">2026 秋 · 数理统计</span>
      <h3>统计推断</h3>
      <p>双轨体系：完整理论讲义（Topic 1–7 + 线性回归补充 + 高维 Lasso 选读）搭配「做题版」分章训练与全课程期末速通讲义。</p>
    </div>
    <div class="stat-card-links">
      <a href="统计推断/">进入课程 →</a>
      <a href="统计推断/做题版/00-使用说明/">做题版入口</a>
    </div>
  </div>

  <div class="stat-card">
    <div>
      <span class="stat-card-tag">2026 秋 · 统计建模</span>
      <h3>线性回归分析</h3>
      <p>14 讲全新精修主讲义（SLR → 诊断补救 → 多元矩阵回归 → 模型选择 → 单/双因子 ANOVA），每讲配套独立「补充推导与查阅」手册。</p>
    </div>
    <div class="stat-card-links">
      <a href="线性回归分析/">进入课程 →</a>
      <a href="线性回归分析/P01_线性回归分析导论_新版/">从 P01 开始</a>
    </div>
  </div>

</div>

## 推荐学习与查阅路线

```mermaid
flowchart LR
    P["初等概率论\n(分布 · 期望 · 极限定理)"] --> SI["统计推断\n(点估计 · 区间 · 检验 · 贝叶斯)"]
    SI --> LRA["线性回归分析\n(SLR · MLR · 诊断 · ANOVA)"]
    DSP["数据科学编程\n(NumPy · Pandas · SQL · 可视化 · LLM)"] -. 工程与数据实战 .-> LRA
    DSP -. 数值模拟与计算 .-> SI
```

!!! info "使用与声明"
    - **全站搜索**：按键盘 `/` 或点击右上角搜索框，可秒查任意定理、公式关键词、R / Python 函数。
    - **公式与折叠推导**：长证明与自测答案均默认折叠，点击标题即可展开，适合遮住答案自测。
    - **版权声明**：本站内容整理自清华大学统计与数据科学系相关课程课件与课堂笔记，仅供个人学习与交流使用，请勿转载盈利。
