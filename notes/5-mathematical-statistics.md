---
title: 5-数理统计
category:
    - 概率论
    - 数学
icon: book
---

# 数理统计

## $\chi^2$ 分布

### 平方正态分布

设 $X\sim N(0,1)$，令 $\boxed{Y=X^2}$.它的概率密度为

$$f_1(x)=\begin{cases}
\dfrac1{\sqrt{2\pi x}}\exp\left(-\dfrac x2\right),&x>0,\\
0,&x\le0.
\end{cases}$$

其期望和方差为
$$\boxed{E(Y)=1,\quad D(Y)=2}.$$

> 推导：
>
> 当 $y>0$ 时，
>
> $$\begin{aligned}
> F_Y(y)=P(Y\le y)&=P(|X|\le\sqrt y)
> \\&=\int_{-\sqrt y}^{\sqrt y}\dfrac1{\sqrt{2\pi}}\exp\left(-\dfrac{x^2}{2}\right)\,\mathrm dx
> \\&=\varPhi(\sqrt y)-\varPhi(-\sqrt y).
> \end{aligned}$$
>
> 记标准正态分布的密度为 $\varphi$，则
>
> $$\begin{aligned}
> f_Y(y)=F_Y'(y)
> &=\varphi(\sqrt y)\dfrac1{2\sqrt y}+\varphi(-\sqrt y)\dfrac1{2\sqrt y}
> \\&=\dfrac1{\sqrt{2\pi y}}\exp\left(-\dfrac y2\right),\qquad y>0.
> \end{aligned}$$
>
> 由 $E(X)=0$、$D(X)=1$，有 $E(Y)=E(X^2)=1$.又因为 $\varphi'(x)=-x\varphi(x)$，分部积分得
>
> $$E(X^4)=\int_{\mathbb R}x^4\varphi(x)\,\mathrm dx
> =-\int_{\mathbb R}x^3\varphi'(x)\,\mathrm dx
> =3\int_{\mathbb R}x^2\varphi(x)\,\mathrm dx=3.$$
>
> 因此 $D(Y)=E(X^4)-[E(X^2)]^2=3-1=2$.

### 卡方分布的概率密度

::: important $\chi^2$ 分布的定义

若 $X_1,\ldots,X_n$ 相互独立，且各自服从 $N(0,1)$，令

$$\boxed{Y=\sum_{k=1}^n X_k^2},$$

则称 $Y$ 服从自由度为 $n$ 的 $\chi^2$ 分布，记作 $\boxed{Y\sim\chi^2(n)}$.当 $n=1$ 时，就是上一节的平方正态分布.

:::

::: important $\chi^2$ 分布的概率密度

$$\boxed{f(x)=\begin{cases}
\dfrac1{2^{n/2}\Gamma(n/2)}x^{n/2-1}\exp\left(-\dfrac x2\right),&x>0,\\
0,&x\le0.
\end{cases}}$$

:::

> **推导**
>
> 先求 $\chi^2(2)$ 的密度.由卷积公式，当 $x>0$ 时，
>
> $$\begin{aligned}
> f_2(x)=(f_1*f_1)(x)
> &=\int_{-\infty}^{+\infty}f_1(y)f_1(x-y)\,\mathrm dy
> =\int_0^x f_1(y)f_1(x-y)\,\mathrm dy
> \\&=\dfrac1{2\pi}\exp\left(-\dfrac x2\right)\int_0^x\dfrac{1}{\sqrt{y(x-y)}}\,\mathrm dy.
> \end{aligned}$$
>
> 其中
>
> $$\int_0^x\dfrac{1}{\sqrt{y(x-y)}}\,\mathrm dy
> =\dfrac1x\int_0^x\dfrac{1}{\sqrt{(y/x)(1-y/x)}}\,\mathrm dy.$$
>
> 记 $y/x=\sin^2\theta$，$0<\theta<\pi/2$，则 $\mathrm dy=2x\sin\theta\cos\theta\,\mathrm d\theta$，所以该积分为
>
> $$\int_0^{\pi/2}\dfrac{2\sin\theta\cos\theta}{\sin\theta\cos\theta}\,\mathrm d\theta=\pi.$$
>
> 因此 $f_2(x)=\dfrac12\exp\left(-\dfrac x2\right)$，$x>0$.
>
> 一般地，每次与 $\chi^2(1)$ 的密度卷积，作换元 $y=xu$，可见 $x$ 的幂次增加 $\dfrac12$，$\exp(-x/2)$ 保持不变.由归一化条件可得常数项 $C=\dfrac1{2^{n/2}\Gamma(n/2)}$.

![自由度为 1、4 和 20 的卡方密度曲线](./figures/chi-square-density.svg)

### 卡方分布的性质

由于 $E(X_k^2)=1$、$D(X_k^2)=2$，且各项独立，因此

::: important $\chi^2$ 分布的期望和方差

$$\boxed{E(Y)=n,\qquad D(Y)=2n}.$$

:::

::: important $\chi^2$ 分布的可加性

若 $X\sim\chi^2(n)$、$Y\sim\chi^2(m)$，且 $X,Y$ 独立，则

$$\boxed{X+Y\sim\chi^2(n+m)}.$$

:::

**众数**
$\chi^2$ 分布的众数为 $\boxed{\max\{n-2,0\}}$.当 $n\le2$ 时，$f(x)$ 在 $x>0$ 上严格递减，$0$ 是边界众数；当 $n=1$ 时，$f(x)$ 在 $x\downarrow0$ 时趋于无穷.

当 $x>0$ 时，

$$\begin{aligned}
f'(x)
&=C\left[\left(\dfrac n2-1\right)x^{n/2-2}\exp\left(-\dfrac x2\right)
+x^{n/2-1}\left(-\dfrac12\right)\exp\left(-\dfrac x2\right)\right]
\\&=C\exp\left(-\dfrac x2\right)x^{n/2-2}\left(\dfrac{n-2}{2}-\dfrac x2\right).
\end{aligned}$$

**分位数**
$\chi^2(n)$ 的上侧 $\alpha$ 分位数记作 $\boxed{\chi_\alpha^2(n)}$.

## $t$ 分布

### $t$ 分布的定义

::: important $t$ 分布的定义

若 $X\sim N(0,1)$、$Y\sim\chi^2(n)$，且 $X,Y$ 独立，则

$$\boxed{T=\dfrac X{\sqrt{Y/n}}},$$

服从自由度为 $n$ 的 $t$ 分布，或 Student 分布.

:::

::: important $t$ 分布的概率密度

$$\boxed{f(t)=\dfrac{\Gamma\left(\dfrac{n+1}{2}\right)}{\sqrt{n\pi}\,\Gamma\left(\dfrac n2\right)}
\left(1+\dfrac{t^2}{n}\right)^{-(n+1)/2}},\qquad t\in\mathbb R.$$

:::

![标准正态密度与自由度为 2、6 的 t 密度曲线](./figures/student-t-density.svg)


### $t$ 分布的性质

**当 $n\to\infty$ 时，$t(n)$ 依分布收敛于 $N(0,1)$**.

::: important $t$ 分布的期望和方差

当 $n>1$ 时，$\boxed{E(T)=0}$；当 $n=1$ 时，单侧积分发散，期望不存在.

当 $n>2$ 时，$\boxed{D(T)=\dfrac{n}{n-2}}$.

:::

其上侧 $\alpha$ 分位数记作 $t_\alpha(n)$.

::: info 例题（2026 深圳·一-5）

设 $X\sim t(n)$，且 $P(X>c)=0.7$，求 $P(X^2>c^2)$.

$t$ 分布关于 $0$ 对称且连续，故 $c<0$，$P(X<c)=0.3$，并且 $P(X>-c)=0.3$.因此

$$\boxed{P(X^2>c^2)=P(X<c)+P(X>-c)=0.6}.$$

:::

## $F$ 分布

### $F$ 分布的定义

::: important $F$ 分布的定义

若 $X,Y$ 独立，$X\sim\chi^2(n_1)$、$Y\sim\chi^2(n_2)$，则

$$\boxed{F=\dfrac{n_2}{n_1}\dfrac XY},$$

服从 $\boxed{F(n_1,n_2)}$ 分布.

:::

其概率密度为

$$f(u)=\begin{cases}
\dfrac{\Gamma\left(\dfrac{n_1+n_2}{2}\right)}{\Gamma\left(\dfrac{n_1}{2}\right)\Gamma\left(\dfrac{n_2}{2}\right)}
\,n_1^{n_1/2}n_2^{n_2/2}\dfrac{u^{n_1/2-1}}{(n_1u+n_2)^{(n_1+n_2)/2}},&u>0,\\
0,&u\le0.
\end{cases}$$

### $F$ 分布的性质

::: important $F$ 分布上侧 $\alpha$ 分位数的性质

$$\boxed{F_\alpha(n_1,n_2)\cdot F_{1-\alpha}(n_2,n_1)=1}.$$

:::

> **证明**
>
> $$\begin{aligned}
> P\bigl(F>F_\alpha(n_1,n_2)\bigr)=\alpha
> &\Longleftrightarrow P\left(\dfrac{n_2}{n_1}\dfrac XY>F_\alpha(n_1,n_2)\right)=\alpha
> \\&\Longleftrightarrow P\left(\dfrac{n_1}{n_2}\dfrac YX<\dfrac1{F_\alpha(n_1,n_2)}\right)=\alpha.
> \end{aligned}$$
>
> 由于 $\dfrac{n_1}{n_2}\dfrac YX$ 服从连续的 $F(n_2,n_1)$ 分布，所以
>
> $$P\left(\dfrac{n_1}{n_2}\dfrac YX>\dfrac1{F_\alpha(n_1,n_2)}\right)=1-\alpha.$$
>
> 又由上侧分位数的定义，
>
> $$P\left(\dfrac{n_1}{n_2}\dfrac YX>F_{1-\alpha}(n_2,n_1)\right)=1-\alpha.$$
>
> 因此 $F_{1-\alpha}(n_2,n_1)\cdot F_\alpha(n_1,n_2)=1$.$\square$

## 统计量

设 $X_1,\ldots,X_n$ 是来自总体 $X$ 的容量为 $n$ 的样本.**统计量**是样本的 **不依赖未知参数的连续函数**.

### 样本均值、样本方差、样本矩和顺序统计量

**样本均值**

$$\boxed{\bar X=\dfrac1n\sum_{i=1}^n X_i}.$$

::: important 样本方差与贝塞尔校正

当 $n\ge2$ 时，样本方差为

$$\boxed{S^2=\dfrac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2
=\dfrac1{n-1}\left(\sum_{i=1}^n X_i^2-n\bar X^2\right)}.$$

样本方差的分母用 $n-1$ 而不用 $n$，称为 **贝塞尔校正**.当样本为简单随机样本且总体方差有限时，这样可使 $\boxed{E(S^2)=D(X)}$.

:::

**样本矩**

$k$ 阶样本原点矩和 $k$ 阶样本中心矩分别为

$$\boxed{\dfrac1n\sum_{i=1}^n X_i^k,\qquad
\dfrac1n\sum_{i=1}^n(X_i-\bar X)^k}.$$

::: important 二阶样本中心矩

二阶样本中心矩记作

$$\boxed{S^{*2}=\dfrac1n\sum_{i=1}^n(X_i-\bar X)^2},\qquad
\boxed{S^2=\dfrac{n}{n-1}S^{*2}}.$$

:::

::: info 例题（2025 深圳·二-5；题面已修改）

设 $X_1,\ldots,X_n$ 为来自 $B(m,\theta)$ 的简单随机样本.求 $\textcolor{red}{\dfrac1n}\sum_{i=1}^n(X_i-\bar X)^2$ 的依概率极限.

该统计量等于 $\dfrac1n\sum_{i=1}^n X_i^2-\bar X^2$.由大数定律，第一项趋于 $E(X^2)$，第二项趋于 $[E(X)]^2$，故极限为 $\boxed{D(X)=m\theta(1-\theta)}$.

:::

**顺序统计量**

将样本从小到大排列为 $X_{(1)}\le\cdots\le X_{(n)}$，第 $k$ 小的值 $X_{(k)}$ 称为第 $k$ 个 **顺序统计量**.

$$\boxed{M=\begin{cases}
X_{\left(\dfrac{n+1}{2}\right)},&n=2k+1,\\
\dfrac12\left[X_{\left(\dfrac n2\right)}+X_{\left(\dfrac n2+1\right)}\right],&n=2k
\end{cases}},$$

称 $M$ 为样本 **中位数**，称 $\boxed{R=X_{(n)}-X_{(1)}}$ 为样本 **极差**.

## 样本的分布

### 一般样本分布

::: important 样本均值的期望和方差、样本方差的期望

设总体 $X$ 有 $E(X)=\mu$、$D(X)=\sigma^2<\infty$，$X_1,\ldots,X_n$ 是来自该总体的 **简单随机样本**，即相互独立且同分布.记样本均值为 $\bar X$，样本方差为 $S^2$，其中 $n\ge2$，则

$$\boxed{E(\bar X)=\mu,\qquad D(\bar X)=\dfrac{\sigma^2}{n},\qquad E(S^2)=D(X)},$$

而 $\displaystyle E(S^{*2})=\dfrac{n-1}{n}D(X)$，这说明了为什么要引入贝塞尔校正.

:::

> **证明**
>
> $$E(\bar X)=\dfrac1n E\left(\sum_{i=1}^n X_i\right)
> =\dfrac1n\sum_{i=1}^n E(X_i)=\mu.$$
>
> $$D(\bar X)=\dfrac1{n^2}D\left(\sum_{i=1}^n X_i\right)
> =\dfrac{nD(X)}{n^2}=\dfrac{\sigma^2}{n}.$$
>
> $$\begin{aligned}
> E(S^2)
> &=E\left[\dfrac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2\right]
> =\dfrac1{n-1}E\left(\sum_{i=1}^n X_i^2-n\bar X^2\right)
> \\&=\dfrac1{n-1}\left[\sum_{i=1}^n E(X_i^2)-nE(\bar X^2)\right]
> \\&=\dfrac1{n-1}\left[n\bigl(D(X)+[E(X)]^2\bigr)
> -n\bigl(D(\bar X)+[E(\bar X)]^2\bigr)\right]
> \\&=\dfrac{(n-1)D(X)}{n-1}=D(X).
> \end{aligned}$$
>
> 由 $S^{*2}=\dfrac{n-1}{n}S^2$ 即得 $E(S^{*2})=\dfrac{n-1}{n}D(X)$.$\square$

一般地，若四阶中心矩 $\mu_4=E[(X-\mu)^4]$ 有限，则样本方差的方差为

$$\boxed{D(S^2)=\dfrac1n\left(\mu_4-\dfrac{n-3}{n-1}\sigma^4\right)}.$$

（不在教材要求之中）

> **证明**
>
> $$\begin{aligned}
> S^2
> &=\dfrac1{n-1}\left[\sum_{i=1}^n X_i^2-\dfrac1n\left(\sum_{i=1}^n X_i\right)^2\right]
> \\&=\dfrac1{n-1}\left[\sum_{i=1}^n(X_i-\mu)^2
> -\dfrac1n\left(\sum_{i=1}^n(X_i-\mu)\right)^2\right]
> \\&=\dfrac1n\sum_{i=1}^n(X_i-\mu)^2
> -\dfrac{2}{n(n-1)}\sum_{1\le i<j\le n}(X_i-\mu)(X_j-\mu).
> \end{aligned}$$
>
> 记 $Z_i=X_i-\mu$.对 $i\ne j$，由独立性和 $E(Z_i)=0$，有 $E(Z_iZ_j)=0$、$E(Z_i^2Z_j^2)=\sigma^4$，所以 $D(Z_iZ_j)=\sigma^4$.又 $D(Z_i^2)=\mu_4-\sigma^4$.
>
> 上式展开后的不同项两两不相关.下标不相交的项由独立性不相关；若共用一个下标，例如
>
> $$\begin{aligned}
> \operatorname{Cov}(Z_iZ_j,Z_iZ_k)&=E(Z_i^2)E(Z_j)E(Z_k)=0,\\
> \operatorname{Cov}(Z_i^2,Z_iZ_j)&=E(Z_i^3)E(Z_j)=0.
> \end{aligned}$$
>
> 交叉项共有 $\dfrac{n(n-1)}2$ 个，因此
>
> $$\begin{aligned}
> D(S^2)
> &=\dfrac1n(\mu_4-\sigma^4)
> +\dfrac4{n^2(n-1)^2}\cdot\dfrac{n(n-1)}2\,\sigma^4
> \\&=\dfrac1n\left(\mu_4-\dfrac{n-3}{n-1}\sigma^4\right).\qquad\square
> \end{aligned}$$

### 正态样本分布

#### 正态分布的样本均值、方差和 $t$ 统计量的分布

设 $X\sim N(\mu,\sigma^2)$，$\sigma^2>0$，$X_1,\ldots,X_n$ 是来自该总体的 **简单随机样本**，其中 $n\ge2$.

::: important 正态样本均值与样本方差的独立性

$$\boxed{\bar X\text{ 与 }S^2\text{ 相互独立}}.$$

:::

::: important 正态样本的抽样分布

$$\boxed{\begin{aligned}
\bar X&\sim N\left(\mu,\dfrac{\sigma^2}{n}\right), &&(1)\\
\dfrac{n-1}{\sigma^2}S^2&\sim\chi^2(n-1), &&(2)\\
\dfrac{(\bar X-\mu)\sqrt n}{S}&\sim t(n-1). &&(3)
\end{aligned}}$$

称 $S=\sqrt{S^2}$ 为 **样本标准差**.

:::

式（2）的证明要用到正交变换，这里略去.

> **式（3）的证明**
>
> 由式（1）、（2），
>
> $$\dfrac{n-1}{\sigma^2}S^2\sim\chi^2(n-1),\qquad
> \dfrac{\bar X-\mu}{\left(\dfrac{\sigma}{\sqrt n}\right)}
> =\dfrac{\sqrt n(\bar X-\mu)}{\sigma}\sim N(0,1).$$
>
> 由于 $\bar X$ 与 $S^2$ 独立，上述两个统计量也独立.由 $t$ 分布的定义，
>
> $$\dfrac{\dfrac{\sqrt n(\bar X-\mu)}{\sigma}}
> {\sqrt{\dfrac{\dfrac{n-1}{\sigma^2}S^2}{n-1}}}
> =\dfrac{\sqrt n(\bar X-\mu)}{S}\sim t(n-1).\qquad\square$$

::: info 例题（2025 深圳·七）

设 $X_1,\ldots,X_9$ 为来自 $N(0,6)$ 的简单随机样本，求 $E[(\bar X S^2)^2]$.

$\bar X$ 与 $S^2$ 独立，故 $E[(\bar X S^2)^2]=E(\bar X^2)E(S^4)$.由 $\bar X\sim N\bigl(0,\dfrac69\bigr)$，得 $E(\bar X^2)=\dfrac23$.令 $V=\dfrac{8S^2}{6}\sim\chi^2(8)$，则

$$E(S^4)=\left(\dfrac68\right)^2 E(V^2)
=\left(\dfrac68\right)^2(16+8^2)=45.$$

因此 $\boxed{E[(\bar X S^2)^2]=30}$.

:::

::: info 例题（2026 深圳·七）

设 $X_1,\ldots,X_5$ 为来自 $N(2,4)$ 的简单随机样本，$\bar X,S^2$ 分别为样本均值和样本方差.求 $T=5(\bar X-2)^2+S^2$ 的期望与方差.

由正态抽样分布，

$$U=\dfrac{5(\bar X-2)^2}{4}\sim\chi^2(1),\qquad V=S^2\sim\chi^2(4),$$

且 $U,V$ 独立.于是 $T=4U+V$，故

$$\boxed{E(T)=4\cdot1+4=8,\qquad D(T)=16\cdot2+8=40}.$$

:::

::: info 例题（2026 深圳·二-5）

设 $X_1,\ldots,X_n$ 为来自 $N(\mu,\sigma^2)$ 的简单随机样本，$n\ge2$、$\sigma^2>0$，$\bar X,S^2$ 分别为样本均值和样本方差.新观测 $X_{n+1}$ 来自同一总体，且独立于原样本.求 $\dfrac{X_{n+1}-\bar X}{S}\sqrt{\dfrac n{n+1}}$ 的分布.

由独立正态变量的线性组合，

$$X_{n+1}-\bar X\sim N\left(0,\sigma^2\left(1+\dfrac1n\right)\right).$$

新观测独立于原样本，且 $\bar X$ 与 $S^2$ 独立，故随机向量 $(X_{n+1},\bar X)$ 与 $S^2$ 独立.因此

$$Z=\dfrac{X_{n+1}-\bar X}{\sigma\sqrt{1+\dfrac1n}}\sim N(0,1),\qquad
W=\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2(n-1),$$

相互独立.按 $t$ 分布的定义，

$$\boxed{\dfrac{X_{n+1}-\bar X}{S}\sqrt{\dfrac n{n+1}}
=\dfrac Z{\sqrt{\dfrac W{n-1}}}\sim t(n-1)}.$$

:::

#### 正态分布的双样本 $t$ 统计量和 $F$ 统计量的分布

::: important 同方差正态双样本的 $t$ 统计量

设容量为 $n_X$ 和 $n_Y$ 的两个简单随机样本相互独立，分别来自同方差的总体 $X\sim N(\mu_X,\sigma^2)$ 和 $Y\sim N(\mu_Y,\sigma^2)$，其中 $n_X,n_Y\ge2$、$\sigma^2>0$.记样本均值为 $\bar X,\bar Y$，样本方差为 $S_X^2,S_Y^2$，则 **合并方差** 为

$$\boxed{S_w^2=\dfrac{(n_X-1)S_X^2+(n_Y-1)S_Y^2}{n_X+n_Y-2}}.$$

注意分母为 $n_X+n_Y-2$，$S_X^2,S_Y^2$ 分别用各自的样本均值计算.合并方差是两组样本方差的加权平均，不是将两个样本合在一起计算的方差.此时

$$\boxed{\dfrac{(\bar X-\mu_X)-(\bar Y-\mu_Y)}
{S_w\sqrt{\dfrac1{n_X}+\dfrac1{n_Y}}}\sim t(n_X+n_Y-2)},\qquad S_w=\sqrt{S_w^2}.$$

:::

::: important 正态双样本的 $F$ 统计量

设容量为 $n_X$ 和 $n_Y$ 的两个简单随机样本相互独立，分别来自 $X\sim N(\mu_X,\sigma_X^2)$ 和 $Y\sim N(\mu_Y,\sigma_Y^2)$，其中 $n_X,n_Y\ge2$、$\sigma_X^2,\sigma_Y^2>0$，则

$$\boxed{\dfrac{\sigma_Y^2}{\sigma_X^2}\dfrac{S_X^2}{S_Y^2}\sim F(n_X-1,n_Y-1)}.$$

:::

> **证明**
>
> 因为 $\dfrac{n_X-1}{\sigma_X^2}S_X^2\sim\chi^2(n_X-1)$、
> $\dfrac{n_Y-1}{\sigma_Y^2}S_Y^2\sim\chi^2(n_Y-1)$，且两者独立，分别除以各自的自由度再取比值，由 $F$ 分布的定义即得.$\square$
