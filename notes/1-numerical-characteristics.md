---
title: 1-随机变量的数字特征
category: 
    - 概率论
    - 数学
icon: book
---

# 随机变量的数字特征

## 数学期望和方差

离散型随机变量，定义数学期望
$$E(X)=\sum_{i}x_iP(X=x_i),$$

当求和绝对收敛时存在.
若求和条件收敛，当求和项无限时不能交换求和次序，此时也称数学期望不存在.

连续型随机变量，定义数学期望

$$E(X)=\int_{-\infty}^{+\infty}xf(x)\mathrm dx,$$

若结果发散，称 **数学期望不存在**.


**方差**定义为
$$\boxed{D(X)=E\left[(X-E(X))^2\right]},$$
若该数学期望存在.

有 $D(X)=E\left[X^2+[E(X)]^2-2XE(X)\right]=E(X^2)+[E(X)]^2-2[E(X)]^2=E(X^2)-[E(X)]^2$，因此有

$$\boxed{D(X)=E(X^2)-[E(X)]^2}.$$

标准差 $\sigma_X$ 定义为

$$\sigma_X=\sqrt{D(X)}.$$

### 经函数变换的数学期望

$g(x)$ 是连续函数，$Y=g(X)$，

则 
$$\boxed{\displaystyle{E(Y)=\sum_i g(x_i)P(X=x_i)}\,\text{或}\,\displaystyle{E(Y)=\int_{-\infty}^{+\infty} g(x)f_X(x)\mathrm dx}}.$$

因此在求 $Y=g(X)$ 的期望时，只需要知道 $X$ 的概率密度或分布，不需要知道 $Y$ 的概率密度或分布.

::: important 函数变换与数学期望

若 $E[X]=A$，即使 $E[g(X)]$ 存在，一般也不能推出 $E[g(X)]=g(A)$.

:::

### 线性变换

$$\boxed{E(aX+b)=aE(X)+b}.$$
$$\boxed{D(aX+b)=a^2D(X)}.$$

### 可加性

**不需要 $X, Y$ 相互独立**，即可有

$$\boxed{E(X+Y)=E(X)+E(Y)}.$$

$$\boxed{D(X+Y)=D(X)+D(Y)+2\mathrm{Cov}(X,Y)}.$$

当 $X,Y$ **不相关** 时
$$\boxed{D(X+Y)=D(X)+D(Y)}.$$

### 乘积

$$\boxed{E(XY)=E(X)E(Y)+\mathrm {Cov}(X,Y)}.$$

其中 $\mathrm {Cov}(X,Y)$ 是 $X,Y$ 的协方差.

当 $X,Y$ **不相关** 时
$$\boxed{E(XY)=E(X)E(Y)}.$$
**独立** 是比不相关更强的条件.

$X,Y$ 不相关不能推出 $X^2,Y^2$ 不相关，即 $\mathrm {Cov}(X,Y)=0 \nRightarrow$ $\mathrm {Cov}(X^2,Y^2)=0$，当 $X,Y$ 独立时，$X^2,Y^2$ 也独立，因此 
$$\begin{aligned}
D(XY) &= E(X^2Y^2)-[E(XY)]^2
\\&=E(X^2)E(Y^2)-[E(X)]^2[E(Y)]^2
\\&=\left[D(X)+[E(X)]^2\right]\left[D(Y)+[E(Y)]^2\right]-[E(X)]^2[E(Y)]^2
\\&=D(X)D(Y)+D(X)[E(Y)]^2+D(Y)[E(X)]^2
\end{aligned}.$$

当 **$X,Y$ 独立** 时
$$\boxed{D(XY)=D(X)D(Y)+D(X)[E(Y)]^2+D(Y)[E(X)]^2}.$$

::: important 数学期望和方差变换公式

$$\boxed{E(aX+b)=aE(X)+b}.$$
$$\boxed{D(aX+b)=a^2D(X)}.$$
$$\boxed{E(X+Y)=E(X)+E(Y)}.$$

$$\boxed{D(X+Y)=D(X)+D(Y)+2\mathrm{Cov}(X,Y)}.$$
$$\boxed{E(XY)=E(X)E(Y)+\mathrm {Cov}(X,Y)}.$$

$X,Y$ 独立时：

$$\boxed{D(XY)=D(X)D(Y)+D(X)[E(Y)]^2+D(Y)[E(X)]^2}.$$

:::

## 协方差

由上一节的公式
$$D(X+Y)=D(X)+D(Y)+2\mathrm{Cov}(X,Y),$$

代入方差的定义，得到
$$\begin{aligned}
D(X+Y)&=E\left[(X+Y-E(X+Y))^2\right]
\\&=E\left[(X-E(X)+Y-E(Y))^2\right]
\\&=D(X)+D(Y)+2E\left[(X-E(X))(Y-E(Y))\right]
\end{aligned}.$$

因此定义 $X,Y$ 的 **协方差** 为

::: important 协方差定义式

$$\boxed{\mathrm{Cov}(X,Y)=E\left[(X-E(X))(Y-E(Y))\right]}.$$
 
:::

又由
$$\begin{aligned}
D(X+Y)&=E(X^2+Y^2+2XY)-[E(X)+E(Y)]^2
\\&=E(X^2)-[E(X)]^2+E(Y^2)-[E(Y)]^2
\\&\quad+2\left[E(XY)-E(X)E(Y)\right]
\end{aligned},$$

可得到

::: important 协方差计算式2

$$\boxed{\mathrm{Cov}(X,Y)=E(XY)-E(X)E(Y)}.$$

:::

关于协方差，有
$$\boxed{\begin{aligned}
E(XY)&=E(X)E(Y)+\mathrm{Cov}(X,Y)
\\D(X+Y)&=D(X)+D(Y)+2\mathrm{Cov}(X,Y)
\end{aligned}}.$$

### 协方差的性质

::: important 协方差性质

$$\boxed{\mathrm{Cov}(X,X)=D(X)}.$$

**交换律** 
$$\boxed{\mathrm{Cov}(X,Y)=\mathrm{Cov}(Y,X)}.$$

**数乘** 
$$\boxed{\mathrm{Cov}(aX,bY)=ab\,\mathrm{Cov}(X,Y)}.$$

**加法** 
$$\boxed{\mathrm{Cov}(X_1+X_2,Y)=\mathrm{Cov}(X_1,Y)+\mathrm{Cov}(X_2,Y)}.$$

:::

## 相关系数

从上一节可以看出，$\mathrm{Cov}(X,Y)$ 的大小不仅与 $X,Y$ 的相关程度有关，还与 $X,Y$ 本身的取值尺度有关，如 $\mathrm{Cov}(aX,Y)=a\,\mathrm{Cov}(X,Y)$.

因此，当 $D(X),D(Y)$ 均存在且大于 $0$ 时，定义 **相关系数**
$$\boxed{\rho=\dfrac{\mathrm{Cov}(X,Y)}{\sqrt{D(X)}\sqrt{D(Y)}}}.$$


::: important **相关系数的定理**

**（1）** $\boxed{|\rho|\le 1}$.

**（2）若** $\boxed{|\rho|=1}$，**则存在常数 $a,b$，使得** $\boxed{P(Y=aX+b)=1}$，**即 $X,Y$ 几乎必然满足线性关系**.

若 $\rho=0$，称 $X,Y$ **不相关**.

$$\boxed{\begin{aligned}
X,Y\text{ 不相关}&\Longleftrightarrow \rho=0
\\&\Longleftrightarrow \mathrm{Cov}(X,Y)=0
\\&\Longleftrightarrow E(XY)=E(X)E(Y)
\\&\Longleftrightarrow D(X+Y)=D(X)+D(Y)
\end{aligned}}.$$

**$X,Y$ 不相关不能推出 $X,Y$ 独立，二者仍可能存在非线性关系.同时，$X,Y$ 不相关也不能保证 $f(X),g(Y)$ 不相关.例如，即使 $X,Y$ 不相关，$X^2,Y^2$ 也可能相关.**

:::

::: info 例题（2026 深圳·二-3）

设 $D(X)=4$、$D(Y)=9$、$D(2X-Y)=13$，求 $X,Y$ 的相关系数.

由 $13=4D(X)+D(Y)-4\mathrm{Cov}(X,Y)=25-4\mathrm{Cov}(X,Y)$，得 $\mathrm{Cov}(X,Y)=3$，故

$$\boxed{\rho=\dfrac{3}{\sqrt4\sqrt9}=\dfrac12}.$$

:::

