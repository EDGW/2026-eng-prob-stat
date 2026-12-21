---
title: 6-样本估计
category:
    - 概率论
    - 数学
icon: book
---

# 样本估计

## 点估计

### 矩估计

设总体 $X$ 的概率密度 $f(x;\theta_1,\ldots,\theta_m)$ 含有 $m$ 个未知参数 $\theta_1,\ldots,\theta_m$.记 $X$ 的 $k$ 阶总体原点矩为 $\alpha_k=E(X^k)$，则 $\alpha_1,\ldots,\alpha_m$ 是 $\theta_1,\ldots,\theta_m$ 的函数，记作

$$\begin{aligned}
\vec{\alpha}&=\mathbf{Q}(\vec{\theta}),\\
\alpha_k&=q_k(\theta_1,\ldots,\theta_m),\qquad k=1,\ldots,m.
\end{aligned}$$

若能解出逆变换 $\mathbf{H}=\mathbf{Q}^{-1}$，有

$$\begin{aligned}
\vec{\theta}&=\mathbf{H}(\vec{\alpha}),\\
\theta_k&=h_k(\alpha_1,\ldots,\alpha_m),\qquad k=1,\ldots,m.
\end{aligned}$$

::: important 矩估计

若有来自 $X$ 的样本 $X_1,\ldots,X_n$，其样本原点矩为 $A_1,\ldots,A_m$.以样本矩代替总体矩，得

$$\boxed{\begin{aligned}
\widehat{\vec{\theta}}&=\mathbf{H}(\vec A),\\
\hat\theta_k&=h_k(A_1,\ldots,A_m),\qquad k=1,\ldots,m.
\end{aligned}}$$

称为 **矩估计**.

:::

**均值、方差的矩估计**

$$\begin{cases}
\alpha_1=\mu,\\
\alpha_2=\mu^2+\sigma^2
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\mu=\alpha_1,\\
\sigma^2=\alpha_2-\alpha_1^2.
\end{cases}$$

因此

$$\boxed{\begin{cases}
\hat\mu=A_1=\bar X,\\
\widehat{\sigma^2}=A_2-A_1^2=\dfrac1n\displaystyle\sum_{i=1}^n(X_i-\bar X)^2=S^{*2}.
\end{cases}}$$

**方差的矩估计不是经过贝塞尔校正的样本方差 $S^2$，而是二阶样本中心矩 $S^{*2}$.期望等于总体方差的是 $S^2$.**

**当低阶矩不能解出未知参数时，可改用存在的高阶矩，直到能解出 $\vec{\theta}$.**

::: info 例题（2026 深圳·八（1））

设 $X_1,\ldots,X_n$ 为简单随机样本，总体密度为

$$f(x;\theta)=\begin{cases}
\theta^2x^{-3}\exp\left(-\dfrac\theta x\right),&x>0,\\
0,&x\le0,
\end{cases}\qquad \theta>0.$$

求 $\theta$ 的矩估计.

令 $t=\dfrac\theta x$，则

$$E(X)=\int_0^\infty\theta^2x^{-2}\exp\left(-\dfrac\theta x\right)\,\mathrm dx
=\theta\int_0^\infty e^{-t}\,\mathrm dt=\theta.$$

以样本均值代替总体均值，得 $\boxed{\hat\theta_{\text{矩}}=\bar X}$.

:::

### 最大似然估计、对数法

设 $X_1,\ldots,X_n$ 是来自总体 $X$ 的简单随机样本，观测到的样本值为 $x_1,\ldots,x_n$.记参数向量为 $\vec{\theta}=(\theta_1,\ldots,\theta_m)$，参数空间为 $\Theta$.

::: important 最大似然估计

定义 **似然函数**

$$\boxed{L(\vec{\theta})=L(\theta_1,\ldots,\theta_m)=\begin{cases}
\displaystyle\prod_{i=1}^n f(x_i;\vec{\theta}),&\text{连续型},\\
\displaystyle\prod_{i=1}^n P(X_i=x_i;\vec{\theta}),&\text{离散型}.
\end{cases}}$$

寻找 $\theta_1,\ldots,\theta_m$ 使 $L$ 最大，以解释 $x_1,\ldots,x_n$ 的出现，即

$$\boxed{\widehat{\vec{\theta}}\in\operatorname*{arg\,max}_{\vec{\theta}\in\Theta}L(\vec{\theta})}.$$

若最大值在参数空间的内部取得，且 $L$ 在该处可微，则最大似然估计满足

$$\boxed{\left.\dfrac{\partial L(\vec{\theta})}{\partial\theta_j}\right|_{\vec{\theta}=\widehat{\vec{\theta}}}=0,\qquad j\in\{1,2,\ldots,m\}}.$$

这是必要条件，需要校验解出的值.

**对数法.** 因为 $\ln x$ 在 $(0,+\infty)$ 上单调递增，所以当 $L(\vec{\theta})>0$ 时，可以改为最大化 $\ln L(\vec{\theta})$.连续型总体在可微的内部极大点满足

$$\boxed{\dfrac{\partial\ln L(\vec{\theta})}{\partial\theta_j}
=\dfrac{\partial}{\partial\theta_j}\sum_{i=1}^n\ln f(x_i;\vec{\theta})=0,\qquad j\in\{1,2,\ldots,m\}}.$$

用对数似然可以简化计算.离散型总体同理，将密度换成相应的概率.

:::

**当样本值不全相同时，正态分布的最大似然估计也是**

$$\boxed{\begin{cases}
\hat\mu=\bar X,\\
\widehat{\sigma^2}=S^{*2}.
\end{cases}}$$

**其他分布的矩估计与最大似然估计不一定相同.**

#### 最大似然估计的性质

1. $\hat\theta$ 可以不唯一：当似然函数在多个参数值处取得最大值时，这些参数值都是最大似然估计.
2. $\hat\theta$ 可以不存在：例如 $L(\theta)$ 无上界，或其上确界未在参数空间内取到.
3. 不变性定理

::: important 不变性定理（不在教材内）

求 $g(\theta)$ 的最大似然估计，只需求出 $\theta$ 的最大似然估计 $\hat\theta$，再代入即可：

$$\boxed{\widehat{g(\theta)}=g(\hat\theta)}.$$

**矩估计若选用不同的矩方程，直接估计与代入变换的结果不一定相同；对无偏估计作非线性变换，也不保证仍无偏.**

:::

::: info 例题

对于泊松分布 $P(\lambda)$，有样本值 $\vec x=(0,0,3)$，则 $A_1=\bar x=1$、$A_2=3$.求 $\eta=\lambda^2+\lambda$ 的矩估计和最大似然估计.

**矩估计.** 由于 $E(X)=D(X)=\lambda$，所以

$$E(X^2)=D(X)+[E(X)]^2=\lambda+\lambda^2=\eta.$$

用二阶样本原点矩代替二阶总体原点矩，得到 $\boxed{\hat\eta_{\text{矩}}=A_2=3}$.

**最大似然估计.** 这组样本的似然函数为

$$L(\lambda)=e^{-\lambda}e^{-\lambda}\dfrac{\lambda^3}{3!}e^{-\lambda}
=\dfrac{\lambda^3}{3!}e^{-3\lambda}.$$

当 $\lambda>0$ 时，$\ln L(\lambda)=3\ln\lambda-3\lambda-\ln(3!)$，故

$$\dfrac{\mathrm d\ln L(\lambda)}{\mathrm d\lambda}=\dfrac3\lambda-3.$$

导数在 $\lambda=1$ 左侧为正、右侧为负，所以 $\hat\lambda=1$.由不变性定理，

$$\boxed{\hat\eta_{\text{最大似然}}=\hat\lambda^2+\hat\lambda=2}.$$

若矩估计改用一阶矩方程，也可以先得 $\hat\lambda=A_1$，再得到 $A_1^2+A_1=2$；这与本题直接使用二阶矩方程的方法不同.

:::

::: info 例题（2025 深圳·八（1））

设 $X_1,\ldots,X_n$ 为简单随机样本，总体在 $x>0$ 时的密度为 $f(x;\theta)=\dfrac{x}{\theta^2}\exp\left(-\dfrac{x}{\theta}\right)$，其余处为 $0$，其中 $\theta>0$.求 $\theta$ 的最大似然估计.

对数似然为

$$\ell(\theta)=\sum_{i=1}^n\ln x_i-2n\ln\theta-\dfrac{\sum_{i=1}^n x_i}{\theta},\qquad
\ell'(\theta)=\dfrac{\sum_{i=1}^n x_i-2n\theta}{\theta^2}.$$

导数在 $\dfrac{\bar x}{2}$ 左侧为正，右侧为负，故 $\boxed{\hat\theta=\dfrac{\bar X}{2}}$.

:::

::: info 例题（2026 深圳·八（2））

沿用 2026 深圳·八（1）的总体密度 $f(x;\theta)=\theta^2x^{-3}\exp\left(-\dfrac\theta x\right)$（$x>0$，其余处为 $0$，$\theta>0$），求 $\theta$ 的最大似然估计.

对数似然及其导数为

$$\begin{aligned}
\ell(\theta)&=2n\ln\theta-3\sum_{i=1}^n\ln x_i-\theta\sum_{i=1}^n\dfrac1{x_i},\\
\ell'(\theta)&=\dfrac{2n}\theta-\sum_{i=1}^n\dfrac1{x_i},\qquad
\ell''(\theta)=-\dfrac{2n}{\theta^2}<0.
\end{aligned}$$

对数似然严格凹，令一阶导数为 $0$ 即得唯一最大值点，故

$$\boxed{\hat\theta_{\text{最大似然}}=\dfrac{2n}{\displaystyle\sum_{i=1}^n\dfrac1{X_i}}}.$$

:::

### 估计量的评价标准

#### 无偏性

若对任意 $\theta\in\Theta$，都有

$$\boxed{E_\theta\bigl[\hat\theta(X_1,\ldots,X_n)\bigr]=\theta},$$

则称 $\hat\theta$ 是 $\theta$ 的 **无偏估计量**.

**方差的矩估计 $\widehat{\sigma^2}=S^{*2}$ 是有偏的，它在正态分布下也是方差的最大似然估计.** 当 $\sigma^2>0$ 时，

$$E\bigl(\widehat{\sigma^2}\bigr)=\dfrac{n-1}{n}D(X)\ne D(X).$$

::: info 例题（2025 深圳·八（2））

沿用第八题（1）的总体密度，判断 $\hat\theta=\dfrac{\bar X}{2}$ 是否为无偏估计量.

令 $u=\dfrac{x}{\theta}$，得

$$E(X)=\int_0^\infty \dfrac{x^2}{\theta^2}\exp\left(-\dfrac{x}{\theta}\right)\mathrm dx
=\theta\int_0^\infty u^2e^{-u}\,\mathrm du=2\theta.$$

因此 $\boxed{E(\hat\theta)=\dfrac12 E(\bar X)=\theta}$，为无偏估计量.

:::

::: info 例题（2026 深圳·一-3）

设 $X_1,\ldots,X_n$ 为简单随机样本，总体密度为

$$f(x;\theta)=\begin{cases}
\dfrac{2x}{3\theta^2},&\theta<x<2\theta,\\
0,&\text{其他},
\end{cases}\qquad \theta>0.$$

若 $\displaystyle c\sum_{i=1}^nX_i^2$ 是 $\theta^2$ 的无偏估计，求 $c$.

由

$$E(X^2)=\int_\theta^{2\theta}x^2\dfrac{2x}{3\theta^2}\,\mathrm dx
=\dfrac{5\theta^2}{2},$$

无偏性要求 $\displaystyle E\left(c\sum_{i=1}^nX_i^2\right)=\dfrac{5cn}{2}\theta^2=\theta^2$，故 $\boxed{c=\dfrac2{5n}}$.

:::

#### 有效性

::: important 有效性

若 $\hat\theta_1,\hat\theta_2$ 都是 $\theta$ 的 **无偏估计量**，且方差有限，对任意 $\theta\in\Theta$ 都有

$$\boxed{D_\theta(\hat\theta_1)\le D_\theta(\hat\theta_2)},$$

且等号不处处成立，则称 $\hat\theta_1$ 比 $\hat\theta_2$ 更有效.

**这里的方差是在参数真值为 $\theta$ 时反复抽样所得估计量的方差.** 对无偏估计量，有

$$D_\theta(\hat\theta)=E_\theta\bigl[(\hat\theta-E_\theta(\hat\theta))^2\bigr]
=E_\theta\bigl[(\hat\theta-\theta)^2\bigr].$$

:::

#### 相合性

::: important 相合性

若 $\hat\theta_n=\hat\theta_n(X_1,\ldots,X_n)$ 对任意 $\theta\in\Theta$ 都满足

$$\boxed{\lim_{n\to\infty}\hat\theta_n\overset{P}{=}\theta},$$

则称 $\hat\theta_n$ 是 **相合**（**一致**）的估计量.

:::


## 区间估计

本课程仅涉及正态分布的区间估计.

### 枢轴量法

若统计量 $L,U$ 对任意 $\theta\in\Theta$ 都满足

$$\boxed{P_\theta(L<\theta<U)=1-\alpha},\qquad 0<\alpha<1,$$

则称 $(L,U)$ 为 $\theta$ 的 **置信区间**，$1-\alpha$ 为 **置信水平**.重复抽样时，参数 $\theta$ 固定，区间随样本变化，覆盖 $\theta$ 的概率为 $1-\alpha$.

1. 构造 **枢轴量** $T=T(X_1,\ldots,X_n;\theta)$：含待估参数 $\theta$，不含其他未知参数，且分布已知、不依赖 $\theta$.
2. 取临界值 $c,d$，使 $P_\theta(c<T<d)=1-\alpha$.
3. 将 $c<T<d$ 解为 $L<\theta<U$.代入样本观测值即得具体的置信区间.

以下均取 **等尾区间**，两侧尾概率各为 $\beta=\dfrac{\alpha}{2}$.按 **上侧概率** 编号：$P_\theta(T>q_p)=p$.左临界值取 $q_{1-\beta}$，右临界值取 $q_\beta$：

$$P_\theta\left(q_{1-\beta}<T<q_\beta\right)=1-\alpha.$$

### 单个正态变量的区间估计

设 $X_1,\ldots,X_n$ 是来自 $N(\mu,\sigma^2)$ 的简单随机样本，$\bar X,S^2$ 分别为样本均值和样本方差，$S=\sqrt{S^2}$.下文用 $a\pm b$ 简记区间 $(a-b,a+b)$.

<!-- latex: bookmark=已知方差，估计均值 ——正态分布 -->
#### 已知 $\sigma^2$，估计 $\mu$ ——正态分布

::: important 标准化样本均值

样本均值的标准差为 $\dfrac{\sigma}{\sqrt n}$，所以

$$\boxed{\dfrac{\sqrt n(\bar X-\mu)}{\sigma}\sim N(0,1)}.$$

:::

取临界值 $\pm u_\beta$，解得

$$\boxed{\bar X\pm u_\beta\dfrac{\sigma}{\sqrt n}}.$$

<!-- latex: bookmark=估计方差 ——卡方分布 -->
#### 估计 $\sigma^2$ —— $\chi^2$ 分布

::: important 用离差平方和构造枢轴量

离差以样本均值为中心，少一个自由度.将离差平方和除以总体方差：

$$\boxed{\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2(n-1)}.$$

:::

取左临界值 $\chi^2_{1-\beta}(n-1)$、右临界值 $\chi^2_\beta(n-1)$.反解时取倒数，较大的分位数作下限的分母：

$$\boxed{\left(
\dfrac{(n-1)S^2}{\chi^2_\beta(n-1)},
\dfrac{(n-1)S^2}{\chi^2_{1-\beta}(n-1)}
\right)}.$$

<!-- latex: bookmark=未知方差，估计均值 —— t 分布 -->
#### 未知 $\sigma^2$，估计 $\mu$ —— $t$ 分布

::: important 用样本标准差消去 $\sigma$

记前两节的标准正态量为 $Z$、卡方量为 $V$.由 $\bar X$ 与 $S^2$ 独立，$Z$ 与 $V$ 独立，故

$$\boxed{\dfrac{Z}{\sqrt{\dfrac{V}{n-1}}}
=\dfrac{\sqrt n(\bar X-\mu)}{S}\sim t(n-1)}.$$

:::

取临界值 $\pm t_\beta(n-1)$，解得

$$\boxed{\bar X\pm t_\beta(n-1)\dfrac{S}{\sqrt n}}.$$

::: info 例题（2025 深圳·一-4）

设总体 $X\sim N(\mu,\sigma^2)$，$\sigma^2$ 未知，样本均值为 $9.5$.$\mu$ 的 $95\%$ 置信区间为 $(a,10.8)$，求 $a$.

$t$ 区间关于样本均值对称，故 $\boxed{a=2\cdot9.5-10.8=8.2}$.

:::

### 两个正态总体的区间估计

设两个简单随机样本相互独立，分别来自 $X\sim N(\mu_X,\sigma_X^2)$ 和 $Y\sim N(\mu_Y,\sigma_Y^2)$.样本容量为 $n_X,n_Y$，样本均值为 $\bar X,\bar Y$，样本方差为 $S_X^2,S_Y^2$.

<!-- latex: bookmark=方差相等但未知，估计均值差 —— t 分布 -->
#### 方差相等但未知，估计 $\mu_X-\mu_Y$ —— $t$ 分布

::: important 合并两组离差平方和

记共同方差为 $\sigma^2$.两组离差平方和相加，自由度也相加，得 $\nu=n_X+n_Y-2$.合并方差为

$$\boxed{S_w^2=\dfrac{(n_X-1)S_X^2+(n_Y-1)S_Y^2}{\nu},\qquad S_w=\sqrt{S_w^2}}.$$

$\dfrac{\nu S_w^2}{\sigma^2}\sim\chi^2(\nu)$，且与均值差独立.用 $S_w$ 代替均值差标准差中的 $\sigma$，得到

$$\boxed{\dfrac{(\bar X-\bar Y)-(\mu_X-\mu_Y)}
{S_w\sqrt{\dfrac1{n_X}+\dfrac1{n_Y}}}\sim t(\nu)}.$$

:::

取临界值 $\pm t_\beta(\nu)$，解得

$$\boxed{(\bar X-\bar Y)\pm t_\beta(\nu)\,S_w\sqrt{\dfrac1{n_X}+\dfrac1{n_Y}}}.$$

<!-- latex: bookmark=估计方差比 —— F 分布 -->
#### 估计 $\frac{\sigma_X^2}{\sigma_Y^2}$ —— $F$ 分布

::: important 用两组卡方量构造 $F$ 枢轴量

设 $\nu_X=n_X-1,\ \nu_Y=n_Y-1$.两组独立的卡方量各除以自由度，分别得到 $\dfrac{S_X^2}{\sigma_X^2}$ 和 $\dfrac{S_Y^2}{\sigma_Y^2}$.两者作比：

$$\boxed{\dfrac{S_X^2}{S_Y^2}\cdot\dfrac{\sigma_Y^2}{\sigma_X^2}\sim F(\nu_X,\nu_Y)}.$$

:::

取左临界值 $F_{1-\beta}(\nu_X,\nu_Y)$、右临界值 $F_\beta(\nu_X,\nu_Y)$，自由度均按分子、分母的顺序写.取倒数反解得

$$\boxed{\left(
\dfrac{S_X^2}{S_Y^2}\cdot\dfrac{1}{F_\beta(\nu_X,\nu_Y)},
\dfrac{S_X^2}{S_Y^2}\cdot\dfrac{1}{F_{1-\beta}(\nu_X,\nu_Y)}
\right)}.$$

若表中只列小尾概率，查左临界值时交换自由度并取倒数：$F_{1-\beta}(\nu_X,\nu_Y)=\dfrac{1}{F_\beta(\nu_Y,\nu_X)}$.