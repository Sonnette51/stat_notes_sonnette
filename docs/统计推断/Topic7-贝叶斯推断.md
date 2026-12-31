---
title: "Topic 7 贝叶斯推断"
tags:
  - 贝叶斯推断
  - 先验分布
  - 后验分布
  - 共轭先验
  - 贝叶斯估计
aliases:
  - "Topic7"
  - "贝叶斯推断"
  - "Bayesian Inference"
---

# Topic 7：贝叶斯推断

!!! abstract "本文在课程体系中的位置"
    Topic 1 至 Topic 6 全部建立在**频率学派（Frequentist）**框架之下：参数 $\theta$ 被当作一个固定但未知的常数，概率描述的是"重复抽样"这一虚拟过程中数据的随机性，由此发展出点估计（Topic 3）、置信区间（Topic 4）、参数与非参数假设检验（Topic 5、Topic 6）。

    本文引入一个不同的推断哲学——**贝叶斯学派（Bayesian）**。贝叶斯学派把参数 $\theta$ 本身也看作一个随机变量，用一个**先验分布** $\pi(\theta)$ 刻画"在看到数据之前，我们对 $\theta$ 的主观信念"；观测到数据后，用贝叶斯公式把先验更新为**后验分布** $\pi(\theta\mid x)$，之后一切推断（点估计、区间估计、假设检验、预测）都直接建立在这个后验分布之上。

    本文分两部分：第一部分（引言）说明贝叶斯学派的基本立场，并通过几个例子指出频率学派推断中一些反直觉、值得警惕的现象，作为引入贝叶斯框架的动机；第二部分（贝叶斯推断）系统展开先验的构造方法、后验的计算、以及基于后验的点估计、区间估计、假设检验与预测。

!!! note "与此前各 Topic 的关系"
    本文大量使用此前 Topic 中建立的工具和结论作对照，建议已经熟悉以下内容后再读本文：
    - [Topic2-数理统计基础](Topic2-数理统计基础.md)：指数族的形式在本文"指数族的共轭先验"一节中会直接用到。
    - [Topic3-点估计](Topic3-点估计.md)：本文多次将贝叶斯估计量（尤其是均匀先验下的 MAP 估计）与该文中的极大似然估计（MLE）作对比。
    - [Topic4-置信区间与置信域](Topic4-置信区间与置信域.md)：本文的"可信区间"（credible interval）在形式上与该文的置信区间相似，但解释完全不同，本文会专门辨析这一点。
    - [Topic5-参数假设检验](Topic5-参数假设检验.md)：本文第一部分对频率学派假设检验（$P$ 值、似然原则）提出的批评，直接针对该文建立的框架；本文第二部分也会给出贝叶斯版本的假设检验作对照。

    反过来，本文是自成一体的：不熟悉上述内容也可以读懂本文的贝叶斯推断逻辑本身，只是会少一些"贝叶斯 vs. 频率"对比的直观感受。

# 第一部分：引言

## 1.1 频率学派统计学回顾

本文之前的六个 Topic，讨论的都是**经典（频率）统计学**（Classical / Frequentist Statistics）。这一理论的基本假设是：我们可以从同一个总体中反复、独立地抽取样本，而**参数是一个固定的量**（不是随机变量，没有自己的分布）。它借助概率的"频率诠释"（frequency interpretation）来定义一切——某事件的概率，就是在无穷多次重复试验中该事件发生的比例。

在这一框架下，本文之前六个 Topic 建立了三类推断工具：

- **点估计**（Topic 3）：包括估计量的评价标准（无偏性、相合性、有效性），以及矩估计法、极大似然估计（MLE）、UMVUE 等具体方法（源材料的概览部分还提到了岭回归、Lasso、核密度估计等本课程未展开的方法，此处仅作背景提及，不代表本文会介绍它们）。
- **区间估计**（Topic 4）：包括基于枢轴量的精确置信区间，以及基于中心极限定理、自助法（bootstrap）的近似置信区间——这仍然是频率诠释：所谓"$1-\alpha$ 置信区间"，指的是在反复抽样中，区间覆盖真参数的**频率**趋于 $1-\alpha$。
- **假设检验**（Topic 5、Topic 6）：包括直观的检验方法、似然比检验、Neyman-Pearson 引理、一致最优势检验（UMP），以及非参数检验方法。

本文要引入的贝叶斯统计学派，在哲学起点上就与上述框架不同：它不把参数看作"固定但未知的常数"，而是看作一个随机变量。

## 1.2 贝叶斯统计的基本思想

贝叶斯统计（Bayesian Statistics）的核心主张是：**参数被当作随机变量**。推断从"依据先验信念，为参数 $\theta$ 指定一个先验分布 $\pi(\theta)$"开始；收集到数据之后，我们用**贝叶斯定理**把先验信念更新为**后验分布**。

!!! example "例1（源材料 Quick Example，page 4）：一枚偏心硬币"
    设有一枚硬币，已知它"有点偏"，但不知道正面朝上的概率 $\theta$ 具体是多少。用 $\mathrm{Beta}(4,4)$ 分布表示我们对 $\theta$ 的先验信念——这是一个以 $\theta=0.5$ 为中心、左右对称、但允许一定偏离的钟形分布（体现"知道它偏，但不知道偏向哪边、偏多少"的先验知识）。

    现在抛掷这枚硬币若干次，观测到 30 次正面、10 次反面。用概率论（也就是本文第二部分要系统展开的贝叶斯公式）可以推出，$\theta$ 的后验分布是 $\mathrm{Beta}(34,14)$。

    **验证**（Beta-Binomial 共轭关系，具体推导见本文 2.4 节例5）：Beta 先验的参数为 $(a,b)=(4,4)$；观测到的数据是 $x=30$ 次成功（正面）、$n-x=10$ 次失败（反面），总试验数 $n=40$。共轭更新规则是"新参数 = 旧参数 + 相应计数"，即后验为 $\mathrm{Beta}(a+x,\ b+n-x) = \mathrm{Beta}(4+30,\ 4+10) = \mathrm{Beta}(34,14)$，与源材料给出的结果一致。

    直观上，后验 $\mathrm{Beta}(34,14)$ 比先验 $\mathrm{Beta}(4,4)$ 更集中（因为 $a+b$ 从 $8$ 增加到了 $48$），且中心从 $0.5$ 移向了观测到的正面比例 $30/40=0.75$ 附近——这正是"用数据更新信念"的直观体现。

贝叶斯统计给出的推断体系，与频率学派一一对应，但内涵不同：

- **先验**（priors）：包括共轭先验（conjugate priors）、广义先验（improper priors）、Jeffreys 先验等构造方法——本文 2.4 节至 2.11 节展开。
- **后验推断**（posterior inference）：核心公式是 $\text{后验} \propto \text{似然} \times \text{先验}$——本文 2.3 节起贯穿全文。
- **区间估计**：对应的是可信区间（credible intervals）、最高后验密度区间（HPD intervals）——本文 2.14 节展开。
- **假设检验**：对应的是边缘似然（marginal likelihoods）、贝叶斯因子（Bayes Factors）——本文 2.15 节会给出源材料实际展开的版本（基于后验概率直接比较），但需要提前说明：源材料在这里（page 5）预告的"贝叶斯因子"方法，在其后的正文中并未实际出现，本文将在收尾的 WARNING 中说明这一提纲与正文不一致之处。

## 1.3 贝叶斯推断的计算方法：概览

贝叶斯推断的后验分布，并非总能写出解析表达式。当后验没有解析解时，需要借助近似计算技术，主要包括：

- **马尔可夫链蒙特卡洛方法**（Markov Chain Monte Carlo，MCMC）：通过构造一条以后验分布为平稳分布的马尔可夫链，用其模拟轨迹来近似后验分布。
- **边缘似然的近似方法**：包括变分近似（Variational Approximation）、拉普拉斯近似（Laplace Approximation）、贝叶斯信息准则（Bayesian Information Criterion，BIC）。
- **EM 算法**（Expectation-Maximization）：在频率学派和贝叶斯学派中都有应用，常用于处理缺失数据问题。

!!! note
    源材料在这里（page 6）只是列出了这些方法的名称，作为"贝叶斯推断这个体系里还有哪些工具"的预告，并未展开任何一种方法的具体原理或推导。本文同样只在此处提及这些名词，不代表本文后续会对它们展开讲解——这一点已记入文末 WARNING。

## 1.4 决策理论初步

决策理论（Decision Theory）与贝叶斯思想紧密相关，可应用于点估计和假设检验。

!!! example "例2（源材料 Quick Example，page 7）：疫苗决策问题"
    假设你接触了一种致命病毒。接触该病毒的人中大约有 $1/3$ 会被感染，被感染且未接种疫苗则必死无疑；一旦症状出现，接种疫苗已经来不及。现在有一种疫苗可供选择，价格为 £500。你是否应该接种？

    直观上，最可能的情形是你并没有被感染（概率约 $2/3$），但只看"最可能的情形"会忽略不同决策所对应的**代价**（loss）——如果你没接种疫苗、又恰好被感染，这个代价（死亡）会非常高。

    决策理论把这个问题形式化：先列出可能采取的行动（接种 / 不接种），为每个行动在每种可能状态下指定一个损失（loss），再确定一套决策规则，使某个整体损失指标最优。

!!! warning "决策理论在本文中的覆盖范围"
    源材料的提纲（page 37、page 38）把"统计决策理论"（Statistical decision-making theory）列为与贝叶斯点估计、贝叶斯假设检验并列的第三个子主题，并特别说明"贝叶斯分析"（本文第二部分的主体内容）是**不考虑**损失函数的后验推断，而"决策理论"是**考虑**损失函数的推断。但源材料正文中，除了本节这个疫苗的引导性例子外，并未给出损失函数、风险函数、贝叶斯风险、минимax 准则等决策理论的具体定义或推导。本文如实按源材料的覆盖范围整理，不做无根据的补充；这一点已记入文末 WARNING，留待后续课程材料补充后再追加。

## 1.5 频率学派推断的问题（一）：不依赖于观测到的数据本身

贝叶斯学派对频率学派最核心的批评之一是：**频率学派的推断一般不以观测到的数据为条件**（does not condition on the observed data）。

具体来看置信区间的定义：一个置信区间是数据 $\boldsymbol{x}$ 的一个集合值函数 $C(\boldsymbol{x}) \subseteq \Theta$，满足在**反复抽样**中，有 $1-\alpha$ 的比例使得真参数 $\theta \in C(\boldsymbol{x})$。这与我们真正想问的问题——"给定我**这一次**观测到的数据 $\boldsymbol{x}$，区间 $C(\boldsymbol{x})$ 包含 $\theta$ 的概率是多少"——并不是一回事。频率学派的置信区间只能回答前者，不能回答后者。

下面这个例子（源材料 page 11）说明了这两种说法之间的鸿沟可以有多大。

!!! example "例3（源材料 Example 1，page 11）：均匀分布置信区间悖论"
    设 $X_1,X_2$ 独立同分布于 $U(\theta-0.5,\ \theta+0.5)$。记次序统计量为 $X_{(1)} \le X_{(2)}$，可以证明 $[X_{(1)},X_{(2)}]$ 是 $\theta$ 的一个置信水平 $1-\alpha=0.5$ 的置信区间。

    **为什么置信水平是 0.5**（补充内容，非源材料原文——源材料未给出这一步推导，直接给出了结论）：$\theta$ 落在区间 $[X_{(1)},X_{(2)}]$ 之外，当且仅当 $X_1,X_2$ 同时小于 $\theta$，或同时大于 $\theta$。由于每个 $X_i \sim U(\theta-0.5,\theta+0.5)$ 关于 $\theta$ 对称，$P(X_i<\theta)=P(X_i>\theta)=0.5$。由独立性，

    $$P(\theta \notin [X_{(1)},X_{(2)}]) = P(X_1<\theta,X_2<\theta) + P(X_1>\theta,X_2>\theta) = 0.5^2+0.5^2=0.5$$

    所以 $P(\theta\in[X_{(1)},X_{(2)}]) = 1-0.5=0.5$，即置信水平为 $0.5$。

    现在，假设在你**实际观测到**的这一组数据中，$X_{(2)}-X_{(1)}>0.5$（即两个观测值之间的距离超过 $0.5$）。可以证明：只要这一事件发生，就**必然**有 $\theta \in [X_{(1)},X_{(2)}]$——不再是"以 0.5 的概率"，而是**确定**成立。

    **证明**（补充内容，非源材料原文——源材料只给出结论"it must hold that"，未给出证明）：反证法。假设 $\theta \notin [X_{(1)},X_{(2)}]$，不妨设 $\theta < X_{(1)}$（$\theta>X_{(2)}$ 的情形对称同理）。由于 $X_1,X_2$ 都落在区间 $(\theta-0.5,\theta+0.5)$ 内，故 $X_{(2)} < \theta+0.5$。结合假设 $\theta < X_{(1)}$，得到

    $$X_{(2)}-X_{(1)} < (\theta+0.5) - \theta = 0.5$$

    这与前提 $X_{(2)}-X_{(1)}>0.5$ 矛盾。故必有 $\theta \in [X_{(1)},X_{(2)}]$。$\blacksquare$

    这就是频率学派置信区间的怪异之处：同一个"$50\%$ 置信区间"，一旦观测到 $X_{(2)}-X_{(1)}>0.5$，它实际上**以概率 1** 覆盖了 $\theta$，远高于表面上的 $50\%$。但频率学派的置信区间程序本身不会告诉你这一点——它只报告"长期来看覆盖率是 $50\%$"，而不区分你手上这一组具体数据到底是"必然覆盖"还是"只有一半把握"。这正是"不以观测数据为条件"这一批评的具体体现。

!!! warning "源材料数值错误：$P(X_{(2)}-X_{(1)}>0.5)$ 应为 $1/4$，不是源材料所称的 $1/8$"
    源材料原文称"$X_{(2)}-X_{(1)}>0.5$ 这一事件发生在八分之一的数据集中"（this happens in an eighth of data sets）。经独立验证，这一数值有误，正确值是 **$1/4$**。

    **推导**（补充内容，非源材料原文）：记 $R=X_{(2)}-X_{(1)}$（样本极差）。由于 $U(\theta-0.5,\theta+0.5)$ 只是 $U(0,1)$ 的平移，极差 $R$ 的分布与 $\theta$ 无关，等价于两个独立 $U(0,1)$ 变量的极差分布。对 $n=2$ 个独立 $U(0,1)$ 样本，极差的密度函数是标准结论

    $$f_R(r) = n(n-1)r^{n-2}(1-r) = 2(1-r), \quad 0<r<1$$

    于是

    $$P(R>0.5) = \int_{0.5}^{1} 2(1-r)\,dr = \Big[2r-r^2\Big]_{0.5}^{1} = (2-1)-(1-0.25) = 1-0.75 = 0.25 = \frac{1}{4}$$

    用 200 万次蒙特卡洛模拟独立复核，得到的比例约为 $0.2508$，与解析结果 $1/4$ 吻合，与源材料所称的 $1/8=0.125$ 不符。本文采用验证后的正确值 $1/4$。这处数值错误不影响例3的定性结论（"极差超过 0.5 时置信区间必然覆盖真值"这一现象本身是成立的），只是"这种情形有多常见"的具体比例需要更正。

## 1.6 频率学派推断的问题（二）：依赖于未观测到的数据 与 似然原则

频率学派推断的第二个问题是：它的计算**依赖于那些从未被观测到的数据**（depends on data that were never observed）。这一点最鲜明的体现，是频率学派方法通常违反所谓的**似然原则**。

!!! note "似然原则（Likelihood Principle）"
    设有两个与参数 $\theta$ 相关的实验 $E_1,E_2$，分别得到数据 $x_1,x_2$。如果对**所有** $\theta$，两者的似然函数成比例，即

    $$f(x_1;\theta,E_1) = c \cdot f(x_2;\theta,E_2)$$

    （其中 $c$ 不依赖于 $\theta$），那么这两个实验应当对 $\theta$ 得出**相同的结论**。

    **关键点**：MLE 满足似然原则——因为似然函数只相差一个不依赖 $\theta$ 的常数倍，最大化的位置不变，两个实验给出的 MLE 必然相同。但是**显著性检验（P 值方法）不满足似然原则**。

为什么 $P$ 值会违反似然原则？回顾 Topic 5 建立的框架：对一个仅指定原假设 $H_0:\theta=\theta_0$ 的显著性检验，需要选定一个检验统计量 $T(\boldsymbol{x})$，并把观测到 $T(\boldsymbol{x})=t$ 时的 $P$ 值定义为

$$P\text{-value} = P\big(T(\boldsymbol{X}) \text{ 至少与 } t \text{ 一样极端} \mid H_0\big)$$

这个定义带来两个问题：

- **注1**：$T(\boldsymbol{x})$ 的选取，本身就隐含了对"备择方向"的判断，这需要参考备择假设/模型；而 $P$ 值的计算涉及对**未观测到**的数据（比 $t$ 更极端的那些取值）求和或积分，这个求和范围依赖于实验本身是怎么设计的，而不仅仅依赖于观测到的这一个 $t$。
- **注2**：$P$ 值**不是** $P(H_0 \mid T(\boldsymbol{X})=t)$——它是"在 $H_0$ 成立的前提下，数据至少这么极端的概率"，而不是"在观测到这个数据的前提下，$H_0$ 成立的概率"，两者含义完全不同，不能混淆。

下面这个经典例子具体展示了"实验设计方式不同，$P$ 值就会不同"，即便两次实验观测到的似然函数完全成比例（从而 MLE 完全相同）。

!!! example "例4（源材料 page 14–15）：二项分布 vs. 负二项分布"
    设一个 Bernoulli 试验以概率 $\theta$ 成功。考虑两种不同的实验设计：
    - **实验 $E_1$**：固定做 12 次 Bernoulli 试验，记录成功次数。
    - **实验 $E_2$**：一直做 Bernoulli 试验，直到累计成功次数达到某个固定值为止，记录总共做了多少次试验。

    假设两种实验设计都恰好得到"12 次试验中有 3 次成功，且第 12 次试验恰好是第 3 次成功"这一结果。两者的似然函数分别是：

    $$f(x;\theta,E_1) = \binom{12}{3}\theta^3(1-\theta)^9 \qquad \text{（二项分布）}$$

    $$f(x;\theta,E_2) = \binom{11}{2}\theta^3(1-\theta)^9 \qquad \text{（负二项分布）}$$

    两者作为 $\theta$ 的函数，仅相差一个不依赖 $\theta$ 的常数倍 $\binom{12}{3}\big/\binom{11}{2}$，因此 $E_1,E_2$ 下的 MLE $\hat\theta=3/12=0.25$ 完全相同。

    但是，检验 $H_0:\theta=0.5 \leftrightarrow H_1:\theta<0.5$ 时，两种实验设计给出的 $P$ 值并不相同：

    - 基于 $E_1$（$n=12$ 次试验固定，$Y=3$ 为成功次数，$Y\sim\mathrm{Bin}(12,\theta)$）：

    $$P(Y\le 3\mid\theta=0.5) = \sum_{k=0}^{3}\binom{12}{k}0.5^{12} \approx 0.073$$

    - 基于 $E_2$（第 3 次成功恰好发生在第 12 次试验，即"达到 3 次成功所需的试验总数 $N\ge 12$"，$N-3$ 为失败次数、服从负二项分布）：

    $$P(N\ge 12\mid\theta=0.5) \approx 0.033$$

    两处数值均已用 `scipy.stats` 独立核实：$P(Y\le3\mid n=12,\theta=0.5)=0.072998\ldots \approx 0.073$，$P(N\ge12\mid y=3,\theta=0.5)=0.032715\ldots\approx0.033$，与源材料一致。

    在显著性水平 $\alpha=0.05$ 下，基于 $E_1$ 的 $P$ 值 $0.073>0.05$，不能拒绝 $H_0$；基于 $E_2$ 的 $P$ 值 $0.033<0.05$，可以拒绝 $H_0$——**同一份数据、成比例的似然函数，却因为实验设计的不同（即对"哪些未观测到的数据更极端"的判断不同）而得出相反的结论**。这正是"$P$ 值的计算依赖于两个不同实验的样本空间中被求和的部分"（源材料 Note）——也就是依赖于**从未观测到**的那部分数据。这一现象正是本文接下来要引入贝叶斯推断的核心动机之一：贝叶斯推断（下一节将证明）自动满足似然原则，不会出现这种矛盾。

# 第二部分：贝叶斯推断

## 2.1 概率的两种诠释

本文之前六个 Topic 所依据的，是概率的**频率诠释**（frequency interpretation）：某事件的概率，是无穷多次可重复试验中该事件发生的比例。

与此相对，**主观贝叶斯推断**（Subjective Bayesian Inference）中，概率是**信念强度的度量**（a measure of the strength of belief）。在这一诠释下，参数被当作随机变量：在收集数据之前，我们对参数的取值本身就存在不确定性，这种不确定性可以用一个概率密度函数来形式化地表达（即先验分布）。随后我们通过实验收集数据，数据能提供关于参数的信息；再借助贝叶斯定理，把先验信念与数据结合，推导出关于参数的、经过更新的不确定性描述（即后验分布）。

## 2.2 贝叶斯统计简史

贝叶斯方法起源于 Bayes 和 Laplace（18 世纪晚期到 19 世纪中期）。20 世纪 20 年代早期，Fisher 提出了相反的观点，主张统计推断必须完全建立在具有直接实验诠释的概率之上，即"重复抽样原则"——这正是频率学派的立场。1939 年，Jeffreys 的著作《The Theory of Probability》引发了人们对贝叶斯推断重新产生兴趣，这一趋势在 1950–60 年代持续，尤其是因为频率学派方法本身开始暴露出一些问题（例如本文第一部分列举的那些悖论）。而近 20–30 年里，基于模拟的推断方法的发展（即本文 1.3 节提到的 MCMC 等计算技术），彻底改变了贝叶斯统计的面貌，使其在现代统计学中占据了重要地位。

## 2.3 先验、后验与贝叶斯公式

!!! example "定义1（先验分布）"
    参数 $\theta$ 的**先验分布** $\pi(\theta)$，是定义在参数空间 $\Theta$ 上的任意一个分布，用来表示看到数据**之前**，我们对 $\theta$ 的主观信念的强度。

    **例**：设一个 Bernoulli 试验以概率 $\theta$ 成功。如果我们对 $\theta$ 一无所知，一个合理的先验分布可以取 $\pi(\theta)=U(0,1)$（在本文 2.12 节会看到，这个"一无所知"的均匀先验会让贝叶斯的 MAP 估计恰好退化为经典的 MLE）。

    如何确定一个先验，是一个需要专门讨论的问题——本文 2.6 至 2.11 节会系统展开几种常见的构造思路。

!!! example "定义2（后验分布）"
    观测到数据 $\boldsymbol{x}$ 之后，我们利用贝叶斯定理，把先验更新为**后验分布**：

    $$\pi(\theta\mid \boldsymbol{x}) = \frac{f(\boldsymbol{x}\mid\theta)\pi(\theta)}{\int f(\boldsymbol{x}\mid\theta)\pi(\theta)\,d\theta} \quad\Longrightarrow\quad \pi(\theta\mid\boldsymbol{x}) \propto f(\boldsymbol{x}\mid\theta)\pi(\theta)$$

    即

    $$\text{后验} \ \propto\ \text{似然} \times \text{先验}$$

    这个比例式的分母 $\int f(\boldsymbol{x}\mid\theta)\pi(\theta)\,d\theta$ 只是一个**不依赖于 $\theta$** 的归一化常数（它的作用仅仅是让后验作为 $\theta$ 的函数、积分等于 1），所以后验分布的**形状**完全由分子 $f(\boldsymbol{x}\mid\theta)\pi(\theta)$ 决定。这个式子对 $\theta$ 是连续型还是离散型都成立——如果 $\theta$ 是离散的，只需把分母的积分换成求和。

这个不依赖于 $\theta$ 的归一化常数本身也有一个名字：

$$m(\boldsymbol{x}) = \int f(\boldsymbol{x}\mid\theta)\pi(\theta)\,d\theta$$

称为**边缘似然**（marginal likelihood，也叫 evidence）——它是数据 $\boldsymbol{x}$ 关于 $\theta$ 积分后的边缘密度（可以从联合密度 $f_{\boldsymbol{X},\theta}(\boldsymbol{x},\theta)=f(\boldsymbol{x}\mid\theta)\pi(\theta)$ 出发，对 $\theta$ 积分得到）。**贝叶斯推断**（Bayesian inference）的核心原则是：把一切推断都建立在后验分布 $\pi(\theta\mid\boldsymbol{x})$ 之上。

**贝叶斯推断满足似然原则**：这是贝叶斯方法相对频率学派的一个重要优势。若两个实验 $E_1,E_2$ 得到的数据 $x_1,x_2$ 具有成比例的似然函数，即对所有 $\theta$ 有 $f(x_1;\theta,E_1)=c\cdot f(x_2;\theta,E_2)$（$c$ 不依赖 $\theta$），那么两次实验给出的后验分布**完全相同**。

**证明**（补充内容，非源材料原文——源材料只用一句话点出"任何常数在贝叶斯公式的分子分母中都会抵消"，未给出完整证明）：由后验正比于似然乘先验，

$$\pi(\theta\mid x_1) \propto f(x_1;\theta,E_1)\,\pi(\theta) = c\cdot f(x_2;\theta,E_2)\,\pi(\theta) \propto f(x_2;\theta,E_2)\,\pi(\theta) \propto \pi(\theta\mid x_2)$$

第二步用到了 $c$ 不依赖 $\theta$，可以并入比例常数中；第三步只是把 $\propto$ 的写法还原成"正比于似然乘先验"这个基本关系。这样，$\pi(\theta\mid x_1)$ 和 $\pi(\theta\mid x_2)$ 是**同一个** $\theta$ 的函数（都正比于 $f(x_2;\theta,E_2)\pi(\theta)$）经过归一化得到的密度，而对同一个函数、用同一种方式（积分为 1）归一化，结果必然完全相同，即 $\pi(\theta\mid x_1)=\pi(\theta\mid x_2)$。$\blacksquare$

**回顾本文例4**：二项分布实验 $E_1$ 和负二项分布实验 $E_2$ 的似然函数成比例（只差一个不依赖 $\theta$ 的组合数因子），按照上面的证明，贝叶斯推断在两种实验设计下会给出**完全相同**的后验分布，从而得出完全相同的结论——不会像频率学派的 $P$ 值方法那样，因为实验设计不同而产生矛盾的结论。这正是贝叶斯推断相对频率学派 $P$ 值方法的一个结构性优势。

## 2.4 例5：二项分布的 Beta 共轭先验

!!! example "例5（源材料 Example 1，page 18–22）"
    设 $X\sim \mathrm{Bin}(n,\vartheta)$，$n$ 已知，$\vartheta$ 未知。假设我们对 $\vartheta$ 的先验知识可以用 $(0,1)$ 上的 Beta 分布表示（记 $\theta$ 为 $\vartheta$ 的试验值）：

    $$\pi(\theta) = \frac{\theta^{a-1}(1-\theta)^{b-1}}{B(a,b)}, \quad 0<\theta<1$$

    这个先验族非常灵活：取 $a=b=1$ 时是均匀分布 $U(0,1)$（完全不偏向任何取值）；$a=b$ 较大（比如 $a=b=20$）时是集中在 $0.5$ 附近的钟形分布；$a<b$（比如 $a=1,b=3$）时向 $0$ 倾斜；$a>b$（比如 $a=8,b=2$）时向 $1$ 倾斜。通过调节 $(a,b)$，几乎可以表达任何"对 $\theta$ 大致落在哪个区间"的先验信念。

    **似然函数**：

    $$f(x\mid\theta) = \binom{n}{x}\theta^x(1-\theta)^{n-x}, \quad x=0,1,\ldots,n$$

    **后验分布的推导**：

    $$\pi(\theta\mid x) \ \propto\ \text{似然}\times\text{先验} \ \propto\ \theta^{a-1}(1-\theta)^{b-1}\cdot\theta^x(1-\theta)^{n-x} = \theta^{a+x-1}(1-\theta)^{n-x+b-1}$$

    这个式子作为 $\theta$ 的函数，形式上与先验 $\theta^{a-1}(1-\theta)^{b-1}$ **完全一样**，只是参数从 $(a,b)$ 变成了 $(a+x,\,b+n-x)$。这种"先验与后验属于同一个分布族"的现象称为**共轭**（conjugacy），此时先验称为**共轭先验**（conjugate prior）。补上归一化常数即得

    $$\pi(\theta\mid x) = \frac{\theta^{a+x-1}(1-\theta)^{n-x+b-1}}{B(a+x,\,b+n-x)}$$

    即后验分布为 $\mathrm{Beta}(a+x,\,b+n-x)$。

**后验的均值与方差**：Beta 分布 $\mathrm{Beta}(a,b)$ 的均值和方差是标准结论 $\mu=\dfrac{a}{a+b}$，$\sigma^2=\dfrac{ab}{(a+b)^2(a+b+1)}$。把后验参数 $(a+X,\,b+n-X)$ 代入，得到后验的均值和方差：

$$\frac{a+X}{a+b+n}, \qquad \frac{(a+X)(b+n-X)}{(a+b+n)^2(a+b+n+1)}$$

**特殊情形**：设 $X=n$（即 $n$ 次试验全部成功），先验取 $a=b=1$（均匀先验），则后验均值是

$$\frac{n+1}{n+2}$$

也就是说：即使我们观测到的全是同一种结果（全部成功），贝叶斯点估计给出的也**不是** $1$，而是一个略小于 $1$ 的数——这在小样本下尤其合理：只观测了 $n$ 次全部成功，并不足以让我们**完全确信** $\theta=1$（万一第 $n+1$ 次就失败了呢），贝叶斯估计的"收缩"效应恰好体现了这种谨慎。

**大样本近似**（page21）：当 $n$ 较大时，后验均值和方差近似为

$$\frac{X}{n}, \qquad \frac{X(n-X)}{n^3}$$

这恰好与经典统计中的 MLE $\hat\theta=X/n$ 及其方差估计 $\dfrac{\hat\theta(1-\hat\theta)}{n}=\dfrac{X(n-X)}{n^3}$ **形式上完全一致**。这是一个重要现象：当样本量足够大时，先验的具体选择变得不再重要——似然函数（数据）"压倒"了先验，贝叶斯估计与经典 MLE 趋于一致。

> [!EXAMPLE]（page22，数值示意）
> 设真实的 $\vartheta=0.3$，但先验均值取为 $0.7$、标准差 $0.1$（即认为 $\theta$ "大概率"接近 $0.7$，与真值有相当的偏差——模拟"先验信念不准确"这一现实情形）。用矩匹配可以反解出这个先验对应的具体参数：
>
> **补充内容，非源材料原文**（源材料只以图形给出先验，未写出具体的 $(a,b)$）：设先验为 $\mathrm{Beta}(a,b)$，由均值 $\dfrac{a}{a+b}=0.7$、方差 $\dfrac{ab}{(a+b)^2(a+b+1)}=0.1^2=0.01$ 解得 $a=14,\ b=6$（已用 SymPy 求解验证）。
>
> 依次观测 $n=10$（$X=3$ 次成功）和 $n=100$（$X=30$ 次成功，即成功比例始终维持在真值 $0.3$ 附近）：
> - $n=10,X=3$：后验为 $\mathrm{Beta}(17,13)$，后验均值 $\approx 0.567$；
> - $n=100,X=30$：后验为 $\mathrm{Beta}(44,76)$，后验均值 $\approx 0.367$。
>
> 可以看到，先验均值 $0.7$ 到 $n=10$ 时的后验均值 $0.567$，再到 $n=100$ 时的后验均值 $0.367$，逐步向真值 $0.3$ 靠拢——这正是源材料图中"随着 $n$ 增大，似然压倒先验信息"（As $n$ increases, the likelihood overwhelms information in prior）这句结论的具体数字体现，也印证了上一段"大样本下先验的具体选择不再重要"的论断。

## 2.5 例6：正态分布（均值、精度均未知）的共轭先验

对于均值和方差都未知的正态总体，共轭先验需要同时描述两个参数的联合分布，形式上比 2.4 节的单参数情形复杂一些。

!!! example "例6（源材料 Example 2: Conjugate Priors，page 23–25）"
    设 $X_1,\ldots,X_n$ 独立同分布于 $N(\mu,\sigma^2)$，其中 $\mu,\sigma^2$ 均未知。记 $\tau=1/\sigma^2$（称为**精度**，precision），参数记为 $\theta=(\tau,\mu)$。

    **先验设定**：$\tau$ 服从参数为 $\alpha,\beta>0$ 的 Gamma 分布；给定 $\tau$，$\mu$ 服从 $N\!\left(\nu,\dfrac{1}{k\tau}\right)$（其中 $k>0,\nu\in\mathbb{R}$ 是先验的超参数）——注意 $\mu$ 的先验方差 $1/(k\tau)$ 依赖于 $\tau$，这个"层层嵌套"的结构正是使得后面的推导能够配出与先验相同形式的关键设计。先验的联合密度是

    $$\pi(\tau,\mu) = \frac{\beta^\alpha}{\Gamma(\alpha)}\tau^{\alpha-1}e^{-\beta\tau}\cdot(2\pi)^{-1/2}(k\tau)^{1/2}\exp\!\left\{-\frac{k\tau}{2}(\mu-\nu)^2\right\}$$

    把所有不依赖 $(\tau,\mu)$ 的常数（$\beta^\alpha/\Gamma(\alpha)$、$(2\pi)^{-1/2}$、$k^{1/2}$）都归入比例常数，可以简化为

    $$\pi(\tau,\mu) \ \propto\ \tau^{\alpha-1/2}\exp\left[-\tau\left\{\beta+\frac{k}{2}(\mu-\nu)^2\right\}\right]$$

    （这一步只是把 $\tau^{\alpha-1}$ 和 $\tau^{1/2}$ 合并成 $\tau^{\alpha-1/2}$，并把 $e^{-\beta\tau}$ 与 $\exp\{-\frac{k\tau}{2}(\mu-\nu)^2\}$ 合并进同一个指数、提出公共因子 $-\tau$。）

    **似然函数**：

    $$f(\boldsymbol{x}\mid\mu,\tau) = (2\pi)^{-n/2}\tau^{n/2}\exp\left\{-\frac{\tau}{2}\sum_{i=1}^n(x_i-\mu)^2\right\}$$

    **后验的推导**：后验正比于似然乘先验，把不依赖 $(\tau,\mu)$ 的常数 $(2\pi)^{-n/2}$ 也归入比例常数，得到

    $$\pi(\tau,\mu\mid\boldsymbol{x}) \ \propto\ \tau^{\alpha+(n/2)-1/2}\exp\left[-\tau\left\{\beta+\frac{k}{2}(\mu-\nu)^2+\frac{1}{2}\sum_{i=1}^n(x_i-\mu)^2\right\}\right]$$

    **关键的配方步骤**：指数中出现的 $k(\mu-\nu)^2+\sum_i(x_i-\mu)^2$，可以通过配方整理成一个关于 $\mu$ 的完全平方项，加上不含 $\mu$ 的剩余部分：

    $$k(\mu-\nu)^2+\sum_{i=1}^n(x_i-\mu)^2 = (k+n)\left(\mu-\frac{k\nu+n\bar{x}}{k+n}\right)^2 + \frac{nk}{n+k}(\bar{x}-\nu)^2+\sum_{i=1}^n(x_i-\bar{x})^2$$

    （此恒等式已用 SymPy 展开两边并作差验证，差为 $0$，与源材料一致。推导思路：$\sum_i(x_i-\mu)^2 = \sum_i(x_i-\bar x)^2 + n(\mu-\bar x)^2$ 是标准的"样本内平方和 + 样本均值到 $\mu$ 的距离"分解；再把 $k(\mu-\nu)^2+n(\mu-\bar x)^2$ 看作关于 $\mu$ 的二次函数，用配方法把 $\mu$ 的一次项和二次项合并成 $(k+n)(\mu-\cdot)^2$ 的形式，配方后多出的常数项就是 $\frac{nk}{n+k}(\bar x-\nu)^2$。）

    代入后，后验密度变为

    $$\pi(\tau,\mu\mid\boldsymbol{x}) \ \propto\ \tau^{\alpha'-1/2}\exp\left[-\tau\left\{\beta'+\frac{k'}{2}(\nu'-\mu)^2\right\}\right]$$

    其中

    $$\alpha' = \alpha+\frac{n}{2}, \qquad \beta' = \beta+\frac{1}{2}\cdot\frac{nk}{n+k}(\bar{x}-\nu)^2+\frac{1}{2}\sum_{i=1}^n(x_i-\bar{x})^2, \qquad k'=k+n, \qquad \nu'=\frac{k\nu+n\bar{x}}{k+n}$$

    这个后验的形式与先验**完全一样**（都是"$\tau^{(\cdot)-1/2}\exp[-\tau\{(\cdot)+\frac{(\cdot)}{2}(\mu-(\cdot))^2\}]$"这个模板），只是超参数从 $(\alpha,\beta,k,\nu)$ 更新为 $(\alpha',\beta',k',\nu')$——这说明该先验族（Gamma 先验套 条件正态先验，即"正态-Gamma"分布族）是共轭先验。

## 2.6 先验的构造

先验分布的选取，是贝叶斯推断中最具争议、也最需要方法论支撑的一环。构造思路大致分两类：

- **主观先验**（Subjective Priors）：把看到数据之前的先验知识写成一个分布，如果可能的话，为参数建立一个模型。如果不同的研究者对先验有不同的看法，或者不清楚该如何把先验知识表示成一个分布，那么可以考虑几种不同的先验，重复分析，并检验结论是否对代表"不同观点"的先验选择不敏感（即敏感性分析）。
- **非主观先验**（Non-Subjective Priors）：一些方法试图给出一个"自动"甚至"客观"的先验（也称**无信息先验**，non-informative prior；本文接下来会依次介绍均匀先验、Jeffreys 先验、最大熵先验）。但需要注意：如果这类"自动"给出的先验与已有的先验知识相冲突，实践中就不会采用它。这类方法更适合用来在已经考虑了主观因素之后，补全先验设定中仍然模糊的部分。

## 2.7 无信息先验（广义先验）

最简单的一种"自动"先验是**均匀先验**：$\pi(\theta)\propto \text{常数}$。当参数空间 $\Theta$ 不是有界集合时（比如 $\Theta=\mathbb{R}$ 或 $\Theta=(0,\infty)$），"均匀"就无法归一化为一个真正的概率分布（因为常数函数在无界区域上积分是无穷大），这样的"先验"称为**广义先验**（improper prior，也叫非正常先验）。

此时后验分布形式上仍然是

$$\pi(\theta\mid x) = L(\theta;x)\Big/\int_\Theta L(\theta;x)\,d\theta$$

但如果分母 $\int_\Theta L(\theta;x)\,d\theta = \infty$，那么这个后验**同样是广义的**（improper），此时一切基于它的推断都是没有意义的——所以每次使用广义先验，都必须验证由它导出的后验积分是有限的。

!!! example "例7（源材料 page 27）"
    设 $X\sim \mathrm{Exp}(1/\mu)$（即均值为 $\mu$ 的负指数分布，密度 $f(x)=\frac{1}{\mu}e^{-x/\mu}$，$x>0$），令 $N=I_{X<1}$，则 $N\in\{0,1\}$。假设我们观测到 $N=0$（即 $X\ge1$）。

    **似然函数的推导**（补充内容，非源材料原文——源材料直接给出结论，未写出这一步）：观测到 $N=0$ 意味着 $X\ge 1$，作为 $\mu$ 的函数，似然是

    $$L(\mu;n=0) = P(X\ge1\mid\mu) = \int_1^\infty \frac{1}{\mu}e^{-x/\mu}\,dx = \Big[-e^{-x/\mu}\Big]_1^\infty = e^{-1/\mu}$$

    与源材料给出的 $L(\mu;n)=\exp(-1/\mu)$ 一致。

    取均匀先验 $\pi(\mu)\propto 1$（$\mu>0$），则后验

    $$\pi(\mu\mid n) \ \propto\ \exp(-1/\mu)$$

    这是一个**广义**后验：当 $\mu\to\infty$ 时，$\exp(-1/\mu)\to \exp(0)=1$（不趋于 $0$），所以 $\int_0^\infty \exp(-1/\mu)\,d\mu$ 的被积函数在 $\mu\to\infty$ 处不衰减，积分必然发散，无法归一化。这说明"看似无害"的均匀先验，配上某些似然函数，也可能导致后验本身就是病态的、无法使用的。

## 2.8 Jeffreys 先验

Jeffreys 先验的构造出发点是一个关于**重参数化不变性**的要求：如果我们有一套构造先验的规则，那么无论把这套规则应用在参数 $\theta$ 上，还是应用在参数的某个（一一对应的）重新参数化 $\psi$ 上（$\theta=g(\psi)$），得到的先验**应当彼此对应、保持一致**。

Jeffreys 取

$$\pi(\theta) \propto \sqrt{I_\theta}, \qquad I_\theta = E\!\left[\left(\frac{\partial l}{\partial\theta}\right)^2\right]$$

其中 $I_\theta$ 就是 Topic 3 中出现过的 Fisher 信息量，$l$ 是对数似然函数。

**为什么这个构造具有重参数化不变性**：设 $\theta=g(\psi)$，按照密度变量替换公式，$\psi$ 的诱导先验应为

$$\pi_\Psi(\psi) \propto \pi(g(\psi))\,|g'(\psi)| = \sqrt{I_{g(\psi)}}\,|g'(\psi)|$$

另一方面，由链式法则，对数似然关于 $\psi$ 求导为 $\dfrac{\partial l}{\partial\psi}=\dfrac{\partial l}{\partial\theta}\cdot g'(\psi)$，两边平方取期望，得到 Fisher 信息量在重参数化下的变换公式

$$I_\psi = g'(\psi)^2\, I_{g(\psi)}$$

把它代入上式：

$$\pi_\Psi(\psi) \propto \sqrt{I_{g(\psi)}}\,|g'(\psi)| = \sqrt{I_{g(\psi)}\,g'(\psi)^2} = \sqrt{I_\psi}$$

也就是说，"先对 $\theta$ 按 Jeffreys 规则取先验、再变量替换到 $\psi$"，与"直接对 $\psi$ 按 Jeffreys 规则取先验"，得到的是**同一个**先验 $\pi_\Psi(\psi)\propto\sqrt{I_\psi}$——这正是"重参数化不变性"。有时候（出于主观考虑）我们确实希望先验具有这种在参数变换下保持不变的性质，Jeffreys 先验就是为满足这一要求而设计的（$\theta$ 可以是多维参数，此处的推导对多维情形同样成立，只是 $I_\theta$ 要换成 Fisher 信息矩阵）。

## 2.9 最大熵先验

另一种构造"客观"先验的思路，是在满足给定约束（例如已知的矩信息）的所有分布中，选择**熵最大**的那一个——直觉上，熵越大，分布越"平铺"、越不添加约束之外的额外假设，这与"先验应当尽量不偏不倚地反映已知信息、不臆测更多"的精神相符。

具体地，选择密度 $\pi(\theta)$，最大化熵

$$\phi[\pi] = -\int_\Theta \pi(\theta)\log\pi(\theta)\,d\theta$$

在满足对 $\pi$ 的若干约束条件下。这是一个**变分法**（calculus of variations）问题——即在一族函数（而不是一族数）中求最优。

!!! example "例8（源材料 page 29）"
    求在 $\Theta=\mathbb{R}$ 上，满足

    $$\int_{-\infty}^\infty \pi(\theta)\,d\theta=1,\quad \int_{-\infty}^\infty \theta\,\pi(\theta)\,d\theta=\mu,\quad \int_{-\infty}^\infty(\theta-\mu)^2\pi(\theta)\,d\theta=\sigma^2$$

    （即固定均值为 $\mu$、方差为 $\sigma^2$）的所有密度 $\pi$ 中，使熵 $\phi[\pi]$ 最大的密度。结论是正态密度

    $$\pi(\theta) = \frac{1}{\sqrt{2\pi\sigma^2}}e^{-(\theta-\mu)^2/(2\sigma^2)}$$

    **推导要点**（补充内容，非源材料原文——源材料只给出结论，未展开推导）：这是一个带约束的变分法问题，可以用拉格朗日乘子法处理。构造拉格朗日泛函

    $$\mathcal{L}[\pi] = -\int\pi(\theta)\log\pi(\theta)\,d\theta - \lambda_0\left(\int\pi(\theta)\,d\theta-1\right) - \lambda_1\left(\int\theta\pi(\theta)\,d\theta-\mu\right) - \lambda_2\left(\int(\theta-\mu)^2\pi(\theta)\,d\theta-\sigma^2\right)$$

    对 $\pi(\theta)$ 在每一点 $\theta$ 求"逐点"驻点条件（这是变分法的核心技巧：把函数 $\pi(\cdot)$ 的每个取值 $\pi(\theta)$ 都当成一个独立的自由变量，对其求偏导并令为零），得到

    $$-\log\pi(\theta)-1-\lambda_0-\lambda_1\theta-\lambda_2(\theta-\mu)^2 = 0$$

    解出

    $$\pi(\theta) = \exp\{-1-\lambda_0-\lambda_1\theta-\lambda_2(\theta-\mu)^2\}$$

    这是一个关于 $\theta$ 的二次函数的指数，形式上必然是某个正态密度（未归一化）。要让均值约束成立，指数中 $\theta$ 的一次项系数经配方后必须使密度关于 $\mu$ 对称，这迫使 $\lambda_1=0$；要让方差约束成立，则 $\lambda_2$ 必须取 $1/(2\sigma^2)$。代入并归一化，恰好得到 $N(\mu,\sigma^2)$ 的密度。（这里对"逐点求导"这一步的完全严格论证需要用到泛函分析中的变分法理论，超出本文范围，此处只展示其操作层面的计算过程。）

上面这个例子是下面这个更一般定理的特例：

!!! example "定理1（源材料 page 30，未给出证明）"
    在约束 $E[t_j(\theta)]=t_j,\ j=1,\ldots,p$ 下，使熵 $\phi[\pi]$ 最大的密度 $\pi$，对所有 $\theta\in\Theta$ 取如下 $p$ 参数指数族的形式：

    $$\pi(\theta) \ \propto\ \exp\left\{\sum_{j=1}^p \lambda_j t_j(\theta)\right\}$$

    其中 $\lambda_1,\ldots,\lambda_p$ 由约束条件确定。

    源材料未给出这一定理的证明，仅注明"证明见 Leonard, T., Hsu, J. S. (2005) *Bayesian Methods*, Cambridge University Press"。本文遵照源材料的处理方式，不为此定理编造证明，只指出：例8 中的正态分布正是这一定理在 $p=2$、$t_1(\theta)=\theta$、$t_2(\theta)=(\theta-\mu)^2$ 时的特例。

!!! example "例9（源材料 page 31）"
    假设先验概率被指定为

    $$P(a_{j-1}<\vartheta\le a_j) = \phi_j,\quad j=1,\ldots,p,\qquad \sum_j\phi_j=1,\qquad \vartheta\in(a_0,a_p),\ a_0\le a_1\le\cdots\le a_p$$

    求满足这些条件的最大熵分布。这些条件等价于 $E[t_j(\vartheta)]=\phi_j,\ j=1,\ldots,p$，其中 $t_j(\vartheta)=I[a_{j-1}<\vartheta\le a_j]$。由定理1，最大熵密度是

    $$\pi(\theta) \ \propto\ \exp\left\{\sum_{j=1}^p \lambda_j I[a_{j-1}<\theta\le a_j]\right\}, \quad a_0\le\theta\le a_p$$

    其中 $\lambda_1,\ldots,\lambda_p$ 由约束条件确定。

    **这是什么形状**（补充内容，非源材料原文）：由于 $I[a_{j-1}<\theta\le a_j]$ 在区间 $(a_{j-1},a_j]$ 上取值 $1$、在其余区间取值 $0$，指数里在每个区间上只有一项生效，所以 $\pi(\theta)$ 在每个区间 $(a_{j-1},a_j]$ 上是**常数**（等于 $\exp(\lambda_j)$ 乘以归一化常数）。也就是说，$\pi(\theta)$ 是一个**直方图**（histogram）形状的密度，区间为 $(a_0,a_1],(a_1,a_2],\ldots,(a_{p-1},a_p]$，且为了满足约束 $P(a_{j-1}<\theta\le a_j)=\phi_j$，第 $j$ 段上的常数高度必须等于 $\phi_j/(a_j-a_{j-1})$（概率除以区间宽度）。

## 2.10 层次模型

有些情形下，先验本身也带有参数，而这些参数又服从某个分布——这样层层嵌套的模型称为**层次模型**（Hierarchical Models）：

- 数据 $x$ 有密度 $f(x\mid\theta)$；
- $\theta$ 的先验分布是 $\pi(\theta\mid\psi)$（注意这个先验本身依赖于超参数 $\psi$）；
- $\psi$ 本身又有一个先验分布 $g(\psi)$，$\psi\in\Psi$。

层次模型相当于间接地为 $\theta$ 指定了先验：

$$\pi(\theta) = \int \pi(\theta\mid\psi)\,g(\psi)\,d\psi$$

在计算时，我们既可以用联合后验 $\pi(\theta,\psi\mid x)\propto f(x\mid\theta)\pi(\theta\mid\psi)g(\psi)$，也可以先把 $\psi$ 积分掉，直接用边缘后验 $\pi(\theta\mid x)\propto f(x\mid\theta)\pi(\theta)$。

!!! example "例10（源材料 page 33–35）：$k$ 个总体均值的层次正态模型"
    对 $i=1,\ldots,k$，我们在第 $i$ 个总体上做 $n_i$ 次观测 $X_{i,1},\ldots,X_{i,n_i}$，$X_{ij}\sim N(\theta_i,\sigma^2)$（$\theta_i$ 是第 $i$ 个总体未知的均值，$\sigma^2$ 已知）。假设 $\theta_i$ 的先验模型是独立同分布的 $\theta_i\sim N(\phi,\tau^2)$，记 $\psi=(\phi,\tau^2)$，则

    $$\pi(\theta_1,\ldots,\theta_k\mid\psi) = \prod_{i=1}^k (2\pi\tau^2)^{-1/2}\exp\left\{-\frac{1}{2\tau^2}(\theta_i-\phi)^2\right\}$$

    现在还需要为 $\phi,\tau^2$ 指定先验。源材料取 $g(\phi,\tau^2)=\text{常数}$——即对 $(\phi,\tau^2)$ 取扁平（广义）先验，也就是认为一切 $(\phi,\tau^2)$ 的组合先验上都"同等可能"。源材料特别提醒："要小心"（careful!）——这正提示我们，扁平先验看似"无害"，但施加在哪个参数化（$\tau^2$ 本身？还是 $\tau$？还是 $\log\tau$？）上，会直接影响最终结果，下面的推导会具体展现这一点。

    **联合后验**：

    $$\pi(\theta,\psi\mid x) \ \propto\ f(x\mid\theta)\,\pi(\theta\mid\psi)\,g(\psi) \ \propto\ \left[\prod_{i=1}^k \exp\left\{-\frac{1}{2\sigma^2}\sum_{j=1}^{n_i}(x_{ij}-\theta_i)^2\right\}\right]\left[\prod_{i=1}^k \tau^{-1}\exp\left\{-\frac{1}{2\tau^2}(\theta_i-\phi)^2\right\}\right]$$

    要得到 $\theta=(\theta_1,\ldots,\theta_k)$ 的**边缘后验**（把 $\phi,\tau^2$ 积分掉），源材料把这一步标注为"练习"（Exercise），未给出具体计算，只给出最终结果：

    $$\pi(\theta\mid x) \ \propto\ \left[\prod_{i=1}^k\exp\left\{-\frac{1}{2\sigma^2}n_i(\theta_i-\bar x_i)^2\right\}\right]\left[\sum_i(\theta_i-\bar\theta)^2\right]^{1-k/2}$$

    **补全这一"练习"，并指出源材料的一处内部矛盾**（补充内容，非源材料原文）：

    第一个方括号中的部分，只是把似然里 $\sum_j(x_{ij}-\theta_i)^2$ 用标准恒等式 $\sum_j(x_{ij}-\theta_i)^2=\sum_j(x_{ij}-\bar x_i)^2+n_i(\theta_i-\bar x_i)^2$ 分解后，提出不含 $\theta_i$ 的部分 $\sum_j(x_{ij}-\bar x_i)^2$ 并入比例常数，剩下的 $n_i(\theta_i-\bar x_i)^2$ 项——这一步和 $\phi,\tau^2$ 的积分无关，不难验证，此处从略。

    关键在于第二个方括号 $\left[\sum_i(\theta_i-\bar\theta)^2\right]^{1-k/2}$（记 $S=\sum_i(\theta_i-\bar\theta)^2$），它应当来自对

    $$\int_{-\infty}^\infty\!\!\int_0^\infty \tau^{-k}\exp\left\{-\frac{1}{2\tau^2}\sum_i(\theta_i-\phi)^2\right\} g(\phi,\tau^2)\,d\phi\,d(\tau^2)$$

    的积分。但按源材料**明文写的**先验 $g(\phi,\tau^2)=$ 常数（即对 $\tau^2$ 本身取扁平测度 $d\phi\,d(\tau^2)$），独立推导、并用数值积分核实的结果是：这一积分正比于 $S^{(3-k)/2}$，而**不是**源材料最终给出的 $S^{1-k/2}$。

    推导过程：先对 $\phi$ 积分（这是一个关于 $\phi$ 的高斯积分，配方 $\sum_i(\theta_i-\phi)^2=S+k(\phi-\bar\theta)^2$ 后可得 $\int e^{-k(\phi-\bar\theta)^2/(2\tau^2)}d\phi=\sqrt{2\pi\tau^2/k}$）；再对 $u=\tau^2$ 积分，得到形如 $\int_0^\infty u^{(1-k)/2}e^{-S/(2u)}du$ 的积分，通过代换 $v=1/u$ 化为标准 Gamma 积分 $\int_0^\infty v^{p-1}e^{-\lambda v}dv=\Gamma(p)/\lambda^p$，最终得到该积分 $\propto S^{(3-k)/2}$（需要 $k>3$ 才收敛）。

    若改为对 $(\phi,\tau)$（而不是 $(\phi,\tau^2)$）取扁平先验，即先验测度是 $d\phi\,d\tau$，重复同样的积分步骤（先对 $\phi$ 积分，再对 $\tau$ 本身、而不是 $\tau^2$ 积分），得到的结果恰好是 $S^{1-k/2}$，与源材料给出的最终公式一致。

    也就是说：源材料**文字描述**的先验设定（"$g(\phi,\tau^2)=$ 常数"，对 $\tau^2$ 扁平）与其**最终给出的公式**（指数 $1-k/2$，对应对 $\tau$ 扁平）实际上并不一致——这是源材料内部的一处矛盾。两种指数分别用两种独立的方法核实过（解析推导 + 数值积分，对 $k=5$ 取若干 $S$ 值拟合幂律指数，结果分别精确匹配 $(3-k)/2=-1$ 和 $1-k/2=-1.5$，与理论值吻合）。本文按数学推导的严谨性，把两种情形都呈现出来，不擅自断定源材料"应该"是哪一种；但由于源材料最终采用的公式对应"对 $\tau$ 扁平"，后续如果本文其他地方需要引用这个例子的结果，会以 $S^{1-k/2}$（即源材料最终版本）为准。

> [!EXAMPLE]（page35，续 2.7 节）
> 如果先验（可能其本身也是广义的）取均匀分布，但由此导出的后验是正常的（proper），且可以证明"参数的一切取值先验上等可能"确实合理地代表了先验知识，那么这样的均匀先验是可用的。上面这个层次模型的例子中，$(\phi,\tau^2)$ 上的先验是广义的，但正如源材料所指出的，最终对 $\theta$ 的边缘后验是正常的（可以归一化）——这正是"广义先验也可以给出正常后验"的一个具体例子，呼应本文 2.7 节强调的"每次使用广义先验都必须验证后验是否正常"这一原则。

## 2.11 指数族的共轭先验

前面已经看到二项分布（2.4 节）和正态分布（2.5 节）各自有自己的共轭先验族。事实上，**指数族**分布（见 [Topic2-数理统计基础](Topic2-数理统计基础.md) 中指数族的一般形式）都存在一个统一构造的共轭先验，这不是巧合，而是指数族形式本身决定的。

> [!EXAMPLE]（源材料 page 36）
> 设指数族分布的密度为
> $$f(\boldsymbol{x}\mid\theta) = C(\theta)^n\exp\left\{\sum_{j=1}^k Q_j(\theta)\sum_{i=1}^n T_j(x_i)\right\}\prod_{i=1}^n h(x_i)$$
> 基于充分统计量构造先验：
> $$\pi(\theta) \ \propto\ C(\theta)^{\tau_0}\exp\left\{\sum_{j=1}^k Q_j(\theta)\tau_j\right\}$$
> （其中 $\tau_0,\ldots,\tau_k$ 是先验的常数超参数）是**共轭**的。
>
> **为什么是共轭的**（补充内容，非源材料原文，但推导是直接的代数运算，源材料给出了结果本身）：把似然与先验相乘，
> $$f(\boldsymbol{x}\mid\theta)\pi(\theta\mid\tau_0,\ldots,\tau_k) \ \propto\ C(\theta)^n\exp\left\{\sum_j Q_j(\theta)\sum_i T_j(x_i)\right\}\cdot C(\theta)^{\tau_0}\exp\left\{\sum_j Q_j(\theta)\tau_j\right\}$$
> 由于 $C(\theta)^n\cdot C(\theta)^{\tau_0}=C(\theta)^{n+\tau_0}$，且两个指数可以直接合并（都是 $Q_j(\theta)$ 乘以某个不依赖 $\theta$ 的量，同类项相加），得到
> $$f(\boldsymbol{x}\mid\theta)\,\pi(\theta\mid\tau_0,\ldots,\tau_k) \ \propto\ C(\theta)^{n+\tau_0}\exp\left\{\sum_{j=1}^k Q_j(\theta)\left[\sum_{i=1}^n T_j(x_i)+\tau_j\right]\right\}$$
> 这正是先验 $\pi(\theta\mid\tau_0,\ldots,\tau_k)$ 的**同一个模板**，只是超参数从 $(\tau_0,\tau_1,\ldots,\tau_k)$ 更新成了
> $$n' = n+\tau_0, \qquad T_j'(\boldsymbol{x}) = \sum_{i=1}^n T_j(x_i)+\tau_j,\quad j=1,\ldots,k$$
> 即后验仍在同一个先验族中，只是把"先验超参数 $\tau_j$"和"数据贡献的充分统计量 $\sum_i T_j(x_i)$"直接相加——这与 2.4、2.5 节看到的具体例子（Beta-二项、正态-Gamma）在结构上完全一致，只是这里是指数族的一般形式。

## 2.12 贝叶斯点估计

有了后验分布 $\pi(\theta\mid x)$，最自然的问题是：用后验分布的哪个"代表值"作为 $\theta$ 的点估计？源材料给出三种常见方式：

!!! example "定义3（贝叶斯点估计的三种方式，page 39）"
    - **最大后验估计**（maximum a posterior，MAP；也叫后验众数估计、广义极大似然估计）：

    $$\hat\theta_{\mathrm{MAP}} = \arg\max_{\theta\in\Theta}\pi(\theta\mid x)$$

    - **后验中位数估计**（median a posterior）：$\hat\theta_{\mathrm{median}} = \pi(\theta\mid x)$ 的中位数
    - **后验均值估计**（expectation a posterior）：

    $$\hat\theta_{\mathrm{mean}} = E_{\pi(\theta\mid x)}\theta = \int\theta\,\pi(\theta\mid x)\,d\theta$$

    **注记**：当后验分布 $\pi(\theta\mid x)$ 关于某个中心对称时，上述三种估计**可能重合**（例如后验是正态分布时，众数、中位数、均值本来就是同一点）。

下面通过三个例子，分别展示这三种估计在共轭、以及非共轭情形下的具体计算。

!!! example "例11（源材料 page 40–41）：正态总体（方差已知）的贝叶斯估计"
    设 $\boldsymbol{X}=(X_1,\ldots,X_n)$ 是来自 $N(\theta,\sigma^2)$（$\sigma^2$ 已知）的样本，取共轭先验 $\theta\sim N(\mu,\tau^2)$（$\mu,\tau^2$ 已知），求 $\theta$ 的贝叶斯估计量。

    **推导**：似然 $f(\boldsymbol{x}\mid\theta)=(2\pi\sigma^2)^{-n/2}\exp\left\{-\dfrac{1}{2\sigma^2}\sum_i(x_i-\theta)^2\right\}$，先验 $\pi(\theta)=(2\pi\tau^2)^{-1/2}\exp\left\{-\dfrac{1}{2\tau^2}(\theta-\mu)^2\right\}$，后验

    $$\pi(\theta\mid x) \ \propto\ \exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^n(x_i-\theta)^2 - \frac{1}{2\tau^2}(\theta-\mu)^2\right\}$$

    **配方**（补充内容，非源材料原文——源材料把这一步的中间式子省略了，直接给出最终结果；此处补全）：利用恒等式 $\sum_i(x_i-\theta)^2=\sum_i(x_i-\bar x)^2+n(\theta-\bar x)^2$，指数中不含 $\theta$ 的 $\sum_i(x_i-\bar x)^2$ 项可并入比例常数，剩下

    $$\frac{n}{\sigma^2}(\theta-\bar x)^2 + \frac{1}{\tau^2}(\theta-\mu)^2$$

    这是关于 $\theta$ 的二次函数，配方（已用 SymPy 展开验证，两个二次项和一次项的系数在配方前后完全抵消，只留下不含 $\theta$ 的常数差）后可以整理成

    $$\frac{(\theta-\mu_n(\boldsymbol{x}))^2}{\eta_n^2} + (\text{不含}\ \theta\ \text{的常数})$$

    其中

    $$\mu_n(\boldsymbol{x}) = \frac{\sigma^2/n}{\sigma^2/n+\tau^2}\mu+\frac{\tau^2}{\sigma^2/n+\tau^2}\bar x, \qquad \eta_n^2 = \frac{\sigma^2\tau^2}{n\tau^2+\sigma^2}$$

    于是后验分布是正态分布 $N(\mu_n(\boldsymbol{x}),\eta_n^2)$。由于正态分布的众数、中位数、均值三者重合，$\theta$ 的贝叶斯估计量（不论按 MAP、中位数还是均值定义）都是

    $$\hat\theta = \frac{\sigma^2/n}{\sigma^2/n+\tau^2}\mu + \frac{\tau^2}{\sigma^2/n+\tau^2}\bar x$$

    这个估计量是先验均值 $\mu$ 与样本均值 $\bar x$ 的一个**加权平均**——权重由 $\sigma^2/n$（数据的"不确定性"）和 $\tau^2$（先验的"不确定性"）决定：数据越多（$n$ 越大）或先验越不确定（$\tau^2$ 越大），样本均值 $\bar x$ 的权重就越大；反之先验均值 $\mu$ 的权重越大。这正体现了"用数据修正先验信念，数据越多，越以数据为准"的直觉。

!!! example "例12（源材料 page 42–43）：二项分布的 MAP 估计与均值估计"
    设 $\boldsymbol{X}=(X_1,\ldots,X_n)$ 是来自 $B(1,\theta)$ 的样本，$\theta$ 未知，取先验 $\mathrm{Beta}(a,b)$（$a,b$ 已知）。求 $\theta$ 的 MAP 估计和后验均值估计。

    由本文 2.4 节，记 $x=\sum_{i=1}^n x_i$，后验为

    $$\pi(\theta\mid x) = \frac{\theta^{a+x-1}(1-\theta)^{n-x+b-1}}{B(a+x,b+n-x)}$$

    **MAP 估计的推导**：对 $\log\pi(\theta\mid x)$ 关于 $\theta$ 求导并令其为零（已用 SymPy 求解验证）：

    $$\frac{d}{d\theta}\Big[(a+x-1)\log\theta+(n-x+b-1)\log(1-\theta)\Big] = \frac{a+x-1}{\theta}-\frac{n-x+b-1}{1-\theta}=0$$

    解得

    $$\hat\theta_{\mathrm{MAP}} = \arg\max_{\theta\in\Theta}\pi(\theta\mid x) = \frac{x+a-1}{n+a+b-2}$$

    **后验均值**（由 Beta 分布均值公式直接代入，已用 SymPy 验证）：

    $$\hat\theta_{\mathrm{mean}} = \frac{x+a}{n+a+b}$$

    **特殊情形**：取 $a=b=1$，即先验为均匀分布 $U(0,1)$（也就是 $\mathrm{Beta}(1,1)$），此时

    $$\hat\theta_{\mathrm{MAP}} = \frac{x}{n}, \qquad \hat\theta_{\mathrm{mean}} = \frac{x+1}{n+2}$$

    **注记**（page43 Remark）：
    - $\theta$ 的 MAP 估计恰好等于 $\theta$ 的 MLE，也就是说，**MLE 正是均匀先验 $U(0,1)$ 下的贝叶斯估计量（MAP）**。
    - 经典统计中很多估计量，实际上都是某个特定先验分布下的 MAP 估计。
    - 后验均值估计通常比 MAP 估计更合适。

    源材料用一个"次品率"的小样例说明后验均值估计相对 MAP（即 $x/n$）的优势，四组 $(n,x)$ 数值已逐一验证与源材料一致：

    | 试验编号 | 样本量 $n$ | 次品数 $x$ | $\hat\theta_{\mathrm{MAP}}=x/n$ | $\hat\theta_{\mathrm{mean}}=(x+1)/(n+2)$ |
    |:---:|:---:|:---:|:---:|:---:|
    | 1 | 3 | 0 | 0 | 0.200 |
    | 1 | 10 | 0 | 0 | 0.083 |
    | 1 | 3 | 3 | 1 | 0.800 |
    | 1 | 10 | 10 | 1 | 0.917 |

    可以看到，当样本量很小、又恰好一个次品都没有（或全部都是次品）时，$\hat\theta_{\mathrm{MAP}}=x/n$ 会给出极端的 $0$ 或 $1$，这在直觉上不太合理（"抽查 3 件全部合格"不代表次品率真的是 $0$）；而 $\hat\theta_{\mathrm{mean}}$ 给出的估计更保守、更符合"小样本下不应过度自信"的直觉——这正呼应了本文 2.4 节"$n$ 次全部成功时后验均值不是恰好 $1$"这一观察。

!!! example "例13（源材料 page 44）：非共轭情形——Cauchy 先验下的 MAP 估计"
    设 $X\sim f(x\mid\theta) = e^{-(x-\theta)}I_{[\theta,\infty)}(x)$，$-\infty<\theta<\infty$。取先验为标准 Cauchy 分布 $\pi(\theta)=\dfrac{1}{\pi(1+\theta^2)}$（这个先验**不是**该分布族的共轭先验，后验不再是一个"熟悉"的分布，需要单独分析）。求 $\theta$ 的 MAP 估计。

    **后验分布**：

    $$\pi(\theta\mid x) = \frac{f(x\mid\theta)\pi(\theta)}{m(x)} = \frac{e^{-(x-\theta)}}{m(x)\,\pi(1+\theta^2)}\,I_{[\theta,\infty)}(x)$$

    注意指示函数 $I_{[\theta,\infty)}(x)$ 意味着后验只在 $\theta\le x$ 的范围内非零（因为原始密度 $f(x\mid\theta)$ 要求 $x\ge\theta$）。

    **求导判断单调性**：对 $\theta\le x$ 部分，把 $\pi(\theta\mid x)$ 中不依赖 $\theta$ 的因子 $\dfrac{e^{-x}}{\pi m(x)}$ 提出，关键在于分析 $\dfrac{e^\theta}{1+\theta^2}$ 关于 $\theta$ 的导数：

    $$\frac{d}{d\theta}\pi(\theta\mid x) = \frac{e^{-x}}{\pi m(x)}\left[\frac{e^\theta}{1+\theta^2}-\frac{2\theta e^\theta}{(1+\theta^2)^2}\right] = \frac{e^{-x}}{\pi m(x)}\cdot\frac{e^\theta(\theta-1)^2}{(1+\theta^2)^2}$$

    （已用 SymPy 展开化简验证，与源材料给出的结果一致。）由于 $e^\theta>0$、$(\theta-1)^2\ge0$、$(1+\theta^2)^2>0$，这个导数**恒大于等于零**——也就是说，后验密度 $\pi(\theta\mid x)$ 在整个允许范围 $\theta\le x$ 上是**单调不减**的。因此，后验密度在 $\theta\le x$ 这个范围内取到的最大值，一定在右端点 $\theta=x$ 处取得：

    $$\hat\theta_{\mathrm{MAP}} = x$$

    源材料指出：另外两种贝叶斯估计量（后验中位数、后验均值）在这个非共轭的例子中无法写出解析表达式，只能通过数值方法（numerical calculus）求得——本文不虚构具体数值，如实按源材料的说明处理。

## 2.13 贝叶斯点估计的精度：后验均方误差

不同的贝叶斯估计量之间，如何比较优劣？源材料引入**后验均方误差**（Posterior Mean Square Error，PMSE）作为衡量标准。

!!! example "定义4（后验均方误差，page 45）"
    设 $\delta(x)$ 是 $\theta$ 的一个贝叶斯估计量，它的精度可以用后验均方误差刻画：

    $$\mathrm{PMSE}(\delta(x)) = E^{\theta\mid x}\big[(\theta-\delta(x))^2\big]$$

!!! example "定理2（后验均值在 PMSE 意义下最优，page 45）"
    记后验均值 $E(\theta\mid x)=\mu^\pi(x)$，后验方差 $V^\pi(x)$，则对**任意**贝叶斯估计量 $\delta(x)$，有

    $$\mathrm{PMSE}(\delta(x)) \ge V^\pi(x)$$

    且等号成立当且仅当 $\delta(x)=\mu^\pi(x)$。也就是说，**后验均值是 PMSE 意义下最优的估计量**。

    **证明**（源材料给出的推导，此处补全每一步的理由）：
    $$\begin{aligned}
    \mathrm{PMSE}(\delta(x)) &= E^{\theta\mid x}\big[(\theta-\delta(x))^2\big] \\
    &= E^{\theta\mid x}\Big[\big((\theta-\mu^\pi(x))+(\mu^\pi(x)-\delta(x))\big)^2\Big] \\
    &= E^{\theta\mid x}\big[(\theta-\mu^\pi(x))^2\big] + 2(\mu^\pi(x)-\delta(x))\,E^{\theta\mid x}\big[\theta-\mu^\pi(x)\big] + (\mu^\pi(x)-\delta(x))^2
    \end{aligned}$$
    第一步是恒等变形（在 $\theta-\delta(x)$ 中加减 $\mu^\pi(x)$）；第二步是把平方展开。中间的交叉项里，$E^{\theta\mid x}[\theta-\mu^\pi(x)] = E^{\theta\mid x}[\theta]-\mu^\pi(x) = \mu^\pi(x)-\mu^\pi(x)=0$——这是因为 $\mu^\pi(x)$ 本身**就是** $\theta$ 关于后验分布的期望，所以"$\theta$ 减去它自己的期望"再求期望，必然是 $0$。于是交叉项整体消失，第一项按定义就是后验方差 $V^\pi(x)$，故

    $$\mathrm{PMSE}(\delta(x)) = V^\pi(x) + (\mu^\pi(x)-\delta(x))^2 \ \ge\ V^\pi(x)$$

    因为 $(\mu^\pi(x)-\delta(x))^2\ge0$，等号成立当且仅当 $\delta(x)=\mu^\pi(x)$。$\blacksquare$

    这个结果也顺带说明：后验均值本身的 PMSE，就等于后验方差 $V^\pi(x)$（把 $\delta(x)=\mu^\pi(x)$ 代入即得，此时交叉项和最后一项都是 $0$）。

!!! example "例14（源材料 page 46）：正态总体下贝叶斯估计与 MLE 的 PMSE 比较"
    沿用例11的设定：$X_1,\ldots,X_n\sim N(\theta,\sigma^2)$（$\sigma^2$ 已知），共轭先验 $\theta\sim N(\mu,\tau^2)$。贝叶斯估计量为 $\hat\theta=\dfrac{\sigma^2/n}{\sigma^2/n+\tau^2}\mu+\dfrac{\tau^2}{\sigma^2/n+\tau^2}\bar x$，经典 MLE 为 $\delta(x)=\bar x$。比较两者的 PMSE。

    由定理2，贝叶斯估计量的 PMSE 就是后验方差：

    $$\mathrm{PMSE}(\hat\theta) = V^\pi(x) = \eta_n^2 = \frac{\sigma^2\tau^2}{n\tau^2+\sigma^2}$$

    而 $\delta(x)=\bar x$ 的 PMSE，按定理2 证明中的分解公式：

    $$\mathrm{PMSE}(\delta(x)) = V^\pi(x) + (\mu^\pi(x)-\bar x)^2 = V^\pi(x) + \left(\frac{\sigma^2/n}{\sigma^2/n+\tau^2}\right)^2(\mu-\bar x)^2 \ \ge\ V^\pi(x)$$

    （这里 $\mu^\pi(x)-\bar x$ 的计算，是把 $\mu_n(x)=\frac{\sigma^2/n}{\sigma^2/n+\tau^2}\mu+\frac{\tau^2}{\sigma^2/n+\tau^2}\bar x$ 减去 $\bar x$，两个含 $\bar x$ 的项合并，只留下含 $(\mu-\bar x)$ 的一项。）
    这再次印证了定理2：在贝叶斯 PMSE 这个标准下（注意这个标准本身是相对于所设的先验而言的），贝叶斯估计量 $\hat\theta$ 的表现**不劣于** MLE $\bar x$，只有当 $\mu=\bar x$（先验均值恰好与样本均值重合）时两者才相等。

!!! example "例15（源材料 page 47）：均匀先验下的正态总体贝叶斯估计"
    沿用同样设定，但取均匀（广义）先验 $\pi(\theta)\propto 1$。后验

    $$\pi(\theta\mid\boldsymbol{x}) \ \propto\ f(\boldsymbol{x}\mid\theta)\pi(\theta) \ \propto\ (2\pi\sigma^2)^{-n/2}e^{-\frac{1}{2\sigma^2}\sum_i(x_i-\theta)^2} \ \propto\ e^{-\frac{n}{2\sigma^2/n}(\theta-\bar x)^2}$$

    （最后一步同样是恒等式 $\sum_i(x_i-\theta)^2=\sum_i(x_i-\bar x)^2+n(\theta-\bar x)^2$，把不含 $\theta$ 的部分并入比例常数。）这是正态分布 $N(\bar x,\sigma^2/n)$ 的核，所以后验均值估计

    $$\hat\theta = E(\theta\mid\boldsymbol{x}) = \bar x$$

    与 PMSE

    $$V^\pi(\boldsymbol{x}) = \frac{\sigma^2}{n}$$

    这与经典统计中 MLE $\bar x$ 的抽样方差 $\sigma^2/n$ **数值上完全一致**——这是均匀先验的一个特点：均匀先验相当于"完全不添加额外信息"，此时贝叶斯推断与频率学派推断（数值上）趋于一致。

!!! example "例16（源材料 page 48–49）：二项分布后验方差与 PMSE"
    设 $X\sim B(n,\theta)$，$\theta$ 未知，先验 $\mathrm{Beta}(a,b)$。求后验均值估计的后验方差；若先验取 $U(0,1)$，求后验均值估计的后验方差、以及 MAP 估计的 PMSE。

    后验为 $\mathrm{Beta}(a+x,b+n-x)$，后验均值 $\hat\theta_{\mathrm{mean}}=\dfrac{x+a}{n+a+b}$，其后验方差（Beta 分布方差公式代入，已用 SymPy 验证）：

    $$V^\pi(x) = \frac{(x+a)(n-x+b)}{(a+b+n)^2(a+b+n+1)}$$

    若先验取 $\pi(\theta)=U(0,1)$，即 $\mathrm{Beta}(1,1)$，则

    $$\hat\theta_{\mathrm{mean}} = \frac{x+1}{n+2}, \qquad \hat\theta_{\mathrm{MAP}}=\frac{x}{n}, \qquad V^\pi(x) = \frac{(x+1)(n-x+1)}{(n+2)^2(n+3)}$$

    由定理2 证明中的分解公式，MAP 估计的 PMSE 是

    $$\mathrm{PMSE}(\hat\theta_{\mathrm{MAP}}) = V^\pi(x) + (\mu^\pi(x)-\hat\theta_{\mathrm{MAP}})^2 = \frac{(x+1)(n-x+1)}{(n+2)^2(n+3)}+\left(\frac{x+1}{n+2}-\frac{x}{n}\right)^2 \ \ge\ V^\pi(x)$$

    再一次印证：在 PMSE 标准下，后验均值估计不劣于 MAP 估计。

## 2.14 贝叶斯区间估计：可信区间

有了后验分布，也可以类似置信区间地构造一个区间估计——但这个区间的**解释方式**与频率学派的置信区间完全不同。

!!! example "定义5（贝叶斯可信区间，page 50）"
    设 $\pi(\theta\mid\boldsymbol{x})$ 是给定 $\boldsymbol{x}$ 时 $\theta$ 的后验分布，给定 $0<\alpha<1$：
    - 若存在两个统计量 $\hat\theta_1=\hat\theta_1(\boldsymbol{x})$ 和 $\hat\theta_2=\hat\theta_2(\boldsymbol{x})$，使得

    $$P\big(\hat\theta_1\le\theta\le\hat\theta_2 \mid \boldsymbol{x}\big) \ge 1-\alpha$$

    则称 $[\hat\theta_1,\hat\theta_2]$ 是 $\theta$ 的一个可信水平为 $1-\alpha$ 的**贝叶斯可信区间**（Bayesian credible interval）。
    - 若 $P(\theta\ge\hat\theta_L\mid\boldsymbol{x})\ge1-\alpha$，则称 $\hat\theta_L=\hat\theta_L(\boldsymbol{x})$ 是可信水平 $1-\alpha$ 的**贝叶斯可信下限**（Bayesian lower credible limit）。
    - 若 $P(\theta\le\hat\theta_U\mid\boldsymbol{x})\ge1-\alpha$，则称 $\hat\theta_U=\hat\theta_U(\boldsymbol{x})$ 是可信水平 $1-\alpha$ 的**贝叶斯可信上限**（Bayesian upper credible limit）。

!!! note "可信区间 vs. 置信区间：解释方式的根本差异"
    基于后验分布 $\pi(\theta\mid\boldsymbol{x})$，给定观测到的数据 $\boldsymbol{x}$，可信水平 $1-\alpha=0.90$ 的可信区间（比如 $[1.2,2.0]$）意味着

    $$P(1.2\le\theta\le2.0\mid\boldsymbol{x}) = 0.90$$

    这是一句**关于 $\theta$ 本身、以观测到的数据为条件**的概率陈述——$\theta$ 有 $90\%$ 的（后验）概率落在这个具体的区间里。

    这正是本文 1.5 节里我们希望频率学派置信区间能够回答、但实际上回答不了的那种问题！回忆例3：频率学派的 $[X_{(1)},X_{(2)}]$ 是一个 $50\%$ 置信区间，但对于观测到的**这一组具体数据**，它覆盖 $\theta$ 的（条件）概率可能是 $0$，也可能是 $1$（取决于极差是否超过 $0.5$），而不是笼统的 $50\%$。贝叶斯可信区间从定义上就直接是"给定数据后，$\theta$ 落在区间内的概率"，不存在这种"表面覆盖率与条件覆盖率不一致"的问题。

    另外，有时候构造贝叶斯可信区间比构造频率学派置信区间容易得多——只需要知道后验分布的分位数即可，不需要像频率学派那样专门寻找一个枢轴量（pivotal quantity，参见 [Topic4-置信区间与置信域](Topic4-置信区间与置信域.md)）。

!!! example "例17（源材料 page 52–53）：正态总体的贝叶斯可信区间"
    沿用例11、例14的设定：$X_1,\ldots,X_n\sim N(\theta,\sigma^2)$（$\sigma^2$ 已知），共轭先验 $\theta\sim N(\mu,\tau^2)$。求 $\theta$ 的可信水平 $1-\alpha$ 的贝叶斯可信区间。

    已知后验 $\pi(\theta\mid\boldsymbol{x})=N(\mu_n(\boldsymbol{x}),\eta_n^2)$。由正态分布的对称性，标准化后 $\dfrac{\theta-\mu_n(\boldsymbol{x})}{\eta_n}\mid\boldsymbol{x} \sim N(0,1)$（条件于 $\boldsymbol{x}$，$\theta$ 本身服从后验正态分布，这一步的标准化与频率学派中对样本均值标准化的方式完全一致，只是这里"随机的"是 $\theta$，"给定的"是数据），于是

    $$P\big(\mu_n(\boldsymbol{x})-\eta_n z_{\alpha/2} \le \theta \le \mu_n(\boldsymbol{x})+\eta_n z_{\alpha/2} \mid \boldsymbol{x}\big) = 1-\alpha$$

    即可信水平 $1-\alpha$ 的贝叶斯可信区间是

    $$\big[\mu_n(\boldsymbol{x})-\eta_n z_{\alpha/2},\ \ \mu_n(\boldsymbol{x})+\eta_n z_{\alpha/2}\big]$$

    **数值算例（源材料 page 53）**：设儿童的 IQ 值 $X\sim N(\theta,100)$，$\theta$ 的先验分布为 $N(100,225)$。观测到 $x=115$，求 $\theta$ 的 $95\%$ 贝叶斯可信区间，并与经典 $95\%$ 置信区间比较。

    后验参数（代入例11 的公式，$\sigma^2=100,\tau^2=225,\mu=100,n=1,\bar x=x=115$，已用 Python 数值核实）：

    $$\mu(x) = \frac{\sigma^2}{\sigma^2+\tau^2}\mu+\frac{\tau^2}{\sigma^2+\tau^2}x = \frac{100}{325}\times100+\frac{225}{325}\times115 = 110.38$$

    $$\eta^2 = \frac{\sigma^2\tau^2}{\tau^2+\sigma^2} = \frac{100\times225}{325} = 69.23 = 8.32^2$$

    所以后验分布是 $N(110.38,\ 8.32^2)$，$95\%$ 贝叶斯可信区间是

    $$[\mu(x)-1.96\eta,\ \mu(x)+1.96\eta] = [94.07,\ 126.69]$$

    作为对比，经典统计给出的 $95\%$ 置信区间是

    $$[x-1.96\sigma,\ x+1.96\sigma] = [115-1.96\times10,\ 115+1.96\times10] = [95.4,\ 134.6]$$

    两个区间的中心不同（贝叶斯区间的中心 $110.38$ 被先验均值 $100$ "拉"离了原始观测值 $115$，体现了先验信息的作用；经典区间直接以观测值 $115$ 为中心），宽度也不同（贝叶斯区间更窄，因为它融合了先验信息，"有效样本量"更大）。这个数值差异正是"贝叶斯推断会把先验信息和数据信息结合起来"这一原则的直接体现——若先验信息越"强"（$\tau^2$ 越小），贝叶斯区间会越向先验均值靠拢；若先验信息越"弱"（$\tau^2\to\infty$），贝叶斯区间会趋近于经典置信区间（这一点也呼应本文 2.13 节例15：均匀/无信息先验下，贝叶斯推断与经典推断趋于一致）。

## 2.15 贝叶斯假设检验

!!! example "定义6（贝叶斯假设检验的判定规则，源材料 page 54，判定方向已订正——见下方 WARNING）"
    假设检验问题：

    $$H_0:\theta\in\Theta_0 \ \longleftrightarrow\ H_1:\theta\in\Theta_1$$

    设 $\pi(\theta\mid x)$ 是后验分布，记

    $$\alpha_0 = P(\theta\in\Theta_0\mid x), \qquad \alpha_1 = P(\theta\in\Theta_1\mid x)$$

    判定规则：**接受** $H_0$，若 $\alpha_0>\alpha_1$；否则**拒绝** $H_0$（即接受 $H_1$）。

    直观上，这个规则就是"看后验概率哪个更大，就接受哪个假设"——这与本文 2.12 节 MAP 估计"取后验密度最大处"的思路是同一套逻辑，只是这里比较的是两个（或多个，见下一节）子集各自的后验概率，而不是逐点比较密度。

!!! warning "源材料判定方向表述有误"
    源材料原文（page 54）写的是："Reject $H_0$ is $\alpha_0>\alpha_1$ and accept $H_0$ otherwise"——即"若 $\alpha_0>\alpha_1$ 则**拒绝** $H_0$，否则接受"。但把这一规则应用到源材料自己随后给出的两个例子（本文例18、例19）上会发现：源材料实际执行的判定方向**恰好相反**——是"$\alpha_0>\alpha_1$ 时接受 $H_0$，否则拒绝"。

    例如例18 中 $x=2$：$\alpha_0=0.656>\alpha_1=0.344$，源材料结论是"接受 $H_0$"；例19 中 $\alpha_0=0.106<\alpha_1=0.894$，源材料结论是"拒绝 $H_0$"。这两处都与"$\alpha_0>\alpha_1$ 时接受 $H_0$"一致，而与 page 54 字面写的"$\alpha_0>\alpha_1$ 时拒绝 $H_0$"相反。此外，这个"取后验概率更大者"的方向，也与下一节（2.16 节，源材料 page 57）"多重假设检验取 $\alpha_j$ 最大者"的一般规则相符（$k=2$ 时，"$\alpha_0$ 最大"就是"$\alpha_0>\alpha_1$"，对应接受 $H_0$）。综合以上两点，本文判定源材料 page 54 的文字表述存在方向性错误（很可能是 accept/reject 笔误），采用与例子和一般规则一致的方向——即定义6 中"$\alpha_0>\alpha_1$ 时接受 $H_0$"。

!!! example "例18（源材料 page 55）"
    设 $X\sim B(n,\theta)$，$\theta$ 未知，取均匀先验 $\pi(\theta)=U(0,1)$。检验

    $$H_0:\theta\le1/2 \ \longleftrightarrow\ H_1:\theta>1/2$$

    由本文 2.4 节，后验为 $\mathrm{Beta}(x+1,n-x+1)$（因为均匀先验即 $a=b=1$）：

    $$\pi(\theta\mid x) = \frac{\theta^x(1-\theta)^{n-x}}{B(x+1,n-x+1)}$$

    $$\alpha_0 = P(\theta\in\Theta_0\mid x) = \frac{1}{B(x+1,n-x+1)}\int_0^{1/2}\theta^x(1-\theta)^{n-x}\,d\theta$$

    取 $n=5$ 为例，逐一计算（已用 `scipy.stats.beta.cdf` 独立核实，与源材料给出的分数完全一致）：

    | $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
    |:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | $\alpha_0$ | $63/64$ | $57/64$ | $42/64$ | $22/64$ | $7/64$ | $1/64$ |
    | $\alpha_1$ | $1/64$ | $7/64$ | $22/64$ | $42/64$ | $57/64$ | $63/64$ |
    | $\alpha_0/\alpha_1$ | $63.0$ | $8.14$ | $1.91$ | $0.52$ | $0.12$ | $0.016$ |

    按定义6（订正后的方向）：当 $x=0,1,2$ 时 $\alpha_0>\alpha_1$，接受 $H_0$；当 $x=3,4,5$ 时 $\alpha_0<\alpha_1$，拒绝 $H_0$。

!!! example "例19（源材料 page 56）"
    沿用例17 的 IQ 例子：$X\sim N(\theta,100)$，先验 $N(100,225)$，观测 $x=115$，后验 $N(110.38,\ 8.32^2)$。检验

    $$H_0:\theta\le100 \ \longleftrightarrow\ H_1:\theta>100$$

    $$\alpha_0 = P(\theta\le100\mid x) = 0.106, \qquad \alpha_1 = P(\theta>100\mid x) = 0.894$$

    （已用正态分布 CDF 核实，与源材料一致。）由于 $\alpha_0<\alpha_1$，按定义6，**拒绝** $H_0$——这与例17 中我们看到后验分布的中心 $110.38$ 明显偏向 $100$ 以上是吻合的。

## 2.16 多重假设检验

上面的判定规则可以直接推广到**两个以上**的假设：

> [!EXAMPLE]（多重假设检验的判定规则，源材料 page 57）
> 假设检验问题：
> $$H_i:\theta\in\Theta_i,\ i=1,\ldots,k,\qquad \Theta_1\cup\Theta_2\cup\cdots\cup\Theta_k=\Theta$$
> 记 $\alpha_i=P(\theta\in\Theta_i\mid x),\ i=1,\ldots,k$。判定规则：接受 $H_j$，其中 $j$ 使得
> $$\alpha_j = \max_{i=1,\ldots,k}\alpha_i$$
> 即接受后验概率最大的那个假设——这正是本文 2.15 节两假设情形（$k=2$）的直接推广，也印证了 2.15 节 WARNING 中对判定方向的订正。

!!! example "例20（源材料 page 58）"
    沿用同一个 IQ 例子（后验 $N(110.38,\ 8.32^2)$），检验三个假设：

    $$H_1:\theta\le90,\qquad H_2:90<\theta<110,\qquad H_3:\theta\ge110$$

    $$\alpha_1=P(\theta\le90\mid x)=0.007,\quad \alpha_2=P(90<\theta<110\mid x)=0.473,\quad \alpha_3=P(\theta\ge110\mid x)=0.520$$

    （已用正态分布 CDF 核实，三者之和为 $1.000$，内部一致。）由于 $\alpha_3=0.520$ 最大，接受 $H_3$——即认为这个孩子的真实 IQ 水平 $\theta$ 大概率不低于 $110$。

## 2.17 贝叶斯预测

贝叶斯框架不仅可以估计参数 $\theta$ 本身，还可以直接预测一个**尚未观测到的新变量**。

!!! example "定义7（后验预测密度，page 59）"
    设 $X\sim f(x\mid\theta)$，$\boldsymbol{X}=(X_1,\ldots,X_n)$ 是来自总体 $X$ 的样本。设随机变量 $Z$ 具有密度 $g(z\mid\theta)$，如何预测 $Z$？

    通常假设**给定 $\theta$ 时，$Z$ 与 $\boldsymbol{X}$ 相互独立**（即 $Z$ 和已经观测到的数据 $\boldsymbol{X}$ 之间的关联，完全通过共同依赖于 $\theta$ 来传递，一旦 $\theta$ 已知，两者就不再相关）。给定 $\boldsymbol{X}=\boldsymbol{x}$，$(Z,\theta\mid\boldsymbol{x})$ 的联合分布是 $g(z\mid\theta)\pi(\theta\mid\boldsymbol{x})$，对 $\theta$ 积分即可得到 $Z\mid\boldsymbol{x}$ 的边缘密度（或边缘分布），用以预测 $Z$。**后验预测密度**定义为

    $$p(z\mid\boldsymbol{x}) = \int_\Theta g(z\mid\theta)\,\pi(\theta\mid\boldsymbol{x})\,d\theta$$

!!! example "例21（源材料 page 60–61）：赌徒问题"
    一位赌徒在前 10 局赌博中赢了 3 局。预测接下来 5 局中赢的局数。

    **建模**：赌博中赢的局数适合用二项分布刻画。设 $X\sim B(n,\theta)$ 为 $n$ 局中赢的局数，$f(x\mid\theta)=\binom{n}{x}\theta^x(1-\theta)^{n-x}$。取共轭先验 $\pi(\theta)=\mathrm{Beta}(a,b)$，由本文 2.4 节，后验密度是

    $$\pi(\theta\mid x) = \frac{\Gamma(n+a+b)}{\Gamma(x+a)\Gamma(n-x+b)}\theta^{x+a-1}(1-\theta)^{n-x+b-1}$$

    设 $Z$ 为接下来 $k$ 局中赢的局数，$Z\sim B(k,\theta)$（给定 $\theta$ 时与已观测的 $X$ 独立），$g(z\mid\theta)=\binom{k}{z}\theta^z(1-\theta)^{k-z}$。

    **后验预测密度的推导**：
    $$\begin{aligned}
    p(z\mid x) &= \int_0^1 \binom{k}{z}\theta^z(1-\theta)^{k-z}\,\pi(\theta\mid x)\,d\theta \\
    &= \binom{k}{z}\frac{\Gamma(n+a+b)}{\Gamma(x+a)\Gamma(n-x+b)}\int_0^1 \theta^{z+x+a-1}(1-\theta)^{k-z+n-x+b-1}\,d\theta
    \end{aligned}$$
    括号里的积分正是 Beta 函数 $B(z+x+a,\ k-z+n-x+b)$（这是 Beta 函数的定义式），而 $B(p,q)=\dfrac{\Gamma(p)\Gamma(q)}{\Gamma(p+q)}$（标准恒等式），所以

    $$p(z\mid x) = c\cdot\frac{\Gamma(z+x+a)\Gamma(k-z+n-x+b)}{\Gamma(k+n+a+b)}, \qquad c=\binom{k}{z}\frac{\Gamma(n+a+b)}{\Gamma(x+a)\Gamma(n-x+b)}$$

    **代入数值**：$n=10,x=3,k=5$。取 $a=b=1$（即 $\pi(\theta)=U(0,1)$），

    $$p(z\mid x=3) = \binom{5}{z}\frac{\Gamma(12)\Gamma(4+z)\Gamma(13-z)}{\Gamma(4)\Gamma(8)\Gamma(17)}, \quad z=0,1,2,3,4,5$$

    逐项计算结果（已用 `scipy.stats.betabinom` 独立核实——这正是 Beta-Binomial 复合分布，理论上与上式恰好一致）：

    | $z$ | 0 | 1 | 2 | 3 | 4 | 5 |
    |:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | $p(z\mid x=3)$ | $0.1813$ | $0.3022$ | $0.2747$ | $0.1648$ | $0.0641$ | $0.0128$ |

    $$P_{Z\mid x}(0\le Z\le3) = 0.1813+0.3022+0.2747+0.1648 = 0.9230 \approx \frac{12}{13}$$

    与源材料给出的 $0.9231$ 一致。

!!! warning "源材料数值错误：$p(z=5\\mid x=3)$ 应为约 $0.0128$（精确值 $1/78$），不是源材料所称的 $0.02128$"
    源材料给出的六个概率值中，前五个（$z=0,1,2,3,4$）与本文用 `scipy.stats.betabinom` 独立核实的结果完全一致（$z=3$ 处源材料给出 $0.1649$，精确计算为 $0.164835\ldots$，四舍五入到四位小数应为 $0.1648$，两者差异极小，很可能只是源材料计算链中的舍入误差，不算实质性错误）。

    但 $z=5$ 处，源材料给出 $0.02128$，与精确计算的 $p(5\mid3)=\dfrac{\Gamma(12)\Gamma(9)}{\Gamma(4)\Gamma(17)}=\dfrac{1}{78}\approx0.01282$ 明显不符。这一错误可以通过"六个概率之和必须等于 $1$"这一约束交叉验证：若把源材料给出的六个数值（包含错误的 $0.02128$）直接相加，总和为 $1.00848$，超过 $1$，说明其中必有错误；换成精确值 $1/78\approx0.0128$ 后，六项之和恰好为 $1.0000$。本文采用验证后的正确值 $0.0128$（$=1/78$）。

# 本章小结

!!! abstract "本章小结"
    本文引入了与本文之前六个 Topic 完全不同的推断哲学——贝叶斯学派。整体逻辑脉络如下：

    **第一部分（引言）** 首先说明贝叶斯学派"把参数当作随机变量"这一核心立场，并通过三个反例揭示频率学派推断的两个结构性问题：（1）频率学派的置信区间不以观测到的数据为条件，同一个"$50\%$ 置信区间"，对不同的具体数据集，其"真实"的覆盖概率可以是 $0$ 到 $1$ 之间的任何值（例3）；（2）频率学派的 $P$ 值依赖于未观测到的数据，同一份数据在不同实验设计下会给出矛盾的检验结论，即违反似然原则（例4）。这两个问题共同构成了引入贝叶斯框架的动机。

    **第二部分（贝叶斯推断）** 系统展开贝叶斯推断的完整流程：
    - **先验与后验**（2.3 节）：贝叶斯公式 $\pi(\theta\mid x)\propto f(x\mid\theta)\pi(\theta)$ 是一切贝叶斯推断的起点，并且贝叶斯推断天然满足似然原则（不会像频率学派 $P$ 值那样自相矛盾）。
    - **共轭先验的两个核心范例**（2.4、2.5 节）：二项分布配 Beta 先验、正态分布（均值方差皆未知）配正态-Gamma 先验，两者都展示了"后验与先验同族"这一共轭性质，也是本文其余大部分算例的计算基石。
    - **先验的构造方法**（2.6–2.11 节）：从主观/非主观先验的方法论划分出发，依次介绍均匀先验（及其"广义"陷阱）、Jeffreys 先验（重参数化不变性）、最大熵先验（变分法/拉格朗日乘子），并以层次模型和指数族的一般共轭先验收尾。
    - **贝叶斯点估计与其精度**（2.12、2.13 节）：MAP、后验中位数、后验均值三种点估计方式，并证明后验均值在"后验均方误差"（PMSE）意义下最优。
    - **贝叶斯区间估计**（2.14 节）：可信区间在解释上直接是"给定数据后 $\theta$ 落在区间内的（后验）概率"，从根本上避免了第一部分例3揭示的频率学派置信区间的解释困境。
    - **贝叶斯假设检验与预测**（2.15–2.17 节）：假设检验通过直接比较各假设的后验概率来判定，可以自然推广到两个以上假设的多重检验；贝叶斯预测则展示了如何用后验分布对**尚未观测到**的新变量给出预测分布，这是频率学派框架中没有直接对应物的一类问题。

    全文贯穿的一条主线是：贝叶斯推断把"先验信念"和"数据信息"通过贝叶斯公式结合起来，当先验信息越弱（或样本量越大）时，贝叶斯推断的数值结果会趋近于频率学派方法（本文 2.4 节大样本近似、2.13 节例15 均匀先验），但贝叶斯框架本身提供了频率学派所缺乏的、"以观测数据为条件"的直接概率解释。

!!! warning "本文未覆盖或存在疑问的内容"
    **提纲承诺但正文未展开的内容**：
    1. **统计决策理论**（Statistical decision-making theory）：源材料提纲（page 37–38）把它列为与贝叶斯点估计、贝叶斯假设检验并列的第三个子主题，明确说明它"考虑损失函数"（与本文第二部分"不考虑损失函数"的贝叶斯分析相对），但源材料正文除 1.4 节的疫苗引导性例子外，未给出损失函数、风险函数、贝叶斯风险、minimax 准则等任何具体定义或推导。这是本文最大的一处覆盖缺口，留待后续课程材料补充。
    2. **贝叶斯因子**（Bayes Factors）：源材料提纲（page 5）预告假设检验部分会用到"边缘似然、贝叶斯因子"，但 2.15 节实际展开的假设检验方法是"直接比较各假设的后验概率 $\alpha_i$"，全文未出现贝叶斯因子的定义或计算。
    3. **最高后验密度区间**（HPD intervals）：源材料提纲（page 5）预告区间估计部分包含"可信区间、HPD 区间"，但 2.14 节实际只给出了等尾（基于分位数对称截取）的可信区间，未涉及 HPD 区间的构造。
    4. **计算方法**（MCMC、变分近似、拉普拉斯近似、BIC、EM 算法）：源材料（1.3 节，即 page 6）仅列出这些方法的名称作为体系预告，未展开任何一种方法的原理或推导，本文同样只作名词提及，不代表已经讲解。

    **源材料中发现并已订正的数值/逻辑错误**：
    5. 频率学派 CI 悖论例子（本文例3，源材料 page 11）：源材料称"$X_{(2)}-X_{(1)}>0.5$ 发生在八分之一的数据集中"，经解析积分与 200 万次蒙特卡洛模拟核实，正确值为**四分之一**。
    6. 层次模型的边缘后验推导（本文例10，源材料 page 33–35）：源材料明文写先验 $g(\phi,\tau^2)=$ 常数（对 $\tau^2$ 取扁平先验），但最终给出的边缘后验公式（指数 $1-k/2$）实际对应"对 $\tau$（而非 $\tau^2$）取扁平先验"这一不同的设定；这一步在源材料中被标注为"练习"（Exercise），未给出计算过程。本文用解析推导 + 数值积分核实了两种先验设定分别对应的正确指数（$(3-k)/2$ 和 $1-k/2$），并指出了这一内部不一致，采用与源材料最终公式一致的版本。
    7. 贝叶斯假设检验的判定方向（本文 2.15 节，源材料 page 54）：源材料文字表述"若 $\alpha_0>\alpha_1$ 则拒绝 $H_0$"，与其自己随后给出的两个例子（例18、例19）的实际判定方向相反，也与 2.16 节多重假设检验的一般规则不符。本文采用与例子和一般规则一致的方向。
    8. 贝叶斯预测的赌徒例子（本文例21，源材料 page 60–61）：源材料给出 $p(z=5\mid x=3)=0.02128$，精确计算应为 $1/78\approx0.0128$（可用"六个概率之和必须为 $1$"这一约束交叉验证：源材料数值会使总和超过 $1$）。$p(z=3\mid x=3)$ 处源材料的 $0.1649$ 与精确值 $0.1648$ 有极小的四舍五入差异，判断为舍入误差，非实质性错误。

    **源材料省略、本文已补充完整推导的内容**（均已在正文中标注"补充内容，非源材料原文"）：
    9. 频率学派 CI 悖论例子中，"置信水平为何是 $0.5$"以及"极差超过 $0.5$ 时区间为何必然覆盖真值"这两步证明，源材料只给出结论。
    10. 贝叶斯推断满足似然原则的证明，源材料只用一句话带过。
    11. 层次模型边缘后验的完整积分过程（源材料标注为"练习"）。
    12. 最大熵先验（正态分布例子）的拉格朗日乘子法推导，源材料只给出结论；本文的推导在"逐点求变分导数"这一步的严格性上有所简化，完整严格论证需要用到变分法/泛函分析的相关理论，超出本文范围。
    13. 例11（正态-正态共轭，已知方差）后验分布的配方推导中间步骤。

    **源材料明确未给出证明、本文遵照处理、未编造证明的内容**：
    14. 定理1（最大熵先验的一般指数族形式，源材料 page 30）：源材料仅注明"证明见 Leonard, T., Hsu, J. S. (2005) *Bayesian Methods*"，本文未编造证明。
    15. 例13（Cauchy 先验 MAP 估计）中，后验中位数与后验均值需要数值方法求解，源材料未给出具体数值，本文未虚构。

# 公式与方法汇总

## 贝叶斯推断基本框架

| 概念 | 公式 | 说明 |
|:---|:---|:---|
| 贝叶斯公式 | $\pi(\theta\mid x)=\dfrac{f(x\mid\theta)\pi(\theta)}{\int f(x\mid\theta)\pi(\theta)\,d\theta}$ | 后验 $\propto$ 似然 $\times$ 先验 |
| 边缘似然 | $m(x)=\int_\Theta f(x\mid\theta)\pi(\theta)\,d\theta$ | 贝叶斯公式的归一化常数 |
| 似然原则 | 似然函数成比例 $\Rightarrow$ 结论应相同 | MLE、贝叶斯推断满足；频率学派 $P$ 值不满足 |
| 后验预测密度 | $p(z\mid x)=\int_\Theta g(z\mid\theta)\pi(\theta\mid x)\,d\theta$ | 预测与 $\theta$ 相关、但独立于已观测数据 $x$（给定 $\theta$）的新变量 $Z$ |

## 常见共轭先验对照表

| 数据分布 | 先验分布 | 后验分布 | 参数更新规则 |
|:---|:---|:---|:---|
| $X\sim B(n,\theta)$ | $\theta\sim\mathrm{Beta}(a,b)$ | $\mathrm{Beta}(a+x,\,b+n-x)$ | $a\to a+x,\ b\to b+(n-x)$ |
| $X_i\sim N(\theta,\sigma^2)$（$\sigma^2$ 已知） | $\theta\sim N(\mu,\tau^2)$ | $N\!\left(\mu_n(x),\eta_n^2\right)$ | $\mu_n(x)=\dfrac{\sigma^2/n}{\sigma^2/n+\tau^2}\mu+\dfrac{\tau^2}{\sigma^2/n+\tau^2}\bar x,\ \ \eta_n^2=\dfrac{\sigma^2\tau^2}{n\tau^2+\sigma^2}$ |
| $X_i\sim N(\mu,1/\tau)$（$\mu,\tau$ 均未知） | $\tau\sim\mathrm{Gamma}(\alpha,\beta)$，$\mu\mid\tau\sim N(\nu,\frac{1}{k\tau})$ | 同族，参数为 $(\alpha',\beta',k',\nu')$ | $\alpha'=\alpha+\frac{n}{2},\ k'=k+n,\ \nu'=\frac{k\nu+n\bar x}{k+n},\ \beta'=\beta+\frac{1}{2}\frac{nk}{n+k}(\bar x-\nu)^2+\frac12\sum(x_i-\bar x)^2$ |
| 指数族一般形式 | $\pi(\theta)\propto C(\theta)^{\tau_0}\exp\{\sum_j Q_j(\theta)\tau_j\}$ | 同族 | $n'=n+\tau_0,\ \ T_j'(x)=\sum_i T_j(x_i)+\tau_j$ |

## 无信息先验

| 类型 | 构造方式 | 备注 |
|:---|:---|:---|
| 均匀先验 | $\pi(\theta)\propto\text{常数}$ | $\Theta$ 无界时是广义先验，需验证后验是否正常 |
| Jeffreys 先验 | $\pi(\theta)\propto\sqrt{I_\theta}$，$I_\theta=E[(\partial l/\partial\theta)^2]$ | 具有重参数化不变性 |
| 最大熵先验 | 最大化 $\phi[\pi]=-\int\pi\log\pi\,d\theta$，约束 $E[t_j(\theta)]=t_j$ | 一般解为 $\pi(\theta)\propto\exp\{\sum_j\lambda_j t_j(\theta)\}$（定理1，未证） |

## 贝叶斯点估计

| 估计方式 | 定义 | 备注 |
|:---|:---|:---|
| MAP | $\hat\theta_{\mathrm{MAP}}=\arg\max_\theta \pi(\theta\mid x)$ | 均匀先验下即为 MLE |
| 后验中位数 | $\pi(\theta\mid x)$ 的中位数 | |
| 后验均值 | $\hat\theta_{\mathrm{mean}}=E_{\pi(\theta\mid x)}\theta$ | PMSE 意义下最优（定理2） |
| PMSE | $E^{\theta\mid x}[(\theta-\delta(x))^2]=V^\pi(x)+(\mu^\pi(x)-\delta(x))^2\ge V^\pi(x)$ | 等号当且仅当 $\delta(x)=\mu^\pi(x)$ |

## 贝叶斯区间估计与假设检验

| 概念 | 定义/规则 |
|:---|:---|
| 贝叶斯可信区间 | $[\hat\theta_1,\hat\theta_2]$ 使 $P(\hat\theta_1\le\theta\le\hat\theta_2\mid x)\ge1-\alpha$；正态后验下为 $[\mu_n(x)-\eta_n z_{\alpha/2},\ \mu_n(x)+\eta_n z_{\alpha/2}]$ |
| 贝叶斯假设检验（两假设） | $\alpha_0=P(\theta\in\Theta_0\mid x)$，$\alpha_1=P(\theta\in\Theta_1\mid x)$；$\alpha_0>\alpha_1$ 时接受 $H_0$（源材料方向已订正，见 WARNING） |
| 贝叶斯假设检验（多重） | 接受 $H_j$，其中 $\alpha_j=\max_i \alpha_i$ |

## 本文出现的全部例题索引

| 编号 | 主题 | 源材料位置 |
|:---:|:---|:---|
| 例1 | Beta-Binomial 共轭直观示例 | page 4 |
| 例2 | 决策理论：疫苗问题 | page 7 |
| 例3 | 频率派 CI 悖论（均匀分布次序统计量） | page 11 |
| 例4 | 似然原则：二项 vs. 负二项 $P$ 值 | page 14–15 |
| 例5 | 二项分布的 Beta 共轭先验（含大样本近似、数值收敛示例） | page 18–22 |
| 例6 | 正态分布（均值方差均未知）的共轭先验 | page 23–25 |
| 例7 | 广义先验示例：$X\sim\mathrm{Exp}(1/\mu)$ | page 27 |
| 例8 | 最大熵先验：正态分布 | page 29 |
| 例9 | 最大熵先验：直方图先验 | page 31 |
| 例10 | 层次模型：$k$ 个总体均值 | page 33–35 |
| 例11 | 正态-正态共轭点估计（方差已知） | page 40–41 |
| 例12 | 二项-Beta 的 MAP 与均值估计（含次品率算例） | page 42–43 |
| 例13 | Cauchy 先验下的非共轭 MAP 估计 | page 44 |
| 例14 | 正态-正态 PMSE 比较（贝叶斯 vs. MLE） | page 46 |
| 例15 | 均匀先验下的正态 PMSE | page 47 |
| 例16 | 二项-Beta 后验方差与 PMSE | page 48–49 |
| 例17 | 正态-正态可信区间（含 IQ 数值算例） | page 52–53 |
| 例18 | 贝叶斯假设检验：二项分布 | page 55 |
| 例19 | 贝叶斯假设检验：IQ 例子 | page 56 |
| 例20 | 多重假设检验：IQ 三分类 | page 58 |
| 例21 | 贝叶斯预测：赌徒问题 | page 60–61 |
