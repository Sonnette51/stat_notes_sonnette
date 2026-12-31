---
title: Topic 5 做题版：参数假设检验
tags:
  - 数理统计
  - 做题版
  - 假设检验
  - 似然比检验
  - UMP检验
aliases:
  - Topic5做题版
  - 参数检验做题版
---

# Topic 5 做题版：参数假设检验

## 先从这里开始：为什么“小概率事件”能用来检验一个假设？

假设某厂家声称每包零食平均重 $18$ 盎司。我们随机抽测了 $100$ 包，算出来平均只有 $15.7$ 盎司。这时候摆在面前的只有两种解释：
- **解释一（原假设 $H_0$ 成立）**：厂家没撒谎，真实均值确实是 $18$ 盎司，只是我们这批运气特别背，碰巧抽到了偏轻的 $100$ 包；
- **解释二（备择假设 $H_1$ 成立）**：厂家在缺斤少两，真实均值根本不是 $18$ 盎司。

**假设检验的核心逻辑就是“带概率刻度的反证法”**：先假定 $H_0$ 为真，把那些“在 $H_0$ 下极难发生”的样本结果圈出来作为**拒绝域 $R$**，使 $H_0$ 为真时误入 $R$ 的概率被严格控制在 $\alpha$（如 $0.05$ 或 $0.01$）以内。如果手里的样本真的落进了 $R$，说明“仅靠运气碰巧出现”的概率实在太低，我们就有充分统计证据**拒绝 $H_0$**；反之，没落进 $R$ 时只能说“**不拒绝 $H_0$**”（证据不足，绝不等于证明了 $H_0$ 为真）。

!!! important "先明确“参数假设检验”的真正前提"
    **参数检验**的意思是“已知总体属于某个具体分布族”（如正态、二项、泊松、指数、均匀等，**并非只依赖正态假设**！），只是其中某些参数未知；并且本章的大样本 CLT 检验同样不要求总体是正态。只有第二部分的小样本 $t/\chi^2/F$ 检验才依赖总体正态假设。如果连分布族形式都不知道，才转入 [Topic6-做题版](Topic6-做题版.md) 的非参数检验。

!!! note "本章学习路线（按顺序往下读即可，无需提前背总表）"
    本章是期末考试的绝对主力，我们分三部分循序渐进：
    1. **第一部分（搭起底层语言）**：学会把文字题翻译成 $H_0$ 与 $H_1$（题型 1），吃透功效函数、两类错误与定临界值（题型 2），以及不用查临界值就能判断的 $p$ 值（题型 3）。
    2. **第二部分（高频计算大题）**：逐个推导单个正态总体（题型 4）与两个正态总体（题型 5，含成对检验与非标准线性组合），学会按功效要求反推样本量（题型 6），再掌握二项分布精确/随机化检验与大样本检验（题型 7）。
    3. **第三部分（理论构造与对偶收束）**：学会通用构造武器——似然比检验 LRT（题型 8）与最优性武器——Neyman–Pearson 引理及指数族 UMP 检验（题型 9），最后打通假设检验与置信区间的对偶互推（题型 10）。

    全章学完后，章末的**全章总复盘**整理了考场选型决策树、10 大题型速认表、自测题与公式检查卡，帮你一次串联。原版 [Topic5-参数假设检验](../Topic5-参数假设检验.md) 可作完整理论拓展。

### 全章必备记号与标准 5 步答题骨架

- **上侧分位数**：$z_\alpha$、$t_{k,\alpha}$、$\chi^2_{k,\alpha}$、$F_{k_1,k_2,\alpha}$ 均表示“右尾面积恰好为 $\alpha$”的切点（与 [Topic4-做题版](Topic4-做题版.md) 和期末卷附表完全一致）。
- **检验函数 $\varphi(\boldsymbol x)$**：取 $1$ 表示拒绝 $H_0$，取 $0$ 表示不拒绝 $H_0$，取 $r\in(0,1)$ 表示以概率 $r$ 拒绝（离散分布的随机化检验会用到）。
- **每道假设检验计算题的标准 5 步**：
  1. **写模型与假设**：明确写出 $H_0$ 和 $H_1$；
  2. **选检验统计量并写分布**：写出统计量在 $H_0$ 边界值 $\theta=\theta_0$ 处的分布；
  3. **定拒绝域方向**：看“统计量往哪边偏才支持 $H_1$”（注意方向由 $H_1$ 与统计量的关系共同决定，不能只看参数上的大于号！例如指数分布速率 $\theta$ 越大、平均寿命越短，故 $H_1:\theta>\theta_0$ 对应 $\sum X_i$ **偏小**拒绝）；
  4. **由 $\alpha$ 定临界值**（或直接计算 $p$ 值）；
  5. **代数据下结论**：写清“拒绝 / 不拒绝 $H_0$”，再补一句贴合题干的实际结论。

---

# 第一部分：基本概念

## 题型 1：写假设、判断简单还是复合

### 核心判定准则

- **简单假设（simple hypothesis）**：假设成立时，总体分布被**完全唯一确定**（没有任何自由未知参数）。例如 $X\sim N(\mu, 4)$ 时 $H_0:\mu=5$ 是简单假设；但如果 $\sigma^2$ 未知，哪怕写成 $\mu=5$，因为 $\sigma^2$ 仍可任意变动，依然是**复合假设**！
- **复合假设（composite hypothesis）**：参数空间包含不止一个点（如 $\theta\ne \frac{1}{2}$、$\theta\le\theta_0$），或者还有其他未知干扰参数，或者只规定了某个数字特征而没定死分布形式。

### $H_0$ 和 $H_1$ 怎么放？

$H_0$ 就像法庭上的“无罪推定”，是被保护的一方——我们严格把“冤枉 $H_0$”（第一类错误）的概率限制在 $\alpha$ 以内，只有证据强到压倒性时才拒绝 $H_0$。因此：
- **想要证明的新结论 / 研究者想确立的说法** $\implies$ 放 **$H_1$**；
- **现状 / 无差异 / 默认基准 / 不想轻易推翻的说法** $\implies$ 放 **$H_0$**。

### 例 1：去年 HW5-6（判断简单还是复合）

- “硬币是不均匀的”：对应 $p \ne \frac{1}{2}$，参数可取除 $\frac{1}{2}$ 外的无穷多个值 $\implies$ **复合假设**。
- “$X$ 的期望等于 $5$”：只规定了 $E(X)=5$，既可以是 $N(5,1)$，也可以是 $\mathrm{Exp}(1/5)$ 或 Poisson$(5)$，分布远未被唯一确定 $\implies$ **复合假设**。

### 例 2：去年 HW6-3（把文字翻成单侧假设）

> 电台经理声称“超过 $100p_0\%$ 的年轻人收听该节目”，现在希望通过抽样“确立（establish）”这一说法。写出 $H_0$ 和 $H_1$。

**解**：想要确立的是“真实比例 $p > p_0$”，放入备择假设 $H_1$：

$$
H_0: p \le p_0 \quad \longleftrightarrow \quad H_1: p > p_0.
$$

只有数据强到足以拒绝 $H_0$ 时，才算确立了经理的说法。

---

## 题型 2：功效函数、两类错误、定临界值

### 先把两类错误和功效函数一张表看清

| 真实世界 \ 我们的决策 | 不拒绝 $H_0$ | 拒绝 $H_0$ |
|---|---|---|
| **$H_0$ 为真（$\theta\in\Theta_0$）** | 正确决策（概率 $1-\pi(\theta)$） | **第一类错误（弃真）**，概率 $\pi(\theta)$ |
| **$H_1$ 为真（$\theta\in\Theta_1$）** | **第二类错误（取伪）**，概率 $1-\pi(\theta)$ | 正确决策，概率 $\pi(\theta)$（**检验功效**） |

记住这四个精准定义：
- **功效函数（power function）**：$\pi(\theta) = P_\theta(\text{拒绝 } H_0) = E_\theta[\varphi(\boldsymbol X)]$。它把两类错误统一成同一个函数：
  - 当 $\theta\in\Theta_0$ 时，$\pi(\theta)$ 是犯**第一类错误**的概率（希望它越小越好，$\le\alpha$）；
  - 当 $\theta\in\Theta_1$ 时，$\pi(\theta)$ 是正确抓出 $H_1$ 的**功效**（希望它越大越好），而 $1-\pi(\theta)$ 是犯**第二类错误**的概率。
- **检验的水平（size）与显著性水平（level）**：检验在 $H_0$ 下的最大误拒概率是 $\sup_{\theta\in\Theta_0}\pi(\theta)$（称为 size）；若 $\sup_{\theta\in\Theta_0}\pi(\theta) \le \alpha$，称检验的显著性水平为 $\alpha$。
- **Neyman–Pearson 原则**：固定样本量时两类错误此消彼长（绝不可能同时归零）；因此先**把第一类错误严格控制在 $\alpha$ 以内**，再在所有合格检验中**让功效 $\pi(\theta)$ 尽量大**（第二类错误尽量小）。

### 考场解题步骤

1. 写出拒绝域，按真参数 $\theta$ 计算 $\pi(\theta) = P_\theta(\text{样本落进拒绝域})$。
2. 求 $\sup_{\theta\in\Theta_0}\pi(\theta)$：**不要默认直接代边界点 $\theta_0$**，必须先说明 $\pi(\theta)$ 在 $\Theta_0$ 上单调，从而最大值确实在边界 $\theta_0$ 处取到！
3. 令 $\pi(\theta_0) = \alpha$，解出临界值 $c$。

### 例 1：去年 HW5-7（离散二项功效函数计算）

> 设 $X_1,\dots,X_{20} \overset{\text{i.i.d.}}{\sim} B(1,p)$，检验 $H_0:p=0.1 \leftrightarrow H_1:p\ne 0.1$，拒绝域为 $\{T \ge 6\} \cup \{T \le 2\}$（其中 $T=\sum_{i=1}^{20} X_i$）。求功效函数在 $p=0,0.1,\dots,1$ 的值、显著性水平以及第二类错误概率。

**解**：在任意真值 $p$ 下，$T\sim B(20,p)$，因 $\{T\ge 6\}$ 与 $\{T\le 2\}$ 互斥：

$$
\pi(p) = P_p(T\ge 6) + P_p(T\le 2) = 1 - \sum_{k=3}^{5}\binom{20}{k}p^k(1-p)^{20-k}.
$$

逐点代入算得：

| $p$ | $0$ | $0.1$ | $0.2$ | $0.3$ | $0.4$ | $0.5$ | $0.6$ | $0.7\text{–}1$ |
|---|---|---|---|---|---|---|---|---|
| $\pi(p)$ | $1$ | $0.6882$ | $0.4019$ | $0.6191$ | $0.8780$ | $0.9795$ | $0.9984$ | $\approx 1$ |

- **显著性水平**：$\Theta_0=\{0.1\}$ 只有一个点，所以 $\alpha = \pi(0.1) = 0.0113 + 0.6769 = 0.6882$。
  （为什么这个检验非常糟糕？因为 $p=0.1$ 时 $E(T)=20\times 0.1 = 2$，把最正常的区域 $T\le 2$ 放进拒绝域，导致 $H_0$ 为真时将近 $69\%$ 的概率会误拒！）
- **第二类错误概率**：对任意 $p\ne 0.1$，为 $1-\pi(p)$。例如 $p=0.2$ 时第二类错误概率为 $1-0.4019 = 0.5981$。

### 例 2：去年 HW5-8（均匀分布 $U(0,\theta)$ 的功效、临界值与样本量）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} U(0,\theta)$，检验 $H_0:\theta\le\theta_0 \leftrightarrow H_1:\theta>\theta_0$，拒绝域 $\{X_{(n)}\ge c\}$（$c>0$）。
> (i) 求功效函数 $\pi(\theta)$ 并证明它关于 $\theta$ 递增；
> (ii) 设 $\theta_0 = \frac{1}{2}$，求 $c$ 使显著性水平为 $0.05$；
> (iii) 求最小样本量 $n$ 使 $\theta = \frac{3}{4}$ 时的功效 $\ge 0.98$；
> (iv) 若要求 $\theta = \frac{3}{4}$ 时第二类错误概率 $\le 0.02$，$n$ 应多大？

**慢动作解答**：
**(i) 求功效函数（注意分段！）**：
每个样本都满足 $0 < X_i < \theta$，所以最大值 $X_{(n)}$ 绝不可能超过 $\theta$：
- 若 $\theta \le c$：必然有 $X_{(n)} < \theta \le c$，事件 $\{X_{(n)} \ge c\}$ 的概率恒为 $0$；
- 若 $\theta > c$：先算反面事件 $P_\theta(X_{(n)} < c) = \prod_{i=1}^n P_\theta(X_i < c) = (c/\theta)^n$，故 $\pi(\theta) = 1 - (c/\theta)^n$。

合起来写成：

$$
\pi(\theta) = \begin{cases} 0, & 0 < \theta \le c, \\ 1 - \left(\dfrac{c}{\theta}\right)^n, & \theta > c. \end{cases}
$$

当 $\theta$ 增大时，$c/\theta$ 减小，$(c/\theta)^n$ 减小，$1-(c/\theta)^n$ 严格递增，故 $\pi(\theta)$ 在整个 $(0,\infty)$ 上单调不减（在 $\theta > c$ 上严格递增）。

**(ii) 定临界值 $c$**：
因为 $\pi(\theta)$ 递增，复合原假设 $\theta \le \theta_0 = \frac{1}{2}$ 上的最大值必在右边界 $\theta_0 = \frac{1}{2}$ 处取到！令 $\pi(\frac{1}{2}) = 0.05$（显然需 $c < \frac{1}{2}$）：

$$
1 - \left(\frac{c}{1/2}\right)^n = 0.05 \implies (2c)^n = 0.95 \implies c = \frac{1}{2}(0.95)^{1/n}.
$$

**(iii) 反推样本量 $n$（注意取对数变号！）**：
把 $c = \frac{1}{2}(0.95)^{1/n}$ 代入 $\pi(\frac{3}{4})$：

$$
\pi\!\left(\frac{3}{4}\right) = 1 - \left(\frac{\frac{1}{2}(0.95)^{1/n}}{3/4}\right)^n = 1 - 0.95\left(\frac{2}{3}\right)^n \ge 0.98.
$$

移项整理得 $\left(\dfrac{2}{3}\right)^n \le \dfrac{0.02}{0.95}$。两边取自然对数，**注意 $\ln(2/3) \approx -0.4055 < 0$，同除负数不等号反向！**：

$$
n \ln\left(\frac{2}{3}\right) \le \ln\left(\frac{0.02}{0.95}\right)
\implies n \ge \frac{\ln(0.02/0.95)}{\ln(2/3)} \approx \frac{-3.8607}{-0.4055} \approx 9.52.
$$

向上取整，得最小样本量 **$n = 10$**。

**(iv)** “$\theta=\frac{3}{4}$ 时第二类错误概率 $\le 0.02$”即 $1-\pi(\frac{3}{4}) \le 0.02 \iff \pi(\frac{3}{4}) \ge 0.98$，与 (iii) 完全等价，答案仍是 **$n = 10$**。

---

## 题型 3：$p$ 值（$p$-value）

### 核心直觉与严谨定义

**$p$ 值**是“假如 $H_0$ 成立（在边界点 $\theta_0$ 处），单靠随机抽样出现**比当前观测结果一样极端或更极端**的数据的概率”。
- 右侧检验（$T$ 大拒绝）：$p = P_{H_0}(T \ge t_{\text{obs}})$；
- 左侧检验（$T$ 小拒绝）：$p = P_{H_0}(T \le t_{\text{obs}})$；
- 双侧检验（**对称分布**，$|T|$ 大拒绝）：$p = P_{H_0}(|T| \ge |t_{\text{obs}}|) = 2P_{H_0}(T \ge |t_{\text{obs}}|)$。

**为什么双侧要乘 2，而非对称分布不能随便乘 2？**
对标准正态右侧检验，拒绝规则 $z_{\text{obs}} > z_\alpha$ 等价于 $1-\Phi(z_{\text{obs}}) < \alpha$（即 $p < \alpha$）。双侧检验按 $|Z|$ 衡量极端程度，因为密度关于 $0$ 对称，左右两尾等极端，所以 $P(|Z|\ge |z_{\text{obs}}|) = 2[1-\Phi(|z_{\text{obs}}|)]$。但对卡方、$F$ 或偏态离散分布，左右两尾不对称，不能机械地把“单尾乘 2”当通用定义，必须先明确检验怎样定义“更极端”。

**决策规则与头号误区**：
- **$p \le \alpha$ 拒绝 $H_0$**，$p > \alpha$ 不拒绝 $H_0$（等价于看是否落入临界值拒绝域，但 $p$ 值额外告诉你拒绝的证据有多强——$p$ 越小证据越强）。
- **绝不能说“$p$ 值是 $H_0$ 为真的概率”！** $H_0$ 是固定真假命题，$p$ 值是在“假设 $H_0$ 为真”的条件下算出来的**数据概率**。

### 例：去年 HW5-10（单样本 $t$ 检验与 $p$ 值）

> 厂家声称每包重 $18$ 盎司。随机抽取 $n=100$ 包，测得 $\sum x_i = 1570$，$\sum x_i^2 = 32000$，假定重量服从正态分布。在 $\alpha=0.01$ 水平下检验厂家的说法并求 $p$ 值。

**解**：
1. **模型与假设**：$X_1,\dots,X_{100} \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$（$\sigma^2$ 未知），$H_0:\mu=18 \leftrightarrow H_1:\mu\ne 18$（双侧）。
2. **算样本均值与方差**（用 [Topic1-做题版](Topic1-做题版.md) 恒等式）：

   $$
   \bar x = \frac{1570}{100} = 15.7, \qquad
   s^2 = \frac{\sum x_i^2 - n\bar x^2}{n-1} = \frac{32000 - 100\times 15.7^2}{99} = \frac{32000 - 24649}{99} = \frac{7351}{99} \approx 74.25,
   $$

   故 $s = \sqrt{74.25} \approx 8.617$。
3. **算检验统计量**（$H_0$ 下 $T \sim t_{99}$）：

   $$
   t = \frac{\sqrt{100}(15.7 - 18)}{8.617} = \frac{-23}{8.617} \approx -2.669.
   $$

4. **查临界值与算 $p$ 值**：双侧 $\alpha=0.01$，查 $t_{99,0.005}=2.626$。因 $|t| = 2.669 > 2.626$，且

   $$
   p = 2P(t_{99} \ge 2.669) \approx 0.0089 < 0.01,
   $$

   因此在 $\alpha=0.01$ 水平下**拒绝 $H_0$**，有充分证据表明每包平均重量显著低于厂家声称的 $18$ 盎司。

---

# 第二部分：正态总体与大样本的高频计算题

## 题型 4：单个正态总体的检验

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$。

### 先懂背后的推导：为什么复合 $H_0:\mu\le\mu_0$ 可以只看边界 $\mu=\mu_0$？

检验均值 $H_0:\mu\le\mu_0 \leftrightarrow H_1:\mu>\mu_0$（$\sigma$ 已知）时，构造统计量 $Z_0 = \dfrac{\sqrt{n}(\bar X-\mu_0)}{\sigma}$，偏大支持 $H_1$，故取拒绝域 $\{Z_0 > c\}$。

在任意真实均值 $\mu$ 下，把 $Z_0$ 拆成“真标准正态 + 确定偏移量”：

$$
Z_0 = \frac{\sqrt{n}(\bar X - \mu)}{\sigma} + \frac{\sqrt{n}(\mu - \mu_0)}{\sigma} = Z + \frac{\sqrt{n}(\mu - \mu_0)}{\sigma}, \qquad Z \sim N(0,1).
$$

因此功效函数为

$$
\pi(\mu) = P_\mu(Z_0 > c) = P\!\left(Z > c - \frac{\sqrt{n}(\mu-\mu_0)}{\sigma}\right) = 1 - \Phi\!\left(c - \frac{\sqrt{n}(\mu-\mu_0)}{\sigma}\right).
$$

当 $\mu$ 增大时，$c - \frac{\sqrt{n}(\mu-\mu_0)}{\sigma}$ 减小，$\Phi(\cdot)$ 减小，所以 $\pi(\mu)$ **严格递增**！
这就从数学上证明了：对所有 $\mu \le \mu_0$，第一类错误概率 $\pi(\mu)$ 的最大值一定在边界 $\mu=\mu_0$ 处取到，令 $\pi(\mu_0) = P(Z > c) = \alpha$ 得 $c = z_\alpha$，恰好同时控制住整个复合 $H_0$！

- **$\sigma$ 未知时**：把 $\sigma$ 换成 $S$，$H_0$ 边界下 $T = \dfrac{\sqrt{n}(\bar X-\mu_0)}{S}\sim t_{n-1}$，对称分布按同样尾概率原则定 $t$ 临界值。
- **检验方差 $\sigma^2$ 时**：$H_0$ 下 $Q/\sigma_0^2 \sim \chi^2_{df}$（$\mu$ 未知时 $Q=(n-1)S^2, df=n-1$；$\mu$ 已知时 $Q=\sum(X_i-\mu)^2, df=n$）。真实方差越大，$Q/\sigma_0^2$ 整体越偏大，因此 $H_1:\sigma^2>\sigma_0^2$ 取右尾，$H_1:\sigma^2<\sigma_0^2$ 取左尾，$H_1:\sigma^2\ne\sigma_0^2$ 等尾各切 $\alpha/2$。

**单正态总体 4 种情形对照表**（表中“$\ne$ / $>$ / $<$”指备择假设 $H_1$ 的方向）：

| 检验目标 | 条件 | 检验统计量（$H_0$ 边界下分布） | 拒绝域（$H_1: \ne$ / $>$ / $<$） |
|---|---|---|---|
| $\mu=\mu_0$ | $\sigma$ 已知 | $Z = \dfrac{\sqrt{n}(\bar X-\mu_0)}{\sigma}\sim N(0,1)$ | $|Z|>z_{\alpha/2}$ / $Z>z_\alpha$ / $Z<-z_\alpha$ |
| $\mu=\mu_0$ | $\sigma$ 未知 | $T = \dfrac{\sqrt{n}(\bar X-\mu_0)}{S}\sim t_{n-1}$ | $|T|>t_{n-1,\alpha/2}$ / $T>t_{n-1,\alpha}$ / $T<-t_{n-1,\alpha}$ |
| $\sigma^2=\sigma_0^2$ | $\mu$ 未知 | $\chi^2 = \dfrac{(n-1)S^2}{\sigma_0^2}\sim \chi^2_{n-1}$ | $>\chi^2_{n-1,\alpha/2}$ 或 $<\chi^2_{n-1,1-\alpha/2}$ / $>\chi^2_{n-1,\alpha}$ / $<\chi^2_{n-1,1-\alpha}$ |
| $\sigma^2=\sigma_0^2$ | $\mu$ 已知 | $\chi^2 = \dfrac{\sum(X_i-\mu)^2}{\sigma_0^2}\sim \chi^2_n$ | 同上，自由度全部改为 $n$ |

### 例 1：期末卷 1(iii)（单样本 $t$ 检验）

> 观测值 $X$：$35,\ 40,\ 41,\ 37,\ 38,\ 41$，假定来自 $N(\mu_1,\sigma_1^2)$（参数均未知）。在 $\alpha=0.05$ 下检验 $H_0:\mu_1=39 \leftrightarrow H_1:\mu_1\ne 39$。（附表 $t_{5,0.025}=2.57$）

**解**：$n=6$，$\bar x = 38.667$，$s_X^2 = 5.867$，$s_X = 2.422$。$H_0$ 下 $T\sim t_5$：

$$
t = \frac{\sqrt{6}(38.667 - 39)}{2.422} = -0.337.
$$

因 $|t| = 0.337 < t_{5,0.025} = 2.57$，在 $\alpha=0.05$ 下**不拒绝 $H_0$**，没有足够证据表明 $\mu_1\ne 39$。

### 例 2：去年 HW6-5（单样本 $z$ 检验与双侧功效函数）

> 总体 $N(\mu, 0.04)$，$n=16$，$\bar x=2.49$。$\alpha=0.05$ 下用似然比检验法检验 $H_0:\mu=2.5 \leftrightarrow H_1:\mu\ne 2.5$，并求功效函数。

**解**：
1. **检验**：$\sigma = \sqrt{0.04} = 0.2$ 已知，似然比检验化简后正是双侧 $z$ 检验（推导见题型 8 例 1）。

   $$
   z = \frac{\sqrt{16}(2.49 - 2.5)}{0.2} = \frac{4\times(-0.01)}{0.2} = -0.2.
   $$

   因 $|z|=0.2 < z_{0.025}=1.96$，**不拒绝 $H_0$**。
2. **求双侧功效函数（慢动作推导）**：拒绝域为 $\{|Z_0| > 1.96\}$，其中 $Z_0 = \dfrac{\sqrt{16}(\bar X-2.5)}{0.2}$。在真实均值 $\mu$ 下，把 $Z_0$ 写成 $Z + \delta$，其中 $Z = \dfrac{\sqrt{16}(\bar X-\mu)}{0.2}\sim N(0,1)$，非中心偏移量 $\delta = \dfrac{\sqrt{16}(\mu-2.5)}{0.2} = 20(\mu-2.5)$：

   $$
   \begin{aligned}
   \pi(\mu) &= P_\mu(Z_0 < -1.96) + P_\mu(Z_0 > 1.96) \\
   &= P(Z + \delta < -1.96) + P(Z + \delta > 1.96) \\
   &= \Phi(-1.96 - \delta) + \big[1 - \Phi(1.96 - \delta)\big].
   \end{aligned}
   $$

   代几个点感受形态：$\pi(2.5)=0.05$（在 $\mu_0$ 处取最小值 $\alpha$），$\pi(2.55)=0.170$，$\pi(2.6)=0.516$，关于 $\mu=2.5$ 左右对称且离 $2.5$ 越远功效越接近 $1$。

---

## 题型 5：两个正态总体的检验（含成对数据与线性组合）

设两个**相互独立**的正态样本 $X_1,\dots,X_m\overset{\text{i.i.d.}}{\sim} N(\mu_1,\sigma_1^2)$ 与 $Y_1,\dots,Y_n\overset{\text{i.i.d.}}{\sim} N(\mu_2,\sigma_2^2)$；或者**成对样本** $(X_1,Y_1),\dots,(X_n,Y_n)$。

| 检验目标 | 条件 | 检验统计量（$H_0$ 边界下分布） |
|---|---|---|
| $\mu_1=\mu_2$ | $\sigma_1^2,\sigma_2^2$ 已知 | $Z = \dfrac{\bar X-\bar Y}{\sqrt{\sigma_1^2/m + \sigma_2^2/n}} \sim N(0,1)$ |
| $\mu_1=\mu_2$ | $\sigma_1^2=\sigma_2^2$ 未知 | $T = \dfrac{\bar X-\bar Y}{S_w\sqrt{1/m + 1/n}} \sim t_{m+n-2}$，$S_w^2=\dfrac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}$ |
| $\sigma_1^2=\sigma_2^2$ | $\mu_1,\mu_2$ 未知 | $F = \dfrac{S_X^2}{S_Y^2}\sim F_{m-1,n-1}$（双侧拒绝 $>F_{m-1,n-1,\alpha/2}$ 或 $<F_{m-1,n-1,1-\alpha/2}$） |
| 成对数据 $\mu_d=0$ | $D_i=X_i-Y_i$ 正态 | $T = \dfrac{\sqrt{n}\,\bar D}{S_D} \sim t_{n-1}$ |
| $\mu_1=\mu_2$ | 方差不等，大样本 | $Z = \dfrac{\bar X-\bar Y}{\sqrt{S_X^2/m + S_Y^2/n}} \approx N(0,1)$（小样本用 Welch $t_\nu$） |

### 关键辨析：为什么成对数据必须先作差，绝对不能当独立两样本？

同一批对象被测两次（例如同一个样品给甲乙两个检验员测、同一个病人服药前后测血压），两次测量往往一起偏高或一起偏低，存在正相关 $\mathrm{Cov}(X_i,Y_i)>0$。对差值 $D_i = X_i - Y_i$：

$$
\mathrm{Var}(D_i) = \mathrm{Var}(X_i) + \mathrm{Var}(Y_i) - 2\mathrm{Cov}(X_i,Y_i).
$$

- 若硬套独立两样本公式，会丢掉 $-2\mathrm{Cov}(X_i,Y_i)$ 这一项，严重高估方差，导致检验失灵；
- 先逐对作差变成一列独立样本 $D_1,\dots,D_n$，就把个体差异抵消掉了，直接做单样本 $t$ 检验（而且只要求**差值 $D_i$** 服从正态，不要求 $X_i,Y_i$ 各自独立或正态！）。

### 例 1：期末卷 1(iv)(vi)（方差齐性 $F$ 检验 + 单侧两样本 $t$ 检验）

> 接题型 4 例 1（$X$ 组 $m=6$：$\bar x=38.67, s_X^2=5.867$），另有独立样本 $Y$（$n=5$）：$38,39,41,42,38$（$\bar y=39.6, s_Y^2=3.3$）。
> (iv) $\alpha=0.05$ 检验 $H_0:\sigma_1^2=\sigma_2^2 \leftrightarrow H_1:\sigma_1^2\ne\sigma_2^2$；
> (vi) $\alpha=0.05$ 检验 $H_0:\mu_1\le\mu_2 \leftrightarrow H_1:\mu_1>\mu_2$。
> （附表给定 $F_{4,5,0.025}=7.39,\ F_{4,5,0.975}=0.11,\ t_{9,0.05}=1.83$）

**解**：
**(iv) 方差比 $F$ 检验（灵活配合附表自由度！）**：
$s_X^2=5.867$（$df=5$），$s_Y^2=3.3$（$df=4$）。题目附表直接给了 $F_{4,5}$ 的分位数，所以把自由度为 $4$ 的 $Y$ 放在分子最省事：

$$
F = \frac{s_Y^2}{s_X^2} = \frac{3.3}{5.867} = 0.5625 \overset{H_0}{\sim} F_{4,5}.
$$

因 $0.11 < 0.5625 < 7.39$，未落入双侧拒绝域，**不拒绝 $H_0$**（数据不足以说明两方差不同；若坚持把 $X$ 放分子得 $1.778\sim F_{5,4}$，用互换公式算临界值 $F_{5,4,0.025}=1/0.11=9.09,\ F_{5,4,0.975}=1/7.39=0.135$，结论完全一致）。

**(vi) 右侧两样本 $t$ 检验**：
按课程题设定的共同方差前提继续：自由度 $m+n-2 = 9$，合并样本方差 $S_w^2 = \dfrac{5\times 5.867 + 4\times 3.3}{9} = 4.726$，$S_w = 2.174$，标准误 $S_w\sqrt{\frac{1}{6}+\frac{1}{5}} = 1.316$。

$$
T = \frac{\bar x - \bar y}{S_w\sqrt{1/6+1/5}} = \frac{38.667 - 39.6}{1.316} = -0.709.
$$

$H_1:\mu_1>\mu_2$ 是**右侧检验**，拒绝域 $\{T > t_{9,0.05}=1.83\}$。因 $-0.709 < 1.83$，**不拒绝 $H_0$**，没有证据表明 $\mu_1>\mu_2$。

### 例 2：期末卷 4 / 去年 HW6-4（成对 $t$ 检验）

> 检验员 A、B 分别测定同样的 $8$ 个样品，结果如下：
>
> | 样品编号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
> |---|---|---|---|---|---|---|---|---|
> | 检验员 A | $4.1$ | $3.5$ | $3.4$ | $3.6$ | $3.8$ | $4.5$ | $3.4$ | $3.7$ |
> | 检验员 B | $3.5$ | $4.0$ | $3.6$ | $3.7$ | $4.2$ | $3.8$ | $2.9$ | $4.1$ |
> | 差值 $d_i=A_i-B_i$ | $0.6$ | $-0.5$ | $-0.2$ | $-0.1$ | $-0.4$ | $0.7$ | $0.5$ | $-0.4$ |
>
> 在 $\alpha=0.05$ 水平下检验两人测量均值是否有差异。（附表 $t_{7,0.025}=2.36$）

**解**：
1. 同一批样品由两人各测一次，属**成对数据**，令 $D_i = A_i - B_i \sim N(\mu_d,\sigma_d^2)$，检验 $H_0:\mu_d=0 \leftrightarrow H_1:\mu_d\ne 0$。
2. 算差值的均值和标准差：$\sum d_i = 0.2 \implies \bar d = \dfrac{0.2}{8} = 0.025$；$\sum(d_i-\bar d)^2 = 1.715 \implies s_d^2 = \dfrac{1.715}{7} = 0.245$，$s_d \approx 0.495$。
3. 算 $t$ 统计量（$H_0$ 下 $T\sim t_7$）：

   $$
   T = \frac{\sqrt{8}\times 0.025}{0.495} = 0.143.
   $$

   因 $|T| = 0.143 < t_{7,0.025} = 2.36$，**不拒绝 $H_0$**，没有证据表明两人分析结果存在显著差异。（去年 HW6-4 类似数据算出 $\bar d=-0.1375, s_d=0.661, T=-0.588$，结论相同。）

### 例 3：期末卷 3（非标准线性组合 $H_0:\mu_1=2\mu_2$）

> 设 $X_1,\dots,X_m\sim N(\mu_1,\sigma^2)$，$Y_1,\dots,Y_n\sim N(\mu_2,\sigma^2)$，独立，参数均未知。求水平 $\alpha$ 检验 $H_0:\mu_1=2\mu_2 \leftrightarrow H_1:\mu_1\ne 2\mu_2$。

**慢动作“凑 $t$”**：
1. **分子（找均值与方差）**：研究 $\bar X - 2\bar Y$。它是独立正态的线性组合，故仍正态：
   - 期望：$E(\bar X - 2\bar Y) = \mu_1 - 2\mu_2$（在 $H_0$ 下等于 $0$）；
   - 方差（**注意系数 $-2$ 平方后是 $+4$！**）：$\mathrm{Var}(\bar X - 2\bar Y) = \mathrm{Var}(\bar X) + (-2)^2\mathrm{Var}(\bar Y) = \sigma^2\!\left(\dfrac{1}{m} + \dfrac{4}{n}\right)$。
   标准化得 $Z = \dfrac{\bar X - 2\bar Y}{\sigma\sqrt{\frac{1}{m}+\frac{4}{n}}} \overset{H_0}{\sim} N(0,1)$。
2. **分母（消去公共未知 $\sigma$）**：合并方差 $\dfrac{(m+n-2)S_w^2}{\sigma^2}\sim\chi^2_{m+n-2}$，且与 $(\bar X,\bar Y)$ 独立。
3. **相除得 $t$ 统计量**：

   $$
   T = \frac{\bar X - 2\bar Y}{S_w\sqrt{\dfrac{1}{m}+\dfrac{4}{n}}} \overset{H_0}{\sim} t_{m+n-2}, \qquad \text{拒绝域 } \big\{|T| > t_{m+n-2,\alpha/2}\big\}.
   $$

### 例 4：去年 HW6-2（等方差两样本 $t$ 检验数值练习）

> 两种工艺各抽 $m=n=25$，得 $\bar x=60, s_x=5$；$\bar y=70, s_y=4$，假定方差相同。$\alpha=0.05$ 检验两种工艺有无显著差异。（$t_{48,0.025}=2.01$）

**解**：$S_w^2 = \dfrac{24\times 25 + 24\times 16}{48} = 20.5$，

$$
T = \frac{60 - 70}{\sqrt{20.5\times\left(\frac{1}{25}+\frac{1}{25}\right)}} = \frac{-10}{\sqrt{1.64}} \approx -7.81.
$$

因 $|T| = 7.81 > 2.01$，**拒绝 $H_0$**，两种工艺均值存在极显著差异。

---

## 题型 6：反推样本量 $n$ 使功效达标（彻底攻克“两次标准化与 $-z_\beta$ 翻号”）

这是同学们最容易在不等号和正负号上卡壳的一类题。**秘诀只有一个：盯紧“临界值是在 $H_0$ 下定的，功效是在 $H_1$ 的真值 $\mu_1$ 下算的”！**

### 慢动作 5 步推通式（以右侧 $z$ 检验为例）

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$（$\sigma$ 已知），检验 $H_0:\mu\le\mu_0 \leftrightarrow H_1:\mu>\mu_0$，要求水平为 $\alpha$，且在指定备择点 $\mu_1 > \mu_0$ 处的**第二类错误概率 $\le \beta$**（等价于**功效 $\pi(\mu_1) \ge 1-\beta$**）。

1. **第 1 步（在 $H_0$ 边界 $\mu=\mu_0$ 下写拒绝域）**：

   $$
   \text{拒绝 } H_0 \iff \frac{\sqrt{n}(\bar X - \mu_0)}{\sigma} > z_\alpha \iff \bar X > \mu_0 + z_\alpha\frac{\sigma}{\sqrt{n}}.
   $$

2. **第 2 步（切换宇宙！现在真值是 $\mu = \mu_1$）**：
   在 $\mu=\mu_1$ 下，$\bar X \sim N(\mu_1,\sigma^2/n)$，所以真正服从标准正态 $Z\sim N(0,1)$ 的是 $\dfrac{\sqrt{n}(\bar X - \mu_1)}{\sigma}$（**减的是真值 $\mu_1$，不是 $\mu_0$！**）。
3. **第 3 步（在拒绝不等式两边同时减 $\mu_1$、除以 $\sigma/\sqrt{n}$）**：

   $$
   \bar X > \mu_0 + z_\alpha\frac{\sigma}{\sqrt{n}}
   \iff \frac{\sqrt{n}(\bar X - \mu_1)}{\sigma} > z_\alpha + \frac{\sqrt{n}(\mu_0 - \mu_1)}{\sigma}
   = z_\alpha - \frac{\sqrt{n}(\mu_1 - \mu_0)}{\sigma}.
   $$

   记右边这个阈值为 $c = z_\alpha - \dfrac{\sqrt{n}(\mu_1-\mu_0)}{\sigma}$，于是功效为：

   $$
   \pi(\mu_1) = P(Z > c) = 1 - \Phi(c).
   $$

4. **第 4 步（盯紧不等号翻转！解 $1-\Phi(c)\ge 1-\beta$）**：
   - 两边同时消去 $1$，得 $-\Phi(c) \ge -\beta$；
   - 两边同乘 $-1$，**不等号必须反向**：$\Phi(c) \le \beta$；
   - 因为 $z_\beta$ 是上侧 $\beta$ 分位数（$P(Z>z_\beta)=\beta$），由对称性**左尾面积为 $\beta$ 的切点是 $-z_\beta$**，即 $\Phi(-z_\beta) = \beta$！
   - 因为 $\Phi$ 严格递增，$\Phi(c) \le \Phi(-z_\beta)$ 直接等价于：

     $$
     c \le -z_\beta \quad\Longleftrightarrow\quad z_\alpha - \frac{\sqrt{n}(\mu_1-\mu_0)}{\sigma} \le -z_\beta.
     $$

5. **第 5 步（移项、平方、向上取整）**：
   把负项移到右边、$-z_\beta$ 移到左边：

   $$
   z_\alpha + z_\beta \le \frac{\sqrt{n}(\mu_1-\mu_0)}{\sigma}
   \implies \sqrt{n} \ge \frac{\sigma(z_\alpha + z_\beta)}{\mu_1 - \mu_0}
   \implies n \ge \frac{\sigma^2(z_\alpha + z_\beta)^2}{(\mu_1 - \mu_0)^2}.
   $$

   （若是双侧检验 $H_1:\mu\ne\mu_0$，离 $\mu_1$ 较远的那条尾巴概率极小可忽略，只需把上面公式里的 $z_\alpha$ 换成 $z_{\alpha/2}$ 即可得到高精度近似样本量！）

### 例：去年 HW5-9

> 总体 $N(\mu,\sigma^2)$（$\sigma$ 已知），检验 $H_0:\mu\le 0 \leftrightarrow H_1:\mu>0$。
> (1) 说明可以选取样本量 $n$ 同时达到给定水平 $\alpha$ 与在 $\mu=1$ 处的目标功效 $\pi_1$；
> (2) 当 $\alpha=0.05,\ \pi_1=0.9,\ \sigma=1$ 时，求最小样本量 $n$。

**解**：
**(1)** 此时 $\mu_0=0,\ \mu_1=1,\ \beta = 1-\pi_1$。按上述 5 步，拒绝域为 $\{\sqrt{n}\bar X/\sigma > z_\alpha\}$，功效函数为 $\pi(\mu) = 1 - \Phi\!\left(z_\alpha - \dfrac{\sqrt{n}\mu}{\sigma}\right) = \Phi\!\left(\dfrac{\sqrt{n}\mu}{\sigma} - z_\alpha\right)$（利用 $1-\Phi(a)=\Phi(-a)$），递增故水平恰为 $\pi(0)=\alpha$。令 $\pi(1)\ge\pi_1 = 1-\beta$，得：

$$
n \ge \sigma^2(z_\alpha + z_{1-\pi_1})^2.
$$

由于右边是有限正数，总存在正整数 $n$ 满足要求。

**(2)** 代入 $\alpha=0.05$（$z_{0.05}=1.645$）、$1-\pi_1=0.1$（$z_{0.1}=1.282$）、$\sigma=1$：

$$
n \ge (1.645 + 1.282)^2 = 2.927^2 = 8.567.
$$

**向上取整**得最小样本量 **$n = 9$**。

---

## 题型 7：二项分布与大样本检验（攻克随机化 $c,r$ 与分母用 $p_0$）

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} B(1,p)$，$T = \sum_{i=1}^n X_i \sim B(n,p)$，检验 $H_0:p\le p_0 \leftrightarrow H_1:p>p_0$（$T$ 大拒绝）。

### 难点一：离散分布凑不出恰好 $\alpha$，随机化检验的 $c$ 和 $r$ 怎么找？

因为 $T$ 只能取整数 $0,1,\dots,n$，右尾概率 $P_{p_0}(T\ge k)$ 是阶梯跳跃的，几乎不可能刚好等于 $0.05$。
- **非随机化检验（保守）**：找最小的整数 $c_0$ 使得 $P_{p_0}(T \ge c_0) \le \alpha$，拒绝域 $\{T\ge c_0\}$，实际水平略小于 $\alpha$。
- **随机化检验（把水平精确用满到 $\alpha$）**：
  **慢动作找 $c$ 和 $r$**：从最大值 $n$ 往左逐项把单点概率 $P_{p_0}(T=k)$ 加起来，一直加到某个整数 $k=c$ 时**刚好第一次跨过 $\alpha$**，也就是说 $c$ 是唯一满足下面双边夹逼的整数：

  $$
  P_{p_0}(T > c) \le \alpha < P_{p_0}(T \ge c).
  $$

  现在分配拒绝规则：
  - $T > c$：直接拒绝（$\varphi=1$），这一块用掉了 $P_{p_0}(T > c)$ 的一类错误预算；
  - $T < c$：直接不拒绝（$\varphi=0$）；
  - $T = c$（卡在边界上的那一格）：剩下的预算还有 $\alpha - P_{p_0}(T>c)$，恰好以概率

    $$
    r = \frac{\alpha - P_{p_0}(T > c)}{P_{p_0}(T = c)} \in [0,1)
    $$

    随机拒绝（$\varphi=r$）！验算总拒绝概率：$P_{p_0}(T>c) + r\cdot P_{p_0}(T=c) = \alpha$，分毫不差！

### 难点二：大样本比例检验，为什么分母用 $p_0$ 而不是 $\hat p$？

!!! important "考场必分清：假设检验用 $p_0$ vs 置信区间用 $\\hat p$"
    - **假设检验（本章）**：检验统计量的分布是在**假定 $H_0: p = p_0$ 成立**的条件下算出来的！在 $H_0$ 宇宙里，真实比例已经固定是已知数 $p_0$，标准差精确就是 $\sqrt{p_0(1-p_0)/n}$，完全没必要拿带有抽样误差的 $\hat p$ 去估它：

      $$
      Z = \frac{\hat p - p_0}{\sqrt{p_0(1-p_0)/n}} = \frac{T - np_0}{\sqrt{np_0(1-p_0)}} \overset{H_0}{\approx} N(0,1).
      $$

      （同理，Poisson 大样本检验 $H_0:\lambda=\lambda_0$ 的分母用已知 $\sqrt{\lambda_0}$：$Z = \dfrac{\sqrt{n}(\bar X-\lambda_0)}{\sqrt{\lambda_0}}\approx N(0,1)$。）
    - **置信区间（[Topic4-做题版](Topic4-做题版.md)）**：做区间估计时**没有原假设 $p_0$**，只能用相合估计 $\hat p$ 代入分母得到 $\hat p \pm z_{\alpha/2}\sqrt{\hat p(1-\hat p)/n}$。

### 例 1：去年 HW6-3（精确二项 vs 大样本正态近似）

> 检验 $H_0:p\le 0.05 \leftrightarrow H_1:p>0.05$（$\alpha=0.01$）。抽查 $n=100$ 人，有 $t=10$ 人收听。

**解**：$T=\sum X_i \sim B(100,p)$。
- **精确检验**：在边界 $p_0=0.05$ 下计算右尾精确 $p$ 值：

  $$
  p = P_{0.05}(T \ge 10) = 1 - \sum_{k=0}^{9}\binom{100}{k}0.05^k 0.95^{100-k} \approx 0.0282 > 0.01,
  $$

  不拒绝 $H_0$。
- **大样本正态近似**（分母用 $p_0=0.05$）：

  $$
  z = \frac{10 - 100\times 0.05}{\sqrt{100\times 0.05\times 0.95}} = \frac{5}{\sqrt{4.75}} \approx 2.294 < z_{0.01} = 2.326 \quad (p\approx 0.0109 > 0.01),
  $$

  同样不拒绝 $H_0$。在 $1\%$ 显著性水平下，数据不足以确立经理的说法。

### 例 2：去年 HW6-1（二项随机化检验 + 样本量反推）

> 设 $X_i \overset{\text{i.i.d.}}{\sim} B(1,\theta)$，检验 $H_0:\theta\le 0.01 \leftrightarrow H_1:\theta>0.01$，$\alpha=0.05$。
> (1) 构造水平恰好为 $0.05$ 的检验；
> (2) 求最小样本量 $n$ 使 $\theta = 0.1$ 时的第二类错误概率 $\le 0.01$。

**解**：
**(1)** $T=\sum X_i\sim B(n,\theta)$ 越大越支持 $H_1$。由于 $P_\theta(T\ge c)$ 关于 $\theta$ 递增，原假设最大误拒率在 $\theta_0=0.01$ 取到。按随机化规则确定唯一整数 $c$ 与 $r\in[0,1)$ 满足：

$$
P_{0.01}(T > c) + r\,P_{0.01}(T = c) = 0.05.
$$

检验函数为：$T>c$ 时拒绝，$T=c$ 时以概率 $r$ 拒绝，$T<c$ 时不拒绝。

**(2) 精确解 vs 正态近似解（对比为什么小 $p_0$ 近似不准）**：
- **精确算法**：在 $\theta_1=0.1$ 下，不拒绝（第二类错误）发生在 $T<c$（必然不拒）或 $T=c$（以概率 $1-r$ 不拒），因此

  $$
  \beta(n) = P_{0.1}(T < c) + (1-r)P_{0.1}(T = c).
  $$

  逐个搜索 $n$ 可得最小精确解为 **$n = 81$**：此时在 $B(81, 0.01)$ 下 $P(T\ge 3)=0.0484\le 0.05 < P(T\ge 2)=0.1947$，故 $c=2$，$r = \frac{0.05-0.0484}{0.1463} \approx 0.0137$（按精确小数计算），代回 $B(81, 0.1)$ 得 $\beta(81)=0.0097 \le 0.01$。
- **大样本正态近似推导**（注意 $H_0$ 和 $H_1$ 下的方差**不同**！）：
  - $H_0$ 下临界值：$T > np_0 + z_\alpha\sqrt{np_0(1-p_0)}$；
  - $H_1$（$p_1=0.1$）下标准化要求第二类错误 $\le\beta$：

    $$
    \frac{np_0 + z_\alpha\sqrt{np_0(1-p_0)} - np_1}{\sqrt{np_1(1-p_1)}} \le -z_\beta
    \implies \sqrt{n}(p_1 - p_0) \ge z_\alpha\sqrt{p_0(1-p_0)} + z_\beta\sqrt{p_1(1-p_1)}.
    $$

  代入 $p_0=0.01, p_1=0.1, z_{0.05}=1.645, z_{0.01}=2.326$，得 $\sqrt{n} \ge \frac{1.645\sqrt{0.0099} + 2.326\sqrt{0.09}}{0.09} \approx 9.57 \implies n\ge 92$。
  因为 $p_0=0.01$ 非常接近 $0$，$np_0 < 1$ 严重偏态，正态近似把样本量高估到了 $92$，精确答案应为 $81$。

---

# 第三部分：似然比检验、UMP 检验与区间对偶

## 题型 8：似然比检验（Likelihood Ratio Test, LRT）

### 核心直觉：用“受限最好拟合 ÷ 全局最好拟合”打分

面对一个陌生分布族或复杂假设 $H_0:\theta\in\Theta_0 \leftrightarrow H_1:\theta\in\Theta\setminus\Theta_0$，怎么系统地造出检验统计量？**似然比检验**给出的思路极其直观：

$$
\lambda(\boldsymbol x) = \frac{\sup_{\theta\in\Theta_0} L(\theta;\boldsymbol x)}{\sup_{\theta\in\Theta} L(\theta;\boldsymbol x)} \in [0,1].
$$

- **分子**：强行限制在 $H_0$ 范围内，数据能达到的最大似然（$H_0$ 的最好表现）；
- **分母**：放开到整个参数空间 $\Theta$，数据能达到的最大似然（全局最好表现）；
- 因为 $\Theta_0\subset\Theta$，必有 $0\le \lambda(\boldsymbol x) \le 1$。如果 **$\lambda(\boldsymbol x)$ 很小**（说明强加 $H_0$ 后拟合水平暴跌），就**拒绝 $H_0$**（拒绝域 $\{\lambda(\boldsymbol x) < \lambda_0\}$）。

### 考场标准步骤与一个高频正态捷径

1. 全空间求无约束 MLE $\hat\theta$，代入似然得分母 $L(\hat\theta)$；
2. 限制在 $\Theta_0$ 内求受限 MLE $\hat\theta_0$，代入似然得分子 $L(\hat\theta_0)$；
3. 写出比值 $\lambda$，把“$\lambda < \lambda_0$”通过单调等价变形改写成熟悉统计量（$|Z|,|T|,F,\chi^2$）的拒绝域，用精确分布定临界值；
4. 若化简不出精确抽样分布且满足 Wilks 正则条件（真参数在内点、光滑可识别、支撑集不依赖参数），用**Wilks 大样本定理**：在 $H_0$ 下

   $$
   -2\ln\lambda(\boldsymbol X) \xrightarrow{d} \chi^2_t, \qquad t = \dim\Theta - \dim\Theta_0 \quad(\text{自由参数个数之差}),
   $$

   拒绝域 $\{-2\ln\lambda > \chi^2_{t,\alpha}\}$。

!!! tip "正态似然的万能化简捷径（建议背熟推导）"
    设正态样本联合似然为 $L(\mu,\sigma^2) = (2\pi\sigma^2)^{-n/2}\exp\!\left\{-\dfrac{Q(\mu)}{2\sigma^2}\right\}$，其中 $Q(\mu)=\sum(x_i-\mu)^2$。
    不管 $\mu$ 怎么取，只要 $\sigma^2$ 自由变化，其 MLE 永远是 $\hat\sigma^2 = \dfrac{Q}{n}$。把 $\hat\sigma^2$ 代回指数部分，指数永远塌缩成一个**纯常数** $-\dfrac{Q}{2(Q/n)} = -\dfrac{n}{2}$！因此：

    $$
    \sup L = (2\pi\hat\sigma^2)^{-n/2} e^{-n/2} \propto (\hat\sigma^2)^{-n/2}.
    $$

    于是分子分母相除时 $(2\pi)^{-n/2}e^{-n/2}$ 全部约掉，只剩两个残差平方和之比的 $n/2$ 次方：

    $$
    \lambda = \left(\frac{\hat\sigma^2}{\hat\sigma_0^2}\right)^{n/2} = \left(\frac{Q_{\text{全}}}{Q_{H_0}}\right)^{n/2}.
    $$

### 例 1：正态均值双侧检验（$\sigma$ 已知推出 $z$ 检验，$\sigma$ 未知推出 $t$ 检验）

设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$，检验 $H_0:\mu=\mu_0 \leftrightarrow H_1:\mu\ne\mu_0$。

**(a) $\sigma$ 已知（去年 HW6-5）**：
全空间 $\Theta=\mathbb R$ 上 MLE 为 $\hat\mu=\bar x$；$\Theta_0=\{\mu_0\}$ 只有一点。常数 $(2\pi\sigma^2)^{-n/2}$ 约掉，利用恒等式 $\sum(x_i-\mu_0)^2 - \sum(x_i-\bar x)^2 = n(\bar x-\mu_0)^2$：

$$
\lambda = \frac{\exp\!\left\{-\dfrac{\sum(x_i-\mu_0)^2}{2\sigma^2}\right\}}{\exp\!\left\{-\dfrac{\sum(x_i-\bar x)^2}{2\sigma^2}\right\}}
= \exp\!\left\{-\frac{n(\bar x-\mu_0)^2}{2\sigma^2}\right\}.
$$

指数上带负号，故 $\lambda < \lambda_0 \iff \dfrac{n(\bar x-\mu_0)^2}{\sigma^2} > c' \iff \left|\dfrac{\sqrt{n}(\bar x-\mu_0)}{\sigma}\right| > c$，精确化为双侧 $z$ 检验！

**(b) $\sigma$ 未知（慢动作推出 $t$ 检验）**：
- 全空间 MLE：$\hat\mu = \bar x$，残差平方和 $Q_{\text{全}} = \sum(x_i-\bar x)^2 = (n-1)s^2$，$\hat\sigma^2 = Q_{\text{全}}/n$；
- $H_0:\mu=\mu_0$ 下受限 MLE：残差平方和 $Q_{H_0} = \sum(x_i-\mu_0)^2 = (n-1)s^2 + n(\bar x-\mu_0)^2$，$\hat\sigma_0^2 = Q_{H_0}/n$；
- 代入正态捷径并把分子分母同除以 $(n-1)s^2$：

  $$
  \lambda = \left(\frac{Q_{\text{全}}}{Q_{H_0}}\right)^{n/2}
  = \left(\frac{(n-1)s^2}{(n-1)s^2 + n(\bar x-\mu_0)^2}\right)^{n/2}
  = \left(1 + \frac{n(\bar x-\mu_0)^2}{(n-1)s^2}\right)^{-n/2}
  = \left(1 + \frac{t^2}{n-1}\right)^{-n/2},
  $$

  其中 $t = \dfrac{\sqrt{n}(\bar x-\mu_0)}{s}$。因为 $-n/2 < 0$，$\lambda$ 是 $t^2$ 的严格减函数，故 $\lambda < \lambda_0 \iff |t| > c$，由 $H_0$ 下 $T\sim t_{n-1}$ 定 $c = t_{n-1,\alpha/2}$，精确导出双侧 $t$ 检验！

### 例 1 补充（重点攻克）：单侧复合原假设 $H_0:\mu\le\mu_0$ 的 LRT 怎么算？

设 $\sigma$ 已知，检验 $H_0:\mu\le\mu_0 \leftrightarrow H_1:\mu>\mu_0$。全空间无约束 MLE 仍是 $\hat\mu = \bar x$，但求分子 $\sup_{\mu\le\mu_0} L(\mu)$ 时**必须按 $\bar x$ 是否落在 $H_0$ 内分两种情况讨论**：
- **情况 1：观测到 $\bar x \le \mu_0$**
  全局最大值点 $\bar x$ 本身就在 $\Theta_0=(-\infty,\mu_0]$ 里！所以受限最大值就等于全局最大值，**$\lambda = 1$**。
- **情况 2：观测到 $\bar x > \mu_0$**
  对数似然是关于 $\mu$ 的开口向下抛物线（顶点在 $\bar x > \mu_0$），因此在区间 $(-\infty,\mu_0]$ 上严格递增，受限最大值只能在右端点边界 $\hat\mu_0 = \mu_0$ 处取到！此时：

  $$
  \lambda = \exp\!\left\{-\frac{n(\bar x-\mu_0)^2}{2\sigma^2}\right\} < 1.
  $$

合起来看：取任意阈值 $\lambda_0 \in (0,1)$，事件 $\{\lambda < \lambda_0\}$ 只有在情况 2（$\bar x > \mu_0$）才可能发生，并且要求 $\frac{\sqrt{n}(\bar x-\mu_0)}{\sigma} > \sqrt{-2\ln\lambda_0} = c$！也就是说：

$$
\{\lambda < \lambda_0\} \iff \left\{\frac{\sqrt{n}(\bar X-\mu_0)}{\sigma} > c\right\},
$$

LRT 自动给出了**右侧 $z$ 检验**！记住这个分情况套路：做任何**单侧复合 $H_0$ 的 LRT**，都是先看无约束 MLE 在不在 $H_0$ 内（在则 $\lambda=1$，不在则卡在 $H_0$ 边界处）。

### 例 2：去年 HW6-6（硬币检验与 Wilks 大样本卡方）

> 抛硬币 $100$ 次得 $60$ 次正面，$\alpha=0.01$，用 LRT 及大样本近似检验 $H_0:\theta=\frac{1}{2} \leftrightarrow H_1:\theta\ne\frac{1}{2}$。

**解**：$L(\theta) = \theta^{60}(1-\theta)^{40}$（省去组合数，分子分母相同会约掉）。全空间 MLE $\hat\theta = 0.6$，$H_0$ 下 $\theta_0 = 0.5$：

$$
\lambda = \frac{0.5^{60} \cdot 0.5^{40}}{0.6^{60} \cdot 0.4^{40}},
\qquad
-2\ln\lambda = 2\left[60\ln\frac{0.6}{0.5} + 40\ln\frac{0.4}{0.5}\right] \approx 2(10.939 - 8.926) = 4.027.
$$

自由度 $t = \dim\Theta - \dim\Theta_0 = 1 - 0 = 1$，$H_0$ 下 $-2\ln\lambda \approx \chi^2_1$。查表 $\chi^2_{1,0.01} = 6.63$，因 $4.027 < 6.63$，**不拒绝 $H_0$**。

### 例 3：去年 HW6-7（支撑集依赖参数的 LRT：$U(\theta,1)$）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} U(\theta, 1)$（$\theta < 1$）。用似然比思路构造 $H_0:\theta\ge\theta_0 \leftrightarrow H_1:\theta<\theta_0$ 的水平 $\alpha$ 检验，并求功效函数。

**慢动作推导**：
1. **写似然与无约束 MLE**：每个观测满足 $\theta \le x_i \le 1 \iff \theta \le x_{(1)}$，故

   $$
   L(\theta) = (1-\theta)^{-n}\,I(\theta \le x_{(1)}).
   $$

   在 $\theta \le x_{(1)}$ 上，分母 $1-\theta$ 随 $\theta$ 增大而减小，故 $L(\theta)$ 严格递增，全空间 MLE 为 $\hat\theta = x_{(1)}$，全局最大似然为 $(1-x_{(1)})^{-n}$。
2. **分情况求受限最大值与 $\lambda$**（套用例 1 补充的单侧分情况套路）：
   - 若 $x_{(1)} \ge \theta_0$：全空间 MLE $\hat\theta = x_{(1)}$ 已在 $H_0$（$\theta\ge\theta_0$）内，故受限最大值 $=$ 全局最大值，$\lambda = 1$；
   - 若 $x_{(1)} < \theta_0$：$H_0$ 要求 $\theta\ge\theta_0 > x_{(1)}$，此时指示函数 $I(\theta\le x_{(1)}) = 0$，分子恒为 $0$，故 $\lambda = 0$。
3. **处理 $\lambda$ 退化并列**：$\lambda$ 只取 $0$ 和 $1$ 两个值。严格按 $\lambda<1$ 只拒绝 $\{X_{(1)}<\theta_0\}$，但该事件在 $H_0$ 下概率为 $0$（水平为 $0$，白白浪费了 $\alpha$ 的功效预算）。为了把水平用足到 $\alpha$，需在 $\lambda=1$ 的并列区域补充排序规则：自然按 $X_{(1)}$ 偏小继续扩大拒绝域至 $\{X_{(1)} < c\}$（$c > \theta_0$）。
4. **由水平 $\alpha$ 定 $c$ 并求功效函数**：
   对任意 $\theta < c$，反面事件为：

   $$
   P_\theta(X_{(1)} \ge c) = \prod_{i=1}^n P_\theta(X_i \ge c) = \left(\frac{1-c}{1-\theta}\right)^n,
   $$

   故 $\pi(\theta) = P_\theta(X_{(1)} < c) = 1 - \left(\dfrac{1-c}{1-\theta}\right)^n$；若 $\theta \ge c$，必然有 $X_{(1)} > \theta \ge c$，故 $\pi(\theta) = 0$。
   在 $\theta \ge \theta_0$ 上，$(1-c)/(1-\theta)$ 随 $\theta$ 增大而增大，故 $\pi(\theta)$ 递减，最大值在边界 $\theta=\theta_0$ 处取到！令 $\pi(\theta_0) = \alpha$：

   $$
   1 - \left(\frac{1-c}{1-\theta_0}\right)^n = \alpha \implies c = 1 - (1-\theta_0)(1-\alpha)^{1/n}.
   $$

   把 $1-c = (1-\theta_0)(1-\alpha)^{1/n}$ 代回 $\pi(\theta)$，立刻化简出漂亮的结果：

   $$
   \pi(\theta) = \begin{cases} 1 - (1-\alpha)\left(\dfrac{1-\theta_0}{1-\theta}\right)^n, & \theta < c, \\[2mm] 0, & \theta \ge c. \end{cases}
   $$

### 例 4：期末卷 5（单因素方差分析的 LRT）

$m$ 个等方差正态总体均值相等的 LRT，利用正态似然捷径最终化简为 $F = \dfrac{SS_A/(m-1)}{SS_e/(N-m)} \sim F_{m-1,N-m}$，完整慢动作推导见 [线性回归-做题版](线性回归-做题版.md) 题型 10。

---

## 题型 9：UMP 检验（一致最优势检验）

### 先懂概念：什么是“最优势”和“一致最优势”？

- **简单对简单（$H_0:\theta=\theta_0 \leftrightarrow H_1:\theta=\theta_1$）**：在所有水平 $\le\alpha$ 的检验中，在 $\theta_1$ 处功效最大的检验叫**最优势检验（MP 检验）**。
- **复合备择（$H_1:\theta\in\Theta_1$）**：如果同一个水平 $\alpha$ 检验，对**每一个** $\theta\in\Theta_1$ 同时达到最大功效，它就是**一致最优势检验（UMP 检验）**。

### 核心武器 1：Neyman–Pearson 引理（逐点不等式零跳步证明）

检验简单对简单 $H_0:f_0 \leftrightarrow H_1:f_1$。**NP 检验 $\varphi^*(\boldsymbol x)$** 定义为：

$$
\varphi^*(\boldsymbol x) = \begin{cases} 1, & f_1(\boldsymbol x) > k f_0(\boldsymbol x), \\ r(\boldsymbol x), & f_1(\boldsymbol x) = k f_0(\boldsymbol x), \\ 0, & f_1(\boldsymbol x) < k f_0(\boldsymbol x), \end{cases}
$$

其中常数 $k\ge 0$ 与等号处随机化概率使 $E_0[\varphi^*] = \alpha$。

**为什么它一定比任意其他水平 $\le\alpha$ 的检验 $\varphi$ 功效更高？**
只看一个神奇的逐点乘积：$(\varphi^*(\boldsymbol x) - \varphi(\boldsymbol x))(f_1(\boldsymbol x) - k f_0(\boldsymbol x))$。因为任何检验都满足 $0 \le \varphi(\boldsymbol x) \le 1$，把样本空间分三块逐一验证：
1. 若 $f_1 > k f_0$：此时 $\varphi^* = 1 \ge \varphi$，两个括号都是**非负**，乘积 $\ge 0$；
2. 若 $f_1 < k f_0$：此时 $\varphi^* = 0 \le \varphi$，两个括号都是**非正**，负负得正，乘积仍 $\ge 0$；
3. 若 $f_1 = k f_0$：第二个括号直接等于 $0$，乘积 $= 0$。

因此**在整个样本空间上处处成立** $(\varphi^* - \varphi)(f_1 - k f_0) \ge 0$！两边对 $\boldsymbol x$ 积分（离散则求和）：

$$
\int (\varphi^*-\varphi)f_1\,d\boldsymbol x - k\int (\varphi^*-\varphi)f_0\,d\boldsymbol x \ge 0
\implies E_1\varphi^* - E_1\varphi \ge k(E_0\varphi^* - E_0\varphi).
$$

因为 $k\ge 0$，且 $E_0\varphi^* = \alpha \ge E_0\varphi$（$\varphi$ 水平不超过 $\alpha$），所以右边 $\ge 0$，即 **$E_1\varphi^* \ge E_1\varphi$**，证明完毕！

### 核心武器 2：单参数指数族的 UMP 结论与“复合单侧 4 步证明骨架”

若密度属于单参数指数族 $f(x;\theta) = C(\theta)\exp\{Q(\theta)T(x)\}h(x)$，记充分统计量 $V = \sum_{i=1}^n T(X_i)$：
- 对 $H_0:\theta\le\theta_0 \leftrightarrow H_1:\theta>\theta_0$：
  - $Q(\theta)$ **严格递增** $\implies$ UMP 检验为 **$V$ 大拒绝**（$\{V>c\}$，离散时在 $V=c$ 随机化）；
  - $Q(\theta)$ **严格递减** $\implies$ UMP 检验为 **$V$ 小拒绝**（$\{V<c\}$）。
- 对 $H_0:\theta\ge\theta_0 \leftrightarrow H_1:\theta<\theta_0$：上述方向全部反过来。
- 对**双侧检验** $H_1:\theta\ne\theta_0$：一般**不存在 UMP 检验**（因为向右偏需要右尾最优势、向左偏需要左尾最优势，两头无法兼得；加上“无偏”条件后才存在 UMPU 检验）。

!!! tip "考场大题要求“证明它是 UMP 检验”时的标准 4 步骨架"
    1. **降维成简单对简单**：任取固定备择点 $\theta_1 \in \Theta_1$（如 $\theta_1>\theta_0$），先只考虑子问题 $H_0':\theta=\theta_0$ vs $H_1':\theta=\theta_1$。
    2. **用 NP 引理化简似然比**：写出 $L(\theta_1)/L(\theta_0)$，利用 $Q(\theta_1)-Q(\theta_0)$ 的正负号，把 $\{L(\theta_1)/L(\theta_0)>k\}$ 等价化简为 $\{V>c\}$（或 $\{V<c\}$）。
    3. **指出与 $\theta_1$ 无关**：临界值 $c$ 仅由 $P_{\theta_0}(\text{拒绝})=\alpha$ 确定，整个拒绝域形式完全不依赖所选的 $\theta_1$，因此它对**所有** $\theta_1\in\Theta_1$ 都是 $H_0'$ 下的 MP 检验。
    4. **推广回复合 $H_0$ 收口**：验证功效函数 $\pi(\theta)$ 在 $\Theta_0$ 上单调，最大值在 $\theta_0$ 处恰为 $\alpha$，说明 $\varphi^*$ 对整个复合 $H_0$ 也是合法的水平 $\alpha$ 检验；而任意复合 $H_0$ 的水平 $\alpha$ 检验必然自动满足简单 $H_0'$ 的水平 $\alpha$ 条件，因此 $\varphi^*$ 在复合 $H_0$ 下仍一致最优势！

### 例：期末卷 6(iii)(iv)（指数分布速率 $\theta$ 的 UMP 检验）

> 设 $X_1,\dots,X_n \overset{\text{i.i.d.}}{\sim} \mathrm{Exp}(\theta)$，密度 $f(x;\theta) = \theta e^{-\theta x}$（$x>0,\ \theta>0$）。
> (iii) 求 $H_0:\theta\le\theta_0 \leftrightarrow H_1:\theta>\theta_0$ 的水平 $\alpha$ UMP 检验；
> (iv) 当 $\theta_0=10,\ \alpha=0.05,\ n=100$ 时，写出具体拒绝域并求 $\theta=15$ 时的功效。（附表 $\chi^2_{200,0.95}=168$）

**严格按 4 步骨架解答**：
**(iii)**
1. **先判方向**：$f(x;\theta) = \theta e^{(-\theta)x}$ 属指数族，$Q(\theta) = -\theta$ **严格递减**，$V = \sum_{i=1}^n X_i$，故应是 **$\sum X_i$ 偏小拒绝**（物理直觉：速率 $\theta$ 越大，平均寿命 $1/\theta$ 越短，总寿命 $\sum X_i$ 越小！）。
2. **任取 $\theta_1 > \theta_0$，写 NP 似然比**：

   $$
   \frac{L(\theta_1)}{L(\theta_0)} = \left(\frac{\theta_1}{\theta_0}\right)^n \exp\!\left\{-(\theta_1 - \theta_0)\sum_{i=1}^n x_i\right\}.
   $$

   因为 $\theta_1 - \theta_0 > 0$，指数前带负号，所以似然比是 $\sum x_i$ 的**严格减函数**。故

   $$
   \frac{L(\theta_1)}{L(\theta_0)} > k \iff \sum_{i=1}^n x_i < c.
   $$

3. **由 $\theta_0$ 处水平 $\alpha$ 定 $c$（与 $\theta_1$ 无关）**：由 [Topic2-做题版](Topic2-做题版.md) 题型 3 例 4，在任意 $\theta$ 下都有 $2\theta\sum X_i \sim \chi^2_{2n}$。在 $\theta=\theta_0$ 处令：

   $$
   P_{\theta_0}\!\left(\sum_{i=1}^n X_i < c\right) = P\!\left(2\theta_0\sum_{i=1}^n X_i < 2\theta_0 c\right) = P(\chi^2_{2n} < 2\theta_0 c) = \alpha.
   $$

   左尾面积为 $\alpha$ 即右尾面积为 $1-\alpha$，故 $2\theta_0 c = \chi^2_{2n,1-\alpha}$，解得

   $$
   c = \frac{\chi^2_{2n,1-\alpha}}{2\theta_0}.
   $$

   拒绝域 $\left\{\sum X_i < \dfrac{\chi^2_{2n,1-\alpha}}{2\theta_0}\right\}$ 完全不依赖 $\theta_1$。
4. **验证复合 $H_0$**：对任意 $\theta>0$，功效函数 $\pi(\theta) = P_\theta(\sum X_i < c) = P(\chi^2_{2n} < 2\theta c)$ 随 $\theta$ 严格递增，故 $\sup_{\theta\le\theta_0}\pi(\theta) = \pi(\theta_0) = \alpha$。因此该检验是 $H_0:\theta\le\theta_0 \leftrightarrow H_1:\theta>\theta_0$ 的水平 $\alpha$ UMP 检验。

**(iv)** 代入 $n=100$（$2n=200$）、$\theta_0=10$、$\alpha=0.05$（$\chi^2_{200,0.95}=168$）：

$$
c = \frac{168}{2\times 10} = 8.4 \implies \text{当 } \sum_{i=1}^{100} x_i < 8.4 \text{ 时拒绝 } H_0.
$$

当真值 $\theta=15$ 时，功效为：

$$
\pi(15) = P(\chi^2_{200} < 2\times 15\times 8.4) = P(\chi^2_{200} < 252) \approx 0.993.
$$

!!! warning "易错点"
    - **别把下侧 $\alpha$ 写成 $\chi^2_{2n,\alpha}$**：左尾面积为 $\alpha$ 时，右尾面积是 $1-\alpha$，按上侧分位数记号应写作 $\chi^2_{2n,1-\alpha}$（即 $\chi^2_{200,0.95}$）。
    - **一定要看清 $Q(\theta)$ 符号**：指数分布 $Q(\theta)=-\theta$ 是减函数，正态方差 $Q(\sigma^2)=-\frac{1}{2\sigma^2}$ 是增函数，不要凭感觉猜方向。

---

## 题型 10：假设检验与置信区间的对偶互推

### 核心定理与一行证明

假设检验和置信区间本质上是**同一枚硬币的两面**：
- **由检验造置信集合**：对每个候选值 $\theta_0$，设 $A(\theta_0)$ 是水平 $\alpha$ 检验 $H_0:\theta=\theta_0$ 的**接受域**（满足 $P_{\theta_0}(\boldsymbol X\in A(\theta_0)) \ge 1-\alpha$）。拿到数据 $\boldsymbol x$ 后，把**所有不被拒绝的 $\theta_0$** 收集成集合 $C(\boldsymbol x) = \{\theta_0 : \boldsymbol x \in A(\theta_0)\}$。那么对任意真实参数 $\theta$：

  $$
  P_\theta\big(\theta \in C(\boldsymbol X)\big) = P_\theta\big(\boldsymbol X \in A(\theta)\big) \ge 1-\alpha,
  $$

  故 $C(\boldsymbol X)$ 自动就是一个 $1-\alpha$ 置信集合（多数情况下是置信区间）！
- **由置信区间造检验**：若 $[L(\boldsymbol X), U(\boldsymbol X)]$ 是 $\theta$ 的 $1-\alpha$ 置信区间，则“当 $\theta_0 \notin [L(\boldsymbol X), U(\boldsymbol X)]$ 时拒绝 $H_0:\theta=\theta_0$”自动是一个水平 $\alpha$ 双侧检验。
- **单侧检验与单侧置信限的精确对应**：
  - 右侧检验 $H_0:\theta\le\theta_0 \leftrightarrow H_1:\theta>\theta_0$ $\longleftrightarrow$ $1-\alpha$ **置信下限** $\hat\theta_L$（逻辑：如果连参数的最低底线 $\hat\theta_L$ 都大于 $\theta_0$，就拒绝 $\theta\le\theta_0$！）；
  - 左侧检验 $H_0:\theta\ge\theta_0 \leftrightarrow H_1:\theta<\theta_0$ $\longleftrightarrow$ $1-\alpha$ **置信上限** $\hat\theta_U$（逻辑：如果连最高上限 $\hat\theta_U$ 都小于 $\theta_0$，就拒绝 $\theta\ge\theta_0$！）。

**用法举例**：在 [Topic4-做题版](Topic4-做题版.md) 题型 2 例 1（期末卷 1(v)）中，算出 $\mu_1-\mu_2$ 的 $95\%$ 置信区间为 $[-3.91, 2.04]$，它包含了 $0$，因此立即可知在 $\alpha=0.05$ 水平下双侧 $t$ 检验不拒绝 $H_0:\mu_1=\mu_2$。（前提是区间与检验使用同一套接受域/统计量，不能混搭不同方法。）

---

# 全章总复盘：考场选型、题型总览与自测

学完全部 10 个题型后，现在可以把整章串成一张完整的考场地图。

## 1. 考场 4 步选型决策树

拿到一道参数假设检验题，按顺序判断：

1. **问概念、功效、临界值、$p$ 值或反推样本量？**
   - 写假设/判简单复合 → **题型 1**；算功效函数/两类错误 → **题型 2**；算 $p$ 值 → **题型 3**；按功效要求解 $n$（两次标准化） → **题型 6**。
2. **明确是正态总体（单样本或两样本）的常规检验？**
   - 单正态（$\mu$ 用 $z/t$，$\sigma^2$ 用 $\chi^2_{n-1}/\chi^2_n$） → **题型 4**；
   - 两正态（方差已知 $z$；等方差合并 $t$；方差比 $F$；同一批测两次必须成对 $t$；$\mu_1=k\mu_2$ 现凑 $t$；方差不等大样本 $z$） → **题型 5**。
3. **是二项分布 / 泊松分布 / 一般总体大样本检验？**
   - 小样本二项用精确分布或随机化 $(c,r)$；大样本用 CLT，**分母用 $H_0$ 下的已知 $p_0$（或 $\lambda_0$）** → **题型 7**。
4. **要求“推导似然比检验 / UMP 检验”或与置信区间互推？**
   - 推导 LRT（单侧复合 $H_0$ 分情况讨论；无精确分布则用 Wilks $-2\ln\lambda\approx\chi^2_t$） → **题型 8**；
   - 求/证 UMP（NP 引理 + 指数族 $Q(\theta)$ 单调性 + 4 步证明骨架） → **题型 9**；
   - 区间不含 $\theta_0\iff$ 拒绝 → **题型 10**。

## 2. 全章 10 大题型速认表

| 题型 | 一句话识别 | 对应作业 / 考题 |
|---|---|---|
| 1 写假设、简单/复合 | 想确立的放 $H_1$；分布唯一确定才算简单 | 去年 HW5-6，HW6-3 |
| 2 功效函数、两类错误、临界值 | $\pi(\theta)=P_\theta(\text{拒绝})$，单调时边界取 $\alpha$ | 去年 HW5-7，HW5-8 |
| 3 $p$ 值 | $H_0$ 下至少一样极端的概率，$p\le\alpha$ 拒绝 | 去年 HW5-10 |
| 4 单个正态总体检验 | $z$、$t$、$\chi^2_{n-1}$、$\chi^2_n$ | 期末卷 1(iii)，去年 HW5-10，HW6-5 |
| 5 两个正态总体检验 | 两样本 $t$、$F$、成对 $t$、线性组合凑 $t$ | 期末卷 1(iv)(vi)/3/4，去年 HW6-2/4 |
| 6 求样本量使功效达标 | $H_0$ 定临界、$H_1$ 标准化、注意 $-z_\beta$ 翻号 | 去年 HW5-8(iii)(iv)，HW5-9，HW6-1 |
| 7 二项分布与大样本检验 | 精确/随机化 $(c,r)$；大样本分母用 $p_0$ | 去年 HW6-1，HW6-3 |
| 8 似然比检验（LRT） | $\lambda=\sup_{H_0}L/\sup L$，大样本 $-2\ln\lambda\approx\chi^2_t$ | 去年 HW6-5/6/7，期末卷 5 |
| 9 UMP 检验 | NP 引理 + 指数族 $Q(\theta)$ 单调方向 + 4 步骨架 | 期末卷 6 |
| 10 检验与置信区间互推 | 接受域与置信集对偶；右侧检验对应置信下限 | 课件定理，期末卷 1(v) |

## 3. 合上讲义试一试：5 道高频自测

1. 设指数分布速率 $\theta$，检验 $H_0:\theta\ge\theta_0 \leftrightarrow H_1:\theta<\theta_0$。应在总寿命 $\sum X_i$ 的哪一侧拒绝？怎样用 $\chi^2_{2n}$ 定临界值？
2. 做双侧 $z$ 检验 $H_0:\mu=\mu_0$ 时，为什么计算备择点 $\mu_1$ 处的功效不能继续把 $Z_0=\sqrt{n}(\bar X-\mu_0)/\sigma$ 当作零均值标准正态？
3. 为什么大样本检验比例 $H_0:p=p_0$ 时分母用 $\sqrt{p_0(1-p_0)/n}$，而构造 $p$ 的置信区间时分母却用 $\sqrt{\hat p(1-\hat p)/n}$？
4. 对正态总体（$\sigma$ 已知）做单侧复合假设 $H_0:\mu\le\mu_0 \leftrightarrow H_1:\mu>\mu_0$ 的似然比检验，如果样本均值 $\bar x < \mu_0$，似然比 $\lambda$ 等于多少？
5. 为什么单参数指数族的双侧检验 $H_0:\theta=\theta_0 \leftrightarrow H_1:\theta\ne\theta_0$ 一般不存在 UMP 检验？

??? tip "推导提示与核对"
    1. 速率 $\theta$ 越小平均寿命 $1/\theta$ 越长，因此总寿命 $S=\sum X_i$ **偏大**支持 $H_1$（也可用 $Q(\theta)=-\theta$ 递减 + $H_1$ 为 $<$，负负得正得 $S$ 大拒绝）。在边界 $2\theta_0 S\sim\chi^2_{2n}$，拒绝域为 $S > \chi^2_{2n,\alpha}/(2\theta_0)$。功效 $P(\chi^2_{2n}>2\theta c)$ 随 $\theta$ 增大而减小，故在 $\theta\ge\theta_0$ 上最大值在边界 $\theta_0$ 处恰为 $\alpha$。
    2. 在真值 $\mu_1$ 下，$Z_0 = \frac{\sqrt{n}(\bar X-\mu_1)}{\sigma} + \frac{\sqrt{n}(\mu_1-\mu_0)}{\sigma} = Z + \delta$，均值偏移了 $\delta=\sqrt{n}(\mu_1-\mu_0)/\sigma$，因此 $\pi(\mu_1) = \Phi(-z_{\alpha/2}-\delta) + 1 - \Phi(z_{\alpha/2}-\delta)$。
    3. 假设检验的统计量分布是在“假定 $H_0:p=p_0$ 为真”下计算的，$p_0$ 已知可直接用；置信区间没有原假设，只能用相合估计 $\hat p$ 替换分母并借助 Slutsky 定理。
    4. $\lambda = 1$！因为全空间无约束 MLE $\bar x$ 本身已经落在 $\Theta_0=(-\infty,\mu_0]$ 内，受限最大似然等于全局最大似然，比值恒为 $1$，自然不会拒绝 $H_0$。
    5. 针对右侧备择点 $\theta_1>\theta_0$，NP 引理给出的最优势检验把全部水平 $\alpha$ 放在右尾；针对左侧备择点 $\theta_2<\theta_0$，最优势检验把全部 $\alpha$ 放在左尾。两者冲突，没有任何水平 $\alpha$ 检验能同时在左右两侧都击败各自的单侧最优势检验。

## 4. 概念题速记

- **不拒绝 ≠ 证明为真**：检验结论只有“拒绝 $H_0$”或“不拒绝 $H_0$”。
- **两类错误与 NP 原则**：第一类错误弃真（概率上界为显著性水平 $\alpha$），第二类错误取伪（概率 $\beta=1-$ 功效）；固定 $n$ 时两者此消彼长，NP 原则先控制第一类错误再最大化功效。
- **$p$ 值的本质**：$H_0$ 成立时出现“至少如此极端数据”的概率，$p\le\alpha$ 拒绝；**绝不是 $H_0$ 为真的概率**。
- **随机化检验**：离散分布凑不出精确水平 $\alpha$ 时，在临界点 $T=c$ 上以概率 $r$ 拒绝，把水平精确用满。
- **正态 LRT 与方差双侧检验的细微差别**：常见正态均值和均值差的 LRT 精确等价于 $z,t,F$ 检验；方差的双侧 LRT 严格导出的是卡方上的非等尾临界点，不能将等尾卡方检验与严格 LRT 混为一谈。
- **Wilks 定理前提**：$-2\ln\lambda\xrightarrow{d}\chi^2_t$（$t=\dim\Theta-\dim\Theta_0$）要求满足正则条件（如支撑集不依赖参数、真值在参数空间内点），支持复合 $H_0$。
- **NP 引理、UMP 与 UMPU**：简单对简单最优势检验由 NP 引理给出；单参数指数族单侧问题有 UMP；双侧问题一般无 UMP，限定在“无偏检验（$\Theta_1$ 上功效处处 $\ge\alpha$）”类中才有 UMPU 检验。

---

## 5. 推导后的全章公式检查卡

| 检验类型 | 检验统计量 | $H_0$ 边界下分布 / 关键公式 |
|---|---|---|
| 单正态均值（$\sigma$ 已知） | $Z=\dfrac{\sqrt{n}(\bar X-\mu_0)}{\sigma}$ | $N(0,1)$ |
| 单正态均值（$\sigma$ 未知） | $T=\dfrac{\sqrt{n}(\bar X-\mu_0)}{S}$ | $t_{n-1}$ |
| 单正态方差（$\mu$ 未知 / 已知） | $\dfrac{(n-1)S^2}{\sigma_0^2}$ / $\dfrac{\sum(X_i-\mu)^2}{\sigma_0^2}$ | $\chi^2_{n-1}$ / $\chi^2_n$ |
| 两正态均值差（等方差未知） | $T=\dfrac{\bar X-\bar Y}{S_w\sqrt{1/m+1/n}}$ | $t_{m+n-2}$ |
| 两正态方差比 | $F=\dfrac{S_X^2}{S_Y^2}$ | $F_{m-1,n-1}$ |
| 成对数据 $t$ 检验 | $T=\dfrac{\sqrt{n}\,\bar D}{S_D}$ | $t_{n-1}$ |
| 线性组合 $\mu_1=k\mu_2$ | $T=\dfrac{\bar X-k\bar Y}{S_w\sqrt{1/m+k^2/n}}$ | $t_{m+n-2}$ |
| 大样本比例 / Poisson 检验 | $\dfrac{T-np_0}{\sqrt{np_0(1-p_0)}}$ / $\dfrac{\sqrt{n}(\bar X-\lambda_0)}{\sqrt{\lambda_0}}$ | $\approx N(0,1)$（分母用 $H_0$ 参数！） |
| 似然比检验（大样本 Wilks） | $-2\ln\lambda = -2\ln\dfrac{\sup_{H_0}L}{\sup L}$ | $\approx \chi^2_{\dim\Theta-\dim\Theta_0}$ |
| 指数分布速率 UMP（$H_1:\theta>\theta_0$） | $\sum X_i < \dfrac{\chi^2_{2n,1-\alpha}}{2\theta_0}$ 拒绝 | $2\theta\sum X_i\sim\chi^2_{2n}$ |
| 右侧 $z$ 检验功效函数 | $\pi(\mu)=\Phi\!\left(\dfrac{\sqrt{n}(\mu-\mu_0)}{\sigma}-z_\alpha\right)$ | 双侧：$\Phi(-z_{\alpha/2}-\delta)+1-\Phi(z_{\alpha/2}-\delta)$ |
| 单侧 $z$ 检验样本量（功效 $\ge 1-\beta$） | $n \ge \dfrac{\sigma^2(z_\alpha+z_\beta)^2}{(\mu_1-\mu_0)^2}$ | 向上取整（双侧近似换 $z_{\alpha/2}$） |
