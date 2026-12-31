---
title: 第14讲 双因子方差分析与 ANOVA 诊断补救（新版）
course: 线性回归分析
lecturer: 周在莹
tags:
  - 线性回归
  - 双因子方差分析
  - Two-way ANOVA
  - 主效应
  - 交互效应
  - 单元格均值模型
  - 因子效应模型
  - 最小二乘均值
  - LS-means
  - emmeans
  - ANOVA诊断
  - 方差齐性
  - Hartley检验
  - Levene检验
  - 加权ANOVA
  - Box-Cox变换
  - Kruskal-Wallis检验
---

# 第14讲 双因子方差分析与 ANOVA 诊断补救

!!! abstract "本讲主线"
    从一个因子到两个因子，老师先沿用第 13 讲的两种模型，再问一个新问题。**货架放高一层对面包销量的影响，会不会随货架宽度而变？** 后半讲回到模型诊断与补救。

| 课堂框架 | 双因子模型多了什么？诊断又少查了什么？ |
| --- | --- |
| **先写模型，再解释效应**（第 1 节） | 单因子时每组有一个均值，现在每种高度和宽度的组合有一个均值。换成因子效应写法，要把两个主效应和它们的交互效应分开。 |
| **怎样检验，怎样求平均？**（第 2–3 节） | 从 ANOVA 表看三项效应各占几个自由度。若各格观测数不同，直接平均和让各格占相同权重，为什么会得到不同答案？这就引出最小二乘均值。 |
| **从 LINE 到 INE**（第 4 节） | 这里按组估计均值，不要求组别编号与响应排成直线。仍要检查独立性、正态性、等方差，还要找离群值。 |
| **再按问题选补救**（第 5 节） | 先看观测能否视为独立。以单因子实验为例，只有方差不齐时考虑加权 ANOVA，分布也明显偏斜时考虑变换。最后介绍基于秩的比较。 |

??? note "课堂学习目标"
    - **掌握**　认识双因子的主效应、交互效应和 $F$ 检验，会写两种模型，能用残差图诊断 ANOVA 模型。
    - **理解**　主效应和交互效应怎样解释，以及加权 ANOVA、最小二乘均值分别解决什么问题。
    - **了解**　 Hartley 检验、Box–Cox 变换和 Kruskal–Wallis 检验的用途。

!!! important "期末复习"
    - 会写两种双因子模型和设计阵，数样本量、待估参数和自由度，读 ANOVA 表，从系数表还原单元格均值和边际均值。
    - 交互效应按第 10 讲复习，本讲不单独考。诊断与补救按第 11、12 讲掌握，尤其要知道加权 ANOVA 可以处理异方差。

---

## 1. 双因子方差分析：数据、两种模型与交互效应（p4–26）

### 1.1 数据结构与“为什么一上来要求平衡设计”（p4–8）

响应变量 $Y$ 仍为连续变量，但解释变量变成了**两个分类因子** $A$（水平 $i=1,\dots,a$）和 $B$（水平 $j=1,\dots,b$）。可视化时，Y 轴留给响应变量，X 轴只能放一个因子，另一个因子的各水平只好以不同颜色并列画箱线图（p4）。

![p04 双因子 ANOVA 的数据结构与分组箱线图示意](assets/lec14/Lec14-p04-twoway-intro-full.png)

把所有处理组合按行、列排开，就形成一张 $a\times b$ 的**双向表（Two-way table）**，因此得名 **Two-way ANOVA**。观测值记为 **$Y_{ijk}$**：$i$ 标示因子 $A$ 的水平，$j$ 标示因子 $B$ 的水平，$k=1,\dots,n_{ij}$ 标示单元格 $(i,j)$ 内的第 $k$ 次**重复（replicate）**。在 KNNL 第 19 章的标准框架中，我们一开始就假设**平衡设计（balanced design）**：每个单元格样本量相等，$n_{ij}=n$，总样本量 $n_T=abn$。

![p06 双因子 ANOVA 的双向表与下标 Y_ijk](assets/lec14/Lec14-p06-data-table-full.png)

!!! tip "老师追问：为什么 One-way ANOVA 允许不平衡，到了 Two-way 却一上来强求平衡设计？"
    - **平衡设计能保证各效应正交。**
    - 单因子 ANOVA 只考察一个因子，各组样本量可以不同。
    - 双因子 ANOVA 要把变异分给 A 主效应、B 主效应和 AB 交互效应。每格样本量相同时，这三部分可以分开计算。不平衡时，怎样给各格均值加权就需要特别说明，后面用货架实验比较两种算法。

**贯穿上篇的案例：面包店货架摆放实验（Bakery Example，p7–8，KNNL p.833）**。老师说自己曾看过一个说法：超市总爱把临期或不好卖的商品摆在触手可及的中层货架，新鲜日期的反而藏在顶层或底层（要踮脚或弯腰翻）。这个实验正是用数据检验该说法：

- $Y$（`sales`）：面包销售箱数；
- 因子 $A$（`height`）：货架高度，$a=3$ 个水平（1 = bottom 底层，2 = middle 中层，3 = top 顶层）；
- 因子 $B$（`width`）：货架宽度，$b=2$ 个水平（1 = regular 普通宽，2 = wide 加宽）；
- $3\times 2=6$ 个处理组合，每个组合在 $n=2$ 家商店重复观测，总计 $n_T=12$ 条记录。

!!! note "为什么每个格子必须有重复（$n \\ge 2$）？"
    因为**只有同一处理组合下存在重复观测，才会有格内变异（variation），才能估计随机误差方差 $\sigma^2$（算出 $SSE$）**。如果 $n=1$ 没重复怎么办？后文 §2.1 给出老师在《实验设计》里的“牺牲高阶交互”解法。

```r
a <- read.table("CH19TA07.txt")
names(a) <- c("sales", "height", "width", "store")
a$height <- factor(a$height)
a$width  <- factor(a$width)
a$store  <- factor(a$store)
```

![p08 面包店销量数据与 3x2 双向表](assets/lec14/Lec14-p08-bakery-data-full.png)

---

### 1.2 模型假设与单元格均值模型（Cell Means Model，p9–14、p18–19）

模型假设依然是 **INE**（独立 I、正态 N、等方差 E），全部压在随机误差 $\varepsilon_{ijk}$ 上。**单元格均值模型**是最自然的写法——只要落进 $(i,j)$ 这个格子，期望值就是该格子的理论均值 $\mu_{ij}$，同格两次重复对不上的部分就归给随机误差 $\varepsilon_{ijk}$：

$$
Y_{ijk} = \mu_{ij} + \varepsilon_{ijk}, \qquad \varepsilon_{ijk} \overset{iid}{\sim} N(0,\sigma^2), \qquad i=1,\dots,a;\ j=1,\dots,b;\ k=1,\dots,n.
$$

- **待估参数个数**：共 **$ab+1$ 个**（$ab$ 个单元格均值 $\mu_{ij}$ + 1 个公共方差 $\sigma^2$，别漏 $\sigma^2$）。
- **参数估计（直觉与 OLS 完全一致）**：
  - 单元格均值用该格样本均值估：$\hat\mu_{ij}=\bar Y_{ij\cdot}=\frac{1}{n}\sum_{k=1}^n Y_{ijk}$；
  - 每格有自己的样本方差 $s_{ij}^2=\frac{1}{n-1}\sum_{k=1}^n(Y_{ijk}-\bar Y_{ij\cdot})^2$；同方差假设下按自由度 $n_{ij}-1$ 加权**合并（pool）**估计 $\sigma^2$：

    $$
    s^2=\frac{\sum_{i,j}(n_{ij}-1)s_{ij}^2}{\sum_{i,j}(n_{ij}-1)}.
    $$

    在**平衡设计** $n_{ij}=n$ 下，各格权重完全相同，直接简化为**所有格子样本方差的简单平均** $s^2=\frac{1}{ab}\sum_{i,j} s_{ij}^2$。
- **矩阵形式 $Y=X\beta+\varepsilon$（四种模型都要会写，考试未指定哪一种）**：把 $ab$ 个单元格依次排开，**参数向量** $\beta=(\mu_{11},\mu_{12},\dots,\mu_{ab})'$（长度 $ab$），**设计阵 $X$** 是 $n_T\times ab$ 的**块对角 0/1 指示矩阵**——每条观测属于哪个格子，就只在对应那一列填 `1`、其余列填 `0`。以面包店（$a=3,b=2,n=2$）为例，每格重复 2 次，即 $12\times 6$ 满秩块对角阵：

  $$
  X = \operatorname{diag}(\underbrace{\mathbf{1}_2,\;\dots,\;\mathbf{1}_2}_{6\text{ 块}})_{12\times 6}, \qquad \beta = (\mu_{11},\,\mu_{12},\,\mu_{21},\,\mu_{22},\,\mu_{31},\,\mu_{32})'.
  $$

  （单因子/双因子 × 单元格均值/因子效应共 **4 种备考模型**的完整 $X$、$\beta$ 对照见[补充推导 §1](补充推导/P14_推导与查阅.md)。）

进一步在双向表边缘汇总每个因子各水平的均值，即得到**边际均值（Marginal Means，p13）**。为直观画图，课件把 `height` 和 `width` 用 `paste()` 拼成 6 水平因子 `cell`（`h1w1` 到 `h3w2`）画出散点图（p14）：肉眼一眼就能看出 `h2w1`、`h2w2`（中层货架）销量明显高出一截，而宽度 1 与 2 之间看不出明显差异。

![p13 高度与宽度的边际均值表](assets/lec14/Lec14-p13-marginal-means-full.png)

![p14 按 6 个单元格组合绘制的销量散点图](assets/lec14/Lec14-p14-plot-data-full.png)

用无截距回归 `summary(lm(sales ~ 0 + cell, data = a))` 即可一步输出 6 个单元格均值及其标准误（p18，每格 $n=2$，合并残差标准误 $s=3.215$，故 $SE = s/\sqrt{2} = 2.273$）。老师也提示：不必每次都尴尬地手搓 `cell`，直接用 `aggregate(sales ~ height * width, a, mean)`（或换成 `length`、`sd`）就能按两个因子的组合快速汇总（p19）。

![p18 单元格均值模型的 R 无截距回归输出](assets/lec14/Lec14-p18-cellmeans-r-full.png)

---

### 1.3 主效应与交互效应：“投影”直觉与解释铁律（p15–17）

双因子分析天然要问两个问题（p15）：① 货架高度 $A$ 影不影响销量？② 货架宽度 $B$ 影不影响销量？

老师用**投影**把**主效应（Main Effects）**讲得非常直观：在 $3\times 2$ 的处理网格上，研究 $A$ 的主效应，相当于**把两个宽度水平沿 $B$ 方向投影、平均到 $A$ 轴的 3 个点上**（比较 $\mu_{1\cdot},\mu_{2\cdot},\mu_{3\cdot}$）；研究 $B$ 的主效应，则是沿 $A$ 方向把 3 个高度水平投影、平均到 $B$ 轴的 2 个点上。

![p15 主效应的网格投影直觉](assets/lec14/Lec14-p15-main-effects-full.png)

**但是且慢！（But Wait!!!，p16）——这种投影加权平均的前提是什么？**
前提是被平均掉的那些点在另一因子上的表现是**同质的**！也就是说，高度对销量的影响不能依赖于宽度（$A$ 的效应不随 $B$ 改变）。一旦依赖，就出现了**交互效应（Interaction）**：

![p16 存在交互效应时：主效应可能显著但无意义](assets/lec14/Lec14-p16-interaction-meaningful-full.png)

![补充示意图：无交互（平行线）、有序交互与交叉交互（主效应抵消/反转）对比](assets/lec14/Lec14-supp-interaction-patterns.png)

!!! warning "实战核心铁律：主效应可能显著，但未必有意义！"
    - **无交互（平行线法则成立，左图）**：无论 $B$ 取 $b_1$ 还是 $b_2$，$A$ 带来的变化完全一致，此时把 $B$ 投影平均掉谈 $A$ 的主效应（*regardless of B*）完全合理。
    - **有交互（不平行甚至交叉，中/右图）**：主效应的 $F$ 检验虽然照样能算、甚至依然显著，但**解释主效应会严重误导**！比如交叉交互（p16 下图）：把 $b_1, b_2$ 投影取平均，看起来 $A$ 增大时 $Y$ 整体在**下降**；可实际上当 $B=b_2$ 时 $Y$ 是水平甚至上升的，结论截然相反！
    - **永远遵守的分析顺序**：**结果出来先看交互效应！**
      1. 若交互效应**不显著** $\implies$ 放心单独解释 $A$、$B$ 的主效应；
      2. 若交互效应**显著** $\implies$ 不能笼统谈主效应，必须**交代清楚另一个因子取哪个水平（看哪条线）**，分层讨论简单效应（simple effects）。

在 R 中用 `interaction.plot()` 绘制**交互图（p17）**：`x.factor` 放横轴因子，`trace.factor` 放另一因子（画出不同折线），`fun = mean` 连起各单元格均值。面包店例子中，宽度 1 和宽度 2 两条折线大体平行（只在高度 1 处略有微弱贴近），肉眼直观判断**大概率无显著交互效应**。

```r
with(a, interaction.plot(x.factor = height, trace.factor = width,
                         response = sales, fun = mean))
```

![p17 面包店数据的交互图：两条折线基本平行](assets/lec14/Lec14-p17-interaction-plot-full.png)

---

### 1.4 因子效应模型（Factor Effects Model）、设计阵 $X$ 与约束（p20–26）

要把 $A$ 主效应、$B$ 主效应与 $AB$ 交互效应拆成各自独立的成分以便分别检验，就需要**因子效应模型**：

$$
Y_{ijk} = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij} + \varepsilon_{ijk}, \qquad \varepsilon_{ijk}\overset{iid}{\sim}N(0,\sigma^2).
$$

在 R 中用 `*` 一次性放入两个主效应与交互项（`height * width` 等价于 `height + width + height:width`）：

```r
fit <- lm(sales ~ height * width, data = a)
summary(fit)
```

![p20 R 中因子效应模型 lm(sales ~ height * width) 输出](assets/lec14/Lec14-p20-factoreffects-r-full.png)

!!! important "如何从 R 回归系数表反推任意单元格均值？（p20）"
    R 默认把**第一个格子 `(height=1, width=1)`** 当作基准（baseline），所以输出里不见 `height1` 与 `width1`：
    - `(Intercept) = 45` 就是单元格 `(1, 1)` 的均值 $\hat\mu_{11}=45$；
    - 单元格 `(2, 1)`：`45 + 20 = 65`；单元格 `(1, 2)`：`45 + (-2) = 43`；
    - 单元格 `(2, 2)` 均值 `69` 从哪来？由**四项相加**：截距 `45` + `height2` 增量 `20` + `width2` 增量 `-2` + 交互增量 `height2:width2` 的 `6` $= 45+20-2+6=69$；
    - 老师现场考口算单元格 `(3, 2)`：`45 + (-5) + (-2) + 6 = 44`，与双向表完全吻合！

    **同一张表还能反推参数个数和样本量。** 系数表有 6 个独立回归系数，另有公共误差方差 $\sigma^2$，共 **7 个待估参数**。`Residual standard error` 后面的 6 是残差自由度，所以样本量为 $6+6=12$。也可由整体 $F$ 的两个自由度核对，$5+6+1=12$。

把 6 个格子填完，再沿行、列取平均，才得到各因子的**边际均值**。本例每格都有 2 次观测，直接等权平均即可。

| 宽度与高度 | 高度 1 | 高度 2 | 高度 3 | 宽度边际均值 |
|---|---|---|---|---|
| 宽度 1 | 45 | 65 | 40 | 50 |
| 宽度 2 | 43 | 69 | 44 | 52 |
| 高度边际均值 | 44 | 67 | 42 | 总均值 51 |

例如，69 是高度 2、宽度 2 这个组合的均值；问高度 2 的平均销量，要把两种宽度都算进去，得到 $(65+69)/2=67$。

**背后设计阵 $X$ 是怎么变成这 6 列的？（课堂新增 Slide 22 + p21）**
如果把截距、3 个高度水平、2 个宽度水平以及全部 6 个交互组合一股脑全塞进设计阵 $X$，会得到一个 **12 列**的退化矩阵（如下课堂演示截图）：

![课堂新增页：未加约束前的 12 列完整过参数化设计阵](assets/lec14/Lec14-video-00h41m32s-design-matrix-full.jpg)

老师让大家任挑一行。每个观测只属于一个高度，所以 `h1`、`h2`、`h3` 里恰有一个 1，另外两个是 0。逐行相加，得到的正是全为 1 的截距列。宽度的两列相加也一样。保留截距时，R 这样选基准组：
- 3 水平因子只能进 $3-1=2$ 个哑变量，R 删去 `h1`（即约束 $\alpha_1=0$）；
- 2 水平因子只能进 $2-1=1$ 个哑变量，R 删去 `w1`（即约束 $\beta_1=0$）；
- 所有牵涉到 `h1` 或 `w1` 的交互列（`h1:w1`、`h1:w2`、`h2:w1`、`h3:w1`）一并划掉（即约束 $(\alpha\beta)_{1j}=0\ (\forall j)$、$(\alpha\beta)_{i1}=0\ (\forall i)$）。

读下面的 6 列时，试着找高度 2、宽度 2 的那一行。它应当是 $(1,1,0,1,1,0)$。把 1 对应的系数相加，恰好就是前面算过的 $45+20-2+6=69$。同一格有两次观测，所以这样的行有两行。

![p21 R 删去基线列后的 6 列满秩设计阵 model.matrix(fit)](assets/lec14/Lec14-p21-design-matrix-full.png)

与这 6 列设计阵 $X$（按列顺序 `(Intercept)`、`height2`、`height3`、`width2`、`height2:width2`、`height3:width2`）严格配对的参数向量为：

$$
\beta = \big(\mu,\;\alpha_2,\;\alpha_3,\;\beta_2,\;(\alpha\beta)_{22},\;(\alpha\beta)_{32}\big)'.
$$

再试两行。第 1 行只有截距列为 1，得到 $45$。第 11 行代表高度 3、宽度 2，选中截距、`height3`、`width2` 和二者的交互项，得到 $45-5-2+6=44$。

而在教材与理论推导中，更常用**对称的和为零约束（Common Constraints，p22）**：

$$
\sum_{i=1}^a \alpha_i = 0, \qquad
\sum_{j=1}^b \beta_j = 0, \qquad
\sum_{i=1}^a (\alpha\beta)_{ij} = 0\ (\forall j), \qquad
\sum_{j=1}^b (\alpha\beta)_{ij} = 0\ (\forall i).
$$

![课堂题页面（课件第23页）](assets/lec14/Lec14-quiz-p23-constraints.png)

**课堂题 1（p23，填空 2 分）**：关于交互效应的上述两条求和为零约束，总共有多少个独立约束？

**答案：`a + b - 1`**。
- **解析**：按列求和有 $b$ 个方程（$j=1,\dots,b$），按行求和有 $a$ 个方程（$i=1,\dots,a$），但存在 **1 个冗余约束**——一旦全部 $b$ 列的和为 0 且前 $a-1$ 行的和为 0，所有元素总和为 0，最后第 $a$ 行的和自动为 0，不需要再约束。
- **老师避坑提醒**：答案里**千万别出现 $i, j$**！$i, j$ 只是求和指标，求和后已经被消掉了。

在和为零约束下，各参数都有清晰的总体含义与直白的样本估计（“打直球”，把总体均值替换成样本均值即可，p24–25）：

| 参数 | 总体定义（平衡设计） | 直观含义 | 样本估计量 |
|---|---|---|---|
| $\mu$（KNNL 记 $\mu_{\cdot\cdot}$） | $\frac{1}{ab}\sum_{i,j}\mu_{ij}$ | 总均值（overall / grand mean） | $\hat\mu = \bar Y_{\cdot\cdot\cdot}$ |
| $\mu_{i\cdot},\ \mu_{\cdot j}$ | $\frac{1}{b}\sum_j \mu_{ij},\ \frac{1}{a}\sum_i \mu_{ij}$ | $A$ 与 $B$ 的边际均值 | $\bar Y_{i\cdot\cdot},\ \bar Y_{\cdot j\cdot}$ |
| $\alpha_i$ | $\mu_{i\cdot}-\mu$ | 因子 $A$ 第 $i$ 水平的主效应调整量 | $\hat\alpha_i = \bar Y_{i\cdot\cdot}-\bar Y_{\cdot\cdot\cdot}$ |
| $\beta_j$ | $\mu_{\cdot j}-\mu$ | 因子 $B$ 第 $j$ 水平的主效应调整量 | $\hat\beta_j = \bar Y_{\cdot j\cdot}-\bar Y_{\cdot\cdot\cdot}$ |
| $(\alpha\beta)_{ij}$ | $\mu_{ij}-\mu_{i\cdot}-\mu_{\cdot j}+\mu$ | **可加模型解释完之后仍“对不齐”的单元格特有调整量** | $\widehat{(\alpha\beta)}_{ij}=\bar Y_{ij\cdot}-\bar Y_{i\cdot\cdot}-\bar Y_{\cdot j\cdot}+\bar Y_{\cdot\cdot\cdot}$ |

两种约束（理论和为零 vs R 基线归零）的自由度完全一致（p26）。老师给了记住交互项自由度 $(a-1)(b-1)$ 的**两种办法**：① 硬碰硬减法：$ab$ 个交互参数减去 $a+b-1$ 个独立约束 $= (a-1)(b-1)$；② **交叉结构直觉**：交互效应是两因子的交叉（cross）结构，直接拿 $A$ 的自由度 $(a-1)$ 乘 $B$ 的自由度 $(b-1)$！整个模型占用的总自由度为 $(a-1)+(b-1)+(a-1)(b-1)=ab-1$。

![p26 理论常规约束与 R 默认约束的自由度对比](assets/lec14/Lec14-p26-constraints-compare-full.png)

---

## 2. 双因子方差分析表、EMS 与 $F$ 检验（p27–31、p34）

### 2.1 平方和分解、自由度与无重复的应急思路（p27–29）

因为平衡设计保证了 A 主效应、B 主效应与 AB 交互效应彼此**正交**，总变异 $SST$ 能够干净利落地正交拆成四块：

$$
SST = SSA + SSB + SSAB + SSE.
$$

![p27 双因子 ANOVA 的平方和、自由度与均方定义](assets/lec14/Lec14-p27-anova-ss-df-ms-full.png)

| 来源 Source | 自由度 $df$ | 平方和 $SS$ | 均方 $MS$ | $F$ 统计量 |
|---|---|---|---|---|
| 因子 $A$ | $a-1$ | $SSA=\sum_{i,j,k}(\bar Y_{i\cdot\cdot}-\bar Y_{\cdot\cdot\cdot})^2$ | $MSA=SSA/(a-1)$ | $F_A=MSA/MSE$ |
| 因子 $B$ | $b-1$ | $SSB=\sum_{i,j,k}(\bar Y_{\cdot j\cdot}-\bar Y_{\cdot\cdot\cdot})^2$ | $MSB=SSB/(b-1)$ | $F_B=MSB/MSE$ |
| 交互 $AB$ | $(a-1)(b-1)$ | $SSAB=\sum_{i,j,k}(\bar Y_{ij\cdot}-\bar Y_{i\cdot\cdot}-\bar Y_{\cdot j\cdot}+\bar Y_{\cdot\cdot\cdot})^2$ | $MSAB=SSAB/[(a-1)(b-1)]$ | $F_{AB}=MSAB/MSE$ |
| 误差 Error | $ab(n-1)$ | $SSE=\sum_{i,j,k}(Y_{ijk}-\bar Y_{ij\cdot})^2$ | $MSE=SSE/[ab(n-1)]$ | — |
| 总计 Total | $abn-1$ | $SST=\sum_{i,j,k}(Y_{ijk}-\bar Y_{\cdot\cdot\cdot})^2$ | $MST=SST/(abn-1)$ | — |

- **为什么要比 $MS$ 不比 $SS$？** 因为各项自由度不同，直接比平方和不公平，除以自由度化为均方后才可比。
- **$df_E = ab(n-1)$ 的两种算法**：① 总自由度减模型自由度 $(abn-1)-(ab-1)=ab(n-1)$；② 一共 $ab$ 个单元格，每格内 $n$ 次重复贡献 $n-1$ 个误差自由度，合起来就是 $ab(n-1)$。

!!! tip "老师剧透的《实验设计》彩蛋：如果每个格子没有重复（$n=1$），怎么办？"
    当 $n=1$ 时，$df_E=ab(1-1)=0$，按上表根本算不出 $SSE$ 与 $MSE$。实际实验预算有限没法重复时，常用应急策略是**牺牲高阶交互效应**：假设不存在交互（或高阶交互极小），**不再单独估计 $AB$ 交互项，把原本的 $SSAB$ 直接并入 $SSE$ 作为误差方差的估计**，以此检验主效应 $A$ 和 $B$。

看**期望均方（EMS，p28）**便一目了然为什么三个检验的分母都是 $MSE$：$E(MSE)=\sigma^2$ 作为纯随机波动的标杆，而 $E(MSA)$、$E(MSB)$、$E(MSAB)$ 都是在 $\sigma^2$ 基础上各自叠加上对应效应平方和的非负项（注：课件 p28 框内印刷有两处小笔误——$E(MSB)$ 应为 $\sum_j\beta_j^2$，$E(MSAB)$ 分母应为 $(a-1)(b-1)$，此处已校正）：

$$
E(MSE)=\sigma^2,\quad
E(MSA)=\sigma^2+\frac{bn}{a-1}\sum_{i=1}^a \alpha_i^2,\quad
E(MSB)=\sigma^2+\frac{an}{b-1}\sum_{j=1}^b \beta_j^2,\quad
E(MSAB)=\sigma^2+\frac{n}{(a-1)(b-1)}\sum_{i,j}(\alpha\beta)_{ij}^2.
$$

因此三个原假设 $H_{0A}: \forall i,\ \alpha_i=0$、$H_{0B}: \forall j,\ \beta_j=0$、$H_{0AB}: \forall (i,j),\ (\alpha\beta)_{ij}=0$ 分别以 $F_A=MSA/MSE$、$F_B=MSB/MSE$、$F_{AB}=MSAB/MSE$ 检验，**拒绝域均在右侧**（$F$ 值越大说明该效应引起的系统变异远超纯随机误差）。

![p28 双因子 ANOVA 的假设、期望均方 EMS 与 F 统计量](assets/lec14/Lec14-p28-ems-fstats-full.png)

![p29 双因子 ANOVA 标准汇总表与 P 值判别规则](assets/lec14/Lec14-p29-anova-table-full.png)

---

### 2.2 面包店实例解读与自由度随堂题（p30–31、p34）

运行 `anova(fit)`（p30），严格按照**“先看交互，再看主效应”**的顺序解读：

![p30 面包店数据的 anova(fit) 输出与模型汇总表](assets/lec14/Lec14-p30-bakery-anova-full.png)

1. **先看交互 `height:width`**：$df=2$，$F=1.1613$，$p=0.3747$。没有充分证据说明高度的作用会随宽度改变，可以接着看两个主效应。
2. **再看主效应 `height`**：$df=2,\ F=74.7097,\ p=5.754\times 10^{-5} \ll 0.05$，**高度主效应极显著** $\implies$ 货架高度确实显著影响面包销量。
3. **再看主效应 `width`**：$df=1,\ F=1.1613,\ p=0.3226 > 0.05$，**宽度主效应不显著** $\implies$ 货架宽窄对销量无明显影响。

高度的整体检验显著，究竟哪两层货架销量不同？第 3.3 节会继续比较。先做老师在这里出的填空题：同样 12 个观测，换一个模型，残差自由度为什么会变？

![课堂题页面（课件第34页）](assets/lec14/Lec14-quiz-p34-sse-df.png)

**课堂题 2（p34，填空 3 分）**：在面包店数据（$n_T=12,\ a=3,\ b=2,\ n=2$）上，我们关心因子 A（`height`）：
- 如果模型中仅这一个因子，SSE 的自由度为 `[填空1]`；
- 如果模型中包含 A 和 B 两个因子、无交互效应，SSE 的自由度为 `[填空2]`；
- 如果有交互效应，SSE 的自由度为 `[填空3]`。

**答案：9、8、6。** 课堂上只有 24% 的同学三空全对。老师先从最熟悉的单因子模型算起。
- **逐空拆解**（总自由度 $n_T-1=11$）：
  1. **仅含 A（单因子 ANOVA）**：A 占 $a-1=2$ 个自由度 $\implies df_E = 11 - 2 = \mathbf{9}$（也即 $n_T - a = 12 - 3 = 9$）；
  2. **含 A + B（无交互可加模型）**：再进 B 占去 $b-1=1$ 个自由度 $\implies df_E = 9 - 1 = \mathbf{8}$；
  3. **含 A \* B（有交互全模型）**：再进交互项占去 $(a-1)(b-1)=2$ 个自由度 $\implies df_E = 8 - 2 = \mathbf{6}$（或直接用 6 个格子 $\times$ 每格 $2-1=1$ 个自由度 $= 6$）。

---

## 3. 最小二乘均值（LS-means / `emmeans`）与多重比较（p32–33、p35–39）

!!! note "复习时怎么读"
    本节的最小二乘均值和软件操作可选读。第 4、5 节记住怎样从图里认出问题、该用哪种方法处理，尤其要会判断什么时候用加权 ANOVA。

### 3.1 不平衡设计的困境与“众生平等”追问（p32–33）

![课堂题页面（课件第32页）](assets/lec14/Lec14-quiz-p32-unbalanced.png)

**课堂题 3（p32，单选 1 分）**：在一个不平衡的 2×2 设计（Center 1/2 × Treatment A/B）中，Table 1 把每列 5 个观测直接混在一起求平均（A = 4.8，B = 5.2）；Table 2 先算每个单元格的均值，再把两个 Center 的单元格均值等权平均（A = 5.25，B = 5.25）。哪种更合理？

**答案：Table 2**。
- **老师点题（回扣第 13 讲）**：核心判断在于——在双因子 ANOVA 里做投影比较主效应时，**“众生平等”究竟是数据之间的平等，还是单元格之间的平等？**
- 回想第 13 讲的对照（Contrast）：所有主效应和交互效应都是以**单元格均值 $\mu_{ij}$** 为基本单位构造的线性组合。因此应当是**单元格之间的平等**！Table 1 按样本量加权，导致 Treatment A 在均值偏低的 Center 1 占了 3/5 样本量，结果被不平衡样本量拉低了 0.45，混杂了 Center 效应；Table 2 对不同 Center 赋予相等权重，才消除了混杂，还原出两处理均值为 5.25 的真实比较。

这就是 **最小二乘均值（Least Squares Means, LS-means）** 的由来。它在不同统计软件和文献里有许多别名，本质都是同一回事：
- 别名：**Means of least squares estimates**、**Predicted population margins**、**Estimated Marginal Means**、**predicted means**、**model-based means**；
- 软件对应：SAS 中的 `LSMeans`、Stata 中的 `margins`、R 中 `emmeans` 包的 `emmeans()`。

**什么时候必须用 LS-means？（两大核心场景）**
1. **数据不平衡（Unbalanced design）**：效应之间不再正交、有了夹角，其他组的信息会通过模型投影影响到当前组，靠眼睛和简单平均算不出来，必须交给最小二乘模型预测；
2. **存在协变量（Covariates / 协方差分析 ANCOVA）**：老师举了个生活化的例子——想比较男性与女性的工资差异（分类因子），但“工作年限”虽然不是你关心的主变量，却客观影响工资，必须放进模型作为**协变量**控制。一旦协变量进模型，各组边际均值也必须基于模型预测出来（LS-means）。

---

### 3.2 平衡 vs 不平衡：精读 `emmeans` 输出与课堂 Exercise（p35–38）

#### （1）平衡设计下的对比与老师现场追问（p35）

在原始平衡数据 `a` 上，分别拟合单因子模型 `fit <- lm(sales ~ 0 + height, a)` 与双因子可加模型 `fit1 <- lm(sales ~ height + width, a)`，调用 `emmeans(..., ~ height)`：

![p35 平衡设计下 One-way 与 Two-way 模型的 emmeans 输出对比](assets/lec14/Lec14-p35-balanced-emmeans-full.png)

- 两个模型的 `emmean` 完全一致（`44, 67, 42`），恰好等于普通算术平均——**平衡设计下各因子正交，无需操心 LS-means**。
- **老师现场考题**：既然点估计完全一样，为什么 `fit` 的 `SE = 1.65`，而 `fit1` 的 `SE = 1.64`？这是真的不一样，还是舍入误差？
  - **答案：是真的不一样！** 两者虽然公式都是 $\text{SE}=\sqrt{\text{MSE}/4}$，但两模型的自由度不同（`df = 9` vs `df = 8`）、误差均方 $\text{MSE}$ 不同（单因子 $10.89$ vs 双因子可加 $10.75$），所以 $\text{SE}$ 确实不同。

#### （2）不平衡设计：删去第 1 行 `a[-1,]` 后为何变成 `42.5`？（p36–37）

删去第 1 条观测（`sales=47, height=1, width=1`）人为制造不平衡设计 `a[-1,]`（此时 `(h1, w1)` 仅剩 `43`，`(h1, w2)` 为 `46, 40`）：

![p36 不平衡设计下 fit2（单因子）与 fit3（可加双因子）的 emmeans 差异](assets/lec14/Lec14-p36-unbalanced-emmeans-full.png)

- 单因子 `fit2 <- lm(sales ~ 0 + height, a[-1,])`：`height=1` 的均值是 $(43+46+40)/3 = \mathbf{43}$。
- 双因子可加模型 `fit3 <- lm(sales ~ height + width, a[-1,])`：`emmeans(fit3, ~ height)` 却给出 `height=1` 为 **`42.5`**！这是怎么算出来的？

看 `summary(fit3)`（p37）：模型拟合出的系数为 `(Intercept)=41.0`、`height2=24.5`、`height3=-0.5`、`width2=3.0`。因为不平衡后 `height` 与 `width` 不再正交，`width2` 的 `+3.0` 效应吸收了所有高度组的信息，于是模型对 `height=1` 两个单元格给出的**预测均值**分别是：
- `(h1, w1)`：$\hat\mu_{11} = 41.0$；
- `(h1, w2)`：$\hat\mu_{12} = 41.0 + 3.0 = 44.0$。

对这两个**模型预测出的单元格均值**取等权平均：$(41 + 44)/2 = \mathbf{42.5}$！这正是它叫 **Predicted Means / Model-based Means** 的全部秘密（注：课件 p38 用 `predict(fit3)[1:3]` 演示了前 3 条数据的预测值分别为 `41, 44, 44`，意在说明每格拟合值是 `41` 与 `44`，而 `emmeans` 是在单元格层面等权平均 $(41+44)/2=42.5$，并非把三条观测 `41, 44, 44` 直接平均）。

![p37 fit3 的系数输出与 6 个单元格的模型预测均值表](assets/lec14/Lec14-p37-emmeans-detail-full.png)

![p38 Predicted Means 的由来与含交互项模型 fit4 的课堂练习](assets/lec14/Lec14-p38-predicted-means-ex-full.png)

#### （3）课堂 Exercise 完整解答（p38，`fit4 <- lm(sales ~ height * width, a[-1,])`）

> **练习题**：解释删去首行后拟合含交互项模型 `fit4 <- lm(sales ~ height * width, a[-1,])`，为何 `emmeans(fit4, ~ height)` 输出 `emmean = 43, 67, 42`、`df = 5`、`SE = 2.01, 1.64, 1.64`，并附带 `NOTE` 警告？

1. **为何 `height=1` 的 `emmean` 变回了 `43`？**
   加入交互项后，`fit4` 等价于饱和的单元格均值模型，每个单元格的拟合值就是该格样本均值：`(h1, w1)` 仅剩 `43` $\implies \hat\mu_{11}=43$；`(h1, w2)` 为 `46, 40` $\implies \hat\mu_{12}=43$。等权平均 $(43+43)/2 = \mathbf{43}$。同理 `height=2` 为 $(65+69)/2=\mathbf{67}$，`height=3` 为 $(40+44)/2=\mathbf{42}$。（数值上与 `fit2` 巧合相同，但原因完全不同：`fit2` 是原始三数平均，`fit4` 是两格预测值的等权平均。）
2. **为何 `df = 5`？** 删首行后 $n_T=11$，含交互项模型占 $ab=6$ 个参数，故 $df_E = 11 - 6 = \mathbf{5}$。
3. **为何 `SE` 分别是 `2.01, 1.64, 1.64`？** 残差平方和 $SSE = 0+18+18+8+2+8 = 54$，$MSE = 54/5 = 10.8$。由于 $\widehat{\text{emmean}}_i = \frac{1}{2}(\bar Y_{i1\cdot}+\bar Y_{i2\cdot})$，其标准误为 $\sqrt{\frac{1}{4}MSE\left(\frac{1}{n_{i1}}+\frac{1}{n_{i2}}\right)}$：
   - `height = 1`（$n_{11}=1, n_{12}=2$）：$\sqrt{\frac{1}{4}\times 10.8 \times (1 + \frac{1}{2})} = \sqrt{4.05} \approx \mathbf{2.01}$；
   - `height = 2, 3`（$n_{i1}=2, n_{i2}=2$）：$\sqrt{\frac{1}{4}\times 10.8 \times (\frac{1}{2} + \frac{1}{2})} = \sqrt{2.7} \approx \mathbf{1.64}$。
4. **为何贴心弹出 `NOTE: Results may be misleading due to involvement in interactions`？** 因为 `fit4` 里包含 `height:width` 交互项！若交互项显著，把 `width` 平均掉来比较 `height` 主效应可能会误导，必须先检验交互效应是否显著。

![补充示意图：不平衡设计下简单平均 vs LS-means 及 Bakery 删首行三种模型对比](assets/lec14/Lec14-supp-unbalanced-lsm.png)

---

### 3.3 面包店案例收尾：Tukey's HSD 多重比较（p39）

回到原始平衡的面包店数据，已经确认交互和宽度都不显著、仅高度显著，直接跑全两两比较 **Tukey's HSD** 找出哪层货架卖得最好：

```r
mod <- aov(sales ~ height + width, data = a)
TukeyHSD(mod, "height")

# 若为不平衡设计，不能直接用 TukeyHSD()，应改用 emmeans：
library(emmeans)
emmeans(mod, pairwise ~ height, adjust = "tukey")
```

![p39 面包店数据的 Tukey HSD 多重比较输出](assets/lec14/Lec14-p39-tukey-hsd-full.png)

- **结论**：`2-1`（差值 `+23`，调整 $p=0.0000236$）与 `3-2`（差值 `-25`，调整 $p=0.0000126$）均极显著，而 `3-1`（差值 `-2`，$p=0.677$）无显著差异 $\implies$ **放在中层货架（height=2）销量显著最高，顶层与底层没有区别**，正好印证了开头的超市货架摆放规律！
- **老师再次敲黑板（R 踩坑）**：`TukeyHSD()` **只接受 `aov()` 对象，千万别传 `lm()`**！且在不平衡设计下，Tukey's HSD 和 Fisher's LSD 都非常敏感，务必改用 `emmeans(mod, pairwise ~ height, adjust = 'tukey')`。

---

## 4. ANOVA 模型诊断：图形、正式检验与假设优先级（p43–58）

### 4.1 残差定义与 INE 三假设的“重要性 vs 可检验性”排序（p43–44，结合 p49–50）

把回归诊断平移到 ANOVA（以单因子为例）：拟合值就是各组样本均值 $\hat Y_{ij}=\bar Y_{i\cdot}$，残差是观测值与组均值之差 $e_{ij}=Y_{ij}-\bar Y_{i\cdot}$。ANOVA 没有线性假设 L，诊断聚焦于 **I（独立性）、N（正态性）、E（同方差）与 Outlier**。

老师把 **INE 三条假设的实战层级** 排得清清楚楚：

1. **I（独立性）—— 最重要，却最难检验**：
   - 一旦违背独立性，后续所有 $F$ 检验、$p$ 值和置信区间都是**空中楼阁、自娱自乐**；
   - 检验需要数据收集的时间/顺序信息，画**序列图（Sequence plot，p50）**：若邻近残差倾向同号（正自相关）或交替异号（负自相关），只要能“说得出规律（pattern）”就有问题；必须杂乱无章才算通过。
   - 老师把独立性比作空气：平时容易忽略，缺了却会影响整个分析。如果没有记录采样顺序，就无法回头画顺序图。要先问数据是怎样收集的，不能单凭残差图没有明显规律就断定观测独立。

![p50 非独立性诊断：正自相关与负自相关的残差序列图模式](assets/lec14/Lec14-p50-nonindependence-full.png)

2. **E（同方差）—— 实操中第一优先检验！**
   - ANOVA 及其多重比较（尤其不平衡时）对方差齐性相当敏感，下文详述图形与正式检验。

3. **N（正态性）—— 三者中最无足轻重（最稳健）**：
   - 用残差 Q-Q 图（Normal Probability Plot）检查；
   - **为何最不重要？** ① 大样本下，ANOVA 本质是比较各组均值，**中心极限定理（CLT）**会默默帮忙，因此绝大多数 ANOVA 程序对轻度偏离正态都非常稳健（robust）；② 极小样本（比如每组仅 2–3 个点）根本看不出也无从谈正态性，真担心假设不如直接换非参数方法。
   - **隐藏联动陷阱（p49）**：如果数据存在**异方差**（常由 outlier 引起），拿普通残差画 Q-Q 图往往会**“误报”非正态**！正确顺序是先通过变换把方差拉齐，再重新检查正态性。

---

### 4.2 案例实操：防锈剂实验与 `plot(fit1)` 四张诊断图精读（p45–51）

**防锈剂实验（Rust Inhibitor Example，KNNL p.777，`CH17TA02.txt`）**：金属件不涂防锈剂容易生锈，实验比较 $r=4$ 个品牌防锈剂的效果指标 `eff`，每品牌 $n=10$ 个样本（平衡设计，$n_T=40$）。

![课堂实景页：防锈剂示例与金属件生锈对比图](assets/lec14/Lec14-video-01h38m25s-rust-photo.jpg)

![p46 防锈剂数据的箱线图 EDA：组均值差异大、箱体宽度相近](assets/lec14/Lec14-p46-rust-eda-full.png)

箱线图（p46）显示 4 组均值差异巨大，各组箱体宽度大体相当（同方差不错）、无明显极端离群值；拟合 `fit1 <- aov(eff ~ brand, data = a1)` 并运行 `summary(fit1)`，得 $F(3,36)=866.1,\ p<2\times 10^{-16}$。
- **R 实操辨析（`aov()` vs `lm()`）**：对 `aov()` 对象调用 `summary(fit1)` **直接输出 ANOVA 表**（因为在 ANOVA 里我们关心的是各组均值一不一样，而非具体拟合值/回归系数），而对 `lm()` 对象调用 `summary()` 输出的是回归系数表、看方差分析表需另调 `anova()`；不过做残差诊断时，**`plot(fit1)` 在 `lm()` 与 `aov()` 模型间完全通用**，同样一次画出四张经典诊断图（`par(mfrow=c(2,2)); plot(fit1)`，p48）：

![p48 防锈剂模型的四张诊断图 plot(fit1)](assets/lec14/Lec14-p48-diagnosis-plots-full.png)

- **图 1（Residuals vs Fitted）**：在回归里主要查线性关系 L，在 ANOVA 里**没太大价值**；
- **图 2（Normal Q-Q）**：查正态性。点大致沿虚线分布就很好——老师幽默提醒：**别指望严丝合缝贴成一条直线，真那样倒像数据造假了**；
- **图 3（Scale-Location）**：查同方差。红线几乎水平即很理想（局部小幅上下起伏别抬杠；真正的异方差是一路单调向上或向下的**扇形结构**）；
- **图 4（Constant Leverage: Residuals vs Factor Levels）**：纵轴顺带看有无极端标准化残差（outlier）；横轴揭示了 ANOVA 的一个特别性质——**每个观测的杠杆值恒为 $h_{ii}=1/n_i$**（证明见[补充推导](补充推导/P14_推导与查阅.md)）。在平衡设计下所有点的杠杆值完全相同（$1/n$），谁也不比谁更具杠杆优势！

---

### 4.3 方差齐性的正式检验：Hartley + Modified Levene 两步法（p52–58）

除了看图，还可以做正式假设检验（p52–53）：
- **正态性正式检验**：Shapiro-Wilk、Anderson-Darling、Kolmogorov-Smirnov（非参）。
- **同方差正式检验（$H_0: \sigma_1=\sigma_2=\dots=\sigma_r$ vs $H_1: \text{不全相等}$）**（衔接第 12 讲 WLS：ANOVA 天然分好组且每组有重复，直接能算各组样本方差 $s_i^2$，正好对应第 12 讲 WLS 的 **Case 3(a)** 分组估方差思路）：
  1. **Bartlett 检验**：本质是**似然比检验（LRT）**加卡方近似修正；缺点是**对正态性假设过于敏感**——被拒绝时可能只是数据非正态而非真的异方差，故不作首选。
  2. **Levene 检验 vs Modified Levene（Brown-Forsythe）**：把方差的平方尺度降回一阶绝对偏差 $Z_{ij}=|Y_{ij}-\text{center}_i|$，再对 $Z_{ij}$ 跑 ANOVA。原版 Levene 减组均值 $\bar Y_{i\cdot}$，而 **Modified Levene 减组中位数 $\tilde Y_{i\cdot}$**，面对离群值时稳健得多！**在 R 里调用 `car::leveneTest()` 时，默认参数就是 `center = median`（即自动执行更稳健的 Modified Levene）**。
  3. **Hartley 检验（Quick and Dirty）**：直接计算各组样本方差的最大值与最小值之比：

     $$
     H^* \triangleq \frac{\max(s_i^2)}{\min(s_i^2)} \overset{H_0}{\sim} H(r,\,n-1) \quad (\text{平衡设计 } n_i=n).
     $$

     实践中通常不查分布表，直接用经验法则：**$H^* > 2$ 就存疑**（若 $>10$ 则异方差非常显著）。需要注意的是，**Hartley 检验与 Bartlett 一样也较依赖正态性假设**——不通过时可能是非正态或离群值作祟，未必真的是异方差，因此不能单靠 Hartley 下最终定论。

**助焊剂实验（Solder Flux Example，p54–57，KNNL p.783，`CH18TA02.txt`）**：焊接电路板不用助焊剂焊点丑且不牢，实验比较 $r=5$ 种助焊剂的拉断强度 `strength`，每种 $n=8$ 个焊点（$n_T=40$）。

![课堂实景页：助焊剂示例与焊点对比图](assets/lec14/Lec14-video-01h52m26s-solder-photo.jpg)

![p55 助焊剂数据的散点图与箱线图：第 3 组箱体极长、第 4/5 组极短](assets/lec14/Lec14-p55-solder-eda-full.png)

看箱线图（p55）：各组大体还算对称（无明显偏态与极端 outlier），但第 3 组箱体极长、第 4、5 组极短——典型**单纯异方差**！

![p56 car::leveneTest 输出（默认 center = median 即 Modified Levene）](assets/lec14/Lec14-p56-levene-test-full.png)

![p57 Hartley 检验：最大方差 6.183 除以最小方差 0.592 得 10.44](assets/lec14/Lec14-p57-hartley-test-full.png)

!!! tip "老师亲授的同方差诊断实战顺序（把 PPT 两页顺序反过来用！）"
    1. **第一步先算 Hartley（快速探索）**：比较 $\max(s_i^2)/\min(s_i^2)$。若 $\le 2$，直接放行过关；若 $>2$（哪怕算到 3、4、5 甚至像本例的 $10.44$），别急着拍板——
    2. **第二步再跑 Modified Levene（稳健定锤）**：正因 Hartley 同样对非正态/离群值敏感，须用稳健的 `car::leveneTest()` 兜底检验。如果 Levene 不拒绝，仍可认为异方差不显著而放心继续；如果像本例那样显著拒绝（$F(4,35)=2.9358,\ p=0.03414$），就确认存在异方差，转入补救！

**来自《实验设计》的黄金忠告（Notes from DOE，p58）**：
- 各组样本量相等时，**ANOVA 整体 $F$ 检验和 Scheffé 多重比较**对轻度异方差通常比较稳健。
- 其他两两比较方法（Tukey's HSD、Fisher's LSD 等）对异方差非常敏感，同样应尽量采用平衡设计把影响降到最低；
- 各组样本量不等时，要格外留意方差差异，尤其是样本量小的组恰好波动很大时。

---

## 5. ANOVA 的补救措施（p59–66）

诊断出问题后千万别一上来就盲目删离群值（p59）：删除离群值既未必有效（删完一个可能又冒出新离群值），也未必合理（可能错杀最有信息量的观测）。

![p59 补救总览与离群值反思（《离群值谋杀指南》）](assets/lec14/Lec14-p59-remedies-outlier-full.png)

看图中那个孤零零的点。它可能是记录错误，也可能正好告诉我们某一组的变化规律不同。先查清原因，再决定怎样处理。回到助焊剂例子，第 3 组是**整组都散得更开**，删掉其中一个点并不能解决组间方差不同的问题。

![补充示意图：ANOVA 模型假设诊断（INE 优先级）与三大补救措施决策路线](assets/lec14/Lec14-supp-diagnostics-remedies-flow.png)

### 5.1 补救一：加权 ANOVA（Weighted ANOVA，p60–62）

助焊剂例子的主要问题是各组方差不同，这时可以用**加权 ANOVA**。

老师让大家回想第 12 讲，血压数据里每个年龄未必都有足够多的人，所以要估计方差怎样随年龄变化。助焊剂实验已经分好组，每种都有 8 个焊点，可以直接用这 8 个观测算出组内方差 $s_i^2$。同一组的 8 行都用权重 $1/s_i^2$，波动越大的组，权重越小。

```r
library(plyr)
a2 <- ddply(a1, ~type, summarise,
            freq = length(strength), mean = mean(strength), s2 = var(strength))
a2$wt <- 1 / a2$s2
a3 <- merge(a1, a2, by = "type")
weightedfit <- lm(strength ~ type, data = a3, weights = wt)
anova(weightedfit)
```

![p62 助焊剂数据的加权 ANOVA 输出：注意 Residuals Mean Sq = 1.000](assets/lec14/Lec14-p62-weighted-anova-full.png)

先读 `type` 行。加权后 $F=81.053$，$p<2.2\times10^{-16}$，仍有证据说明五种助焊剂的平均拉断强度不全相同。

再看 `Residuals` 行。为什么残差均方刚好是 1？每组 8 个焊点，组内残差平方和是 $7s_i^2$，乘上本组权重 $1/s_i^2$ 后就剩 7。五组一共 35，恰好等于残差自由度，所以 $35/35=1$。这个结果取决于本例的加权方式。

---

### 5.2 补救二：响应变量变换（Box-Cox Transformation，p63–65）

- **适用病症**：**异方差与非正态同时崩坏**，通常由极端离群值或严重偏态引起。
- **引例：计算机故障间隔时间（Computer Failures Example，KNNL p.790，`CH18TA05.txt`）**：比较 3 个地点（`location`）的计算机故障时间间隔 `time`，每地 5 次记录（$n_T=15$）。散点图（p64）一眼看到地点 3 有一个高达 `342.81` 的极端点，既把分布拽成严重右偏（破坏正态性），又把地点 3 的方差撑大数倍（破坏同方差）。

![p64 计算机故障时间散点图：地点 3 极端值同时导致右偏与异方差](assets/lec14/Lec14-p64-failures-scatter-full.png)

调用 `MASS::boxcox()` 寻找最优幂变换参数 $\lambda$（p65）：

```r
library(MASS)
loglike <- boxcox(time ~ as.factor(location), data = a3, lambda = seq(-2, 2, by = 0.2))
lambda <- loglike$x[which.max(loglike$y)]   # Best lambda ≈ 0.101（注：课件原码误写 bc$y，应为 loglike$y）
```

![p65 Box-Cox 似然曲线与变换后方差齐整的散点图](assets/lec14/Lec14-p65-boxcox-full.png)

- **读 Box-Cox 95% 置信区间两步法**：
  1. **第一看 `1` 在不在区间里**：若 `1` 在区间里说明不必变换；本例 `1` 远在区间外，必须变换。
  2. **第二看 `0`（或其他简洁数值）在不在区间里**：虽然极大似然最优 $\hat\lambda=0.101$，但 `0` 稳稳落在 95% CI 内，直接选 $\lambda=0$ 即 **$\log$ 变换**，简洁且解释清晰。变换后的散点图各组散布幅度立刻齐整，可以合法继续跑 ANOVA！
- **小妥协提醒**：取对数后比较的是对数尺度的均值，反变换回原尺度对应**几何平均**而非算术平均，解释上略有变化，但至少保证了统计推断的合法性。

---

### 5.3 补救三：非参数方法（Kruskal–Wallis 秩和检验，p66）

- **适用病症**：对正态性和同方差都毫无信心，尤其是**样本量很小**（每组只有 2–5 个点，连分布长啥样都看不出来）。
- **核心原理**：不依赖误差项的具体分布假设，只需各总体为连续分布且仅位置（location）不同。既然担心极端值把均值和方差带偏，干脆**抛弃原始数值、把全体观测从小到大排成秩次（rank）**——再夸张的离群值也只是排在最后一名，尺度悬殊被彻底抹平——再用秩次做类似 ANOVA 的组间/组内变异比较，就是 **Kruskal–Wallis 检验**（单因子 ANOVA 的非参数对应版本）。

回到第 4.2 节的防锈剂数据 `a1`，用秩比较四个品牌的防锈效果。

```r
kruskal.test(eff ~ brand, data = a1)
# Kruskal-Wallis chi-squared = 33.704, df = 3, p-value = 2.288e-07
```

![p66 防锈剂数据的 Kruskal-Wallis 非参数检验输出](assets/lec14/Lec14-p66-kruskal-wallis-full.png)

秩检验是这一节的延伸内容。复习时记住，加权 ANOVA 处理的是各组方差不同的问题。

---

## 6. 本讲回顾与期末收官（p68–76）

!!! abstract "第 14 讲主线与期末速览"
    - **双因子方差分析复习重点**：
      - 平衡设计下，A、B 和 AB 三个效应正交。若每格只有一个观测，含交互项的完整模型就没有剩余自由度估计 $\sigma^2$。
      - **交互效应先于主效应**：交互不显著才直接解释主效应；交互显著时主效应虽可能显著但未必有意义，必须固定另一因子水平看简单效应。
      - **四种 ANOVA 模型都要会写 $X$ 与 $\beta$**：One-way / Two-way × Cell Means / Factor Effects；双因子因子效应模型交互项有 $a+b-1$ 个独立约束、自由度 $(a-1)(b-1)$，总模型自由度 $ab-1$，误差自由度 $ab(n-1)$；会读 R 系数表加回单元格均值，会数单因子（9）/ 可加双因子（8）/ 含交互双因子（6）的 SSE 自由度。
    - **诊断与补救**：
      - 结合观测顺序判断独立性，用残差图比较各组散布，用 QQ 图检查正态性。单纯异方差可用加权 ANOVA；加权本身不能解决观测相关或保证误差正态。
    - **课堂延伸**：
      - **LS-means（`emmeans`）**：用于不平衡设计与含协变量（ANCOVA）场景，体现“单元格平等”，按模型预测单元格均值再等权平均。

| 常见问题 / 考点 | 要看什么 / 怎么答 | 本讲例子与提醒 |
|---|---|---|
| Two-way 为何先假设平衡设计 | 每格样本量相同，A、B、AB 三个效应正交 | 不平衡时，注意区分按观测数加权和按格等权 |
| 存在交互时主效应怎么解释 | 先看交互；交互显著则主效应可能误导，须固定另一因子水平分线讨论 | p16 *Main effects are significant, but not meaningful* |
| 交互项约束数与自由度 | 独立约束 $a+b-1$（别写 $i,j$）；自由度 $(a-1)(b-1)$（交叉乘积） | p23 课堂题；p34 SSE 自由度题答案 `9, 8, 6` |
| 不平衡设计算均值选哪张表 | 选 Table 2（LS-means），遵循“单元格平等”而非“数据平等” | p32 课堂题；`a[-1,]` 可加模型得 `42.5`、含交互得 `43` |
| 同方差检验怎么配合用 | 先算 Hartley（$H^*>2$ 存疑），再用 Modified Levene（中位数中心）定结论 | 助焊剂例 $H^*=10.44$，$p=0.03414$；`leveneTest` 默认中位数 |
| 三种补救各自适用什么病症 | 纯异方差 $\to$ Weighted ANOVA；异方差+偏态/离群 $\to$ Box-Cox；小样本/无把握 $\to$ Kruskal–Wallis | 助焊剂例按 $1/s_i^2$ 加权，残差均方为 `1.000`；Box-Cox 先看 `1` 再看 `0` |

!!! quote "结课时间胶囊（课堂收官寄语）"
    最后一节课尾声，周老师借斯皮尔伯格的话改写了属于这间教室的“周老师版”：
    *“Every course is really a time capsule. When you finish a course and you say goodbye to your students/teacher, you've buried a piece of your life right there in that classroom, you know, and that's going to stay there forever.”*（致最棒的我们）

    还有两句送给所有同学的话：**“往前走：走得慢也好，步子小也好，往前走就好”**，以及小猕猴 Punch 与宜家红猩猩的那句 ***“No goodbyes. Just hugs. Sometimes, family is who we find along the way.”***

![每一门课程都是一个时间胶囊](assets/lec14/Lec14-video-14-2-00h29m32s-time-capsule.jpg)

![No goodbyes. Just hugs.](assets/lec14/Lec14-video-14-2-00h31m20s-punch-hugs.jpg)

完整推导（双因子两种模型的矩阵 $X$/$\beta$ 构造、交互约束秩亏证明、正交平方和分解与 EMS、不平衡设计 `fit3`/`fit4` 的 `emmeans` 与 SE 精确复算、ANOVA 杠杆值 $h_{ii}=1/n_i$ 证明、加权 ANOVA $MSE_w=1$ 证明及 Kruskal–Wallis 统计量）见[补充推导](补充推导/P14_推导与查阅.md)。
