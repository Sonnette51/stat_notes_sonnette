---
title: Topic 4 做题版：置信区间与置信域
tags:
  - 数理统计
  - 做题版
  - 置信区间
  - 枢轴量
  - 置信域
aliases:
  - Topic4做题版
  - 置信区间做题版
---

# Topic 4 做题版：置信区间与置信域

## 先从这里开始：为什么点估计不够，还要造一个区间？

在 [Topic3-做题版](Topic3-做题版.md) 里，我们学会了用样本去算一个“最佳猜测值”（点估计），比如抽测 $100$ 名儿童的身高，算出样本均值 $\bar x = 67.8$ 英寸。但单报一个数有个致命缺点：**看不出这个猜测有多准**——抽样总有随机波动，真实均值 $\mu$ 几乎不可能恰好等于 $67.8$，它到底是在 $67.8 \pm 0.4$ 之间，还是在 $67.8 \pm 10$ 之间？

为了同时给出“估计的位置”和“误差的范围”，我们构造一个由样本决定的**随机区间** $[L(\boldsymbol X),\, U(\boldsymbol X)]$，要求它对每一个可能的真参数 $\theta$，覆盖住真值的概率至少为 $1-\alpha$（例如 $95\%$）：

$$
P_\theta\big\{L(\boldsymbol X) \le \theta \le U(\boldsymbol X)\big\} \ge 1-\alpha.
$$

!!! important "做区间估计前先立住两条底层观念"
    1. **随机的是区间，不是参数**：抽样前 $L(\boldsymbol X), U(\boldsymbol X)$ 随样本跳动，区间像一个会移动的“套圈”，真值 $\theta$ 像地上固定的柱子，覆盖概率 $1-\alpha$ 说的是“套圈套中柱子的概率”。一旦代入具体数据算出 $[67.4, 68.2]$，柱子要么在圈里、要么不在，不再谈概率。
    2. **永远从概率事件出发，不要死背区间端点**：做题时先写出一个概率等于 $1-\alpha$ 的不等式，再一步步把参数 $\theta$ 解到中间，上下限就会自动出现——这能彻底避免取倒数或乘负号时把上下限写反。

!!! note "本章学习路线（按顺序往下读即可，无需提前背总表）"
    本章所有题都围绕同一台发动机——**枢轴量法**——由浅入深分 4 步展开：
    1. **吃透核心方法与正态总体**：先学枢轴量法四步，再逐个推导单个正态总体的 4 种情形（题型 1）和两个正态总体的均值差、方差比（题型 2）。
    2. **跳出正态，掌握精确变形与反推**：学会对非正态分布从最大值、最小值、总和造枢轴量（题型 3），再学只卡一边的单侧置信限（题型 4）以及反推所需样本量 $n$（题型 5）。
    3. **分布未知或方差不等时怎么办**：借助中心极限定理与 Slutsky 定理构造不依赖正态假设的大样本近似区间（题型 6）。
    4. **进阶与综合**：把一维区间推广到同时估计两个参数的二维置信域（Šidák 与 Bonferroni，题型 7），再看一道与点估计联动的 UMVUE 综合题（题型 8）。

    全章学完后，章末的**全章总复盘**汇总了考场选型决策树、8 大题型速认表、四大分布枢轴量总表、自测题与公式检查卡，帮你一次串通。原版 [Topic4-置信区间与置信域](../Topic4-置信区间与置信域.md) 可作完整理论拓展。

### 全章唯一必备记号：上侧分位数 $q_\gamma$

本文及课程期末卷统一使用**上侧分位数** $q_\gamma$，定义为“分布曲线右边尾巴面积恰好为 $\gamma$ 的切点”：

$$
P(Q > q_\gamma) = \gamma \quad \Longleftrightarrow \quad P(Q \le q_\gamma) = 1-\gamma.
$$

记住三条立刻能用的性质：
- **下标越小，数值越大**：右尾面积越窄，切点越往右跑（例如 $\chi^2_{k,0.025} > \chi^2_{k,0.975}$）。
- **等尾双侧概率统一写法**：左尾切掉 $\alpha/2$（即右尾面积 $1-\alpha/2$），右尾切掉 $\alpha/2$，中间正好留下 $1-\alpha$：

  $$
  P\big(q_{1-\alpha/2} \le Q \le q_{\alpha/2}\big) = 1-\alpha.
  $$

  - 若分布**关于 $0$ 对称**（标准正态 $Z$、$t$ 分布）：$q_{1-\alpha/2} = -q_{\alpha/2}$，记成 $P(-q_{\alpha/2}\le Q\le q_{\alpha/2})=1-\alpha$。
  - 若分布**非负且不对称**（$\chi^2$ 分布、$F$ 分布）：不能加负号，必须分别查出左切点 $q_{1-\alpha/2}$ 与右切点 $q_{\alpha/2}$。
- **高频常数与 $F$ 互换公式**：
  - 常用标准正态分位数：$z_{0.05}=1.645$，$z_{0.025}=1.96$，$z_{0.005}=2.576$；
  - 若查表缺少下侧 $F$ 分位数，用互换公式 $F_{k_1,k_2,1-\alpha} = \dfrac{1}{F_{k_2,k_1,\alpha}}$（**交换两个自由度再取倒数**）。

---

## 总方法：枢轴量法（Pivotal Quantity Method）

### 核心直觉：为什么叫“枢轴量”？

我们需要把未知参数 $\theta$ 框进一个已知概率为 $1-\alpha$ 的事件里。如果直接拿估计量 $\bar X$ 去算概率，它的分布 $N(\mu,\sigma^2/n)$ 里本身还藏着未知的 $\mu$，根本查不了表。

**枢轴量（pivotal quantity）** $G(\boldsymbol X, \theta)$ 就像一根杠杆，把样本 $\boldsymbol X$ 和未知参数 $\theta$ 组合在一起，满足两个条件：
1. 表达式里**同时含有样本 $\boldsymbol X$ 和未知参数 $\theta$**（不能出现其他未知干扰参数）；
2. 它的**概率分布完全不含 $\theta$**（是一个完全已知的分布，比如 $N(0,1)$、$t_{n-1}$、$\chi^2_{n-1}$ 或 $F_{m-1,n-1}$）。

### 考场标准四步

1. **造枢轴量并写分布**：从 $\theta$ 的好估计量（$\bar X, S^2, X_{(n)}, X_{(1)}, \sum X_i$ 等）出发，通过平移或缩放消去分布对 $\theta$ 的依赖，写明 $G(\boldsymbol X,\theta)$ 及其精确分布（抽样分布来源见 [Topic2-做题版](Topic2-做题版.md) 工具箱）。
2. **写覆盖概率不等式**：查该已知分布的分位数 $a < b$，使 $P(a \le G(\boldsymbol X,\theta) \le b) = 1-\alpha$（对称分布常取 $a=-c, b=c$；非对称分布常等尾取 $a=q_{1-\alpha/2}, b=q_{\alpha/2}$）。
3. **等价反解 $\theta$**：把不等式 $a \le G(\boldsymbol X,\theta) \le b$ 一步步化简为 $L(\boldsymbol X) \le \theta \le U(\boldsymbol X)$。**注意：乘除负数或对正数取倒数时，不等号必须反向！**
4. **写出区间并代数据**：$[L(\boldsymbol X), U(\boldsymbol X)]$ 即为置信水平 $1-\alpha$ 的置信区间；若有具体数据，最后代入数值。

---

## 题型 1：单个正态总体的置信区间

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$。下面按由简入繁，把全部 4 种情形**逐个慢动作推导一遍**，彻底弄清每个分母、自由度和端点顺序是怎么来的。

### 情形 (1)：估计均值 $\mu$，$\sigma^2$ 已知（用 $z$ 分布）

**枢轴量**：正态样本有 $\bar X \sim N(\mu,\sigma^2/n)$，减均值除以标准差得

$$
Z = \frac{\bar X - \mu}{\sigma/\sqrt{n}} = \frac{\sqrt{n}(\bar X - \mu)}{\sigma} \sim N(0,1).
$$

**慢动作反解**：$N(0,1)$ 关于 $0$ 对称，取 $c = z_{\alpha/2}$，则 $P(-c \le Z \le c) = 1-\alpha$。逐步把 $\mu$ 解到中间：

$$
\begin{aligned}
-z_{\alpha/2} \le \frac{\bar X - \mu}{\sigma/\sqrt{n}} \le z_{\alpha/2}
&\iff -z_{\alpha/2}\frac{\sigma}{\sqrt{n}} \le \bar X - \mu \le z_{\alpha/2}\frac{\sigma}{\sqrt{n}} &&\text{（同乘正数 }\sigma/\sqrt{n}\text{）}\\
&\iff -z_{\alpha/2}\frac{\sigma}{\sqrt{n}} \le \mu - \bar X \le z_{\alpha/2}\frac{\sigma}{\sqrt{n}} &&\text{（同乘 }-1\text{，对称区间的正负号正好换位）}\\
&\iff \bar X - z_{\alpha/2}\frac{\sigma}{\sqrt{n}} \le \mu \le \bar X + z_{\alpha/2}\frac{\sigma}{\sqrt{n}} &&\text{（三边同加 }\bar X\text{）}.
\end{aligned}
$$

于是 $\mu$ 的 $1-\alpha$ 置信区间为 $\left[\bar X - z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}},\ \bar X + z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}}\right]$。

### 情形 (2)：估计均值 $\mu$，$\sigma^2$ 未知（用 $t_{n-1}$ 分布）

**为什么不能直接把 $\sigma$ 换成 $S$ 还查 $z$ 表？** 因为样本标准差 $S$ 本身是随机变量，用它替代常数 $\sigma$ 会引入额外的随机波动，使尾部变厚。由 [Topic2-做题版](Topic2-做题版.md) 已证的抽样分布结论：

$$
\frac{\sqrt{n}(\bar X-\mu)}{\sigma}\sim N(0,1), \qquad \frac{(n-1)S^2}{\sigma^2}\sim \chi^2_{n-1}, \qquad \text{且二者独立}.
$$

按 $t$ 分布的定义把它们相除，未知的 $\sigma$ 恰好约掉：

$$
T = \frac{\frac{\sqrt{n}(\bar X-\mu)}{\sigma}}{\sqrt{\frac{(n-1)S^2/\sigma^2}{n-1}}} = \frac{\bar X - \mu}{S/\sqrt{n}} \sim t_{n-1}.
$$

$t_{n-1}$ 同样关于 $0$ 对称，按与情形 (1) 完全相同的三步移项，只需把 $z_{\alpha/2}$ 换成 $t_{n-1,\alpha/2}$、$\sigma$ 换成 $S$，即得：

$$
\left[\bar X - t_{n-1,\alpha/2}\frac{S}{\sqrt{n}},\ \bar X + t_{n-1,\alpha/2}\frac{S}{\sqrt{n}}\right].
$$

### 情形 (3)：估计方差 $\sigma^2$，$\mu$ 未知（用 $\chi^2_{n-1}$ 分布）

**枢轴量**：记离差平方和 $Q = \sum_{i=1}^n(X_i-\bar X)^2 = (n-1)S^2$，则

$$
\frac{Q}{\sigma^2} = \frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}.
$$

**慢动作反解（看清为什么“大分位数在左”）**：卡方分布非负且不对称，必须等尾查两个正分位数 $a = \chi^2_{n-1,1-\alpha/2}$ 和 $b = \chi^2_{n-1,\alpha/2}$，满足 $0 < a < b$ 且 $P\big(a \le Q/\sigma^2 \le b\big)=1-\alpha$：

$$
\begin{aligned}
a \le \frac{Q}{\sigma^2} \le b
&\iff \frac{1}{b} \le \frac{\sigma^2}{Q} \le \frac{1}{a} &&\text{（正数取倒数，不等号全部反向！）}\\
&\iff \frac{Q}{b} \le \sigma^2 \le \frac{Q}{a} &&\text{（三边同乘正数 }Q\text{）}.
\end{aligned}
$$

把 $Q=(n-1)S^2$ 和 $a,b$ 代回，得 $\sigma^2$ 的 $1-\alpha$ 置信区间：

$$
\left[\frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}}\right].
$$

因为 $b > a$，所以**较大的分位数 $\chi^2_{n-1,\alpha/2}$ 在左端点的分母，较小的分位数 $\chi^2_{n-1,1-\alpha/2}$ 在右端点的分母**，且区间不关于 $S^2$ 对称。若题目问标准差 $\sigma$ 的置信区间，直接对左右端点开根号即可。

### 情形 (4)：估计方差 $\sigma^2$，$\mu$ 已知（用 $\chi^2_n$ 分布）

若真均值 $\mu$ 已知，我们不必用 $\bar X$ 去估计它，可以直接算每个标准化观测 $(X_i-\mu)/\sigma \overset{\text{i.i.d.}}{\sim} N(0,1)$。$n$ 个独立标准正态的平方和没有损失自由度：

$$
\frac{\sum_{i=1}^n (X_i-\mu)^2}{\sigma^2} \sim \chi^2_n.
$$

完全照搬情形 (3) 的取倒数步骤，仅把分子换为 $\sum_{i=1}^n (X_i-\mu)^2$、自由度由 $n-1$ 改为 $n$，即得：

$$
\left[\frac{\sum_{i=1}^n (X_i-\mu)^2}{\chi^2_{n,\alpha/2}},\ \frac{\sum_{i=1}^n (X_i-\mu)^2}{\chi^2_{n,1-\alpha/2}}\right].
$$

**单正态总体 4 种情形小结**（对照刚才的推导核对）：

| 求什么 | 另一个参数 | 枢轴量与分布 | $1-\alpha$ 置信区间 |
|---|---|---|---|
| $\mu$ | $\sigma^2$ 已知 | $\dfrac{\sqrt{n}(\bar X-\mu)}{\sigma}\sim N(0,1)$ | $\bar X \pm z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}}$ |
| $\mu$ | $\sigma^2$ 未知 | $\dfrac{\sqrt{n}(\bar X-\mu)}{S}\sim t_{n-1}$ | $\bar X \pm t_{n-1,\alpha/2}\dfrac{S}{\sqrt{n}}$ |
| $\sigma^2$ | $\mu$ 未知 | $\dfrac{(n-1)S^2}{\sigma^2}\sim \chi^2_{n-1}$ | $\left[\dfrac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}},\ \dfrac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}}\right]$ |
| $\sigma^2$ | $\mu$ 已知 | $\dfrac{\sum(X_i-\mu)^2}{\sigma^2}\sim \chi^2_n$ | $\left[\dfrac{\sum(X_i-\mu)^2}{\chi^2_{n,\alpha/2}},\ \dfrac{\sum(X_i-\mu)^2}{\chi^2_{n,1-\alpha/2}}\right]$ |

### 例 1：HW7-1（均值，$\sigma^2$ 已知）

> 设总体 $N(\mu, 1)$，抽取样本量 $n=15$ 的数据：
> $2.0,\ 2.5,\ 1.2,\ 2.7,\ 3.1,\ 2.7,\ 2.3,\ 2.8,\ 2.4,\ 2.9,\ 2.6,\ 2.6,\ 3.1,\ 3.0,\ 2.5$。
> 求 $\mu$ 的 $95\%$ 置信区间。

**解**：已知 $\sigma^2=1$（即 $\sigma=1$），$1-\alpha=0.95 \implies \alpha/2=0.025$，$z_{0.025}=1.96$。
1. 选枢轴量：$\dfrac{\sqrt{15}(\bar X-\mu)}{1}\sim N(0,1)$，由情形 (1) 推导得区间 $\bar X \pm z_{0.025}\dfrac{\sigma}{\sqrt{15}}$。
2. 算样本均值：$\sum_{i=1}^{15} x_i = 38.4$，$\bar x = \dfrac{38.4}{15} = 2.56$。
3. 代入数值：

   $$
   2.56 \pm 1.96 \times \frac{1}{\sqrt{15}} = 2.56 \pm 0.506 = [2.054,\ 3.066].
   $$

### 例 2：期末卷 1(i)（均值与方差，$\mu,\sigma^2$ 均未知）

> 设 $Y_1,\dots,Y_5 \overset{\text{i.i.d.}}{\sim} N(\mu_2,\sigma_2^2)$（参数均未知），观测值为：$38,\ 39,\ 41,\ 42,\ 38$。
> 求 $\mu_2$ 的 $95\%$ 置信区间。（附表给定 $t_{4,0.025}=2.78$；补充：若顺带求 $\sigma_2^2$ 的 $95\%$ 置信区间，查标准卡方表 $\chi^2_{4,0.025}=11.143,\ \chi^2_{4,0.975}=0.484$。）

**解**：
1. 算样本均值与样本方差：

   $$
   \bar y = \frac{38+39+41+42+38}{5} = \frac{198}{5} = 39.6,
   $$

   $$
   \sum_{j=1}^5 (y_j-\bar y)^2 = (-1.6)^2+(-0.6)^2+1.4^2+2.4^2+(-1.6)^2 = 2.56+0.36+1.96+5.76+2.56 = 13.2,
   $$

   $$
   s_Y^2 = \frac{13.2}{5-1} = 3.3, \qquad s_Y = \sqrt{3.3} \approx 1.817.
   $$

2. **求 $\mu_2$ 的 $95\%$ 置信区间**：$\sigma_2^2$ 未知，用枢轴量 $T = \dfrac{\sqrt{5}(\bar Y-\mu_2)}{S_Y}\sim t_4$，代入得

   $$
   \bar y \pm t_{4,0.025}\frac{s_Y}{\sqrt{5}} = 39.6 \pm 2.78 \times \frac{1.817}{\sqrt{5}} = 39.6 \pm 2.26 = [37.34,\ 41.86].
   $$

3. **补充演练——求 $\sigma_2^2$ 的 $95\%$ 置信区间**：$\mu_2$ 未知，用枢轴量 $\dfrac{4S_Y^2}{\sigma_2^2}\sim \chi^2_4$，注意分子 $(n-1)s_Y^2 = 13.2$，大分位数在左端点分母：

   $$
   \left[\frac{13.2}{\chi^2_{4,0.025}},\ \frac{13.2}{\chi^2_{4,0.975}}\right] = \left[\frac{13.2}{11.143},\ \frac{13.2}{0.484}\right] \approx [1.18,\ 27.27].
   $$

   （可见小样本 $n=5$ 下，方差的置信区间极宽且严重向右偏斜。）

!!! warning "易错点"
    - **先查 $\sigma^2$ 已知还是未知**：已知用 $z$，未知用 $t_{n-1}$。
    - **求 $\sigma^2$ 区间别搞错自由度**：$\mu$ 已知用 $\chi^2_n$ 且分子是 $\sum(X_i-\mu)^2$；$\mu$ 未知用 $\chi^2_{n-1}$ 且分子是 $(n-1)S^2$。
    - **方差区间端点别写反**：永远检查左端点分母 > 右端点分母，保证算出的左端点 < 右端点。

---

## 题型 2：两个正态总体的区间（均值差与方差比）

设两个**相互独立**的正态样本：

$$
X_1,\dots,X_m \overset{\text{i.i.d.}}{\sim} N(\mu_1,\sigma_1^2), \qquad Y_1,\dots,Y_n \overset{\text{i.i.d.}}{\sim} N(\mu_2,\sigma_2^2).
$$

### 三个枢轴量怎么自己造出来？

#### 情形 (1)：均值差 $\mu_1-\mu_2$，$\sigma_1^2,\sigma_2^2$ 均已知（用 $z$ 分布）

样本均值差 $D = \bar X - \bar Y$ 是两个独立正态变量的线性组合，仍服从正态分布：
- 期望：$E(\bar X - \bar Y) = \mu_1 - \mu_2$；
- 方差（**独立随机变量相减，方差相加！**）：$\mathrm{Var}(\bar X - \bar Y) = \mathrm{Var}(\bar X) + \mathrm{Var}(\bar Y) = \dfrac{\sigma_1^2}{m} + \dfrac{\sigma_2^2}{n}$。

标准化即得枢轴量：

$$
Z = \frac{(\bar X - \bar Y) - (\mu_1 - \mu_2)}{\sqrt{\dfrac{\sigma_1^2}{m} + \dfrac{\sigma_2^2}{n}}} \sim N(0,1),
$$

反解出 $\mu_1-\mu_2$ 的 $1-\alpha$ 置信区间：

$$
(\bar X - \bar Y) \pm z_{\alpha/2}\sqrt{\frac{\sigma_1^2}{m} + \frac{\sigma_2^2}{n}}.
$$

#### 情形 (2)：均值差 $\mu_1-\mu_2$，$\sigma_1^2 = \sigma_2^2 = \sigma^2$ 但公共 $\sigma^2$ 未知（用 $t_{m+n-2}$ 分布）

此时标准化均值差 $Z = \dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sigma\sqrt{\frac{1}{m}+\frac{1}{n}}} \sim N(0,1)$ 里还留着未知的 $\sigma$，需要找一个与 $Z$ 独立的卡方变量把 $\sigma$ 约掉！

两组样本各自贡献一个独立卡方：

$$
\frac{(m-1)S_X^2}{\sigma^2} \sim \chi^2_{m-1}, \qquad \frac{(n-1)S_Y^2}{\sigma^2} \sim \chi^2_{n-1}.
$$

由卡方分布可加性，把两者的离差平方和拼在一起：

$$
\frac{(m-1)S_X^2 + (n-1)S_Y^2}{\sigma^2} \sim \chi^2_{m+n-2}.
$$

定义**合并样本方差（pooled sample variance）** $S_w^2 = \dfrac{(m-1)S_X^2 + (n-1)S_Y^2}{m+n-2}$（它不是 $(S_X^2+S_Y^2)/2$，而是按自由度加权平均！），于是 $\dfrac{(m+n-2)S_w^2}{\sigma^2} \sim \chi^2_{m+n-2}$ 且与 $Z$ 独立。按 $t$ 分布定义相除，公共 $\sigma$ 完美消去：

$$
T = \frac{\frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sigma\sqrt{1/m+1/n}}}{\sqrt{\frac{(m+n-2)S_w^2/\sigma^2}{m+n-2}}} = \frac{(\bar X - \bar Y) - (\mu_1 - \mu_2)}{S_w\sqrt{\dfrac{1}{m}+\dfrac{1}{n}}} \sim t_{m+n-2}.
$$

反解即得 $\mu_1-\mu_2$ 的 $1-\alpha$ 置信区间：

$$
(\bar X - \bar Y) \pm t_{m+n-2,\alpha/2}\, S_w\sqrt{\frac{1}{m}+\frac{1}{n}}.
$$

#### 情形 (3)：方差比 $\sigma_1^2/\sigma_2^2$，$\mu_1,\mu_2$ 未知（用 $F_{m-1,n-1}$ 分布）

这次**不再要求方差相等**。两组样本有独立卡方 $\dfrac{(m-1)S_X^2}{\sigma_1^2}\sim\chi^2_{m-1}$ 与 $\dfrac{(n-1)S_Y^2}{\sigma_2^2}\sim\chi^2_{n-1}$。由 $F$ 分布定义（两个独立卡方各自除以自由度再相除）：

$$
F = \frac{\frac{(m-1)S_X^2/\sigma_1^2}{m-1}}{\frac{(n-1)S_Y^2/\sigma_2^2}{n-1}} = \frac{S_X^2/\sigma_1^2}{S_Y^2/\sigma_2^2} = \frac{S_X^2/S_Y^2}{\sigma_1^2/\sigma_2^2} \sim F_{m-1,n-1}.
$$

记 $R = S_X^2/S_Y^2$，$\rho = \sigma_1^2/\sigma_2^2$，$a = F_{m-1,n-1,1-\alpha/2}$，$b = F_{m-1,n-1,\alpha/2}$（$0<a<b$）。与单样本方差完全相同的取倒数步骤：

$$
a \le \frac{R}{\rho} \le b \iff \frac{R}{b} \le \rho \le \frac{R}{a}.
$$

于是 $\sigma_1^2/\sigma_2^2$ 的 $1-\alpha$ 置信区间为：

$$
\left[\frac{S_X^2/S_Y^2}{F_{m-1,n-1,\alpha/2}},\ \frac{S_X^2/S_Y^2}{F_{m-1,n-1,1-\alpha/2}}\right].
$$

若题目问标准差之比 $\sigma_1/\sigma_2$ 的区间，把左右端点直接开根号即可。

**两正态总体 3 种情形小结**：

| 求什么 | 条件 | 枢轴量与分布 | $1-\alpha$ 置信区间 |
|---|---|---|---|
| $\mu_1-\mu_2$ | $\sigma_1^2,\sigma_2^2$ 已知 | $\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{\sigma_1^2/m+\sigma_2^2/n}}\sim N(0,1)$ | $(\bar X-\bar Y)\pm z_{\alpha/2}\sqrt{\dfrac{\sigma_1^2}{m}+\dfrac{\sigma_2^2}{n}}$ |
| $\mu_1-\mu_2$ | $\sigma_1^2=\sigma_2^2$ 未知 | $\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{S_w\sqrt{1/m+1/n}}\sim t_{m+n-2}$ | $(\bar X-\bar Y)\pm t_{m+n-2,\alpha/2}\,S_w\sqrt{\dfrac{1}{m}+\dfrac{1}{n}}$ |
| $\sigma_1^2/\sigma_2^2$ | $\mu_1,\mu_2$ 未知 | $\dfrac{S_X^2/S_Y^2}{\sigma_1^2/\sigma_2^2}\sim F_{m-1,n-1}$ | $\left[\dfrac{S_X^2/S_Y^2}{F_{m-1,n-1,\alpha/2}},\ \dfrac{S_X^2/S_Y^2}{F_{m-1,n-1,1-\alpha/2}}\right]$ |

### 例 1：期末卷 1(v)（两样本合并方差 $t$ 区间）

> 接题型 1 例 2（$Y$ 组 $n=5$：$38,39,41,42,38$，$\bar y=39.6, s_Y^2=3.3$）。另有一独立正态样本 $X$（$m=6$）：$35,40,41,37,38,41$。求 $\mu_1-\mu_2$ 的 $95\%$ 置信区间。（附表给定 $t_{9,0.025}=2.26$）

**解**：
（注：题干未直接声称方差相等；在期末卷 1(iv) 中先做了方差齐性 $F$ 检验且未拒绝 $\sigma_1^2=\sigma_2^2$，见 [Topic5-做题版](Topic5-做题版.md)，本题按课程设定的共同方差前提继续求解。严谨地说，“不拒绝 $H_0$”并不证明方差严格相等，且“先检验再选区间”的两阶段流程不自动保持精确 $95\%$ 覆盖率。）
1. 算 $X$ 组均值与样本方差：

   $$
   \bar x = \frac{35+40+41+37+38+41}{6} = \frac{232}{6} \approx 38.667,
   $$

   $$
   \sum_{i=1}^6 (x_i-\bar x)^2 = 29.333, \qquad s_X^2 = \frac{29.333}{5} \approx 5.867.
   $$

2. 算合并样本方差 $S_w^2$（自由度 $m+n-2 = 6+5-2 = 9$）：

   $$
   S_w^2 = \frac{(6-1)\times 5.867 + (5-1)\times 3.3}{6+5-2} = \frac{29.333 + 13.2}{9} = \frac{42.533}{9} \approx 4.726, \quad S_w \approx 2.174.
   $$

3. 算标准误与 $95\%$ 置信区间：

   $$
   S_w\sqrt{\frac{1}{6}+\frac{1}{5}} = 2.174 \times \sqrt{\frac{11}{30}} \approx 1.316,
   $$

   $$
   (\bar x - \bar y) \pm t_{9,0.025}\times 1.316 = (38.667 - 39.6) \pm 2.26 \times 1.316 = -0.933 \pm 2.974 = [-3.91,\ 2.04].
   $$

   区间包含 $0$，在 $95\%$ 置信水平下没有证据表明两组均值存在差异。

### 例 2：HW7-6(i)–(iii)，Ames 房价（有空调 vs 无空调）

> 数据汇总：
> - 有中央空调组（$X$）：$m=1475$，$\bar x=186246.3$，$s_X=78779.8$；
> - 无中央空调组（$Y$）：$n=123$，$\bar y=101545.6$，$s_Y=31967.8$。
> 样本均值差 $\bar x - \bar y = 84700.7$（保留一位小数约 $84700.8$）。

**(i) 假定公共标准差 $\sigma = 79400$ 已知**（用情形 1 的 $z$ 区间）：

$$
84700.8 \pm 1.96 \times 79400\sqrt{\frac{1}{1475}+\frac{1}{123}} = 84700.8 \pm 14605.5 = [70095,\ 99306].
$$

**(ii) 假定方差相等但未知**（用情形 2 的合并方差 $t$ 区间）：
自由度 $m+n-2 = 1596$，$S_w = \sqrt{\dfrac{1474\times 78779.8^2 + 122\times 31967.8^2}{1596}} \approx 76223.1$，$t_{1596,0.025}\approx 1.961$：

$$
84700.8 \pm 1.961 \times 76223.1\sqrt{\frac{1}{1475}+\frac{1}{123}} = 84700.8 \pm 14031.5 = [70669,\ 98732].
$$

**(iii) 求 $\sigma_1/\sigma_2$ 的 $95\%$ 置信区间**（用情形 3 的 $F$ 区间）：
先算方差比 $s_X^2/s_Y^2 = 78779.8^2 / 31967.8^2 \approx 6.073$；查 $F_{1474,122,0.025}=1.319$，$F_{1474,122,0.975}=0.781$：

$$
\frac{\sigma_1^2}{\sigma_2^2} \in \left[\frac{6.073}{1.319},\ \frac{6.073}{0.781}\right] = [4.60,\ 7.78]
\quad\Longrightarrow\quad
\frac{\sigma_1}{\sigma_2} \in [\sqrt{4.60},\ \sqrt{7.78}] = [2.15,\ 2.79].
$$

**解读**：区间 $[4.60, 7.78]$ 远远不包含 $1$，说明有空调组的房价波动远大于无空调组，因此 (ii) 的“方差相等”前提并不合理——下一阶段题型 6 例 2 会展示方差不等时的大样本正确做法。

!!! warning "易错点"
    - **$F$ 分位数顺序与互换**：$F_{m-1,n-1}$ 的第一自由度对应分子（$X$ 组），第二自由度对应分母（$Y$ 组）。表里没给下侧分位数时，用 $F_{k_1,k_2,1-\alpha}=1/F_{k_2,k_1,\alpha}$。
    - **切勿乱用合并方差 $S_w$**：只有 $\sigma_1^2=\sigma_2^2$ 时才能用 $S_w$；方差不等且未知时（Behrens–Fisher 问题），需用题型 6 的大样本近似或 Welch $t$ 近似。

---

## 题型 3：非正态分布的精确置信区间

如果总体**不是正态分布**，就不能套 $t/\chi^2/F$ 模板，而是回到枢轴量的原始思路：**先找 $\theta$ 的好统计量 $T$（通常是充分统计量，如 $X_{(1)}, X_{(n)}, \sum X_i$），再通过平移或缩放消去分布中的 $\theta$**。

两大常见模型与枢轴量直觉：
- **位置参数型**（密度形如 $f(x-\theta)$，参数决定整体左右平移）：用 **$T - \theta$**。
- **尺度参数型**（密度形如 $\frac{1}{\theta}f(x/\theta)$，参数决定整体拉伸缩放）：用 **$T / \theta$**（或乘积 $\lambda T$）。

### 例 1：HW7-4 / 期末卷 2（移位指数分布，位置参数型）

> 设 $X_1,\dots,X_n$ i.i.d.，密度 $f(x;\theta) = e^{-(x-\theta)}$（$x > \theta$）。
> (1) 证明 $X_{(1)} - \theta$ 的分布不依赖 $\theta$；
> (2) 构造 $\theta$ 的 $1-\alpha$ 双侧置信区间（以及期末卷 2(ii)：构造 $\theta$ 的 $1-\alpha$ 置信上限）。

**解**：
**(1) 证明 $X_{(1)}-\theta$ 是枢轴量（慢动作推导）**：
对任意 $t > 0$，先算单个样本的尾概率：

$$
P(X_i - \theta > t) = P(X_i > \theta + t) = \int_{\theta+t}^{\infty} e^{-(x-\theta)}\,dx \xlongequal{u=x-\theta} \int_t^{\infty} e^{-u}\,du = e^{-t}.
$$

再利用最小值等价事件 $\{X_{(1)}-\theta > t\} = \{X_1-\theta > t,\dots,X_n-\theta > t\}$ 与 i.i.d. 独立性：

$$
P(X_{(1)}-\theta > t) = \prod_{i=1}^n P(X_i-\theta > t) = \big(e^{-t}\big)^n = e^{-nt}, \qquad t > 0.
$$

因此分布函数 $F(t) = 1 - e^{-nt}$（$t>0$），求导得密度 $f(t) = ne^{-nt}$（$t>0$），即速率为 $n$ 的指数分布。表达式完全不含 $\theta$，故 $X_{(1)}-\theta$ 是合法枢轴量。

**(2) 构造双侧 $1-\alpha$ 置信区间**：
我们要找 $0 \le a < b$ 使 $P(a \le X_{(1)}-\theta \le b) = 1-\alpha$。
因为枢轴量满足平移关系，反解 $a \le X_{(1)}-\theta \le b$ 得：

$$
X_{(1)} - b \le \theta \le X_{(1)} - a,
$$

区间长度就是 $b - a$（反解前后长度完全不变！）。为了让区间长度 $b-a$ 最短，应该把概率质量 $1-\alpha$ 集中在密度最高的地方。由于密度 $ne^{-nt}$ 在 $t\ge 0$ 上严格递减，密度最高处紧贴 $t=0$，因此取 **$a = 0$** 最短！解出 $b$：

$$
P\big(0 \le X_{(1)}-\theta \le b\big) = 1 - e^{-nb} = 1-\alpha \implies e^{-nb} = \alpha \implies b = \frac{\ln(1/\alpha)}{n}.
$$

代入反解结果，得最短 $1-\alpha$ 置信区间：

$$
\left[X_{(1)} - \frac{\ln(1/\alpha)}{n},\ X_{(1)}\right].
$$

（补充对比：如果按常规等尾法左右各切 $\alpha/2$，令 $1-e^{-na}=\alpha/2$、$e^{-nb}=\alpha/2$，会得到 $\left[X_{(1)}-\frac{\ln(2/\alpha)}{n},\ X_{(1)}-\frac{\ln(1/(1-\alpha/2))}{n}\right]$，它同样满足精确 $1-\alpha$ 覆盖率，只是比从 $0$ 开始的区间更长。）

**(2) 期末卷 2(ii) 变式：求 $\theta$ 的 $1-\alpha$ 置信上限**：
目标是要找统计量 $\bar\theta$ 使 $P(\theta \le \bar\theta) = 1-\alpha$。因为 $\theta \le X_{(1)} - c \iff X_{(1)} - \theta \ge c$，只需令：

$$
P(X_{(1)} - \theta \ge c) = e^{-nc} = 1-\alpha \implies -nc = \ln(1-\alpha) \implies c = \frac{1}{n}\ln\frac{1}{1-\alpha}.
$$

故 $1-\alpha$ 置信上限为 $\bar\theta = X_{(1)} - \dfrac{1}{n}\ln\dfrac{1}{1-\alpha}$。（检验直觉：由于每个 $X_i > \theta$，天然知道 $\theta < X_{(1)}$，把 $X_{(1)}$ 往左扣掉一点点 $c$ 仍然以 $1-\alpha$ 的概率大于真值 $\theta$。）

### 例 2：课件，$U(0,\theta)$（尺度参数型）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} U(0,\theta)$（$\theta>0$），构造 $\theta$ 的 $1-\alpha$ 置信区间。

**解**：
1. **造枢轴量**：最大值 $X_{(n)}$ 是 $\theta$ 的充分统计量，取缩放变换 $Y = X_{(n)}/\theta$。因为 $0 < X_i < \theta$，必有 $0 < Y < 1$。对 $0 < y \le 1$：

   $$
   P(Y \le y) = P(X_{(n)} \le \theta y) = \prod_{i=1}^n P(X_i \le \theta y) = \left(\frac{\theta y}{\theta}\right)^n = y^n.
   $$

   求导得密度 $f_Y(y) = ny^{n-1}$（$0<y<1$），完全不含 $\theta$，故 $Y$ 是枢轴量。
2. **选枢轴区间并反解**：令 $a \le \dfrac{X_{(n)}}{\theta} \le b$（其中 $0 < a < b \le 1$ 且 $b^n - a^n = 1-\alpha$），取倒数反解 $\theta$：

   $$
   \frac{X_{(n)}}{b} \le \theta \le \frac{X_{(n)}}{a}.
   $$

   先取贴紧右端的 $b = 1$：此时 $1 - a^n = 1-\alpha \implies a = \alpha^{1/n}$，得到简洁区间：

   $$
   \left[X_{(n)},\ \frac{X_{(n)}}{\alpha^{1/n}}\right].
   $$

   （合理性自查：真实上界 $\theta$ 必然 $\ge$ 已观测到的最大值 $X_{(n)}$，左端点刚好从 $X_{(n)}$ 起步。）
3. **补充：为什么 $b=1$ 确实最短？（注意尺度参数不能只看密度单调！）**
   反解后的参数区间长度为 $L = X_{(n)}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$。由约束 $b^n - a^n = 1-\alpha$ 对 $b$ 做隐函数求导，得 $nb^{n-1} - na^{n-1}\dfrac{da}{db} = 0 \implies \dfrac{da}{db} = \dfrac{b^{n-1}}{a^{n-1}}$。于是对 $\dfrac{1}{a}-\dfrac{1}{b}$ 求导：

   $$
   \frac{d}{db}\left(\frac{1}{a}-\frac{1}{b}\right) = -\frac{1}{a^2}\frac{da}{db} + \frac{1}{b^2} = -\frac{b^{n-1}}{a^{n+1}} + \frac{1}{b^2} = \frac{a^{n+1} - b^{n+1}}{a^{n+1}b^2} < 0 \quad (\text{因 } 0<a<b).
   $$

   长度随 $b$ 严格递减，因此在满足固定枢轴端点的区间族中，取最大允许值 $b=1$ 使参数区间最短。

### 例 3：课件，指数分布（灯泡寿命）

> 测试 $5$ 个灯泡的寿命（年）：$2,\ 3,\ 1,\ 3,\ 4$。假设寿命 $X_i \overset{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$，密度 $f(x;\lambda)=\lambda e^{-\lambda x}$（$x>0$）。求 $\lambda$ 及平均寿命 $1/\lambda$ 的 $1-\alpha$ 置信区间。

**解**：
1. **造枢轴量**：若 $X_i \sim \mathrm{Exp}(\lambda)$，则 $2\lambda X_i \sim \mathrm{Exp}(1/2) = \chi^2_2$（见 [Topic2-做题版](Topic2-做题版.md) 题型 3 例 4）。由卡方独立可加性：

   $$
   2\lambda \sum_{i=1}^n X_i \sim \chi^2_{2n}.
   $$

2. **反解 $\lambda$ 的区间**：取 $a = \chi^2_{2n,1-\alpha/2},\ b = \chi^2_{2n,\alpha/2}$，由 $P\big(a \le 2\lambda\sum X_i \le b\big) = 1-\alpha$，直接除以正数 $2\sum X_i$（**这里不用取倒数，不要弄反大小！**）：

   $$
   \lambda \in \left[\frac{\chi^2_{2n,1-\alpha/2}}{2\sum_{i=1}^n X_i},\ \frac{\chi^2_{2n,\alpha/2}}{2\sum_{i=1}^n X_i}\right].
   $$

3. **反解平均寿命 $1/\lambda$ 的区间**：对正数区间两端**取倒数并交换位置**：

   $$
   \frac{1}{\lambda} \in \left[\frac{2\sum_{i=1}^n X_i}{\chi^2_{2n,\alpha/2}},\ \frac{2\sum_{i=1}^n X_i}{\chi^2_{2n,1-\alpha/2}}\right].
   $$

   对本题数据：$n=5$，$2n=10$，$\sum x_i = 2+3+1+3+4 = 13$，$2\sum x_i = 26$。若取 $95\%$ 置信水平（查表 $\chi^2_{10,0.025}=20.483,\ \chi^2_{10,0.975}=3.247$），得 $\lambda \in [0.125,\ 0.788]$，平均寿命 $1/\lambda \in [1.27,\ 8.01]$ 年。

!!! warning "易错点"
    - **先证分布不含 $\theta$**：非正态大题通常第一问就考“证明某量是枢轴量”，必须明确算出其分布函数/密度并指出不含 $\theta$。
    - **别把 $\lambda$ 和 $1/\lambda$ 的分位数弄反**：$\lambda$ 在枢轴量 $2\lambda\sum X_i$ 的**分子**里，小分位数在左；$1/\lambda$ 在**分母**里，取倒数后大分位数在左！

---

## 题型 4：单侧置信限

### 核心直觉：只关心一边风险时，把全部 $\alpha$ 放在一边

实际问题常常只关心单边底线：例如测药效只关心平均起效时间**至多**多长（置信上限），测电池寿命只关心平均续航**至少**多久（置信下限）。

正式定义：
- **$1-\alpha$ 置信上限** $\hat\theta_U$：对一切 $\theta$ 满足 $P_\theta(\theta \le \hat\theta_U) \ge 1-\alpha$（等价区间 $(-\infty, \hat\theta_U]$）；
- **$1-\alpha$ 置信下限** $\hat\theta_L$：对一切 $\theta$ 满足 $P_\theta(\hat\theta_L \le \theta) \ge 1-\alpha$（等价区间 $[\hat\theta_L, +\infty)$）。

因为只需要卡住一边，不必把 $\alpha$ 平分成两个 $\alpha/2$，而是把**全部 $\alpha$ 放在要卡的那一侧**。

### 防错绝招：千万别背正负号，永远从目标事件反推

**例 A：正态均值 $\mu$（$\sigma^2$ 未知）的 $1-\alpha$ 置信上限**
- 目标事件：$\mu \le \text{上限}$。
- 枢轴量 $T = \dfrac{\bar X - \mu}{S/\sqrt{n}} \sim t_{n-1}$ 中，$\mu$ 前面带**负号**，所以“$\mu$ 不超过某值”等价于“$T$ 不低于某值”！
- 要使 $P(T \ge c) = 1-\alpha$，左尾只能留 $\alpha$，由对称性 $c = -t_{n-1,\alpha}$：

  $$
  \frac{\bar X - \mu}{S/\sqrt{n}} \ge -t_{n-1,\alpha}
  \iff \bar X - \mu \ge -t_{n-1,\alpha}\frac{S}{\sqrt{n}}
  \iff \mu \le \bar X + t_{n-1,\alpha}\frac{S}{\sqrt{n}}.
  $$

**例 B：正态方差 $\sigma^2$（$\mu$ 未知）的 $1-\alpha$ 置信上限与下限**
- 令 $Q = (n-1)S^2$，枢轴量 $Q/\sigma^2 \sim \chi^2_{n-1}$ 中，$\sigma^2$ 在**分母**，因此不等号方向与 $Q/\sigma^2$ **相反**：
  - **置信上限**（要 $\sigma^2 \le Q/a$）：等价于 $\dfrac{Q}{\sigma^2} \ge a$。右尾面积要等于 $1-\alpha$，按上侧分位数定义，切点 $a = \chi^2_{n-1,1-\alpha}$（**小分位数**！）。
  - **置信下限**（要 $\sigma^2 \ge Q/b$）：等价于 $\dfrac{Q}{\sigma^2} \le b$。右尾面积等于 $\alpha$，切点 $b = \chi^2_{n-1,\alpha}$（**大分位数**！）。

| 参数 | $1-\alpha$ 置信上限（$\theta \le \hat\theta_U$） | $1-\alpha$ 置信下限（$\hat\theta_L \le \theta$） |
|---|---|---|
| $\mu$（$\sigma$ 已知） | $\bar X + z_\alpha \dfrac{\sigma}{\sqrt{n}}$ | $\bar X - z_\alpha \dfrac{\sigma}{\sqrt{n}}$ |
| $\mu$（$\sigma$ 未知） | $\bar X + t_{n-1,\alpha}\dfrac{S}{\sqrt{n}}$ | $\bar X - t_{n-1,\alpha}\dfrac{S}{\sqrt{n}}$ |
| $\sigma^2$（$\mu$ 未知） | $\dfrac{(n-1)S^2}{\chi^2_{n-1,1-\alpha}}$ | $\dfrac{(n-1)S^2}{\chi^2_{n-1,\alpha}}$ |

!!! note "两个单侧置信限拼成双侧区间"
    若 $\hat\theta_L$ 是 $1-\alpha_1$ 置信下限、$\hat\theta_U$ 是 $1-\alpha_2$ 置信上限（且 $\hat\theta_L \le \hat\theta_U$），则由并集概率上界：

    $$
    P(\hat\theta_L \le \theta \le \hat\theta_U) = 1 - P\big(\{\theta < \hat\theta_L\} \cup \{\theta > \hat\theta_U\}\big) \ge 1 - (\alpha_1 + \alpha_2).
    $$

    当两个失败事件互斥且各自概率恰好等于 $\alpha_1,\alpha_2$（如连续枢轴量法）时，覆盖率恰好等于 $1-(\alpha_1+\alpha_2)$。

具体算例见题型 3 例 1（期末卷 2(ii)）与题型 5 例 1（HW7-3）。

---

## 题型 5：反推所需样本量 $n$

样本量题分为两类：**给定单侧概率条件反推 $n$**（常配卡方表）与**给定区间最大长度反推 $n$**（常配 $z$ 分位数）。

### 例 1：HW7-3（给定置信上限表达式，用卡方表反推 $n$）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$。要使 $\dfrac{\sqrt{\sum_{i=1}^n (X_i-\bar X)^2}}{4}$ 成为 $\sigma$ 的 $95\%$ 置信上限，样本量 $n$ 至少要多大？

**慢动作推导**：
1. **把“$95\%$ 置信上限”翻译成概率不等式**：

   $$
   P\left(\sigma \le \frac{\sqrt{\sum_{i=1}^n(X_i-\bar X)^2}}{4}\right) \ge 0.95.
   $$

2. **变形出标准卡方枢轴量**（两边均非负，先同乘 $4$、再平方、再同除 $\sigma^2$）：

   $$
   \sigma \le \frac{\sqrt{\sum(X_i-\bar X)^2}}{4}
   \iff 16\sigma^2 \le \sum_{i=1}^n (X_i-\bar X)^2
   \iff \frac{\sum_{i=1}^n (X_i-\bar X)^2}{\sigma^2} \ge 16.
   $$

   因为 $\dfrac{\sum_{i=1}^n(X_i-\bar X)^2}{\sigma^2} = \dfrac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$，条件变成：

   $$
   P(\chi^2_{n-1} \ge 16) \ge 0.95.
   $$

3. **转成上侧分位数不等式并查表**：
   回忆 $\chi^2_{n-1, 0.95}$ 是“右边面积恰好为 $0.95$”的点。现在我们要“$16$ 右边的面积 $\ge 0.95$”，说明 $16$ 必须在这个点的**左边或重合**，即：

   $$
   \chi^2_{n-1, 0.95} \ge 16.
   $$

   查卡方分布表（自由度越大，卡方分布整体越往右移，分位数单调增大）：
   - $df = 26$ 时：$\chi^2_{26,0.95} = 15.38 < 16$（不够）；
   - $df = 27$ 时：$\chi^2_{27,0.95} = 16.15 \ge 16$（刚好满足）。

   因此 $n - 1 \ge 27 \implies n \ge 28$，样本量至少为 **$28$**。

### 例 2：HW7-5(iii)（给定区间总长度上限，反推 $n$）

> 设总体方差 $\sigma^2 = 1$ 已知，$\alpha = 0.05$，使用均值置信区间 $\bar X \pm 1.96/\sqrt{n}$。要使区间**总长度**小于 $0.1$，$n$ 至少多大？

**慢动作推导**：
注意区间 $\bar X \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ 的**半宽**是 $z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$，**总长度（全宽）**是它的 $2$ 倍：

$$
L_n = \frac{2 z_{\alpha/2}\,\sigma}{\sqrt{n}} = \frac{2 \times 1.96 \times 1}{\sqrt{n}} = \frac{3.92}{\sqrt{n}}.
$$

解不等式 $L_n < 0.1$：

$$
\frac{3.92}{\sqrt{n}} < 0.1 \iff \sqrt{n} > 39.2 \iff n > 39.2^2 = 1536.64.
$$

样本量必须为整数且严格满足不等式，**向上取整**得 $n \ge 1537$。

!!! warning "易错点"
    - **看清“区间长度”还是“误差限（半宽）”**：总长度 $= 2 \times$ 半宽，漏掉系数 $2$ 会让算出的 $n$ 少 $4$ 倍！
    - **永远向上取整**：无论小数部分多小（哪怕是 $1536.01$），都必须进一取 $1537$。
    - **卡方查表别把 $df$ 当成 $n$**：查出自由度 $df = 27$ 后，别忘了 $df = n-1 \implies n = 28$。

---

## 题型 6：大样本近似置信区间

### 核心直觉：总体不是正态、或者方差未知且不等时怎么办？

前面题型 1–2 的 $t/\chi^2/F$ 区间都依赖**总体正态**假设。当总体分布不是正态（比如 Bernoulli 伯努利、Poisson 泊松、未知连续分布），或者两组正态总体方差不等且未知（Behrens–Fisher 问题）时，小样本往往找不到精确枢轴量。

此时只要样本量 $n$ 较大，就可以使用三步大样本武器（与 [Topic1-做题版](Topic1-做题版.md) 题型 5、[Topic2-做题版](Topic2-做题版.md) 题型 4 一脉相承，**不要求总体服从正态分布**）：
1. **中心极限定理（CLT）**：给出分母含**真实参数**的近似 $N(0,1)$ 量；
2. **大数定律（LLN）+ 连续映射**：证明用样本估计量替换分母中的未知参数后，比值依概率收敛到 $1$；
3. **Slutsky 定理**：两式相乘，得到分母完全已知的**近似枢轴量** $\xrightarrow{d} N(0,1)$，再按 $z$ 区间反解。

### 慢动作示例：Bernoulli 比例 $p$ 的近似区间（含两种写法对比）

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} B(1,p)$（$0<p<1$），样本比例 $\hat p = \bar X$。已知 $E(X_i)=p$，$\mathrm{Var}(X_i)=p(1-p)$。

**第 1 步（CLT）**：

$$
\frac{\sqrt{n}(\hat p - p)}{\sqrt{p(1-p)}} \xrightarrow{d} N(0,1).
$$

到了这里有两条路把 $p$ 解出来：
- **做法 A（标准替换法 / Wald 区间，考场最常用）**：
  由弱大数定律 $\hat p \xrightarrow{P} p$，因 $0<p<1$，函数连续给出 $\sqrt{\dfrac{p(1-p)}{\hat p(1-\hat p)}} \xrightarrow{P} 1$。由 Slutsky 定理相乘：

  $$
  \frac{\sqrt{n}(\hat p - p)}{\sqrt{\hat p(1-\hat p)}} = \underbrace{\frac{\sqrt{n}(\hat p - p)}{\sqrt{p(1-p)}}}_{\xrightarrow{d}\,N(0,1)} \cdot \underbrace{\sqrt{\frac{p(1-p)}{\hat p(1-\hat p)}}}_{\xrightarrow{P}\,1} \xrightarrow{d} N(0,1).
  $$

  把 $-z_{\alpha/2} \le \dfrac{\hat p - p}{\sqrt{\hat p(1-\hat p)/n}} \le z_{\alpha/2}$ 直接反解出 $p$，得：

  $$
  \hat p \pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}.
  $$

- **做法 B（不替换分母，直接解二次不等式 / Wilson 思路）**：
  直接对 $\dfrac{n(\hat p - p)^2}{p(1-p)} \le z_{\alpha/2}^2$ 整理成关于 $p$ 的一元二次不等式并求根。
  *什么时候需要留意做法 A 的局限？* 当 $p$ 很接近 $0$ 或 $1$ 且成功/失败次数很少时（如原讲义例 11：$n=100, \hat p=0.03$），做法 A 会算出负下限 $[-0.34\%, 6.34\%]$（显然比例不能为负），而 $\hat p=0$ 或 $1$ 时做法 A 甚至退化成长度为 $0$ 的单点；此时做法 B（给出约 $[1.03\%, 8.45\%]$）表现远更稳健。

### 常见大样本近似区间一览（推导套路完全一致）

| 情形 | CLT 原始分母 | 相合替换后近似枢轴量 | 近似 $1-\alpha$ 区间 |
|---|---|---|---|
| 一般总体均值 $\mu$（$\sigma^2$ 已知） | $\sigma/\sqrt{n}$ | $\dfrac{\sqrt{n}(\bar X-\mu)}{\sigma}$ | $\bar X \pm z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}}$ |
| 一般总体均值 $\mu$（$\sigma^2$ 未知） | $\sigma/\sqrt{n}$ | $\dfrac{\sqrt{n}(\bar X-\mu)}{S}$ | $\bar X \pm z_{\alpha/2}\dfrac{S}{\sqrt{n}}$ |
| Bernoulli 比例 $p$ | $\sqrt{p(1-p)/n}$ | $\dfrac{\sqrt{n}(\hat p-p)}{\sqrt{\hat p(1-\hat p)}}$ | $\hat p \pm z_{\alpha/2}\sqrt{\dfrac{\hat p(1-\hat p)}{n}}$ |
| Poisson 参数 $\lambda$（均值=方差=$\lambda$） | $\sqrt{\lambda/n}$ | $\dfrac{\sqrt{n}(\bar X-\lambda)}{\sqrt{\bar X}}$ | $\bar X \pm z_{\alpha/2}\sqrt{\dfrac{\bar X}{n}}$ |
| 两独立总体 $\mu_1-\mu_2$（方差不等未知） | $\sqrt{\sigma_1^2/m+\sigma_2^2/n}$ | $\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{S_X^2/m+S_Y^2/n}}$ | $(\bar X-\bar Y) \pm z_{\alpha/2}\sqrt{\dfrac{S_X^2}{m}+\dfrac{S_Y^2}{n}}$ |

### 例 1：HW7-5（大样本均值区间与长度收敛）

> 设总体均值 $\mu$ 未知、方差 $\sigma^2$ 已知，$n$ 较大。
> (i) 构造 $\mu$ 的近似 $1-\alpha$ 置信区间；
> (ii) 若 $n=100, \sigma=1, \alpha=0.05$，写出区间；
> (iii) 求区间长度 $<0.1$ 时的最小样本量（见题型 5 例 2，得 $n\ge 1537$）；
> (iv) 证明区间长度 $L_n$ 依概率收敛到 $0$。

**解**：
- **(i)** 由 CLT，$\dfrac{\sqrt{n}(\bar X-\mu)}{\sigma}\xrightarrow{d} N(0,1)$，故 $P\!\left(\left|\dfrac{\sqrt{n}(\bar X-\mu)}{\sigma}\right|\le z_{\alpha/2}\right)\approx 1-\alpha$，反解得近似置信区间 $\left[\bar X - z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}},\ \bar X + z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}}\right]$。
- **(ii)** 代入 $n=100,\sigma=1,z_{0.025}=1.96$：$\bar X \pm 1.96\times\dfrac{1}{10} = [\bar X - 0.196,\ \bar X + 0.196]$。
- **(iv)** 区间长度 $L_n = \dfrac{2z_{\alpha/2}\sigma}{\sqrt{n}}$ 是非随机的确定数列，且 $\lim_{n\to\infty} L_n = 0$。按依概率收敛定义，对任意 $\varepsilon > 0$，只要 $n > \left(\dfrac{2z_{\alpha/2}\sigma}{\varepsilon}\right)^2$ 就有 $L_n \le \varepsilon$，从而 $P(|L_n - 0| > \varepsilon) = 0 \to 0$，故 $L_n \xrightarrow{P} 0$。

### 例 2：HW7-6(iv)，Ames 房价方差不等的两组（Behrens–Fisher 问题）

接题型 2 例 2（有空调 $m=1475,\ \bar x=186246.3,\ s_X=78779.8$；无空调 $n=123,\ \bar y=101545.6,\ s_Y=31967.8$）。已知两组方差明显不等，不能用合并方差 $S_w$，改用大样本近似区间：

$$
(\bar x - \bar y) \pm 1.96\sqrt{\frac{s_X^2}{m} + \frac{s_Y^2}{n}}
= 84700.8 \pm 1.96\sqrt{\frac{78779.8^2}{1475} + \frac{31967.8^2}{123}}
= 84700.8 \pm 6934.1 = [77767,\ 91635].
$$

**为什么这个区间比题型 2 例 2(ii)（$[70669, 98732]$）短了一半以上？**
因为样本量悬殊（$1475$ vs $123$）：合并方差 $S_w$ 被大样本且高方差的有空调组主导（$S_w\approx 76223$），强行把它“摊”给了只有 $123$ 个样本的无空调组，把 $\frac{1}{123}$ 这一项的方差凭空放大了将近 $6$ 倍！改用各自样本方差后，真实误差估计立刻精准得多。

!!! tip "更精细的 Welch (1938) 近似"
    若 $m,n$ 不算特别大，课件还给出了 **Welch 近似**：仍用同一个统计量 $T_* = \dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{S_X^2/m+S_Y^2/n}}$，但把临界值 $z_{\alpha/2}$ 换成更厚尾的 $t_{\nu,\alpha/2}$，近似自由度为

    $$
    \nu = \frac{\big(S_X^2/m + S_Y^2/n\big)^2}{\dfrac{(S_X^2/m)^2}{m-1} + \dfrac{(S_Y^2/n)^2}{n-1}}.
    $$

    当 $m,n$ 都很大时，$\nu$ 很大，Welch 结果与 $z$ 近似几乎重合。

---

## 题型 7：置信域（同时估计两个参数）

**题目长这样**："Construct a 95% confidence region for $(\mu_1,\mu_2)$" 或 "$(\mu,\sigma^2)$"。

### 核心直觉：为什么不能把两个 $95\%$ 区间直接拼起来？

设事件 $A = \{\theta_1 \in I_1\}$，$B = \{\theta_2 \in I_2\}$。如果直接让 $P(A)=0.95$ 且 $P(B)=0.95$，那么两者**同时盖住真值**的概率 $P(A\cap B)$ 会变小：
- 如果 $A,B$ 独立：$P(A\cap B) = 0.95 \times 0.95 = 0.9025 < 0.95$；
- 如果 $A,B$ 不独立：最坏情况下 $P(A\cap B) \ge 1 - 0.05 - 0.05 = 0.90 < 0.95$。

因此，要让**联合覆盖率**达到 $1-\alpha$，必须把**每个单独区间的置信水平调高**（单侧尾巴收窄、单个区间略微拉宽）。具体分两种情形：

### 两种校正的慢动作推导

1. **两个事件相互独立 $\implies$ Šidák 校正（精确 $1-\alpha$）**
   设每个区间的覆盖率都是 $1-2\gamma$（每侧尾巴面积为 $\gamma$）。利用独立性：

   $$
   P(A\cap B) = P(A)P(B) = (1-2\gamma)^2 = 1-\alpha
   \implies 1-2\gamma = \sqrt{1-\alpha}
   \implies \gamma = \frac{1-\sqrt{1-\alpha}}{2}.
   $$

   当 $\alpha = 0.05$ 时，$\sqrt{0.95}\approx 0.97468$，故每侧尾巴 **$\gamma \approx 0.01266$**（每个区间单独做 $97.47\%$ 置信区间）。
2. **两个事件不独立（或不确定是否独立） $\implies$ Bonferroni 校正（至少 $1-\alpha$）**
   不用独立性，直接用德摩根律和概率次可加性：

   $$
   P(A\cap B) = 1 - P(A^c \cup B^c) \ge 1 - P(A^c) - P(B^c).
   $$

   令每个区间失败概率 $P(A^c) = P(B^c) = \alpha/2$（即每个区间水平为 $1-\alpha/2$，每侧尾巴 **$\alpha/4$**），就保证 $P(A\cap B) \ge 1-\alpha$。
   当 $\alpha = 0.05$ 时，每侧尾巴为 **$0.0125$**（每个区间单独做 $97.5\%$ 置信区间，比 Šidák 略宽一点、更保守）。

### 例 1：期末卷 1(ii)（两独立总体均值 $(\mu_1,\mu_2)$ 的 $95\%$ 置信域）

> 沿用题型 2 例 1 的两组独立正态样本：
> - $X$ 组（$m=6$）：$\bar x = 38.67,\ s_X = 2.422$；
> - $Y$ 组（$n=5$）：$\bar y = 39.6,\ s_Y = 1.817$。
> 求 $(\mu_1,\mu_2)$ 的 $95\%$ 置信域。（附表给定 $t_{5,0.01266}=3.15,\ t_{4,0.01266}=3.48$）

**解**：
两组样本相互独立，采用 **Šidák 校正**：每侧尾巴 $\gamma = \dfrac{1-\sqrt{0.95}}{2} \approx 0.01266$。
- $\mu_1$ 的 $\sqrt{0.95}$ 区间：

  $$
  \bar x \pm t_{5,0.01266}\frac{s_X}{\sqrt{6}} = 38.67 \pm 3.15 \times \frac{2.422}{\sqrt{6}} = 38.67 \pm 3.11 = [35.55,\ 41.78].
  $$

- $\mu_2$ 的 $\sqrt{0.95}$ 区间：

  $$
  \bar y \pm t_{4,0.01266}\frac{s_Y}{\sqrt{5}} = 39.6 \pm 3.48 \times \frac{1.817}{\sqrt{5}} = 39.6 \pm 2.83 = [36.77,\ 42.43].
  $$

因此 $(\mu_1,\mu_2)$ 的精确 $95\%$ 置信域为矩形 $[35.55,\ 41.78] \times [36.77,\ 42.43]$。
（注：若附表同时给了 $t_{\cdot,0.0125}$，用它做的是 Bonferroni 版本，得到略大的矩形，保证覆盖率“至少 $95\%$”，同样正确；独立情形下 Šidák 更精确紧凑。）

### 例 2：课件，单正态总体 $(\mu,\sigma^2)$ 的联合置信域（不是矩形！）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$（参数均未知），构造 $(\mu,\sigma^2)$ 的精确 $1-\alpha$ 联合置信域。

**关键洞察**：为什么这里能用 $\sqrt{1-\alpha}$ 的独立乘法技巧？
虽然 $\mu$ 和 $\sigma^2$ 来自**同一批样本**，但正态样本有一个独特神技（见 [Topic2-做题版](Topic2-做题版.md)）：$\bar X$ 与 $S^2$ **相互独立**！因此下面两个枢轴量完全独立：

$$
Z = \frac{\sqrt{n}(\bar X-\mu)}{\sigma} \sim N(0,1), \qquad Q = \frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}.
$$

取 $\gamma = \dfrac{1-\sqrt{1-\alpha}}{2}$，令 $c = z_\gamma$，$a = \chi^2_{n-1,1-\gamma}$，$b = \chi^2_{n-1,\gamma}$，则：

$$
P\left(\left|\frac{\sqrt{n}(\bar X-\mu)}{\sigma}\right| \le c\ \text{且}\ a \le \frac{(n-1)S^2}{\sigma^2} \le b\right) = \sqrt{1-\alpha}\cdot\sqrt{1-\alpha} = 1-\alpha.
$$

把第一个不等式两边平方去根号，第二个不等式取倒数，即得联合置信域：

$$
\left\{(\mu,\sigma^2):\ (\mu-\bar X)^2 \le \frac{c^2}{n}\sigma^2,\quad \frac{(n-1)S^2}{b} \le \sigma^2 \le \frac{(n-1)S^2}{a}\right\}.
$$

**几何形状**：因为第一个不等式同时含有 $\mu$ 和 $\sigma^2$（$\sigma^2 \ge \frac{n}{c^2}(\mu-\bar X)^2$），它在 $(\mu,\sigma^2)$ 平面上不是矩形，而是**一条开口向上的抛物线内部与两条水平线围成的梯形曲边区域**！

!!! warning "易错点"
    - **看清两个区间是否独立**：两组独立样本、或单正态样本里的 $(\bar X, S^2)$ 满足独立性，优先用 Šidák（$\gamma=\frac{1-\sqrt{1-\alpha}}{2}$）；同一批对象的两个相关变量（如身高和体重，二元正态 $\rho\ne 0$）**不独立**，必须用 Bonferroni（每侧 $\alpha/4$）。
    - **单正态 $(\mu,\sigma^2)$ 置信域用 $z_\gamma$ 而非 $t_\gamma$**：因为我们把 $\sigma^2$ 当作联合坐标保留在不等式里，用的是 $Z=\sqrt{n}(\bar X-\mu)/\sigma$（它与 $S^2$ 独立），而不是 $T=\sqrt{n}(\bar X-\mu)/S$（$T$ 与 $S^2$ 不独立！）。

---

## 题型 8：UMVUE + 置信区间综合题（HW7-2）

> 设 $X_1,\dots,X_m \overset{\text{i.i.d.}}{\sim} N(a,\sigma_1^2)$，$Y_1,\dots,Y_n \overset{\text{i.i.d.}}{\sim} N(a,\sigma_2^2)$，两组独立，公共均值 $a$ 未知，方差 $\sigma_1^2,\sigma_2^2$ 均已知。
> (1) 求 $a$ 的 UMVUE；
> (2) 基于该 UMVUE 构造 $a$ 的 $1-\alpha$ 置信区间。

**解**：
**(1) 逆方差加权的 UMVUE**（推导见 [Topic3-做题版](Topic3-做题版.md) 题型 10 例 7）：
因为 $\mathrm{Var}(\bar X)=\sigma_1^2/m$、$\mathrm{Var}(\bar Y)=\sigma_2^2/n$，按各自方差倒数（即精确度 $m/\sigma_1^2$ 与 $n/\sigma_2^2$）加权：

$$
\hat a = \frac{\dfrac{m}{\sigma_1^2}\bar X + \dfrac{n}{\sigma_2^2}\bar Y}{\dfrac{m}{\sigma_1^2} + \dfrac{n}{\sigma_2^2}}.
$$

**(2) 慢动作求 $\hat a$ 的分布并构造区间**：
$\hat a$ 是两个独立正态变量 $\bar X,\bar Y$ 的线性组合，因此仍服从正态分布。
- **期望**（权重之和为 $1$）：$E(\hat a) = a$。
- **方差**（独立线性组合系数平方乘各自方差）：记分母 $W = \dfrac{m}{\sigma_1^2} + \dfrac{n}{\sigma_2^2}$，则

  $$
  \mathrm{Var}(\hat a)
  = \frac{\left(\dfrac{m}{\sigma_1^2}\right)^2 \cdot \dfrac{\sigma_1^2}{m} + \left(\dfrac{n}{\sigma_2^2}\right)^2 \cdot \dfrac{\sigma_2^2}{n}}{W^2}
  = \frac{\dfrac{m}{\sigma_1^2} + \dfrac{n}{\sigma_2^2}}{W^2}
  = \frac{W}{W^2}
  = \frac{1}{\dfrac{m}{\sigma_1^2} + \dfrac{n}{\sigma_2^2}}.
  $$

于是 $\hat a \sim N\!\left(a,\ \dfrac{1}{m/\sigma_1^2 + n/\sigma_2^2}\right)$，标准差为 $\dfrac{1}{\sqrt{m/\sigma_1^2 + n/\sigma_2^2}}$。构造标准正态枢轴量：

$$
Z = (\hat a - a)\sqrt{\frac{m}{\sigma_1^2} + \frac{n}{\sigma_2^2}} \sim N(0,1),
$$

反解即得 $a$ 的 $1-\alpha$ 置信区间：

$$
\hat a \pm \frac{z_{\alpha/2}}{\sqrt{\dfrac{m}{\sigma_1^2} + \dfrac{n}{\sigma_2^2}}}.
$$

（变形提示：若题目改成 $X_i \sim N(a+c,\sigma_1^2)$ 且 $c$ 已知，只需把 $X_i' = X_i - c$ 当成新的 $X$ 样本，其余步骤一字不差。）

---

# 全章总复盘：考场选型、题型总览与自测

学完全部 8 个题型后，现在可以把整章串成一张考场速查地图。

## 1. 考场 4 步选型决策树

拿到一道置信区间/置信域题，按顺序问自己 4 个问题：

1. **问单个参数，还是同时估计两个参数？**
   - 同时估计两个参数（置信域）：独立（两组独立样本，或单正态的 $\bar X$ 与 $S^2$）用 **Šidák**（$\gamma=\frac{1-\sqrt{1-\alpha}}{2}$）；不独立用 **Bonferroni**（每侧 $\alpha/4$） → **题型 7**。
2. **只卡一边（置信上限 / 置信下限），还是双侧区间？**
   - 单侧置信限：全部 $\alpha$ 放一边，先写目标事件再反解 → **题型 4**；若给概率/长度条件反推 $n$ → **题型 5**。
3. **总体已知是正态分布吗？**
   - **单正态**：$\mu$（$\sigma$ 已知用 $z$，未知用 $t_{n-1}$）；$\sigma^2$（$\mu$ 已知用 $\chi^2_n$，未知用 $\chi^2_{n-1}$） → **题型 1**。
   - **双独立正态**：$\mu_1-\mu_2$（方差已知用 $z$；方差相等未知用 $S_w$ 和 $t_{m+n-2}$；方差不等未知转大样本或 Welch）；$\sigma_1^2/\sigma_2^2$ 用 $F_{m-1,n-1}$ → **题型 2**。
4. **总体不是正态（或分布未知）？**
   - **小样本且给定具体非正态密度**（移位指数、$U(0,\theta)$、指数分布等）：从充分统计量造平移/缩放精确枢轴量 → **题型 3**。
   - **大样本**（比例 $p$、Poisson $\lambda$、一般总体均值、方差不等两均值差）：CLT + LLN + Slutsky → **题型 6**。

## 2. 全章 8 大题型速认表

| 题型 | 一句话识别 | 对应作业 / 考题 |
|---|---|---|
| 1 单个正态总体的区间 | $\mu$（$z/t$）、$\sigma^2$（$\chi^2_n/\chi^2_{n-1}$）四种情形 | HW7-1，期末卷 1(i) |
| 2 两个正态总体 | 均值差用 $z$ 或合并方差 $t$，方差比用 $F$ | HW7-6(i)–(iii)，期末卷 1(v) |
| 3 非正态的精确区间 | 从 $X_{(1)}, X_{(n)}, \sum X_i$ 造平移或缩放枢轴量 | HW7-4，期末卷 2，课件 |
| 4 单侧置信限 | 只卡一边，先写事件再反解，用 $\alpha$ 不用 $\alpha/2$ | HW7-3，期末卷 2(ii) |
| 5 求样本量 | 由概率不等式（查卡方表）或区间长度反推 $n$，向上取整 | HW7-3，HW7-5(iii) |
| 6 大样本近似区间 | CLT + LLN + Slutsky（不要求总体正态）；Behrens–Fisher | HW7-5，HW7-6(iv) |
| 7 置信域 | 独立用 Šidák（$\sqrt{1-\alpha}$），不独立用 Bonferroni（$1-\alpha/2$） | 期末卷 1(ii)，课件 |
| 8 UMVUE + 区间 | 先求逆方差加权 UMVUE，再标准化造枢轴量 | HW7-2 |

## 3. 四大经典正态枢轴量分布对照表

| 分布 | 典型场景 | 枢轴量 $G$ | 分布 / 自由度 | 等尾双侧切点 |
|---|---|---|---|---|
| $z$ | $\mu$（$\sigma^2$ 已知或大样本） | $\dfrac{\bar X-\mu}{\sigma/\sqrt{n}}$ | $N(0,1)$ | $\pm z_{\alpha/2}$ |
| $t$ | $\mu$（$\sigma^2$ 未知） | $\dfrac{\bar X-\mu}{S/\sqrt{n}}$ | $t_{n-1}$ | $\pm t_{n-1,\alpha/2}$ |
| $\chi^2$ | $\sigma^2$（$\mu$ 未知） | $\dfrac{(n-1)S^2}{\sigma^2}$ | $\chi^2_{n-1}$ | $\chi^2_{n-1,1-\alpha/2}$ 和 $\chi^2_{n-1,\alpha/2}$ |
| $F$ | $\sigma_1^2/\sigma_2^2$（$\mu_1,\mu_2$ 未知） | $\dfrac{S_X^2/S_Y^2}{\sigma_1^2/\sigma_2^2}$ | $F_{m-1,n-1}$ | $F_{m-1,n-1,1-\alpha/2}$ 和 $F_{m-1,n-1,\alpha/2}$ |

## 4. 合上讲义试一试：5 道高频自测

1. 为什么正态方差 $\sigma^2$ 的双侧置信区间里，较大的分位数 $\chi^2_{n-1,\alpha/2}$ 出现在**左端点**分母？如果改求 $\sigma^2$ 的 $1-\alpha$ **置信上限**，分母应该放 $\chi^2_{n-1,\alpha}$ 还是 $\chi^2_{n-1,1-\alpha}$？
2. 若 $X_i \overset{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$，怎样用 $2\lambda\sum X_i \sim \chi^2_{2n}$ 推出 $\lambda$ 的双侧区间？平均寿命 $1/\lambda$ 的区间怎么变？
3. 给两个独立参数各造一个 $95\%$ 置信区间，拼成的矩形还是 $95\%$ 置信域吗？如果两个参数来自同一批人的身高和体重（相关），应该用 Šidák 还是 Bonferroni？
4. 为什么单个正态总体 $(\mu,\sigma^2)$ 的联合置信域不是矩形，而且其中 $\mu$ 的不等式用 $z_\gamma$ 而不是 $t_{n-1,\gamma}$？
5. 用大样本近似构造 Bernoulli 比例 $p$ 的区间时，只写 CLT 一步为什么不够？$\hat p = 0$ 时 Wald 区间会出现什么问题？

??? tip "推导提示与核对"
    1. 设 $a=\chi^2_{n-1,1-\alpha/2} < b=\chi^2_{n-1,\alpha/2}$，由 $a\le (n-1)S^2/\sigma^2 \le b$ 取倒数后不等号反向，得 $(n-1)S^2/b \le \sigma^2 \le (n-1)S^2/a$，所以大分位数 $b$ 在左端点分母。求置信上限要 $P(\sigma^2 \le (n-1)S^2/a)=1-\alpha \iff P((n-1)S^2/\sigma^2 \ge a)=1-\alpha$，故 $a=\chi^2_{n-1,1-\alpha}$（小分位数）。
    2. $a \le 2\lambda\sum X_i \le b \implies \lambda \in \left[\frac{a}{2\sum X_i},\ \frac{b}{2\sum X_i}\right]$（其中 $a=\chi^2_{2n,1-\alpha/2},\ b=\chi^2_{2n,\alpha/2}$）。平均寿命 $1/\lambda$ 为正数取倒数，上下限交换得 $\left[\frac{2\sum X_i}{b},\ \frac{2\sum X_i}{a}\right]$。
    3. 不是，独立时同时覆盖率降为 $0.95^2 = 0.9025$；要达到精确 $95\%$ 需用 Šidák（每个区间取 $\sqrt{0.95}$）。身高和体重不独立，不能乘概率，必须用 Bonferroni（每个区间取 $1-\alpha/2 = 0.975$，保证至少 $95\%$）。
    4. 因为构造时使用了相互独立的两个枢轴量 $Z=\sqrt{n}(\bar X-\mu)/\sigma$（服从 $N(0,1)$）和 $(n-1)S^2/\sigma^2$；如果改用 $T=\sqrt{n}(\bar X-\mu)/S$，它和 $S^2$ 不独立，无法直接乘概率。而 $|Z|\le z_\gamma$ 化简为 $(\mu-\bar X)^2 \le \frac{z_\gamma^2}{n}\sigma^2$，边界是抛物线而非竖直线，因此不是矩形。
    5. CLT 给出的是分母含未知真值 $\sqrt{p(1-p)}$ 的渐近正态，必须补上弱大数定律（$\hat p\xrightarrow{P} p$）与 Slutsky 定理才能合法把分母换成 $\sqrt{\hat p(1-\hat p)}$。当 $\hat p=0$ 时，Wald 区间退化为 $[0,0]$，覆盖率彻底崩塌，此时应解二次不等式（Wilson 区间）或用精确二项区间。

## 5. 概念题速记

- **随机区间 vs 观测区间**：抽样前 $[L(\boldsymbol X),U(\boldsymbol X)]$ 是随机区间，覆盖真值概率 $\ge 1-\alpha$；代入数据算出具体数值区间（如 $[2.05,3.07]$）后，$\mu$ 在里面要么对要么错，不能说“$\mu$ 落在这个数区间里的概率是 $95\%$”。
- **频率解释**：反复独立抽样并用同一规则构造区间，长期来看约有 $95\%$ 的区间会盖住真值 $\theta$。
- **置信水平 vs 置信系数**：若 $\inf_\theta P_\theta(\theta\in [L,U]) \ge 1-\alpha$，称 $1-\alpha$ 为置信水平；下确界本身称为置信系数。连续枢轴量法得到的区间两者相等。
- **Neyman 原则**：可靠度（覆盖概率）和精度（期望长度）相互冲突；先保证可靠度 $\ge 1-\alpha$，再在其中追求长度最短。
- **枢轴量不唯一**：同一参数可构造不同枢轴量，所得区间长度可能不同（如 $\sigma^2$ 已知时仍可用 $t$ 枢轴量，但比 $z$ 区间平均更长）。
- **最短区间与单调性**：对位置枢轴量 $T-\theta$，反解不改变长度，单峰对称取对称、严格递减取从 $0$ 开始；对尺度枢轴量 $T/\theta$，反解涉及倒数，必须直接对**反解后的参数区间长度**求极值。
- **样本量与置信水平对长度的影响**：长度 $\propto 1/\sqrt{n}$（样本量增至 $4$ 倍，长度减半）；提高置信水平（$\alpha$ 变小），分位数变大，区间变长。
- **Šidák vs Bonferroni**：Šidák 需要事件独立，覆盖率精确等于 $1-\alpha$；Bonferroni 不需要独立，覆盖率至少为 $1-\alpha$，更保守。

---

## 6. 推导后的全章公式检查卡

| 情形 | $1-\alpha$ 置信区间 / 关键公式 |
|---|---|
| $\mu$（正态，$\sigma$ 已知） | $\bar X \pm z_{\alpha/2}\dfrac{\sigma}{\sqrt{n}}$ |
| $\mu$（正态，$\sigma$ 未知） | $\bar X \pm t_{n-1,\alpha/2}\dfrac{S}{\sqrt{n}}$ |
| $\sigma^2$（正态，$\mu$ 未知） | $\left[\dfrac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}},\ \dfrac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}}\right]$ |
| $\sigma^2$（正态，$\mu$ 已知） | $\left[\dfrac{\sum(X_i-\mu)^2}{\chi^2_{n,\alpha/2}},\ \dfrac{\sum(X_i-\mu)^2}{\chi^2_{n,1-\alpha/2}}\right]$ |
| $\mu_1-\mu_2$（方差已知） | $(\bar X-\bar Y) \pm z_{\alpha/2}\sqrt{\dfrac{\sigma_1^2}{m}+\dfrac{\sigma_2^2}{n}}$ |
| $\mu_1-\mu_2$（方差相等未知） | $(\bar X-\bar Y) \pm t_{m+n-2,\alpha/2}\,S_w\sqrt{\dfrac{1}{m}+\dfrac{1}{n}}$，$S_w^2=\dfrac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}$ |
| $\mu_1-\mu_2$（方差不等大样本） | $(\bar X-\bar Y) \pm z_{\alpha/2}\sqrt{\dfrac{S_X^2}{m}+\dfrac{S_Y^2}{n}}$（小样本用 Welch $t_\nu$） |
| $\sigma_1^2/\sigma_2^2$（正态） | $\left[\dfrac{S_X^2/S_Y^2}{F_{m-1,n-1,\alpha/2}},\ \dfrac{S_X^2/S_Y^2}{F_{m-1,n-1,1-\alpha/2}}\right]$ |
| 移位指数 $e^{-(x-\theta)}$ | $X_{(1)}-\theta\sim\mathrm{Exp}(n)$；最短双侧 $\left[X_{(1)}-\dfrac{\ln(1/\alpha)}{n},\ X_{(1)}\right]$ |
| $U(0,\theta)$ | $X_{(n)}/\theta$ 密度 $ny^{n-1}$；最短双侧 $\left[X_{(n)},\ \dfrac{X_{(n)}}{\alpha^{1/n}}\right]$ |
| 指数分布 $\lambda e^{-\lambda x}$ | $2\lambda\sum X_i\sim\chi^2_{2n}$；$\lambda\in\left[\dfrac{\chi^2_{2n,1-\alpha/2}}{2\sum X_i},\ \dfrac{\chi^2_{2n,\alpha/2}}{2\sum X_i}\right]$ |
| 大样本比例 $p$ / Poisson $\lambda$ | $\hat p \pm z_{\alpha/2}\sqrt{\dfrac{\hat p(1-\hat p)}{n}}$；$\bar X \pm z_{\alpha/2}\sqrt{\dfrac{\bar X}{n}}$ |
| Šidák / Bonferroni 每侧尾巴 | Šidák（独立）：$\gamma=\dfrac{1-\sqrt{1-\alpha}}{2}$；Bonferroni（一般）：$\dfrac{\alpha}{4}$ |
| $F$ 分位数互换 | $F_{k_1,k_2,1-\alpha} = \dfrac{1}{F_{k_2,k_1,\alpha}}$ |
