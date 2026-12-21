---
title: 4-大数定律与中心极限定理
category: 
    - 概率论
    - 数学
icon: book
---

# 大数定律与中心极限定理

## 依概率收敛的极限

若对随机变量列 $\{Z_n\}$，存在常数 $a$ 使

$$\boxed{\forall\varepsilon>0,\quad \lim_{n\to\infty}P(|Z_n-a|<\varepsilon)=1},$$

则称序列 $\{Z_n\}$ **依概率收敛于 $a$**，记作

$$\boxed{\lim_{n\to\infty}Z_n\overset{P}{=}a\qquad\text{或}\qquad Z_n\xrightarrow{P}a\quad(n\to\infty)}.$$

## 大数定律

### 伯努利大数定律

在 $n$ 重伯努利试验中，成功次数为 $Y_n$，若每次成功的概率为 $p$，则

$$\boxed{\lim_{n\to\infty}\dfrac{Y_n}{n}\overset{P}{=}p}.$$

### 切比雪夫大数定律、辛钦大数定律

::: important 切比雪夫不等式

若 $X$ 有有限方差 $D(X)$，则

$$\boxed{\forall\varepsilon>0,\quad P(|X-E(X)|\ge\varepsilon)\le\dfrac{D(X)}{\varepsilon^2}}.$$

即 $X$ 与 $E(X)$ 的距离大于或等于给定值的概率不超过一定值，该上界与给定值的平方成反比，且与方差成正比.

:::

> 对连续型，显然
>
> $$\begin{aligned}
> P(|X-E(X)|\ge\varepsilon)
> &=\int_{|x-E(X)|\ge\varepsilon} f(x)\,\mathrm dx
> \\&\le\int_{|x-E(X)|\ge\varepsilon}\left(\dfrac{x-E(X)}{\varepsilon}\right)^2 f(x)\,\mathrm dx
> \le\dfrac{1}{\varepsilon^2}D(X).\qquad\square
> \end{aligned}$$

> 对离散型，同一概率为
>
> $$\begin{aligned}
> P(|X-E(X)|\ge\varepsilon)
> &=\sum_{|x_i-E(X)|\ge\varepsilon}P(X=x_i)
> \\&\le\sum_{|x_i-E(X)|\ge\varepsilon}\left(\dfrac{x_i-E(X)}{\varepsilon}\right)^2 P(X=x_i)
> \le\dfrac{1}{\varepsilon^2}D(X).\qquad\square
> \end{aligned}$$

::: info 例题（2025 深圳·一-5）

设 $E(X)=2$、$E(Y)=3$、$D(X)=4$、$D(Y)=16$、$E(XY)=14$.用切比雪夫不等式给出 $P(|3X-2Y|\ge3)$ 的上界.

$E(3X-2Y)=0$，$\operatorname{Cov}(X,Y)=14-2\cdot3=8$，故

$$D(3X-2Y)=9\cdot4+4\cdot16-12\cdot8=4.$$

由切比雪夫不等式，$\boxed{P(|3X-2Y|\ge3)\le\dfrac49}$.

:::

::: info 例题（2026 深圳·一-4）

设 $E(X)=-1$、$E(X^2)=10$.用切比雪夫不等式给出 $P(X\le-7\text{ 或 }X\ge5)$ 的上界.

$D(X)=10-(-1)^2=9$，两端点与均值的距离均为 $6$，故

$$\boxed{P(X\le-7\text{ 或 }X\ge5)=P(|X+1|\ge6)\le\dfrac{9}{6^2}=\dfrac14}.$$

:::

对于独立随机变量列 $\{X_i\}$，记 $Y=\dfrac1n\sum_{i=1}^n X_i$.若 $X_i$ 的方差均不超过常数 $C$，则

$$D(Y)=\dfrac1{n^2}\sum_{i=1}^n D(X_i)\le\dfrac Cn.$$

又 $E(Y)=\dfrac1n\sum_{i=1}^n E(X_i)$，代入不等式得，对任意 $\varepsilon>0$，

$$\begin{aligned}
P(|Y-E(Y)|>\varepsilon)
&=P\left(\left|\dfrac1n\sum_{i=1}^n X_i-\dfrac1n\sum_{i=1}^n E(X_i)\right|>\varepsilon\right)
\\&\le\dfrac{D(Y)}{\varepsilon^2}\le\dfrac{C}{n\varepsilon^2}.
\end{aligned}$$

因此，当 $n\to\infty$ 时，对任意 $\varepsilon>0$，有 $\lim_{n\to\infty}P(|Y-E(Y)|>\varepsilon)=0$，即 $\lim_{n\to\infty}P(|Y-E(Y)|\le\varepsilon)=1$.所以有

::: important 切比雪夫大数定律

对于 **独立** 随机变量列 $\{X_n\}$，若其中 **所有变量的方差存在且不超过某一常数**，则

$$\boxed{\lim_{n\to\infty}\left[\dfrac1n\sum_{i=1}^n X_i-\dfrac1n\sum_{i=1}^n E(X_i)\right]\overset{P}{=}0}.$$

:::

由上式可以推导出，当 $\{X_n\}$ 独立且 **同分布** 时，若 $E(X_i)=\mu$，则有 $\displaystyle\lim_{n\to\infty}\dfrac1n\sum_{i=1}^n X_i\overset{P}{=}\mu$.

事实上，方差不存在时定律也可成立，称作辛钦大数定律.

::: important 辛钦大数定律

对于 **独立同分布** 的随机变量列 $\{X_n\}$，若 $E(X_i)=\mu$ 存在且有限，$X_i$ 的方差不必存在，有

$$\boxed{\lim_{n\to\infty}\dfrac1n\sum_{i=1}^n X_i\overset{P}{=}\mu}.$$

:::

::: info 例题（2025 深圳·一-3）

设 $X_1,\ldots,X_n$ 是来自 $G\bigl(\dfrac13\bigr)$ 的简单随机样本.求 $\dfrac1n\sum_{i=1}^n X_i^2$ 的依概率极限.

对 $X_i^2$ 用辛钦大数定律，极限为 $E(X^2)$.由几何分布的期望和方差，

$$\boxed{\dfrac1n\sum_{i=1}^n X_i^2\xrightarrow{P}E(X^2)=D(X)+[E(X)]^2=6+9=15}.$$

:::

## 中心极限定理

### 随机变量列的中心极限定理——林登伯格-莱维中心极限定理

中心极限定理告诉我们，对于存在期望和正的有限方差的 **独立同分布** 随机变量列 $\{X_n\}$，无论 $X_i$ 服从什么分布，只要 $n$ 足够大，**$\dfrac1n\sum_{i=1}^n X_i$ 就近似服从 $N(\mu,\sigma^2/n)$，其中 $\mu=E(X_i)$，$\sigma^2=D(X_i)$.**

::: important 林登伯格-莱维中心极限定理

$\{X_n\}$ 是 **独立同分布** 随机变量列，存在 $E(X_i)=\mu$、$D(X_i)=\sigma^2$，且 $0<\sigma^2<\infty$，有

$$\boxed{\lim_{n\to\infty}P\left(\dfrac{1}{\sqrt n\,\sigma}\left(\sum_{i=1}^n X_i-n\mu\right)\le x\right)
=\int_{-\infty}^x\dfrac{1}{\sqrt{2\pi}}\exp\left(-\dfrac{t^2}{2}\right)\,\mathrm dt=\varPhi(x)},$$

即

$$\boxed{\dfrac{\sqrt n}{\sigma}\left(\dfrac1n\sum_{i=1}^n X_i-\mu\right)\xrightarrow{d}N(0,1)}.$$

有

$$\left(\dfrac1n\sum_{i=1}^n X_i-\mu\right)\approx N\left(0,\dfrac{\sigma^2}{n}\right).$$

$$\dfrac1n\sum_{i=1}^n X_i\approx N\left(\mu,\dfrac{\sigma^2}{n}\right).$$

**$\xrightarrow{d}$ 意为渐近地服从（依分布收敛），$\approx$ 意为近似服从.这里用 $\approx$，因为当 $n\to\infty$ 时，$\dfrac1n\sum_{i=1}^n X_i$ 依概率收敛到常数 $\mu$（由辛钦大数定律）.**

:::

::: info 例题（2025 深圳·二-4；题面已修改）

设 $X_1,X_2,\ldots$ 独立同分布，均服从参数为 $\lambda$ 的指数分布.求标准化样本和在 $\textcolor{red}{n\to\infty\text{ 时的极限分布}}$.

$E(X_i)=\dfrac1\lambda$，$D(X_i)=\dfrac1{\lambda^2}$.将和减去 $nE(X_i)$、除以 $\sqrt{nD(X_i)}$，由中心极限定理得

$$\boxed{\lim_{n\to\infty} P\left(\dfrac{\lambda\sum_{i=1}^n X_i-n}{\sqrt n}\le x\right)=\varPhi(x)}.$$

:::

::: info 例题（2025 深圳·九）

$64$ 个灯的寿命相互独立，均服从期望为 $100$ 小时的指数分布.近似求总寿命超过 $6720$ 小时的概率.已知 $\varPhi(0.4)=0.6554$.

单个灯寿命的标准差也为 $100$ 小时.记总寿命为 $T$，则 $E(T)=6400$、$\sqrt{D(T)}=800$.由中心极限定理，

$$P(T>6720)\approx 1-\varPhi\left(\dfrac{6720-6400}{800}\right)=\boxed{0.3446}.$$

:::

### 伯努利试验的中心极限定理——棣莫弗-拉普拉斯定理

$Y_n$ 是 $n$ 重伯努利试验的成功次数，成功概率为 $p$（$0<p<1$）.把第 $i$ 次试验是否成功记作 $X_i$（成功为 $1$，失败为 $0$），则

$$E(X_i)=p,\qquad D(X_i)=p(1-p),\qquad Y_n=\sum_{i=1}^n X_i.$$

代入林登伯格定理可得

$$\boxed{\lim_{n\to\infty}P\left(\dfrac{1}{\sqrt{np(1-p)}}(Y_n-np)\le x\right)=\varPhi(x)},$$

或

$$\dfrac{1}{\sqrt{np(1-p)}}(Y_n-np)\xrightarrow{d}N(0,1).$$

#### 二项分布的正态近似

::: important 二项分布的正态近似

当 $n$ 很大时，**可以认为** $\boxed{Y_n\approx N(np,np(1-p))}$，**即二项分布可用正态分布近似.**

此时

$$\boxed{P(a<Y_n\le b)\approx
\varPhi\left(\dfrac{b-np}{\sqrt{np(1-p)}}\right)
-\varPhi\left(\dfrac{a-np}{\sqrt{np(1-p)}}\right)}.$$

**若 $a,b$ 是满足 $0\le a<b\le n$ 的整数，这样计算比按下式逐项求和简单：**

$$P(a<Y_n\le b)=\sum_{k=a+1}^{b} C_n^k p^k(1-p)^{n-k}.$$

:::

::: info 例题（2026 深圳·二-4）

设 $X_1,\ldots,X_{100}$ 独立同分布，且 $P(X_i=0)=P(X_i=1)=\dfrac12$.用中心极限定理近似求 $P\left(\displaystyle\sum_{i=1}^{100}X_i\le55\right)$.

记 $Y=\displaystyle\sum_{i=1}^{100}X_i$，则 $Y\sim B\left(100,\dfrac12\right)$，$E(Y)=50$、$D(Y)=25$.因此

$$\boxed{P(Y\le55)\approx\varPhi\left(\dfrac{55-50}{5}\right)=\varPhi(1)}.$$

:::

