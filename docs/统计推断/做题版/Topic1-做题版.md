---
title: Topic 1 做题版：统计学基本概念
tags:
  - 数理统计
  - 做题版
  - 统计量
  - 经验分布函数
  - 次序统计量
aliases:
  - Topic1做题版
  - 基本概念做题版
---

# Topic 1 做题版：统计学基本概念

## 先从这里开始：为什么需要抽样与统计量

假设工厂生产了 $10000$ 件产品，我们想知道真实的废品率 $p$，或者想知道某款手机真实的平均续航时间 $\mu$。把全部个体都测一遍通常不现实，因此只能从中抽取一部分（比如 $n=100$ 件）来了解整体。

这立刻引出整门课最核心的区分——**抽样前**与**抽样后**：

- **抽样之前**：我们还没拿到具体数字，$X_1,\dots,X_n$ 是未来将抽到的结果，所以它们是**随机变量**（用**大写**字母表示）。
- **抽样之后**：数据已经到手，得到一组具体实数 $x_1,\dots,x_n$（用**小写**字母表示），可以代入公式算出数值。
- **总体参数**（常用希腊字母，如 $\mu,\sigma^2,p,\theta$）描述未知的总体特征；**统计量**（常用拉丁字母，如 $\bar X,S^2$）只由样本算出，用来反推未知参数。

!!! note "本章学习路线（按顺序往下读即可）"
    本章的重点是搭好后面所有章节的“计算积木”，我们分 4 步由浅入深地推进：
    1. **先把样本写进数学式子**：学会写样本空间与样本的联合分布（题型 1），再学会分辨哪些表达式是合法的统计量（题型 2）。
    2. **吃透最常用的两个统计量**：推导样本均值 $\bar X$ 与样本方差 $S^2$ 的核心恒等式，顺便彻底搞懂为什么 $S^2$ 要除以 $n-1$（题型 3）。
    3. **第一次做定量误差控制**：利用 $\bar X$ 的分布与正态标准化，计算误差概率并反推所需样本量 $n$（题型 4）。
    4. **认识两类高频特殊统计量**：用二项分布眼光看经验分布函数 $F_n(x)$（题型 5），用分布函数求导法推最小值 $X_{(1)}$ 与最大值 $X_{(n)}$ 的分布（题型 6）。

    全章学完后，章末有**全章总复盘**（题型速认表、自测题、概念速记与公式检查卡）帮你一次串联。原版 [Topic1-统计学基本概念](../Topic1-统计学基本概念.md) 可用于概念拓展阅读。

在进入第一个题型前，先备好 5 个全篇反复用到的基础记号与一条方差公式：

| 记号 | 含义 | 做题时怎么用 |
|---|---|---|
| $E(X)$ | 期望（平均位置） | 线性性：$E(aX+bY)=aE(X)+bE(Y)$，**不要求独立** |
| $\mathrm{Var}(X)$ | 方差（平均平方偏差） | $\mathrm{Var}(X)=E(X^2)-[E(X)]^2$ |
| $F(t)$ | 分布函数（CDF） | $F(t)=P(X\le t)$ |
| $f(t)$ | 连续分布的密度（PDF） | 区间概率是积分，单点概率为 $0$，$F'(t)=f(t)$ |
| i.i.d. | 独立同分布 | 联合分布等于各自相乘；独立和的方差直接相加 |

特别留意方差的线性组合公式：

$$
\mathrm{Var}(aX+bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)+2ab\,\mathrm{Cov}(X,Y),
$$

其中 $\mathrm{Cov}(X,Y)=E[(X-EX)(Y-EY)]$。当 $X,Y$ 相互独立（或仅不相关）时，$\mathrm{Cov}(X,Y)=0$，最后一项消失，只剩 $a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)$。这就是后面反复出现的“系数出来要平方”“两个独立变量相减，方差反而相加”的根源。

---

## 题型 1：写样本空间和样本分布

**题目长这样**："Write out the sample space and the sampling distribution of $\boldsymbol X$."

### 核心直觉：两个概念分别在问什么

- **样本空间 $\mathcal X$**：把单次抽样看成一次随机试验，样本 $(X_1,\dots,X_n)$ **所有可能取值的集合**就是样本空间。每个分量 $x_i$ 的可能范围拼成 $n$ 维集合即可。
- **样本分布（联合分布）**：$(X_1,\dots,X_n)$ 同时取到 $(x_1,\dots,x_n)$ 的概率结构。离散总体写联合概率质量函数 $P(X_1=x_1,\dots,X_n=x_n)$，连续总体写联合概率密度 $f(x_1,\dots,x_n)$。

在**简单随机样本（simple random sample）**设定下，抽样满足两个性质：
1. **代表性（同分布）**：每个 $X_i$ 都与总体有相同分布 $F$（或密度 $f$）；
2. **独立性**：各次抽样互不影响。

合起来记作 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} F$。正因为独立，联合分布才能直接写成各自边缘分布的乘积：

$$
P(X_1=x_1,\dots,X_n=x_n)=\prod_{i=1}^n P(X_i=x_i)
\quad\text{或}\quad
f(x_1,\dots,x_n)=\prod_{i=1}^n f(x_i).
$$

### 解题步骤

1. 确定单个 $X_i$ 的取值范围（支撑集），把 $n$ 个分量拼成样本空间 $\mathcal X$。
2. 写出单个 $X_i$ 的概率（或密度）表达式，注意把分段情况合并成一个紧凑式子。
3. 判断是否独立同分布：
   - **有放回 / i.i.d. 抽样**：直接连乘，把相同底数合并，指数上通常会出现 $\sum_{i=1}^n x_i$。
   - **无放回抽样**：各次不独立，不能直接连乘，需用条件概率乘法公式逐项相乘。

### 例 1（离散总体）：HW1-1 第一问

> 总体 $X\sim B(1,p)$，即 $P(X=1)=p$，$P(X=0)=1-p$。抽取简单随机样本 $X_1,\dots,X_6$。写出样本空间和样本分布。

**第 1 步：写样本空间**。每个观测 $x_i$ 只能取 $0$ 或 $1$，所以

$$
\mathcal X=\{(x_1,\dots,x_6):\ x_i\in\{0,1\},\ i=1,\dots,6\},
$$

共有 $2^6=64$ 个样本点。

**第 2 步：把单个 $X_i$ 的概率合并成一个式子**。利用指数开关技巧：

$$
P(X_i=x_i)=p^{x_i}(1-p)^{1-x_i},\qquad x_i\in\{0,1\}.
$$

验算一下：$x_i=1$ 时得 $p^1(1-p)^0=p$；$x_i=0$ 时得 $p^0(1-p)^1=1-p$，两种情况一次写全。

**第 3 步：利用 i.i.d. 连乘并合并指数**。因为同底数幂相乘等于指数相加：

$$
\begin{aligned}
P(X_1=x_1,\dots,X_6=x_6)
&=\prod_{i=1}^6 P(X_i=x_i)
=\prod_{i=1}^6 p^{x_i}(1-p)^{1-x_i}\\
&=p^{\sum_{i=1}^6 x_i}(1-p)^{\sum_{i=1}^6(1-x_i)}
=p^{\sum_{i=1}^6 x_i}(1-p)^{6-\sum_{i=1}^6 x_i},\qquad x_i\in\{0,1\}.
\end{aligned}
$$

（若记 $a=\sum_{i=1}^6 x_i$ 为样本中 $1$ 的个数，则概率只依赖 $a$，与这 $a$ 个 $1$ 排在哪几个位置无关。）

### 例 2（连续总体）：正态样本的联合密度

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$，写出样本空间与联合密度。

单个观测的取值范围是整个实数轴 $\mathbb R$，因此样本空间为 $\mathcal X=\mathbb R^n$。

单个密度为 $f(x_i)=\dfrac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\dfrac{(x_i-\mu)^2}{2\sigma^2}\right\}$。连乘时把常数部分和指数部分分开合并：
- $n$ 个 $\dfrac{1}{\sqrt{2\pi}\,\sigma}=(2\pi\sigma^2)^{-1/2}$ 相乘，得到 $(2\pi\sigma^2)^{-n/2}$；
- $n$ 个 $\exp(\cdot)$ 相乘，指数直接相加。

因此联合密度为

$$
f(x_1,\dots,x_n)
=\prod_{i=1}^n \frac{1}{\sqrt{2\pi}\,\sigma}\exp\left\{-\frac{(x_i-\mu)^2}{2\sigma^2}\right\}
=(2\pi\sigma^2)^{-n/2}\exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(x_i-\mu)^2\right\},
\qquad x_i\in\mathbb R.
$$

这个“把密度乘起来并整理成求和”的动作，后面找充分统计量（Topic 2）和求极大似然估计（Topic 3）时还会反复使用。

### 补充对比：无放回抽样为什么不能直接连乘

> 设 $N$ 件产品中有 $M$ 件废品，**无放回**抽取 $n$ 件（$n\le N$），$X_i=1$ 表示第 $i$ 次抽到废品，$X_i=0$ 表示合格品。

因为抽完不放回，下一次抽样时总体里既少了总件数、也可能少了废品数，所以各次抽样**不独立**，严格来说**不是简单随机样本**。求联合概率必须用条件概率乘法公式。

例如 $n=3$ 且观测序列为 $(1,0,1)$：
- 第 1 次抽废品：$P(X_1=1)=\dfrac{M}{N}$；
- 第 2 次抽合格品（此时剩 $N-1$ 件，其中废品 $M-1$ 件、合格品 $N-M$ 件）：$P(X_2=0\mid X_1=1)=\dfrac{N-M}{N-1}$；
- 第 3 次抽废品（此时剩 $N-2$ 件，其中废品 $M-1$ 件）：$P(X_3=1\mid X_1=1,X_2=0)=\dfrac{M-1}{N-2}$。

三项相乘得

$$
P(X_1=1,X_2=0,X_3=1)=\frac{M}{N}\cdot\frac{N-M}{N-1}\cdot\frac{M-1}{N-2}.
$$

一般地，设 $\sum_{i=1}^n x_i=a$，分母总是从 $N$ 逐次减 $1$ 到 $N-n+1$，分子包含 $a$ 个递减的废品数因子与 $n-a$ 个递减的合格品数因子。当总体很大、抽样比例 $n/N$ 很小时，抽走几件几乎不改变总体比例，无放回抽样可以近似当作有放回（i.i.d.）处理。

!!! warning "易错点"
    - **必须写明取值范围（支撑集）**，如 $x_i\in\{0,1\}$ 或 $x_i>0$。后面遇到支撑集依赖参数的分布（例如 $U(0,\theta)$ 或两参数指数分布），取值范围就是解题的核心边界。
    - **多维样本同理**：若同时观测身高与体重 $(X_i,Y_i)$，样本仍为 i.i.d. 时，联合密度依然是 $n$ 个单点联合密度 $f(x_i,y_i)$ 的连乘。

---

## 题型 2：判断是不是统计量

**题目长这样**："Point out which of the followings are statistics."

### 核心直觉：为什么不能含未知参数

统计量 $T(X_1,\dots,X_n)$ 是我们拿到样本数据后用来提取信息的“计算规则”。既然要拿它算一个具体结果，公式里就**只能出现样本 $X_1,\dots,X_n$ 和已知常数**（如 $n,2,\pi$，或者题目明确告知“已知”的参数），**绝对不能含有任何未知参数**。如果式子里留着未知的 $\mu$ 或 $p$，即使拿到全部样本数据，你也算不出数值来。

对比下面两个只差一个字母的式子，立刻能体会到区别：
- $S^2=\dfrac{1}{n-1}\sum_{i=1}^n (X_i-\bar X)^2$：$\bar X$ 由样本算出，完全已知 $\implies$ **是统计量**。
- $\dfrac{1}{n-1}\sum_{i=1}^n (X_i-\mu)^2$：$\mu$ 是总体均值，若题目没说 $\mu$ 已知 $\implies$ **不是统计量**；只有题目明确声明“$\mu$ 已知”时才是统计量。

### 解题步骤

1. **先化简，别凭第一眼下结论**：把式子里的 $E(X_i)$、$\mathrm{Var}(X_i)$ 等总体特征量，全部替换成对应的参数表达式。
2. **检查化简后是否还残留未知参数**：未知参数完全消掉 $\implies$ 是统计量；只要还剩任何未知参数 $\implies$ 不是统计量。

### 例：HW1-1 第二问

> 设总体 $X\sim B(1,p)$，$p$ 未知，$X_1,\dots,X_6$ 为简单随机样本。判断下面哪些是统计量：
> $X_1$，$X_1X_2$，$X_{(1)}$，$\bar X$，$X_5+p^2$，$X_4-E(X_1)+p$，$(X_5-X_1)^2/\mathrm{Var}(X_6)$。

已知 $X_i\sim B(1,p)$，所以 $E(X_i)=p$，$\mathrm{Var}(X_i)=p(1-p)$。逐项化简判断：

| 表达式 | 化简过程 | 是否含未知参数 $p$ | 是统计量吗 |
|---|---|---|---|
| $X_1$ | 本身已是样本函数 | 否 | **是** |
| $X_1X_2$ | 本身已是样本函数 | 否 | **是** |
| $X_{(1)}$ | $\min(X_1,\dots,X_6)$，只依赖样本 | 否 | **是** |
| $\bar X$ | $\frac{1}{6}\sum_{i=1}^6 X_i$，只依赖样本 | 否 | **是** |
| $X_5+p^2$ | 无法消去 $p^2$ | 是 | **不是** |
| $X_4-E(X_1)+p$ | $E(X_1)=p$，化简得 $X_4-p+p=X_4$ | 否（$p$ 消掉了） | **是** |
| $(X_5-X_1)^2/\mathrm{Var}(X_6)$ | $\mathrm{Var}(X_6)=p(1-p)$，化简得 $\dfrac{(X_5-X_1)^2}{p(1-p)}$ | 是 | **不是** |

!!! warning "易错点"
    - **陷阱题最爱考“表面含参数、化简后消掉”**：如 $X_4-E(X_1)+p$，一定先把期望和方差代进去化简。
    - **看清题干给的已知条件**：如果题目写“设 $\mu$ 已知，$\sigma^2$ 未知”，那么含 $\mu$ 的式子是统计量，含 $\sigma^2$ 的不是。
    - **统计量的两重性**：抽样前是随机变量（如 $\bar X,S^2$），抽样后代入观测值是一个具体实数（如 $\bar x,s^2$）。

---

## 题型 3：样本均值、样本方差的恒等式与性质

**题目长这样**："Show that $(n-1)S^2=\sum_{i=1}^n X_i^2-n\bar X^2$" 或证明离差平方和分解、求 $E(S^2)$。

先明确两个最常用统计量的定义：

$$
\bar X=\frac{1}{n}\sum_{i=1}^n X_i,\qquad
S^2=\frac{1}{n-1}\sum_{i=1}^n(X_i-\bar X)^2.
$$

### 两个万能代数武器（推导前先看懂）

这一类证明几乎只靠下面两条基本事实：

1. **求和换均值**：把 $\bar X$ 定义两边同乘 $n$，得

   $$
   \sum_{i=1}^n X_i = n\bar X.
   $$

2. **偏差之和恒为 0**：

   $$
   \sum_{i=1}^n(X_i-\bar X)=\sum_{i=1}^n X_i-\sum_{i=1}^n \bar X = n\bar X - n\bar X = 0.
   $$

   （注意：$\bar X$ 不依赖求和指标 $i$，把 $n$ 个相同的 $\bar X$ 加起来就是 $n\bar X$。）

### 例：HW1-2（两条贯穿全书的平方和恒等式）

#### (1) 证明 $(n-1)S^2=\sum_{i=1}^n X_i^2 - n\bar X^2$

**慢动作推导**：直接把 $(X_i-\bar X)^2$ 展开，再逐项求和：

$$
\begin{aligned}
(n-1)S^2
&=\sum_{i=1}^n(X_i-\bar X)^2
=\sum_{i=1}^n(X_i^2 - 2\bar X X_i + \bar X^2)\\
&=\sum_{i=1}^n X_i^2 - 2\bar X\sum_{i=1}^n X_i + \sum_{i=1}^n \bar X^2.
\end{aligned}
$$

把武器 1（$\sum X_i = n\bar X$）和 $\sum_{i=1}^n \bar X^2 = n\bar X^2$ 代入：

$$
(n-1)S^2
=\sum_{i=1}^n X_i^2 - 2\bar X\cdot(n\bar X) + n\bar X^2
=\sum_{i=1}^n X_i^2 - 2n\bar X^2 + n\bar X^2
=\sum_{i=1}^n X_i^2 - n\bar X^2.
$$

手算样本方差时，用右边 $\dfrac{\sum x_i^2-n\bar x^2}{n-1}$ 往往比逐个减均值再平方快得多。

#### (2) 证明 $\sum_{i=1}^n(X_i-\mu)^2=(n-1)S^2+n(\bar X-\mu)^2$

**核心直觉**：这是“加一项、减一项”的标准拆法。我们想把围绕任意常数 $\mu$ 的总平方偏差，拆成“样本内部围绕 $\bar X$ 的离散程度”加上“样本中心 $\bar X$ 本身偏离 $\mu$ 的程度”。

**慢动作推导**：在括号里减一个 $\bar X$ 再加一个 $\bar X$：

$$
X_i-\mu = (X_i-\bar X)+(\bar X-\mu).
$$

两边平方后对 $i=1,\dots,n$ 求和：

$$
\begin{aligned}
\sum_{i=1}^n(X_i-\mu)^2
&=\sum_{i=1}^n\big[(X_i-\bar X)+(\bar X-\mu)\big]^2\\
&=\sum_{i=1}^n(X_i-\bar X)^2 + \sum_{i=1}^n 2(X_i-\bar X)(\bar X-\mu) + \sum_{i=1}^n(\bar X-\mu)^2.
\end{aligned}
$$

关键一步：$(\bar X-\mu)$ 不含下标 $i$，对求和号而言是常数，可以提到求和号外面！

$$
\sum_{i=1}^n(X_i-\mu)^2
=(n-1)S^2 + 2(\bar X-\mu)\underbrace{\sum_{i=1}^n(X_i-\bar X)}_{=\,0\text{（武器 2）}} + n(\bar X-\mu)^2
=(n-1)S^2+n(\bar X-\mu)^2.
$$

!!! tip "这个分解立刻送出两个重要结论"
    1. **样本均值是离差平方和最小化的唯一解**：把上面的 $\mu$ 换成任意常数 $c$，得到

       $$
       \sum_{i=1}^n(X_i-c)^2 = \sum_{i=1}^n(X_i-\bar X)^2 + n(\bar X-c)^2 \ge \sum_{i=1}^n(X_i-\bar X)^2,
       $$

       因为第二项 $n(\bar X-c)^2\ge 0$，等号成立当且仅当 $c=\bar X$。这就是回归分析中“最小二乘法”的思想源头。
    2. **正态联合密度的重写钥匙**：把该分解代入题型 1 的正态联合密度指数中，就能立刻把样本压缩成 $(\bar X, S^2)$，后面求充分统计量、MLE 和似然比检验都要用。

### 顺势搞懂：为什么样本方差 $S^2$ 要除以 $n-1$ 而不是 $n$

不需要假设总体正态，只要 $X_1,\dots,X_n$ i.i.d. 且 $E(X_i)=\mu$、$\mathrm{Var}(X_i)=\sigma^2<\infty$。

先算 $\bar X$ 的期望和方差（利用开头的期望线性性与独立和方差公式）：

$$
E(\bar X)=\frac{1}{n}\sum_{i=1}^n E(X_i)=\frac{1}{n}\cdot n\mu=\mu,
$$

$$
\mathrm{Var}(\bar X)=\mathrm{Var}\!\left(\frac{1}{n}\sum_{i=1}^n X_i\right)=\frac{1}{n^2}\sum_{i=1}^n \mathrm{Var}(X_i)=\frac{1}{n^2}\cdot n\sigma^2=\frac{\sigma^2}{n}.
$$

现在回到刚刚证完的恒等式 (2)，移项得：

$$
\sum_{i=1}^n(X_i-\bar X)^2 = \sum_{i=1}^n(X_i-\mu)^2 - n(\bar X-\mu)^2.
$$

两边同时取期望！注意 $E[(X_i-\mu)^2]=\mathrm{Var}(X_i)=\sigma^2$，且 $E[(\bar X-\mu)^2]=\mathrm{Var}(\bar X)=\dfrac{\sigma^2}{n}$：

$$
\begin{aligned}
E\!\left[\sum_{i=1}^n(X_i-\bar X)^2\right]
&=\sum_{i=1}^n E[(X_i-\mu)^2] - n\,E[(\bar X-\mu)^2]\\
&=n\sigma^2 - n\cdot\frac{\sigma^2}{n}
=n\sigma^2 - \sigma^2
=(n-1)\sigma^2.
\end{aligned}
$$

**看清原因了吗？** 用样本自己的中心 $\bar X$ 去代替真均值 $\mu$，因为 $\bar X$ 会“迁就”这组样本，把离差平方和平均压小了 $1$ 份 $\sigma^2$（从 $n\sigma^2$ 压成了 $(n-1)\sigma^2$）。因此必须除以 $n-1$，才能让 $E(S^2)=\sigma^2$（无偏估计）。从自由度角度看，$n$ 个偏差 $X_i-\bar X$ 受 $\sum(X_i-\bar X)=0$ 这 1 个线性约束，真正能自由变化的只有 $n-1$ 个。

### 常用性质补充：线性变换下的均值与方差

若令 $Y_i=aX_i+b$（$a,b$ 为常数），则：
- $\bar Y = \dfrac{1}{n}\sum_{i=1}^n(aX_i+b)=a\bar X+b$；
- 每个偏差满足 $Y_i-\bar Y = (aX_i+b)-(a\bar X+b)=a(X_i-\bar X)$（平移量 $b$ 刚好消掉），平方求和后得

  $$
  S_Y^2 = \frac{1}{n-1}\sum_{i=1}^n a^2(X_i-\bar X)^2 = a^2 S_X^2.
  $$

直观记忆：整体平移 $b$ 只改变位置、不改变离散程度，所以方差和 $b$ 无关；放大 $a$ 倍会把距离放大 $a$ 倍、平方距离放大 $a^2$ 倍。

---

## 题型 4：样本均值的概率、求样本量

**题目长这样**："Determine the sample size $n$ such that $P(|\bar X-\mu|<d)\ge 1-\alpha$."

### 核心直觉：为什么要标准化

我们要控制估计误差 $|\bar X-\mu|$ 不超过允许误差 $d$ 的概率至少为 $1-\alpha$。

当总体 $X_i\overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$ 时，样本均值精确服从 $\bar X\sim N(\mu,\sigma^2/n)$，它的标准差是 $\sigma/\sqrt{n}$。把它减均值、再除以自己的标准差，就得到与具体参数无关的标准正态变量：

$$
Z = \frac{\bar X-\mu}{\sigma/\sqrt{n}} = \frac{\sqrt{n}(\bar X-\mu)}{\sigma}\sim N(0,1).
$$

（若总体**非正态**但方差有限且 $n$ 较大，由中心极限定理，$Z$ 近似服从 $N(0,1)$，算法完全相同。）

### 慢动作推导：为什么双侧用 $z_{\alpha/2}$

记 $\Phi(c)=P(Z\le c)$ 为标准正态分布函数，$z_\alpha$ 为**上侧 $\alpha$ 分位数**，即 $P(Z>z_\alpha)=\alpha$（等价于 $\Phi(z_\alpha)=1-\alpha$）。常用值：$z_{0.05}=1.645$，$z_{0.025}=1.96$，$z_{0.005}=2.576$。

因为标准正态密度关于 $0$ 对称，有 $\Phi(-c)=1-\Phi(c)$。对任意 $c>0$：

$$
P(|Z|<c) = P(-c<Z<c) = \Phi(c)-\Phi(-c) = \Phi(c)-[1-\Phi(c)] = 2\Phi(c)-1.
$$

要让中间面积 $P(|Z|<c)\ge 1-\alpha$，移项整理：

$$
2\Phi(c)-1 \ge 1-\alpha
\;\Longleftrightarrow\;
2\Phi(c) \ge 2-\alpha
\;\Longleftrightarrow\;
\Phi(c) \ge 1-\frac{\alpha}{2}
\;\Longleftrightarrow\;
c \ge z_{\alpha/2}.
$$

直觉图景：中间留 $1-\alpha$，左右两条尾巴总共剩 $\alpha$，由对称性，**每一侧尾巴各剩 $\alpha/2$**，所以右边界是上侧 $\alpha/2$ 分位数 $z_{\alpha/2}$。

### 解题步骤

1. 在不等式 $|\bar X-\mu|<d$ 两边同乘 $\sqrt{n}/\sigma$，把左边变成 $|Z|$，右边变成 $c=\dfrac{d\sqrt{n}}{\sigma}$。
2. 用 $P(|Z|<c)=2\Phi(c)-1\ge 1-\alpha$，化为 $c\ge z_{\alpha/2}$（若是单侧事件 $\bar X-\mu<d$，直接用 $\Phi(c)\ge 1-\alpha \iff c\ge z_\alpha$）。
3. 解出 $n$ 的下界，**向上取整**（只要有小数部分就进 1）。

### 例：HW1-4

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu, 0.5)$。求样本量 $n$，使得 $P(|\bar X-\mu|<0.1)\ge 0.95$。

**第 1 步：认准参数**。$N(\mu,0.5)$ 的第二个参数是**方差** $\sigma^2=0.5$，所以标准差 $\sigma=\sqrt{0.5}$。

**第 2 步：标准化**。不等式 $|\bar X-\mu|<0.1$ 两边同乘 $\dfrac{\sqrt{n}}{\sqrt{0.5}}$：

$$
P(|\bar X-\mu|<0.1)
=P\!\left(\left|\frac{\sqrt{n}(\bar X-\mu)}{\sqrt{0.5}}\right|<\frac{0.1\sqrt{n}}{\sqrt{0.5}}\right)
=2\Phi\!\left(\frac{0.1\sqrt{n}}{\sqrt{0.5}}\right)-1 \ge 0.95.
$$

**第 3 步：查分位数并解 $n$**。

$$
\Phi\!\left(\frac{0.1\sqrt{n}}{\sqrt{0.5}}\right)\ge 0.975
\;\Longleftrightarrow\;
\frac{0.1\sqrt{n}}{\sqrt{0.5}}\ge z_{0.025}=1.96.
$$

两边平方：

$$
\frac{0.01\,n}{0.5}\ge 1.96^2=3.8416
\;\Longrightarrow\;
n \ge \frac{3.8416\times 0.5}{0.01} = 192.08.
$$

样本量必须是整数且需满足不等式，**向上取整**得 $n=193$。

**通用公式**（考场用完可核对）：$n \ge \left(\dfrac{z_{\alpha/2}\,\sigma}{d}\right)^2$。

!!! warning "易错点"
    - **$N(\mu,0.5)$ 里的 $0.5$ 是 $\sigma^2$ 不是 $\sigma$**：如果错当成 $\sigma=0.5$，算出的 $n$ 会少一半。
    - **永远向上取整**：$192.08$ 取 $192$ 会导致概率略低于 $0.95$，必须取 $193$。
    - **看清双侧还是单侧**：$|\bar X-\mu|<d$（双侧）用 $z_{\alpha/2}$；$\bar X-\mu<d$ 或 $\bar X-\mu>-d$（单侧）用 $z_\alpha$。

---

## 题型 5：经验分布函数

### 核心直觉：不知道总体分布 $F(x)$ 时怎么估计它

总体分布函数 $F(x)=P(X\le x)$ 衡量“随机抽一个个体，数值不超过 $x$ 的概率”。如果分布形式未知，最自然的估计就是看样本里**不超过 $x$ 的观测占了多大比例**，这就是**经验分布函数（empirical distribution function）**：

$$
F_n(x) = \frac{\#\{i:\ X_i\le x\}}{n} = \frac{1}{n}\sum_{i=1}^n I(X_i\le x),
$$

其中示性函数 $I(X_i\le x)$ 在 $X_i\le x$ 时取 $1$，否则取 $0$。

### 慢动作推导：为什么它本质上就是 Bernoulli 样本均值

**固定一个实数 $x$**，把“$X_i\le x$”看成一次“成功”，令 $Y_i=I(X_i\le x)$。
- 每个 $Y_i$ 只取 $0$ 或 $1$，且 $P(Y_i=1)=P(X_i\le x)=F(x)$；
- 因为 $X_1,\dots,X_n$ i.i.d.，所以 $Y_1,\dots,Y_n \overset{\text{i.i.d.}}{\sim} B(1,F(x))$。

由此立刻得到三个核心结论：
1. **精确分布**：$nF_n(x)=\sum_{i=1}^n Y_i \sim B\big(n, F(x)\big)$。
2. **期望**：记 $q=F(x)$，由 $E(Y_i)=q$，得

   $$
   E[F_n(x)] = \frac{1}{n}\sum_{i=1}^n E(Y_i) = q = F(x) \quad\text{（无偏）}.
   $$

3. **方差**：因为 $Y_i\in\{0,1\}$ 满足 $Y_i^2=Y_i$，所以 $\mathrm{Var}(Y_i)=E(Y_i^2)-[E(Y_i)]^2=q-q^2=q(1-q)$，由独立性得

   $$
   \mathrm{Var}[F_n(x)] = \frac{1}{n^2}\sum_{i=1}^n \mathrm{Var}(Y_i) = \frac{q(1-q)}{n} = \frac{F(x)[1-F(x)]}{n}.
   $$

**记住一句话**：固定 $x$ 后，**经验分布函数的题，就是 Bernoulli 样本均值 $\bar Y$ 的题**。

（补充理论层次：对每个固定 $x$，由大数定律有 $F_n(x)\to F(x)$；更强的 **Glivenko–Cantelli 定理** 保证了在所有 $x\in\mathbb R$ 上**同时一致收敛**：$\sup_{x\in\mathbb R}|F_n(x)-F(x)|\xrightarrow{\text{a.s.}} 0$。）

### 例：HW2-1

> 观测数据为：$0.1,\ 0.15,\ -0.15,\ 0.2,\ -0.25,\ 1,\ 0.18,\ -1.2,\ 0.5,\ -1.3$（$n=10$）。
> (1) 求样本均值和样本方差；
> (2) 证明当 $0<F(x)<1$ 时，$\dfrac{\sqrt{n}\{F_n(x)-F(x)\}}{\sqrt{F_n(x)\{1-F_n(x)\}}}\xrightarrow{d} N(0,1)$；
> (3) 近似计算 $P(|F_n(0)-F(0)|\ge 0.01)$。

#### (1) 计算样本均值与样本方差

先求和：

$$
\sum_{i=1}^{10} x_i = 0.1+0.15-0.15+0.2-0.25+1+0.18-1.2+0.5-1.3 = -0.77,
$$

所以 $\bar x = \dfrac{-0.77}{10} = -0.077$。

用题型 3 的恒等式算样本方差：

$$
\sum_{i=1}^{10} x_i^2 = 0.01+0.0225+0.0225+0.04+0.0625+1+0.0324+1.44+0.25+1.69 = 4.5699,
$$

$$
s^2 = \frac{\sum x_i^2 - n\bar x^2}{n-1} = \frac{4.5699 - 10\times(-0.077)^2}{9} = \frac{4.5699 - 0.05929}{9} = \frac{4.51061}{9} \approx 0.5012.
$$

#### (2) 证明渐近正态性（CLT + LLN + Slutsky 标准三步）

**为什么要走三步？** 中心极限定理（CLT）只能给出分母含**未知真值** $F(x)$ 的渐近正态，而题目要求分母换成**已知统计量** $F_n(x)$，因此必须用大数定律和 Slutsky 定理把分母替换掉（三步模板详解见 [Topic2-做题版](Topic2-做题版.md) 题型 4）。

**第 1 步（中心极限定理）**：$F_n(x)$ 是 i.i.d. 变量 $Y_i\sim B(1,F(x))$ 的样本均值，均值 $F(x)$，方差 $F(x)[1-F(x)]>0$，故

$$
\frac{\sqrt{n}\{F_n(x)-F(x)\}}{\sqrt{F(x)\{1-F(x)\}}} \xrightarrow{d} N(0,1).
$$

**第 2 步（大数定律 + 连续映射）**：由弱大数定律，$F_n(x)\xrightarrow{P} F(x)$。因为 $0<F(x)<1$，函数 $h(t)=\sqrt{\dfrac{F(x)[1-F(x)]}{t(1-t)}}$ 在 $t=F(x)$ 处连续，所以

$$
\sqrt{\frac{F(x)\{1-F(x)\}}{F_n(x)\{1-F_n(x)\}}} \xrightarrow{P} 1.
$$

**第 3 步（Slutsky 定理）**：把目标式拆成前两步的乘积（依分布收敛 $\times$ 依概率收敛到常数 $1$，极限分布不变）：

$$
\frac{\sqrt{n}\{F_n(x)-F(x)\}}{\sqrt{F_n(x)\{1-F_n(x)\}}}
=\underbrace{\frac{\sqrt{n}\{F_n(x)-F(x)\}}{\sqrt{F(x)\{1-F(x)\}}}}_{\xrightarrow{d}\, N(0,1)}
\cdot
\underbrace{\sqrt{\frac{F(x)\{1-F(x)\}}{F_n(x)\{1-F_n(x)\}}}}_{\xrightarrow{P}\, 1}
\xrightarrow{d} N(0,1).
$$

#### (3) 近似计算 $P(|F_n(0)-F(0)|\ge 0.01)$

先数出样本中 $\le 0$ 的观测值：$-0.15,\ -0.25,\ -1.2,\ -1.3$，共 $4$ 个，所以

$$
F_n(0) = \frac{4}{10} = 0.4.
$$

由第 (2) 问，统计量 $\dfrac{\sqrt{n}\{F_n(0)-F(0)\}}{\sqrt{F_n(0)\{1-F_n(0)\}}}$ 近似服从 $N(0,1)$。代入 $n=10$ 与 $F_n(0)=0.4$：

$$
\begin{aligned}
P(|F_n(0)-F(0)|\ge 0.01)
&=P\!\left(\left|\frac{\sqrt{10}\{F_n(0)-F(0)\}}{\sqrt{F_n(0)\{1-F_n(0)\}}}\right| \ge \frac{0.01\sqrt{10}}{\sqrt{0.4\times 0.6}}\right)\\
&\approx P(|Z|\ge 0.06455)
=2\big[1-\Phi(0.06455)\big] \approx 2(1-0.5257) \approx 0.949.
\end{aligned}
$$

（注：这里 $n=10$ 很小，$F_n(0)$ 只能以 $0.1$ 为步长跳跃，正态近似仅用于演示第 (2) 问的套用方法；若已知真实 $q=F(0)$，应直接用精确二项分布 $B(10,q)$ 求和。）

!!! warning "易错点"
    - **(2) 的分母是 $F_n(x)$ 不是 $F(x)$**：只写 CLT 会直接丢分，必须补齐“大数定律 + Slutsky 定理”替换分母。
    - **数 $F_n(0)$ 时包含等号**：定义是 $X_i\le 0$，如果数据里有恰好等于 $0$ 的点，必须算进去。

---

## 题型 6：最小值、最大值的分布

**题目长这样**："Let $Y=X_{(1)}$ be the smallest order statistic. Obtain the p.d.f. of $Y$; calculate $E(Y)$ and $\mathrm{Var}(Y)$."

把样本从小到大排成 $X_{(1)}\le X_{(2)}\le\dots\le X_{(n)}$，其中 $X_{(1)}=\min_i X_i$ 是最小值，$X_{(n)}=\max_i X_i$ 是最大值。

### 核心直觉：千万别死背密度，从两个等价事件现推

只需要记住两条白话等价关系：
- **最大值不超过 $y$** $\iff$ **每一个** $X_i$ 都不超过 $y$：

  $$
  \{X_{(n)}\le y\} = \{X_1\le y,\ X_2\le y,\ \dots,\ X_n\le y\}.
  $$

- **最小值大于 $y$** $\iff$ **每一个** $X_i$ 都大于 $y$：

  $$
  \{X_{(1)}>y\} = \{X_1>y,\ X_2>y,\ \dots,\ X_n>y\}.
  $$

利用 $X_1,\dots,X_n$ i.i.d.，立刻写成 $n$ 次方：

$$
F_{X_{(n)}}(y) = P(X_{(n)}\le y) = [F(y)]^n,
$$

$$
F_{X_{(1)}}(y) = 1 - P(X_{(1)}>y) = 1 - [1-F(y)]^n.
$$

对 $y$ 用复合函数求导（链式法则），注意求最小值密度时**两个负号抵消**：

$$
f_{X_{(n)}}(y) = \frac{d}{dy}[F(y)]^n = n[F(y)]^{n-1}f(y),
$$

$$
f_{X_{(1)}}(y) = \frac{d}{dy}\Big(1-[1-F(y)]^n\Big) = -n[1-F(y)]^{n-1}\cdot\big(-f(y)\big) = n[1-F(y)]^{n-1}f(y).
$$

### 解题步骤与 Gamma 函数工具

1. 若题干只给总体密度 $f(x)$，先积分求总体分布函数 $F(x)=\int_{-\infty}^x f(t)\,dt$。
2. 最大值写 $F_{X_{(n)}}(y)=F(y)^n$；最小值写 $P(X_{(1)}>y)=[1-F(y)]^n$，再取 $1-\cdot$ 得 $F_{X_{(1)}}(y)$。
3. 对 $y$ 求导得密度函数，同时写清支撑集。
4. 求期望与方差：常用 **Gamma 函数** $\Gamma(a)=\int_0^\infty u^{a-1}e^{-u}\,du$（$a>0$）化简积分。常用性质：
   - $\Gamma(a+1)=a\Gamma(a)$，$\Gamma(1)=1$，$\Gamma(n)=(n-1)!$，$\Gamma(1/2)=\sqrt{\pi}$。

### 例 1：HW2-6（Weibull 分布的最小值）

> 设 $X_1,\dots,X_n$ i.i.d.，总体密度 $f(x)=\alpha\beta x^{\beta-1}e^{-\alpha x^\beta}$（$x>0$，$\alpha>0,\beta>0$）。求 $Y=X_{(1)}$ 的密度函数、$E(Y)$ 与 $\mathrm{Var}(Y)$。

**第 1 步：求总体分布函数 $F(x)$**。当 $x>0$ 时，做换元 $u=\alpha t^\beta$，则 $du=\alpha\beta t^{\beta-1}dt$（刚好把被积函数前面的因子全部吃掉！），积分上限变为 $\alpha x^\beta$：

$$
F(x)=\int_0^x \alpha\beta t^{\beta-1}e^{-\alpha t^\beta}\,dt
=\int_0^{\alpha x^\beta} e^{-u}\,du
=1-e^{-\alpha x^\beta},\qquad x>0.
$$

**第 2 步：求最小值的生存函数与分布函数**。对 $y>0$：

$$
P(Y>y)=[1-F(y)]^n=\big(e^{-\alpha y^\beta}\big)^n=e^{-n\alpha y^\beta},
$$

所以 $F_Y(y)=1-e^{-n\alpha y^\beta}$（$y>0$）。

**第 3 步：求导得密度函数**。

$$
f_Y(y)=F_Y'(y)=n\alpha\beta y^{\beta-1}e^{-n\alpha y^\beta},\qquad y>0.
$$

和原密度对比会发现：只是参数 $\alpha$ 变成了 $n\alpha$，也就是说 **Weibull 分布的最小值仍然是 Weibull 分布**（特例 $\beta=1$ 即指数分布的最小值仍是参数 $n\alpha$ 的指数分布）。

**第 4 步：一次算出 $k$ 阶矩 $E(Y^k)$，再代 $k=1,2$**。

做换元 $u=n\alpha y^\beta$，则 $y=\left(\dfrac{u}{n\alpha}\right)^{1/\beta}$，$du=n\alpha\beta y^{\beta-1}dy$：

$$
\begin{aligned}
E(Y^k)
&=\int_0^\infty y^k\cdot n\alpha\beta y^{\beta-1}e^{-n\alpha y^\beta}\,dy\\
&=\int_0^\infty \left(\frac{u}{n\alpha}\right)^{k/\beta} e^{-u}\,du\\
&=(n\alpha)^{-k/\beta}\int_0^\infty u^{(1+k/\beta)-1}e^{-u}\,du
=(n\alpha)^{-k/\beta}\,\Gamma\!\left(1+\frac{k}{\beta}\right).
\end{aligned}
$$

取 $k=1$ 与 $k=2$，立即得到期望和方差：

$$
E(Y)=(n\alpha)^{-1/\beta}\,\Gamma\!\left(1+\frac{1}{\beta}\right),
$$

$$
\mathrm{Var}(Y)=E(Y^2)-[E(Y)]^2=(n\alpha)^{-2/\beta}\left[\Gamma\!\left(1+\frac{2}{\beta}\right)-\Gamma^2\!\left(1+\frac{1}{\beta}\right)\right].
$$

### 例 2：均匀分布 $U(0,\theta)$ 的最大值（Topic 3 高频预备）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} U(0,\theta)$，求 $X_{(n)}$ 的密度、期望与方差。

在 $0<y<\theta$ 上，$f(y)=\dfrac{1}{\theta}$，$F(y)=\dfrac{y}{\theta}$。由 $F_{X_{(n)}}(y)=\left(\dfrac{y}{\theta}\right)^n$ 求导得：

$$
f_{X_{(n)}}(y)=\frac{n y^{n-1}}{\theta^n},\qquad 0<y<\theta.
$$

逐项积分求期望与二阶矩：

$$
E[X_{(n)}]=\int_0^\theta y\cdot\frac{ny^{n-1}}{\theta^n}\,dy
=\frac{n}{\theta^n}\left[\frac{y^{n+1}}{n+1}\right]_0^\theta
=\frac{n}{n+1}\theta,
$$

$$
E[X_{(n)}^2]=\int_0^\theta y^2\cdot\frac{ny^{n-1}}{\theta^n}\,dy
=\frac{n}{\theta^n}\left[\frac{y^{n+2}}{n+2}\right]_0^\theta
=\frac{n}{n+2}\theta^2.
$$

通分求方差：

$$
\begin{aligned}
\mathrm{Var}[X_{(n)}]
&=\frac{n}{n+2}\theta^2 - \frac{n^2}{(n+1)^2}\theta^2
=n\theta^2\cdot\frac{(n+1)^2 - n(n+2)}{(n+2)(n+1)^2}\\
&=n\theta^2\cdot\frac{(n^2+2n+1)-(n^2+2n)}{(n+1)^2(n+2)}
=\frac{n\theta^2}{(n+1)^2(n+2)}.
\end{aligned}
$$

!!! warning "易错点"
    - **最小值切忌错写成 $P(X_{(1)}\le y)=F(y)^n$**：那是最大值的公式！最小值一定要走“全部 $>y$”这条路：$P(X_{(1)}>y)=[1-F(y)]^n$。
    - **换元积分检查 $du$**：做 $u=n\alpha y^\beta$ 时别漏掉 $du$ 里的常数系数，它刚好和密度前的系数消掉。
    - **Gamma 函数的指数差 1**：$\int_0^\infty u^{r}e^{-u}du=\Gamma(r+1)$，不是 $\Gamma(r)$！

---

# 全章总复盘

学完全章 6 个题型后，用下面 4 块内容把整章压缩成考场反应。

## 1. 全章题型总览与考场速认表

本章计算题主要对应 HW1、HW2，按题型归为 6 类：

| 题型 | 题目信号 / 考法 | 核心动作 | 对应作业 |
|---|---|---|---|
| 1 写样本空间和样本分布 | "sample space and sampling distribution" | 定支撑集 + i.i.d. 密度连乘并合并指数（无放回用乘法公式） | HW1-1 |
| 2 判断是不是统计量 | "which of the followings are statistics" | 先把 $E,\mathrm{Var}$ 换成参数化简，看是否还剩未知参数 | HW1-1 |
| 3 均值与方差恒等式 | 证平方和分解、求 $E(S^2)$、线性变换 | 用 $\sum X_i=n\bar X$ 与 $\sum(X_i-\bar X)=0$ 消交叉项 | HW1-2 |
| 4 样本均值概率与样本量 | $P(\|\bar X-\mu\|<d)\ge 1-\alpha$ 求 $n$ | 乘 $\sqrt{n}/\sigma$ 标准化 $\to$ 查 $z_{\alpha/2}$ $\to$ 向上取整 | HW1-4 |
| 5 经验分布函数 | $F_n(x)$ 的分布、渐近正态与近似概率 | 视为 $B(1,F(x))$ 均值；替换分母走 CLT + LLN + Slutsky | HW2-1 |
| 6 最小值 / 最大值分布 | $X_{(1)}$ 或 $X_{(n)}$ 的密度、期望、方差 | 最大值用 $\{X_i\le y\}$，最小值用 $\{X_i>y\}$，求导 + Gamma 积分 | HW2-6 |

!!! note "跨章索引"
    HW1-3（两个独立二项分布相加的分布）使用的是特征函数法，归在 [Topic2-做题版](Topic2-做题版.md) 题型 3。

## 2. 合上讲义试一试：能否从起点恢复答案

1. 若 $Y_i=2X_i+3$，为什么样本方差变为 $4S_X^2$，而不是 $2S_X^2+3$？
2. 不翻前面的公式，你能从 $\sum(X_i-\mu)^2=(n-1)S^2+n(\bar X-\mu)^2$ 两边取期望，一步推出 $E(S^2)=\sigma^2$ 吗？
3. 为什么求 $P(|F_n(x)-F(x)|/\sqrt{F_n(x)[1-F_n(x)]/n}\le c)$ 时，单靠中心极限定理还不够？
4. 若 $X_i\sim U(0,\theta)$，忘了最大值密度时，你能否只从“每个样本都不超过 $t$”出发重新算出 $E[X_{(n)}]$？

??? tip "推导提示与核对"
    1. $Y_i-\bar Y=2(X_i-\bar X)$，平移量 $+3$ 相减消掉，平方求和后系数 $2$ 变成 $4$。
    2. 移项取期望：$E[(n-1)S^2]=\sum E(X_i-\mu)^2 - nE(\bar X-\mu)^2 = n\sigma^2 - n(\sigma^2/n) = (n-1)\sigma^2$。
    3. CLT 给出的是分母含未知真值 $F(x)$ 的渐近正态；把分母替换成随机变量 $F_n(x)$ 必须额外用大数定律 + 连续映射 + Slutsky 定理。
    4. $P(X_{(n)}\le t)=(t/\theta)^n$，求导得 $nt^{n-1}/\theta^n$，乘 $t$ 在 $(0,\theta)$ 上积分得 $\dfrac{n}{n+1}\theta$。

## 3. 概念题速记

判断与填空题常考这些辨析点：

- **简单随机样本** = 独立 + 与总体同分布（i.i.d.）。有放回抽样是简单随机样本；无放回抽样各次不独立，严格来说不是，但 $n/N$ 很小时可近似当作有放回。
- **统计量**不能含任何未知参数，具有**两重性**：抽样前是随机变量（大写 $\bar X,S^2$），抽样后是具体实数（小写 $\bar x,s^2$）。
- **分母区分**：样本方差 $S^2=\frac{1}{n-1}\sum(X_i-\bar X)^2$ 分母是 $n-1$；样本 $k$ 阶中心矩 $m_{n,k}=\frac{1}{n}\sum(X_i-\bar X)^k$ 分母是 $n$。
- **均值与方差性质**：$\sum(X_i-\bar X)=0$；$\sum(X_i-c)^2$ 在 $c=\bar X$ 时取唯一最小值；$Y_i=aX_i+b \implies \bar Y=a\bar X+b,\ S_Y^2=a^2S_X^2$。
- **样本偏度、峰度**：正态数据下两者都接近 $0$（样本峰度定义中已减去 $3$）。
- **经验分布函数**：固定 $x$ 时 $nF_n(x)\sim B(n,F(x))$，满足逐点大数定律；**Glivenko–Cantelli 定理**保证 $\sup_x|F_n(x)-F(x)|\xrightarrow{\text{a.s.}} 0$（一致收敛）。
- **参数推断 vs 非参数推断**：参数推断假设总体属于某个已知分布族（可以是正态、二项、泊松、指数等任意已知形式，**不等同于正态假设**），只剩有限个未知参数；非参数推断不预设具体分布形式。
- **两类推断任务**：估计（点估计、区间估计）与假设检验。

## 4. 全章公式检查卡

| 用途 | 公式 |
|---|---|
| 方差线性组合 | $\mathrm{Var}(aX+bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)+2ab\,\mathrm{Cov}(X,Y)$ |
| Bernoulli 单点概率 | $P(X=x)=p^x(1-p)^{1-x}$，$x\in\{0,1\}$ |
| 平方和恒等式 | $(n-1)S^2=\sum_{i=1}^n X_i^2-n\bar X^2$ |
| 围绕 $\mu$ 的分解 | $\sum_{i=1}^n(X_i-\mu)^2=(n-1)S^2+n(\bar X-\mu)^2$ |
| 双侧求样本量 | $n\ge(z_{\alpha/2}\,\sigma/d)^2$，向上取整（单侧用 $z_\alpha$） |
| 经验分布函数 | $nF_n(x)\sim B(n,F(x))$，$EF_n(x)=F(x)$，$\mathrm{Var}F_n(x)=\dfrac{F(x)[1-F(x)]}{n}$ |
| 最大值分布与密度 | $P(X_{(n)}\le y)=F(y)^n$，$f_{X_{(n)}}(y)=nF(y)^{n-1}f(y)$ |
| 最小值分布与密度 | $P(X_{(1)}>y)=[1-F(y)]^n$，$f_{X_{(1)}}(y)=n[1-F(y)]^{n-1}f(y)$ |
| $U(0,\theta)$ 最大值 | $E[X_{(n)}]=\dfrac{n}{n+1}\theta$，$\mathrm{Var}[X_{(n)}]=\dfrac{n\theta^2}{(n+1)^2(n+2)}$ |
| Gamma 函数 | $\Gamma(a)=\int_0^\infty u^{a-1}e^{-u}du$，$\Gamma(a+1)=a\Gamma(a)$，$\Gamma(n)=(n-1)!$，$\Gamma(\frac{1}{2})=\sqrt{\pi}$ |
