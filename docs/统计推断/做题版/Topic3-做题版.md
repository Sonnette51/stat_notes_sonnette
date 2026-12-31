---
title: Topic 3 做题版：点估计
tags:
  - 数理统计
  - 做题版
  - 点估计
  - UMVUE
  - Cramér-Rao
aliases:
  - Topic3做题版
  - 点估计做题版
---

# Topic 3 做题版：点估计

## 先从这里开始：点估计到底在解决什么问题？

手里拿到一批样本 $X_1,\dots,X_n$ 后，统计推断的第一件实事就是给未知参数 $\theta$（或参数函数 $g(\theta)$）给出一个“最靠谱的猜测值”——这就是**点估计**。

整章看似有 15 种题型，其实只围绕三个朴素问题展开：
1. **怎么评价一个估计量好不好？** 瞄准靶心不偏（无偏）、落点波动小（方差与均方误差 MSE）、样本越多越贴近真值（相合）；
2. **怎么动手造一个估计量？** 用样本矩替换总体矩（矩估计），或者找让当前数据出现概率最大的参数值（极大似然估计 MLE）；
3. **有没有“所有无偏估计里方差最小”的天花板？** 借助 [Topic2-做题版](Topic2-做题版.md) 的充分完备统计量锁定 **UMVUE**，并用 **Cramér–Rao 下界**检验一个估计量的方差是否已经压到理论极限。

!!! abstract "本章学习路线（按顺序往下读即可，无需提前背总表）"
    本章是前半学期的核心大章（线性回归点估计单列在 [线性回归-做题版](线性回归-做题版.md)），按“评价 → 构造 → 最优性 → 理论下界”分六部分推进：
    1. **第一部分（评价估计量）**：验证与修正无偏（题型 1）、比较方差/MSE（题型 2）、判断相合性（题型 3）。
    2. **第二部分（矩估计）**：建立总体矩与样本矩方程求解（题型 4）。
    3. **第三部分（极大似然估计 MLE）**：依次吃透求导法（题型 5）、支撑集依赖参数（题型 6）、带绝对值的中位数情形（题型 7）、函数不变性（题型 8）与指数族捷径（题型 9）。
    4. **第四部分（UMVUE）**：重点掌握“充分完备统计量 + 凑无偏”（题型 10）、Rao–Blackwell 条件期望法（题型 11）与零无偏估计证明法（题型 12）。
    5. **第五、六部分（Cramér–Rao 下界与数据计算）**：计算 Fisher 信息与 C-R 下界（题型 13）、判别有效与渐近有效（题型 14），以及代入数据求估计值（题型 15）。

    等六部分学完后，**章末**汇总了“考场 4 步选型决策树”与“全章 15 大题型速认表”，方便学完回头串联。原版 [Topic3-点估计](../Topic3-点估计.md) 可作完整理论拓展。

!!! note "全章记号约定"
    - $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$（样本方差），$S_n^2=\frac1n\sum(X_i-\bar X)^2$（二阶样本中心矩，矩估计和 MLE 里出现的是它）。
    - “估计量”是随机变量（大写），“估计值”是代入数据后的数（小写）。

---

## 先分清：题目是在“求一个估计”，还是在“证明它好”

矩估计、MLE 是**构造规则**；无偏、MSE、相合是**评价性质**；UMVUE 是在“所有无偏估计”中进一步优化。一个 MLE 可能有偏，一个有偏估计也可能 MSE 更小。先把目标 $g(\theta)$ 写在纸上，再选路径：

| 题目动词 | 第一行该写什么 | 最后必须交代什么 |
|---|---|---|
| 矩估计 | $EX$ 或其他总体矩 | 用样本矩替换并解方程 |
| MLE | 联合密度和允许的参数范围 | 最大点，不只是导数为 0 的点 |
| 无偏 / MSE | $E\hat g$、$E\hat g^2$ | 和目标 $g(\theta)$ 比较 |
| UMVUE | 找充分完备统计量 $T$ | 估计是 $T$ 的函数，且对目标无偏 |
| 相合 | 要证 $P(\lvert\hat g_n-g(\theta)\rvert>\varepsilon)\to0$ | 给出 LLN 或概率上界 |

本章所有期望都在参数固定、重复抽样的意义下计算。例如目标是 $\mu^2$，$E\bar X=\mu$ 并不能回答问题，必须重新算 $E\bar X^2$。

# 第一部分：评价估计量

## 题型 1：验证无偏、修正成无偏

**定义**：$E_\theta\hat\theta=\theta$ 对所有 $\theta$ 成立，称 $\hat\theta$ 无偏。偏差 $\mathrm{bias}=E\hat\theta-\theta$。

**步骤**

1. 算 $E\hat\theta$。
2. 如果算出来是 $a\theta+b$（$a,b$ 已知），那么 $(\hat\theta-b)/a$ 就是无偏的。

**算期望的小技巧**

- 均匀分布 $U(\theta,k\theta)$：写成 $X_i=\theta(1+(k-1)U_i)$，$U_i\sim U(0,1)$。最大值 $X_{(n)}=\theta(1+(k-1)U_{(n)})$，而 $EU_{(n)}=\frac n{n+1}$。
- 指数分布的最小值：$X_i$ 密度 $\theta e^{-\theta x}$，则 $P(X_{(1)}>y)=e^{-n\theta y}$，即 $X_{(1)}$ 是速率为 $n\theta$ 的指数分布，$EX_{(1)}=\frac1{n\theta}$。

### 例 1：HW4-1

> $f(x;\theta)=e^{-(x-\theta)}$，$x>\theta$。求 $\theta$ 的矩估计并证明无偏。

$X-\theta$ 是均值为 1 的指数分布，所以 $EX=\theta+1$。令 $\bar X=\theta+1$，得 $\hat\theta=\bar X-1$。$E\hat\theta=E\bar X-1=\theta+1-1=\theta$，无偏。

### 例 2：HW4-2(1)

> $f(x;\theta)=\theta e^{-\theta x}$。证明 $\bar X$ 和 $nX_{(1)}$ 都是 $1/\theta$ 的无偏估计。

$E\bar X=EX_1=1/\theta$。$X_{(1)}$ 是速率 $n\theta$ 的指数分布，$E(nX_{(1)})=n\cdot\frac1{n\theta}=\frac1\theta$。

修正成无偏的例子见题型 6（HW4-6、HW5-3）。

---

## 题型 2：比较两个估计量

**两个标准**

- 两个都无偏：方差小的好（课件叫"更有效"）。
- 不都无偏：比**均方误差** $\mathrm{MSE}(\hat\theta)=E(\hat\theta-\theta)^2=\mathrm{Var}(\hat\theta)+\mathrm{bias}^2$。

### MSE 分解逐行推导：为什么可以接受一点偏差

令 $m=E\hat g$，则 $\hat g-g(\theta)=(\hat g-m)+(m-g(\theta))$。平方后取期望：

$$
\begin{aligned}
E(\hat g-g(\theta))^2
&=E(\hat g-m)^2+2(m-g(\theta))E(\hat g-m)+(m-g(\theta))^2\\
&=\mathrm{Var}(\hat g)+(E\hat g-g(\theta))^2.
\end{aligned}
$$

交叉项为 0，因为 $E(\hat g-m)=0$。所以一个有偏估计，只要方差下降超过偏差平方的增加，整体误差仍可下降。这也是下面比较 $S^2$ 与 $S_n^2$ 的起点。

### 例 1：HW4-2(2)

> 接上题，$\bar X$ 和 $nX_{(1)}$ 选哪个？

两个都无偏，比方差。

$$
\mathrm{Var}(\bar X)=\frac{\mathrm{Var}X_1}{n}=\frac{1}{n\theta^2},\qquad \mathrm{Var}(nX_{(1)})=n^2\cdot\frac{1}{(n\theta)^2}=\frac1{\theta^2}.
$$

（速率为 $\lambda$ 的指数分布方差是 $1/\lambda^2$。）$n\ge2$ 时 $\bar X$ 方差更小，选 $\bar X$。$nX_{(1)}$ 只用了最小的那一个数，浪费了信息。

### 例 2：课件例题，$S^2$ 与 $S_n^2$

正态总体下 $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$，卡方方差是 2 倍自由度，所以 $\mathrm{Var}(S^2)=\frac{2\sigma^4}{n-1}$。$S_n^2=\frac{n-1}nS^2$：

$$
\mathrm{MSE}(S^2)=\frac{2\sigma^4}{n-1},\qquad\mathrm{MSE}(S_n^2)=\underbrace{\frac{2(n-1)\sigma^4}{n^2}}_{\text{方差}}+\underbrace{\Big(-\frac{\sigma^2}{n}\Big)^2}_{\text{偏差}^2}=\frac{(2n-1)\sigma^4}{n^2}.
$$

$S_n^2$ 有偏，但 MSE 更小。所以"无偏"和"MSE 小"是两回事。

### 例 3：2023 卷 3(i)(ii)，加权平均的最优权重

> $X_1,\dots,X_m\sim N(\theta,\sigma_1^2)$，$Y_1,\dots,Y_n\sim N(\theta,\sigma_2^2)$，独立，$\sigma_1^2,\sigma_2^2$ 已知。$U_c=c\bar X+(1-c)\bar Y$。证明无偏；求方差最小的 $c$。

无偏：$EU_c=c\theta+(1-c)\theta=\theta$。

方差（独立，系数平方）：

$$
\mathrm{Var}(U_c)=c^2\frac{\sigma_1^2}m+(1-c)^2\frac{\sigma_2^2}n.
$$

对 $c$ 求导令其为 0：$2c\frac{\sigma_1^2}{m}-2(1-c)\frac{\sigma_2^2}n=0$，解得

$$
c_0=\frac{\sigma_2^2/n}{\sigma_1^2/m+\sigma_2^2/n}=\frac{m\sigma_2^2}{n\sigma_1^2+m\sigma_2^2}.
$$

二阶导 $2(\sigma_1^2/m+\sigma_2^2/n)>0$，是最小值。直观理解：**按方差的倒数加权**，哪组更准就多信哪组。(iii) 证明它是 UMVUE 见题型 10 例 7。

---

## 题型 3：判断相合

**定义**：$\hat\theta_n\xrightarrow{P}\theta$（弱相合），即对任意 $\varepsilon>0$，$P(|\hat\theta_n-\theta|\ge\varepsilon)\to0$。

**三种证法，按顺序试**

1. **大数定律 + 连续函数**：估计量是样本均值（或样本矩）的连续函数时用。$\bar X\xrightarrow{P}\mu$，$g$ 连续，则 $g(\bar X)\xrightarrow{P}g(\mu)$。
2. **偏差 → 0 且方差 → 0**：由 Chebyshev 不等式

$$
P(|\hat\theta_n-\theta|\ge\varepsilon)\le\frac{E(\hat\theta_n-\theta)^2}{\varepsilon^2}=\frac{\mathrm{Var}(\hat\theta_n)+\mathrm{bias}^2}{\varepsilon^2}\to0.
$$

3. **直接算概率**：估计量是最大值、最小值时，概率能直接写出来。

### 例 1：期中卷 1(iv)

> $N(\mu,1)$，$\mu^2$ 的 UMVUE $\bar X^2-\frac1n$ 是否弱相合？

是。由大数定律 $\bar X\xrightarrow{P}\mu$；$x\mapsto x^2$ 连续，所以 $\bar X^2\xrightarrow{P}\mu^2$；又 $\frac1n\to0$。所以 $\bar X^2-\frac1n\xrightarrow{P}\mu^2$。

### 例 2：HW4-6(3)，$U(\theta,2\theta)$ 的 MLE $\hat\theta=X_{(n)}/2$ 是否弱相合

**用证法 3**：$\hat\theta\le\theta$ 总成立（因为 $X_{(n)}\le2\theta$），所以对 $0<\varepsilon<\theta/2$：

$$
P(|\hat\theta-\theta|\ge\varepsilon)=P(X_{(n)}\le2\theta-2\varepsilon)=\Big(\frac{2\theta-2\varepsilon-\theta}{\theta}\Big)^n=\Big(1-\frac{2\varepsilon}\theta\Big)^n\to0.
$$

（每个 $X_i\le2\theta-2\varepsilon$ 的概率是 $\frac{(2\theta-2\varepsilon)-\theta}{2\theta-\theta}$。）所以弱相合。

**用证法 2 也行**：$E\hat\theta=\frac{2n+1}{2(n+1)}\theta\to\theta$，$\mathrm{Var}(\hat\theta)=\frac{\theta^2}4\mathrm{Var}(U_{(n)})=\frac{n\theta^2}{4(n+1)^2(n+2)}\to0$。

---

# 第二部分：矩估计

## 题型 4：矩估计

**题目长这样**："Derive the moment estimator of $\theta$."

**步骤**

1. 算总体矩，用参数表示：$EX$；两个参数时再算 $\mathrm{Var}X$（或 $EX^2$）。
2. 换成样本矩：$EX\to\bar X$，$\mathrm{Var}X\to S_n^2$（分母 $n$），$EX^2\to\frac1n\sum X_i^2$。
3. 解方程得到参数。
4. 要估计参数的函数 $g(\theta)$：把参数的矩估计代进 $g$。

### 为什么用样本矩替换总体矩，方差又为什么除以 $n$

第 $k$ 阶原点矩是 $EX^k$，它就是随机变量 $X^k$ 的均值。若 $E\lvert X\rvert^k<\infty$，大数定律保证 $n^{-1}\sum X_i^k\to EX^k$。所以用样本矩替换总体矩，有“样本多时两者接近”的依据。

特别地，方差 $EX^2-(EX)^2$ 的直接替换是

$$
\frac1n\sum X_i^2-\bar X^2=\frac1n\sum(X_i-\bar X)^2=S_n^2.
$$

这里选分母 $n$ 是为了忠实代入矩方程；分母 $n-1$ 则是为无偏性作的修正。两种目标不同，不要混在同一组矩方程中。

### 例 1：HW4-3，Gamma 分布

> $f(x;\alpha,\beta)=\frac{1}{\Gamma(\alpha)\beta^\alpha}x^{\alpha-1}e^{-x/\beta}$。求 $\alpha,\beta$ 的矩估计。

注意这里 $\beta$ 是**尺度**参数（$e^{-x/\beta}$），$EX=\alpha\beta$，$\mathrm{Var}X=\alpha\beta^2$。

$$
\begin{cases}\alpha\beta=\bar X\\ \alpha\beta^2=S_n^2\end{cases}\quad\Longrightarrow\quad\hat\beta=\frac{S_n^2}{\bar X},\qquad\hat\alpha=\frac{\bar X^2}{S_n^2}.
$$

（第二式除以第一式得 $\beta$，再代回。）

### 例 2：HW4-5、HW5-2，两参数指数分布

> $f(x;\mu,\sigma)=\frac1\sigma e^{-(x-\mu)/\sigma}$，$x\ge\mu$。

$X-\mu$ 是均值为 $\sigma$ 的指数分布，所以 $EX=\mu+\sigma$，$\mathrm{Var}X=\sigma^2$。

- $\mu$ 已知：$\hat\sigma=\bar X-\mu$。
- $\sigma$ 已知：$\hat\mu=\bar X-\sigma$。
- 都未知：$\sigma^2=S_n^2$，$\mu+\sigma=\bar X$，得 $\hat\sigma=S_n$，$\hat\mu=\bar X-S_n$。
- $P(X_1>t)$ 的矩估计：$t\le\hat\mu=\bar X-S_n$ 时为 1；$t>\hat\mu$ 时为 $\exp\{-(t-\bar X+S_n)/S_n\}$。应按估计后的支撑范围分段，不能输出超过 1 的概率。

### 例 3：HW5-8、HW6-4，正态方差

- $N(\mu_0,\sigma^2)$，$\mu_0$ 已知：$E(X-\mu_0)^2=\sigma^2$，矩估计 $\hat\sigma^2=\frac1n\sum(X_i-\mu_0)^2$。
- $N(\mu,\sigma^2)$，都未知：$\hat\sigma^2=S_n^2$。

### 例 4：期中卷 1(i)

> $N(\mu,1)$，求 $\mu^2$ 的矩估计。

$EX=\mu$，$\hat\mu=\bar X$，代入得 $\mu^2$ 的矩估计 $\bar X^2$。

（也可以从 $EX^2=\mu^2+1$ 出发得到 $\frac1n\sum X_i^2-1$。矩估计不唯一，两种都对。）

!!! warning "易错点"
    - 方差方程里用 $S_n^2$（分母 $n$），不是 $S^2$。
    - Gamma 分布注意是尺度参数（$e^{-x/\beta}$）还是速率参数（$e^{-\alpha x}$），均值分别是 $\alpha\beta$ 和 $p/\alpha$。

---

# 第三部分：极大似然估计（MLE）

## 题型 5：MLE——求导

**似然函数**：$L(\theta)=\prod_{i=1}^nf(x_i;\theta)$，就是题型 1 的联合密度，只是把它看成 $\theta$ 的函数。MLE 是让 $L$ 最大的 $\theta$。

**步骤**

1. 写 $L(\theta)$，取对数 $l(\theta)=\log L(\theta)$（乘积变求和，求导容易）。
2. 令 $l'(\theta)=0$ 解出 $\hat\theta$。多个参数就对每个求偏导。
3. 说明是最大值：$l''(\hat\theta)<0$；或者说"$l'$ 在 $\hat\theta$ 左边正、右边负"。

### 写似然后，先判断是否真的能靠求导找到最大点

数据固定时，似然比较的是不同参数对**同一组数据**的解释能力。$\log$ 严格递增，所以最大化 $L$ 等价于最大化 $\log L$，但似然本身不是参数的概率密度，不必对参数积分为 1。

求导只寻找**可行域内部的驻点**。完整的做法是：写出参数范围 → 求内部驻点 → 检查凹性、边界和是否存在最大值。有示性函数也不是绝对不能求导；应先处理它约束的可行域，再对可行域内部的光滑部分求导。两参数指数分布就是先取位置参数的边界，再对尺度参数求导。

### 例 1：HW4-7，Weibull（$\beta$ 已知）

> $f(x)=\alpha\beta x^{\beta-1}e^{-\alpha x^\beta}$，求 $\alpha$ 的 MLE。

$$
l(\alpha)=n\log\alpha+n\log\beta+(\beta-1)\sum\log x_i-\alpha\sum x_i^\beta.
$$

$$
l'(\alpha)=\frac n\alpha-\sum x_i^\beta=0\quad\Longrightarrow\quad\hat\alpha=\frac{n}{\sum X_i^\beta}.
$$

$l''(\alpha)=-n/\alpha^2<0$，是最大值。

### 例 2：正态分布，两个参数都未知（HW5-1、HW6-4 的基础）

$$
l(\mu,\sigma^2)=-\frac n2\log(2\pi)-\frac n2\log\sigma^2-\frac{1}{2\sigma^2}\sum(x_i-\mu)^2.
$$

把 $\sigma^2$ 整体当成一个变量求导：

$$
\frac{\partial l}{\partial\mu}=\frac{1}{\sigma^2}\sum(x_i-\mu)=0\ \Rightarrow\ \hat\mu=\bar x;\qquad\frac{\partial l}{\partial\sigma^2}=-\frac{n}{2\sigma^2}+\frac{\sum(x_i-\mu)^2}{2\sigma^4}=0\ \Rightarrow\ \hat\sigma^2=\frac1n\sum(x_i-\bar x)^2=S_n^2.
$$

- $\mu_0$ 已知时（HW5-8）：只对 $\sigma^2$ 求导，$\hat\sigma^2=\frac1n\sum(X_i-\mu_0)^2$。
- HW5-1（两组独立正态，各自参数）：似然是两组的乘积，各管各的：$\hat\mu_1=\bar X$，$\hat\sigma_1^2=\frac1m\sum(X_i-\bar X)^2$，$\hat\mu_2=\bar Y$，$\hat\sigma_2^2=\frac1n\sum(Y_j-\bar Y)^2$。
- 期中卷 5(i)（两组共享方差 $\sigma^2$）：$\hat\mu_1=\bar X$，$\hat\mu_2=\bar Y$，

$$
\hat\sigma^2=\frac{\sum(X_i-\bar X)^2+\sum(Y_j-\bar Y)^2}{m+n}.
$$

**正态 MLE 为什么确实是全局最大值。** 平方和分解给出 $Q(\mu)=\sum(x_i-\bar x)^2+n(\bar x-\mu)^2$，所以无论 $\sigma^2$ 取何正值，选择 $\mu=\bar x$ 都使似然最大。再令 $Q=\sum(x_i-\bar x)^2>0$、$v=\sigma^2$，对数似然关于 $v$ 的导数为 $(Q-nv)/(2v^2)$，在 $v<Q/n$ 时正、$v>Q/n$ 时负，因此 $v=Q/n$ 是全局最大点。若 $Q=0$，方差趋于 0 时似然无界，不能声称存在正方差的 MLE。

### 例 3：HW4-5(1)，两参数指数（$\mu$ 已知）

$l(\sigma)=-n\log\sigma-\frac1\sigma\sum(x_i-\mu)$，$l'(\sigma)=-\frac n\sigma+\frac{\sum(x_i-\mu)}{\sigma^2}=0$，$\hat\sigma=\bar X-\mu$。

!!! warning "易错点"
    - 对 $\sigma^2$ 求导时，把 $\sigma^2$ 当成一个整体变量，不要对 $\sigma$ 求导后再换。
    - 似然函数的示性函数如果含未知参数，先用题型 6 求可行域，再决定在内部求导还是在边界取最大值。

---

## 题型 6：MLE——支撑集依赖参数

**识别**：密度的取值范围里有参数（$x>\theta$、$0<x<\theta$、$\theta<x<2\theta$）。这时 $L(\theta)$ 不是光滑的，在边界处会跳到 0，求导没用。

**步骤**

1. 写 $L(\theta)$，**带上示性函数**，用 [Topic2-做题版](Topic2-做题版.md) 题型 6 的化简把示性函数换成 $x_{(1)},x_{(n)}$。
2. 把示性函数翻译成"$\theta$ 的允许范围"。
3. 在这个范围里看 $L$ 关于 $\theta$ 是增还是减。
4. 增就取右端点，减就取左端点。

### 边界能不能取到，必须和密度的写法一致

以下边界型例题用包含端点的密度版本，例如 $I(0\le x\le\theta)$。连续分布端点取不取不改变概率分布，但会影响样本固定后的似然是否在边界取到最大值。如果题面坚持写 $I(0<x<\theta)$，则似然在 $\theta>x_{(n)}$ 上递减，只有 $\theta\downarrow x_{(n)}$ 时的上确界，严格意义的最大值未取到。答题时说明采用闭端点版本或给出边界极限，不能把“上确界”与“已取到的最大值”混为一谈。

### 例 1：HW4-6，$U(\theta,2\theta)$

> 求 $\theta$ 的 MLE；是否无偏，不是的话修正成无偏；是否弱相合。

**第 1–2 步**：

$$
L(\theta)=\prod_{i=1}^n\frac1\theta I(\theta\le x_i\le2\theta)=\theta^{-n}\,I(\theta\le x_{(1)})\,I(x_{(n)}\le2\theta)=\theta^{-n}\,I\Big(\frac{x_{(n)}}2\le\theta\le x_{(1)}\Big).
$$

所以 $\theta$ 只能在 $[x_{(n)}/2,\ x_{(1)}]$ 里。

**第 3–4 步**：$\theta^{-n}$ 关于 $\theta$ 递减，所以取左端点：$\hat\theta=X_{(n)}/2$。

**无偏性**：$X_{(n)}=\theta(1+U_{(n)})$，$EU_{(n)}=\frac n{n+1}$，

$$
E\hat\theta=\frac\theta2\Big(1+\frac n{n+1}\Big)=\frac{2n+1}{2(n+1)}\theta\ne\theta.
$$

有偏。修正：乘 $\frac{2(n+1)}{2n+1}$，得 $\dfrac{n+1}{2n+1}X_{(n)}$ 无偏。

**相合**：见题型 3 例 2，是弱相合的。

**HW5-3（$U(\theta,4\theta)$）一样做**：$L=(3\theta)^{-n}I(x_{(n)}/4\le\theta\le x_{(1)})$，$\hat\theta=X_{(n)}/4$；$X_{(n)}=\theta(1+3U_{(n)})$，$E\hat\theta=\frac{4n+1}{4(n+1)}\theta$；无偏修正 $\dfrac{n+1}{4n+1}X_{(n)}$；相合。

### 例 2：期中卷 3 / HW4-5(2) / HW5-2，两参数指数

$$
L(\mu,\sigma)=\sigma^{-n}\exp\Big\{-\frac{\sum x_i-n\mu}{\sigma}\Big\}\,I(\mu\le x_{(1)}).
$$

- **$\sigma$ 已知**：$\mu$ 的范围是 $\mu\le x_{(1)}$；$e^{n\mu/\sigma}$ 关于 $\mu$ 递增，取右端点 $\hat\mu=X_{(1)}$。
- **都未知**：先对任意固定的 $\sigma$，同理 $\hat\mu=x_{(1)}$。再把 $\mu=x_{(1)}$ 代回，对 $\sigma$ 求导（题型 5 例 3 的做法）：

$$
\hat\mu=X_{(1)},\qquad\hat\sigma=\bar X-X_{(1)}.
$$

（2023 卷第 2 题给的是分布函数，先求导得到同样的密度，后面一模一样。）

### 例 3：$U(0,\theta)$

$L=\theta^{-n}I(\theta\ge x_{(n)})$，递减，$\hat\theta=X_{(n)}$。$E X_{(n)}=\frac n{n+1}\theta$，无偏修正 $\frac{n+1}nX_{(n)}$（它也是 UMVUE）。

!!! warning "易错点"
    - 示性函数里的 $\theta$ 范围要**同时**满足"所有 $x_i$ 都在支撑集里"，最后变成用 $x_{(1)}$、$x_{(n)}$ 表示的区间。
    - 看清 $L$ 在范围里是增还是减再取端点。

---

## 题型 7：MLE——带绝对值（Laplace 分布）

### 例：HW5-4

> $f(x)=\frac1{2\sigma}e^{-|x-a|/\sigma}$，求 $a,\sigma$ 的 MLE。

$$
l(a,\sigma)=-n\log(2\sigma)-\frac1\sigma\sum_{i=1}^n|x_i-a|.
$$

**求 $a$**：对任意 $\sigma$，要让 $\sum|x_i-a|$ 最小。答案是**样本中位数**：

- 把 $a$ 往右挪一点点，左边每个点的距离增加、右边每个点的距离减少。所以只要 $a$ 左边的点比右边少，往右挪就能减小总距离；左右一样多时停下，这就是中位数。
- $n$ 为奇数：$\hat a=X_{((n+1)/2)}$，唯一。
- $n$ 为偶数：$[X_{(n/2)},X_{(n/2+1)}]$ 里任何一点都使总距离最小，MLE 不唯一，通常取中点。

**求 $\sigma$**：代入 $\hat a$ 后求导：$-\frac n\sigma+\frac{\sum|x_i-\hat a|}{\sigma^2}=0$，

$$
\hat\sigma=\frac1n\sum_{i=1}^n|X_i-\hat a|.
$$

---

## 题型 8：函数的 MLE（不变性）

**MLE 的不变性**：$\hat\theta$ 是 $\theta$ 的 MLE，则对任意函数 $g$，$g(\theta)$ 的 MLE 就是 $g(\hat\theta)$。

**用法**：先求参数本身的 MLE，再代入。考试写"由 MLE 的不变性"。

**不变性的理由。** 令新目标 $\eta=g(\theta)$，将关于它的似然定义为 $L^*(\eta)=\sup_{\theta:g(\theta)=\eta}L(\theta)$。原 MLE $\hat\theta$ 给出了所有 $L(\theta)$ 的最大值，所以 $\eta=g(\hat\theta)$ 所对应的集合包含这个最大点，$L^*$ 也在此最大。这个证明允许 $g$ 不是一一对应，但前提是原 MLE 存在；多解时应同时说明可能的多个目标估计值。

### 例

- HW5-2：$P(X_1>t)$ 的 MLE 在 $t\le X_{(1)}$ 时为 1，在 $t>X_{(1)}$ 时为 $\exp\Big\{-\dfrac{t-X_{(1)}}{\bar X-X_{(1)}}\Big\}$（假设样本非退化）。
- 期中卷 1(ii)：$N(\mu,1)$，$\hat\mu=\bar X$，所以 $\mu^2$ 的 MLE 是 $\bar X^2$。
- 期中卷 2(ii)(iii)：$N(\mu,\sigma^2)$，$\mu$ 已知，记 $T=\sum(X_i-\mu)^2$，$\hat\sigma^2=T/n$。所以 $\sigma$ 的 MLE 是 $\sqrt{T/n}$，$\sigma^4/\mu$ 的 MLE 是 $\dfrac{(T/n)^2}{\mu}$。
- 2023 卷 1(ii)：$\sigma+\sigma^3$ 的 MLE 是 $\sqrt{T/n}+(T/n)^{3/2}$。
- 期中卷 5(i)：$\mu_1-\mu_2$ 的 MLE 是 $\bar X-\bar Y$。

!!! warning "不变性只对 MLE 成立"
    UMVUE、无偏性**没有**不变性：$S^2$ 对 $\sigma^2$ 无偏，但 $S$ 对 $\sigma$ 有偏；$\bar X$ 对 $\mu$ 无偏，但 $\bar X^2$ 对 $\mu^2$ 有偏。求 UMVUE 必须重新算期望（题型 10）。

---

## 题型 9：指数族 MLE 的捷径（二元正态）

**结论**：总体是指数族，充分统计量为 $T_1,\dots,T_k$。似然方程等价于

$$
\sum_{i=1}^nT_j(x_i)=n\,E_\theta T_j(X),\qquad j=1,\dots,k,
$$

即"**让每个充分统计量的总体均值等于它的样本均值**"。在充分统计量表示不冗余的满秩指数族中，若解落在自然参数空间内部，它就是唯一的 MLE（课件定理：指数族 MLE 的唯一性）。

来源：对数似然 $l=n\log C(\theta)+\sum_j\theta_j\sum_iT_j(x_i)+\cdots$，对自然参数求导为 0 得 $\sum_iT_j(x_i)=-n\,\partial\log C/\partial\theta_j$，而 [Topic2-做题版](Topic2-做题版.md) 提到 $-\partial\log C/\partial\theta_j=E\,T_j$。

### 例：HW5-6(1)，二元正态的 MLE

> $(X_i,Y_i)$ i.i.d. $\sim N(\mu_1,\mu_2,\sigma_1^2,\sigma_2^2,\rho)$，求五个参数的 MLE。

二元正态密度的指数部分是 $(x-\mu_1,y-\mu_2)$ 的二次型，展开后只含 $x,y,x^2,y^2,xy$ 五种项，所以是指数族，充分统计量对应 $X,Y,X^2,Y^2,XY$。按上面的结论，令

$$
EX=\bar X,\quad EY=\bar Y,\quad EX^2=\frac1n\sum X_i^2,\quad EY^2=\frac1n\sum Y_i^2,\quad E(XY)=\frac1n\sum X_iY_i.
$$

解出（用 $\mathrm{Var}X=EX^2-(EX)^2$，$\mathrm{Cov}=E(XY)-EX\,EY$）：

$$
\hat\mu_1=\bar X,\quad\hat\mu_2=\bar Y,\quad\hat\sigma_1^2=\frac1n\sum(X_i-\bar X)^2,\quad\hat\sigma_2^2=\frac1n\sum(Y_i-\bar Y)^2,
$$

$$
\hat\rho=\frac{\sum(X_i-\bar X)(Y_i-\bar Y)}{\sqrt{\sum(X_i-\bar X)^2\sum(Y_i-\bar Y)^2}}.
$$

和 HW4-4 的矩估计完全相同。数值见题型 15。

---

# 第四部分：UMVUE

**UMVUE**（一致最小方差无偏估计）：在所有无偏估计里，对每个 $\theta$ 方差都最小的那个。

### 为什么要对充分统计量取条件期望，为什么完备性又能保证唯一

设 $U$ 是目标 $g(\theta)$ 的一个无偏估计。取 $\delta(T)=E(U\mid T)$。充分性保证这个条件期望可以选成不含未知参数的函数，所以它确实是可计算的估计量。全期望公式给出

$$
E\delta(T)=E[E(U\mid T)]=EU=g(\theta).
$$

方差为什么不会增加？把 $U-EU$ 分解成 $U-\delta(T)$ 与 $\delta(T)-EU$，交叉项的期望为 0，因为 $E[U-\delta(T)\mid T]=0$。于是

$$
\mathrm{Var}(U)=E[\mathrm{Var}(U\mid T)]+\mathrm{Var}(\delta(T))
\ge\mathrm{Var}(\delta(T)).
$$

若 $h(T)$ 是另一无偏估计，则 $E_\theta[h(T)-\delta(T)]=0$ 对所有参数成立。完备性迫使两者几乎必然相等。任意无偏估计都可经上述操作改善成这个同一个函数，所以它对每个参数值都具有最小方差，这就是 Lehmann–Scheffé 定理的推导链。这里比较方差默认估计量具有有限二阶矩。

## 题型 10：UMVUE——凑无偏（最常用）

**Lehmann–Scheffé 定理**：$T$ 是充分完备统计量，$h(T)$ 是 $g(\theta)$ 的无偏估计，则 $h(T)$ 是 $g(\theta)$ 的唯一 UMVUE。

**步骤**

1. 找充分完备统计量 $T$（[Topic2-做题版](Topic2-做题版.md) 题型 7/8）。
2. 算 $T$ 的几个简单函数的期望：$ET$、$ET^2$、$E(1/T)$、$E\sqrt T$……
3. 线性组合，凑出一个 $h(T)$ 使 $Eh(T)=g(\theta)$。
4. 写结论："$h(T)$ 是充分完备统计量的函数，且无偏，由 Lehmann–Scheffé 定理，它是 $g(\theta)$ 的 UMVUE。"

### 从卡方密度推一次通用矩，以后不必背一排修正系数

若 $V=T/\sigma^2\sim\chi^2_k$，则 $T^r=\sigma^{2r}V^r$。直接代入密度：

$$
\begin{aligned}
ET^r
&=\frac{\sigma^{2r}}{2^{k/2}\Gamma(k/2)}
\int_0^\infty v^{k/2+r-1}e^{-v/2}dv\\
&=\sigma^{2r}2^r\frac{\Gamma(k/2+r)}{\Gamma(k/2)},\qquad k/2+r>0.
\end{aligned}
$$

第二行只用代换 $u=v/2$。例如 $r=-1$ 时，$\Gamma(k/2)=(k/2-1)\Gamma(k/2-1)$，所以 $E(1/T)=1/[(k-2)\sigma^2]$，并同时看出条件 $k>2$；$r=1/2$ 就给出 $E\sqrt T$。修正系数来自积分，不需要逐个硬记。

**正态题的工具：卡方的各种矩**。设 $T/\sigma^2\sim\chi^2_k$（$\mu$ 已知时 $T=\sum(X_i-\mu)^2$，$k=n$；$\mu$ 未知时 $T=(n-1)S^2$，$k=n-1$）。由 Gamma 积分（[Topic2-做题版](Topic2-做题版.md) 题型 2）：

$$
E\,T^r=\sigma^{2r}\,\frac{2^r\,\Gamma(k/2+r)}{\Gamma(k/2)}\qquad(r>-k/2).
$$

常用的几个：

| 要算的 | 结果 |
|---|---|
| $ET$ | $k\sigma^2$ |
| $ET^2$ | $k(k+2)\sigma^4$ |
| $E(1/T)$ | $\dfrac{1}{(k-2)\sigma^2}$（$k>2$） |
| $E\sqrt T$ | $\sigma\,\dfrac{\sqrt2\,\Gamma((k+1)/2)}{\Gamma(k/2)}$ |
| $E\,T^{3/2}$ | $\sigma^3\,\dfrac{2\sqrt2\,\Gamma((k+3)/2)}{\Gamma(k/2)}$ |

另外，$\mu,\sigma^2$ 都未知时 $\bar X$ 与 $S^2$ 独立，**乘积的期望可以拆开**：$E[f(\bar X)g(S^2)]=Ef(\bar X)\cdot Eg(S^2)$。

### 例 1：期中卷 1(iii)，$N(\mu,1)$ 中 $\mu^2$ 的 UMVUE

1. 联合密度 $\propto e^{-n\mu^2/2}\exp\{\mu\sum x_i\}$，自然参数 $\mu\in\mathbb R$ 有内点，$\bar X$ 是充分完备统计量。
2. $\bar X\sim N(\mu,1/n)$，$E\bar X^2=\mathrm{Var}\bar X+(E\bar X)^2=\frac1n+\mu^2$。
3. 所以 $E(\bar X^2-\frac1n)=\mu^2$。
4. UMVUE：$\bar X^2-\dfrac1n$。

### 例 2：HW5-8 / HW6-1 / 期中卷 2(ii)，$\mu_0$ 已知时 $\sigma^2$ 和 $\sigma$ 的 UMVUE

$T=\sum(X_i-\mu_0)^2$ 充分完备（[Topic2-做题版](Topic2-做题版.md) 题型 7 例 2），$T/\sigma^2\sim\chi^2_n$。

- $\sigma^2$：$ET=n\sigma^2$，UMVUE 是 $T/n$。
- $\sigma$：$E\sqrt T=\sigma\frac{\sqrt2\,\Gamma((n+1)/2)}{\Gamma(n/2)}$，除掉系数：

$$
\hat\sigma=c_n\sqrt T,\qquad c_n=\frac{\Gamma(n/2)}{\sqrt2\,\Gamma((n+1)/2)}.
$$

（HW6-1 是 $\mu_0=1$ 的情形。）注意 $\sqrt{T/n}$ 是 MLE，不是 UMVUE。

### 例 3：期中卷 2(iii)，$\sigma^4/\mu$ 的 UMVUE（$\mu>0$ 已知）

$ET^2=n(n+2)\sigma^4$，所以 $E\Big[\dfrac{T^2}{n(n+2)\mu}\Big]=\dfrac{\sigma^4}{\mu}$。UMVUE：$\dfrac{T^2}{n(n+2)\mu}$。

### 例 4：2023 卷 1(ii)，$\sigma+\sigma^3$ 的 UMVUE

分别凑 $\sigma$ 和 $\sigma^3$ 再相加。$\sigma$ 的部分是例 2 的 $c_n\sqrt T$。$\sigma^3$ 的部分：$ET^{3/2}=\sigma^3\frac{2\sqrt2\,\Gamma((n+3)/2)}{\Gamma(n/2)}$，再用 $\Gamma(\frac{n+3}2)=\frac{n+1}2\Gamma(\frac{n+1}2)$ 化简，得 $\sigma^3$ 的 UMVUE 是 $\frac{c_n}{n+1}T^{3/2}$。所以

$$
\widehat{\sigma+\sigma^3}=c_n\sqrt T\Big(1+\frac{T}{n+1}\Big).
$$

### 例 5：HW6-3，$\mu,\sigma^2$ 都未知

$(\bar X,S^2)$ 充分完备。

**(1) $2\mu+\sigma^2$**：$E\bar X=\mu$，$ES^2=\sigma^2$，期望是线性的，UMVUE 是 $2\bar X+S^2$。

**(2) $\mu^2/\sigma^2$**：

- $E\bar X^2=\mu^2+\frac{\sigma^2}n$。
- $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$，查上表（$T=(n-1)S^2$，$k=n-1$）：$E\frac1{(n-1)S^2}=\frac{1}{(n-3)\sigma^2}$，即 $E\frac1{S^2}=\frac{n-1}{(n-3)\sigma^2}$。
- $\bar X$ 与 $S^2$ 独立，乘积期望拆开：

$$
E\Big[\frac{\bar X^2}{S^2}\Big]=\Big(\mu^2+\frac{\sigma^2}n\Big)\cdot\frac{n-1}{(n-3)\sigma^2}=\frac{n-1}{n-3}\Big(\frac{\mu^2}{\sigma^2}+\frac1n\Big).
$$

- 乘 $\frac{n-3}{n-1}$ 再减 $\frac1n$：

$$
\widehat{\mu^2/\sigma^2}=\frac{(n-3)\bar X^2}{(n-1)S^2}-\frac1n\qquad(n>3\text{ for unbiasedness}).
$$

**样本量条件再检查一次。** 上式的无偏期望存在要求 $n>3$；若按有限方差定义 UMVUE，还要 $E(S^{-4})<\infty$，即 $n>5$。因此有限方差意义的 UMVUE 结论取 $n>5$；$n=4,5$ 时上式仍无偏但二阶矩发散，不能作为有限方差估计直接比较。

!!! warning "HW6-3(2) 的常见错误"
    把"$\mu^2$ 的无偏估计 $\bar X^2-S^2/n$"乘以"$1/\sigma^2$ 的无偏估计 $\frac{n-3}{(n-1)S^2}$"。两个因子里都有 $S^2$，**不独立**，乘积的期望不等于期望的乘积，结果有偏。正确做法是只把**独立**的部分（$\bar X^2$ 和 $1/S^2$）相乘。

### 例 6：HW6-2，两组样本的均值成比例

> $X_1,\dots,X_m\sim N(\mu,\sigma^2)$，$Y_1,\dots,Y_n\sim N(4\mu,\sigma^2)$，独立。求 $\mu,\sigma^2$ 的 UMVUE。

**充分完备统计量**：联合密度的指数部分

$$
-\frac{1}{2\sigma^2}\Big[\sum(x_i-\mu)^2+\sum(y_j-4\mu)^2\Big]=\frac{\mu}{\sigma^2}\Big(\sum x_i+4\sum y_j\Big)-\frac{1}{2\sigma^2}\Big(\sum x_i^2+\sum y_j^2\Big)-\frac{(m+16n)\mu^2}{2\sigma^2}.
$$

$T=(\sum X_i+4\sum Y_j,\ \sum X_i^2+\sum Y_j^2)$，自然参数 $(\mu/\sigma^2,-1/(2\sigma^2))$ 取遍 $\mathbb R\times(-\infty,0)$，有内点，充分完备。

**$\mu$**：$E(\sum X_i+4\sum Y_j)=m\mu+16n\mu$，所以

$$
\hat\mu=\frac{\sum X_i+4\sum Y_j}{m+16n}.
$$

**$\sigma^2$**：仿照 $S^2$，用残差平方和 $Q=\sum(X_i-\hat\mu)^2+\sum(Y_j-4\hat\mu)^2$。它等于 $\sum X_i^2+\sum Y_j^2-(m+16n)\hat\mu^2$，是 $T$ 的函数。算期望：和 [Topic1-做题版](Topic1-做题版.md) 题型 3 一样"加一项减一项"，

$$
\sum(X_i-\mu)^2+\sum(Y_j-4\mu)^2=Q+(m+16n)(\hat\mu-\mu)^2,
$$

（交叉项为 0，因为 $\sum(X_i-\hat\mu)+4\sum(Y_j-4\hat\mu)=0$。）左边期望 $(m+n)\sigma^2$；$\mathrm{Var}\hat\mu=\frac{(m+16n)\sigma^2}{(m+16n)^2}$，所以右边第二项期望 $\sigma^2$。因此 $EQ=(m+n-1)\sigma^2$，

$$
\hat\sigma^2=\frac{\sum X_i^2+\sum Y_j^2-(m+16n)\hat\mu^2}{m+n-1}.
$$

分母"总样本数减去估计的均值参数个数"，和 $S^2$ 的 $n-1$ 是一个道理。

### 例 7：2023 卷 3(iii) / HW7-2(1)，已知方差、均值相同的两组样本

接题型 2 例 3。指数部分 $\theta\big(\frac{\sum x_i}{\sigma_1^2}+\frac{\sum y_j}{\sigma_2^2}\big)$，$T=\frac{m\bar X}{\sigma_1^2}+\frac{n\bar Y}{\sigma_2^2}$ 充分完备（自然参数 $\theta\in\mathbb R$）。而

$$
U_{c_0}=\frac{m\bar X/\sigma_1^2+n\bar Y/\sigma_2^2}{m/\sigma_1^2+n/\sigma_2^2}=\frac{T}{m/\sigma_1^2+n/\sigma_2^2},
$$

是 $T$ 的函数且无偏，所以是 UMVUE。

### 例 8：期中卷 5(i) / 2023 卷 4(i)，两组共享方差

$X_i\sim N(\mu_1,\sigma^2)$，$Y_j\sim N(\mu_2,\sigma^2)$。$(\sum X_i,\sum Y_j,\sum X_i^2+\sum Y_j^2)$ 充分完备。$E(\bar X-\bar Y)=\mu_1-\mu_2$；$(m-1)S_X^2+(n-1)S_Y^2$ 期望 $(m+n-2)\sigma^2$。所以

$$
\widehat{\mu_1-\mu_2}=\bar X-\bar Y,\qquad\hat\sigma^2=S_w^2=\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}.
$$

（对比 MLE 的分母是 $m+n$。）

!!! warning "易错点"
    - 一定要先说明 $T$ **充分且完备**，否则 Lehmann–Scheffé 用不了。
    - 凑出的 $h(T)$ 不能含未知参数。
    - $\mu$ 已知用 $\chi^2_n$，$\mu$ 未知用 $\chi^2_{n-1}$，自由度别弄错。

---

## 题型 11：UMVUE——条件期望（Rao–Blackwell）

**什么时候用**：$g(\theta)$ 是一个概率（如 $P(X_1=1)$），或者凑不出来的时候。

**定理**：$\hat g$ 是 $g(\theta)$ 的任意一个无偏估计，$T$ 充分完备，则 $E(\hat g\mid T)$ 是 UMVUE。

**步骤**

1. 找一个最简单的无偏估计，通常是示性函数：$\hat g=I(X_1=1)$，因为 $E\,I(X_1=1)=P(X_1=1)$。
2. 算条件期望 $E(\hat g\mid T=t)=P(X_1=1\mid T=t)=\dfrac{P(X_1=1,\ X_2+\cdots+X_n=t-1)}{P(T=t)}$。分子用 $X_1$ 与其余独立拆成两个概率相乘。
3. 化简，把 $t$ 换回 $T$。

### 例：HW5-5，几何分布

> $P(X_1=i)=\theta(1-\theta)^{i-1}$，$i=1,2,\dots$。求 $\theta^{-1}$ 和 $\theta$ 的 UMVUE。

**充分完备统计量**：联合概率 $\theta^n(1-\theta)^{\sum x_i-n}=\big(\frac{\theta}{1-\theta}\big)^n\exp\{\log(1-\theta)\sum x_i\}$，自然参数 $\log(1-\theta)\in(-\infty,0)$，$T=\sum X_i$ 充分完备。$T$ 是 $n$ 个几何分布之和（负二项分布）：

$$
P(T=t)=\binom{t-1}{n-1}\theta^n(1-\theta)^{t-n},\qquad t=n,n+1,\dots
$$

（第 $t$ 次试验恰好是第 $n$ 次成功：前 $t-1$ 次里选 $n-1$ 次成功。）

**$\theta^{-1}$**：$EX_1=1/\theta$，所以 $\bar X$ 无偏，是 $T$ 的函数，UMVUE 为 $\bar X$。

**$\theta$**：$P(X_1=1)=\theta$，取 $\hat g=I(X_1=1)$。设 $n\ge2$。$X_2+\cdots+X_n$ 是 $n-1$ 个几何分布之和：

$$
P(X_1=1\mid T=t)=\frac{\theta\cdot\binom{t-2}{n-2}\theta^{n-1}(1-\theta)^{t-n}}{\binom{t-1}{n-1}\theta^n(1-\theta)^{t-n}}=\frac{\binom{t-2}{n-2}}{\binom{t-1}{n-1}}=\frac{n-1}{t-1}.
$$

所以 $\theta$ 的 UMVUE 是 $\dfrac{n-1}{T-1}$（$n\ge2$；$n=1$ 时就是 $I(X_1=1)$）。

### 例：课件 Poisson 例题

$X_i\sim P(\lambda)$，$T=\sum X_i\sim P(n\lambda)$。给定 $T=t$ 时 $X_1\sim B(t,1/n)$（每个"事件"等可能落在 $n$ 个观测里的任意一个），所以

$$
P(X_1=x)\ \text{的 UMVUE}=\binom Tx\Big(\frac1n\Big)^x\Big(1-\frac1n\Big)^{T-x}.
$$

另外 $\lambda^2$ 的 UMVUE 是 $T(T-1)/n^2$（因为 $E[T(T-1)]=(n\lambda)^2$）。

---

## 题型 12：零无偏估计法的证明题

### 例：HW5-7

> $\hat g$ 是 $g(\theta)$ 的 UMVUE，$l$ 满足 $E_\theta l=0$，$\mathrm{Var}_\theta l<\infty$。证明 $\mathrm{Cov}_\theta(\hat g,l)=0$。

固定 $\theta$。对任意实数 $a$，$\hat g+al$ 的期望是 $g(\theta)+0$，也是无偏估计。$\hat g$ 方差最小，所以

$$
\mathrm{Var}(\hat g+al)=\mathrm{Var}\hat g+2a\,\mathrm{Cov}(\hat g,l)+a^2\mathrm{Var}\,l\ \ge\ \mathrm{Var}\hat g,
$$

即 $a^2\mathrm{Var}\,l+2a\,\mathrm{Cov}(\hat g,l)\ge0$ 对所有实数 $a$ 成立。

- 若 $\mathrm{Var}\,l=0$：$l$ 几乎处处等于常数 0，$\mathrm{Cov}=0$。
- 若 $\mathrm{Var}\,l>0$：取 $a=-\mathrm{Cov}/\mathrm{Var}\,l$，代入得 $-\mathrm{Cov}^2/\mathrm{Var}\,l\ge0$，只能 $\mathrm{Cov}=0$。

（这个结论反过来也成立：无偏估计与所有零无偏估计都不相关 ⇒ 它是 UMVUE。课件叫"零无偏估计法"。）

---

# 第五部分：Cramér–Rao 下界

## 题型 13：Fisher 信息与 C-R 下界

**题目长这样**："Derive the C-R lower bound for the variance of the unbiased estimator of $g(\theta)$."

### C-R 下界的推导：从“无偏”到一个协方差，再用不等式

令 $U=\partial_\theta\log L(\theta;\boldsymbol X)$ 为样本的得分。在可以交换积分与求导等正则条件下，对 $\int f_\theta(\boldsymbol x)d\boldsymbol x=1$ 求导，得到 $EU=0$；对 $E_\theta\hat g=g(\theta)$ 求导，得到

$$
g'(\theta)=E_\theta(\hat g U)=\mathrm{Cov}_\theta(\hat g,U).
$$

独立样本的得分相加且每项均值为 0，所以 $\mathrm{Var}(U)=nI(\theta)$。Cauchy–Schwarz 不等式给出

$$
[g'(\theta)]^2=\mathrm{Cov}(\hat g,U)^2
\le\mathrm{Var}(\hat g)\mathrm{Var}(U)
=\mathrm{Var}(\hat g)nI(\theta).
$$

移项就是下界。等号要求 $\hat g-g(\theta)$ 与 $U$ 几乎必然成比例，因此并非每一个目标都能达到下界。支撑集依赖参数时，求导积分常多出边界项，$EU=0$ 这一步可能已失败，不能硬套这条正则版公式。

**公式**

- **Fisher 信息**（单个观测）：

$$
I(\theta)=E_\theta\Big[\frac{\partial}{\partial\theta}\log f(X;\theta)\Big]^2=-E_\theta\Big[\frac{\partial^2}{\partial\theta^2}\log f(X;\theta)\Big].
$$

第二个等号在正则条件下成立，通常第二种更好算。
- **C-R 下界**：$g(\theta)$ 的任何无偏估计的方差都满足

$$
\mathrm{Var}_\theta(\hat g)\ge\frac{[g'(\theta)]^2}{nI(\theta)}.
$$

**适用条件**：本节使用固定支撑集、可交换积分求导、有限正 Fisher 信息等正则条件；常见正则指数族在自然参数内点满足。仅写成指数族，不能省略这些条件的检查。

**步骤**

1. 写**一个**观测的 $\log f(x;\theta)$。
2. 对 $\theta$ 求一次（或两次）导。
3. 取期望得 $I(\theta)$。
4. 算 $g'(\theta)$，代入下界。

**选参数的技巧**：题目问 $\sigma^4$、$\sigma^4/\mu$ 之类时，把 $\theta=\sigma^2$ 当参数最省事（$I(\sigma^2)$ 最简单），再把目标写成 $\theta$ 的函数。

**常用 Fisher 信息**

| 分布 | 参数 | $I(\theta)$ |
|---|---|---|
| $B(1,\theta)$ | $\theta$ | $\dfrac1{\theta(1-\theta)}$ |
| $P(\lambda)$ | $\lambda$ | $\dfrac1\lambda$ |
| 指数 $\theta e^{-\theta x}$ | $\theta$ | $\dfrac1{\theta^2}$ |
| $N(\mu,\sigma^2)$ | $\mu$ | $\dfrac1{\sigma^2}$ |
| $N(\mu,\sigma^2)$ | $\sigma^2$ | $\dfrac1{2\sigma^4}$ |
| $N(\mu,\sigma^2)$ | $\sigma$ | $\dfrac2{\sigma^2}$ |

### 例 1：$N(\mu,\sigma^2)$ 中 $\theta=\sigma^2$ 的 Fisher 信息（下面几题都用它）

$$
\log f=-\frac12\log(2\pi)-\frac12\log\theta-\frac{(x-\mu)^2}{2\theta},\qquad\frac{\partial^2\log f}{\partial\theta^2}=\frac{1}{2\theta^2}-\frac{(x-\mu)^2}{\theta^3}.
$$

取期望，$E(X-\mu)^2=\theta$：$-E[\cdot]=-\frac1{2\theta^2}+\frac{\theta}{\theta^3}=\frac{1}{2\theta^2}$。所以 $I(\sigma^2)=\dfrac{1}{2\sigma^4}$。

### 例 2：HW6-4(2)，$\sigma^2$ 的 C-R 下界

$g(\theta)=\theta$，$g'=1$：下界 $=\dfrac{1}{n/(2\sigma^4)}=\dfrac{2\sigma^4}n$。

$\mu$ 未知时要用二维 Fisher 信息矩阵 $\mathrm{diag}\big(\frac1{\sigma^2},\frac1{2\sigma^4}\big)$，它是对角阵，逆矩阵右下角仍是 $2\sigma^4/n$，结果一样。

UMVUE $S^2$ 的方差是 $\frac{2\sigma^4}{n-1}>\frac{2\sigma^4}n$，**达不到**下界。所以 UMVUE 不一定达到 C-R 下界。

### 例 3：期中卷 2(iv)，$\sigma^4/\mu$（$\mu$ 已知）

$g(\theta)=\theta^2/\mu$，$g'(\theta)=2\theta/\mu=2\sigma^2/\mu$：

$$
\text{下界}=\frac{4\sigma^4/\mu^2}{n/(2\sigma^4)}=\frac{8\sigma^8}{n\mu^2}.
$$

2023 卷 1(iii)（$\sigma^4$）：去掉 $\mu$，下界 $\dfrac{8\sigma^8}n$。

!!! warning "易错点"
    - $I(\theta)$ 是**一个**观测的信息，下界分母是 $nI(\theta)$。
    - 换参数时 $g'$ 要按新参数求导。用 $\theta=\sigma^2$ 时，$\sigma^4=\theta^2$ 的导数是 $2\theta$，不是 $4\sigma^3$。
    - 支撑集依赖参数时，通常不能直接使用本节的正则版 C-R 下界，需另作论证。

---

## 题型 14：效率、有效估计、渐近有效

**定义**：$\hat g$ 无偏，

$$
e(\theta)=\frac{\text{C-R 下界}}{\mathrm{Var}(\hat g)}\in(0,1].
$$

- $e\equiv1$：**有效估计**。有效估计一定是 UMVUE（方差已经等于下界，没人能更小）。
- $e<1$ 但 $n\to\infty$ 时 $e\to1$：**渐近有效**。

**两个用途**

1. **证明 UMVUE 的另一条路**：算出 $\mathrm{Var}(\hat g)$ 恰好等于下界。例：$B(1,\theta)$ 的 $\bar X$ 方差 $\frac{\theta(1-\theta)}n=\frac1{nI}$；Poisson 的 $\bar X$ 方差 $\frac\lambda n$；$\sigma^2$ 已知时正态的 $\bar X$ 方差 $\frac{\sigma^2}n$。
2. **算效率**（下面两例）。

### 例 1：HW6-1，$N(1,\sigma^2)$ 中 $\sigma$ 的 UMVUE 的效率

UMVUE $\hat\sigma=c_n\sqrt T$（题型 10 例 2）。

**方差**：$E\hat\sigma^2=c_n^2ET=c_n^2n\sigma^2$，所以 $\mathrm{Var}(\hat\sigma)=\sigma^2(nc_n^2-1)$。

**下界**：参数取 $\sigma$，$I(\sigma)=2/\sigma^2$，$g=\sigma$，$g'=1$，下界 $\frac{\sigma^2}{2n}$。

**效率**：

$$
e=\frac{\sigma^2/(2n)}{\sigma^2(nc_n^2-1)}=\frac{1}{2n(nc_n^2-1)}.
$$

数值：$n=2$ 时 0.915，$n=10$ 时 0.977，$n=50$ 时 0.995。每个 $n$ 都小于 1，所以不是有效估计；$n\to\infty$ 时 $nc_n^2-1\approx\frac1{2n}$（由 $\Gamma(x+\frac12)/\Gamma(x)\approx\sqrt x(1-\frac1{8x})$），$e\to1$，渐近有效。

### 例 2：2023 卷 1(iv)，$\sigma^4$ 的 MLE 是否渐近有效

MLE $\hat\theta^2=(T/n)^2$，$T/\sigma^2\sim\chi^2_n$。用 [Topic2-做题版](Topic2-做题版.md) 的卡方矩 $E\chi^4=n(n+2)$，$E\chi^8=n(n+2)(n+4)(n+6)$：

$$
E\Big(\frac Tn\Big)^2=\frac{n+2}{n}\sigma^4,\qquad\mathrm{Var}\Big(\frac Tn\Big)^2=\frac{8(n+2)(n+3)}{n^3}\sigma^8.
$$

- 有偏，偏差 $\frac{2\sigma^4}n\to0$，渐近无偏。
- 下界（题型 13 例 3）$\frac{8\sigma^8}n$，比值 $\dfrac{8\sigma^8/n}{8(n+2)(n+3)\sigma^8/n^3}=\dfrac{n^2}{(n+2)(n+3)}\to1$。

所以是渐近有效的。这也符合一般结论：正则条件下 MLE 渐近正态，渐近方差就是 C-R 下界 $1/(nI)$。

---

# 第六部分：数据计算题

## 题型 15：代入数据算估计值

**步骤**：先写出估计量的公式（矩估计 / MLE / UMVUE），再代数。题目问"估计偏差、方差、MSE"时，先写出理论公式（含参数），再把参数换成估计值。

### 例 1：HW4-4，香港儿童身高体重（$n=200$）

**(1) 矩估计**（身高 $X$ 单位英寸，体重 $Y$ 单位磅）：

| 参数 | 估计量 | 估计值 |
|---|---|---|
| $\mu_1$ | $\bar X$ | 68.178 |
| $\mu_2$ | $\bar Y$ | 127.345 |
| $\sigma_1^2$ | $S_{n,X}^2$ | 4.149 |
| $\sigma_2^2$ | $S_{n,Y}^2$ | 134.561 |
| $\rho$ | $\hat\rho$ | 0.533 |

**(2) 偏差和方差**（假设正态）：

- $\hat\mu=\bar X$：偏差 0，方差 $\sigma^2/n$，估计为 $\hat\sigma^2/n$：身高 0.0207，体重 0.673。
- $\hat\sigma^2=S_n^2$：$nS_n^2/\sigma^2\sim\chi^2_{n-1}$，所以偏差 $E S_n^2-\sigma^2=-\frac{\sigma^2}n$，方差 $\frac{2(n-1)\sigma^4}{n^2}$。代入估计值：身高偏差 $-0.0207$、方差 0.171；体重偏差 $-0.673$、方差 180.2。

**(3) 怎么减小 MSE**：MSE 都和 $1/n$ 同阶，增大样本量最直接。对方差的估计 $c\sum(X_i-\bar X)^2$，在所有 $c$ 中 $c=\frac1{n+1}$ 的 MSE 最小（MSE $=\sigma^4[2(n-1)c^2+((n-1)c-1)^2]$，对 $c$ 求导即得）。

### 例 2：HW5-6(2)

MLE 和 HW4-4 的矩估计相同（题型 9），数值同上表。

### 例 3：期中卷 4(ii)，世界杯进球（Poisson）

> 进球数 0–8 的频数：23, 37, 20, 11, 2, 1, 0, 0, 1（$n=95$）。估计 $\lambda$ 并估计 MSE。

$\hat\lambda=\bar X$（它同时是矩估计、MLE、UMVUE）：

$$
\sum x_i=0\cdot23+1\cdot37+2\cdot20+3\cdot11+4\cdot2+5\cdot1+8\cdot1=131,\qquad\hat\lambda=\frac{131}{95}\approx1.379.
$$

$\bar X$ 无偏，$\mathrm{MSE}=\mathrm{Var}(\bar X)=\lambda/n$，代入估计值：$\widehat{\mathrm{MSE}}=\frac{1.379}{95}\approx0.0145$。

---

# 全章总复盘：考场选型与题型总览

学完前面全部 15 个题型后，现在可以把点估计的构造、评价与最优性压成一张考场速查地图。

## 1. 考场 4 步选型决策树

拿到一道点估计题，先看题目动词，按顺序选路径：

1. **题目已经给出估计量，问“好不好”？**
   - 问无偏或修正成无偏 → **题型 1**（直接算 $E\hat g$，按比例系数修正）
   - 比较两个估计量谁更好 → **题型 2**（都无偏比方差，至少一个有偏比 $\mathrm{MSE}=\mathrm{Var}+\mathrm{Bias}^2$）
   - 判断相合（consistency） → **题型 3**（用大数定律 + 连续映射，或证 $\mathrm{MSE}\to 0$）
2. **题目要求“构造估计量”（矩估计 / MLE）？**
   - 矩估计 → **题型 4**（先算总体矩 $E(X^k)$，再用样本矩替换解方程）
   - 极大似然估计（MLE）：
     - 支撑集不含参数、可导 → **题型 5**（对数似然求导 = 0 并验极大值）
     - 支撑集含参数（如 $U(0,\theta)$、移位指数） → **题型 6**（写参数约束不等式，看似然函数单调性取边界 $X_{(1)}$ 或 $X_{(n)}$）
     - 指数含 $|x-\theta|$（如 Laplace） → **题型 7**（取样本中位数）
     - 问参数函数 $g(\theta)$ 的 MLE → **题型 8**（不变性，直接代入 $\hat\theta_{\mathrm{MLE}}$）
     - 指数族且求导繁琐（如二元正态） → **题型 9**（充分统计量期望 = 观测值）
3. **题目要求“找 UMVUE”或“证明某估计量是 UMVUE”？**
   - 能直接看出充分完备统计量 $T$ 的无偏函数（最常用！） → **题型 10**（Lehmann–Scheffé 定理：充分 + 完备 + 无偏）
   - 凑不出 $T$ 的显式无偏函数，但容易写一个简单无偏估计（如示性函数 $I(X_1\le c)$） → **题型 11**（Rao–Blackwell：算 $E[\tilde g\mid T]$）
   - 题目让你用“任意零无偏估计不相关”证明 UMVUE → **题型 12**（零无偏估计法）
4. **题目问“Fisher 信息、C-R 下界、效率”或“代具体数据算估计值”？**
   - 求 Fisher 信息与 C-R 下界 → **题型 13**（先查正则条件：支撑集不依赖参数！再算 $[g'(\theta)]^2/(nI(\theta))$）
   - 问效率、有效估计、渐近有效 → **题型 14**（下界 ÷ 估计量方差，极限为 1 即渐近有效）
   - 给具体数据求估计值 → **题型 15**（先写符号公式，再代入汇总统计量）

## 2. 全章 15 大题型速认表

| 题型 | 一句话识别 / 核心动作 | 对应作业 / 考题 |
|---|---|---|
| **题型 1** 验证/修正无偏 | 算 $E_\theta(\hat g)$，若差常数倍则乘倒数修正 | HW4-1，HW4-2(1)，HW4-6(2)，HW5-3(2) |
| **题型 2** 比较两个估计量 | 无偏比方差，有偏比 $\mathrm{MSE}=\mathrm{Var}+\mathrm{Bias}^2$ | HW4-2(2)，2023 卷 3(ii) |
| **题型 3** 判断相合 | 大数定律 + 连续映射，或证 $\mathrm{MSE}\to 0$ | HW4-6(3)，HW5-3(3)，期中 1(iv) |
| **题型 4** 矩估计 | 总体矩 = 样本矩，反解参数 | HW4-1/3/5，HW5-2/8，HW6-4，期中 1(i) |
| **题型 5** MLE：求导 | 对数似然求导 = 0，确认是全局极大点 | HW4-5(1)，HW4-7，HW5-1/8，期中 1(ii) |
| **题型 6** MLE：支撑集含参数 | 写成参数可行区间，按单调性取 $X_{(1)}$ 或 $X_{(n)}$ | HW4-5(2)，HW4-6，HW5-2/3，期中 3 |
| **题型 7** MLE：带绝对值 | $\sum |X_i-\theta|$ 最小点为样本中位数 | HW5-4 |
| **题型 8** 函数的 MLE | 不变性：$\widehat{g(\theta)}_{\mathrm{MLE}}=g(\hat\theta_{\mathrm{MLE}})$ | HW5-2，期中 1(ii)/2(ii)(iii)，2023 卷 1(ii) |
| **题型 9** 指数族 MLE 捷径 | 令充分统计量期望等于样本观测值 | HW5-6 |
| **题型 10** UMVUE：凑无偏 | 完备充分统计量 $T$ + 构造 $h(T)$ 使其无偏（Lehmann–Scheffé） | HW5-8，HW6-1/2/3，期中 1(iii)/2/5(i)，2023 卷 1/3/4 |
| **题型 11** UMVUE：条件期望 | 简单无偏估计对 $T$ 取条件期望 $E[\tilde g\mid T]$（Rao–Blackwell） | HW5-5 |
| **题型 12** 零无偏估计法 | 证对任意零无偏 $l$ 有 $\mathrm{Cov}(\hat g, l)=0$ | HW5-7 |
| **题型 13** Fisher 信息与 C-R 下界 | $I(\theta)=-E[\partial^2\ln f/\partial\theta^2]$，下界 $[g'(\theta)]^2/(nI(\theta))$ | HW6-4(2)，期中 2(iv)，2023 卷 1(iii) |
| **题型 14** 效率与渐近有效 | 效率 = C-R 下界 ÷ $\mathrm{Var}(\hat g)$，等于 1 有效、极限为 1 渐近有效 | HW6-1，2023 卷 1(iv) |
| **题型 15** 代入数据算估计值 | 先写闭式公式，再代入具体样本数值 | HW4-4，HW5-6(2)，期中 4(ii) |
