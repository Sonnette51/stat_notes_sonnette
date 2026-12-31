---
title: 首页
hide:
  - navigation
  - toc
---

<div class="home-wrap">

<section class="thu-hero">
  <div class="thu-hero-grid">
    <div>
      <div class="thu-eyebrow">
        <span class="thu-eyebrow-dot"></span>
        Tsinghua University · Stat &amp; Data Science
      </div>
      <h1><span class="thu-grad">THU STAT</span> 综合学习站</h1>
      <p class="thu-hero-desc">
        持续整理清华大学统计与数据科学系核心本科课程的课堂笔记、讲义代餐。
      </p>
      <div class="thu-hero-actions">
        <a class="thu-btn-primary" href="#courses">探索全部课程 →</a>
        <a class="thu-btn-ghost" href="#" data-open-search>全站检索公式与定理 <kbd>/</kbd></a>
      </div>
      <div class="thu-metrics">
        <div class="thu-metric">
          <span class="thu-metric-val">4 门</span>
          <span class="thu-metric-lbl">统计系核心课程</span>
        </div>
        <div class="thu-metric">
          <span class="thu-metric-val">75+ 篇</span>
          <span class="thu-metric-lbl">精修讲义 / 推导 / 做题版</span>
        </div>
        <div class="thu-metric">
          <span class="thu-metric-val">382 张</span>
          <span class="thu-metric-lbl">高清图解（支持点击放大）</span>
        </div>
        <div class="thu-metric">
          <span class="thu-metric-val">LaTeX</span>
          <span class="thu-metric-lbl">公式与折叠推导统一排版</span>
        </div>
      </div>
    </div>

    <div class="thu-hero-art" aria-hidden="true">
      <svg viewBox="0 0 280 220" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="bellGrad" x1="0" y1="0" x2="280" y2="200" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#660874" stop-opacity="0.34"/>
            <stop offset="100%" stop-color="#4f46e5" stop-opacity="0.04"/>
          </linearGradient>
          <linearGradient id="strokeGrad" x1="20" y1="180" x2="260" y2="40" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#660874"/>
            <stop offset="55%" stop-color="#7c3aed"/>
            <stop offset="100%" stop-color="#3b82f6"/>
          </linearGradient>
        </defs>
        <!-- Subtle axes -->
        <line x1="24" y1="182" x2="262" y2="182" stroke="currentColor" stroke-opacity="0.18" stroke-width="1.5" stroke-linecap="round"/>
        <line x1="36" y1="24" x2="36" y2="192" stroke="currentColor" stroke-opacity="0.18" stroke-width="1.5" stroke-linecap="round"/>
        <!-- Confidence band / normal density fill -->
        <path d="M 38 181 C 76 180, 96 164, 118 110 C 132 76, 142 46, 154 46 C 166 46, 176 76, 190 110 C 212 164, 232 180, 260 181 Z" fill="url(#bellGrad)"/>
        <!-- Normal density curve -->
        <path d="M 38 181 C 76 180, 96 164, 118 110 C 132 76, 142 46, 154 46 C 166 46, 176 76, 190 110 C 212 164, 232 180, 260 181" stroke="url(#strokeGrad)" stroke-width="3" stroke-linecap="round"/>
        <!-- Mean vertical dashed line -->
        <line x1="154" y1="46" x2="154" y2="182" stroke="#7c3aed" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="4 4"/>
        <!-- Regression trend line & scatter dots -->
        <line x1="50" y1="158" x2="246" y2="56" stroke="#0284c7" stroke-opacity="0.55" stroke-width="2" stroke-dasharray="6 4" stroke-linecap="round"/>
        <circle cx="72" cy="142" r="4" fill="#7c3aed" fill-opacity="0.8"/>
        <circle cx="102" cy="134" r="3.5" fill="#660874" fill-opacity="0.75"/>
        <circle cx="132" cy="108" r="4.5" fill="#4f46e5" fill-opacity="0.85"/>
        <circle cx="174" cy="96" r="4" fill="#7c3aed" fill-opacity="0.8"/>
        <circle cx="204" cy="74" r="4.5" fill="#0284c7" fill-opacity="0.85"/>
        <circle cx="232" cy="68" r="3.5" fill="#660874" fill-opacity="0.75"/>
        <circle cx="154" cy="46" r="5" fill="#660874"/>
      </svg>
    </div>
  </div>
</section>

<div class="home-sec-head" id="courses">
  <h2>课程总览</h2>
  <span class="home-sec-sub">点击卡片进入对应课程目录</span>
</div>

<div class="thu-course-grid">

  <div class="thu-course-card" style="--card-accent: #7c3aed; --card-tint: rgba(124, 58, 237, 0.10);">
    <div>
      <div class="thu-card-top">
        <div class="thu-card-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
            <path d="M2 19c4 0 5.5-2 7-7.5S11 4 12 4s1.5 2 3 7.5S18 19 22 19"/>
            <line x1="12" y1="4" x2="12" y2="19" stroke-dasharray="2 2"/>
          </svg>
        </div>
        <span class="thu-card-tag">2026 春 · 概率基础</span>
      </div>
      <h3>初等概率论</h3>
      <p>覆盖样本空间、随机向量、条件期望、生成函数、三大极限定理与多元正态分布。</p>
      <div class="thu-card-meta">
        <span class="thu-chip">14 讲课堂笔记</span>
        <span class="thu-chip">7 大专题复习模块</span>
      </div>
    </div>
    <div class="thu-card-footer">
      <a class="thu-card-btn" href="初等概率论/">进入课程 →</a>
      <a class="thu-card-link-sec" href="初等概率论/模块1 随机向量的函数/">期末专题复习</a>
    </div>
  </div>

  <div class="thu-course-card" style="--card-accent: #0284c7; --card-tint: rgba(2, 132, 199, 0.10);">
    <div>
      <div class="thu-card-top">
        <div class="thu-card-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="16 18 22 12 16 6"/>
            <polyline points="8 6 2 12 8 18"/>
            <line x1="14" y1="4" x2="10" y2="20"/>
          </svg>
        </div>
        <span class="thu-card-tag">2026 春 · 编程实战</span>
      </div>
      <h3>数据科学编程</h3>
      <p>从 NumPy、Pandas、SQL 数据库到网页采集、文本正则、数据可视化与 LLM 工作流。</p>
      <div class="thu-card-meta">
        <span class="thu-chip">8 讲统一 Markdown</span>
        <span class="thu-chip">附原版 PDF 下载</span>
      </div>
    </div>
    <div class="thu-card-footer">
      <a class="thu-card-btn" href="数据科学编程/">进入课程 →</a>
      <a class="thu-card-link-sec" href="数据科学编程/NumPy讲义/">从 NumPy 开始</a>
    </div>
  </div>

  <div class="thu-course-card" style="--card-accent: #059669; --card-tint: rgba(5, 150, 105, 0.10);">
    <div>
      <div class="thu-card-top">
        <div class="thu-card-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M3 19h18"/>
            <path d="M5 19V9l4-4 4 7 3-3 3 10"/>
            <circle cx="9" cy="5" r="1.5" fill="currentColor"/>
            <circle cx="16" cy="9" r="1.5" fill="currentColor"/>
          </svg>
        </div>
        <span class="thu-card-tag">2026 秋 · 数理统计</span>
      </div>
      <h3>统计推断</h3>
      <p>完整理论讲义（Topic 1–7 + 线性回归补充 + 高维 Lasso 选读）搭配「做题版」分章训练。</p>
      <div class="thu-card-meta">
        <span class="thu-chip">9 篇核心理论讲义</span>
        <span class="thu-chip">8 篇做题版实战</span>
      </div>
    </div>
    <div class="thu-card-footer">
      <a class="thu-card-btn" href="统计推断/">进入课程 →</a>
      <a class="thu-card-link-sec" href="统计推断/做题版/Topic1-做题版/">进入做题版</a>
    </div>
  </div>

  <div class="thu-course-card" style="--card-accent: #660874; --card-tint: rgba(102, 8, 116, 0.10);">
    <div>
      <div class="thu-card-top">
        <div class="thu-card-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
            <line x1="4" y1="19" x2="20" y2="5"/>
            <circle cx="7" cy="14" r="1.6" fill="currentColor"/>
            <circle cx="11" cy="13" r="1.6" fill="currentColor"/>
            <circle cx="14" cy="8" r="1.6" fill="currentColor"/>
            <circle cx="18" cy="9" r="1.6" fill="currentColor"/>
          </svg>
        </div>
        <span class="thu-card-tag">2026 秋 · 统计建模</span>
      </div>
      <h3>线性回归分析</h3>
      <p>主讲义（SLR → 诊断补救 → 多元矩阵回归 → 模型选择 → 单/双因子 ANOVA），每讲配套独立「补充推导与查阅」手册。</p>
      <div class="thu-card-meta">
        <span class="thu-chip">14 讲精修新版</span>
        <span class="thu-chip">14 篇独立推导查阅</span>
      </div>
    </div>
    <div class="thu-card-footer">
      <a class="thu-card-btn" href="线性回归分析/">进入课程 →</a>
      <a class="thu-card-link-sec" href="线性回归分析/P01_线性回归分析导论_新版/">从 P01 开始</a>
    </div>
  </div>

</div>

<div class="home-sec-head">
  <h2>建站初衷 · 为什么要整理这个网站</h2>
  <span class="home-sec-sub">让每一门好课都更容易被读懂、补上和带走</span>
</div>

<div class="thu-why-grid">
  <div class="thu-why-card">
    <span class="thu-why-num">01</span>
    <h3>解决英文 PPT 复习不便</h3>
    <p>许多核心课采用全英文 PPT 授课，考前翻页查概念比较费劲；整理成脉络清晰的中文讲义与推导，读起来更顺畅。</p>
  </div>
  <div class="thu-why-card">
    <span class="thu-why-num">02</span>
    <h3>方便补上没上的课</h3>
    <p>万一有事缺课或课堂上没完全听懂，跟着分讲正文、图表解析和补充推导，也能顺着老师思路自己补齐。</p>
  </div>
  <div class="thu-why-card">
    <span class="thu-why-num">03</span>
    <h3>方便大家高效复习</h3>
    <p>把零散课件、课上口述重点、做题版套路和选型决策树集中到一处，期中期末检索公式与题型一目了然。</p>
  </div>
  <div class="thu-why-card thu-why-highlight">
    <span class="thu-why-num">✦</span>
    <h3>好课大家都来学</h3>
    <p>统计系的课程真的太棒了！希望把这些优质课程的精华分享给更多同学——无论本系外系，好课大家都来学！</p>
  </div>
</div>

<div class="home-sec-head">
  <h2>推荐学习与查阅路线</h2>
  <span class="home-sec-sub">理论主线与编程计算底座并进</span>
</div>

<div class="thu-roadmap">
  <div class="roadmap-track">
    <a class="rm-node" href="初等概率论/">
      <span class="rm-step">Step 01 · 概率基础</span>
      <span class="rm-title">初等概率论</span>
      <span class="rm-sub">分布 · 期望 · 极限定理 · 多元正态</span>
    </a>
    <span class="rm-arrow">→</span>
    <a class="rm-node" href="统计推断/">
      <span class="rm-step">Step 02 · 数理统计</span>
      <span class="rm-title">统计推断</span>
      <span class="rm-sub">点估计 · 置信区间 · 假设检验 · 贝叶斯</span>
    </a>
    <span class="rm-arrow">→</span>
    <a class="rm-node" href="线性回归分析/">
      <span class="rm-step">Step 03 · 统计建模</span>
      <span class="rm-title">线性回归分析</span>
      <span class="rm-sub">SLR / MLR · 诊断补救 · 变量选择 · ANOVA</span>
    </a>
  </div>
  <div class="roadmap-support">
    <a class="rm-support-pill" href="数据科学编程/">
      <span>⚡ 工程与计算底座：数据科学编程</span>
      <span>→</span>
    </a>
    <span class="rm-support-note">NumPy · Pandas · SQL · 可视化 · LLM 工作流，平行支撑统计推断与线性回归的数据实战。</span>
  </div>
</div>

<div class="thu-info-grid">
  <div class="thu-info-card">
    <div class="thu-info-head">
      <span class="thu-info-icon">✉</span>
      <span>联系管理员与共建</span>
    </div>
    <ul>
      <li>请将修正、建议邮件发送至 <code>1375572353@qq.com</code>，修正者将被列入贡献者名单。发现问题请一定一定要发我！</li>
      <li>欢迎任何本专业同学、不同专业课友加入长期上传与审核大军，任何加入将被热烈欢迎，并已有完善的管理员工作台提供，加入也请联系 <code>1375572353@qq.com</code>。</li>
    </ul>
    <a class="thu-mail-pill" href="mailto:1375572353@qq.com">发送邮件至 1375572353@qq.com →</a>
  </div>

  <div class="thu-info-card">
    <div class="thu-info-head">
      <span class="thu-info-icon">✦</span>
      <span>使用提示与版权声明</span>
    </div>
    <ul>
      <li><strong>全站搜索</strong>：按键盘 <code>/</code> 或点击右上角搜索框，可查任意定理、公式关键词、R / Python 函数。</li>
      <li><strong>公式与折叠推导</strong>：长证明与自测答案均默认折叠，点击标题即可展开；讲义配图支持点击放大查看。</li>
      <li><strong>版权声明</strong>：本站内容整理自清华大学统计与数据科学系相关课程课件与课堂笔记，仅供个人学习与交流使用，请勿转载盈利。</li>
    </ul>
  </div>
</div>

</div>
