---
title: 2-一维随机变量问题
category: 
    - 概率论
    - 数学
icon: book
---

# 一维随机变量问题

## 一维随机变量的简单分布

### 二项分布

**二项分布** $\boxed{X\sim B(n,p)}$

$$\boxed{P(X=k)=C_n^kp^k(1-p)^{n-k}},k\in\{0,\cdots,n\}.$$

当 $n=1$ 时， $X\sim B(1,p)$ 称作 **$0-1$分布**.

二项分布可以看作 $n$ 次独立、成功概率均为 $p$ 的 $0-1$ 试验的成功次数.每次试验的结果 $X_i$ 满足 $E(X_i)=E(X_i^2)=p$，所以 $D(X_i)=p(1-p)$，因此有

$$\boxed{E(X)=np, D(X)=np(1-p)}.$$

::: info 例题（2026 深圳·四）

设 $X\sim B(2,p)$、$Y\sim B(3,p)$，已知 $P(X\ge1)=\dfrac59$，求 $P(Y\ge1)$.

由 $(1-p)^2=P(X=0)=\dfrac49$，且 $1-p\ge0$，得 $1-p=\dfrac23$.因此

$$\boxed{P(Y\ge1)=1-\left(\dfrac23\right)^3=\dfrac{19}{27}}.$$

:::

### 泊松分布

如果一个事情以大致恒定的速度发生，若在一段时间内平均发生的次数是 $\lambda$，则实际发生 $k$ 次的概率为

$$\boxed{P(X=k)=\dfrac{\lambda^k}{k!}\exp(-\lambda)},k\in\mathbb N.$$

这个分布称作 **泊松分布**，记作 $\boxed{X\sim P(\lambda)}$.

**当 $n$ 很大 $p$ 很小时，二项分布趋近于泊松分布**.

$$\boxed{E(X)=D(X)=\lambda}.$$

### 几何分布

**几何分布** $\boxed{X\sim G(p)}$ 适用于重复试验直到发生的情形.

$$\boxed{P(X=k)=(1-p)^{k-1}p},k\in\mathbb N_+.$$

$$\boxed{E(X)=\dfrac 1p}.$$
这个是很好理解的，现在求解一下方差：
$$\begin{gathered}
E(X^2)=\sum_{k=1}^{\infty}k^2(1-p)^{k-1}p, \\
(1-p) E(X^2)=\sum_{k=1}^{\infty}(k-1)^2(1-p)^{k-1}p.
\end{gathered}$$
$$\begin{aligned}
\Rightarrow pE(X^2) & =\sum_{k=1}^{\infty}(2k-1)(1-p)^{k-1}p \\
&=2\sum_{k=1}^{\infty}k(1-p)^{k-1}p-\sum_{k=1}^{\infty}(1-p)^{k-1}p
\end{aligned}.$$

因为 $\displaystyle\sum_{k=1}^{\infty}(1-p)^{k-1}p=p\dfrac{1}{1-(1-p)}=1$，
所以由上式得到 $\dfrac{pE(X^2)+1}2=E\left(\dfrac{pX^2+1}2\right)=\displaystyle\sum_{k=1}^{\infty}k(1-p)^{k-1}p=\dfrac 1p$.
所以 $E(X^2)=\dfrac 2{p^2}-\dfrac 1p$，则 $D(X)=E(X^2)-[E(X)]^2=\dfrac 1{p^2}-\dfrac 1p=\dfrac{1-p}{p^2}$.

所以 
$$\boxed{D(X)=\dfrac {1-p}{p^2}}.$$

::: info 例题（2025 深圳·三）

甲、乙轮流独立掷一枚公平骰子，甲先掷，首次掷出 $6$ 者获胜.求甲、乙各自获胜的概率.

设首次出现 $6$ 的总投掷次数为 $T$，则 $T\sim G\left(\dfrac16\right)$.甲获胜对应 $T$ 为奇数，乙获胜对应 $T$ 为偶数，因此

$$P(\text{甲胜})=\sum_{k=0}^{\infty}\left(\dfrac56\right)^{2k}\dfrac16=\dfrac{\dfrac16}{1-\left(\dfrac56\right)^2}=\boxed{\dfrac6{11}},$$

$$P(\text{乙胜})=\sum_{k=0}^{\infty}\left(\dfrac56\right)^{2k+1}\dfrac16=\boxed{\dfrac5{11}}.$$

**简解.** 设先手胜率为 $P$.若首掷为 $6$，先手获胜；否则双方互换先后手，原先手的胜率为 $1-P$.因此

$$P=\dfrac16+\dfrac56(1-P),\qquad \boxed{P=\dfrac6{11},\quad 1-P=\dfrac5{11}}.$$

:::

### 超几何分布

超几何分布用于不放回抽样问题，对于放回的抽样问题，服从二项分布.

对于 $N$ 个物品中有 $M$ 个合标物，现抽出 $n$ 个物品，合标物数目为 $X$：

$$\boxed{P(X=k)=\dfrac{C_M^{k}C_{N-M}^{n-k}}{C_N^n}},\quad k\in\{\max(0,n-(N-M)),\ldots,\min(n,M)\}.$$

记作 $\boxed{X\sim H(n,N,M)}$，此时有 $\boxed{E(X)=n\dfrac MN}$.

**当 $n<0.1N$ 时，就可以把超几何分布近似为二项分布**.

### 均匀分布

$\boxed{X\sim U[a,b]}$，则

$$\boxed{f(x)=\begin{cases}\dfrac1{b-a},&a<x<b\\0,&\text{其他}\end{cases}}.$$

$$\boxed{E(X)=\dfrac {a+b}2}.$$

$E(X^2)=\displaystyle\int_{a}^b \dfrac{x^2}{b-a}\mathrm dx=\dfrac 13\dfrac{b^3-a^3}{b-a}=\dfrac 13(a^2+b^2+ab)$.

所以 $D(X)=E(X^2)-[E(X)]^2=\dfrac{1}{12}(4a^2+4b^2+4ab-3a^2-3b^2-6ab)=\dfrac{(a-b)^2}{12}$.

$$\boxed{D(X)=\dfrac{(a-b)^2}{12}}.$$

### 指数分布

这个分布用于表示寿命问题.设物体寿命为 $X$，若瞬时失效率为常数 $\lambda>0$，即
$$P(t\le X \le t+\mathrm dt | X>t)=\lambda\mathrm dt,$$

则 $\dfrac{\mathrm dF(t)}{1-F(t)}=\lambda \mathrm dt \Rightarrow F(t)=\begin{cases}1-\exp(-\lambda t),&t>0\\0,&t\le 0\end{cases}$.

称 $X\sim E(\lambda)$，有

$$\boxed{f(x)=\begin{cases}\lambda\exp(-\lambda x),&x>0\\0,&\text{其他}\end{cases}}.$$

其数学期望和方差为

$$\boxed{E(X)=\dfrac1\lambda,\qquad D(X)=\dfrac1{\lambda^2}}.$$

若寿命服从均匀分布 $U[a,b]$，则在 $a<t<b$ 时，瞬时失效率为 $\dfrac{f(t)}{1-F(t)}=\dfrac1{b-t}$，在 $t\to b^-$ 时趋于无穷.

### 无记忆性分布

若 $X$ 服从某个分布使 $P(X\ge t+s | X\ge s)$ 对于任意的 $s$ 都相同，则该分布是无记忆性的.

**指数分布、几何分布都是无记忆性的**.

* 对于指数分布，$P(X\ge t+s | X \ge s) = \exp(-\lambda t)$.
* 对于几何分布，$P(X\ge t+s | X \ge s) = \dfrac{\displaystyle\sum_{k=s+t}^{\infty}(1-p)^{k-1}p}{\displaystyle\sum_{k=s}^{\infty}(1-p)^{k-1}p} = (1-p)^{t}$.

::: info 例题（2025 深圳·一-1）

设 $X$ 服从参数为 $1$ 的指数分布，$a>0$，求 $P(X<a+1\mid X>a)$.

由指数分布的无记忆性，

$$P(X<a+1\mid X>a)=1-P(X\ge a+1\mid X>a)=1-P(X\ge1)=\boxed{1-e^{-1}}.$$

:::

## 正态分布、$\Gamma$ 函数、高斯积分

### 正态分布

标准正态分布为

$$\boxed{f(x)=\dfrac 1{\sqrt {2\pi}}\exp\left(-\dfrac {x^2} 2\right)}.$$

记作 $X\sim N(0,1)$.

若 $X\sim N(\mu, \sigma^2)$，则有 $\boxed{\dfrac {X-\mu}\sigma \sim N(0,1)}$，则 $\mathrm d\left(\dfrac {x-\mu}\sigma\right)=\dfrac 1\sigma\mathrm dx$，因此正态分布的概率密度为

$$\boxed{f(x)=\dfrac 1{\sigma\sqrt{2\pi}}\exp\left(-\dfrac{(x-\mu)^2}{2\sigma^2}\right)}, x\in\mathbb R.$$

标准正态分布的分布函数记作 $\varPhi(x)$，需要查表.

#### 上侧 $\alpha$ 分位数

若 $P(X>u_\alpha)=\alpha$，则 $u_\alpha$ 是标准正态分布的上侧 $\alpha$ 分位数. $\varPhi(x)$ 表一般以上侧 $\alpha$ 分位数给出，此时 $\boxed{\varPhi(u_\alpha)=1-\alpha}$.

### 正态分布的线性组合和加减性质

若 $X\sim N(\mu,\sigma^2)$，则

$$\boxed{aX+b\sim N(a\mu+b,a^2\sigma^2)}.$$

若 $X,Y$ **独立**，$X\sim N(\mu_X,\sigma^2_X),Y\sim N(\mu_Y,\sigma^2_Y)$，则

$$\boxed{X\pm Y \sim N(\mu_X\pm \mu_Y,\sigma^2_X+\sigma^2_Y)}.$$

::: info 例题（2025 深圳·一-2）

设 $X$、$Y$ 相互独立，$X\sim N(4,1)$、$Y\sim N(0,5)$，且 $P(2X+Y<a)=P(X>\sqrt3Y)$，求 $a$.

由独立正态随机变量的线性组合性质，

$$2X+Y\sim N(8,9),\qquad X-\sqrt3Y\sim N(4,16).$$

于是

$$P(2X+Y<a)=\varPhi\left(\dfrac{a-8}{3}\right),\qquad P(X>\sqrt3Y)=1-\varPhi(-1)=\varPhi(1).$$

由 $\varPhi$ 严格递增，得 $\dfrac{a-8}{3}=1$，所以 $\boxed{a=11}$.

:::

::: info 例题（2025 深圳·二-3；题面已修改）

设 $X$、$Y$ 均服从 $N(\mu,\sigma^2)$，$\textcolor{red}{\text{且相互独立}}$，$\textcolor{red}{a>0}$.问 $P(|X-Y|<a)$ 与 $\mu$、$\sigma^2$ 有何关系.

由独立性，$X-Y\sim N(0,2\sigma^2)$，故

$$P(|X-Y|<a)=P\left(-\dfrac{a}{\sqrt{2\sigma^2}}<\dfrac{X-Y}{\sqrt{2\sigma^2}}<\dfrac{a}{\sqrt{2\sigma^2}}\right)=\boxed{2\varPhi\left(\dfrac{a}{\sqrt{2\sigma^2}}\right)-1}.$$

作差后均值 $\mu$ 抵消.因此对固定的 $a>0$，该概率与 $\mu$ 无关，只与 $\sigma^2$ 有关，且随 $\sigma^2$ 增大而减小.

:::

### $\Gamma$ 函数和高斯积分

$\Gamma$ 函数定义为

$$\boxed{\Gamma(a)=\int_0^{\infty}t^{a-1}\exp(-t)\mathrm dt}.$$

其中 $a>0$ 时积分收敛.有 $\boxed{\dfrac{\Gamma(x+1)}{\Gamma(x)}=x}$，用这个性质延拓到负半轴，则定义域为 $a\in \mathbb R \setminus \{0,-1,-2,\cdots\}$.对于 $n\in \mathbb N$ 有 $\boxed{\Gamma(n+1)=n!}$.

高斯积分为 

$$\boxed{\int_{-\infty}^{+\infty}\exp(-x^2)\mathrm dx=\sqrt \pi}.$$

换元得到 $I^2 = I \cdot I=\displaystyle\iint_{\mathbb R^2}\exp\left[-(x^2+y^2)\right]\mathrm dx\mathrm dy=\int_0^{2\pi}\int_0^\infty\exp(-r^2)r\,\mathrm dr\,\mathrm d\theta=\pi$.
所以 $I=\sqrt \pi$.

令 $t=x^2,\mathrm dt=2x\mathrm dx$，此时 $\dfrac 1x=t^{-\frac 12}$，
所以 $\Gamma\left(\dfrac 12\right)=\displaystyle\int_0^\infty t^{-\frac12}\exp(-t)\mathrm dt=2\int_0^\infty\exp(-x^2)\mathrm dx=\sqrt\pi$，
所以 
$$\boxed{\Gamma\left(\dfrac 12\right)=\sqrt\pi}.$$

这解释了为什么标准正态分布的归一化参数是 $\sqrt {2\pi}$，
因为 $\displaystyle\int_{\mathbb R}\exp(-\dfrac {x^2}2)\mathrm dx =\sqrt 2\int_{\mathbb R}\exp(-\dfrac {x^2}2)\mathrm d(\dfrac {x}{\sqrt 2})=\sqrt{2\pi}$.


::: important $\Gamma$ 函数总结

$$\boxed{\Gamma(a)=\begin{cases}
\displaystyle\int_0^{\infty}t^{a-1}\exp(-t)\mathrm dt, &a>0
\\ \text{根据} \dfrac{\Gamma(a+1)}{\Gamma(a)}=a \text{的延拓}, & a\in \mathbb R_-\setminus\{0,-1,-2,\cdots\}
\end{cases}}.$$

$$\boxed{\Gamma\left(\dfrac 12\right)=\sqrt\pi}.$$

**高斯积分**

$$\boxed{\int_{-\infty}^{+\infty}\exp(-x^2)\mathrm dx=\sqrt \pi}.$$

:::

## 随机变量经函数变换后的分布

对于（可能不连续）的函数 $g(x)$，随机变量 $Y=g(X)$，现要求出 $Y$ 的分布.

### 分布函数法

**$F_Y(y)=P(Y\le y)=P(g(X)\le y)$，由 $g(x)$ 一定能解出 $g(X)\le y$，则可以得到 $Y$ 的分布函数 $F_Y(y)$.若 $Y$ 有概率密度，可由 $f_Y(y)=F_Y'(y)$ 求出.**

设 $X$ 有概率密度，$g$ 连续可导且 $g'\ne0$，以下 $y$ 在 $g$ 的值域内.对于 **严格单调增加** 的 $g(x)$，$g(X)\le y\Longleftrightarrow X\le g^{-1}(y)$，所以 $F_Y(y)=F_X(g^{-1}(y))$，所以 $f_Y(y)=\dfrac{f_X(g^{-1}(y))}{g'(g^{-1}(y))}$.

对于 **严格单调减少** 的 $g(x)$，$g(X)\le y\Longleftrightarrow X\ge g^{-1}(y)$，所以 $F_Y(y)=1-F_X(g^{-1}(y))$，所以 $f_Y(y)=-\dfrac{f_X(g^{-1}(y))}{g'(g^{-1}(y))}$.

显然 $g'(x)$ 的符号取决于单调性，可以把符号吸收进去即

::: important 单调函数变换后的概率密度公式

$$\boxed{f_Y(y)=\left.\dfrac{f_X(x)}{\left|g'(x)\right|}\right|_{x=g^{-1}(y)}=f_X(h(y))\left|h'(y)\right|}.$$

:::

其中 $h(y)$ 和 $g(x)$ 互为反函数.

这个过程只需要写出新的分布函数和旧的分布函数之间的关系，不一定要求出新的分布函数.在很多时候（如正态分布下）分布函数是不可求的.

::: info 例题

**$X\sim N(\mu,\sigma^2)$，求 $X^2$ 的概率密度.**

当 $x\le0$ 时，$F_{X^2}(x)=0$.当 $x>0$ 时，$X^2\le x\Longleftrightarrow-\sqrt x\le X\le\sqrt x$，所以 $F_{X^2}(x)=F_X(\sqrt x)-F_X(-\sqrt x)$，则有

$$f_{X^2}(x)=\dfrac1{2\sqrt x}\left[f_X(\sqrt x)+f_X(-\sqrt x)\right],x>0.$$
即

$$f_{X^2}(x)=\begin{cases}\dfrac1{2\sigma\sqrt {2\pi x}}\left[\exp\left(-\dfrac{(\sqrt x-\mu)^2}{2\sigma^2}\right)+\exp\left(-\dfrac{(-\sqrt x-\mu)^2}{2\sigma^2}\right)\right],&x>0\\0,&x<0\end{cases}.$$

特别地，当 $X\sim N(0,1)$ 时

$$f_{X^2}(x)=\begin{cases}\dfrac1{\sqrt {2\pi x}}\exp\left(-\dfrac x2\right)\,&x>0\\0,&x<0\end{cases}.$$

:::

### 既不是离散也不是连续型的随机变量

考察连续随机变量 $X$ ，概率密度为 $f_X(x)=\begin{cases}\dfrac 13,&0<x<3\\0,&\text{其他}\end{cases}$.
定义函数 $y=g(x)=\begin{cases}3,&2<x<3\\x,&1<x<2\\0,&\text{其他}\end{cases}$.
定义随机变量 $Y=g(X)$.

则 $Y$ 的分布函数为

$$F_Y(y)=
\begin{cases}
0, &y<0 \\
\dfrac 13, &0\le y<1 \\
\dfrac y3, &1\le y<2 \\
\dfrac 23, &2\le y<3 \\
1, &y\ge3
\end{cases}.$$

![分布函数：在 0 和 3 处各跳升 1/3，在 1 到 2 之间线性上升](./figures/mixed-cdf.svg)

![上图：连续部分在 1 到 2 之间的密度为 1/3；下图：0 和 3 处的点质量均为 1/3](./figures/mixed-density.svg)

