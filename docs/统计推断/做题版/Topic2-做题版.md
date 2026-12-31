---
title: Topic 2 做题版：抽样分布、指数族、充分与完备统计量
tags:
  - 数理统计
  - 做题版
  - 抽样分布
  - 指数族
  - 充分完备统计量
aliases:
  - Topic2做题版
  - 数理统计基础做题版
---

# Topic 2 做题版：抽样分布、指数族、充分与完备统计量

!!! abstract "本章考什么题"
    本章是 HW2、HW3 的全部内容，也是期中卷的必考点。按题型分成 10 类：

    | 题型 | 一句话 | 作业 / 考题 |
    |---|---|---|
    | 1 求统计量的分布（凑 $t$、$F$、$\chi^2$） | 分子凑 $N(0,1)$，分母凑 $\sqrt{\chi^2_k/k}$，说明独立 | HW2-2，期中卷 5(ii)，2023 卷 4(ii) |
    | 2 算期望、方差、高阶矩 | Gamma 积分 | HW2-3(1)(2)，HW2-4(1) |
    | 3 证明独立和的分布 | 特征函数相乘再认形状 | HW1-3，HW2-3(4)，HW2-4(2)，期中卷 4(i)，期末卷 6(ii) |
    | 4 证明极限分布 | 中心极限定理 + 大数定律 + Slutsky | HW2-1(2)，HW2-3(3)，HW2-5 |
    | 5 判断是不是指数族 | 先看支撑集，再看能不能拆开 | HW3-1，HW3-2，期中卷 3(i)，2023 卷 2(i)，期末卷 6(i) |
    | 6 求充分统计量 | 因子分解定理 | HW3-3/4/6，期中卷 3，2023 卷 2 |
    | 7 证明完备（指数族） | 自然参数空间有内点 | HW3-3，HW3-4，期中卷 2(i)，2023 卷 1(i) |
    | 8 证明完备（非指数族） | 期望写成积分，对参数求导 | $U(0,\theta)$，两参数指数分布 |
    | 9 证明不完备 | 找一个期望恒为 0 的非零函数 | HW3-5 |
    | 10 证明两个统计量独立 | Basu 定理 | HW3-6(2) |

!!! note "每个题型的写法"
    先说"题目长什么样"，再给解题步骤，然后是作业或真题的完整解答，最后是易错点。用到定理前先解释它的对象、条件和推导思路，解题所需的主要证明保留在本文；原版 [Topic2-数理统计基础](../Topic2-数理统计基础.md) 用于拓展。

---

# 第一部分：抽样分布

## 工具箱：做这部分题要用的事实

先把要用的东西列在这里，后面的题直接引用。

**(1) 独立正态的线性组合还是正态。** $X_1,\dots,X_n$ 独立，$X_k\sim N(a_k,\sigma_k^2)$，则

$$
\sum_{k=1}^nc_kX_k\sim N\Big(\sum c_ka_k,\ \sum c_k^2\sigma_k^2\Big).
$$

均值按系数加，方差按**系数平方**加。例如 $X-Y$ 的方差是 $\sigma_X^2+\sigma_Y^2$（$c=-1$，平方后是 $+1$）。

**(2) 正态样本三件套。** $X_1,\dots,X_n$ i.i.d. $\sim N(\mu,\sigma^2)$，则

1. $\bar X\sim N(\mu,\sigma^2/n)$；
2. $\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$；
3. $\bar X$ 与 $S^2$ 相互独立。

这三条是本章和后面置信区间、假设检验的地基。考试里写"由正态样本均值与样本方差的抽样分布定理"即可引用。

### 正态样本三件套的推导：把“均值方向”单独分出来

上面三条不能只记结论。先令 $Z_i=(X_i-\mu)/\sigma$，得到 $n$ 个独立标准正态。取第一行为 $(1,\ldots,1)/\sqrt n$ 的正交矩阵 $A$，令 $U=AZ$。正交矩阵就是每行长度为 1、行与行垂直的矩阵，可以理解为换一套垂直坐标轴。

为什么 $U_i$ 仍相互独立且标准正态？$U$ 是正态向量的线性变换，因此联合正态；协方差矩阵为 $AIA^T=I$，不同分量协方差为 0。**联合正态**才能由此推出独立。正交变换还保持平方和不变。因此

$$
U_1=\frac{\sum Z_i}{\sqrt n}=\frac{\sqrt n(\bar X-\mu)}\sigma,\qquad
\sum_{i=1}^nU_i^2=\sum_{i=1}^nZ_i^2.
$$

再用平方和分解减掉均值方向：

$$
\begin{aligned}
\frac{(n-1)S^2}{\sigma^2}
&=\frac{\sum(X_i-\mu)^2-n(\bar X-\mu)^2}{\sigma^2}\\
&=\sum_{i=1}^nU_i^2-U_1^2=\sum_{i=2}^nU_i^2\sim\chi^2_{n-1}.
\end{aligned}
$$

均值只用 $U_1$，方差只用 $U_2,\ldots,U_n$，两部分独立。这就同时推出均值的正态分布、方差的卡方分布和两者独立。一般非正态样本仍有 $ES^2=\sigma^2$，但不能照搬这里的精确分布和独立性。

**(3) 三大分布的定义。** 下面的 $Z$、$Z_i$ 都是 $N(0,1)$。

| 分布 | 定义 | 要求 |
|---|---|---|
| $\chi^2_r$（卡方） | $Z_1^2+\cdots+Z_r^2$ | $Z_i$ 独立 |
| $t_r$ | $\dfrac{Z}{\sqrt{V/r}}$，$V\sim\chi^2_r$ | $Z$ 与 $V$ 独立 |
| $F_{r_1,r_2}$ | $\dfrac{V_1/r_1}{V_2/r_2}$，$V_i\sim\chi^2_{r_i}$ | $V_1$ 与 $V_2$ 独立 |

**(4) 由此得到的现成结论**（课件推论，考试可直接用）：

- 单样本：$\dfrac{\sqrt n(\bar X-\mu)}{S}\sim t_{n-1}$。
- 标准化平方和：$X_i\sim N(a_i,\sigma_i^2)$ 独立，则 $\sum\big(\frac{X_i-a_i}{\sigma_i}\big)^2\sim\chi^2_n$。
- 两样本（方差相同）：$\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{S_w\sqrt{1/m+1/n}}\sim t_{m+n-2}$，其中 $S_w^2=\dfrac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}$（合并样本方差）。
- 两样本方差比：$\dfrac{S_X^2/\sigma_1^2}{S_Y^2/\sigma_2^2}\sim F_{m-1,n-1}$。
- 指数分布：$X_i$ i.i.d.，密度 $\lambda e^{-\lambda x}$，则 $2\lambda\sum X_i\sim\chi^2_{2n}$。

### 现成结论怎样重新推出来：单样本 $t$ 与两样本 $t/F$

记 $Z=\sqrt n(\bar X-\mu)/\sigma$，$V=(n-1)S^2/\sigma^2$。已知 $Z\sim N(0,1)$、$V\sim\chi^2_{n-1}$，且独立，直接代定义：

$$
\frac{Z}{\sqrt{V/(n-1)}}
=\frac{\sqrt n(\bar X-\mu)/\sigma}{S/\sigma}
=\frac{\sqrt n(\bar X-\mu)}S\sim t_{n-1}.
$$

两组独立正态、方差同为 $\sigma^2$ 时，先算 $D=\bar X-\bar Y$ 的均值 $\mu_1-\mu_2$、方差 $\sigma^2(1/m+1/n)$；再把两组**独立**的残差卡方相加：

$$
V=\frac{(m-1)S_X^2+(n-1)S_Y^2}{\sigma^2}\sim\chi^2_{m+n-2}.
$$

$D$ 与 $V$ 独立，所以标准化 $D$ 后除以 $\sqrt{V/(m+n-2)}$ 就得到合并方差的 $t$。若目标是方差比，则把两组卡方分别除以各自自由度再相除，得到 $F$。自由度与标准误都是这样算出来的。

---

## 题型 1：求某个统计量的分布（凑 $t$、$F$、$\chi^2$）

**题目长这样**："Determine the distribution of $T=\dots$"，$T$ 一般是"正态的东西 ÷ 根号下平方和"。

**步骤**

1. **看形状定目标**：分子是正态、分母带根号 → 目标是 $t$；两个平方和相除 → 目标是 $F$。
2. **分子**：用工具 (1) 算出分子的均值和方差，标准化成 $U\sim N(0,1)$。
3. **分母**：用工具 (2) 第 2 条（必要时加上卡方可加性），凑成 $V\sim\chi^2_k$。
4. **说明独立**：用工具 (2) 第 3 条（$\bar X$ 与 $S^2$ 独立），加上不同样本之间独立。
5. **代入定义**：算 $U/\sqrt{V/k}$，把 $\sigma$ 约掉，看它和题目的 $T$ 差几倍。结论写成"$T=$ 常数 $\times t_k$"。

### 例 1：HW2-2

> $X_1,\dots,X_n$ i.i.d. $\sim N(\mu,\sigma^2)$，$X_{n+1}\sim N(\mu,\sigma^2)$ 与前 $n$ 个独立。求 $(X_{n+1}-\bar X)/S$ 的分布。

**第 1 步**：分子 $X_{n+1}-\bar X$ 是正态，分母是 $S$，目标是 $t$。

**第 2 步：分子**。$X_{n+1}\sim N(\mu,\sigma^2)$，$\bar X\sim N(\mu,\sigma^2/n)$，两者独立（$X_{n+1}$ 不在前 $n$ 个样本里）。由工具 (1)：

$$
X_{n+1}-\bar X\sim N\Big(0,\ \sigma^2+\frac{\sigma^2}{n}\Big)=N\Big(0,\ \frac{n+1}{n}\sigma^2\Big),\qquad U=\frac{X_{n+1}-\bar X}{\sigma\sqrt{(n+1)/n}}\sim N(0,1).
$$

**第 3 步：分母**。$V=\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$。

**第 4 步：独立**。$X_{n+1}$ 和 $(\bar X,S^2)$ 独立，$\bar X$ 和 $S^2$ 也独立，所以 $X_{n+1},\bar X,S^2$ 三者相互独立，$U$ 与 $V$ 独立。

**第 5 步：代入 $t$ 的定义**。

$$
\frac{U}{\sqrt{V/(n-1)}}=\frac{X_{n+1}-\bar X}{\sigma\sqrt{(n+1)/n}}\cdot\frac{\sigma}{S}=\sqrt{\frac{n}{n+1}}\cdot\frac{X_{n+1}-\bar X}{S}\sim t_{n-1}.
$$

所以 $\dfrac{X_{n+1}-\bar X}{S}\sim\sqrt{\dfrac{n+1}{n}}\;t_{n-1}$，也可以写成 $\sqrt{\dfrac{n}{n+1}}\cdot\dfrac{X_{n+1}-\bar X}{S}\sim t_{n-1}$。

### 例 2：期中卷第 5(ii) 题

> $X_1,\dots,X_m$ i.i.d. $\sim N(\mu_1,\sigma^2)$，$Y_1,\dots,Y_n$ i.i.d. $\sim N(\mu_2,\sigma^2)$，两组独立。$\alpha,\beta$ 是常数。求
> $$
> T=\frac{\alpha(\bar X-\mu_1)-\beta(\bar Y-\mu_2)}{\sqrt{\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}}}
> $$
> 的分布。

记 $S_w^2=\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}$，题目的分母就是 $S_w$。

**分子**：$\bar X-\mu_1\sim N(0,\sigma^2/m)$，$\bar Y-\mu_2\sim N(0,\sigma^2/n)$，独立。系数是 $\alpha$ 和 $-\beta$，平方后方差相加：

$$
\alpha(\bar X-\mu_1)-\beta(\bar Y-\mu_2)\sim N\Big(0,\ \sigma^2\Big(\frac{\alpha^2}{m}+\frac{\beta^2}{n}\Big)\Big).
$$

记 $c=\frac{\alpha^2}{m}+\frac{\beta^2}{n}$，则 $U=\dfrac{\alpha(\bar X-\mu_1)-\beta(\bar Y-\mu_2)}{\sigma\sqrt c}\sim N(0,1)$。

**分母**：$\frac{(m-1)S_X^2}{\sigma^2}\sim\chi^2_{m-1}$，$\frac{(n-1)S_Y^2}{\sigma^2}\sim\chi^2_{n-1}$，两者独立。卡方可加：

$$
V=\frac{(m-1)S_X^2+(n-1)S_Y^2}{\sigma^2}=\frac{(m+n-2)S_w^2}{\sigma^2}\sim\chi^2_{m+n-2}.
$$

**独立**：$\bar X$ 与 $S_X^2$ 独立，$\bar Y$ 与 $S_Y^2$ 独立，两组样本又独立，所以 $(\bar X,\bar Y)$ 与 $(S_X^2,S_Y^2)$ 独立，$U$ 与 $V$ 独立。

**代入**：

$$
\frac{U}{\sqrt{V/(m+n-2)}}=\frac{\alpha(\bar X-\mu_1)-\beta(\bar Y-\mu_2)}{\sigma\sqrt c}\cdot\frac{\sigma}{S_w}=\frac{T}{\sqrt c}\sim t_{m+n-2}.
$$

所以 $T\sim\sqrt{\dfrac{\alpha^2}{m}+\dfrac{\beta^2}{n}}\;t_{m+n-2}$。

**2023 卷 4(ii) 的变形**：分母换成 $\sqrt{(m-1)S_X^2+(n-1)S_Y^2}$，**没有除以 $m+n-2$**。这个分母等于 $\sqrt{m+n-2}\,S_w$，所以

$$
T'=\frac{T}{\sqrt{m+n-2}},\qquad \sqrt{\frac{m+n-2}{\alpha^2/m+\beta^2/n}}\;T'\sim t_{m+n-2}.
$$

!!! warning "易错点"
    - 分子方差：系数要**平方**再加，$-\beta$ 平方后是 $+\beta^2$。
    - 独立性一定要写理由，这一步有分。
    - 分母有没有除以自由度要看清楚，差一个 $\sqrt{m+n-2}$。
    - 两个独立正态相减，方差是**相加**。

---

## 题型 2：算期望、方差、高阶矩

**题目长这样**："Show that $E(X)=n$, $\mathrm{Var}(X)=2n$"；"Calculate the kurtosis"。

**核心工具：Gamma 积分**。对 $a>0,b>0$：

$$
\int_0^\infty x^{a-1}e^{-bx}\,dx=\frac{\Gamma(a)}{b^a}.
$$

（令 $u=bx$ 换元就得到。）意思是：**看到 $x^{\text{某次方}}e^{-bx}$ 的积分，直接读出指数和系数，套公式**。

**步骤**

1. 写 $E(X^k)=\int x^k f(x)dx$。
2. 把 $x^k$ 并进密度里的 $x^{a-1}$，变成 $x^{a+k-1}$。
3. 套 Gamma 积分，再用 $\Gamma(a+1)=a\Gamma(a)$ 化简。
4. $\mathrm{Var}=E(X^2)-(EX)^2$；中心矩把 $(X-EX)^4$ 展开后逐项代入。

### 例 1：HW2-4(1)，Gamma 分布

> $X\sim\Gamma(p,\alpha)$，密度 $f(x)=\dfrac{\alpha^p}{\Gamma(p)}x^{p-1}e^{-\alpha x}$，$x>0$。证明 $E(X)=p/\alpha$，$\mathrm{Var}(X)=p/\alpha^2$。

$$
E(X^k)=\frac{\alpha^p}{\Gamma(p)}\int_0^\infty x^{p+k-1}e^{-\alpha x}dx=\frac{\alpha^p}{\Gamma(p)}\cdot\frac{\Gamma(p+k)}{\alpha^{p+k}}=\frac{\Gamma(p+k)}{\Gamma(p)\,\alpha^k}.
$$

$k=1$：$\Gamma(p+1)=p\Gamma(p)$，所以 $E(X)=p/\alpha$。
$k=2$：$\Gamma(p+2)=(p+1)p\Gamma(p)$，所以 $E(X^2)=p(p+1)/\alpha^2$，

$$
\mathrm{Var}(X)=\frac{p(p+1)}{\alpha^2}-\frac{p^2}{\alpha^2}=\frac{p}{\alpha^2}.
$$

### 例 2：HW2-3(1)(2)，卡方分布的均值、方差、峰度

> $X\sim\chi^2_n$。证明 $E(X)=n$，$\mathrm{Var}(X)=2n$；计算峰度 $\beta_2=E(X-EX)^4/[\mathrm{Var}(X)]^2-3$。

$\chi^2_n$ 的密度是 $\frac{1}{\Gamma(n/2)2^{n/2}}x^{n/2-1}e^{-x/2}$，就是 $\Gamma(n/2,\ 1/2)$（例 1 中 $p=n/2$，$\alpha=1/2$）。代入例 1 的结果：

$$
E(X^k)=\frac{\Gamma(n/2+k)}{\Gamma(n/2)}2^k=n(n+2)(n+4)\cdots(n+2k-2).
$$

最后一步是反复用 $\Gamma(a+1)=a\Gamma(a)$：每多一个 $k$，多乘一个 $2\cdot(n/2+k-1)=n+2k-2$。所以

$$
EX=n,\quad EX^2=n(n+2),\quad EX^3=n(n+2)(n+4),\quad EX^4=n(n+2)(n+4)(n+6).
$$

方差：$\mathrm{Var}(X)=n(n+2)-n^2=2n$。

四阶中心矩：展开 $(X-n)^4=X^4-4nX^3+6n^2X^2-4n^3X+n^4$，逐项取期望：

$$
E(X-n)^4=n(n+2)(n+4)(n+6)-4n\cdot n(n+2)(n+4)+6n^2\cdot n(n+2)-4n^3\cdot n+n^4=12n(n+4).
$$

峰度：

$$
\beta_2=\frac{12n(n+4)}{(2n)^2}-3=\frac{3(n+4)}{n}-3=\frac{12}{n}.
$$

$n\to\infty$ 时峰度趋于 0，和正态分布一样，这和下面题型 4 的极限结果一致。

!!! tip "另一种算均值方差的办法"
    $\chi^2_n$ 是 $n$ 个独立 $Z_i^2$ 之和，而 $E Z^2=1$，$EZ^4=3$，所以 $\mathrm{Var}(Z^2)=3-1=2$。相加：$EX=n$，$\mathrm{Var}X=2n$。

---

## 题型 3：证明独立随机变量之和的分布（特征函数法）

**题目长这样**："Using characteristic function method to show that $\sum X_i\sim\dots$"；"What is the distribution of $X+Y$?"

**特征函数**：$\varphi_X(t)=E(e^{itX})$，$i^2=-1$。两条性质：

- **唯一性**：特征函数相同 ⇔ 分布相同。
- **独立和 → 乘积**：$X,Y$ 独立时 $\varphi_{X+Y}(t)=\varphi_X(t)\varphi_Y(t)$。另外 $\varphi_{aX}(t)=\varphi_X(at)$。

### 为什么独立和会变成乘积，怎样不背整张表

用 $e^{it(X+Y)}=e^{itX}e^{itY}$ 和独立性，

$$
\varphi_{X+Y}(t)=E[e^{itX}e^{itY}]=E(e^{itX})E(e^{itY}).
$$

Bernoulli 只有两个取值，所以 $\varphi_X(t)=(1-p)e^0+pe^{it}$，$n$ 个独立相加就得到二项特征函数。Poisson 则用指数的幂级数：

$$
\varphi_X(t)=\sum_{k=0}^\infty e^{itk}e^{-\lambda}\frac{\lambda^k}{k!}
=e^{-\lambda}\sum_{k=0}^\infty\frac{(\lambda e^{it})^k}{k!}
=\exp\{\lambda(e^{it}-1)\}.
$$

指数分布也可直接积分：$\int_0^\infty\lambda e^{-(\lambda-it)x}dx=\lambda/(\lambda-it)$。先会从定义求单个分布的特征函数，再会把独立和变成乘积，题目换分布也有起点。

**常用特征函数**（考试题面常会给，但最好认得）：

| 分布 | 特征函数 |
|---|---|
| $B(n,p)$ | $(1-p+pe^{it})^n$ |
| $P(\lambda)$（Poisson） | $\exp\{\lambda(e^{it}-1)\}$ |
| $N(\mu,\sigma^2)$ | $\exp\{i\mu t-\sigma^2t^2/2\}$ |
| $\Gamma(p,\alpha)$（密度 $\propto x^{p-1}e^{-\alpha x}$） | $(1-it/\alpha)^{-p}$ |
| 指数分布（密度 $\theta e^{-\theta x}$） | $\theta/(\theta-it)$ |
| $\chi^2_r$ | $(1-2it)^{-r/2}$ |

**步骤**

1. 写出每个 $X_i$ 的特征函数。
2. 由独立性，和的特征函数 = 乘积；同底数的幂次相加。
3. 认出乘积是哪个分布的特征函数。
4. 写"由特征函数唯一性定理，$\sum X_i\sim\dots$"。

### 例 1：HW2-3(4)，卡方可加性

> $X_i\sim\chi^2_{n_i}$ 独立，$m=\sum n_i$。证明 $\sum X_i\sim\chi^2_m$。

$$
\varphi_{\sum X_i}(t)=\prod_{i=1}^k(1-2it)^{-n_i/2}=(1-2it)^{-\sum n_i/2}=(1-2it)^{-m/2},
$$

这是 $\chi^2_m$ 的特征函数，由唯一性定理，$\sum X_i\sim\chi^2_m$。

HW2-4(2)（Gamma 可加）一模一样：$\prod(1-it/\alpha)^{-p_i}=(1-it/\alpha)^{-p^*}$，所以 $\sum X_i\sim\Gamma(p^*,\alpha)$。注意要求**第二个参数 $\alpha$ 相同**。

### 例 2：HW1-3，两个二项分布相加

> $X\sim B(m,p)$，$Y\sim B(n,p)$ 独立。(1) $X+Y$ 服从什么分布？(2) $m=8,n=12,p=0.4$ 时求 $P(8.5\le X+Y\le16)$。

(1) $\varphi_{X+Y}(t)=(1-p+pe^{it})^m(1-p+pe^{it})^n=(1-p+pe^{it})^{m+n}$，所以 $X+Y\sim B(m+n,p)$。

(2) $X+Y\sim B(20,0.4)$，只取整数，所以 $8.5\le X+Y\le16$ 就是 $9\le X+Y\le16$：

$$
P=\sum_{k=9}^{16}\binom{20}{k}0.4^k0.6^{20-k}\approx0.4044.
$$

### 例 3：期中卷第 4(i) 题，Poisson 可加

> $X_i$ i.i.d. $\sim P(\lambda)$，证明 $\sum X_i\sim P(n\lambda)$。

$$
\varphi_{\sum X_i}(t)=\big[\exp\{\lambda(e^{it}-1)\}\big]^n=\exp\{n\lambda(e^{it}-1)\},
$$

这是 $P(n\lambda)$ 的特征函数，由唯一性定理得证。

### 例 4：期末卷第 6(ii) 题，指数分布变卡方

> $X_i$ i.i.d.，密度 $\theta e^{-\theta x}$（$x>0$）。证明 $Y=2\theta\sum X_i\sim\chi^2_{2n}$。题面给了指数分布特征函数 $\theta/(\theta-it)$。

先看一个 $2\theta X_i$：用 $\varphi_{aX}(t)=\varphi_X(at)$，$a=2\theta$，

$$
\varphi_{2\theta X_i}(t)=\frac{\theta}{\theta-i\cdot2\theta t}=\frac{1}{1-2it}=(1-2it)^{-2/2},
$$

这是 $\chi^2_2$ 的特征函数。$n$ 个独立相乘：$(1-2it)^{-2n/2}$，即 $\chi^2_{2n}$。

!!! warning "易错点"
    - 一定要写"由独立性"和"由特征函数唯一性定理"，这两句是得分点。
    - 离散分布算概率时注意 $8.5$ 这种非整数端点，要换成整数。
    - Gamma 可加要求第二个参数（速率）相同；二项可加要求 $p$ 相同。

---

## 题型 4：证明极限分布（CLT + 大数定律 + Slutsky）

**题目长这样**："Show that $\dots\xrightarrow{d}N(0,1)$ as $n\to\infty$."

**四个工具**

- **中心极限定理（CLT）**：$X_i$ i.i.d.，均值 $\mu$，方差 $\sigma^2\in(0,\infty)$，则 $\dfrac{\sqrt n(\bar X-\mu)}{\sigma}\xrightarrow{d}N(0,1)$。
- **弱大数定律（WLLN）**：$\bar X\xrightarrow{P}\mu$（依概率收敛）。
- **连续映射**：$Y_n\xrightarrow{P}c$，$g$ 在 $c$ 处连续，则 $g(Y_n)\xrightarrow{P}g(c)$。
- **Slutsky 定理**：$X_n\xrightarrow{d}X$，$Y_n\xrightarrow{P}c$（常数），则 $X_n+Y_n\xrightarrow{d}X+c$，$X_nY_n\xrightarrow{d}cX$，$X_n/Y_n\xrightarrow{d}X/c$（$c\ne0$）。

**三步模板**（要证的式子分母里是估计量、不是真参数时用）

1. 写出"分母是真参数"的版本，用 CLT 得到它 $\xrightarrow{d}N(0,1)$。
2. 用大数定律 + 连续映射，证明"真参数 ÷ 估计量"$\xrightarrow{P}1$。
3. 要证的式子 = 第 1 步 × 第 2 步，Slutsky 乘起来。

完整例子见 [Topic1-做题版](Topic1-做题版.md) 题型 5（经验分布函数）。课件里 Bernoulli 的 $\sqrt n(\bar X-p)/\sqrt{\bar X(1-\bar X)}\xrightarrow{d}N(0,1)$ 是同一道题（把 $F_n(x)$ 换成 $\bar X$）。

### 例 1：HW2-3(3)

> $X\sim\chi^2_n$，证明 $(X-n)/\sqrt{2n}\xrightarrow{d}N(0,1)$。

$\chi^2_n$ 和 $\sum_{j=1}^nZ_j^2$ 同分布（$Z_j$ i.i.d. $N(0,1)$）。$Z_j^2$ 是 i.i.d. 的，均值 1、方差 2（题型 2 的 TIP）。对 $Z_j^2$ 用 CLT：

$$
\frac{\sum_{j=1}^nZ_j^2-n\cdot1}{\sqrt{n\cdot2}}\xrightarrow{d}N(0,1).
$$

$X$ 和 $\sum Z_j^2$ 同分布，所以 $(X-n)/\sqrt{2n}\xrightarrow{d}N(0,1)$。

### 例 2：HW2-5

> $X_n\sim t_n$，证明 $X_n\xrightarrow{d}N(0,1)$。

按定义，$X_n$ 与 $\dfrac{Z}{\sqrt{V_n/n}}$ 同分布，其中 $Z\sim N(0,1)$，$V_n=\sum_{j=1}^nW_j^2$，$W_j$ i.i.d. $N(0,1)$ 且与 $Z$ 独立。

- $V_n/n$ 是 $W_j^2$ 的样本均值，$EW_j^2=1$，由大数定律 $V_n/n\xrightarrow{P}1$；开根号是连续函数，$\sqrt{V_n/n}\xrightarrow{P}1$。
- $Z\sim N(0,1)$ 不随 $n$ 变。
- Slutsky（除法）：$Z/\sqrt{V_n/n}\xrightarrow{d}Z/1\sim N(0,1)$。

!!! warning "易错点"
    - CLT 的分母是**真实**标准差。分母换成估计量（$S$、$\bar X(1-\bar X)$）后必须补上 Slutsky 这一步。
    - Slutsky 要求一个收敛到**常数**（依概率），另一个依分布收敛，不能两个都是随机的极限。

---

# 第二部分：指数族

## 题型 5：判断是不是指数族

**定义**：密度（或概率函数）能写成

$$
f(x;\theta)=C(\theta)\exp\Big\{\sum_{j=1}^kQ_j(\theta)T_j(x)\Big\}h(x),
$$

其中 $C(\theta),Q_j(\theta)$ **只含参数**，$T_j(x),h(x)$ **只含 $x$**。

**步骤**

1. **先看支撑集**（密度 $>0$ 的 $x$ 范围）。范围随参数变（比如 $x>\mu$、$0<x<\theta$），**直接答"不是"**，理由写"指数族的支撑集不依赖参数"。
2. 支撑集不随参数变，就对密度取对数，看能不能写成
   "只含参数的项 + $\sum$(只含参数)×(只含 $x$) + 只含 $x$ 的项"。
3. 能拆开 → 是，写出 $C,Q_j,T_j,h$；有拆不开的项 → 不是，指出是哪一项。

### 例 1：期末卷 6(i)，指数分布

> $f(x;\theta)=\theta e^{-\theta x}$，$x>0$。

支撑集 $(0,\infty)$ 不含 $\theta$。$f=\theta\cdot\exp\{-\theta\cdot x\}\cdot I(x>0)$，

$$
C(\theta)=\theta,\quad Q(\theta)=-\theta,\quad T(x)=x,\quad h(x)=I(x>0),
$$

是指数族。（$I(\cdot)$ 是示性函数：括号里成立取 1，否则取 0。）

### 例 2：HW3-2 / 期中卷 3(i) / 2023 卷 2(i)，两参数指数分布

> $f(x;\mu,\sigma)=\dfrac1\sigma\exp\Big\{-\dfrac{x-\mu}{\sigma}\Big\}$，$x\ge\mu$。

支撑集是 $[\mu,\infty)$，随 $\mu$ 变，所以 $\mu$ 未知时**不是**指数族。

（2023 卷给的是分布函数 $F(x)=1-\exp\{-(x-\alpha)/\beta\}$，$x\ge\alpha$。先求导得 $f(x)=\frac1\beta e^{-(x-\alpha)/\beta}$，$x\ge\alpha$，和这里是同一个分布。）

补充：如果 $\mu$ **已知**，支撑集固定，$f=\frac1\sigma e^{\mu/\sigma}\cdot\exp\{-\frac1\sigma x\}\cdot I(x\ge\mu)$，是指数族。

### 例 3：HW3-1，Weibull 分布

> $f(x)=\alpha\beta x^{\beta-1}e^{-\alpha x^\beta}$，$x>0$，$\alpha,\beta$ 都未知。

支撑集 $(0,\infty)$ 不含参数。取对数：

$$
\log f=\log(\alpha\beta)+(\beta-1)\log x-\alpha x^\beta.
$$

前两项能拆：$\log(\alpha\beta)$ 只含参数，$(\beta-1)\cdot\log x$ 是"参数×$x$ 的函数"。但最后一项 $\alpha x^\beta$ 里 $x$ 的次数是未知参数 $\beta$，$x^\beta$ 不是只含 $x$ 的函数，也拆不成有限个"参数的函数 × $x$ 的函数"之和。所以 $\alpha,\beta$ 都未知时**不是**指数族。

若 $\beta$ 已知，$x^\beta$ 只含 $x$，取 $T(x)=x^\beta$，$Q(\alpha)=-\alpha$，就是指数族。

!!! warning "易错点"
    - 支撑集依赖参数是最快的判断，别忘了看取值范围。
    - "是指数族"要写出 $C,Q,T,h$；"不是"要说出原因（支撑集，或哪一项拆不开）。
    - 同一个分布，参数已知或未知，结论可能不同。

---

# 第三部分：充分统计量与完备统计量

## 题型 6：求充分统计量（因子分解定理）

### “充分”到底保留了什么：先用 Bernoulli 看条件分布

充分的含义是：知道 $T$ 后，原始样本余下的随机性不再告诉我们关于参数的新信息。形式上，给定 $T=t$ 时样本的条件分布不含参数。

例如 $X_i\sim B(1,p)$，$T=\sum X_i$。当一串 0、1 的总和为 $t$ 时，

$$
P_p(\boldsymbol X=\boldsymbol x\mid T=t)
=\frac{p^t(1-p)^{n-t}}{\binom ntp^t(1-p)^{n-t}}
=\frac1{\binom nt}.
$$

已知总共成功几次后，成功出现在哪些位置不再依赖 $p$，所以总和充分。因子分解定理就是把这种“参数部分会在条件概率中约掉”的思路，变成不必真的计算条件分布的工具。连续样本的条件密度处理更细，做题时直接用下面的定理。

**因子分解定理**：$T(\boldsymbol X)$ 是 $\theta$ 的充分统计量，当且仅当联合密度能写成

$$
f(x_1,\dots,x_n;\theta)=g\big(T(\boldsymbol x);\theta\big)\cdot h(\boldsymbol x),
$$

其中 $g$ 里的 $x$ **只通过 $T(\boldsymbol x)$ 出现**，$h$ **不含 $\theta$**。

**步骤**

1. 写联合密度，**取值范围用示性函数写进去**。
2. 把示性函数的乘积化成次序统计量（见下面三条）。
3. 把含 $\theta$ 的部分收进 $g$，检查里面的 $x$ 是否只以 $T$ 的形式出现；其余放进 $h$。

**示性函数的三条化简**（支撑集依赖参数时必用）：

$$
\prod_{i=1}^nI(x_i>\mu)=I(x_{(1)}>\mu),\qquad\prod_{i=1}^nI(x_i<\theta)=I(x_{(n)}<\theta),
$$

$$
\prod_{i=1}^nI(-\theta<x_i<\theta)=I(x_{(1)}>-\theta)\,I(x_{(n)}<\theta).
$$

意思是："每个都大于 $\mu$" ⇔ "最小的大于 $\mu$"；"每个都小于 $\theta$" ⇔ "最大的小于 $\theta$"。

**指数族的捷径**：如果单个观测的密度是 $C(\theta)\exp\{\sum_jQ_j(\theta)T_j(x)\}h(x)$，那么 $\big(\sum_iT_1(X_i),\dots,\sum_iT_k(X_i)\big)$ 就是充分统计量。

### 例 1：期中卷第 3(ii)–(iv) 题 / HW3-6(1) / 2023 卷 2(ii)–(iv)，两参数指数分布

> $f(x;\mu,\sigma)=\frac1\sigma e^{-(x-\mu)/\sigma}$，$x\ge\mu$。分别在 $\mu$ 已知、$\sigma$ 已知、两者都未知时求充分统计量。

**联合密度**（三问共用）：

$$
f(\boldsymbol x)=\prod_{i=1}^n\frac1\sigma e^{-(x_i-\mu)/\sigma}I(x_i\ge\mu)=\sigma^{-n}\exp\Big\{-\frac{\sum x_i-n\mu}{\sigma}\Big\}\cdot I(x_{(1)}\ge\mu).
$$

**(ii) $\mu$ 已知，参数只有 $\sigma$**：

$$
f=\underbrace{\sigma^{-n}\exp\Big\{-\frac{\sum x_i-n\mu}{\sigma}\Big\}}_{g(\sum x_i;\ \sigma)}\cdot\underbrace{I(x_{(1)}\ge\mu)}_{h(\boldsymbol x)}.
$$

$\mu$ 已知，所以示性函数不含未知参数，放进 $h$。充分统计量 $T=\sum X_i$。

**(iii) $\sigma$ 已知，参数只有 $\mu$**：

$$
f=\underbrace{e^{n\mu/\sigma}I(x_{(1)}\ge\mu)}_{g(x_{(1)};\ \mu)}\cdot\underbrace{\sigma^{-n}e^{-\sum x_i/\sigma}}_{h(\boldsymbol x)}.
$$

充分统计量 $T=X_{(1)}$。

**(iv) 都未知**：$g$ 里同时有 $\sum x_i$ 和 $x_{(1)}$，$h=1$。充分统计量 $T=\big(X_{(1)},\sum X_i\big)$。

HW3-6(1) 写的是 $\big(X_{(1)},\sum X_{(i)}\big)$：排序不改变总和，$\sum X_{(i)}=\sum X_i$，是同一个东西。

### 例 2：HW3-5 前半，$U(-\theta,\theta)$

$$
f(\boldsymbol x;\theta)=\prod_{i=1}^n\frac{1}{2\theta}I(-\theta<x_i<\theta)=(2\theta)^{-n}I(x_{(1)}>-\theta)I(x_{(n)}<\theta).
$$

整个式子都是 $g$，$x$ 只通过 $(x_{(1)},x_{(n)})$ 出现，$h=1$。所以 $(X_{(1)},X_{(n)})$ 充分。

!!! warning "易错点"
    - 支撑集依赖参数时，**示性函数是 $g$ 的一部分**，漏写就会漏掉 $X_{(1)}$ 或 $X_{(n)}$。
    - 参数已知时，含它的示性函数可以放进 $h$。
    - 充分统计量的一一对应函数仍充分：$\sum X_i$ 和 $\bar X$ 都行；$(\sum X_i,\sum X_i^2)$ 和 $(\bar X,S^2)$ 都行。

---

## 题型 7：证明完备（指数族 + 内点）

**完备的定义**：若对所有 $\theta$ 都有 $E_\theta\varphi(T)=0$，就能推出 $P_\theta(\varphi(T)=0)=1$，则称 $T$ 完备。直观说法：$T$ 的函数里，除了 0 以外，没有"期望恒为 0"的。

**定理**：样本联合密度写成 $C(\theta)\exp\{\sum_{j=1}^kQ_j(\theta)T_j(\boldsymbol x)\}h(\boldsymbol x)$。令**自然参数** $\varphi_j=Q_j(\theta)$。如果 $(\varphi_1,\dots,\varphi_k)$ 的取值范围（**自然参数空间**）在 $\mathbb R^k$ 里有**内点**，则 $T=(T_1,\dots,T_k)$ 是**充分完备统计量**。

"有内点"的白话：取值范围里能放下一个 $k$ 维的小开块。$k=1$ 时就是"包含一个开区间"，$k=2$ 时"包含一个开矩形"。

### 为什么“自然参数有内点”能推出完备

这是一个可引用的定理，但要理解它检查的是什么。若联合密度为 $C(\eta)e^{\eta^TT}h$，条件 $E_\eta g(T)=0$ 等价于 $g(T)$ 加权后的 Laplace 变换在参数范围内全为 0。这个范围包含一个开块时，变换的唯一性迫使 $g(T)=0$ 几乎处处。这是定理的证明思路；完整的变换唯一性证明不需要在每道题重复。

“有内点”要对**自然参数向量的实际取值集合**检查，不能仅数原参数有几个。例如 $(\eta,\eta^2)$ 在二维平面上是一条曲线，即使 $\eta$ 取遍整个实数，也没有二维内点。定理用不了只表示此法不能判定，不能反过来断言“不完备”。

**步骤**

1. 写联合密度，整理成指数族形式，**统计量个数 $k$ 要尽量少**（能合并的项合并）。
2. 写出自然参数 $\varphi_j=Q_j(\theta)$，以及参数变动时它们的取值范围。
3. 说明这个范围是 $\mathbb R^k$ 里的开集（或包含开集），所以有内点。
4. 结论："由指数族完备性定理，$T$ 是充分完备统计量。"

### 例 1：HW3-3，Laplace 分布

> $f(x;\theta)=\frac{1}{2\theta}e^{-|x|/\theta}$，证明 $T=\sum|X_i|$ 充分完备。

$$
f(\boldsymbol x;\theta)=(2\theta)^{-n}\exp\Big\{-\frac1\theta\sum_{i=1}^n|x_i|\Big\}.
$$

$C(\theta)=(2\theta)^{-n}$，$Q(\theta)=-1/\theta$，$T=\sum|x_i|$，$h=1$。自然参数 $\varphi=-1/\theta$，$\theta$ 取遍 $(0,\infty)$ 时 $\varphi$ 取遍 $(-\infty,0)$，是开区间，有内点。所以 $T=\sum|X_i|$ 充分完备。

### 例 2：期中卷 2(i) / 2023 卷 1(i)，$\mu_0$ 已知的正态

> $X_i\sim N(\mu_0,\sigma^2)$，$\mu_0$ 已知。求 $\sigma^2$ 的充分完备统计量。

$$
f(\boldsymbol x;\sigma^2)=(2\pi\sigma^2)^{-n/2}\exp\Big\{-\frac{1}{2\sigma^2}\sum(x_i-\mu_0)^2\Big\}.
$$

$\mu_0$ 已知，所以 $T=\sum(X_i-\mu_0)^2$ 只含样本。自然参数 $\varphi=-\frac{1}{2\sigma^2}\in(-\infty,0)$，有内点。$T=\sum(X_i-\mu_0)^2$ 充分完备。

### 例 3：HW3-4，两组正态共享参数（重点）

> $X_1,\dots,X_m$ i.i.d. $\sim N(2a,\sigma^2)$，$Y_1,\dots,Y_n$ i.i.d. $\sim N(b,2\sigma^2)$，独立。求 $(a,b,\sigma^2)$ 的充分完备统计量。

**第 1 步：联合密度**。$Y$ 的方差是 $2\sigma^2$，所以它的指数分母是 $2\cdot2\sigma^2=4\sigma^2$：

$$
f=\text{常数}\cdot\sigma^{-m-n}\exp\Big\{-\frac{\sum(x_i-2a)^2}{2\sigma^2}-\frac{\sum(y_j-b)^2}{4\sigma^2}\Big\}.
$$

展开平方，把只含参数的项（$-\frac{4ma^2}{2\sigma^2}$、$-\frac{nb^2}{4\sigma^2}$）放进 $C(\theta)$，指数里剩下：

$$
\frac{2a}{\sigma^2}\sum x_i+\frac{b}{2\sigma^2}\sum y_j-\frac{1}{2\sigma^2}\sum x_i^2-\frac{1}{4\sigma^2}\sum y_j^2.
$$

**关键一步**：后两项的系数成比例（$-\frac1{4\sigma^2}=\frac12\cdot(-\frac1{2\sigma^2})$），合并成一项：

$$
-\frac{1}{2\sigma^2}\Big(\sum x_i^2+\frac12\sum y_j^2\Big).
$$

**第 2 步**：统计量和自然参数

$$
T=\Big(\sum X_i,\ \sum Y_j,\ \sum X_i^2+\tfrac12\sum Y_j^2\Big),\qquad \varphi=\Big(\frac{2a}{\sigma^2},\ \frac{b}{2\sigma^2},\ -\frac{1}{2\sigma^2}\Big).
$$

**第 3 步**：$a,b\in\mathbb R$，$\sigma^2>0$ 时，$\varphi$ 取遍 $\mathbb R\times\mathbb R\times(-\infty,0)$，是 $\mathbb R^3$ 的开集，有内点。

**第 4 步**：$T$ 是 $(a,b,\sigma^2)$ 的充分完备统计量。

!!! warning "易错点"
    - HW3-4 如果写成 4 个统计量 $(\sum X_i,\sum Y_j,\sum X_i^2,\sum Y_j^2)$，对应 4 个自然参数，但第 4 个永远是第 3 个的一半，它们只能落在 $\mathbb R^4$ 里的一张"薄片"上，**没有内点**，定理用不了。参数有 3 个，统计量就合并到 3 个。
    - 一定要写自然参数的取值范围，并说"有内点"。
    - 完备统计量的任意函数仍完备；所以 $(\sum X_i,\sum X_i^2)$ 完备推出 $(\bar X,S^2)$ 完备。

---

## 题型 8：证明完备（不是指数族，用定义）

支撑集依赖参数的分布（均匀分布、两参数指数分布）不是指数族，要直接用定义。

**步骤**

1. 求出 $T$ 的密度（用 [Topic1-做题版](Topic1-做题版.md) 题型 6 的最大值、最小值公式）。
2. 设 $E_\theta\varphi(T)=0$ 对所有 $\theta$ 成立，写成积分。积分上限（或下限）里有 $\theta$。
3. 去掉积分外面不为 0 的因子，**对 $\theta$ 求导**（变上限积分求导：$\frac{d}{d\theta}\int_a^\theta g(t)dt=g(\theta)$）。
4. 得到 $\varphi(\theta)\times(\text{非零})=0$ 对所有 $\theta$ 成立，所以 $\varphi(T)=0$ 几乎必然成立。变限积分对一般可积函数是几乎处处可导，不必声称每个点都为 0。

### 例 1：$U(0,\theta)$，$T=X_{(n)}$

$T$ 的密度是 $nt^{n-1}/\theta^n$（$0<t<\theta$）。设对所有 $\theta>0$：

$$
E_\theta\varphi(T)=\int_0^\theta\varphi(t)\frac{nt^{n-1}}{\theta^n}dt=0\quad\Longrightarrow\quad\int_0^\theta\varphi(t)t^{n-1}dt=0.
$$

两边对 $\theta$ 求导：$\varphi(\theta)\theta^{n-1}=0$，而 $\theta^{n-1}>0$，所以 $\varphi(\theta)=0$ 对几乎处处的 $\theta>0$ 成立。$T$ 的密度对 Lebesgue 测度绝对连续，因此对每个参数值都有 $P_\theta(\varphi(T)=0)=1$，$X_{(n)}$ 完备。

### 例 2：两参数指数分布，$\lambda$ 已知时 $X_{(1)}$ 对 $\mu$ 完备

密度 $\frac1\lambda e^{-(x-\mu)/\lambda}$（$x>\mu$）。先求 $X_{(1)}$ 的分布：

$$
P(X_{(1)}>y)=\big[e^{-(y-\mu)/\lambda}\big]^n=e^{-n(y-\mu)/\lambda},\qquad f_{X_{(1)}}(y)=\frac n\lambda e^{-n(y-\mu)/\lambda},\ y>\mu.
$$

（也就是说 $X_{(1)}-\mu$ 是均值为 $\lambda/n$ 的指数分布。置信区间那章还会用到。）

设对所有 $\mu$：

$$
\int_\mu^\infty\varphi(y)\frac n\lambda e^{-n(y-\mu)/\lambda}dy=\frac n\lambda e^{n\mu/\lambda}\int_\mu^\infty\varphi(y)e^{-ny/\lambda}dy=0\quad\Longrightarrow\quad\int_\mu^\infty\varphi(y)e^{-ny/\lambda}dy=0.
$$

对 $\mu$ 求导（$\mu$ 在下限，求导多一个负号）：$-\varphi(\mu)e^{-n\mu/\lambda}=0$，所以 $\varphi(\mu)=0$ 对几乎处处的 $\mu$ 成立，进而 $\varphi(X_{(1)})=0$ 几乎必然成立。$X_{(1)}$ 完备。

!!! tip "Bernoulli 的情形（课件例题）"
    $T=\sum X_i\sim B(n,\theta)$。$E\varphi(T)=(1-\theta)^n\sum_{t=0}^n\varphi(t)\binom ntr^t$，其中 $r=\theta/(1-\theta)$ 取遍 $(0,\infty)$。一个多项式在一个区间上恒为 0，所有系数都是 0，所以 $\varphi(t)=0$。

---

## 题型 9：证明不完备

**题目长这样**："Show that $T$ is sufficient but not complete."

**思路**：只要找到**一个**不恒为 0 的函数 $\varphi(T)$，使 $E_\theta\varphi(T)=0$ 对所有 $\theta$ 成立。

**怎么找**：找 $T$ 的某个函数，它的期望算出来**不含 $\theta$**（比如常数或 0），再减掉这个常数。常见来源：对称性；或者"极差"这类平移后不变的量。

### 例：HW3-5 后半，$U(-\theta,\theta)$ 的 $(X_{(1)},X_{(n)})$ 不完备

$U(-\theta,\theta)$ 关于 0 对称，所以 $-X_i$ 和 $X_i$ 同分布，从而 $(-X_1,\dots,-X_n)$ 和 $(X_1,\dots,X_n)$ 同分布。$-X_i$ 们的最小值是 $-X_{(n)}$，所以 $-X_{(n)}$ 和 $X_{(1)}$ 同分布，期望相等：

$$
E_\theta X_{(1)}=-E_\theta X_{(n)}\quad\Longrightarrow\quad E_\theta\big[X_{(1)}+X_{(n)}\big]=0,\quad\forall\theta>0.
$$

取 $\varphi(t_1,t_2)=t_1+t_2$。$X_{(1)}+X_{(n)}$ 是连续型随机变量，$P(X_{(1)}+X_{(n)}=0)=0\ne1$。期望恒为 0 但不恒为 0，所以 $(X_{(1)},X_{(n)})$ 不完备。

### 例：课件 $U(\theta-\frac12,\theta+\frac12)$

令 $Y_i=X_i-(\theta-\frac12)\sim U(0,1)$，与 $\theta$ 无关。极差 $R=X_{(n)}-X_{(1)}=Y_{(n)}-Y_{(1)}$ 的分布不含 $\theta$，$E R=\frac{n}{n+1}-\frac{1}{n+1}=\frac{n-1}{n+1}$。取 $\varphi(T)=R-\frac{n-1}{n+1}$，期望恒为 0，但它不恒为 0。所以 $(X_{(1)},X_{(n)})$ 不完备。

---

## 题型 10：证明两个统计量独立（Basu 定理）

**Basu 定理**：$T$ 是 $\theta$ 的**充分完备**统计量，$V$ 的分布**不依赖** $\theta$，则 $T$ 与 $V$ 独立。

**步骤**

1. 找充分完备统计量 $T$。有多个参数时，可以**先把其他参数固定当成已知**，只对一个参数用 Basu。
2. 证 $V$ 的分布不含这个参数：把样本平移（或缩放）成一个不含参数的分布（$Y_i=X_i-\mu$ 或 $Y_i=X_i/\sigma$），再说明 $V$ 能只用 $Y_i$ 写出来。
3. 用 Basu 定理得到独立。第 1 步固定的参数是任意的，所以对所有参数值都独立。

### Basu 定理的短证明：看一个事件的条件概率

固定任意事件 $B=\{V\in A\}$。$V$ 的分布不含参数，所以 $P_\theta(B)=c$ 是同一个常数。$T$ 充分，给定 $T$ 后样本的条件分布不含参数，因此可以把 $q(T)=P(B\mid T)$ 选成不含参数的同一个函数。由全期望公式，

$$
E_\theta[q(T)-c]=P_\theta(B)-c=0,\qquad\forall\theta.
$$

$T$ 完备，所以 $q(T)=c$ 几乎处处。也就是说，知道 $T$ 并不改变 $V\in A$ 的概率；对所有 $A$ 都成立，正是独立。这里还解释了为什么“充分”和“完备”两条缺一不可。

### 例：HW3-6(2)

> 两参数指数分布 $f=\lambda^{-1}e^{-(x-\mu)/\lambda}I(x>\mu)$。证明 $X_{(1)}$ 与 $\sum(X_i-X_{(1)})$ 独立。

**第 1 步**：固定 $\lambda$，只把 $\mu$ 看成未知参数。由题型 6 例 1(iii)，$X_{(1)}$ 对 $\mu$ 充分；由题型 8 例 2，$X_{(1)}$ 对 $\mu$ 完备。

**第 2 步**：令 $Y_i=X_i-\mu$，则 $Y_i$ i.i.d.，密度 $\lambda^{-1}e^{-y/\lambda}$（$y>0$），**不含 $\mu$**。而

$$
V=\sum_{i=1}^n(X_i-X_{(1)})=\sum_{i=1}^n\big[(Y_i+\mu)-(Y_{(1)}+\mu)\big]=\sum_{i=1}^n(Y_i-Y_{(1)}),
$$

$\mu$ 消掉了，$V$ 只依赖 $Y_i$，分布不含 $\mu$。

**第 3 步**：由 Basu 定理，对固定的 $\lambda$，$X_{(1)}$ 与 $V$ 独立。$\lambda$ 是任意的，所以对所有 $(\lambda,\mu)$ 都独立。

### 例：正态样本 $\bar X$ 与 $S^2$ 独立（另一种证法）

固定 $\sigma^2$。$\bar X$ 是 $\mu$ 的充分完备统计量。令 $Y_i=X_i-\mu\sim N(0,\sigma^2)$，$S^2=\frac1{n-1}\sum(Y_i-\bar Y)^2$ 不含 $\mu$。由 Basu 定理，$\bar X$ 与 $S^2$ 独立。同样的论证可以得到 $\bar X$ 与极差 $X_{(n)}-X_{(1)}$ 独立（课件例题）。

!!! warning "易错点"
    - Basu 要求 $T$ **同时**充分和完备，两条都要写出来。
    - 参数不止一个时，先固定其他参数，最后补一句"对任意固定的 $\lambda$ 都成立"。

---

## 合上讲义试一试：分布与判定能否重新写出

1. 两组独立正态、共同方差 $\sigma^2$，样本量 $m,n$。$Q_X=\sum(X_i-\bar X)^2$、$Q_Y=\sum(Y_j-\bar Y)^2$，$Q_X/Q_Y$ 是否直接服从 $F_{m-1,n-1}$？
2. 一族写出了两个自然参数，但它们满足 $\eta_2=2\eta_1$。能否直接用二维内点定理证明完备？不能用又意味着什么？

??? tip "推导提示与核对"
    1. 先各除以 $\sigma^2$ 得独立卡方，还必须各除自由度，所以 $\frac{n-1}{m-1}\frac{Q_X}{Q_Y}\sim F_{m-1,n-1}$。
    2. 该集合在二维中没有内点。先尝试将指数合并成 $\eta_1(T_1+2T_2)$，再检查一维参数范围；定理不能直接用不等于不完备。

## 概念题速记

- **精确分布**：对任意固定 $n$ 都成立（如正态样本三件套）。**极限分布**：$n\to\infty$ 时的近似。**小样本性质**对固定 $n$ 成立（如 $E\bar X=\mu$），**大样本性质**要 $n\to\infty$（如大数定律、CLT）。
- **$\chi^2_r$**：$E=r$，$\mathrm{Var}=2r$，独立可加，支撑集 $(0,\infty)$，$r$ 越大越对称。
- **$t_r$**：关于 0 对称，比 $N(0,1)$ 尾巴厚；$t_1$ 是柯西分布，均值不存在；$r\ge2$ 时 $E=0$，$r\ge3$ 时 $\mathrm{Var}=r/(r-2)$；$r\to\infty$ 时趋于 $N(0,1)$。
- **$F$**：$1/F_{r_1,r_2}\sim F_{r_2,r_1}$；$t_r^2\sim F_{1,r}$；$F_{r_1,r_2}(1-\alpha)=1/F_{r_2,r_1}(\alpha)$（$F(\alpha)$ 指上侧 $\alpha$ 分位数）。
- **指数族**：支撑集不依赖参数；$U(0,\theta)$ 和柯西分布不是指数族；使归一化积分有限的最大自然参数空间是凸集，模型限制出的实际参数集合未必凸；自然形式下 $E\,T_j=-\partial\log C/\partial\varphi_j$；光滑可逆变换后仍是指数族。
- **充分统计量**：样本本身总是充分的；一一对应的函数仍充分；**极小充分统计量**是任何其他充分统计量的函数。
- **完备统计量**：任意函数仍完备；完备 ⇒ 有界完备（反过来不一定）；充分不一定完备（$U(\theta-\frac12,\theta+\frac12)$ 的 $(X_{(1)},X_{(n)})$）。
- **Basu 定理**只需"有界完备 + 充分"。

---

## 推导后的公式检查卡

**常见分布**

| 分布 | 密度 / 概率 | 均值 | 方差 | 特征函数 |
|---|---|---|---|---|
| $B(n,p)$ | $\binom nxp^x(1-p)^{n-x}$ | $np$ | $np(1-p)$ | $(1-p+pe^{it})^n$ |
| $P(\lambda)$ | $\frac{\lambda^x}{x!}e^{-\lambda}$ | $\lambda$ | $\lambda$ | $e^{\lambda(e^{it}-1)}$ |
| $N(\mu,\sigma^2)$ | $\frac{1}{\sqrt{2\pi}\sigma}e^{-(x-\mu)^2/(2\sigma^2)}$ | $\mu$ | $\sigma^2$ | $e^{i\mu t-\sigma^2t^2/2}$ |
| 指数（速率 $\theta$） | $\theta e^{-\theta x}$，$x>0$ | $1/\theta$ | $1/\theta^2$ | $\theta/(\theta-it)$ |
| $\Gamma(p,\alpha)$ | $\frac{\alpha^p}{\Gamma(p)}x^{p-1}e^{-\alpha x}$，$x>0$ | $p/\alpha$ | $p/\alpha^2$ | $(1-it/\alpha)^{-p}$ |
| $\chi^2_r$ | $\frac{x^{r/2-1}e^{-x/2}}{\Gamma(r/2)2^{r/2}}$，$x>0$ | $r$ | $2r$ | $(1-2it)^{-r/2}$ |
| $U(a,b)$ | $\frac1{b-a}$，$a<x<b$ | $\frac{a+b}2$ | $\frac{(b-a)^2}{12}$ | — |

**积分与矩**

| 用途 | 公式 |
|---|---|
| Gamma 积分 | $\int_0^\infty x^{a-1}e^{-bx}dx=\Gamma(a)/b^a$ |
| Gamma 分布的 $k$ 阶矩 | $EX^k=\Gamma(p+k)/[\Gamma(p)\alpha^k]$ |
| 卡方的 $k$ 阶矩 | $EX^k=n(n+2)\cdots(n+2k-2)$ |
| 卡方峰度 | $12/n$ |

**判定类**

| 要证明的 | 用什么 |
|---|---|
| 统计量服从 $t$/$F$/$\chi^2$ | 正态样本三件套 + 定义 + 独立性 |
| 和的分布 | 特征函数相乘 + 唯一性 |
| 极限分布 | CLT + 大数定律 + Slutsky |
| 是/不是指数族 | 支撑集；能否拆成 $Q(\theta)T(x)$ |
| 充分 | 因子分解；指数族的 $\sum T_j(X_i)$ |
| 完备 | 指数族 + 自然参数空间有内点；否则用定义求导 |
| 不完备 | 找期望恒为 0 的非零函数 |
| 独立 | Basu：充分完备 + 分布不含参数 |
