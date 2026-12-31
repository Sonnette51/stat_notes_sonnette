---
title: Topic 4 置信区间与置信域
tags:
  - 数理统计
  - 区间估计
  - 置信区间
  - 枢轴量法
  - 置信域
aliases:
  - 置信区间
  - 区间估计
  - Topic4
---

# Topic 4：置信区间与置信域（Confidence Intervals and Confidence Regions）

!!! abstract "本文在课程体系中的位置"
    这是课程提纲里的 **Topic 4：置信区间与置信域**，紧接着 [Topic3-点估计](Topic3-点估计.md) 之后展开——[Topic3-点估计](Topic3-点估计.md) 第 1.1 节末尾明确说过"参数估计分为点估计和区间估计两大类，本文（指 Topic3）只讨论点估计，区间估计是置信区间，是后续内容"，本文就是那个"后续内容"。Topic 4 完整提纲一共四节：
    1. **基本概念**（置信区间、置信限、置信域的定义；可靠度与精度）——已整理
    2. **构造置信区间的方法——枢轴量法（Pivot Variable Method）**——已整理
    3. **近似置信区间（Approximate Confidence Intervals）**——已整理
    4. **置信域（Confidence Regions，多维参数情形的深入展开）**——已整理

    至此，Topic 4 提纲的四节全部整理完毕。如果后续课程材料继续补充 Topic 4 的内容（比如更多例题或习题课材料），会直接追加在本文后面，不再另开新文件——沿用 [Topic3-点估计](Topic3-点估计.md) 已经采用的同一套做法，避免"一个头一个尾"的跨文件引用问题。

!!! note "与 [Topic2-数理统计基础](Topic2-数理统计基础.md)、[Topic3-点估计](Topic3-点估计.md) 的关系"
    本文大量直接使用前两个 Topic 已经建立好的工具，提前说明，后文不再逐一重复解释：
    - **抽样分布**：本文反复用到 $\bar X\sim N(\mu,\sigma^2/n)$、$(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$、$\sqrt n(\bar X-\mu)/S\sim t_{n-1}$ 这几条正态总体下的标准抽样分布结论——这些都是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 已经证明过的定理，本文直接引用，不再重新证明。
    - **充分统计量**：本文 2.7 节"如何寻找枢轴量"会提到"好的估计量往往是充分统计量的函数"，这个概念由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 正式定义。
    - **点估计 vs 区间估计**：[Topic3-点估计](Topic3-点估计.md) 1.1 节已经把"参数估计"分成点估计和区间估计两类，并且指出点估计的核心缺陷——"只是一个单点，不能直接反映精度/不确定性"。本文要解决的正是这个缺陷：用一个**区间**（而不是一个点）去估计参数，区间的长度本身就传达了不确定性的大小。
    - **符号沿用**：本文沿用 [Topic3-点估计](Topic3-点估计.md) 的记号——$\hat g(\theta)$ 表示 $g(\theta)$ 的点估计量，$\bar X,S^2$ 分别表示样本均值、样本方差（除以 $n-1$）。

!!! warning "重要提醒：本文的\"定义/定理/例\"编号独立计数"
    本文里出现的"定义 N""定理 N""例 N"，是 **Topic 4 内部独立重新计数**的结果（从 1 开始），跟 Topic 1、2、3 里同样编号的定义/定理/例题是完全不同的内容，请不要搞混。这套编号也**不是**照搬源 PPT 自己印在每张幻灯片上的编号（比如源 PPT 里"置信区间"的正式定义被标成"Definition 1"，"置信限"被标成"Definition 3"，"置信域"被标成"Definition 4"——这是源 PPT 自己在 Topic 4 内部的编号，但因为本文还插入了"可靠度""精度"等没有单独定义编号的概念，本文重新顺次编号，遇到对应位置会注明"源 PPT 标号"方便核对幻灯片）。

---

# 第一部分：基本概念

## 1.1 从点估计到区间估计：统计推断框架的回顾

!!! tip "简要回顾"
    [Topic3-点估计](Topic3-点估计.md) 1.1 节给出过"统计推断"的总体框架：基于一个随机样本 $X_1=x_1,\ldots,X_n=x_n$，对总体（或者总体的某个参数 $\theta$、某个函数 $g(\theta)$）做推断。**参数估计**分两大类：
    - **点估计**（[Topic3-点估计](Topic3-点估计.md) 的主题）：用一个统计量 $\hat g(\boldsymbol X)$ 给出一个具体的数值，作为 $g(\theta)$ 的估计。
    - **区间估计**（本文的主题）：用**一对**统计量 $\hat g_1(\boldsymbol X)\leq\hat g_2(\boldsymbol X)$ 给出一个区间 $[\hat g_1(\boldsymbol X),\hat g_2(\boldsymbol X)]$，作为 $g(\theta)$ 的估计。

!!! important "定义 1（区间估计 / 置信区间，初步版本）"
    设 $\boldsymbol X=(X_1,\cdots,X_n)$ 是来自总体 $\{f(x,\theta):\theta\in\Theta\}$ 的随机样本，$g(\theta)$ 是待估参数的某个函数。任意一对统计量 $\hat g_1(\boldsymbol X),\hat g_2(\boldsymbol X)$，只要满足 $\hat g_1(\boldsymbol X)\leq\hat g_2(\boldsymbol X)$，给出的区间 $\big[\hat g_1(\boldsymbol X),\hat g_2(\boldsymbol X)\big]$ 就被称为 $g(\theta)$ 的一个**区间估计（interval estimate）**，也叫**置信区间（confidence interval）**。

!!! note "点估计的缺陷，是区间估计存在的理由"
    [Topic3-点估计](Topic3-点估计.md) 1.2 节已经提过点估计的一个核心问题：**点估计只是一个单点，不能直接告诉我们这个估计有多可靠**——同一个参数，换一次抽样就会得到一个不同的点估计值，单看一个点完全看不出"这个估计值离真值可能差多远"。区间估计用一个**区间的长度**自带了"不确定性"的信息：区间越短，说明（在给定可靠程度下）我们对参数的把握越精确；区间越长，说明把握越粗略。这是本文要正式展开的核心思想。

---

## 1.2 一个例子：香港儿童身高的置信区间

!!! note "例 1：身高数据的置信区间（直观引入，暂不证明）"
    源 PPT 用一个模拟例子直观引入置信区间：假设总体是香港 18 岁儿童的身高，总体均值记为 $\mu$。从总体里抽一个样本量 $n=100$ 的随机样本，算出样本均值 $\bar X$ 和样本方差 $S^2$，构造区间

    $$
    \Big[\bar X-1.96\,S/\sqrt n,\ \bar X+1.96\,S/\sqrt n\Big].
    $$

    配图直观展示了三件事：（1）总体本身的分布（一个以真值 $\mu$ 为中心的近似正态形状的直方图）；（2）抽样分布——把"抽一个 $n=100$ 的样本、算样本均值"这件事重复很多次，$\bar X$ 的取值会高度集中在 $\mu$ 附近，比总体本身的离散程度小得多（这正是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 证明过的 $\mathrm{Var}(\bar X)=\sigma^2/n$ 的直观体现）；（3）以某一次具体抽样得到的 $\bar X$ 为中心，画出区间 $[\bar X-1.96S/\sqrt n,\bar X+1.96S/\sqrt n]$，这个区间盖住了真值 $\mu$（用一条红色线段表示）。

    这个具体的数值"1.96"从哪里来、为什么是这个数，本文 2.1 节会给出完整推导——这里只是先直观感受"区间估计长什么样"。

## 1.3 哪个区间更好：长度的问题

!!! note "三个不同的区间，哪个更好"
    源 PPT 给出三幅并排的图，画的是同一组抽样分布下，三个**长度不同**的区间（都以同一个样本均值为中心，但宽度不一样）。配文只有一句话："we need to consider the length of the CI"（我们需要考虑置信区间的长度）。这是引出下文"可靠度"和"精度"两个概念的过渡句，源材料本身没有在这里给出进一步分析——道理很直观：区间越长，越容易盖住真值（可靠度高），但区间长度本身传递的信息量也越少（精度低）；这个权衡关系，会在 1.5 节正式定义后展开讨论。

## 1.4 置信区间本身是随机的：一次模拟实验

!!! important "例 2：置信区间的随机性——1000 次重复抽样模拟"
    源 PPT 给出一次模拟实验，直观说明"置信区间是随机的"这件事：仍然是香港儿童身高的例子，重复抽样 1000 次（每次样本量 $n=100$），每次都构造一个区间，然后看这 1000 个区间里有多大比例真的盖住了真值 $\mu$（图中真值用一条竖直蓝线标出，盖住真值的区间画成灰色，没盖住的画成红色）：

    | 区间公式 | 覆盖真值的比例 |
    | --- | --- |
    | $[\bar X-1.96\,S/\sqrt n,\ \bar X+1.96\,S/\sqrt n]$ | **94.7%** |
    | $[\bar X-0.5\,S/\sqrt n,\ \bar X+0.5\,S/\sqrt n]$ | **38.2%** |

    两个核心观察：
    - **置信区间是随机的**——区间的两个端点都是统计量（样本的函数），换一次抽样，端点的具体数值就会变，区间在数轻轨上"左右移动、变宽变窄"。
    - **系数（1.96 还是 0.5）直接决定了覆盖比例**：系数越大，区间越宽，覆盖真值的比例越高；系数越小，区间越窄，覆盖比例越低。94.7% 这个数字已经非常接近"理论上应该是 95%"——这不是巧合，2.1 节会证明：用 1.96（也就是标准正态分布的 $0.975$ 分位数 $z_{0.025}$）这个系数，理论覆盖概率精确等于 95%，94.7% 只是因为只做了 1000 次模拟，存在模拟误差。

---

## 1.5 区间估计的两个评价标准：可靠度与精度

!!! important "定义 2（可靠度，Reliability）与定义 3（精度，Precision）"
    设 $\theta$（或其函数 $g(\theta)$）是一维参数，$[\hat g_1(\boldsymbol X),\hat g_2(\boldsymbol X)]$ 是它的一个区间估计。

    **可靠度（reliability）**：区间盖住真值 $g(\theta)$ 的概率

    $$
    P\big(g(\theta)\in[\hat g_1(\theta),\hat g_2(\theta)]\big).
    $$

    **精度（precision）**：区间长度的期望（往往依赖于样本量 $n$）

    $$
    E\big[\hat g_2(\theta)-\hat g_1(\theta)\big].
    $$

    这里精度是用"期望长度越小，精度越高"来定义的——跟"可靠度越高越好"是同一个方向上的描述习惯（数值越大代表越好的是"可靠度"，数值越**小**代表越好的是"期望长度"，但都统称为"评价精度好坏的指标"）。

!!! important "可靠度和精度不能同时达到最优：Neyman 的处理思路"
    这是区间估计理论里最核心的一条权衡关系：
    - **可靠度和精度无法同时优化**——区间越宽，可靠度越高，但（期望）长度也越长，精度就越差；反过来，缩短区间能提高精度，但会牺牲可靠度。1.4 节的模拟（系数 1.96 vs 0.5）已经直观验证了这一点。
    - **Neyman 提出的处理原则**：先固定一个可靠度的下限（比如要求可靠度不低于某个给定水平 $1-\alpha$），在满足这个下限的所有区间里，去找精度最高（即期望长度最短）的那一个。

---

## 1.6 置信区间的正式定义

!!! important "定义 4（置信区间，源 PPT 标号 Definition 1）"
    设 $\boldsymbol X=(X_1,\cdots,X_n)$ 是来自总体 $f(x;\theta)$（$\theta\in\Theta\subseteq\mathbb R$）的随机样本。给定 $0<\alpha<1$，如果一对统计量 $\hat\theta_1(\boldsymbol X),\hat\theta_2(\boldsymbol X)$ 满足

    $$
    P_\theta\big(\hat\theta_1(\boldsymbol X)\leq\theta\leq\hat\theta_2(\boldsymbol X)\big)\geq1-\alpha,\qquad\forall\,\theta\in\Theta,
    $$

    那么 $\big[\hat\theta_1(\boldsymbol X),\hat\theta_2(\boldsymbol X)\big]$ 被称为 $\theta$ 的一个**置信水平（confidence level）为 $1-\alpha$ 的置信区间**。而

    $$
    \inf_{\theta\in\Theta}P_\theta\big(\hat\theta_1(\boldsymbol X)\leq\theta\leq\hat\theta_2(\boldsymbol X)\big)
    $$

    被称为这个置信区间的**置信系数（confidence coefficient）**。

!!! note "\"随机区间\"这个措辞，以及\"置信水平\"跟\"置信系数\"的细微差别"
    定义里出现的 $[\hat\theta_1(\boldsymbol X),\hat\theta_2(\boldsymbol X)]$ 被称为一个**随机区间（random interval）**——强调它的两个端点都是统计量，即样本 $\boldsymbol X$（尚未代入具体观测值之前）的函数，因而本身是随机的；这跟 [Topic3-点估计](Topic3-点估计.md) 反复强调"估计量是公式、估计值是代入数据后的数字"是同一种区分方式。

    "置信水平 $1-\alpha$"和"置信系数"理论上可能不是同一个数：定义要求覆盖概率**对所有** $\theta\in\Theta$ **都不低于** $1-\alpha$，而置信系数是这个覆盖概率**关于 $\theta$ 取下确界（infimum）**之后的结果。如果覆盖概率本身不依赖 $\theta$（这是后文大多数例子的情形，因为枢轴量的分布不依赖 $\theta$），那么置信系数就精确等于置信水平 $1-\alpha$；但如果覆盖概率依赖 $\theta$（比如某些离散分布场景下，置信区间的精确覆盖概率会随 $\theta$ 抖动），置信系数可能严格小于 $1-\alpha$（这也是为什么定义里用"$\geq1-\alpha$"而不是"$=1-\alpha$"）。

---

## 1.7 一个完整的例子：正态总体下置信系数与精度的计算

!!! important "例 3：$[\\bar X-kS/\\sqrt n,\\bar X+kS/\\sqrt n]$ 的置信系数与精度"
    设 $\boldsymbol X=(X_1,\cdots,X_n)$ 是来自 $N(\mu,\sigma^2)$（$\mu\in\mathbb R,\sigma^2>0$ 都未知）的随机样本，$\bar X$ 和 $S^2=\sum_{i=1}^n(X_i-\bar X)^2/(n-1)$ 分别是样本均值和样本方差。令 $\theta=(\mu,\sigma^2)$，区间 $[\bar X-kS/\sqrt n,\bar X+kS/\sqrt n]$（$k>0$ 是一个待定常数）是 $\mu$ 的一个区间估计，求它的置信系数和精度。

!!! note "求解：置信系数"
    $$
    P_\theta\Big(\bar X-\frac{kS}{\sqrt n}\leq\mu\leq\bar X+\frac{kS}{\sqrt n}\Big)=P_\theta\Big(\Big\lvert\sqrt n(\bar X-\mu)/S\Big\rvert\leq k\Big)=P(\lvert T\rvert\leq k),
    $$

    其中 $T=\sqrt n(\bar X-\mu)/S\sim t_{n-1}$（这是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 已经证明过的标准结论：正态总体下，把 $\sigma$ 换成 $S$ 之后，标准化的样本均值服从自由度为 $n-1$ 的 $t$ 分布）。**这个概率不依赖 $\theta=(\mu,\sigma^2)$**——因为 $T$ 的分布是固定的 $t_{n-1}$ 分布，跟 $\mu,\sigma^2$ 取什么值无关，所以置信系数就精确等于 $P(\lvert T\rvert\leq k)$ 本身，不需要再对 $\theta$ 取下确界。

    **结论：给定样本量 $n$，$k$ 越大，$P(\lvert T\rvert\leq k)$ 越大，区间的可靠度（置信系数）越高。**

!!! note "求解：精度（期望长度）"
    区间长度是 $l_k=2kS/\sqrt n$，是一个随机量（因为 $S$ 是随机的），精度是它的期望：

    $$
    E(l_k)=\frac{2k}{\sqrt n}E(S).
    $$

    源材料直接给出了 $E(S)$ 的最终结果，没有展示推导过程——这里补一段推导（**补充内容，非源材料原文**）：

    由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$。记 $W=(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$，则 $S=\sigma\sqrt{W/(n-1)}=\dfrac{\sigma}{\sqrt{n-1}}\sqrt W$，所以

    $$
    E(S)=\frac{\sigma}{\sqrt{n-1}}E(\sqrt W).
    $$

    这里要用到**卡方分布"平方根"的期望公式**这一条标准结果（这是概率论里通过 Gamma 函数积分直接算出来的一个恒等式，本文这里只引用结论、不重新推导 Gamma 函数积分本身，因为那属于 [Topic2-数理统计基础](Topic2-数理统计基础.md) 或更基础课程的内容）：若 $W\sim\chi^2_k$，则

    $$
    E(\sqrt W)=\sqrt2\,\frac{\Gamma\!\big(\tfrac{k+1}2\big)}{\Gamma\!\big(\tfrac k2\big)}.
    $$

    代入 $k=n-1$：

    $$
    E(\sqrt W)=\sqrt2\,\frac{\Gamma(n/2)}{\Gamma((n-1)/2)}.
    $$

    于是

    $$
    E(S)=\frac{\sigma}{\sqrt{n-1}}\cdot\sqrt2\,\frac{\Gamma(n/2)}{\Gamma((n-1)/2)}=\frac{\sqrt2\,\sigma\,\Gamma(n/2)}{\sqrt{n-1}\,\Gamma((n-1)/2)}.
    $$

    代回精度公式：

    $$
    E(l_k)=\frac{2k}{\sqrt n}\cdot\frac{\sqrt2\,\sigma\,\Gamma(n/2)}{\sqrt{n-1}\,\Gamma((n-1)/2)}=\frac{2\sqrt2\,k\sigma\,\Gamma(n/2)}{\sqrt{n(n-1)}\,\Gamma((n-1)/2)},
    $$

    跟源材料给出的公式 $l_k=\dfrac{2\sqrt2k\sigma\Gamma(n/2)}{\sqrt{n(n-1)}\Gamma((n-1)/2)}$ **完全一致**（本文已核对过这条公式的正确性）。

!!! important "结论：可靠度与精度的权衡（trade-off）"
    给定样本量 $n$：
    - 想**提高可靠度**（置信系数），必须**增大 $k$**；
    - 想**提高精度**（缩短期望长度），必须**减小 $k$**（因为 $E(l_k)$ 关于 $k$ 是线性递增的，$k$ 越大，期望长度越长，精度越差）。
    - 这正是 1.5 节"可靠度与精度不能同时最优"这条一般性原则在本例中的具体体现。**Neyman 的处理原则**：先固定可靠度不低于给定水平 $1-\alpha$（即 $k$ 取到刚好让置信系数等于 $1-\alpha$ 的那个临界值），在这个约束下精度自然也就确定了，不需要再单独优化。

---

## 1.8 怎么理解置信区间：频率解释

!!! note "一个容易误解的问题"
    设 $\alpha=0.05$，$1-\alpha=0.95$。假设抽样之后，算出了 $\mu$ 的一个 95% 置信区间是 $[0.5,1.5]$。**能不能说"$0.5\leq\mu\leq1.5$ 这件事发生的概率大于 0.95"？**

    源材料把这个问题作为一个留白的思考题抛出来，正式的回答在下一段（1.9 节）给出。

## 1.9 置信区间的频率解释：随机区间 vs 观测区间

!!! important "区分\"抽样前\"和\"抽样后\""
    记 $\boldsymbol X=(X_1,\cdots,X_n)$ 为随机样本，$\boldsymbol x=(x_1,\cdots,x_n)$ 为一次具体抽样得到的观测值。
    - **抽样之前**：$[\hat\theta_1(\boldsymbol X),\hat\theta_2(\boldsymbol X)]$ 是一个**随机区间**——它的端点还没有被任何具体数据固定下来，仍然带有不确定性，谈"这个区间盖住 $\theta$ 的概率是多少"是有意义的。
    - **抽样之后**：把具体观测值 $\boldsymbol x$ 代入，得到 $[\hat\theta_1(\boldsymbol x),\hat\theta_2(\boldsymbol x)]$——这是一个**具体的、确定的数值区间（不再随机）**。$\theta$ 本身是一个（未知但确定的）常数，"$\theta$ 是否落在这个已经算出来的具体区间里"不是一个随机事件——它要么已经发生、要么没发生，**不存在中间状态的"概率"**。所以 1.8 节那个问题的答案是：**不能**这样说——"$0.5\leq\mu\leq1.5$ 的概率大于 0.95"这个表述，把一个已经是"是或否"的确定命题，错误地当成了一个还有不确定性的随机事件去谈概率。

!!! important "那 95% 到底在描述什么：频率解释"
    95% 描述的是**这个构造区间的方法/公式**在**长期重复使用**下的表现，不是"这一次具体算出来的区间"的性质。设想重复抽样 $N$ 次，每次都得到一组新的观测值 $\boldsymbol x^{(1)},\ldots,\boldsymbol x^{(N)}$，把同一个公式 $[\hat\theta_1(\cdot),\hat\theta_2(\cdot)]$ 套用到每一组观测值上，得到 $N$ 个具体区间 $[\hat\theta_1(\boldsymbol x^{(i)}),\hat\theta_2(\boldsymbol x^{(i)})]$（$i=1,\ldots,N$）。**置信系数 $\geq0.95$ 这件事保证的是：这 $N$ 个具体区间里，大约至少有 $0.95N$ 个会盖住真值 $\theta$**——这正是 1.4 节模拟实验里 1000 次重复、94.7% 覆盖率这个数字背后的精确含义。

---

## 1.10 置信限（Confidence Limit）

!!! important "定义 5（置信限，源 PPT 标号 Definition 3）"
    设 $\hat\theta_U(\boldsymbol X),\hat\theta_L(\boldsymbol X)$ 是两个统计量。给定 $0<\alpha<1$，如果

    $$
    P_\theta\big(\theta\leq\hat\theta_U(\boldsymbol X)\big)\geq1-\alpha,\qquad\forall\,\theta\in\Theta,
    $$

    那么 $\hat\theta_U(\boldsymbol X)$ 被称为置信水平 $1-\alpha$ 的**置信上限（upper confidence limit）**；如果

    $$
    P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\big)\geq1-\alpha,\qquad\forall\,\theta\in\Theta,
    $$

    那么 $\hat\theta_L(\boldsymbol X)$ 被称为置信水平 $1-\alpha$ 的**置信下限（lower confidence limit）**。

!!! note "为什么有时候只需要单侧限，不需要双侧区间"
    源材料给的两个例子说明了这种"只关心一侧"的实际场景：
    - **某种新材料的强度不低于某个值**——这里只关心"下限"，材料强度再高都不是问题，我们只想确保它不会太低，所以构造一个**置信下限** $\hat\theta_L$。
    - **某产品的次品率不超过某个值**——这里只关心"上限"，次品率越低当然越好，我们只想确保它不会太高，所以构造一个**置信上限** $\hat\theta_U$。

    跟双侧区间的精度评价方式对应：**$E(\hat\theta_U)$ 越小越精确**（上限卡得越紧，说明对"不会超过多少"的把握越精确）；**$E(\hat\theta_L)$ 越大越精确**（下限卡得越紧，说明对"至少有多少"的把握越精确）。

## 1.11 置信限拼起来就是置信区间

!!! important "定理 1（置信限与置信区间的关系，源 PPT 标号 Lemma 1）"
    设 $\hat\theta_L(\boldsymbol X)$ 是 $\theta$ 的一个置信水平为 $1-\alpha_1$ 的置信下限，$\hat\theta_U(\boldsymbol X)$ 是 $\theta$ 的一个置信水平为 $1-\alpha_2$ 的置信上限，并且 $\hat\theta_L(\boldsymbol X)\leq\hat\theta_U(\boldsymbol X)$。那么 $\big[\hat\theta_L(\boldsymbol X),\hat\theta_U(\boldsymbol X)\big]$ 是 $\theta$ 的一个置信水平为 $1-(\alpha_1+\alpha_2)$ 的置信区间。

!!! note "源材料只给了一张示意图，没有给出代数证明"
    源材料对这条结论只画了一张数轴示意图（$\hat\theta_L(\boldsymbol X)$ 左边标 $\alpha_1$，$\hat\theta_U(\boldsymbol X)$ 右边标 $\alpha_2$，中间标 $1-(\alpha_1+\alpha_2)$），没有写出对应的代数推导。下面补一段完整证明。

!!! tip "补充内容，非源材料原文：定理 1 的完整证明"
    要证明 $P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\big)\geq1-(\alpha_1+\alpha_2)$ 对所有 $\theta\in\Theta$ 成立。

    **第一步：把"区间盖住 $\theta$"的对立事件拆成两块。** 注意到

    $$
    \{\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\}^c=\{\theta<\hat\theta_L(\boldsymbol X)\}\cup\{\theta>\hat\theta_U(\boldsymbol X)\}.
    $$

    这是因为"$a\leq\theta\leq b$"不成立，等价于"$\theta<a$ 或者 $\theta>b$"（这两种情形互斥，因为 $a\leq b$）。

    **第二步：用并集的概率不超过各自概率之和（布尔不等式/Bonferroni 不等式）。**

    $$
    P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\big)^c=P_\theta\big(\theta<\hat\theta_L(\boldsymbol X)\big)+P_\theta\big(\theta>\hat\theta_U(\boldsymbol X)\big)-P_\theta\big(\theta<\hat\theta_L(\boldsymbol X)\text{ 且 }\theta>\hat\theta_U(\boldsymbol X)\big).
    $$

    由于 $\hat\theta_L(\boldsymbol X)\leq\hat\theta_U(\boldsymbol X)$，"$\theta<\hat\theta_L(\boldsymbol X)$ 且 $\theta>\hat\theta_U(\boldsymbol X)$"这件事不可能发生（不可能同时小于较小的端点又大于较大的端点），所以最后一项是 0，于是

    $$
    P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\big)^c=P_\theta\big(\theta<\hat\theta_L(\boldsymbol X)\big)+P_\theta\big(\theta>\hat\theta_U(\boldsymbol X)\big).
    $$

    **第三步：用定义 5 里的两个不等式控制右边两项。** 由 $\hat\theta_L$ 是置信水平 $1-\alpha_1$ 的下限：$P_\theta(\hat\theta_L(\boldsymbol X)\leq\theta)\geq1-\alpha_1$，取补集得 $P_\theta(\theta<\hat\theta_L(\boldsymbol X))\leq\alpha_1$。同理由 $\hat\theta_U$ 是置信水平 $1-\alpha_2$ 的上限，得 $P_\theta(\theta>\hat\theta_U(\boldsymbol X))\leq\alpha_2$。代入第二步的等式：

    $$
    P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\big)^c\leq\alpha_1+\alpha_2.
    $$

    **第四步：取补集得到结论。**

    $$
    P_\theta\big(\hat\theta_L(\boldsymbol X)\leq\theta\leq\hat\theta_U(\boldsymbol X)\big)\geq1-(\alpha_1+\alpha_2).
    $$

    这个不等式对**所有** $\theta\in\Theta$ 都成立（因为第三步用到的两条不等式本身就是对所有 $\theta$ 成立的），所以 $[\hat\theta_L(\boldsymbol X),\hat\theta_U(\boldsymbol X)]$ 确实是置信水平 $1-(\alpha_1+\alpha_2)$ 的置信区间。$\blacksquare$

---

## 1.12 置信域（Confidence Region）

!!! important "定义 6（置信域，源 PPT 标号 Definition 4）"
    设 $\mathcal F=\{f(x;\boldsymbol\theta):\boldsymbol\theta\in\Theta\}$ 是一个带参数 $\boldsymbol\theta=(\theta_1,\cdots,\theta_k)\in\Theta\subseteq\mathbb R^k$（$k\geq2$）的分布族，$\boldsymbol X=(X_1,\cdots,X_n)$ 是来自 $f(x;\boldsymbol\theta)$ 的随机样本。设 $S(\boldsymbol X)$ 是一个统计量，满足：
    1. 对每一个 $\boldsymbol X$，$S(\boldsymbol X)$ 是 $\Theta$ 的一个子集；
    2. 给定 $0<\alpha<1$，$P_{\boldsymbol\theta}\big(\boldsymbol\theta\in S(\boldsymbol X)\big)\geq1-\alpha,\ \forall\boldsymbol\theta\in\Theta$。

    那么 $S(\boldsymbol X)$ 被称为 $\boldsymbol\theta$ 的一个置信水平为 $1-\alpha$ 的**置信域（confidence region）**，$\inf_{\boldsymbol\theta\in\Theta}P_{\boldsymbol\theta}(\boldsymbol\theta\in S(\boldsymbol X))$ 称为**置信系数**。

!!! note "为什么需要\"域\"而不是\"区间\"：多维参数"
    当参数是**多维**的（$k\geq2$），比如同时估计香港儿童的身高和体重这一对参数，单个"区间"（一维线段）就不够用了——需要的是 $\mathbb R^k$ 里的一个**子集**（可以是椭圆、圆盘、矩形，或者其他任意形状），这就是"置信域"这个更一般的概念。置信区间（一维情形）是置信域当 $k=1$ 时的特例。

!!! note "置信域的形状：以二维为例"
    源 PPT 用一张示意图列出了置信域常见的几种形状：可以是一个**椭圆**、一个**圆**，也可以是一个**矩形**——矩形这种特殊情形，对应的就是把两个一维置信区间**直接做笛卡尔积**：

    $$
    S(\boldsymbol X)=[\hat\theta_{1L},\hat\theta_{1U}]\times[\hat\theta_{2L},\hat\theta_{2U}],
    $$

    这种由两个（或多个）独立坐标方向上的置信区间直接相乘得到的置信域，称为**联合置信区间（joint confidence interval）**——它只是置信域的一种特殊构造方式，不是置信域的全部，源材料没有进一步展开置信域的一般构造方法（比如基于联合分布的等高线，或者基于 Bonferroni 不等式的联合置信区间），这部分留给本文还未覆盖的 Topic 4 第四节。

---

# 第二部分：构造置信区间的方法——枢轴量法

## 2.1 一个出发点的例子：正态总体，方差已知

!!! important "例 4：$N(\\mu,\\sigma^2)$ 总体，$\\mu$ 未知、$\\sigma^2$ 已知时 $\\mu$ 的置信区间"
    设 $X_1,\ldots,X_n$ 是来自 $N(\mu,\sigma^2)$ 的随机样本，**只有 $\mu$ 未知，$\sigma^2$ 已知**。构造置信系数为 $1-\alpha$ 的 $\mu$ 的置信区间。

!!! note "求解过程"
    $\mu$ 的自然点估计是样本均值 $\bar X=\frac1n\sum_{i=1}^nX_i$，由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$\bar X\sim N(\mu,\sigma^2/n)$。标准化：

    $$
    Z=\frac{\sqrt n(\bar X-\mu)}{\sigma}\sim N(0,1).
    $$

    **关键观察**：$Z$ 的表达式里含有未知参数 $\mu$（分子里有 $\mu$），但 $Z$ 的**分布**（标准正态分布 $N(0,1)$）**完全不依赖** $\mu$（也不依赖 $\sigma^2$，因为 $\sigma^2$ 已知，不算"未知参数"）。设 $z_{\alpha/2}$ 是标准正态分布的**上 $\alpha/2$ 分位数**（即 $P(Z>z_{\alpha/2})=\alpha/2$），由标准正态分布的对称性：

    $$
    P_\mu\Big(\Big\lvert\frac{\sqrt n(\bar X-\mu)}{\sigma}\Big\rvert\leq z_{\alpha/2}\Big)=1-\alpha.
    $$

    把绝对值不等式展开、移项（这一步对每一个不等号两边做同样的代数操作，不改变不等式方向）：

    $$
    \Big\lvert\frac{\sqrt n(\bar X-\mu)}\sigma\Big\rvert\leq z_{\alpha/2}\iff-z_{\alpha/2}\leq\frac{\sqrt n(\bar X-\mu)}\sigma\leq z_{\alpha/2}\iff-\frac{\sigma}{\sqrt n}z_{\alpha/2}\leq\bar X-\mu\leq\frac{\sigma}{\sqrt n}z_{\alpha/2}
    $$

    （这一步两边同乘 $\sigma/\sqrt n>0$，不等号方向不变）

    $$
    \iff-\bar X-\frac\sigma{\sqrt n}z_{\alpha/2}\leq-\mu\leq-\bar X+\frac\sigma{\sqrt n}z_{\alpha/2}
    $$

    （两边同减 $\bar X$）

    $$
    \iff\bar X-\frac\sigma{\sqrt n}z_{\alpha/2}\leq\mu\leq\bar X+\frac\sigma{\sqrt n}z_{\alpha/2}
    $$

    （两边同乘 $-1$，不等号方向**翻转**）。所以

    $$
    P_\mu\Big(\bar X-\frac\sigma{\sqrt n}z_{\alpha/2}\leq\mu\leq\bar X+\frac\sigma{\sqrt n}z_{\alpha/2}\Big)=1-\alpha,\qquad\forall\mu\in\mathbb R.
    $$

    因此 $\Big[\bar X-\dfrac\sigma{\sqrt n}z_{\alpha/2},\ \bar X+\dfrac\sigma{\sqrt n}z_{\alpha/2}\Big]$ 是 $\mu$ 的一个置信水平为 $1-\alpha$（且置信系数精确等于 $1-\alpha$，因为覆盖概率不依赖 $\mu$）的置信区间。

!!! important "四条备注"
    记区间长度 $l_n=2\sigma z_{\alpha/2}/\sqrt n$。
    1. **样本量越大，$l_n$ 越短，精度越高**——因为 $l_n\propto1/\sqrt n$，$n$ 增大时分母变大，长度变短。
    2. **总体标准差 $\sigma$ 越大，$l_n$ 越长，精度越低**——$l_n\propto\sigma$，符合直觉：总体本身越分散，估计均值就越不精确。
    3. **$\alpha$ 越小（即要求的置信水平 $1-\alpha$ 越大），$z_{\alpha/2}$ 越大，$l_n$ 越长，精度越低**——这正是 1.5/1.7 节讲过的"可靠度和精度不能同时优化"这条权衡关系的又一个具体例子：想要更高的可靠度（更大的 $1-\alpha$），就必须放宽区间（牺牲精度）。

!!! note "为什么是\"对称\"区间：源材料只提出问题，没有给出证明"
    源材料在这里抛出一个问题"Why symmetric?"（为什么是对称区间，即为什么端点选 $-z_{\alpha/2}$ 和 $+z_{\alpha/2}$ 这一组对称的临界值，而不是别的非对称组合），但**没有给出答案**。下面补一段证明，回答这个问题。

!!! tip "补充内容，非源材料原文：为什么对称区间是最短的"
    更精确地表述这个问题：在所有满足 $P(a\leq Z\leq b)=1-\alpha$（$Z\sim N(0,1)$）的 $(a,b)$ 里，哪一对让区间长度 $b-a$ 最短？下面证明：**$a=-z_{\alpha/2},b=z_{\alpha/2}$（即对称区间）恰好是最短的那一个**。

    设 $\varphi(\cdot)$ 是标准正态密度，$\Phi(\cdot)$ 是它的分布函数。约束条件 $\Phi(b)-\Phi(a)=1-\alpha$ 把 $b$ 隐式地定义成 $a$ 的函数 $b=b(a)$。对约束两边关于 $a$ 求导（隐函数求导）：

    $$
    \varphi(b)\,b'(a)-\varphi(a)=0\implies b'(a)=\frac{\varphi(a)}{\varphi(b)}.
    $$

    要最小化长度 $l(a)=b(a)-a$，对 $a$ 求导并令其为零：

    $$
    l'(a)=b'(a)-1=\frac{\varphi(a)}{\varphi(b)}-1=0\implies\varphi(a)=\varphi(b).
    $$

    标准正态密度 $\varphi$ 是**偶函数**（$\varphi(-x)=\varphi(x)$）且关于 $0$ **单峰**（在 $0$ 处取最大值，两侧单调递减）。对于满足 $a<0<b$（覆盖概率 $1-\alpha$ 通常远大于 0.5 时，区间必然跨过中心 0，否则覆盖不了足够的概率质量）的情形，$\varphi(a)=\varphi(b)$ 在"偶函数 + 单侧单调"的结构下，意味着 $a$ 和 $b$ 到原点的距离相等，即 $b=-a$（因为 $\varphi$ 在 $(0,\infty)$ 上严格单调递减，所以对每一个 $b>0$，在 $(-\infty,0)$ 里使 $\varphi(a)=\varphi(b)$ 成立的 $a$ 是唯一的，而 $a=-b$ 显然满足 $\varphi(-b)=\varphi(b)$，所以 $a=-b$ 就是这个唯一解）。

    再确认这是**最小值**而不是最大值或鞍点：当 $a\to-\infty$ 时（约束下 $b$ 也必须相应地趋于某个有限值或者另一极限以维持覆盖概率，具体而言若 $a\to-\infty$ 则需要 $\Phi(b)\to1-\alpha$，即 $b$ 趋于一个有限常数 $\Phi^{-1}(1-\alpha)$），长度 $l(a)=b(a)-a\to+\infty$；类似地另一侧极限长度也趋于 $+\infty$。由于 $l(a)$ 是连续函数，在两端都趋于 $+\infty$，中间只有唯一一个临界点 $a=-z_{\alpha/2}$（对应 $b=z_{\alpha/2}$，因为 $\Phi(z_{\alpha/2})-\Phi(-z_{\alpha/2})=1-\alpha$ 正是 $z_{\alpha/2}$ 的定义），这个唯一的临界点必然就是**全局最小值**。

    这就严格证明了：对称区间 $[-z_{\alpha/2},z_{\alpha/2}]$ 是所有满足覆盖概率 $1-\alpha$ 的区间中长度最短的一个，所以"取对称区间"不是任意的约定，而是在"最短区间"这个标准下的**最优选择**——这也呼应了 1.5 节"在给定可靠度下，找精度最高的区间"这条 Neyman 原则。$\blacksquare$

    **这个论证依赖于标准正态密度的对称 + 单峰这两个性质**，对一般的、不对称或者多峰的枢轴量分布，"对称区间最短"这个结论不一定成立——本文 2.6 节（均匀分布的例子）会展示一个不对称密度下"最短区间"反而不是对称的情形，可以对照阅读。

## 2.2 例 4（续）：需要多大的样本量

!!! important "例 4（续）：给定区间长度上限，反推样本量"
    仍是例 4 的设定，已知 $\sigma=1$，$\alpha=0.05$（所以 $z_{\alpha/2}=z_{0.025}=1.96$）。问：样本量 $n$ 至少要多大，才能保证区间长度 $l_n=2\sigma z_{\alpha/2}/\sqrt n\leq0.5$？

!!! note "完整推导（不跳步骤）"
    从不等式 $\dfrac{2\sigma z_{\alpha/2}}{\sqrt n}\leq0.5$ 出发：

    $$
    \frac{2\sigma z_{\alpha/2}}{\sqrt n}\leq0.5\xRightarrow{\text{两边同乘}\sqrt n>0}2\sigma z_{\alpha/2}\leq0.5\sqrt n\xRightarrow{\text{两边同除以}0.5}4\sigma z_{\alpha/2}\leq\sqrt n\xRightarrow{\text{两边平方（都非负）}}n\geq16\sigma^2z_{\alpha/2}^2.
    $$

    代入 $\sigma=1,z_{\alpha/2}=1.96$：

    $$
    n\geq16\times1^2\times1.96^2=16\times3.8416=61.4656.
    $$

    由于样本量必须是正整数，向上取整：$n=62$。

!!! note "跟源材料数字的细微差异"
    源材料把这一步写成"$n\geq61.5$"——这只是对 $61.4656$ 做了粗略的四舍五入显示（保留一位小数），不影响最终结论 $n=62$；本文按精确值重新算了一遍，确认两者一致，不是一处错误。

---

## 2.3 把刚才的方法抽象出来：枢轴量法

!!! important "枢轴量法的四个步骤"
    反思例 4 的求解过程，可以抽象出一套通用方法：
    - **(a)** 找一个含有参数 $\theta$ 的随机变量，这个随机变量是 $\theta$ 和样本 $X_1,\ldots,X_n$ 的函数（最好是某个充分统计量的函数），并且这个随机变量的分布（精确或者至少近似地）已知。
    - **(b)** 确定合适的点 $a<b$，使得步骤 (a) 里的随机变量以 $P_\theta$-概率 $\geq1-\alpha$ 落在 $[a,b]$ 里。
    - **(c)** 在步骤 (b) 得到的不等式表达式里，把各项重新排列，得到一个两端是统计量、中间含 $\theta$ 的区间形式。
    - **(d)** 步骤 (c) 得到的区间，就是所要求的置信区间。

!!! important "定义 7（枢轴量，Pivot Variable）"
    步骤 (a) 里用到的随机变量，被称为 $\theta$ 的一个**枢轴量（pivot variable）**，如果它满足：
    - **表达式依赖 $\theta$**（否则没法用来构造关于 $\theta$ 的不等式）；
    - **分布不依赖 $\theta$**（这是枢轴量最核心的特征，保证步骤 (b) 里"$P_\theta$-概率 $\geq1-\alpha$"这件事可以对所有 $\theta$ 同时成立，而不需要针对每个具体的 $\theta$ 单独计算）。

!!! note "留白的问题：枢轴量是否唯一"
    源材料在这里留了一个问题："Is pivot variable unique?"（枢轴量是唯一的吗）——答案是**不唯一**，下一节（2.4 节）会用同一个例子（例 4 的场景）构造出第二个、完全不同的枢轴量来直接说明这一点。

## 2.4 同一个问题，另一个枢轴量

!!! important "例 4（续二）：用 $t$ 分布构造的另一个枢轴量"
    仍然是例 4 的场景：$N(\mu,\sigma^2)$ 总体，$\mu$ 未知。不同的是，这次**即便 $\sigma^2$ 是已知的，也故意不用这个已知信息**，而是用样本方差 $S^2=\frac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2$ 来构造另一个枢轴量：

    $$
    T=\frac{\sqrt n(\bar X-\mu)}S\sim t_{n-1}
    $$

    （这同样是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 已经证明过的标准结论）。**$T$ 的分布是 $t_{n-1}$，不依赖 $\mu$，也不依赖 $\sigma^2$**——即便这里 $\sigma^2$ 其实是已知的，$T$ 的分布也跟 $\sigma^2$ 的具体取值无关，所以 $T$ 同样满足"分布不依赖参数"这条枢轴量的核心要求。完全平行于例 4 的推导（把 $\sigma$ 换成 $S$、把 $z_{\alpha/2}$ 换成 $t_{n-1,\alpha/2}$），可以构造出另一个置信区间：

    $$
    \Big[\bar X-\frac S{\sqrt n}t_{n-1,\alpha/2},\ \bar X+\frac S{\sqrt n}t_{n-1,\alpha/2}\Big].
    $$

    这就直接回答了 2.3 节末尾的问题：**对同一个参数、同一个场景，枢轴量并不唯一**——例 4 用的 $Z=\sqrt n(\bar X-\mu)/\sigma$ 和这里的 $T=\sqrt n(\bar X-\mu)/S$ 是两个不同的枢轴量，给出两个不同（但都合法）的置信区间。

!!! note "源材料这一页的 OCR 提取存在乱码，已据上下文重建"
    这一节对应源材料的原始 PDF 页面（"Example 1: another pivot variable"），经 OCR 提取后大量数学符号、下标变成了乱码（比如分式、根号、下标 $t_{n-1,\alpha/2}$ 都无法正常识别）。本文依据：（1）这一页标题"另一个枢轴量"；（2）下一页（2.5 节）"模拟研究"明确写着对比"基于 $z$"和"基于 $t$"两种 95% 置信区间，并给出 $z_{0.025}=1.96,t_{99,0.025}=1.98$（对应 $n=100$）两个具体数值——这两条线索交叉确认了本节重建的公式是正确的，但**强烈建议核对原始（非 OCR）课件**确认这一页的文字表述细节。

## 2.5 哪个枢轴量更好：模拟研究

!!! important "例 5：比较基于 $z$ 与基于 $t$ 的两个置信区间"
    设总体是 $N(1,2)$（即 $\mu=1,\sigma^2=2$），抽样量 $n=100$，构造 $\mu$ 的 95% 置信区间，分别用 2.1 节（$z_{0.025}=1.96$）和 2.4 节（$t_{99,0.025}=1.98$）两种方法：

    $$
    \big[\bar X-0.277,\ \bar X+0.277\big]\qquad(\text{基于 }z,\ \text{即 }\sigma z_{0.025}/\sqrt n=\sqrt2\times1.96/10\approx0.277)
    $$

    $$
    \big[\bar X-0.198\,S,\ \bar X+0.198\,S\big]\qquad(\text{基于 }t,\ \text{即 }t_{99,0.025}/\sqrt n=1.98/10=0.198)
    $$

    重复抽样 1000 次，统计两种方法各自的经验覆盖概率（empirical coverage probability，即 1000 次里真正盖住 $\mu=1$ 的比例）：**基于 $z$ 是 0.952，基于 $t$ 是 0.948**，两者都非常接近理论值 0.95。

!!! note "进一步：换不同样本量重复模拟"
    源材料又针对从 $n\approx20$ 到 $n\approx500$ 的一系列样本量，各重复模拟一次，画出两幅图：
    - **经验覆盖概率 vs 样本量**：两种方法（基于 $z$，黑色圆圈；基于 $t$，红色圆圈）的经验覆盖概率都在 0.95 这条参考线附近上下波动，没有系统性偏离。
    - **平均区间长度 vs 样本量**：两种方法的平均长度都随 $n$ 增大而单调下降（跟 2.1 节备注里"样本量越大、区间越短"的结论一致），但**基于 $t$ 的方法（红色）始终略长于基于 $z$ 的方法（黑色）**，两条曲线随着 $n$ 增大逐渐靠近、几乎重合。

!!! tip "补充内容，非源材料原文：为什么基于 $t$ 的区间总是略长"
    源材料给出了图，但没有解释"为什么基于 $t$ 的区间总是更长"这个现象。这里给出原因：基于 $z$ 的方法**使用了"$\sigma^2$ 已知"这个额外信息**（直接用真实的 $\sigma$），而基于 $t$ 的方法**没有使用**这个信息（即使 $\sigma^2$ 实际上已知，也故意装作不知道，用估计出来的 $S$ 代替），用一个**估计量**（$S$）代替一个**已知常数**（$\sigma$），自然会带来额外的不确定性。这种额外的不确定性，正好体现在 $t_{n-1,\alpha/2}$ 这个临界值上——$t$ 分布比标准正态分布**尾部更厚**（因为 $t$ 分布需要额外考虑"用 $S$ 估计 $\sigma$"这一步带来的波动），所以对任意固定的自由度 $n-1$ 和显著性水平 $\alpha$，恒有 $t_{n-1,\alpha/2}>z_{\alpha/2}$，导致基于 $t$ 的区间略长。**当 $n\to\infty$ 时，$t_{n-1}$ 分布收敛到 $N(0,1)$**（这是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 应该已经提到过的标准极限结论），所以 $t_{n-1,\alpha/2}\to z_{\alpha/2}$，两条长度曲线随 $n$ 增大逐渐靠拢，这正好解释了模拟图里看到的现象——这是一段直觉性的解释，不是源材料给出的正式证明。

    这个对比也说明了一条更一般的道理：**当存在额外的、已知的信息（这里是 $\sigma^2$ 已知）时，应该尽量利用它**——用上更多真实信息构造出来的置信区间，通常会比"故意浪费信息"构造出来的区间更精确（更短）；但代价是基于 $z$ 的方法**要求 $\sigma^2$ 必须真的已知**，这在实际问题中是一个相当强、很少能满足的假设——绝大多数实际场景里 $\sigma^2$ 也是未知的，必须用基于 $t$ 的方法。

---

## 2.6 推广到单侧置信限

!!! important "单侧置信限的枢轴量法"
    用完全相同的枢轴量 $Z=\sqrt n(\bar X-\mu)/\sigma$（或者 $T=\sqrt n(\bar X-\mu)/S$），稍微修改步骤 (b)（不再要求"落在一个**双侧**区间 $[-z_{\alpha/2},z_{\alpha/2}]$ 里"，而是只要求"不超过**一侧**临界值"），就可以推出单侧置信限：
    - **置信水平为 $1-\alpha$ 的置信上限**：$\bar X+\dfrac\sigma{\sqrt n}z_\alpha$；
    - **置信水平为 $1-\alpha$ 的置信下限**：$\bar X-\dfrac\sigma{\sqrt n}z_\alpha$。

!!! tip "补充内容，非源材料原文：为什么用 $z_\\alpha$ 而不是 $z_{\\alpha/2}$"
    源材料只给出了上面两条结论，没有解释为什么这里用的是 $z_\alpha$（把整个 $\alpha$ 都放在一侧），而不是双侧情形下的 $z_{\alpha/2}$（把 $\alpha$ 平分成两半，每侧 $\alpha/2$）。原因在于**单侧限只需要控制一侧的犯错概率**：

    以置信上限为例，要求 $P_\mu(\mu\leq\bar X+c)\geq1-\alpha$（这里 $c$ 是待定的临界值），等价于 $P_\mu\big(\sqrt n(\bar X-\mu)/\sigma\geq-c\sqrt n/\sigma\big)\geq1-\alpha$。利用标准正态分布的对称性，$P(Z\geq-x)=P(Z\leq x)=1-P(Z>x)$，所以只要 $P(Z>c\sqrt n/\sigma)\leq\alpha$，即取 $c\sqrt n/\sigma=z_\alpha$（标准正态分布的上 $\alpha$ 分位数，满足 $P(Z>z_\alpha)=\alpha$，把**全部** $\alpha$ 的概率质量都放在右边这一侧尾部），就可以让覆盖概率恰好等于 $1-\alpha$。

    这跟双侧区间的关键区别是：**双侧区间需要同时控制"太小"和"太大"两种犯错的可能，所以要把犯错概率 $\alpha$ 拆成两半，每侧分配 $\alpha/2$；单侧限只需要控制一种犯错的可能（比如只关心"会不会偏小"，不关心"会不会偏大"），所以可以把全部 $\alpha$ 都分配在这唯一的一侧**，对应的临界值自然是更"宽松"的 $z_\alpha$（注意 $z_\alpha<z_{\alpha/2}$，因为分位数水平 $\alpha>\alpha/2$ 对应一个更靠中心、绝对值更小的临界点）。

## 2.7 如何寻找枢轴量：一般策略

!!! important "寻找枢轴量的三个步骤"
    构造枢轴量没有万能公式，需要针对具体问题，但有一套通用的思路：
    1. **找一个好的估计量** $\hat\theta$（往往是某个充分统计量的函数——如果存在充分统计量，基于它构造的估计量通常更适合作为枢轴量的基础，这是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 充分性理论的一个应用场景）；
    2. **确定 $\hat\theta$ 的分布**（精确分布，或者大样本下的极限分布）——这个分布往往依赖未知参数；
    3. **做适当的变换**，把 $\hat\theta$ 转换成一个新的随机变量，使变换后的分布**不再依赖**未知参数——这一步就是构造枢轴量的核心技巧（标准化、用估计量替换未知的尺度参数等都是常见的变换方式）。

!!! note "跟 2.1-2.4 节例子的对应"
    例 4（2.1 节）走的正是这三步：第一步，找到 $\bar X$（充分统计量本身）；第二步，确定 $\bar X\sim N(\mu,\sigma^2/n)$（依赖 $\mu$，也依赖 $\sigma^2$）；第三步，做"标准化"变换 $Z=\sqrt n(\bar X-\mu)/\sigma$，把依赖 $\mu,\sigma^2$ 的正态分布，转换成完全不依赖任何参数的标准正态分布 $N(0,1)$。2.4 节的 $T=\sqrt n(\bar X-\mu)/S$ 也是同一套思路的变体——用估计出来的 $S$ 代替已知（或未知）的 $\sigma$ 来完成"去参数化"这一步变换。

---

## 2.8 回到例 4：$\sigma^2$ 未知、$\mu$ 已知的情形

!!! important "例 4（续三）：$\\sigma^2$ 未知，$\\mu$ 已知时 $\\sigma^2$ 的置信区间"
    仍是 $N(\mu,\sigma^2)$ 总体，这次反过来：**$\mu$ 已知，$\sigma^2$ 未知**。构造 $\sigma^2$ 的置信水平为 $1-\alpha$ 的置信区间。

!!! note "求解过程"
    定义 $S_\mu^2=\dfrac1n\sum_{i=1}^n(X_i-\mu)^2$（注意：这里用的是**已知的真值** $\mu$，不是估计出来的 $\bar X$；并且分母是 $n$，不是 $n-1$——这跟通常的样本方差 $S^2$ 在定义上是两个不同的统计量）。因为 $\mu$ 已知，可以直接算出每个 $(X_i-\mu)/\sigma\sim N(0,1)$（i.i.d.），由卡方分布的定义（[Topic2-数理统计基础](Topic2-数理统计基础.md) 已经证明：$n$ 个独立标准正态变量的平方和服从自由度为 $n$ 的卡方分布），

    $$
    \frac{nS_\mu^2}{\sigma^2}=\sum_{i=1}^n\Big(\frac{X_i-\mu}\sigma\Big)^2\sim\chi^2_n.
    $$

    **这个枢轴量的分布是 $\chi^2_n$，不依赖 $\sigma^2$**（也不依赖 $\mu$，因为 $\mu$ 已知，不算未知参数）——符合枢轴量的定义。记 $\chi^2_{n;p}$ 为 $\chi^2_n$ 分布的**上 $p$ 分位数**（即 $P(\chi^2_n>\chi^2_{n;p})=p$，按这个约定，$p$ 越小，$\chi^2_{n;p}$ 越大），确定 $a,b$ 使

    $$
    P\big(a\leq\chi^2_n\leq b\big)=1-\alpha,
    $$

    取 $a=\chi^2_{n;1-\alpha/2}$（较小的临界值，因为 $1-\alpha/2>\alpha/2$，分位数水平越大对应临界值越小）、$b=\chi^2_{n;\alpha/2}$（较大的临界值），即

    $$
    P_{\sigma^2}\Big(\chi^2_{n;1-\alpha/2}\leq\frac{nS_\mu^2}{\sigma^2}\leq\chi^2_{n;\alpha/2}\Big)=1-\alpha,\qquad\forall\sigma^2>0.
    $$

    把不等式两端对 $\sigma^2$ 重新排列（这一步源材料没有展示具体代数过程，下面补全）：

    由 $\chi^2_{n;1-\alpha/2}\leq nS_\mu^2/\sigma^2$，两边同乘 $\sigma^2/\chi^2_{n;1-\alpha/2}>0$，得 $\sigma^2\leq nS_\mu^2/\chi^2_{n;1-\alpha/2}$；

    由 $nS_\mu^2/\sigma^2\leq\chi^2_{n;\alpha/2}$，两边同乘 $\sigma^2/\chi^2_{n;\alpha/2}>0$，得 $nS_\mu^2/\chi^2_{n;\alpha/2}\leq\sigma^2$。

    合并两条不等式：

    $$
    \frac{nS_\mu^2}{\chi^2_{n;\alpha/2}}\leq\sigma^2\leq\frac{nS_\mu^2}{\chi^2_{n;1-\alpha/2}}.
    $$

    所以 $\sigma^2$ 的置信区间是 $\Big[\dfrac{nS_\mu^2}{\chi^2_{n;\alpha/2}},\dfrac{nS_\mu^2}{\chi^2_{n;1-\alpha/2}}\Big]$，跟源材料结果完全一致。

!!! note "留白的问题：\"为什么不用通常的样本方差 $S^2$？\""
    源材料在这一页末尾抛出一个问题，没有给出答案。补充回答：因为这个场景里 $\mu$ 是**已知的**，用 $S_\mu^2$（基于真实已知的 $\mu$）比用通常的 $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$（基于估计出来的 $\bar X$）更充分地利用了"$\mu$ 已知"这条信息——用 $S_\mu^2$ 构造的枢轴量 $nS_\mu^2/\sigma^2\sim\chi^2_n$，自由度是 $n$；而如果用通常的 $S^2$，对应的枢轴量是 $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$，自由度只有 $n-1$——少了一个自由度，是因为用 $\bar X$ 代替真实的 $\mu$ 这一步"额外花费"了一个自由度去估计 $\mu$（这跟 [Topic3-点估计](Topic3-点估计.md) 里"$\hat\sigma^2$ 的 MLE 分母是 $n$、无偏估计量 $S^2$ 分母是 $n-1$，差的那个 1 自由度也来自同一个原因——用 $\bar X$ 估计 $\mu$ 消耗了一个自由度"是同一类现象）。在 $\mu$ 已知的前提下，没有理由放弃这条信息去多估计一个本不需要估计的量，所以用 $S_\mu^2$（自由度更高、信息利用更充分）通常能给出更精确（更短）的置信区间。这是本文的推理，源材料没有给出这个对比说明，已在此明确标注。

---

## 2.9 例 6：均匀分布 $U(0,\theta)$ 的置信区间

!!! important "例 6：均匀分布 $U(0,\\theta)$（$\\theta>0$）参数 $\\theta$ 的置信区间"
    设 $X_1,\ldots,X_n$ 是来自 $U(0,\theta)$ 的随机样本，构造 $\theta$ 的置信系数为 $1-\alpha$ 的置信区间。

!!! note "求解：构造枢轴量"
    记 $X_{(n)}=\max(X_1,\ldots,X_n)$（顺序统计量中的最大值）。源材料引用了 [Topic3-点估计](Topic3-点估计.md) 已经证明过的结论：$X_{(n)}$ 是 $\theta$ 的一个充分统计量，且它的概率密度函数是

    $$
    f_X(x;\theta)=\frac n{\theta^n}x^{n-1},\qquad0\leq x\leq\theta.
    $$

    令 $Y=X_{(n)}/\theta$（**这正是 2.7 节"做适当变换"这一步的具体操作**：用 $\theta$ 去标准化 $X_{(n)}$），通过变量替换可以求出 $Y$ 的密度：

    $$
    f_Y(y)=ny^{n-1},\qquad0\leq y\leq1.
    $$

    **这个密度完全不含 $\theta$**，所以 $Y$ 是一个合法的枢轴量。确定 $0\leq a<b<1$，使

    $$
    \int_a^bf_Y(y)\,dy=\int_a^bny^{n-1}\,dy=y^n\Big\rvert_a^b=b^n-a^n=1-\alpha.
    $$

    于是

    $$
    P_\theta\big(a\leq Y\leq b\big)=P_\theta\Big(a\leq\frac{X_{(n)}}\theta\leq b\Big)=P_\theta\Big(\frac{X_{(n)}}b\leq\theta\leq\frac{X_{(n)}}a\Big)=1-\alpha,\qquad\forall\theta>0
    $$

    （这一步的不等式翻转，跟例 4 推导里的道理完全一样：从 $a\leq X_{(n)}/\theta\leq b$ 两边同乘 $\theta/a$、$\theta/b$ 这类正数再整理，留给读者自行核对，跟 2.1 节、2.8 节的代数操作是同一套手法）。所以 $\Big[\dfrac{X_{(n)}}b,\dfrac{X_{(n)}}a\Big]$ 是 $\theta$ 的一个置信系数为 $1-\alpha$ 的置信区间。

!!! tip "补充内容，非源材料原文：哪一组 $(a,b)$ 给出最短区间"
    源材料指出"设 $a=a(b)$ 并对 $b$ 求最小化，可以找到最短区间是 $b=1,a=\alpha^{1/n}$，即区间 $[X_{(n)},X_{(n)}/\alpha^{1/n}]$"，但**没有展示这个最小化的过程**。下面补全这段证明。

    区间长度为 $L(b)=X_{(n)}\big(\frac1{a(b)}-\frac1b\big)$，其中由约束 $b^n-a(b)^n=1-\alpha$ 解出 $a(b)=(b^n-(1-\alpha))^{1/n}$。由于 $0\leq a(b)$，需要 $b^n\geq1-\alpha$，即 $b\geq(1-\alpha)^{1/n}$；又因为 $Y\in[0,1]$（$Y$ 的支撑是 $[0,1]$），需要 $b\leq1$。所以 $b$ 的可行范围是闭区间 $\big[(1-\alpha)^{1/n},1\big]$。

    **第一步：排除内部临界点（当 $n\geq2$ 时）。** 完全类比 2.1 节"对称区间最短"的推导，对 $L(b)$ 求导并令其为零，会得到跟 2.1 节相同形式的条件 $f_Y(a)=f_Y(b)$（这是"最小化区间长度、固定覆盖概率"这类问题的通用一阶条件，不论枢轴量的具体分布是什么）。但这里 $f_Y(y)=ny^{n-1}$ 在 $[0,1]$ 上（当 $n\geq2$ 时）是**严格单调递增**的函数——严格单调函数是单射，$f_Y(a)=f_Y(b)$ 加上 $a<b$ 不可能同时成立（单射函数不可能在两个不同点取相同的值）。所以**当 $n\geq2$ 时，在 $b$ 的可行范围内部，不存在使 $L(b)$ 取极值的临界点**。

    **第二步：既然没有内部临界点，最小值必在边界取得。** $L(b)$ 在闭区间 $\big[(1-\alpha)^{1/n},1\big]$ 上连续，没有内部临界点，所以最小值只能在两个边界点 $b=(1-\alpha)^{1/n}$（此时 $a=0$）或 $b=1$（此时 $a=\alpha^{1/n}$）之一取得。比较这两种情形下的长度（$X_{(n)}$ 是正的公共因子，比较 $1/a-1/b$ 即可）：
    - 边界一（$b=(1-\alpha)^{1/n},a=0$）：长度因子是 $\frac10-\frac1{(1-\alpha)^{1/n}}$——这里 $a=0$ 导致 $1/a$ 没有定义（趋于 $+\infty$），所以这个边界给出的区间长度实际上是**无穷大**，显然不是最小值！

    这说明上面"比较两个边界"的简单做法需要修正：真正应该比较的不是 $1/a-1/b$ 这个形式本身（在 $a\to0$ 时会发散），而是直接比较两个边界点对应的**实际区间长度** $L=X_{(n)}(1/a-1/b)$。在边界一（$a=0$），$L\to\infty$；在边界二（$b=1,a=\alpha^{1/n}$），$L=X_{(n)}(1/\alpha^{1/n}-1)$，是一个有限值。**既然一个边界给出无穷长、另一个给出有限长，有限的那一个（$b=1,a=\alpha^{1/n}$）必然是更短的**，所以最短区间就是 $\big[X_{(n)},X_{(n)}/\alpha^{1/n}\big]$。

    （**说明**：这个修正后的论证比原计划简单——本文一开始尝试用"比较两个有限边界值的大小"这条路线，发现其中一个边界点会让长度发散到无穷，使得比较变得不必要；这里如实保留了推导过程中发现并修正的这一处，而不是隐藏掉，按題主要求直接呈现想清楚之后的最终正确论证。）

!!! note "$n=1$ 的退化情形"
    如果 $n=1$，$f_Y(y)=1\cdot y^0=1$（$[0,1]$ 上的均匀分布密度），这是一个**常数函数**，不是严格单调的，前面"第一步"排除内部临界点的论证不适用——此时密度处处相等，**任何满足 $b-a=1-\alpha$ 的区间长度都相等**，"最短区间"不唯一，$b=1,a=\alpha$ 只是这些等长区间中的一个代表，不是唯一最优解，但跟源材料给出的结果不矛盾。

---

## 2.10 例 7：指数分布的置信区间——灯泡寿命问题

!!! important "例 7：灯泡寿命数据"
    为研究 Badger 品牌灯泡的寿命，测试了 5 个灯泡，寿命分别为 2、3、1、3、4 年。假设寿命服从指数分布 $\mathrm{Exp}(\lambda)$，密度 $f(x;\lambda)=\lambda e^{-\lambda x}I_{(0,\infty)}(x)$（$\lambda>0$）。

!!! note "点估计回顾（衔接 [Topic3-点估计](Topic3-点估计.md)）"
    这是 [Topic3-点估计](Topic3-点估计.md) 例 23 用过的同一个数据集，结论直接引用：矩估计 $\hat\lambda^{-1}=\bar X=\frac{2+3+1+3+4}5=2.6$（年）；MLE 借助不变性原理同样给出 $\widehat{1/\lambda}=1/\hat\lambda_{\mathrm{MLE}}=\bar X=2.6$（年）。本文要补的是**置信区间**这一步。

!!! important "定理 2（指数分布 $\\lambda$ 的置信区间，源 PPT 标号 Example 3）"
    设 $\boldsymbol X=(X_1,\cdots,X_n)$ 是来自 $\mathrm{Exp}(\lambda)$ 的随机样本。由于 $\bar X=\sum_{i=1}^nX_i/n$ 是 $1/\lambda$ 的无偏估计（且是 UMVUE，[Topic3-点估计](Topic3-点估计.md) 例 32 已经证明过），基于 $\bar X$ 构造 $\lambda$ 的置信区间。令 $T=2\lambda n\bar X$，可以证明

    $$
    T=2\lambda n\bar X=2\lambda\sum_{i=1}^nX_i\sim\chi^2_{2n}.
    $$

!!! note "为什么 $2\\lambda\\sum X_i\\sim\\chi^2_{2n}$：源材料没有给出证明，这里补全"
    源材料对这条分布结论只写了"it can be shown that"（可以证明），没有展示证明过程。下面补充推导（**补充内容，非源材料原文**）：

    **第一步：单个 $2\lambda X_i$ 服从什么分布。** 若 $X\sim\mathrm{Exp}(\lambda)$，做变换 $W=2\lambda X$。$X$ 的分布函数是 $F_X(x)=1-e^{-\lambda x}\,(x>0)$，所以

    $$
    F_W(w)=P(W\leq w)=P(X\leq w/(2\lambda))=1-e^{-\lambda\cdot w/(2\lambda)}=1-e^{-w/2},\qquad w>0.
    $$

    这正是 $\chi^2_2$ 分布（自由度为 2 的卡方分布，等价于 $\mathrm{Exp}(1/2)$，也等价于 $\mathrm{Gamma}(1,2)$）的分布函数——这是一条可以直接通过比对分布函数公式确认的标准恒等式（指数分布是卡方分布在自由度为 2 时的特例）。所以 $2\lambda X_i\sim\chi^2_2$。

    **第二步：独立卡方变量求和。** $X_1,\ldots,X_n$ 独立，所以 $2\lambda X_1,\ldots,2\lambda X_n$ 也独立，每个都服从 $\chi^2_2$。由卡方分布的可加性（[Topic2-数理统计基础](Topic2-数理统计基础.md) 应已证明：独立卡方变量之和，自由度相加），

    $$
    2\lambda\sum_{i=1}^nX_i=\sum_{i=1}^n(2\lambda X_i)\sim\chi^2_{2+2+\cdots+2}=\chi^2_{2n}.
    $$

    这就完整证明了 $T=2\lambda n\bar X=2\lambda\sum X_i\sim\chi^2_{2n}$。$\blacksquare$

!!! note "由枢轴量构造置信区间"
    确定 $a,b$ 使 $P(a\leq2\lambda n\bar X\leq b)=1-\alpha$，特别地取

    $$
    P\big(\chi^2_{2n;1-\alpha/2}\leq2\lambda n\bar X\leq\chi^2_{2n;\alpha/2}\big)=1-\alpha.
    $$

    完全类似 2.8 节的代数整理（两边分别除以 $2n\bar X>0$ 再取倒数、注意不等号翻转方向，过程不再重复展示），得到 $\lambda$ 的置信区间：

    $$
    \Big[\frac{\chi^2_{2n;1-\alpha/2}}{2n\bar X},\ \frac{\chi^2_{2n;\alpha/2}}{2n\bar X}\Big].
    $$

!!! important "数值计算：灯泡平均寿命 $1/\\lambda$ 的 95% 置信区间"
    代入 $n=5,\bar X=2.6$，查表得 $\chi^2_{10;0.025}=20.48,\chi^2_{10;0.975}=3.25$（这里 $2n=10$）。$\lambda$ 的置信区间是 $\big[\chi^2_{10;0.975}/(2n\bar X),\chi^2_{10;0.025}/(2n\bar X)\big]$，取倒数（同时翻转区间端点顺序）得到**平均寿命 $1/\lambda$** 的置信区间：

    $$
    \Big[\frac{2n\bar X}{\chi^2_{10;0.025}},\ \frac{2n\bar X}{\chi^2_{10;0.975}}\Big]=\Big[\frac{2\times5\times2.6}{20.48},\ \frac{2\times5\times2.6}{3.25}\Big]=\Big[\frac{26}{20.48},\ \frac{26}{3.25}\Big]\approx[1.27,\ 8.00].
    $$

    跟源材料给出的 $[1.27,8.01]$ 基本一致——$8.00$ 和 $8.01$ 这 $0.01$ 的差异，应该是源材料用的 $\chi^2_{10;0.975}$ 取了比 $3.25$ 更精确的小数位（比如更精确值约为 $3.247$，$26/3.247\approx8.008$），属于查表/取值精度造成的四舍五入差异，不是公式或计算错误。

---

## 2.11 例 8：$\mu,\sigma^2$ 均未知时的置信区间——最常用的实际情形

!!! important "例 8：$N(\\mu,\\sigma^2)$ 总体，$\\mu,\\sigma^2$ 都未知，源 PPT 标号 Example 4"
    设 $X_1,\ldots,X_n$ 是来自 $N(\mu,\sigma^2)$ 的随机样本，$\mu\in\mathbb R,\sigma^2>0$ **都未知**。分别构造 $\mu$ 和 $\sigma^2$ 的置信系数为 $1-\alpha$ 的置信区间。

!!! note "这跟前面几个例子的关系"
    本例是本文目前遇到的**第一个"完全现实"的情形**：前面 2.1 节（$\sigma^2$ 已知）和 2.8 节（$\mu$ 已知）都需要一个"额外的先验信息"，这在实际问题里很少能满足；本例 $\mu,\sigma^2$ 都未知，才是绝大多数实际统计问题真正遇到的场景（比如接下来的数值算例——香港儿童身高，总体均值和方差显然都不会预先知道）。

!!! note "求解（a）：$\\mu$ 的置信区间"
    由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$\bar X\sim N(\mu,\sigma^2/n)$，且 $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$（$S^2=\frac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2$ 是通常的样本方差），这两个随机变量**相互独立**（这也是 [Topic2-数理统计基础](Topic2-数理统计基础.md) 关于正态样本的经典结论：正态总体下，样本均值与样本方差相互独立）。由 $t$ 分布的定义——标准正态变量除以一个独立的、卡方变量除以其自由度再开根号——

    $$
    T=\frac{\sqrt n(\bar X-\mu)/\sigma}{\sqrt{\dfrac{(n-1)S^2/\sigma^2}{n-1}}}=\frac{\sqrt n(\bar X-\mu)}S\sim t_{n-1}.
    $$

    **这个表达式跟本文 2.4 节构造的 $T$ 统计量长得一模一样**，但含义不同：2.4 节里 $\sigma^2$ 其实是已知的，只是故意不用它来演示"枢轴量不唯一"；这里 $\sigma^2$ 是**真的未知**，$T=\sqrt n(\bar X-\mu)/S$ 是这个场景下**唯一自然能用的**枢轴量（因为已经不存在一个已知的 $\sigma$ 可以用来标准化了）。

    $T$ 的分布 $t_{n-1}$ 不依赖 $\mu$，也不依赖 $\sigma^2$，是一个合法的枢轴量。完全重复 2.1 节、2.4 节里对绝对值不等式做移项、同乘同除的那一套代数操作（每一步的道理跟之前完全相同，这里不再逐行重复），从 $P(\lvert T\rvert\leq t_{n-1,\alpha/2})=1-\alpha$ 出发，得到 $\mu$ 的置信区间：

    $$
    \Big[\bar X-\frac S{\sqrt n}t_{n-1,\alpha/2},\ \bar X+\frac S{\sqrt n}t_{n-1,\alpha/2}\Big]=\bar X\pm\frac S{\sqrt n}t_{n-1,\alpha/2}.
    $$

!!! note "求解（b）：$\\sigma^2$ 的置信区间"
    由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$，这个枢轴量的分布不依赖 $\mu,\sigma^2$。

    **跟 2.8 节的对比**：2.8 节处理的是"$\mu$ 已知、$\sigma^2$ 未知"的情形，当时用的是 $S_\mu^2=\frac1n\sum(X_i-\mu)^2$（分母是 $n$，枢轴量自由度是 $n$）；这里 $\mu$ 也未知，只能退而求其次，用估计出来的 $\bar X$ 代替真实的 $\mu$，也就是用通常的样本方差 $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$（分母是 $n-1$，枢轴量自由度是 $n-1$）——**少的这一个自由度，正是 2.8 节末尾"留白问题"那条补充说明里已经预告过的原因：用 $\bar X$ 估计未知的 $\mu$，要额外消耗一个自由度**。

    完全重复 2.8 节的推导过程（把 $S_\mu^2,n$ 替换成 $S^2,n-1$，代数步骤同构，不再重复展示），得到 $\sigma^2$ 的置信区间：

    $$
    \Big[\frac{(n-1)S^2}{\chi^2_{n-1;\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1;1-\alpha/2}}\Big].
    $$

!!! important "数值算例：香港儿童身高（Children Height Example）"
    样本量 $n=100$，$1-\alpha=0.95$。样本统计量：$\bar x=67.8$，$s^2=4.13$。查表：$t_{99,0.025}=1.984$，$\chi^2_{99,0.025}=128.4$，$\chi^2_{99,0.975}=73.4$。

    $\mu$ 的 95% 置信区间：

    $$
    67.8\pm1.984\times\frac{\sqrt{4.13}}{\sqrt{100}}=67.8\pm0.403\approx[67.4,\ 68.2].
    $$

    $\sigma^2$ 的 95% 置信区间：

    $$
    \Big[\frac{99\times4.13}{128.4},\ \frac{99\times4.13}{73.4}\Big]\approx[3.18,\ 5.57].
    $$

    本文已用 Python（`scipy.stats`）独立核验过这两个区间和查表用到的四个分位数，结果与源材料完全一致。

---

## 2.12 单样本情形小结：四种组合一览

!!! note "源 PPT 标号 Conclusion"
    到这里，单个正态总体下 $\mu$ 和 $\sigma^2$ 的置信区间，已经覆盖了全部四种"已知/未知"组合，汇总如下：

| 情形 | 置信区间 | 对应小节 |
| --- | --- | --- |
| $\sigma^2$ 已知，求 $\mu$ | $\bar X\pm\dfrac\sigma{\sqrt n}z_{\alpha/2}$ | 2.1 节（例 4） |
| $\sigma^2$ 未知，求 $\mu$ | $\bar X\pm\dfrac S{\sqrt n}t_{n-1,\alpha/2}$ | 2.11 节（例 8a） |
| $\mu$ 已知，求 $\sigma^2$ | $\Big[\dfrac{nS_\mu^2}{\chi^2_{n;\alpha/2}},\dfrac{nS_\mu^2}{\chi^2_{n;1-\alpha/2}}\Big]$，$S_\mu^2=\frac1n\sum(X_i-\mu)^2$ | 2.8 节（例 4 续三） |
| $\mu$ 未知，求 $\sigma^2$ | $\Big[\dfrac{(n-1)S^2}{\chi^2_{n-1;\alpha/2}},\dfrac{(n-1)S^2}{\chi^2_{n-1;1-\alpha/2}}\Big]$ | 2.11 节（例 8b） |

!!! note "规律"
    不管求 $\mu$ 还是 $\sigma^2$，"某个量是否已知"直接决定了枢轴量的自由度、以及该用 $z$ 分位数还是 $t/\chi^2$ 分位数：**已知的量不需要被估计，用它构造的枢轴量自由度更高（或者干脆不需要 $t/\chi^2$，直接用标准正态）；未知的量需要被估计（用 $\bar X$ 估 $\mu$，或者干脆没有这一步，直接已知），每估计一个量，就要在对应的自由度上"扣掉"一个**。这条规律在 [Topic3-点估计](Topic3-点估计.md) 讨论 $\hat\sigma^2$ 的 MLE（分母 $n$）与无偏估计量 $S^2$（分母 $n-1$）的自由度差异时，已经出现过同一个道理。

---

## 2.13 两个正态总体的比较：统计模型与实际动机

!!! important "统计模型（源 PPT 标号 Statistical Model）"
    设 $X_1,\ldots,X_m$ 是来自 $N(\mu_1,\sigma_1^2)$ 的随机样本，$Y_1,\ldots,Y_n$ 是来自 $N(\mu_2,\sigma_2^2)$ 的随机样本，且**两组样本相互独立**（即 $\{X_1,\ldots,X_m\}$ 整体与 $\{Y_1,\ldots,Y_n\}$ 整体独立，不只是同组内部独立）。$\mu_1,\mu_2,\sigma_1^2,\sigma_2^2$ 全部未知。本文接下来要构造 $\mu_1-\mu_2$ 和 $\sigma_1^2/\sigma_2^2$ 的置信区间。

!!! note "为什么要比较两个总体：实际动机"
    源材料给出了几个典型场景，说明"比较两个总体"在实践中很常见：
    - 两个品种小麦的产量是否有差异；
    - 同一种产品在两种不同温度条件下的产出是否有差异；
    - 男性和女性的身高是否有差异；
    - 一种药物的平均治疗效果（有 vs. 没有服药，两组病人的对比）。

    接下来会用一个贯穿本文剩余部分的真实数据集——**Professor Salaries（教授薪水）数据集**——作为具体例子，直观展示两个正态总体比较的完整流程。

!!! note "数据背景：Professor Salaries 数据集"
    数据来自美国一所大学 2008–2009 学年的九个月学术年薪记录，共 397 条观测，源自 Fox and Weisberg (2011)《An R Companion to Applied Regression》一书配套的 `car` 包。变量包括：职级 `rank`（AsstProf 助理教授 / AssocProf 副教授 / Prof 正教授）、学科方向 `discipline`（A 理论型 / B 应用型）、获得博士学位年数 `yrs.since.phd`、任教年数 `yrs.service`、性别 `sex`、以及九个月薪水 `salary`（美元）。这份数据最初是该校行政部门为监测教职工薪酬性别差异而收集的。本文接下来的数值算例只会用到两个具体的两两比较：**正教授 vs. 助理教授的薪水**、**男性 vs. 女性教职工的薪水**——源材料给的箱线图、直方图主要起描述性统计的作用，本文不逐一复述图形细节，只保留后续构造置信区间会直接用到的汇总统计量。

---

## 2.14 例 9：两个正态总体均值之差的置信区间（假定方差相等）

!!! important "例 9：$\\mu_1-\\mu_2$ 的置信区间，假定 $\\sigma_1^2=\\sigma_2^2=\\sigma^2$"
    沿用 2.13 节的模型设定，**额外假定** $\sigma_1^2=\sigma_2^2=\sigma^2$（方差相等，但具体数值仍未知）。构造 $\mu_1-\mu_2$ 的置信系数为 $1-\alpha$ 的置信区间。

!!! note "求解：第一步，构造分子部分（标准化的均值之差）"
    由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$\bar X-\mu_1\sim N(0,\sigma^2/m)$，$\bar Y-\mu_2\sim N(0,\sigma^2/n)$。由于 $X$ 样本和 $Y$ 样本相互独立，$\bar X$（只依赖 $X$ 样本）和 $\bar Y$（只依赖 $Y$ 样本）也相互独立，两个独立正态变量之差仍是正态，均值相减、方差相加：

    $$
    (\bar X-\bar Y)-(\mu_1-\mu_2)\sim N\Big(0,\ \sigma^2\Big(\frac1m+\frac1n\Big)\Big),
    $$

    标准化：

    $$
    \frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sigma\sqrt{1/m+1/n}}\sim N(0,1).\tag{6}
    $$

!!! note "求解：第二步，构造分母部分（合并的方差估计）"
    记 $S_X^2=\frac1{m-1}\sum_{i=1}^m(X_i-\bar X)^2$，$S_Y^2=\frac1{n-1}\sum_{j=1}^n(Y_j-\bar Y)^2$。由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$(m-1)S_X^2/\sigma^2\sim\chi^2_{m-1}$，$(n-1)S_Y^2/\sigma^2\sim\chi^2_{n-1}$，且这两个卡方变量相互独立（同样是因为 $S_X^2$ 只依赖 $X$ 样本、$S_Y^2$ 只依赖 $Y$ 样本，两组样本本身独立）。由独立卡方变量的可加性（[Topic2-数理统计基础](Topic2-数理统计基础.md) 已证明：自由度相加）：

    $$
    \frac{(m-1)S_X^2+(n-1)S_Y^2}{\sigma^2}\sim\chi^2_{m+n-2}.\tag{7}
    $$

!!! tip "补充内容，非源材料原文：为什么 (6) 和 (7) 两部分相互独立"
    源材料在写出 (6)、(7) 之后直接说"by independence"就合并成了 $t$ 分布，没有解释这里的"独立"具体指哪两个量互相独立。这一步补全如下：要把 (6) 和 (7) 合并成一个 $t$ 统计量（$t_k=Z/\sqrt{W/k}$ 的形式），需要 (6) 里的标准正态量与 (7) 里的卡方量**相互独立**。这可以分两层来看：
    - **同一样本内部**：[Topic2-数理统计基础](Topic2-数理统计基础.md) 的经典结论告诉我们，对单个正态样本，样本均值与样本方差相互独立——所以 $\bar X\perp S_X^2$，$\bar Y\perp S_Y^2$。
    - **两个样本之间**：题设直接假定 $X$ 样本整体与 $Y$ 样本整体独立，所以 $(\bar X,S_X^2)$ 这一对（只依赖 $X$ 样本）与 $(\bar Y,S_Y^2)$ 这一对（只依赖 $Y$ 样本）互相独立。

    combining 这两层：$\bar X,\bar Y,S_X^2,S_Y^2$ 这四个随机变量**两两独立**（严格地说是联合独立，四个连在一起相互独立，而不只是两两分别独立，但对正态分布这两种独立性是等价的）。于是 (6) 里只用到了 $\bar X,\bar Y$，(7) 里只用到了 $S_X^2,S_Y^2$，两边各自是四个独立随机变量的函数、且用到的变量集合不重叠，所以整体上 (6) 和 (7) 相互独立。$\blacksquare$

!!! note "求解：第三步，组合成 $t$ 统计量，并推出置信区间"
    由 $t$ 分布的定义，(6)（标准正态）除以 $\sqrt{(7)/(m+n-2)}$（独立卡方除以自由度再开根号），得到：

    $$
    T=\frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{\dfrac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}\Big(\dfrac1m+\dfrac1n\Big)}}\sim t_{m+n-2}.\tag{8}
    $$

    **注意分子里的 $\sigma$ 和分母里的 $\sigma^2$ 恰好约掉了**——这正是需要"假定 $\sigma_1^2=\sigma_2^2=\sigma^2$"的根本原因：如果两个方差不相等，(6) 里的 $\sigma$ 和 (7) 里合并出来的量就不是同一个 $\sigma$，没法这样约分，$T$ 也就不再是一个不依赖任何未知参数的枢轴量了（2.15 节末尾、以及本文第三部分 3.5-3.6 节会继续讨论这种"方差不相等"的情形，即 Behrens-Fisher 问题）。

    $T$ 的分布 $t_{m+n-2}$ 不依赖 $\mu_1,\mu_2,\sigma^2$，是合法的枢轴量。跟 2.1 节完全相同的代数操作（把 $P(\lvert T\rvert\leq t_{m+n-2,\alpha/2})=1-\alpha$ 展开、移项，不再重复每一步），得到 $\mu_1-\mu_2$ 的置信区间：

    $$
    (\bar X-\bar Y)\pm t_{m+n-2,\alpha/2}\sqrt{\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}\Big(\frac1m+\frac1n\Big)}.\tag{9}
    $$

!!! important "数值算例：Professor Salaries 数据集的两个均值差 CI"
    **正教授（$X$）vs. 助理教授（$Y$）**：$m=266,n=67,\bar x=126772,\bar y=80776,S_X=27719,S_Y=8174$（这两个是标准差，不是方差；表格里写成 $S_X^2=27719^2$ 是源材料展示 $S_X^2$ 这个量时直接把标准差和平方符号写在一起的记法，本文核对过：如果 $S_X$ 是方差而非标准差，后面算出来的数值会明显对不上，已用 Python 交叉验证确认 $27719,8174$ 是标准差）。自由度 $m+n-2=331$，$t_{331,0.025}\approx1.967$。代入 (9)：

    $$
    (126772-80776)\pm1.967\sqrt{\frac{265\times27719^2+66\times8174^2}{331}\Big(\frac1{266}+\frac1{67}\Big)}\approx45996\pm6741\approx[39255.23,\ 52736.97].
    $$

    跟源材料给出的 $[39255.23,52737.01]$ 基本一致（小数点后差异属于查表 $t_{331,0.025}$ 精度导致的四舍五入）。

    **男性（$X$）vs. 女性（$Y$）**：$m=358,n=39,\bar x=115090,\bar y=101002,S_X=30437,S_Y=25922$，自由度 $395$，$t_{395,0.025}\approx1.966$。代入 (9)，得到 $[4131.91,\ 24044.09]$，跟源材料给出的 $[4131.107,24044.910]$ 基本一致。

    本文已用 Python（`scipy.stats.t.ppf`）独立重算了这两个区间的每一步（含 $t$ 分位数、合并方差 $S_p^2$、标准误），跟源材料给出的最终区间都能对上（小数点后一两位的差异是查表精度造成的，不是公式或计算错误）。

---

## 2.15 例 10：两个正态总体方差之比的置信区间

!!! important "例 10：$\\sigma_1^2/\\sigma_2^2$ 的置信区间"
    沿用 2.13 节的模型设定（**这次不需要假定两个方差相等**——事实上，这个置信区间本身常常就是用来**检验**"方差是否相等"这个假定是否成立的）。构造 $\sigma_1^2/\sigma_2^2$ 的置信系数为 $1-\alpha$ 的置信区间。

!!! note "求解：构造 $F$ 分布枢轴量"
    沿用例 9 里的记号 $S_X^2,S_Y^2$。由 2.14 节已经用过的两条独立卡方结论 $(m-1)S_X^2/\sigma_1^2\sim\chi^2_{m-1}$、$(n-1)S_Y^2/\sigma_2^2\sim\chi^2_{n-1}$（这里不再要求 $\sigma_1^2=\sigma_2^2$，两个卡方变量各自除以各自的真实方差即可），且两者独立（理由跟 2.14 节 TIP 补充说明完全一样）。回顾 $F$ 分布的定义（若 [Topic2-数理统计基础](Topic2-数理统计基础.md) 尚未明确给出这条定义，这里作为标准抽样分布结论补充）：两个独立卡方变量各自除以自由度、再相除，服从 $F$ 分布，自由度分别是分子、分母各自的自由度。这里取

    $$
    \frac{S_Y^2/\sigma_2^2}{S_X^2/\sigma_1^2}=\frac{(n-1)S_Y^2/\sigma_2^2\big/(n-1)}{(m-1)S_X^2/\sigma_1^2\big/(m-1)}=\frac{\sigma_1^2}{\sigma_2^2}\times\frac{S_Y^2}{S_X^2}\sim F_{n-1,m-1}.
    $$

!!! warning "易错点：$F$ 分布的两个自由度顺序是 $n-1,m-1$，不是 $m-1,n-1$"
    这里非常容易顺手写反。原因是**分子是哪个样本的卡方，$F$ 分布的第一个自由度就是哪个样本的**：上面这个比值是"$Y$ 样本的卡方（除以自由度）"除以"$X$ 样本的卡方（除以自由度）"，所以是 $Y$ 的自由度 $n-1$ 在前、$X$ 的自由度 $m-1$ 在后，即 $F_{n-1,m-1}$，**跟 $X,Y$ 或者 $m,n$ 在题目里出现的先后顺序无关，只看谁被放在分子**。构造这个比值时特意把 $Y$（而不是 $X$）放在分子，是因为最终要求的是 $\sigma_1^2/\sigma_2^2$（$X$ 方差比 $Y$ 方差），这样安排能让代数整理更直接（见下一步）。

!!! note "求解：反解出置信区间"
    记 $F_{n-1,m-1;p}$ 为 $F_{n-1,m-1}$ 分布的上 $p$ 分位数。确定 $a=F_{n-1,m-1;1-\alpha/2}$，$b=F_{n-1,m-1;\alpha/2}$，使

    $$
    P_{\boldsymbol\theta}\Big(a\leq\frac{\sigma_1^2}{\sigma_2^2}\cdot\frac{S_Y^2}{S_X^2}\leq b\Big)=1-\alpha,\qquad\forall\boldsymbol\theta=(\mu_1,\mu_2,\sigma_1^2,\sigma_2^2).
    $$

    两端同乘 $S_X^2/S_Y^2>0$（不等号方向不变）：

    $$
    a\cdot\frac{S_X^2}{S_Y^2}\leq\frac{\sigma_1^2}{\sigma_2^2}\leq b\cdot\frac{S_X^2}{S_Y^2}.
    $$

    所以 $\sigma_1^2/\sigma_2^2$ 的置信区间是

    $$
    \Big[\frac{S_X^2}{S_Y^2}F_{n-1,m-1;1-\alpha/2},\ \frac{S_X^2}{S_Y^2}F_{n-1,m-1;\alpha/2}\Big].\tag{10}
    $$

!!! important "数值算例：Professor Salaries 数据集的方差比 CI"
    **正教授 vs. 助理教授**：$S_X^2/S_Y^2=27719^2/8174^2\approx11.50$，$F_{66,265;0.975}\approx0.666$，$F_{66,265;0.025}\approx1.436$。代入 (10)：

    $$
    [11.50\times0.666,\ 11.50\times1.436]\approx[7.66,\ 16.51].
    $$

    **这个区间完全不包含 1**——说明"正教授和助理教授薪水方差相等"这个假定，从数据上看很难成立，这也意味着**例 9 里对这组数据用"假定方差相等"的方法算出的均值差置信区间，理论上并不十分恰当**（源材料在这里明确标注"CI for the means is not very appropriate"）。

    **男性 vs. 女性**：$S_X^2/S_Y^2=30437^2/25922^2\approx1.38$，$F_{38,357;0.975}\approx0.591$，$F_{38,357;0.025}\approx1.541$。代入 (10)：

    $$
    [1.38\times0.591,\ 1.38\times1.541]\approx[0.81,\ 2.12].
    $$

    **这个区间包含 1**，说明"男性和女性薪水方差相等"这个假定是站得住脚的——例 9 里对这组数据用"假定方差相等"的方法，是合理的（源材料标注"CI for the means is ok"）。

    本文已用 Python（`scipy.stats.f.ppf`，dfn=$n-1$、dfd=$m-1$）独立重算了这两个区间，四个 $F$ 分位数和最终区间都跟源材料一致。

!!! note "承上启下：方差不相等时怎么办"
    例 10 的结果直接带出一个问题：**如果两个总体的方差真的不相等（就像"正教授 vs. 助理教授"这组数据显示的那样），例 9 那套"假定方差相等"的方法就不适用了，那 $\mu_1-\mu_2$ 的置信区间该怎么构造？** 这正是历史上著名的 **Behrens-Fisher 问题**——本文把它安排在第三部分"近似置信区间"这一节里处理（因为在方差不相等、样本量又不算特别大的情况下，很难找到一个精确的枢轴量，只能借助中心极限定理构造近似置信区间），具体解法见本文 3.5 节（CLT 近似）和 3.6 节（Welch 近似）。

---

# 第三部分：近似置信区间

## 3.1 一般框架：什么是"渐近有效"的置信区间

!!! important "为什么需要近似方法"
    第二部分（枢轴量法）里用到的每一个精确置信区间，都依赖于**能够精确求出某个统计量的分布**——比如 $\bar X$ 在正态总体下精确服从正态分布，$(n-1)S^2/\sigma^2$ 精确服从 $\chi^2_{n-1}$。但很多常见分布（比如接下来会遇到的 Bernoulli 分布、Poisson 分布）并不存在这样一个能凑出已知精确分布的枢轴量。这时候的出路是**大样本理论**：利用中心极限定理（CLT）和弱大数定律（WLLN），构造一个**只有当样本量 $n$ 足够大时才近似成立**的枢轴量。这类方法还有一个额外的好处：**不需要事先假设总体服从某个特定分布的具体形式**（比如不需要正态性假设），只需要总体的均值、方差存在且有限，CLT 就能起作用——这也是为什么这类方法常被称为"非参数"风格的方法。

!!! important "定义 8（渐近有效置信区间，源 PPT 标号 Asymptotically valid CI）"
    设 $\hat\theta_1(\boldsymbol X_n),\hat\theta_2(\boldsymbol X_n)$ 是基于样本量为 $n$ 的样本 $\boldsymbol X_n$ 构造的一对统计量。如果

    $$
    \lim_{n\to\infty}P_\theta\big(\hat\theta_1(\boldsymbol X_n)\leq\theta\leq\hat\theta_2(\boldsymbol X_n)\big)\geq1-\alpha,\qquad\forall\theta\in\Theta,
    $$

    那么 $[\hat\theta_1(\boldsymbol X_n),\hat\theta_2(\boldsymbol X_n)]$ 被称为 $\theta$ 的一个置信水平**近似**为 $1-\alpha$ 的置信区间（渐近有效）。

!!! note "跟定义 4（精确置信区间）的区别"
    本文 1.6 节的定义 4 要求覆盖概率对**每一个固定的样本量 $n$**都满足 $\geq1-\alpha$；这里的定义 8 只要求覆盖概率**当 $n\to\infty$ 时的极限**满足 $\geq1-\alpha$——对任何一个具体、有限的样本量 $n$，覆盖概率实际是多少并不确定，只是"当 $n$ 越来越大时会越来越接近 $1-\alpha$"。这也是为什么这类方法只应该在样本量足够大时使用；本文 3.4 节的数值算例会具体展示"样本量太小时近似方法有多不准"。

!!! note "贯穿本节的一个通用技巧：用一致估计量替换未知参数（补充内容，非源材料原文的统一提法，但每个具体例子源材料都用了这个操作）"
    接下来的每一个例子都会遇到同一个模式：CLT 给出的枢轴量 $\sqrt n(\hat\theta-\theta)/\sqrt{v(\theta)}\to N(0,1)$（$v(\theta)$ 是渐近方差，往往依赖未知的 $\theta$ 本身），但因为 $v(\theta)$ 依赖 $\theta$，这个枢轴量其实**还不满足"分布不依赖参数"这条要求**（$v(\theta)$ 里含 $\theta$，虽然分布是 $N(0,1)$，但表达式本身没法直接反解出 $\theta$ 的区间）。解决办法是：把 $v(\theta)$ 换成一个**依概率收敛到 $v(\theta)$ 的一致估计量** $v(\hat\theta)$（比如用 $\bar X_n(1-\bar X_n)$ 替换 $\theta(1-\theta)$）。这一步替换依赖的是一条比 CLT 更进一步的组合定理（Slutsky 型定理：如果 $Z_n\to N(0,1)$ 依分布收敛，$W_n\to c>0$ 依概率收敛，那么 $Z_n\sqrt{c/W_n}$ 依分布仍收敛到 $N(0,1)$）——源材料在这里引用了"Theorem 7(ii) 或 Theorem 6(iii)"（书上第七章），本文没有核对这两个定理编号是否跟 [Topic2-数理统计基础](Topic2-数理统计基础.md) 里的编号能直接对应，如果对应不上，可以把这里当成对 Slutsky 型定理的独立引用。

---

## 3.2 例 11：Bernoulli 分布的近似置信区间——次品率问题

!!! important "例 11：产品次品率的置信区间（源 PPT 标号 Example 7）"
    某工厂产品的次品率长期来看是 $\theta$。只有当次品率低于 0.01 时，某商店才会向这家工厂进货。现在随机抽取 100 件产品，发现其中 3 件是次品。商店应不应该进货？

    点估计：$\hat\theta=\bar X=3/100=0.03=3\%$。单看点估计，$3\%>1\%$，似乎不该进货；但点估计没有告诉我们这个 $3\%$ 本身有多可靠，需要构造置信区间才能给出更负责任的判断。

!!! note "方法一：从 CLT 出发，解一个关于 $\\theta$ 的二次不等式"
    设 $X_1,\ldots,X_n$ 是来自 $B(1,\theta)$ 的随机样本（$X_i=1$ 表示第 $i$ 件是次品，$X_i=0$ 表示合格）。$E_\theta X_1=\theta$，$\sigma_\theta^2(X_1)=\theta(1-\theta)$（Bernoulli 分布的标准结论），由 CLT：

    $$
    T=\frac{\sqrt n(\bar X_n-\theta)}{\sqrt{\theta(1-\theta)}}\xrightarrow{d}N(0,1).
    $$

    当 $n$ 足够大时，近似地有 $P(\lvert T\rvert\leq z_{\alpha/2})\approx1-\alpha$。把这个不等式展开、反解出关于 $\theta$ 的区间（记 $z=z_{\alpha/2}$ 简化书写）：

    $$
    \lvert T\rvert\leq z\iff T^2\leq z^2\iff\frac{n(\bar X_n-\theta)^2}{\theta(1-\theta)}\leq z^2\iff n(\bar X_n-\theta)^2\leq z^2\theta(1-\theta)
    $$

    （最后一步两边同乘 $\theta(1-\theta)>0$，不等号方向不变）。把左边展开、所有项移到左边，整理成关于 $\theta$ 的二次不等式：

    $$
    n\bar X_n^2-2n\bar X_n\theta+n\theta^2\leq z^2\theta-z^2\theta^2\iff\theta^2(n+z^2)-\theta(2n\bar X_n+z^2)+n\bar X_n^2\leq0.
    $$

    这是一个开口向上（$n+z^2>0$）的二次函数关于 $\theta$ 小于等于零，所以解集是两个根之间的闭区间 $[c_1,c_2]$，其中 $c_1,c_2$ 是方程 $\theta^2(n+z^2)-\theta(2n\bar X_n+z^2)+n\bar X_n^2=0$ 的两个根。由求根公式：

    $$
    \theta=\frac{(2n\bar X_n+z^2)\pm\sqrt{(2n\bar X_n+z^2)^2-4(n+z^2)n\bar X_n^2}}{2(n+z^2)}.
    $$

!!! tip "补充内容，非源材料原文：化简判别式，凑出源材料给出的最终形式"
    源材料直接给出了最终的 $c_1,c_2$ 公式，没有展示判别式化简的中间过程，这里补全。判别式：

    $$
    (2n\bar X_n+z^2)^2-4(n+z^2)n\bar X_n^2=4n^2\bar X_n^2+4n\bar X_nz^2+z^4-4n^2\bar X_n^2-4nz^2\bar X_n^2=4nz^2\bar X_n(1-\bar X_n)+z^4=z^2\Big[4n\bar X_n(1-\bar X_n)+z^2\Big].
    $$

    开根号：$\sqrt{\cdots}=z\sqrt{4n\bar X_n(1-\bar X_n)+z^2}=2z\sqrt{n\bar X_n(1-\bar X_n)+z^2/4}$。代回求根公式：

    $$
    \theta=\frac{2n\bar X_n+z^2\pm2z\sqrt{n\bar X_n(1-\bar X_n)+z^2/4}}{2(n+z^2)}=\frac{n\bar X_n+z^2/2\pm z\sqrt{n\bar X_n(1-\bar X_n)+z^2/4}}{n+z^2}.
    $$

    把分子、分母都提出一个 $n$（分子提 $n$，注意 $z\sqrt{n\bar X_n(1-\bar X_n)+z^2/4}=nz\sqrt{\bar X_n(1-\bar X_n)/n+z^2/(4n^2)}$），整理成源材料的形式：

    $$
    c_1,c_2=\frac n{n+z^2}\Big[\bar X_n+\frac{z^2}{2n}\pm z\sqrt{\frac{\bar X_n(1-\bar X_n)}n+\frac{z^2}{4n^2}}\Big].
    $$

    $\blacksquare$

!!! note "方法二：更简单的近似——用 WLLN 替换分母"
    方法一给出的区间形式复杂（有时候类似的不等式甚至没有闭式解）。一个更简单的做法：**在枢轴量的分母里，把未知的 $\theta(1-\theta)$ 直接换成一个基于数据算出来的一致估计**。记样本方差（这里分母用 $n$，不是 $n-1$）$S_n^2=\frac1n\sum_{i=1}^n(X_i-\bar X_n)^2$。对 0/1 取值的数据，$S_n^2$ 有一个特别简洁的表达式：

    $$
    S_n^2=\frac1n\sum_{i=1}^n(X_i-\bar X_n)^2=\frac1n\Big(\sum_{i=1}^nX_i^2-n\bar X_n^2\Big)=\frac1n\sum_{i=1}^nX_i^2-\bar X_n^2.
    $$

    因为 $X_i\in\{0,1\}$，$X_i^2=X_i$（0 的平方是 0，1 的平方是 1），所以 $\frac1n\sum X_i^2=\frac1n\sum X_i=\bar X_n$，于是

    $$
    S_n^2=\bar X_n-\bar X_n^2=\bar X_n(1-\bar X_n).
    $$

    由 WLLN，$\bar X_n\to\theta$（依概率），所以 $S_n^2=\bar X_n(1-\bar X_n)\to\theta(1-\theta)$（依概率，连续映射）。把枢轴量 $T$ 里的 $\theta(1-\theta)$ 换成 $S_n^2=\bar X_n(1-\bar X_n)$，由 3.1 节说明的 Slutsky 型定理，替换之后极限分布仍是 $N(0,1)$：

    $$
    \frac{\sqrt n(\bar X_n-\theta)}{\sqrt{\bar X_n(1-\bar X_n)}}\xrightarrow{d}N(0,1).
    $$

    这一次分母不再含未知的 $\theta$，可以直接展开反解（这一步是标准的绝对值不等式移项，跟 2.1 节的操作完全相同，不再重复每一步）：

    $$
    P_\theta\Big[\bar X_n-z_{\alpha/2}\sqrt{\frac{\bar X_n(1-\bar X_n)}n}\leq\theta\leq\bar X_n+z_{\alpha/2}\sqrt{\frac{\bar X_n(1-\bar X_n)}n}\Big]\approx1-\alpha,
    $$

    即置信区间

    $$
    \bar X_n\pm z_{\alpha/2}\sqrt{\frac{\bar X_n(1-\bar X_n)}n}.
    $$

    相应地，**单侧**置信上限、下限（把 $z_{\alpha/2}$ 换成 $z_\alpha$，道理跟 2.6 节完全相同）：

    $$
    \bar X_n-z_\alpha\sqrt{\frac{\bar X_n(1-\bar X_n)}n}\quad(\text{下限}),\qquad\bar X_n+z_\alpha\sqrt{\frac{\bar X_n(1-\bar X_n)}n}\quad(\text{上限}).
    $$

!!! important "数值算例：次品率 $\\theta$ 的置信区间"
    代入 $n=100,\bar X_n=0.03,z_{0.025}=1.96,z_{0.05}=1.645$：

    **方法二（简化版）双侧 95% CI：**

    $$
    0.03\pm1.96\sqrt{\frac{0.03\times0.97}{100}}\approx0.03\pm0.0334\approx[-0.34\%,\ 6.34\%].
    $$

    **单侧限**：下限 $\approx0.19\%$，上限 $\approx5.80\%$。

    **方法一（精确二次不等式版）双侧 95% CI**（源材料没有给出这组数值，本文用 Python 代入公式补算）：约为 $[1.03\%,\ 8.45\%]$。

!!! tip "补充内容，非源材料原文：为什么两种方法给出的区间不一样，哪个更好"
    两个区间明显不同：方法二给出的下限是 **负数**（$-0.34\%$），但次品率 $\theta$ 本来就不可能小于 0；方法一给出的下限是正的（$1.03\%$），而且整个区间也往右偏移了不少。这不是巧合，而是两种方法本身的系统性差异：**方法二用样本估计量 $\bar X_n(1-\bar X_n)$ 替换了理论方差 $\theta(1-\theta)$ 之后，构造出来的是一个左右对称的区间 $\bar X_n\pm(\cdots)$——对称区间在 $\bar X_n$ 本身很接近 $0$（或 $1$）时，很容易"越界"到 $[0,1]$ 之外，因为它没有利用"$\theta$ 必须落在 $[0,1]$ 里"这条额外信息**；而方法一是直接对原始的、没有做替换的不等式求解，这个不等式本身自动带有"$\theta(1-\theta)\geq0$"的隐含约束，解出来的区间天然更贴合 $\theta\in[0,1]$ 这个真实的参数空间，所以不会出现负数下限。**样本量越大、$\bar X_n$ 越接近 $0.5$，两种方法给出的区间会越接近；样本量小、$\bar X_n$ 接近 $0$ 或 $1$ 时，方法二（简化版）的近似效果会比较差**——这正是本例次品率 $\bar X_n=0.03$（比较接近 0）的情形，能明显看出两者的差异。源材料在数值算例部分只给出了方法二（简化版）的计算结果，本文这里用 Python 补算了方法一的数值，用来直观对比。

!!! note "回到最初的问题：该不该进货"
    用简化版单侧置信上限来看，$\theta$ 的置信上限约为 $5.80\%$（用精确方法算出的单侧上限会比这个更保守，即更大，因为精确方法的整体区间本身就偏右移），**远高于商店要求的 $1\%$ 这条门槛**，说明"次品率低于 $1\%$"这个假设从数据上看不太站得住脚，商店恐怕不应该进货——虽然点估计 $3\%$ 本身也已经超过了 $1\%$ 这条线，但置信区间进一步说明，即便考虑到抽样误差（一次抽样只抽了 100 件，样本量不算特别大），也很难把真实次品率乐观地估计到 $1\%$ 以下。

---

## 3.3 例 12：Poisson 分布的近似置信区间

!!! important "例 12：Poisson 分布参数 $\\theta$ 的置信区间（源 PPT 标号 Example 8）"
    设 $X_1,\ldots,X_n$ 是来自 $P(\theta)$（Poisson 分布，$\theta>0$）的随机样本，构造 $\theta$ 的置信系数近似为 $1-\alpha$ 的置信区间。

!!! note "求解：跟例 11 完全相同的套路"
    Poisson 分布有一个特别的性质：$E_\theta X_1=\sigma_\theta^2(X_1)=\theta$（均值和方差是同一个参数）。由 CLT：

    $$
    \frac{\sqrt n(\bar X_n-\theta)}{\sqrt\theta}\xrightarrow{d}N(0,1).
    $$

    分母里的 $\theta$ 未知，跟例 11 方法二完全相同的操作——用一致估计量 $\bar X_n$（由 WLLN，$\bar X_n\to\theta$ 依概率）替换分母里的 $\theta$，由 Slutsky 型定理：

    $$
    \frac{\sqrt n(\bar X_n-\theta)}{\sqrt{\bar X_n}}\xrightarrow{d}N(0,1).
    $$

    分母不再含 $\theta$，跟例 11 一样直接展开反解（步骤相同，不再重复），得到置信区间：

    $$
    \bar X_n\pm z_{\alpha/2}\sqrt{\frac{\bar X_n}n}.
    $$

!!! note "源材料没有给出这个例子的数值算例"
    本文按"不编造"的原则，这里不额外杜撰一个数值场景——公式本身跟例 11 是同一套方法论的直接类比（只是把 Bernoulli 的方差 $\theta(1-\theta)$ 换成了 Poisson 的方差 $\theta$），有需要的话可以直接代入具体的 $n,\bar x_n$ 使用。

---

## 3.4 例 13：负指数分布的近似置信区间，及与精确方法的比较

!!! important "例 13：负指数分布参数 $\\theta$（即均值）的近似置信区间（源 PPT 标号 Example 9）"
    设 $X_1,\ldots,X_n$ 是来自负指数分布的随机样本，密度 $f(x;\theta)=\frac1\theta e^{-x/\theta}\,(x>0,\theta>0)$（**注意这里的参数化方式**：$\theta$ 本身就是均值，不是 2.10 节例 7 用的"速率" $\lambda$——两者关系是 $\theta=1/\lambda$）。构造 $\theta$ 的置信系数近似为 $1-\alpha$ 的置信区间。

!!! note "求解：还是同一套方法论"
    在这个参数化下，$E_\theta X_1=\theta$，$\sigma_\theta^2(X_1)=\theta^2$（负指数分布的标准结论）。由 CLT：

    $$
    \frac{\sqrt n(\bar X_n-\theta)}\theta\xrightarrow d N(0,1).
    $$

    用 $\bar X_n$（一致估计）替换分母里的 $\theta$（由 WLLN + Slutsky 型定理，理由跟例 11、例 12 完全相同）：

    $$
    \frac{\sqrt n(\bar X_n-\theta)}{\bar X_n}\xrightarrow d N(0,1).
    $$

    展开反解（步骤相同，不再重复），得到置信区间：

    $$
    \bar X_n\pm z_{\alpha/2}\frac{\bar X_n}{\sqrt n}.
    $$

!!! important "跟 2.10 节精确方法的直接对比：还是用灯泡寿命数据"
    源材料在这里明确提出问题"跟精确 CI 相比，哪个更好？"——本文用 2.10 节已经算过的灯泡寿命数据（$n=5,\bar x=2.6$，参数换算后对应这里的 $\theta=1/\lambda$）直接代入两种方法对比：

    $$
    \text{近似 CI：}\quad2.6\pm1.96\times\frac{2.6}{\sqrt5}\approx[0.32,\ 4.88].
    $$

    $$
    \text{精确 CI（2.10 节已算出）：}\quad[1.27,\ 8.00].
    $$

    **两个区间差异很大**——不仅长度差得远，近似 CI 的下限（$0.32$）比精确 CI 的下限（$1.27$）小了将近 1，中心位置也明显偏左。这直接说明：**在样本量很小（这里 $n=5$）的时候，近似方法的表现远不如精确方法**——这正是定义 8 那条"渐近有效"的字面含义：近似方法的可靠性依赖于 $n\to\infty$ 这个极限，$n=5$ 离"足够大"还差得很远，所以近似 CI 不可靠；而精确 CI 对任何样本量都是精确成立的（置信系数恒等于 $1-\alpha$，不需要 $n$ 大），只要精确方法存在，就应该优先使用精确方法，近似方法只是"精确方法不存在或求不出来时的退而求其次"。

!!! note "模拟研究：样本量多大才\"足够大\""
    源材料做了两组模拟研究，验证近似方法在样本量变大之后确实会变准：
    - **固定 $\theta=1,\alpha=0.05,n=100$**，重复抽样构造近似 CI，统计经验覆盖率，结果是 **0.938**，跟理论值 0.95 已经比较接近（但仍有明显差距，跟上面"$n=5$ 时差异巨大"的例子相呼应，$n=100$ 已经好了很多，但还没有完全达到理论水平）。本文用 Python 独立跑了一次同样设定的模拟（$20{,}000$ 次重复），得到经验覆盖率约 **0.945**，量级和方向都跟源材料给出的 0.938 一致（具体数值上的差异属于蒙特卡洛模拟本身的随机波动——源材料和本文用的随机种子、模拟次数都不同，两个数字本身都只是对真实覆盖率的估计，不代表其中一方有误）。
    - **固定 $\theta=1,\alpha=0.05$，让 $n$ 从几十变化到 1000**，画出"经验覆盖率 vs 样本量"的散点图：各点在 0.95 这条参考线上下波动，没有系统性地偏离，且波动幅度随 $n$ 增大有收窄的趋势——这直观验证了"近似方法的覆盖率会随样本量增大逐渐逼近理论值"这条渐近性质。

---

## 3.5 例 14：两正态总体均值之差的近似置信区间——Behrens-Fisher 问题（CLT 近似法）

!!! important "承接 2.14-2.15 节：方差不相等时怎么办"
    2.14 节构造 $\mu_1-\mu_2$ 的精确置信区间时，**必须假定** $\sigma_1^2=\sigma_2^2=\sigma^2$，因为只有方差相等，(6) 式分子里的 $\sigma$ 才能跟 (7) 式分母合并出来的 $\sigma$ 相互抵消，凑出不依赖任何未知参数的 $t_{m+n-2}$ 枢轴量。2.15 节的数值算例进一步发现：**"正教授 vs. 助理教授"这组数据的方差比置信区间根本不包含 1**，说明这组数据的方差相等假设站不住脚——那对这组数据、以及所有方差明显不相等的两正态总体比较问题，$\mu_1-\mu_2$ 的置信区间该怎么构造？这就是统计学历史上著名的 **Behrens-Fisher 问题**：当 $\sigma_1^2\neq\sigma_2^2$ 且都未知时，找不到一个精确的枢轴量，只能借助 CLT 构造近似解。

!!! note "求解：CLT 近似法"
    不假定方差相等，只需要 $X$ 样本、$Y$ 样本各自独立同分布、且两组样本相互独立。由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$\bar X-\mu_1\sim N(0,\sigma_1^2/m)$，$\bar Y-\mu_2\sim N(0,\sigma_2^2/n)$，两者独立（跟 2.14 节道理相同），所以对**任意**样本量 $m,n$（不需要趋于无穷），精确地有：

    $$
    \frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{\sigma_1^2/m+\sigma_2^2/n}}\sim N(0,1).
    $$

    问题在于 $\sigma_1^2,\sigma_2^2$ 都未知，没法直接使用这个式子。跟例 11-例 13 完全相同的思路——用一致估计量 $S_X^2,S_Y^2$ 替换未知的 $\sigma_1^2,\sigma_2^2$（由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 的标准结论，$S_X^2\to\sigma_1^2$、$S_Y^2\to\sigma_2^2$ 依概率），由 Slutsky 型定理，替换之后**当 $m,n$ 都趋于无穷时**，极限分布仍是标准正态（这一步不再对任意有限的 $m,n$ 精确成立，只是渐近成立，这也是为什么本节题目叫"近似"而不是"精确"）：

    $$
    Z=\frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{S_X^2/m+S_Y^2/n}}\xrightarrow[m,n\to\infty]{d}N(0,1).
    $$

    展开反解（同样的代数操作，不再重复），得到 $\mu_1-\mu_2$ 近似置信系数为 $1-\alpha$ 的置信区间：

    $$
    (\bar X-\bar Y)\pm z_{\alpha/2}\sqrt{\frac{S_X^2}m+\frac{S_Y^2}n}.
    $$

!!! important "数值算例：Professor Salaries 的 Behrens-Fisher 近似 CI"
    **正教授 vs. 助理教授**：$m=266,n=67,\bar x=126772,\bar y=80776,S_X=27719,S_Y=8174$，代入：

    $$
    45996\pm1.96\sqrt{\frac{27719^2}{266}+\frac{8174^2}{67}}\approx[42132.47,\ 49859.53],
    $$

    跟源材料给出的 $[42132.61,49859.64]$ 基本一致（小数点后的差异属于查表 $z_{0.025}$ 精度导致的四舍五入）。

    **对比 2.14 节"假定方差相等"给出的结果** $[39255.23,52737.01]$：Behrens-Fisher 近似给出的区间**更短**（宽度约 $7727$ vs. $13482$）——这符合直觉：这组数据的两个方差差异很大（$27719^2$ vs. $8174^2$，也正是 2.15 节算出方差比 CI 不含 1 的原因），"强行假定方差相等"会用一个被大方差样本（正教授组）"拉高"的合并方差去估计两组的不确定性，反而让区间偏宽；用各自真实的 $S_X^2/m,S_Y^2/n$ 分别加总，更准确地反映了两组各自的抽样误差。

    **男性 vs. 女性**：$m=358,n=39,\bar x=115090,\bar y=101002,S_X=30437,S_Y=25922$，代入得到 $[5362.92,\ 22813.08]$，跟源材料给出的 $[5354.112,22821.91]$ 基本一致（差异同样属于查表精度）。

---

## 3.6 例 14（续）：更精细的近似——Welch (1938) 解法

!!! note "为什么还需要进一步改进"
    3.5 节的 $Z$ 统计量只有当 $m,n$ **都**趋于无穷时才严格收敛到 $N(0,1)$；当 $m,n$ 不算特别大、或者两个方差差异悬殊时（跟"正教授 vs. 助理教授"这组数据的情形很像：$m=266$ 不算小，但 $n=67$ 相对小很多），直接用 $z_{\alpha/2}$ 会低估了不确定性。这跟本文 2.4-2.5 节"$\sigma^2$ 已知用 $z$、$\sigma^2$ 未知（要用 $S$ 估计）就该用尾部更厚的 $t$"是同一类道理：**这里的分母 $S_X^2/m+S_Y^2/n$ 本身也是估计出来的，用一个比正态分布尾部更厚的分布去描述会更准确**。

!!! important "Welch (1938) 的近似解（源 PPT 标号 CI for two variance: Welch 1938）"
    记

    $$
    T_*=\frac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{S_X^2/m+S_Y^2/n}}
    $$

    （表达式跟 3.5 节的 $Z$ 完全一样，只是记号换成 $T_*$，强调接下来要用不同的分布去近似它）。$T_*$ 并不精确服从任何一个标准的 $t$ 分布，但 Welch (1938) 证明了它可以用一个自由度为 $r$ 的 $t_r$ 分布很好地近似，其中 $r$ 取以下表达式四舍五入到最近的整数：

    $$
    r=\frac{\Big(\dfrac{S_X^2}m+\dfrac{S_Y^2}n\Big)^2}{\dfrac{S_X^4}{m^2(m-1)}+\dfrac{S_Y^4}{n^2(n-1)}}.
    $$

    对应的近似 $1-\alpha$ 置信区间是：

    $$
    (\bar X-\bar Y)\pm t_{r,\alpha/2}\sqrt{\frac{S_X^2}m+\frac{S_Y^2}n}.
    $$

!!! note "关于这条公式：本文如实说明能力边界"
    $r$ 的这个具体表达式来自"矩匹配"（moment matching）的思路——大致是把 $T_*$ 的分母当成某个卡方型随机变量除以自由度后的近似，再去匹配它的一阶、二阶矩来反解出等效自由度 $r$（这就是统计学里常说的 Satterthwaite/Welch 近似）。这一步推导本身涉及的矩计算相当繁琐，源材料也只是引用了 Welch (1938) 的结论，没有给出推导过程；本文同样只引用结论、不重新推导，这属于比本课程进度更深入的内容，如实标注，不在这里编造一个推导。

!!! important "这正是 R 语言 `t.test` 函数默认使用的方法"
    在 R 里跑 `t.test(x, y)`（不额外指定 `var.equal = TRUE`）时，默认 `var.equal = FALSE`，用的正是这里的 Welch 近似——这也是为什么这个方法在教材和软件里常被直接称为 "Welch's $t$-test" 或 "Welch–Satterthwaite 近似"。

!!! important "数值算例：Professor Salaries 的 Welch 近似"
    **正教授 vs. 助理教授**：代入 $m=266,n=67,S_X=27719,S_Y=8174$：

    $$
    r=\frac{(27719^2/266+8174^2/67)^2}{27719^4/(266^2\times265)+8174^4/(67^2\times66)}\approx324.34\ \longrightarrow\ \text{取整}=324.
    $$

    查表 $t_{324,0.025}\approx1.9673$，代入近似 CI 公式，得到 $[42118.00,\ 49874.00]$。**这跟本文核验时用 R 的 `t.test` 得到的官方输出 $t=23.334,\text{df}=324.34$、95% CI $=[42118.14,49874.11]$ 几乎完全一致**（小数点后的差异是浮点计算精度导致的），也直接验证了本文这里给出的 $r$ 公式和 CI 公式都是正确的。

    **男性 vs. 女性**：代入 $m=358,n=39,S_X=30437,S_Y=25922$，算出 $r\approx50.15$，取整 $=50$，$t_{50,0.025}\approx2.0084$，代入得到近似 CI $\approx[5147.26,\ 23028.74]$——注意这组数据的自由度只有 $50$（远小于样本总量 $358+39-2=395$），这正是因为两组样本量差异悬殊（$358$ vs. $39$），Welch 近似会自动"惩罚"这种不平衡，用一个远小于 $m+n-2$ 的有效自由度反映"小样本那一组其实贡献了更多的不确定性"这个事实。

!!! note "三种方法的横向对比（补充内容，非源材料原文，汇总本文 2.14、3.5、3.6 三节的结果）"
    用"正教授 vs. 助理教授"这组数据把三种方法的区间放在一起看：

| 方法 | 假设 | 95% CI | 区间宽度 |
| --- | --- | --- | --- |
| 2.14 节：假定方差相等（精确 $t_{m+n-2}$） | $\sigma_1^2=\sigma_2^2$ | $[39255.23,52737.01]$ | $13481.78$ |
| 3.5 节：CLT 近似（$z$） | 不需要方差相等，但需要 $m,n$ 都很大 | $[42132.47,49859.53]$ | $7727.06$ |
| 3.6 节：Welch 近似（$t_r$） | 不需要方差相等，$m,n$ 不需要都很大 | $[42118.00,49874.00]$ | $7756.00$ |

> 可以看到 **3.5 节和 3.6 节的结果非常接近**（因为这组数据里 $m=266$ 本身已经不小），但 **2.14 节"假定方差相等"给出的区间明显更宽、位置也偏左**——考虑到 2.15 节已经确认这组数据的方差并不相等，2.14 节的结果在这里其实是**不恰当的**（区间的宽度、位置都受到了错误假设的影响），3.5/3.6 节的近似方法才是这组数据更合适的选择；反过来，对"男性 vs. 女性"这组方差比 CI 包含 1 的数据，2.14 节"假定方差相等"的方法是合适的，用不用 Behrens-Fisher 近似方法差别不大。**这也是 2.15 节数值算例里"CI for the means is/is not appropriate"这两句标注背后的完整逻辑**：先用方差比的置信区间判断"方差相等"这个假设是否合理，再决定该用哪一种方法构造均值差的置信区间。

---

# 第四部分：置信域

## 4.1 例 15：$(\mu,\sigma^2)$ 的联合置信域

!!! note "承接 1.12 节"
    1.12 节已经给出了置信域的一般定义（定义 6），并指出"联合置信区间"（把两个一维区间直接做笛卡尔积）只是置信域的一种特殊构造方式，具体怎么构造留到本部分。本节先处理最基本的情形：**单个**正态总体里，$\mu$ 和 $\sigma^2$ 这一对参数的联合置信域。

!!! important "例 15：$N(\\mu,\\sigma^2)$ 总体，$(\\mu,\\sigma^2)$ 的联合置信域，源 PPT 标号 Example 6"
    设 $X_1,\ldots,X_n$ 是来自 $N(\mu,\sigma^2)$（$\mu,\sigma^2$ 都未知）的随机样本。构造 $(\mu,\sigma^2)$ 这一对参数的置信系数为 $1-\alpha$ 的联合置信域。

!!! note "求解：关键技巧——把每一侧的置信水平都设成 $\\sqrt{1-\\alpha}$"
    沿用本文反复用过的两条标准结论（[Topic2-数理统计基础](Topic2-数理统计基础.md)）：

    $$
    \frac{\sqrt n(\bar X-\mu)}\sigma\sim N(0,1),\qquad\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1},
    $$

    且这两个随机变量**相互独立**（正态样本下均值与方差独立，2.11 节已经用过这条结论）。这里的关键新想法是：**不直接让每一侧的覆盖概率等于 $1-\alpha$，而是让每一侧都等于 $\sqrt{1-\alpha}$**。具体地，从标准正态表里确定 $c>0$，使 $P(-c\leq Z\leq c)=\sqrt{1-\alpha}$（$Z\sim N(0,1)$）；从 $\chi^2_{n-1}$ 表里确定一对 $0<a<b$，使 $P(a\leq X\leq b)=\sqrt{1-\alpha}$（$X\sim\chi^2_{n-1}$）。记 $\boldsymbol\theta=(\mu,\sigma^2)$，于是：

    $$
    P_{\boldsymbol\theta}\Big[-c\leq\frac{\sqrt n(\bar X-\mu)}\sigma\leq c\Big]=\sqrt{1-\alpha},\tag{12}
    $$

    $$
    P_{\boldsymbol\theta}\Big[a\leq\frac{(n-1)S^2}{\sigma^2}\leq b\Big]=\sqrt{1-\alpha}.\tag{12'}
    $$

    **为什么要用 $\sqrt{1-\alpha}$ 而不是 $1-\alpha$**：因为 (12) 和 (12') 两个事件相互独立，把它们**同时**发生的概率相乘，$\sqrt{1-\alpha}\times\sqrt{1-\alpha}=1-\alpha$ 恰好凑回原来想要的置信水平——这是本节能得到**精确**（不是"至少"）等于 $1-\alpha$ 的联合置信域的根本原因。

!!! note "求解：把两个不等式分别改写成关于 $\\mu$、$\\sigma^2$ 的区域"
    先把 (12) 改写成关于 $\mu$ 的形式（这一步只是把不等式两边平方、乘 $\sigma^2$，跟之前多次做过的移项操作类似，不再逐步展开）：

    $$
    P_{\boldsymbol\theta}\Big[(\mu-\bar X)^2\leq\frac{c^2\sigma^2}n\Big]=\sqrt{1-\alpha}.\tag{13}
    $$

    再把 (12') 改写成关于 $\sigma^2$ 的形式（两边同乘 $\sigma^2$、除以 $a$ 或 $b$，注意不等号方向）：

    $$
    P_{\boldsymbol\theta}\Big[\frac{(n-1)S^2}b\leq\sigma^2\leq\frac{(n-1)S^2}a\Big]=\sqrt{1-\alpha}.\tag{14}
    $$

!!! note "求解：利用独立性，把两个概率相乘"
    由 (12)、(12')（也就是 (13)、(14)）的独立性：

    $$
    P_{\boldsymbol\theta}\Big[-c\leq\frac{\sqrt n(\bar X-\mu)}\sigma\leq c,\ a\leq\frac{(n-1)S^2}{\sigma^2}\leq b\Big]=P_{\boldsymbol\theta}\Big[(13)\text{式}\Big]\times P_{\boldsymbol\theta}\Big[(14)\text{式}\Big]=\sqrt{1-\alpha}\times\sqrt{1-\alpha}=1-\alpha.\tag{15}
    $$

    这就说明：$(\mu,\sigma^2)$ 同时落在 (13)、(14) 两个不等式描述的区域里，这件事发生的概率**精确等于** $1-\alpha$（不是"至少"，因为这里用的是独立事件概率相乘的等式，不是像定理 1 那样的不等式放缩）。

!!! important "结论：置信域的显式表达式"
    取 $c=z_\gamma$，$b=\chi^2_{n-1;\gamma}$，$a=\chi^2_{n-1;1-\gamma}$，其中

    $$
    \gamma=\frac{1-\sqrt{1-\alpha}}2
    $$

    （这样选取的道理：$P(-c\leq Z\leq c)=1-2P(Z>c)$，令其等于 $\sqrt{1-\alpha}$，解得 $P(Z>c)=(1-\sqrt{1-\alpha})/2=\gamma$，即 $c=z_\gamma$；卡方分布这边同样地把剩余的 $1-\sqrt{1-\alpha}$ 这部分概率平分到两条尾巴，各占 $\gamma$）。$(\mu,\sigma^2)$ 的置信系数为 $1-\alpha$ 的置信域是：

    $$
    (\mu-\bar X)^2\leq\frac{z_\gamma^2}n\sigma^2,\qquad\frac1{\chi^2_{n-1;\gamma}}\sum_{i=1}^n(X_i-\bar X)^2\leq\sigma^2\leq\frac1{\chi^2_{n-1;1-\gamma}}\sum_{i=1}^n(X_i-\bar X)^2.\tag{16}
    $$

!!! note "这个置信域长什么样：图形描述"
    源材料配了一张图（Figure 10.1，横轴 $\mu$，纵轴 $\sigma^2$）。(16) 式里的第一个不等式 $(\mu-\bar X)^2\leq(z_\gamma^2/n)\sigma^2$，等价于 $\lvert\mu-\bar X\rvert\leq(z_\gamma/\sqrt n)\sqrt{\sigma^2}$——**这是一条以 $\mu=\bar X$ 为对称轴、开口向上（沿 $\sigma^2$ 增大方向变宽）的抛物线内部区域**：$\sigma^2$ 越大，允许的 $\mu$ 偏离 $\bar X$ 的范围也越宽（因为 $\sigma^2$ 大意味着数据本身波动大，对均值的把握自然更宽松）。第二个不等式则是两条水平线 $\sigma^2=\frac1{\chi^2_{n-1;\gamma}}\sum(x_j-\bar x_n)^2$（上界）和 $\sigma^2=\frac1{\chi^2_{n-1;1-\gamma}}\sum(x_j-\bar x_n)^2$（下界）夹出的一条水平带。**整个置信域就是"抛物线内部"与"水平带"的交集**——形状像一个立在 $\mu=\bar X$ 正上方、上下被两条横线切断的"抛物线碗"，中心点大致在 $(\bar X,S^2)$ 附近。

!!! important "数值算例：正教授薪水的 $(\\mu,\\sigma^2)$ 联合置信域"
    沿用 2.11-2.15 节的正教授薪水数据框架，用 $m=266$ 的正教授样本代入（$\bar x=126772,S_X=27719$，把公式里的 $n$ 换成 $m$，$S^2$ 换成 $S_X^2$）：$\gamma=(1-\sqrt{0.95})/2\approx0.01266$。$z_\gamma\approx2.2365$（本文用 Python 核算，源材料没有直接给出这个具体数值算例，这里作为演示补充计算，不代表源材料原文）；$\chi^2_{265;\gamma}\approx319.13$，$\chi^2_{265;1-\gamma}\approx216.20$（同样用 Python 补算）。读者可以自行把这些数值代入 (16) 式，画出（或者想象）这个薪水数据对应的置信域大致长什么样——本文这里不重复展示图形，只是提供一组可以直接代入验证的数字。

---

## 4.2 例 16：两正态总体均值的联合置信域——独立情形（Šidák 校正）

!!! note "跟 4.1 节的关系"
    4.1 节处理的是**单个**总体里两个不同参数（$\mu,\sigma^2$）的联合置信域；本节要处理的是**两个不同总体**里，各自均值 $(\mu_1,\mu_2)$ 的联合置信域——沿用 2.13 节的模型设定（$X$ 样本 $\sim N(\mu_1,\sigma_1^2)$，$Y$ 样本 $\sim N(\mu_2,\sigma_2^2)$，两组样本**相互独立**）。**跟 4.1 节完全一样的技巧**——把每一侧的置信水平都设成 $\sqrt{1-\alpha}$，靠独立性让两个概率相乘凑出精确的 $1-\alpha$——在这里可以直接照搬，因为 $X$ 样本和 $Y$ 样本本来就相互独立。

!!! important "例 16：$(\\mu_1,\\mu_2)$ 的联合置信域，Šidák 校正"
    分别为 $\mu_1$、$\mu_2$ 构造置信水平为 $\sqrt{1-\alpha}$ 的（单总体）置信区间（2.11 节例 8 的方法，用 $t$ 分布），令 $\gamma=(1-\sqrt{1-\alpha})/2$（跟 4.1 节同一个 $\gamma$），得到：

    $$
    \Big[\bar X-t_{m-1,\gamma}\frac{S_X}{\sqrt m},\ \bar X+t_{m-1,\gamma}\frac{S_X}{\sqrt m}\Big]\times\Big[\bar Y-t_{n-1,\gamma}\frac{S_Y}{\sqrt n},\ \bar Y+t_{n-1,\gamma}\frac{S_Y}{\sqrt n}\Big].
    $$

    由于两个区间对应的事件相互独立（$X$ 样本、$Y$ 样本独立，各自的区间只依赖各自的样本），跟 4.1 节 (15) 式完全相同的独立性论证，两个事件同时成立的概率精确等于 $\sqrt{1-\alpha}\times\sqrt{1-\alpha}=1-\alpha$——这个矩形区域就是 $(\mu_1,\mu_2)$ 置信系数**精确**为 $1-\alpha$ 的联合置信域。这种做法在多重比较文献里称为 **Šidák 校正（Šidák correction）**，可以直接推广到 $k$ 个参数 $(\mu_1,\ldots,\mu_k)$ 的联合置信域（只要 $k$ 组样本两两独立，令每一侧的置信水平取 $(1-\alpha)^{1/k}$ 即可，$k=2$ 时 $(1-\alpha)^{1/2}=\sqrt{1-\alpha}$ 正是本节的特例）。

!!! important "数值算例：正教授 vs. 助理教授薪水均值的联合置信域"
    沿用 2.14 节的记号：$m=266,n=67,\bar x=126772,\bar y=80776,S_X=27719,S_Y=8174$。

    普通的（各自 95%）单侧置信区间：$\mu_1$（正教授）的 95% CI $\approx[123426,130118]$，$\mu_2$（助理教授）的 95% CI $\approx[78782,82770]$（本文用 Python 独立核算，跟源材料一致）。

    **Šidák 校正**：$\gamma=(1-\sqrt{0.95})/2\approx0.01266$（源材料写的是 $0.0123$，本文核算后判断这是一个精度更粗的四舍五入或 OCR 造成的近似值，$0.01266$ 才是精确值，但不影响后续结果，因为源材料紧接着给出的 $1-2\gamma=0.9746794$ 是精确值，能反推出精确的 $\gamma$）。代入 $t_{265,0.01266}$、$t_{66,0.01266}$，Šidák 校正后的联合置信域：

    $$
    [122949,\ 130595]\times[78491,\ 83061].
    $$

    跟源材料给出的 $[122950,130595]\times[78491,83061]$ 基本一致（个位数的差异是查表精度导致的四舍五入）。

---

## 4.3 例 17：两正态总体均值的联合置信域——相依情形（Bonferroni 校正）

!!! note "为什么需要一个新方法：独立性假设不总成立"
    4.2 节的 Šidák 校正**依赖一个关键前提**——两个总体（进而两个样本均值）相互独立。但很多实际问题里，我们关心的两个变量**本身就是相关的**：比如同一批人的身高和体重——身高高的人往往体重也更大，两者显然不独立。这时候不能再用"概率相乘"的技巧（相乘只对独立事件成立），需要一个**不依赖独立性**的通用方法。

!!! important "例 17：$(\\mu_1,\\mu_2)$ 的联合置信域，$X,Y$ 相依时"
    设 $(X_1,Y_1),\ldots,(X_n,Y_n)$ 是来自二元正态分布 $N(\mu_1,\mu_2,\sigma_1^2,\sigma_2^2,\rho)$ 的随机样本（$X$ 和 $Y$ 用同一个下标配对出现，比如同一个人的身高和体重，$\rho$ 是相关系数，**这次 $X$ 和 $Y$ 不独立**）。构造 $(\mu_1,\mu_2)$ 的置信系数**至少**为 $1-\alpha$ 的联合置信域。

!!! note "求解：Bonferroni 不等式（不需要独立性）"
    由 [Topic2-数理统计基础](Topic2-数理统计基础.md) 单样本的标准结论（这里只用到 $X$ 序列自身、$Y$ 序列自身各自的抽样分布，不需要 $X,Y$ 之间独立）：

    $$
    \frac{\sqrt n(\bar X-\mu_1)}{S_X}\sim t_{n-1},\qquad\frac{\sqrt n(\bar Y-\mu_2)}{S_Y}\sim t_{n-1}.
    $$

    分别取显著性水平 $\alpha/2$（**注意跟 Šidák 校正的区别：这里每一侧直接分配 $\alpha/2$，不是 $\gamma$**），即

    $$
    P\Big(\Big\lvert\frac{\sqrt n(\bar X-\mu_1)}{S_X}\Big\rvert\leq t_{n-1,\alpha/4}\Big)=1-\frac\alpha2,\qquad P\Big(\Big\lvert\frac{\sqrt n(\bar Y-\mu_2)}{S_Y}\Big\rvert\leq t_{n-1,\alpha/4}\Big)=1-\frac\alpha2
    $$

    （每个式子本身是双侧 $1-\alpha/2$ 的置信区间，每一条尾巴各占 $\alpha/4$，所以临界值下标是 $t_{n-1,\alpha/4}$）。**这一次不能像 4.1、4.2 节那样直接把两个概率相乘**（因为 $X,Y$ 相依，两个事件不独立），改用**布尔不等式（跟定理 1 用的是同一个工具）**：

    $$
    1-P\Big(\Big\lvert\frac{\sqrt n(\bar X-\mu_1)}{S_X}\Big\rvert\leq t_{n-1,\alpha/4}\ \text{且}\ \Big\lvert\frac{\sqrt n(\bar Y-\mu_2)}{S_Y}\Big\rvert\leq t_{n-1,\alpha/4}\Big)
    $$

    $$
    =P\Big(\Big\lvert\frac{\sqrt n(\bar X-\mu_1)}{S_X}\Big\rvert>t_{n-1,\alpha/4}\ \text{或}\ \Big\lvert\frac{\sqrt n(\bar Y-\mu_2)}{S_Y}\Big\rvert>t_{n-1,\alpha/4}\Big)\leq\frac\alpha2+\frac\alpha2=\alpha
    $$

    （中间这一步"或"事件的概率 $\leq$ 两个"或"分支概率之和，是布尔不等式，对任意事件都成立，不需要独立性）。取补集：

    $$
    P\Big(\Big\lvert\frac{\sqrt n(\bar X-\mu_1)}{S_X}\Big\rvert\leq t_{n-1,\alpha/4}\ \text{且}\ \Big\lvert\frac{\sqrt n(\bar Y-\mu_2)}{S_Y}\Big\rvert\leq t_{n-1,\alpha/4}\Big)\geq1-\alpha.
    $$

    于是 $(\mu_1,\mu_2)$ 的置信系数**至少**为 $1-\alpha$（不像 4.1、4.2 节那样精确等于 $1-\alpha$，只是一个保守下界）的联合置信域是：

    $$
    \Big[\bar X-t_{n-1,\alpha/4}\frac{S_X}{\sqrt n},\ \bar X+t_{n-1,\alpha/4}\frac{S_X}{\sqrt n}\Big]\times\Big[\bar Y-t_{n-1,\alpha/4}\frac{S_Y}{\sqrt n},\ \bar Y+t_{n-1,\alpha/4}\frac{S_Y}{\sqrt n}\Big].
    $$

    这种做法称为 **Bonferroni 校正（Bonferroni correction）**，同样可以直接推广到 $k$ 个参数（每一侧分配显著性水平 $\alpha/k$，跟样本之间是否独立完全无关）。

!!! tip "补充内容，非源材料原文：这正是定理 1 的推广"
    眼尖的话会发现，上面这套"布尔不等式 + 取补集"的论证，跟本文 1.11 节定理 1（置信限拼接）的证明**是同一个技巧**——只是定理 1 是把**一维参数**的两个单侧限（各自 $\alpha_1,\alpha_2$）拼接成一个双侧区间（$1-(\alpha_1+\alpha_2)$），这里是把**两个不同参数** $\mu_1,\mu_2$ 各自的区间"拼接"成一个二维联合区域（各自 $\alpha/2$，拼接后 $1-\alpha$）。两者背后是同一条更一般的原理：**只要给每个"局部"事件的犯错概率分配一个预算（加起来不超过 $\alpha$），用布尔不等式就能保证"所有局部事件同时成立"的犯错概率不超过预算之和**——这条原理不挑参数是几维、事件之间独不独立，是构造联合置信域最通用的工具，代价是**通常比精确方法（比如 4.1、4.2 节能用独立性凑出精确等式的情形）更保守（区间偏宽）**。

!!! important "数值算例：香港儿童身高体重的联合置信域"
    数据：$n=500$，$(X,Y)$ 是（体重，身高）的二元正态样本，**体重和身高显然相关**（$\hat\rho=0.48$，源材料散点图也直观显示了正相关趋势）。点估计：$\hat\mu_1=\bar X=126.7$（磅，体重），$\hat\mu_2=\bar Y=67.9$（英寸，身高），$\hat\sigma_1^2=S_{nX}^2=143.3$，$\hat\sigma_2^2=S_{nY}^2=3.9$（这两个是"除以 $n$"的最大似然版本方差，不是除以 $n-1$ 的 $S^2$，跟标准差 $S_X=\sqrt{143.3}\approx11.97,S_Y=\sqrt{3.9}\approx1.97$ 换算关系不大，本文数值计算时按标准差处理，两者在 $n=500$ 时的差异可以忽略）。$t_{499,0.0125}\approx2.248$。

    $$
    \text{体重}(\mu_1)\text{ 的区间：}\ 126.7\pm2.248\times\frac{11.97}{\sqrt{500}}\approx[125.50,\ 127.90].
    $$

    $$
    \text{身高}(\mu_2)\text{ 的区间：}\ 67.9\pm2.248\times\frac{1.97}{\sqrt{500}}\approx[67.70,\ 68.10].
    $$

    源材料给出的最终结果是 $[67.75,68.15]\times[125.5,127.9]$——**注意顺序是"身高 $\times$ 体重"，跟本文这里"体重 $\times$ 身高"的顺序正好相反**，本文按点估计对应关系核对过，源材料的第一个区间（$[67.75,68.15]$，中心在 $67.95$）对应的是身高、第二个区间（$[125.5,127.9]$，中心在 $126.7$）对应的是体重，只是列出顺序调换了，数值本身（体重区间）跟本文算出的 $[125.50,127.90]$ 完全一致；身高区间源材料给的中心是 $67.95$，比本文算出的中心 $67.9$ 高了 $0.05$，半宽度双方一致（都约 $0.20$），本文判断这是源材料表格里 $\bar Y=67.9$ 这个点估计本身做了四舍五入显示、真实值可能是 $67.90$ 到 $67.95$ 之间的某个数，传播到区间中心上产生了这个小偏移，不是公式错误。

---

## 4.4 Bonferroni 与 Šidák 两种校正方法的对比

!!! important "数值对比：正教授 vs. 助理教授薪水均值的联合置信域，两种方法都算一遍"
    4.2 节的数据（$X$ 样本、$Y$ 样本本来就相互独立）其实两种方法都能用——用来直接对比两种方法在同一组数据上的差异：

| 方法 | 是否需要独立性 | 每侧显著性水平 | $\mu_1$（正教授）区间 | $\mu_2$（助理教授）区间 |
| --- | --- | --- | --- | --- |
| Šidák 校正（4.2 节） | 需要 | $\gamma\approx0.01266$ | $[122949,130595]$ | $[78491,83061]$ |
| Bonferroni 校正（本文补算） | 不需要 | $\alpha/4=0.0125$ | $[122941,130603]$ | $[78485,83067]$ |

> **结论**：Bonferroni 校正给出的两个区间都**略宽**于 Šidák 校正（$\mu_1$ 区间宽度 $7662$ vs. $7645$，$\mu_2$ 区间宽度 $4581$ vs. $4571$），这正符合理论预期——**Bonferroni 不等式是一个不需要任何独立性假设的通用放缩，天然比"能利用独立性精确算出等式"的 Šidák 校正更保守**；但因为这组数据里 $X,Y$ 两个样本确实相互独立，Šidák 校正的精确置信系数恰好就是 $1-\alpha$，比 Bonferroni 校正（置信系数只保证 $\geq1-\alpha$，实际可能略高于 $1-\alpha$）更"划算"（区间更短，不浪费精度）——**这也是为什么"能用 Šidák 就不用 Bonferroni"：只有在像 4.3 节身高体重那样、变量之间确实相依时，才必须退而求其次，用更保守的 Bonferroni 校正**。

!!! note "留白：Holm–Bonferroni 方法"
    源材料在这里提到还有一种"没那么保守"的方法——**Holm–Bonferroni 方法**，但没有展开具体怎么做。本文按"不编造"的原则，这里不去猜测、补全一个源材料没有给出的具体构造过程，只是如实记录这个方法的存在，供感兴趣的读者自行查阅相关文献。


---

# 本章小结

!!! abstract "本文内容的逻辑脉络"
    本文目前覆盖了 Topic 4 提纲的全部四节：
    - **第一部分：基本概念**。从 [Topic3-点估计](Topic3-点估计.md) 已经提过的"点估计 vs 区间估计"这条分类切入（1.1 节），用一个香港儿童身高的直观例子先展示置信区间长什么样（1.2-1.4 节，包括一次"94.7% vs 38.2%"的覆盖率模拟，直观说明置信区间本身是随机的），引出评价区间估计好坏的两个标准——可靠度与精度，以及二者不能同时优化这条核心权衡关系（1.5 节）；接着给出置信区间的正式定义（定义 4，1.6 节），用一个完整例子（正态总体，$[\bar X-kS/\sqrt n,\bar X+kS/\sqrt n]$）演示置信系数和精度的具体计算，期间补全了"$E(S)$ 公式"的推导（1.7 节）；然后专门花两节澄清"置信区间到底在说什么"这个最容易被误解的概念——区分"抽样前的随机区间"和"抽样后的观测区间"，给出频率学派的正确解释（1.8-1.9 节）；最后给出置信限（定义 5）、置信限与置信区间的转换关系（定理 1，并补全了源材料只给图示、没给代数的证明）、以及置信域（定义 6，多维参数情形）的定义（1.10-1.12 节）。
    - **第二部分：构造置信区间的方法——枢轴量法**。从一个具体例子（正态总体，$\sigma^2$ 已知，例 4）出发，完整推导出基于 $Z=\sqrt n(\bar X-\mu)/\sigma$ 的置信区间，并补全了源材料留白的"为什么对称区间最短"的证明（2.1-2.2 节）；把这个具体例子的求解过程抽象成枢轴量法的四个通用步骤，给出枢轴量的正式定义（定义 7，2.3 节）；通过给同一个场景构造第二个枢轴量（基于 $t$ 分布），直接回答"枢轴量唯一吗"这个问题，并用模拟研究比较两个枢轴量给出的区间谁更精确，补充解释了"为什么基于 $t$ 的区间总是略长"（2.4-2.5 节）；推广到单侧置信限的构造，补充解释了"为什么单侧用 $z_\alpha$、双侧用 $z_{\alpha/2}$"（2.6 节）；总结"如何寻找枢轴量"的一般性三步策略（2.7 节）；最后用三个例子巩固整套方法——正态总体 $\sigma^2$ 未知的情形（2.8 节，补充解释了"为什么不直接用通常的 $S^2$"）、均匀分布 $U(0,\theta)$（2.9 节，补全了"最短区间"的完整证明，包括论证里途中发现并修正的一处简化）、指数分布灯泡寿命问题（2.10 节，补全了"$2\lambda\sum X_i\sim\chi^2_{2n}$"的证明）；后续又补充了单样本"$\mu,\sigma^2$ 均未知"这一最常用情形（2.11 节例 8，并在 2.12 节汇总了单样本 $\mu,\sigma^2$ 已知/未知的全部四种组合），以及两独立正态总体的比较——均值之差的置信区间（2.13-2.14 节例 9，假定方差相等，补全了"两部分为何相互独立"的证明）、方差之比的置信区间（2.15 节例 10，$F$ 分布法，并标注了 $F$ 分布两个自由度顺序的易错点）；例 9、例 10 的数值算例统一使用了 Professor Salaries 教授薪水数据集。

    - **第三部分：近似置信区间**。先说明为什么需要近似方法（很多分布凑不出精确枢轴量），给出渐近有效置信区间的正式定义（定义 8，3.1 节），并提炼出贯穿本部分的通用技巧——用一致估计量替换枢轴量分母里未知的渐近方差（Slutsky 型定理）；用这套技巧依次解决 Bernoulli 分布次品率问题（3.2 节例 11，补全了精确二次不等式解法的判别式化简，并跟简化的 WLLN 解法数值对比，讨论了两者差异的原因）、Poisson 分布（3.3 节例 12）、负指数分布（3.4 节例 13，直接用 2.10 节的灯泡数据跟精确 CI 数值对比，并独立重跑了一次模拟核验经验覆盖率）；最后回到两正态总体均值差问题，处理 2.14-2.15 节遗留的"方差不相等怎么办"——先给出 CLT 近似解（3.5 节例 14），再给出更精细的 Welch (1938) 近似解（3.6 节例 14 续，对应 R 语言 `t.test` 默认方法），并把 2.14/3.5/3.6 三种方法在同一组 Professor Salaries 数据上做了横向对比。

    - **第四部分：置信域**。先处理单个总体里 $(\mu,\sigma^2)$ 的联合置信域（4.1 节例 15），核心技巧是把 $\mu,\sigma^2$ 各自对应的两个事件的置信水平都设成 $\sqrt{1-\alpha}$、利用两者独立、相乘凑出精确的 $1-\alpha$，并给出了置信域"抛物线内部 ∩ 水平带"的图形描述；接着把同一个技巧搬到两个独立正态总体的均值对 $(\mu_1,\mu_2)$ 上，得到 Šidák 校正（4.2 节例 16）；当两个变量本身相依（不能再用"概率相乘"）时，改用不依赖独立性的 Bonferroni 校正（4.3 节例 17，用香港儿童身高体重数据演示，并指出这正是 1.11 节定理 1 证明技巧的直接推广）；最后把两种校正方法在同一组数据上做了横向对比，说明"能用 Šidák 就不用 Bonferroni"的道理（4.4 节）。

    四部分之间的关系：**第一部分回答"什么是好的置信区间、怎么评价它"，第二部分回答"在能找到精确枢轴量的场景下，具体怎么构造一维置信区间"，第三部分回答"找不到精确枢轴量时，退而求其次怎么办"，第四部分回答"参数不止一个、需要同时估计一组参数时，怎么把多个一维区间组合成一个联合区域"**——第三部分从头到尾都在跟第二部分做对比（例 13 直接用第二部分的灯泡数据数值对比，例 14 直接承接 2.14/2.15 节的结论），第四部分则是把第二、三部分已经构造好的一维区间，用两种不同的组合技巧（利用独立性的精确相乘、不需要独立性的 Bonferroni 放缩）拼接成二维区域——这也是本文特意把这四个部分按顺序紧邻编排在同一份笔记里的原因：后面的部分几乎都在直接调用前面部分已经证明过的结论和构造出来的具体区间，脱离前文单独理解后面的内容会比较困难。

!!! warning "本文目前仍未覆盖、或仍有缺口的内容"
    - **Topic 4 提纲的四节目前已经全部整理完毕**，本文暂时没有已知的"整节缺失"，以下是具体细节层面仍存在的缺口和留白，供后续修订参考。
    - **4.2 节 Šidák 校正数值算例里的 $\gamma$**，源材料给出的是 $0.0123$，本文用 Python 精确核算后是 $0.012660$——本文判断源材料这个数字是精度更粗的四舍五入或者 OCR 造成的近似值，已在 4.2 节正文里明确标注并按精确值计算，但没有找到源材料的原始计算过程来完全确认这处差异的来源。
    - **4.3 节香港儿童身高体重的数值算例，源材料给出的最终区间顺序是"身高 $\times$ 体重"，而本文按点估计的定义顺序推导得到的是"体重（$\mu_1$）$\times$ 身高（$\mu_2$）"**——本文已经在 4.3 节核对过两者数值本身是对应的，只是源材料展示时调换了顺序，并额外发现身高区间的中心跟本文算出来的中心差了 $0.05$（判断是点估计 $\bar Y=67.9$ 本身的四舍五入误差传播导致），已如实标注，但没有找到更高精度的原始数据来完全验证这处差异。
    - **4.3 节数值算例用到的 $\hat\sigma_1^2=143.3,\hat\sigma_2^2=3.9$，源材料标注为"除以 $n$"的版本（$S_{nX}^2,S_{nY}^2$），本文在数值计算时直接当成样本标准差的平方来使用（相当于近似成了除以 $n-1$ 的版本）**——因为 $n=500$ 很大，除以 $n$ 和除以 $n-1$ 的差异可以忽略不计，不影响最终区间的小数点后两位，但这是本文做的一个近似处理，已在正文里注明，不是源材料本身的表述。
    - **4.4 节提到的 Holm–Bonferroni 方法，源材料只提了名字，没有展开具体构造过程**，本文按"不编造"的原则，没有补充这部分内容，只如实记录了这个方法的存在。
    - **1.12 节"置信域"最初只给出了一般定义和形状示意，没有给出具体构造方法**——这个缺口已经在第四部分（4.1-4.3 节）补上，1.12 节本身的文字不再更新，读者可以直接参照第四部分获取具体构造方法。
    - **3.1 节提到的 Slutsky 型定理（用一致估计量替换渐近方差不改变极限分布）**，源材料原文引用的是"Theorem 7(ii) 或 Theorem 6(iii)"（源教材第七章），本文没有核对这两个定理编号是否能跟 [Topic2-数理统计基础](Topic2-数理统计基础.md) 里的定理编号直接对应——如果读者需要引用编号做作业或考试，建议以 [Topic2-数理统计基础](Topic2-数理统计基础.md) 里实际收录的定理编号为准，本文这里只是按内容引用了这条一般性原理。
    - **3.6 节 Welch (1938) 自由度 $r$ 的具体公式，本文只引用结论，没有给出矩匹配（moment matching / Satterthwaite 近似）的推导过程**——这条推导涉及的矩计算比本文其他"补充证明"都繁琐得多，已在 3.6 节明确标注这是能力边界之外的内容，不在这里勉强给出。
    - **3.3 节例 12（Poisson 分布）源材料没有给出对应的数值算例**，本文按"不编造"的原则，没有另外杜撰一个数值场景来"凑齐"跟其他例子一样的数值算例小节，只保留了公式推导。
    - **2.15 节引用 [Topic2-数理统计基础](Topic2-数理统计基础.md) 给出 $F$ 分布的定义**，但撰写本节时没有直接打开、核对 [Topic2-数理统计基础](Topic2-数理统计基础.md) 原文是否已经正式给出这条定义——如果没有，建议在 [Topic2-数理统计基础](Topic2-数理统计基础.md) 里补一条 $F$ 分布的正式定义，或者把 2.15 节这段回顾单独升级成本文自己的定义。
    - **2.14 节数值算例里 Professor Salaries 数据表格的 $S_X,S_Y$ 到底是标准差还是方差，源材料表格的原始 OCR 文本存在歧义**（列标题写的是 $S_X^2$，但数值紧跟着又带一个类似指数的符号）——本文已经用 Python 把两种理解都代入公式重新算了一遍，只有"$S_X,S_Y$ 是标准差"这一种理解能跟源材料给出的最终置信区间数值对上，因此本文按标准差处理，已在 2.14 节数值算例里注明这一判断依据。
    - **2.4 节对应的源 PDF 页面（"另一个枢轴量"）OCR 提取严重乱码**，本文依据上下文（标题 + 后续模拟研究给出的具体数值 $z_{0.025}=1.96,t_{99,0.025}=1.98$）重建了公式，已在 2.4 节详细说明重建依据，但**仍建议核对原始（非 OCR）课件**确认这一页公式表述的细节。
    - **1.6 节"置信系数可能严格小于置信水平"这一情形（覆盖概率依赖 $\theta$ 时）**，本文只是按定义指出了这种可能性，源材料和本文都**没有给出一个具体的例子**演示"置信系数 < 置信水平"的真实场景（本文目前遇到的所有例子，枢轴量的分布都不依赖参数，覆盖概率恒等于 $1-\alpha$，置信系数精确等于置信水平，没有用上定义 4 里"$\geq1-\alpha$"和"取下确界"这两处更一般的措辞）——如果后续材料给出这样的例子，需要补充进本文。
    - **1.7 节例 3 用到的"$E(\sqrt{\chi^2_k})=\sqrt2\,\Gamma(\tfrac{k+1}2)/\Gamma(\tfrac k2)$"这条卡方分布平方根的期望公式**，本文只引用了结论（并用它重新推导出了源材料给出的 $E(l_k)$ 公式，核对一致），但**没有从卡方分布的密度函数出发重新证明这条 Gamma 函数恒等式本身**——这属于更基础的概率论积分计算，超出本文范围，已在 1.7 节标注。
    - **2.9 节例 6 的"最短区间"证明里，本文一开始设想的"直接比较两个边界长度"的论证方式，中途发现其中一个边界（$a=0$）会让长度发散到无穷，因此改用更简单的论证（一个有限、一个无穷，直接得出有限的更短）**——这处推导路径上的调整已经如实保留在 2.9 节正文里，不是配方上的错误，而是一开始设想的论证方式比实际需要的更复杂，发现后选择了更直接的路径。
    - **2.10 节数值结果"$[1.27,8.01]$"跟本文重新计算的"$[1.27,8.00]$"之间 $0.01$ 的差异**，本文判断是查表精度造成的四舍五入差异（详见 2.10 节说明），但没有找到源材料使用的卡方分布表的精确取值来完全验证这一推测，如实标注。

---

# 公式与方法汇总

!!! abstract "使用说明"
    建议结合正文的具体推导一起记忆——尤其是枢轴量法的四个步骤、"为什么对称/单侧区间这样取"这类补充证明，题目换一个新的分布、新的参数场景时，往往需要重新走一遍"找估计量 → 确定分布 → 变换去参数化"这个流程，单纯记结论容易在新场景下无从下手。

!!! warning "编号提醒"
    下表中的"定义/定理/例"编号，都是 **Topic 4 内部独立重新计数**的结果，跟 Topic 1、2、3 里同样的编号是完全不同的内容，也**不是**照搬源 PPT 自己标注的编号（源 PPT 标号会在表格备注里单独注明），请勿混淆。

## 第一部分：基本概念

### 核心定义

| 名称 | 内容 |
| --- | --- |
| 定义 1（区间估计） | 一对统计量 $\hat g_1(\boldsymbol X)\leq\hat g_2(\boldsymbol X)$ 给出的区间 $[\hat g_1,\hat g_2]$ |
| 定义 2（可靠度 Reliability） | $P(g(\theta)\in[\hat g_1(\theta),\hat g_2(\theta)])$，越大越好 |
| 定义 3（精度 Precision） | $E[\hat g_2(\theta)-\hat g_1(\theta)]$，越小越好（期望长度） |
| 可靠度与精度的权衡 | 不能同时最优；Neyman 原则：固定可靠度下限 $1-\alpha$，求精度最高的区间 |
| 定义 4（置信区间，源 PPT Definition 1） | $P_\theta(\hat\theta_1(\boldsymbol X)\leq\theta\leq\hat\theta_2(\boldsymbol X))\geq1-\alpha,\forall\theta$；置信水平 $1-\alpha$；置信系数 $=\inf_\theta P_\theta(\cdots)$ |
| 定义 5（置信限，源 PPT Definition 3） | 置信上限 $\hat\theta_U$：$P_\theta(\theta\leq\hat\theta_U)\geq1-\alpha$；置信下限 $\hat\theta_L$：$P_\theta(\hat\theta_L\leq\theta)\geq1-\alpha$ |
| 定理 1（置信限拼接，源 PPT Lemma 1） | 下限置信水平 $1-\alpha_1$ + 上限置信水平 $1-\alpha_2$（且 $\hat\theta_L\leq\hat\theta_U$）$\Rightarrow[\hat\theta_L,\hat\theta_U]$ 置信水平 $1-(\alpha_1+\alpha_2)$；**本文补全完整证明**（Bonferroni 型论证） |
| 定义 6（置信域，源 PPT Definition 4） | $k\geq2$ 维参数；统计量 $S(\boldsymbol X)\subseteq\Theta$ 满足 $P_{\boldsymbol\theta}(\boldsymbol\theta\in S(\boldsymbol X))\geq1-\alpha,\forall\boldsymbol\theta$；联合置信区间是置信域的特殊情形（笛卡尔积） |

### 置信区间的频率解释

| 概念 | 含义 |
| --- | --- |
| 抽样前 | $[\hat\theta_1(\boldsymbol X),\hat\theta_2(\boldsymbol X)]$ 是随机区间 |
| 抽样后 | $[\hat\theta_1(\boldsymbol x),\hat\theta_2(\boldsymbol x)]$ 是确定的观测区间；$\theta$ 是否落在其中不是随机事件，不能说"概率大于 0.95" |
| 95% 的正确含义 | 重复抽样 $N$ 次、各自构造区间，大约至少 $0.95N$ 个区间盖住真值 $\theta$ |

### 例题一览（例 1–例 3）

| 编号 | 场景 | 要点 |
| --- | --- | --- |
| 例 1 | 香港儿童身高 | 直观展示置信区间 $[\bar X-1.96S/\sqrt n,\bar X+1.96S/\sqrt n]$ 长什么样 |
| 例 2 | 1000 次重复抽样模拟 | 系数 1.96 → 94.7% 覆盖；系数 0.5 → 38.2% 覆盖，直观验证"区间是随机的" |
| 例 3 | $N(\mu,\sigma^2)$，$[\bar X-kS/\sqrt n,\bar X+kS/\sqrt n]$ | 置信系数 $=P(\lvert T\rvert\leq k),T\sim t_{n-1}$；精度 $E(l_k)=2\sqrt2k\sigma\Gamma(n/2)/[\sqrt{n(n-1)}\Gamma((n-1)/2)]$（**本文补全 $E(S)$ 推导**） |

---

## 第二部分：构造置信区间的方法——枢轴量法

### 核心方法

| 名称 | 内容 |
| --- | --- |
| 枢轴量法四步骤 | (a) 找含 $\theta$ 且分布已知的随机变量；(b) 确定 $a<b$ 使其落在 $[a,b]$ 概率 $\geq1-\alpha$；(c) 重排不等式得到含 $\theta$ 的区间形式；(d) 该区间即所求 CI |
| 定义 7（枢轴量） | 随机变量的表达式依赖 $\theta$，但**分布不依赖** $\theta$；枢轴量**不唯一**（例 4 续二直接给出反例） |
| 寻找枢轴量的策略（2.7 节） | (1) 找好的估计量（常是充分统计量的函数）；(2) 确定其分布；(3) 做变换使分布不再依赖参数 |
| 单侧置信限的枢轴量法 | 上限：$\bar X+\sigma z_\alpha/\sqrt n$；下限：$\bar X-\sigma z_\alpha/\sqrt n$；**本文补充说明**为何单侧用 $z_\alpha$（全部 $\alpha$ 放一侧）而双侧用 $z_{\alpha/2}$（平分两侧） |

### 例题一览（例 4–例 7）

| 编号 | 分布/场景 | 枢轴量 | 置信区间 | 备注 |
| --- | --- | --- | --- | --- |
| 例 4 | $N(\mu,\sigma^2)$，$\sigma^2$ 已知 | $Z=\sqrt n(\bar X-\mu)/\sigma\sim N(0,1)$ | $[\bar X-\sigma z_{\alpha/2}/\sqrt n,\bar X+\sigma z_{\alpha/2}/\sqrt n]$ | 长度 $l_n=2\sigma z_{\alpha/2}/\sqrt n$；**本文补全"对称区间最短"的证明**；续：样本量 $n\geq16\sigma^2z_{\alpha/2}^2$ |
| 例 4（续二） | 同上，改用 $t$ 分布 | $T=\sqrt n(\bar X-\mu)/S\sim t_{n-1}$ | $[\bar X-St_{n-1,\alpha/2}/\sqrt n,\bar X+St_{n-1,\alpha/2}/\sqrt n]$ | 说明枢轴量不唯一；**OCR 乱码已重建，建议核对原始课件** |
| 例 4（续三） | $N(\mu,\sigma^2)$，$\mu$ 已知，$\sigma^2$ 未知 | $nS_\mu^2/\sigma^2\sim\chi^2_n$，$S_\mu^2=\frac1n\sum(X_i-\mu)^2$ | $[nS_\mu^2/\chi^2_{n;\alpha/2},\,nS_\mu^2/\chi^2_{n;1-\alpha/2}]$ | **本文补充说明**为何用 $S_\mu^2$ 而非通常 $S^2$（自由度 $n$ vs $n-1$） |
| 例 5 | 模拟比较例4 vs 例4续二 | — | $z$：经验覆盖 0.952；$t$：经验覆盖 0.948 | **本文补充解释**为何 $t$-based 区间总略长（用估计量代替已知常数） |
| 例 6 | $U(0,\theta)$ | $Y=X_{(n)}/\theta$，$f_Y(y)=ny^{n-1}$ | $[X_{(n)}/b,X_{(n)}/a]$，$b^n-a^n=1-\alpha$；最短：$[X_{(n)},X_{(n)}/\alpha^{1/n}]$ | **本文补全最短区间证明**（严格单调密度排除内部临界点，比较边界） |
| 例 7 | $\mathrm{Exp}(\lambda)$，灯泡寿命 | $2\lambda n\bar X\sim\chi^2_{2n}$ | $\lambda$：$[\chi^2_{2n;1-\alpha/2}/(2n\bar X),\chi^2_{2n;\alpha/2}/(2n\bar X)]$ | **本文补全 $2\lambda\sum X_i\sim\chi^2_{2n}$ 的证明**；数值例：$n=5,\bar x=2.6$，$1/\lambda$ 的 95% CI $\approx[1.27,8.00]$ |

### 单样本情形四组合汇总（2.12 节）

| 情形 | 置信区间 |
| --- | --- |
| $\sigma^2$ 已知，求 $\mu$ | $\bar X\pm\sigma z_{\alpha/2}/\sqrt n$ |
| $\sigma^2$ 未知，求 $\mu$ | $\bar X\pm St_{n-1,\alpha/2}/\sqrt n$ |
| $\mu$ 已知，求 $\sigma^2$ | $[nS_\mu^2/\chi^2_{n;\alpha/2},\,nS_\mu^2/\chi^2_{n;1-\alpha/2}]$ |
| $\mu$ 未知，求 $\sigma^2$ | $[(n-1)S^2/\chi^2_{n-1;\alpha/2},\,(n-1)S^2/\chi^2_{n-1;1-\alpha/2}]$ |

### 例题一览（例 8–例 10：单样本 $\mu,\sigma^2$ 均未知 + 两正态总体比较）

| 编号 | 分布/场景 | 枢轴量 | 置信区间 | 备注 |
| --- | --- | --- | --- | --- |
| 例 8 | $N(\mu,\sigma^2)$，$\mu,\sigma^2$ 均未知 | $\mu$：$T=\sqrt n(\bar X-\mu)/S\sim t_{n-1}$；$\sigma^2$：$(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ | $\mu$：$\bar X\pm St_{n-1,\alpha/2}/\sqrt n$；$\sigma^2$：$[(n-1)S^2/\chi^2_{n-1;\alpha/2},(n-1)S^2/\chi^2_{n-1;1-\alpha/2}]$ | 数值例：香港儿童身高，$n=100$，$\mu$ 的 95% CI $[67.4,68.2]$，$\sigma^2$ 的 95% CI $[3.18,5.57]$ |
| 例 9 | 两独立正态总体，$\mu_1-\mu_2$，假定 $\sigma_1^2=\sigma_2^2$ | $T=\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}(1/m+1/n)}}\sim t_{m+n-2}$ | $(\bar X-\bar Y)\pm t_{m+n-2,\alpha/2}\sqrt{\frac{(m-1)S_X^2+(n-1)S_Y^2}{m+n-2}(1/m+1/n)}$ | **本文补全"两部分为何相互独立"的证明**；数值例：Professor Salaries，正教授 vs 助理教授 $[39255.23,52737.01]$，男 vs 女 $[4131.11,24044.09]$ |
| 例 10 | 两独立正态总体，$\sigma_1^2/\sigma_2^2$，不需要方差相等 | $\dfrac{\sigma_1^2}{\sigma_2^2}\cdot\dfrac{S_Y^2}{S_X^2}\sim F_{n-1,m-1}$ | $\Big[\dfrac{S_X^2}{S_Y^2}F_{n-1,m-1;1-\alpha/2},\dfrac{S_X^2}{S_Y^2}F_{n-1,m-1;\alpha/2}\Big]$ | **本文标注了 $F$ 分布自由度顺序 $n-1,m-1$（不是 $m-1,n-1$）这一易错点**；数值例：Professor Salaries，正教授 vs 助理教授 $[7.66,16.51]$（不含 1，方差相等假定不成立）、男 vs 女 $[0.81,2.12]$（含 1，方差相等假定成立） |

---

## 第三部分：近似置信区间

### 核心方法

| 名称 | 内容 |
| --- | --- |
| 定义 8（渐近有效置信区间） | $\lim_{n\to\infty}P_\theta(\hat\theta_1(\boldsymbol X_n)\leq\theta\leq\hat\theta_2(\boldsymbol X_n))\geq1-\alpha,\forall\theta$；只要求覆盖概率的极限达标，不要求对每个有限 $n$ 都成立 |
| 通用技巧（3.1 节） | CLT 给出 $\sqrt n(\hat\theta-\theta)/\sqrt{v(\theta)}\to N(0,1)$，$v(\theta)$ 未知时用一致估计量 $v(\hat\theta)$ 替换，由 Slutsky 型定理极限分布不变 |

### 例题一览（例 11–例 14）

| 编号 | 分布/场景 | 枢轴量（替换后） | 置信区间 | 备注 |
| --- | --- | --- | --- | --- |
| 例 11 | $B(1,\theta)$，次品率 | $\sqrt n(\bar X_n-\theta)/\sqrt{\bar X_n(1-\bar X_n)}$ | 简化版：$\bar X_n\pm z_{\alpha/2}\sqrt{\bar X_n(1-\bar X_n)/n}$；精确二次不等式版另有闭式解 $c_1,c_2$ | **本文补全了精确版判别式化简过程**；数值例：$n=100,\bar X=0.03$，简化版 95% CI $[-0.34\%,6.34\%]$，本文补算精确版 $\approx[1.03\%,8.45\%]$，并解释了两者差异的原因 |
| 例 12 | $P(\theta)$，Poisson | $\sqrt n(\bar X_n-\theta)/\sqrt{\bar X_n}$ | $\bar X_n\pm z_{\alpha/2}\sqrt{\bar X_n/n}$ | 源材料无数值算例，本文未杜撰 |
| 例 13 | 负指数分布，$\theta=$ 均值 | $\sqrt n(\bar X_n-\theta)/\bar X_n$ | $\bar X_n\pm z_{\alpha/2}\bar X_n/\sqrt n$ | **本文用 2.10 节灯泡数据直接跟精确 CI 数值对比**（近似 $[0.32,4.88]$ vs 精确 $[1.27,8.00]$，$n=5$ 太小导致近似失效）；模拟研究：$n=100$ 经验覆盖 0.938（本文独立模拟约 0.945） |
| 例 14 | 两独立正态总体，$\mu_1-\mu_2$，不假定方差相等（Behrens-Fisher） | CLT 近似：$\dfrac{(\bar X-\bar Y)-(\mu_1-\mu_2)}{\sqrt{S_X^2/m+S_Y^2/n}}\to N(0,1)$ | $(\bar X-\bar Y)\pm z_{\alpha/2}\sqrt{S_X^2/m+S_Y^2/n}$ | 数值例：Professor Salaries，正教授 vs 助理教授 $[42132.47,49859.53]$，男 vs 女 $[5362.92,22813.08]$ |
| 例 14（续） | 同上，Welch (1938) 改进近似 | $T_*\approx t_r$，$r=\dfrac{(S_X^2/m+S_Y^2/n)^2}{S_X^4/(m^2(m-1))+S_Y^4/(n^2(n-1))}$ | $(\bar X-\bar Y)\pm t_{r,\alpha/2}\sqrt{S_X^2/m+S_Y^2/n}$ | 对应 R 语言 `t.test` 默认（`var.equal=FALSE`）方法；**本文只引用 $r$ 公式结论，未重新推导矩匹配过程**；数值例：正教授 vs 助理教授 $r\approx324.34$，CI $[42118.00,49874.00]$，跟 R 输出几乎完全一致 |

### 方法对比：2.14 / 3.5 / 3.6 三种方法在同一组数据上的表现（补充内容）

| 方法 | 假设 | Professor Salaries（正教授 vs 助理教授）95% CI | 宽度 |
| --- | --- | --- | --- |
| 2.14 节，假定方差相等（精确） | $\sigma_1^2=\sigma_2^2$ | $[39255.23,52737.01]$ | $13481.78$ |
| 3.5 节，CLT 近似 | 不需要方差相等，$m,n$ 需较大 | $[42132.47,49859.53]$ | $7727.06$ |
| 3.6 节，Welch 近似 | 不需要方差相等，$m,n$ 不需要都很大 | $[42118.00,49874.00]$ | $7756.00$ |

---

## 第四部分：置信域

### 核心方法

| 名称 | 内容 |
| --- | --- |
| 核心技巧（独立情形，4.1/4.2 节） | 把每个分量对应事件的置信水平设成 $\sqrt{1-\alpha}$（一般地，$k$ 个独立分量设成 $(1-\alpha)^{1/k}$），$\gamma=(1-\sqrt{1-\alpha})/2$；靠独立性相乘，得到**精确**等于 $1-\alpha$ 的联合置信域（Šidák 校正） |
| 核心技巧（相依/一般情形，4.3 节） | 每个分量取显著性水平 $\alpha/k$（$k$ 为参数个数），用布尔不等式（跟定理 1 同一技巧）得到**至少**为 $1-\alpha$ 的联合置信域（Bonferroni 校正），不需要独立性 |

### 例题一览（例 15–例 17）

| 编号 | 场景 | 方法 | 置信域 | 备注 |
| --- | --- | --- | --- | --- |
| 例 15 | 单正态总体 $(\mu,\sigma^2)$ 联合置信域 | 独立性相乘（$\sqrt{1-\alpha}$ 技巧） | $(\mu-\bar X)^2\leq(z_\gamma^2/n)\sigma^2$，且 $\sum(X_i-\bar X)^2/\chi^2_{n-1;\gamma}\leq\sigma^2\leq\sum(X_i-\bar X)^2/\chi^2_{n-1;1-\gamma}$ | 图形是"抛物线内部 ∩ 水平带"；数值例（正教授薪水）为本文补充演示 |
| 例 16 | 两独立正态总体 $(\mu_1,\mu_2)$ 联合置信域 | Šidák 校正 | $[\bar X\pm t_{m-1,\gamma}S_X/\sqrt m]\times[\bar Y\pm t_{n-1,\gamma}S_Y/\sqrt n]$ | 数值例：Professor Salaries，$[122949,130595]\times[78491,83061]$ |
| 例 17 | 两相依正态变量（二元正态）$(\mu_1,\mu_2)$ 联合置信域 | Bonferroni 校正 | $[\bar X\pm t_{n-1,\alpha/4}S_X/\sqrt n]\times[\bar Y\pm t_{n-1,\alpha/4}S_Y/\sqrt n]$ | **本文指出这是定理 1 证明技巧的推广**；数值例：香港儿童体重 $[125.50,127.90]\times$ 身高 $[67.70,68.10]$（源材料展示顺序相反，已在正文核对说明） |

### 方法对比：Šidák vs Bonferroni（同一组 Professor Salaries 数据，4.4 节）

| 方法 | 是否需要独立性 | $\mu_1$ 区间 | $\mu_2$ 区间 |
| --- | --- | --- | --- |
| Šidák 校正 | 需要 | $[122949,130595]$ | $[78491,83061]$ |
| Bonferroni 校正 | 不需要 | $[122941,130603]$ | $[78485,83067]$ |
