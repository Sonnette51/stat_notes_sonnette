---
title: Topic 7 做题版：贝叶斯推断
tags:
  - 数理统计
  - 做题版
  - 贝叶斯推断
  - 共轭先验
  - 后验分布
aliases:
  - Topic7做题版
  - 贝叶斯做题版
---

# Topic 7 做题版：贝叶斯推断

## 先从这里开始：为什么需要另一种统计学世界观？

设想你随手从口袋里摸出一枚硬币，抛了 $3$ 次，碰巧 $3$ 次全是正面。
如果用前面 [Topic3-做题版](Topic3-做题版.md) 的极大似然估计（MLE），公式会非常机械地告诉你：这枚硬币朝正面的概率是 $\hat p = \frac{3}{3} = 1$（也就是说以后永远不会出反面！）。但我们的常识强烈反对这个结论——在抛这 $3$ 次之前，我们就知道绝大多数正常硬币的正面概率都在 $0.5$ 附近，区区 $3$ 次正面不足以把概率直接拉到 $1$。

这就是**贝叶斯学派**与前六章**频率学派**的根本分岔口：
- **频率学派**：把未知参数 $\theta$ 当作一个**固定常数**，只靠当前这批数据说话（因此小样本时容易出现 $\hat p=1$ 这类极端结论，且置信区间不能说“$\theta$ 落在这个数区间里的概率是 $95\%$”）。
- **贝叶斯学派**：把未知参数 $\theta$ 也当作**随机变量**。在看数据之前，先用一个**先验分布（prior）** $\pi(\theta)$ 表达你对 $\theta$ 的初始判断；拿到数据 $\boldsymbol x$ 后，用贝叶斯公式把先验更新成**后验分布（posterior）** $\pi(\theta\mid\boldsymbol x)$，之后所有的估计、区间、检验和预测，**全部直接从后验分布里读出来**！

!!! note "本章学习路线（按顺序往下读即可，无需提前背总表）"
    本章所有计算题几乎都沿着同一条流水线推进——**先算后验，再用后验做决策**，分 3 步学完：
    1. **核心算子（题型 1）**：学会用“核技巧”不求积分就认出共轭后验分布（Beta–二项、正态–正态、Gamma–Poisson、正态–Gamma）。
    2. **用后验做四大统计任务（题型 2–6）**：从后验直接推出点估计与 PMSE 最优性（题型 2–3）、可信区间（题型 4）、贝叶斯假设检验（题型 5）和后验预测新数据（题型 6）。
    3. **追问先验从哪来（题型 7）**：了解没有主观信息时怎么造无信息先验（均匀、Jeffreys）、最大熵先验与层次模型。

    全章学完后，章末的**全章总复盘**汇总了 7 大题型速认表、贝叶斯 vs 频率学派核心对照、自测题与公式检查卡，帮你一次串通。原版 [Topic7-贝叶斯推断](../Topic7-贝叶斯推断.md) 可作完整理论拓展。

### 动手前先分清三个分布（以及积分到底对谁做）

联合密度 $p(\boldsymbol x,\theta)$ 有两种完全等价的条件分解：

$$
f(\boldsymbol x\mid\theta)\,\pi(\theta) = \pi(\theta\mid\boldsymbol x)\,m(\boldsymbol x).
$$

两边对参数 $\theta$ 积分，因后验密度积分为 $1$，立刻得到边缘密度 $m(\boldsymbol x) = \int f(\boldsymbol x\mid\theta)\pi(\theta)\,d\theta$，移项就是贝叶斯公式。务必分清三个角色：
- **抽样分布 / 似然 $f(\boldsymbol x\mid\theta)$**：给定参数 $\theta$ 会产生怎样的数据（当数据 $\boldsymbol x$ 固定、把 $\theta$ 看作变量时称为似然；注意似然本身对 $\theta$ 积分**不等于 $1$**，不能直接当参数分布用）。
- **先验分布 $\pi(\theta)$**：看数据之前，关于参数 $\theta$ 的概率分布。
- **后验分布 $\pi(\theta\mid\boldsymbol x)$**：数据 $\boldsymbol x$ 已经固定，关于参数 $\theta$ 更新后的概率分布。

**做题第一纪律**：永远先写清楚**参数的取值范围（支撑集）**再乘密度；后面扔掉不含 $\theta$ 的常数因子时，**绝对不能把含 $\theta$ 的范围约束（如 $\theta\le x$）一起扔掉**！

---

## 题型 1：求后验分布（核技巧与共轭先验）

### 核心直觉：为什么几乎从来不用硬算分母的积分？

贝叶斯公式写作：

$$
\pi(\theta\mid\boldsymbol x) = \frac{f(\boldsymbol x\mid\theta)\,\pi(\theta)}{\int f(\boldsymbol x\mid\theta)\,\pi(\theta)\,d\theta} \;\propto\; f(\boldsymbol x\mid\theta)\,\pi(\theta).
$$

分母 $m(\boldsymbol x)$ **完全不含 $\theta$**，它的唯一作用就是乘上一个归一化常数，让后验关于 $\theta$ 的总积分等于 $1$。因此只要我们认出分子中**关于 $\theta$ 的函数形状（称为“核”，kernel）**属于哪个已知分布族，归一化常数就已经被唯一确定了，根本不必硬算分母积分！

### 核技巧 3 步流程与三大高频核

1. 写出 $\text{似然 } f(\boldsymbol x\mid\theta) \times \text{先验 } \pi(\theta)$，并标明 $\theta$ 的支撑范围；
2. **把所有不含 $\theta$ 的因子全部扔掉**（如 $\binom{n}{x}$、$\frac{1}{B(a,b)}$、$(2\pi\sigma^2)^{-n/2}$ 等，全并入比例号 $\propto$）；
3. 合并同底数幂或对指数配方，与下面的标准核比对，直接读出后验分布及其参数：

| 核（只看关于 $\theta$ 的表达式与支撑集） | 对应的后验分布 |
|---|---|
| $\theta^{A-1}(1-\theta)^{B-1}$，$\ 0 < \theta < 1$ | $\mathrm{Beta}(A,B)$ |
| $\theta^{A-1}e^{-B\theta}$，$\ \theta > 0$ | $\Gamma(A,B)$（形状 $A$，速率 $B$） |
| $\exp\!\left\{-\dfrac{(\theta-m)^2}{2v}\right\}$，$\ \theta\in\mathbb R$ | $N(m,v)$ |

如果选用的先验让**后验与先验落在同一个分布族**（只是参数更新了），就称该先验为**共轭先验（conjugate prior）**。

### 例 1：二项抽样 + Beta 先验（课件经典）

> 设 $X\mid\theta \sim B(n,\theta)$，先验 $\theta \sim \mathrm{Beta}(a,b)$（$a,b>0$）。求后验分布。

**慢动作推导**：

$$
\pi(\theta\mid x) \propto \underbrace{\theta^x(1-\theta)^{n-x}}_{\text{似然，扔掉 }\binom{n}{x}} \cdot \underbrace{\theta^{a-1}(1-\theta)^{b-1}}_{\text{先验，扔掉 }1/B(a,b)}
= \theta^{(a+x)-1}(1-\theta)^{(b+n-x)-1}, \qquad 0<\theta<1.
$$

对照 Beta 核，直接读出后验分布：

$$
\theta\mid x \sim \mathrm{Beta}(a+x,\ b+n-x).
$$

**直觉记忆**：第一个参数 $a$ 加上**成功次数 $x$**，第二个参数 $b$ 加上**失败次数 $n-x$**（$a+b$ 扮演着后验均值加权中的“先验有效样本量”；注意不要无条件把 $a,b$ 误当成真实历史次数，伪观测次数取决于选定的基准先验）。特别地，$\mathrm{Beta}(1,1)$ 就是均匀分布 $U(0,1)$。

!!! tip "Beta 分布的均值、方差与众数都能从核一步现推（不怕忘）"
    已知 Beta 函数 $B(A,B)=\int_0^1 \theta^{A-1}(1-\theta)^{B-1}d\theta = \dfrac{\Gamma(A)\Gamma(B)}{\Gamma(A+B)}$，且 $\Gamma(z+1)=z\Gamma(z)$。
    对 $\theta\sim\mathrm{Beta}(A,B)$，算一阶矩只需把幂次加 $1$ 再凑回 Beta 积分：

    $$
    E(\theta) = \frac{1}{B(A,B)}\int_0^1 \theta^A(1-\theta)^{B-1}d\theta = \frac{B(A+1,B)}{B(A,B)} = \frac{\Gamma(A+1)\Gamma(A+B)}{\Gamma(A)\Gamma(A+B+1)} = \frac{A}{A+B}.
    $$

    同理把幂次加 $2$ 得 $E(\theta^2) = \dfrac{B(A+2,B)}{B(A,B)} = \dfrac{A(A+1)}{(A+B)(A+B+1)}$，用 $E(\theta^2)-[E(\theta)]^2$ 通分即得：

    $$
    \mathrm{Var}(\theta) = \frac{AB}{(A+B)^2(A+B+1)}.
    $$

    求众数（MAP）：对 $\ln\pi = (A-1)\ln\theta + (B-1)\ln(1-\theta) + \text{const}$ 求导令为 $0$，得 $\dfrac{A-1}{\theta}=\dfrac{B-1}{1-\theta} \implies \text{众数} = \dfrac{A-1}{A+B-2}$（**必须满足 $A>1, B>1$ 才是内点极大值**！若 $A\le 1$ 或 $B\le 1$ 需检查端点趋势；$A=B=1$ 时密度是常数，众数不唯一）。

### 例 2：正态均值 + 正态先验（$\sigma^2$ 已知，彻底展开配方！）

> 设 $X_1,\dots,X_n\mid\theta \overset{\text{i.i.d.}}{\sim} N(\theta,\sigma^2)$（$\sigma^2$ 已知），先验 $\theta \sim N(\mu,\tau^2)$。求后验分布。

**慢动作推导（不要死背交叉分式，学会“收集二次项 $A$ 与一次项 $-2B$”）**：
1. 写似然 $\times$ 先验，扔掉所有常数因子：

   $$
   \pi(\theta\mid\boldsymbol x) \propto \exp\!\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(x_i-\theta)^2 - \frac{1}{2\tau^2}(\theta-\mu)^2\right\}.
   $$

2. 用 [Topic1-做题版](Topic1-做题版.md) 题型 3 恒等式 $\sum(x_i-\theta)^2 = \sum(x_i-\bar x)^2 + n(\theta-\bar x)^2$。其中 $\sum(x_i-\bar x)^2$ 不含 $\theta$，拆成独立乘积因子后**直接扔掉**！
3. 把指数里剩下的两项（先提走 $-\frac{1}{2}$）展开并按 $\theta$ 的幂次合并：

   $$
   \begin{aligned}
   \frac{n}{\sigma^2}(\theta-\bar x)^2 + \frac{1}{\tau^2}(\theta-\mu)^2
   &= \underbrace{\left(\frac{n}{\sigma^2}+\frac{1}{\tau^2}\right)}_{A}\theta^2 - 2\underbrace{\left(\frac{n\bar x}{\sigma^2}+\frac{\mu}{\tau^2}\right)}_{B}\theta + C \\
   &= A\left(\theta - \frac{B}{A}\right)^2 + \underbrace{\left(C - \frac{B^2}{A}\right)}_{\text{不含 }\theta\text{，扔掉！}}.
   \end{aligned}
   $$

4. 代回指数得 $\pi(\theta\mid\boldsymbol x) \propto \exp\!\left\{-\dfrac{A}{2}\left(\theta-\dfrac{B}{A}\right)^2\right\}$，对照正态核立刻读出后验为 **$N(\mu_n,\eta_n^2)$**，其中后验均值 $\mu_n = B/A$、后验方差 $\eta_n^2 = 1/A$！

**最好记的物理意义——精度（方差的倒数）相加与加权**：

$$
\frac{1}{\eta_n^2} = \frac{n}{\sigma^2} + \frac{1}{\tau^2}, \qquad
\mu_n = \frac{\dfrac{n}{\sigma^2}\bar x + \dfrac{1}{\tau^2}\mu}{\dfrac{n}{\sigma^2}+\dfrac{1}{\tau^2}}
= \frac{\sigma^2/n}{\sigma^2/n + \tau^2}\,\mu + \frac{\tau^2}{\sigma^2/n + \tau^2}\,\bar x.
$$

- **后验精度 $=$ 数据精度 $+$ 先验精度**（信息越多，精度越大，方差 $\eta_n^2 = \frac{\sigma^2\tau^2}{n\tau^2+\sigma^2}$ 越窄）；
- **后验均值 $=$ 先验均值 $\mu$ 与样本均值 $\bar x$ 按精度加权平均**（谁更准，权重就更大！）。

### 例 3：Poisson 抽样 + Gamma 先验

> 设 $X_1,\dots,X_n\mid\lambda \overset{\text{i.i.d.}}{\sim} P(\lambda)$，先验 $\lambda\sim\Gamma(\alpha,\beta)$（密度 $\propto \lambda^{\alpha-1}e^{-\beta\lambda}$）。求后验。

**解**：扔掉 $\prod (x_i!)^{-1}$ 与先验常数，合并同底数幂：

$$
\pi(\lambda\mid\boldsymbol x) \propto \left(\lambda^{\sum x_i} e^{-n\lambda}\right)\cdot\left(\lambda^{\alpha-1}e^{-\beta\lambda}\right)
= \lambda^{(\alpha+\sum x_i)-1} e^{-(\beta+n)\lambda}, \qquad \lambda > 0.
$$

对照 Gamma 核，得后验 $\lambda\mid\boldsymbol x \sim \Gamma\!\left(\alpha+\sum_{i=1}^n x_i,\ \beta+n\right)$，后验均值为 $\dfrac{\alpha+\sum x_i}{\beta+n}$。

### 规律提升：指数族的通用共轭先验

上述三个例子其实都是同一个规律的特例：若单点密度属指数族 $C(\theta)\exp\{\sum_j Q_j(\theta)T_j(x)\}h(x)$，则样本似然 $\propto C(\theta)^n\exp\{\sum_j Q_j(\theta)\sum_i T_j(x_i)\}$。只要取先验 $\pi(\theta)\propto C(\theta)^{\tau_0}\exp\{\sum_j Q_j(\theta)\tau_j\}$，乘起来后形式完全不变，参数机械更新为：

$$
\tau_0 \longrightarrow \tau_0 + n, \qquad \tau_j \longrightarrow \tau_j + \sum_{i=1}^n T_j(x_i).
$$

### 进阶例 4（选读）：均值与方差都未知的正态–Gamma 共轭先验

设 $\tau = 1/\sigma^2$（精度）。取两层先验：$\tau \sim \Gamma(\alpha,\beta)$（速率参数 $\beta$），给定 $\tau$ 时 $\mu\mid\tau \sim N\!\left(\nu,\ \dfrac{1}{k\tau}\right)$。

**慢动作推导（补全关键平方和拆解）**：
1. 似然 $\propto \tau^{n/2}\exp\!\left\{-\frac{\tau}{2}\sum(x_i-\mu)^2\right\}$；两层先验相乘 $\propto \tau^{\alpha-1}e^{-\beta\tau}\cdot \tau^{1/2}\exp\!\left\{-\frac{k\tau}{2}(\mu-\nu)^2\right\}$。
2. 全部相乘得联合后验核（**切勿漏掉条件正态带来的 $\tau^{1/2}$！**）：

   $$
   \pi(\mu,\tau\mid\boldsymbol x) \propto \tau^{\alpha + n/2 - 1/2}\exp\!\left\{-\tau\left[\beta + \frac{1}{2}\sum_{i=1}^n(x_i-\mu)^2 + \frac{k}{2}(\mu-\nu)^2\right]\right\}.
   $$

3. **关键代数配方**：先用恒等式 $\sum(x_i-\mu)^2 = \sum(x_i-\bar x)^2 + n(\mu-\bar x)^2$；再对两项含 $\mu$ 的平方和 $n(\mu-\bar x)^2 + k(\mu-\nu)^2$ 按例 2 方法配方，记 $\nu' = \dfrac{k\nu + n\bar x}{k+n}$：

   $$
   \begin{aligned}
   n(\mu-\bar x)^2 + k(\mu-\nu)^2
   &= (n+k)(\mu-\nu')^2 + n(\bar x-\nu')^2 + k(\nu-\nu')^2 \\
   &= (n+k)(\mu-\nu')^2 + \frac{nk}{n+k}(\bar x-\nu)^2.
   \end{aligned}
   $$

   （验证交叉项：$n(\bar x-\nu') + k(\nu-\nu') = (n\bar x+k\nu) - (n+k)\nu' = 0$，且 $\bar x-\nu' = \frac{k}{n+k}(\bar x-\nu)$、$\nu-\nu' = \frac{-n}{n+k}(\bar x-\nu)$，平方加权相加正好得 $\frac{nk^2+kn^2}{(n+k)^2}(\bar x-\nu)^2 = \frac{nk}{n+k}(\bar x-\nu)^2$！）
4. 把联合后验拆回“边缘 Gamma 核 $\times$ 条件正态核”：

   $$
   \pi(\mu,\tau\mid\boldsymbol x) \propto \underbrace{\tau^{\alpha'-1}e^{-\beta'\tau}}_{\tau\mid\boldsymbol x\,\sim\,\Gamma(\alpha',\beta')} \cdot \underbrace{\tau^{1/2}\exp\!\left\{-\frac{k'\tau}{2}(\mu-\nu')^2\right\}}_{\mu\mid\tau,\boldsymbol x\,\sim\,N(\nu',\,1/(k'\tau))},
   $$

   直接读出更新后的四个参数：

   $$
   \alpha' = \alpha + \frac{n}{2}, \quad k' = k + n, \quad \nu' = \frac{k\nu + n\bar x}{k+n}, \quad \beta' = \beta + \frac{1}{2}\sum_{i=1}^n(x_i-\bar x)^2 + \frac{1}{2}\frac{nk}{n+k}(\bar x-\nu)^2.
   $$

   *易错提醒*：读 $\alpha'$ 时一定要先留出一个 $\tau^{1/2}$ 给条件正态核，不能把联合核里 $\tau^{\alpha+n/2-1/2}$ 的幂次直接当成 $\alpha'-1$！

---

## 题型 2：贝叶斯点估计

拿到后验分布 $\pi(\theta\mid\boldsymbol x)$ 后，如何输出一个具体的点估计值？常用三种：
1. **后验均值（Posterior Mean）**：$\hat\theta_{\text{均值}} = E(\theta\mid\boldsymbol x)$ —— 最常用，是平方误差损失（PMSE）下的唯一最优解（见题型 3）；
2. **后验众数（MAP, Maximum A Posteriori）**：使后验密度 $\pi(\theta\mid\boldsymbol x)$ 最大的点。求法与 MLE 完全一致：对 $\ln\pi(\theta\mid\boldsymbol x)$ 求导令为 $0$，支撑集有边界时检查单调性与端点；
3. **后验中位数（Posterior Median）**：后验分布的 $50\%$ 分位数，是绝对值损失 $E(|\theta-\delta|\mid\boldsymbol x)$ 下的最优解。

*何时三者相等？* 当后验为正态分布时三者重合。一般“对称”还不够：若后验是多峰对称分布，众数不在对称中心；若后验均值不存在（如 Cauchy），更谈不上重合。

### 例 1：二项 + Beta 先验（直观感受“先验被数据压倒”）

后验 $\mathrm{Beta}(a+x,\ b+n-x)$，由题型 1 结论立刻写出：

$$
\hat\theta_{\text{均值}} = \frac{x+a}{n+a+b}, \qquad
\hat\theta_{\text{MAP}} = \frac{x+a-1}{n+a+b-2} \quad (a+x>1,\ b+n-x>1).
$$

- **均匀先验（$a=b=1$）**：$\hat\theta_{\text{MAP}} = \dfrac{x}{n} = \hat\theta_{\text{MLE}}$；而 $\hat\theta_{\text{均值}} = \dfrac{x+1}{n+2}$（Laplace 平滑法则）。回到开头抛 3 次硬币（或抽 3 件全合格 $x=0,n=3$）：MLE 给出极端值 $0$，后验均值给出温和合理的 $\frac{0+1}{3+2}=0.2$！
- **大样本渐近性（数据压倒先验）**：当 $n\to\infty$ 时，常数 $a,b$ 相对 $n$ 可忽略，后验均值 $\approx \frac{x}{n}$、后验方差 $\approx \frac{x(n-x)}{n^3}$，与 MLE 及其渐近方差完全一致。
  *课件数值演示*：真值 $\theta=0.3$，故意选一个偏得很离谱的先验 $\mathrm{Beta}(14,6)$（先验均值高达 $0.7$）。当观测 $n=10, x=3$ 时，后验均值已被拉到 $\frac{17}{30}\approx 0.567$；当 $n=100, x=30$ 时，后验均值拉到 $\frac{44}{120}\approx 0.367$，数据越多越逼近真值 $0.3$。

### 例 2：正态 + 正态先验

后验为 $N(\mu_n,\eta_n^2)$，三种点估计完全重合，均为 $\mu_n$。随着 $n\to\infty$，数据精度 $n/\sigma^2 \to \infty$，$\bar x$ 的权重趋于 $1$，后验均值收敛到 MLE $\bar x$。

### 例 3：非共轭先验求 MAP（边界单调型，课件）

> 设单个观测 $f(x\mid\theta) = e^{-(x-\theta)}$（$x\ge\theta$），先验为 Cauchy 分布 $\pi(\theta) = \dfrac{1}{\pi(1+\theta^2)}$（$\theta\in\mathbb R$）。求 $\theta$ 的 MAP 估计。

**解**：
1. 写后验核（**务必保留支撑约束 $\theta \le x$！**）：

   $$
   \pi(\theta\mid x) \propto e^{-(x-\theta)} \cdot \frac{1}{1+\theta^2} \cdot I(\theta\le x) \propto \frac{e^\theta}{1+\theta^2}, \qquad \theta \le x.
   $$

2. 对 $g(\theta) = \dfrac{e^\theta}{1+\theta^2}$ 求导判断单调性：

   $$
   g'(\theta) = \frac{e^\theta(1+\theta^2) - e^\theta\cdot 2\theta}{(1+\theta^2)^2} = \frac{e^\theta(\theta - 1)^2}{(1+\theta^2)^2} \ge 0.
   $$

   导数处处非负（仅在 $\theta=1$ 处瞬时为 $0$），故后验密度在 $(-\infty, x]$ 上**严格递增**，最大值必在右端点取到，即 **$\hat\theta_{\text{MAP}} = x$**。

---

## 题型 3：后验均方误差（PMSE）

### 核心定义与零跳步证明

给定观测数据 $\boldsymbol x$，用任意估计值 $\delta = \delta(\boldsymbol x)$ 去估随机参数 $\theta$，其**后验均方误差（Posterior Mean Squared Error）**定义为：

$$
\mathrm{PMSE}(\delta) = E\!\left[(\theta - \delta)^2 \mid \boldsymbol x\right].
$$

（注意：这里是固定数据 $\boldsymbol x$，对**后验分布中的 $\theta$** 取期望，不同于频率学派 MSE 对样本 $\boldsymbol X$ 取期望！）

**慢动作证明：为什么后验均值使 PMSE 达到唯一最小？**
记后验均值 $m = E(\theta\mid\boldsymbol x)$、后验方差 $v = \mathrm{Var}(\theta\mid\boldsymbol x)$。在平方里加减一个 $m$：

$$
\begin{aligned}
\mathrm{PMSE}(\delta)
&= E\!\left[\big((\theta - m) + (m - \delta)\big)^2 \mid \boldsymbol x\right] \\
&= E\!\left[(\theta - m)^2 \mid \boldsymbol x\right] + 2(m-\delta)\underbrace{E\!\left[\theta - m \mid \boldsymbol x\right]}_{=\,m - m\,=\,0} + (m-\delta)^2 \\
&= \underbrace{\mathrm{Var}(\theta\mid\boldsymbol x)}_{\text{后验方差}} + \big(E(\theta\mid\boldsymbol x) - \delta\big)^2 \ge \mathrm{Var}(\theta\mid\boldsymbol x).
\end{aligned}
$$

第二项非负，等号成立当且仅当 **$\delta = E(\theta\mid\boldsymbol x)$**！由此立刻记住两条推论：
1. **后验均值的 PMSE 最小，就等于后验方差**；
2. 若题目改成估计函数 $g(\theta)$，同理平方损失下的最优估计是 **$E[g(\theta)\mid\boldsymbol x]$**（注意一般**不等于** $g(E[\theta\mid\boldsymbol x])$，比如 $E(\theta^2\mid\boldsymbol x) = [E(\theta\mid\boldsymbol x)]^2 + \mathrm{Var}(\theta\mid\boldsymbol x)$！）。

### 例 1：正态 + 正态（比较后验均值与 MLE 的 PMSE，课件）

后验 $N(\mu_n,\eta_n^2)$：
- 后验均值 $\mu_n$ 的 PMSE 直接等于后验方差：$\mathrm{PMSE}(\mu_n) = \eta_n^2 = \dfrac{\sigma^2\tau^2}{n\tau^2+\sigma^2}$。
- 频率 MLE $\bar x$ 的 PMSE：先算偏离后验均值的差 $\mu_n - \bar x = \dfrac{\sigma^2/n}{\sigma^2/n+\tau^2}(\mu-\bar x)$，代入分解式得

  $$
  \mathrm{PMSE}(\bar x) = \eta_n^2 + (\mu_n - \bar x)^2 = \eta_n^2 + \left(\frac{\sigma^2/n}{\sigma^2/n + \tau^2}\right)^2(\mu - \bar x)^2 \ge \eta_n^2.
  $$

- 特例（广义均匀先验 $\pi(\theta)\propto 1$，等价于 $\tau^2\to\infty$）：此时后验为 $N(\bar x,\sigma^2/n)$，后验均值退化为 $\bar x$，PMSE 为 $\sigma^2/n$，与频率学派结果数值完全重合。

### 例 2：二项 + 均匀先验（课件）

后验 $\mathrm{Beta}(x+1,\ n-x+1)$：
- 后验均值 $\dfrac{x+1}{n+2}$ 的 PMSE $=$ 后验方差 $= \dfrac{(x+1)(n-x+1)}{(n+2)^2(n+3)}$；
- MAP（即 MLE）$\dfrac{x}{n}$ 的 PMSE $= \dfrac{(x+1)(n-x+1)}{(n+2)^2(n+3)} + \left(\dfrac{x+1}{n+2}-\dfrac{x}{n}\right)^2$。

---

## 题型 4：可信区间（Credible Interval）

### 核心直觉：完全不需要枢轴量，直接切后验尾巴！

$1-\alpha$ **可信区间** $[L, U]$ 只需满足：

$$
P(L \le \theta \le U \mid \boldsymbol x) \ge 1-\alpha.
$$

- **做法**：直接从后验分布中切掉左右两尾各 $\alpha/2$（即取后验分布的 $\alpha/2$ 和 $1-\alpha/2$ 分位点）。特别地，当后验为正态 $N(m,v)$ 时，固定数据后 $\dfrac{\theta-m}{\sqrt{v}}\mid\boldsymbol x \sim N(0,1)$，反解直接得：

  $$
  \big[m - z_{\alpha/2}\sqrt{v},\ m + z_{\alpha/2}\sqrt{v}\big].
  $$

  *注意*：这里的 $\sqrt{v}$ 是**参数的后验标准差**，既不是样本标准差，也不是新观测的预测标准差！对于偏态后验，等尾可信区间通常不等同于最短的最高后验密度（HPD）区间。
- **与频率置信区间的核心区别**：拿到具体数值区间后，贝叶斯可信区间**可以直接说“在给定数据的条件下，$\theta$ 落在这个区间里的概率是 $95\%$”**（因为 $\theta$ 本身被视作随机变量）；频率置信区间绝不能这样说！

### 例：儿童 IQ 测验（课件）

> 某儿童一次 IQ 测验得分 $X\mid\theta \sim N(\theta, 100)$（测量方差 $\sigma^2=100$ 已知），人群先验 $\theta \sim N(100, 225)$（先验方差 $\tau^2=225$）。现测得 $x=115$（$n=1$）。求 $\theta$ 的 $95\%$ 可信区间，并与频率 $95\%$ 置信区间比较。

**解**：
1. **套用题型 1 例 2 求后验参数**（$n=1,\ \sigma^2=100,\ \tau^2=225,\ \mu=100,\ \bar x=115$）：

   $$
   \mu_1 = \frac{100}{100+225}\times 100 + \frac{225}{100+225}\times 115 = \frac{35875}{325} \approx 110.38,
   $$

   $$
   \eta_1^2 = \frac{100\times 225}{100+225} = \frac{22500}{325} \approx 69.23 \implies \eta_1 = \sqrt{69.23} \approx 8.32.
   $$

2. **算 $95\%$ 可信区间 vs 频率 $95\%$ 置信区间**：
   - **贝叶斯 $95\%$ 可信区间**：$110.38 \pm 1.96\times 8.32 = [94.08,\ 126.69]$（宽度 $32.61$）；
   - **频率 $95\%$ 置信区间**：$115 \pm 1.96\times 10 = [95.40,\ 134.60]$（宽度 $39.20$）。

**直观对比**：贝叶斯区间不仅把中心从 $115$ 向人群均值 $100$ 温和“收缩”到 $110.38$，而且因为融入了先验信息，区间明显更窄！

---

## 题型 5：贝叶斯假设检验

### 核心直觉：从“最小化后验期望损失”出发

设 $H_0:\theta\in\Theta_0$ 与 $H_1:\theta\in\Theta_1$ 的后验概率分别为 $p_0 = P(\theta\in\Theta_0\mid\boldsymbol x)$ 和 $p_1 = P(\theta\in\Theta_1\mid\boldsymbol x)$。
- 若判对损失为 $0$，误拒 $H_0$ 损失为 $c_{10}$，误接受 $H_0$ 损失为 $c_{01}$，则两个行动的后验期望损失分别为：

  $$
  \rho(\text{拒绝 } H_0 \mid \boldsymbol x) = c_{10}\,p_0, \qquad \rho(\text{接受 } H_0 \mid \boldsymbol x) = c_{01}\,p_1.
  $$

- 选择后验期望损失更小的行动，即当 **$c_{10}p_0 < c_{01}p_1$** 时拒绝 $H_0$。
- **最常见特例（$0\text{–}1$ 对称损失，$c_{10}=c_{01}=1$）**：直接比较后验概率——**哪个假设的后验概率最大，就接受哪个！**（可以无缝推广到 $3$ 个及以上互斥假设的比较。）

!!! warning "连续先验检验“点假设” $H_0:\\theta=\\theta_0$ 的陷阱"
    如果先验是连续密度，单个点 $\theta_0$ 的先验概率为 $0$，更新后后验概率依然恒为 $0$！要检验精确点假设，必须事先给 $\theta_0$ 分配一个正的点质量先验（如 $P(\theta=\theta_0)=0.5$，其余 $0.5$ 分配给连续密度），绝不能拿连续密度函数在 $\theta_0$ 处的高度当概率。

### 例 1：二项抽样 + 均匀先验（课件）

> $n=5$，均匀先验 $\theta\sim U(0,1)$，等损失检验 $H_0:\theta\le\frac{1}{2} \leftrightarrow H_1:\theta>\frac{1}{2}$。

**解**：后验为 $\mathrm{Beta}(x+1,\ 6-x)$，计算 $\alpha_0 = P(\theta\le\frac{1}{2}\mid x) = \displaystyle\int_0^{1/2}\frac{6!}{x!(5-x)!}\theta^x(1-\theta)^{5-x}\,d\theta$（用分部积分恰好对应二项分布尾概率 $\sum_{k=x+1}^6 \binom{6}{k}(\frac{1}{2})^6$，分母为 $2^6=64$）：

| 观测成功数 $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $\alpha_0 = P(\theta\le\frac{1}{2}\mid x)$ | $63/64$ | $57/64$ | $42/64$ | $22/64$ | $7/64$ | $1/64$ |
| 结论（比较 $\alpha_0$ 与 $1/2$） | 接受 $H_0$ | 接受 $H_0$ | 接受 $H_0$ | 拒绝 $H_0$ | 拒绝 $H_0$ | 拒绝 $H_0$ |

### 例 2：儿童 IQ（多假设也可直接比，课件）

接题型 4 例题，后验 $\theta\mid x \sim N(110.38,\ 8.32^2)$：
- **两假设检验** $H_0:\theta\le 100 \leftrightarrow H_1:\theta>100$：

  $$
  \alpha_0 = P(\theta\le 100\mid x) = \Phi\!\left(\frac{100 - 110.38}{8.32}\right) = \Phi(-1.248) \approx 0.106 < \alpha_1 = 0.894 \implies \text{拒绝 } H_0.
  $$

- **三假设比较**（$\theta\le 90$ vs $90<\theta<110$ vs $\theta\ge 110$）：
  算出三个区间的后验概率分别为 $0.007$、$0.474$、$0.518$，第三个最大，故接受 $\theta\ge 110$。

---

## 题型 6：后验预测分布（预测新数据）

### 核心直觉：为什么不能把后验均值直接代进抽样分布？

假设已观测到样本 $\boldsymbol x$，现在想预测**下一次独立观测** $Z\mid\theta \sim g(z\mid\theta)$ 的分布。由全概率公式，把“给定 $\theta$ 时 $Z$ 的分布”按后验 $\pi(\theta\mid\boldsymbol x)$ 对所有可能的 $\theta$ 加权积分：

$$
p(z\mid\boldsymbol x) = \int g(z\mid\theta)\,\pi(\theta\mid\boldsymbol x)\,d\theta.
$$

**为什么要积分，而不直接用 $g(z\mid\hat\theta)$？** 因为未来观测 $Z$ 的不确定性来自**两层**：
1. 哪怕真参数 $\theta$ 完全已知，新数据本身也有抽样噪声；
2. 我们并不知道真参数 $\theta$，它本身还有后验不确定性！

**正态预测的秒懂例子**：若 $\theta\mid\boldsymbol x \sim N(m, v)$ 且新观测 $Z\mid\theta \sim N(\theta,\sigma^2)$（给定 $\theta$ 与 $\boldsymbol x$ 独立），可把新观测写成 $Z = \theta + \varepsilon_{\text{new}}$（两独立正态之和），或者用全期望与全方差公式：

$$
E(Z\mid\boldsymbol x) = m, \qquad
\mathrm{Var}(Z\mid\boldsymbol x) = E[\mathrm{Var}(Z\mid\theta,\boldsymbol x)\mid\boldsymbol x] + \mathrm{Var}(E[Z\mid\theta,\boldsymbol x]\mid\boldsymbol x) = \sigma^2 + v.
$$

因此后验预测分布是 **$N(m,\ \sigma^2 + v)$**！如果图省事直接把 $\theta$ 换成后验均值 $m$，只会得到 $N(m,\sigma^2)$，硬生生漏掉了参数不确定性 $v$，算出的预测区间会偏窄！

### 例：赌徒预测问题（Beta–二项预测分布，课件）

> 赌徒前 $10$ 局赢了 $3$ 局，胜率 $\theta$ 取均匀先验 $U(0,1)$。预测接下来 $5$ 局赢的局数 $Z$ 的分布。

**慢动作推导**：
1. **先求后验**：前 $10$ 局 $n=10, x=3$，均匀先验 $\mathrm{Beta}(1,1)$ 更新为 $\theta\mid x \sim \mathrm{Beta}(4, 8)$，密度 $\dfrac{\theta^3(1-\theta)^7}{B(4,8)}$。
2. **代入预测积分并凑 Beta 函数**：未来 $5$ 局 $Z\mid\theta \sim B(5,\theta)$，于是对 $z=0,1,\dots,5$：

   $$
   \begin{aligned}
   p(z\mid x) &= \int_0^1 \binom{5}{z}\theta^z(1-\theta)^{5-z} \cdot \frac{\theta^3(1-\theta)^7}{B(4,8)}\,d\theta \\
   &= \binom{5}{z}\frac{1}{B(4,8)}\int_0^1 \theta^{(z+4)-1}(1-\theta)^{(13-z)-1}\,d\theta
   = \binom{5}{z}\frac{B(z+4,\ 13-z)}{B(4,8)}.
   \end{aligned}
   $$

   （以 $z=5$ 为例手算验证：$\binom{5}{5}\frac{B(9,8)}{B(4,8)} = \frac{8!7!/16!}{3!7!/11!} = \frac{8\times 7\times 6\times 5\times 4}{16\times 15\times 14\times 13\times 12} = \frac{1}{78} \approx 0.0128$。）

| 未来赢局数 $z$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $p(z\mid x)$ | $0.1813$ | $0.3022$ | $0.2747$ | $0.1648$ | $0.0641$ | $0.0128$ |

最可能赢 $1$ 局。（注：六个概率之和恰为 $1$；原课件表里 $z=5$ 印作 $0.02128$ 属笔误，正确值为 $1/78\approx 0.0128$。）

---

## 题型 7：先验分布的构造

如果手头没有明确的主观先验信息，怎么客观地选一个先验 $\pi(\theta)$？课程重点讲四类思路：

### 1. 均匀先验与“广义先验（Improper Prior）”的陷阱

最朴素的无信息先验是取常函数 $\pi(\theta) \propto 1$。当参数空间无界（如 $\mathbb R$ 或 $(0,\infty)$）时，$\int \pi(\theta)\,d\theta = \infty$，它不是合法概率密度，称为**广义先验**。

**使用广义先验的铁律：必须验证算出来的后验能否归一化（积分有限）！**
- *课件经典反例*：设 $X\sim\mathrm{Exp}$ 且均值参数为 $\mu>0$（密度 $\frac{1}{\mu}e^{-x/\mu}$），但我们只观测到一个右删失事件 $\{X\ge 1\}$，其似然为 $P(X\ge 1\mid\mu) = e^{-1/\mu}$。若给 $\mu>0$ 配广义均匀先验 $\pi(\mu)\propto 1$，则后验核为 $e^{-1/\mu}$。因为 $\lim_{\mu\to\infty} e^{-1/\mu} = 1 \ne 0$，积分 $\int_0^\infty e^{-1/\mu}\,d\mu = \infty$ 发散！这样的后验根本不是概率分布，不能使用。

### 2. Jeffreys 先验（参数变换不变！）

均匀先验有一个理论缺陷：**换一种参数化就不均匀了**（比如速率 $\lambda$ 均匀，平均寿命 $\mu=1/\lambda$ 就不均匀）。**Jeffreys 先验**利用 Fisher 信息 $I(\theta)$ 完美解决了这个问题：

$$
\pi_J(\theta) \propto \sqrt{I(\theta)}.
$$

**慢动作证明为什么它变换不变**：设 $\eta = g(\theta)$ 为光滑一一变换，由链式法则 $\dfrac{\partial \ln f(x;\eta)}{\partial \eta} = \dfrac{\partial \ln f(x;\theta)}{\partial \theta}\cdot\dfrac{d\theta}{d\eta}$，两边平方取期望得 $I_\eta(\eta) = I_\theta(\theta)\left(\dfrac{d\theta}{d\eta}\right)^2$。开根号并乘 $d\eta$：

$$
\sqrt{I_\eta(\eta)}\,d\eta = \sqrt{I_\theta(\theta)}\left|\frac{d\theta}{d\eta}\right|d\eta,
$$

右边正好是先验密度做变量替换时的 Jacobian 因子！因此不管先用 $\theta$ 算再换元，还是直接对 $\eta$ 套 Jeffreys 规则，得到的先验分布**完全一致**。

*常用算例*：Bernoulli 分布的 Fisher 信息为 $I(\theta) = \dfrac{1}{\theta(1-\theta)}$（见 [Topic3-做题版](Topic3-做题版.md) 题型 13），故 Jeffreys 先验为 $\pi_J(\theta) \propto \theta^{-1/2}(1-\theta)^{-1/2}$，即 **$\mathrm{Beta}\!\left(\frac{1}{2},\frac{1}{2}\right)$**。

### 3. 最大熵先验与层次模型

- **最大熵先验**：在已知部分矩约束 $E[t_j(\theta)]=c_j$ 下，最大化信息熵 $-\int \pi(\theta)\ln\pi(\theta)\,d\theta$，由拉格朗日乘数法解得指数形式 $\pi(\theta)\propto \exp\{\sum_j \lambda_j t_j(\theta)\}$。
  - 只固定均值和方差时，最大熵先验是**正态分布**；
  - 只固定若干区间的概率时，最大熵先验是**分段常数（直方图形）**密度。
- **层次模型（Hierarchical Model）**：若先验本身还含未知超参数 $\psi$，再给 $\psi$ 配一个超先验 $g(\psi)$，总先验为边缘积分 $\pi(\theta)=\int \pi(\theta\mid\psi)g(\psi)\,d\psi$。

---

# 全章总复盘：题型总览、两派对比与自测

学完全部 7 个题型后，现在可以把整章串成一张考场速查地图。

## 1. 全章 7 大题型速认表

| 题型 | 一句话识别 | 核心动作 |
|---|---|---|
| 1 求后验分布 | 核技巧认共轭后验 | 写支撑集 → 扔不含 $\theta$ 的因子 → 合并幂次或配方 |
| 2 贝叶斯点估计 | 后验均值、MAP、中位数 | 均值看公式，MAP 对数求导并查边界 |
| 3 后验均方误差 PMSE | 比较不同估计的后验损失 | $\mathrm{PMSE}(\delta)=\mathrm{Var}(\theta\mid\boldsymbol x)+(E[\theta\mid\boldsymbol x]-\delta)^2$ |
| 4 可信区间 | 给出后验 $1-\alpha$ 区间 | 直接取后验分位数，不用找枢轴量 |
| 5 贝叶斯假设检验 | 算各假设后验概率或期望损失 | 等损失直接选后验概率最大的假设 |
| 6 后验预测新数据 | 对新观测 $Z$ 求预测分布 | 对后验积分 $\int g(z\mid\theta)\pi(\theta\mid\boldsymbol x)\,d\theta$ |
| 7 先验的构造 | 无信息、最大熵、层次先验 | 广义先验必查可积性；Jeffreys $\propto\sqrt{I(\theta)}$ |

## 2. 贝叶斯学派 vs 频率学派核心对照表

| 维度 | 频率学派（Topic 1–6） | 贝叶斯学派（Topic 7） |
|---|---|---|
| 参数 $\theta$ 的身份 | 固定未知常数 | 随机变量（有先验和后验分布） |
| 推断依据 | 抽样分布（反复抽样的长期表现） | 后验分布 $\pi(\theta\mid\boldsymbol x)$（固定当前数据） |
| 区间含义 | 置信区间：方法反复使用 $95\%$ 盖住真值 | 可信区间：给定数据后 $\theta$ 落入该区间的概率为 $95\%$ |
| 假设检验 | 控制第一类错误 $\le\alpha$，算拒绝域 / $p$ 值 | 比较各假设后验期望损失（等损失时比后验概率） |
| 是否满足似然原则 | $p$ 值不满足（取决于抽样停止规则） | **满足**（只依赖似然函数本身） |
| 大样本时的关系 | 两者殊途同归：样本量 $n\to\infty$ 时数据压倒先验，贝叶斯估计与可信区间渐近趋近于 MLE 与频率区间 |

## 3. 合上讲义试一试：5 道高频自测

1. 已知后验 $\theta\mid x \sim \mathrm{Beta}(A,B)$，在平方损失（最小化 PMSE）下要估计 $\theta^2$，最优估计是 $[A/(A+B)]^2$ 吗？
2. 已知后验 $\theta\mid\boldsymbol x \sim N(m,v)$，新观测 $Z\mid\theta \sim N(\theta,\sigma^2)$。同为 $95\%$ 水平，$\theta$ 的可信区间与 $Z$ 的预测区间哪一个更宽？为什么？
3. 在正态–Gamma 共轭后验的联合核 $\tau^{\alpha+n/2-1/2}\exp\{\cdots\}$ 里，为什么 $\tau\mid\boldsymbol x$ 的形状参数是 $\alpha + n/2$ 而不是 $\alpha + n/2 + 1/2$？
4. 为什么均匀先验不具有参数变换不变性，而 Jeffreys 先验 $\pi(\theta)\propto\sqrt{I(\theta)}$ 具有变换不变性？
5. 用连续先验能直接检验精确点假设 $H_0:\theta=\theta_0$ 吗？

??? tip "推导提示与核对"
    1. **不是**！平方损失下估计 $g(\theta)$ 的最优解是后验期望 $E(\theta^2\mid x) = \frac{A(A+1)}{(A+B)(A+B+1)}$。直接用 $[A/(A+B)]^2$ 漏掉了后验方差 $\mathrm{Var}(\theta\mid x)$。
    2. **$Z$ 的预测区间更宽**。$\theta$ 的可信区间半宽为 $z_{0.025}\sqrt{v}$；新观测 $Z$ 的预测分布为 $N(m, v+\sigma^2)$，半宽为 $z_{0.025}\sqrt{v+\sigma^2}$，因为它叠加了参数不确定性 $v$ 和新数据自身噪声 $\sigma^2$ 两层波动。
    3. 因为联合密度拆成 $\pi(\tau\mid\boldsymbol x)\cdot\pi(\mu\mid\tau,\boldsymbol x)$ 时，条件正态密度 $N(\nu', 1/(k'\tau))$ 的归一化因子自带一个 $\tau^{1/2}$，必须先从联合核里拨出 $\tau^{1/2}$ 给它，剩下的 $\tau^{\alpha+n/2-1}$ 才是边缘 Gamma 核，故形状参数 $\alpha' = \alpha + n/2$。
    4. 换元 $\eta=g(\theta)$ 时概率密度需乘 Jacobian $|d\theta/d\eta|$，常数密度乘完一般不再是常数；而 Fisher 信息变换满足 $I_\eta(\eta)=I_\theta(\theta)(d\theta/d\eta)^2$，开根号恰好自动吐出 $|d\theta/d\eta|$，完美匹配密度变换法则。
    5. 不能直接用纯连续先验，因为单个点在连续密度下的概率恒为 $0$，更新后后验概率仍为 $0$；必须给 $\theta_0$ 赋予一个正的点先验质量。

## 4. 概念题速记

- **核技巧**：后验 $\propto$ 似然 $\times$ 先验；扔掉不含 $\theta$ 的因子，但**绝不扔掉含 $\theta$ 的支撑集范围**。
- **似然原则**：若两个实验产生正比相同的似然函数，统计结论应完全一致。贝叶斯推断与 MLE 满足；频率学派的 $p$ 值不满足（如二项停时 vs 负二项停时给出相同似然却算出不同 $p$ 值）。
- **均匀先验与 MAP**：均匀先验下 MAP $=$ MLE；但广义先验必须检查后验积分是否收敛。
- **常见共轭先验家族**：Beta–二项、Gamma–Poisson、正态–正态（方差已知）、正态–Gamma（均值方差都未知）；所有指数族都有共轭先验。
- **主观先验的稳健性**：实际应用需做**敏感性分析**（换几个合理先验看后验结论是否稳定）。
- **计算工具**：共轭先验有解析闭式解；一般非共轭复杂模型靠数值积分或 MCMC 模拟抽样。

---

## 5. 推导后的全章公式检查卡

| 用途 | 核心公式 |
|---|---|
| 贝叶斯公式 | $\pi(\theta\mid\boldsymbol x) \propto f(\boldsymbol x\mid\theta)\,\pi(\theta)$ |
| Beta–二项共轭 | $\mathrm{Beta}(a,b) \longrightarrow \mathrm{Beta}(a+x,\ b+n-x)$ |
| Gamma–Poisson 共轭 | $\Gamma(\alpha,\beta) \longrightarrow \Gamma(\alpha+\sum x_i,\ \beta+n)$ |
| 正态–正态共轭（$\sigma^2$ 已知） | $\dfrac{1}{\eta_n^2}=\dfrac{n}{\sigma^2}+\dfrac{1}{\tau^2}$，$\ \mu_n=\dfrac{\frac{n}{\sigma^2}\bar x+\frac{1}{\tau^2}\mu}{\frac{n}{\sigma^2}+\frac{1}{\tau^2}}$ |
| Beta 分布数字特征 | 均值 $\dfrac{a}{a+b}$，方差 $\dfrac{ab}{(a+b)^2(a+b+1)}$，众数 $\dfrac{a-1}{a+b-2}$（$a,b>1$） |
| Beta 函数 | $B(p,q)=\displaystyle\int_0^1 \theta^{p-1}(1-\theta)^{q-1}d\theta = \dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$ |
| 后验均方误差 PMSE | $\mathrm{PMSE}(\delta)=\mathrm{Var}(\theta\mid\boldsymbol x) + \big(E(\theta\mid\boldsymbol x)-\delta\big)^2$ |
| 正态后验可信区间 | $\mu_n \pm z_{\alpha/2}\eta_n$ |
| 后验预测分布 | $p(z\mid\boldsymbol x)=\displaystyle\int g(z\mid\theta)\,\pi(\theta\mid\boldsymbol x)\,d\theta$（正态：$N(m,\sigma^2+v)$） |
| Jeffreys 无信息先验 | $\pi_J(\theta) \propto \sqrt{I(\theta)}$（Bernoulli $\to \mathrm{Beta}(\frac{1}{2},\frac{1}{2})$） |
