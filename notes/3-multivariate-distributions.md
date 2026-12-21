---
title: 3-多维随机变量问题
category: 
    - 概率论
    - 数学
icon: book
---

# 多维随机变量问题

## 分布函数和分布列、简单分布

### 分布函数、分布列及概率密度

对于连续型二维随机变量 $(X,Y)$，$\boxed{F(x,y)=P(X\le x,Y\le y)}$ 称作 $(X,Y)$ 的 **（联合）分布函数**.联合分布函数在 $(+\infty,+\infty)$ 的极限为 $1$，在其他三个角极限为 $0$.

定义 $\boxed{F_X(x)=F(x,+\infty),F_Y(y)=F(+\infty,y)}$ 为 $(X,Y)$ 关于 $X,Y$ 的 **边缘分布函数**.

若存在 $f(x,y)$ 使得 $\boxed{F(x,y)=\displaystyle\int_{-\infty}^x\int_{-\infty}^yf(u,v)\,\mathrm dv\,\mathrm du}$，称 $f(x,y)$ 为 $(X,Y)$ 的 **（联合）概率密度**.

若 $f(x,y)$ 在某点连续，则有
$$\boxed{\dfrac{\partial^2F}{\partial x\partial y}=f}.$$

定义 $\boxed{f_X(x)=\displaystyle\int_{\mathbb R}f(x,y)\mathrm dy,\,f_Y(y)=\displaystyle\int_{\mathbb R}f(x,y)\mathrm dx}$，称作 $(X,Y)$ 的 **边缘概率密度**.同样地，若 $f_X(x),f_Y(x)$ 在某点连续，则有

$$\boxed{\begin{aligned}
\dfrac{\partial F_X(x)}{\partial x}=f_X(x)\\
\dfrac{\partial F_Y(y)}{\partial y}=f_Y(y)
\end{aligned}}.$$

::: important 由联合密度计算混合矩

设 $(X,Y)$ 的联合概率密度为 $f(x,y)$，$a,b$ 为非负整数.若 $E[|X^aY^b|]<\infty$，则

$$\boxed{E[X^aY^b]=\iint_{\mathbb R^2} x^a y^b f(x,y)\,\mathrm dx\,\mathrm dy}.$$

:::

对于离散型二维随机变量 $(X,Y)$，$\boxed{p_{i,j}=P(X=x_i,Y=y_j)}$ 称作 $(X,Y)$ 的 **（联合）分布列**，则 $\boxed{F(x,y)=\displaystyle\sum_{x_i\le x}\sum_{y_j\le y} p_{i,j}}$ 是 $(X,Y)$ 的 **（联合）分布函数**.

$\boxed{p_{i\cdot}=P(X=x_i)=\displaystyle\sum_{j}P(x_i,y_j)},\,\boxed{p_{\cdot j} =P(Y=y_j)=\displaystyle\sum_{i}P(x_i,y_j)}$ 称作 $(X,Y)$ 的 **边缘分布列**，按照相似的定义也可以定义 **边缘分布函数**，在此不再赘述.

::: info 例题（2025 深圳·四）

设 $(X,Y)$ 的联合概率密度为

$$f(x,y)=\begin{cases}
xe^{-x(1+y)},&x>0,\ y>0,\\
0,&\text{其余}.
\end{cases}$$

求 $X,Y$ 的边缘概率密度.

解：当 $x>0$ 时，$f_X(x)=\displaystyle\int_0^{+\infty}xe^{-x(1+y)}\,\mathrm dy=e^{-x}$；当 $y>0$ 时，$f_Y(y)=\displaystyle\int_0^{+\infty}xe^{-(1+y)x}\,\mathrm dx=\dfrac1{(1+y)^2}$.因此

$$\boxed{f_X(x)=\begin{cases}e^{-x},&x>0,\\0,&x\le0,\end{cases}\qquad
f_Y(y)=\begin{cases}\dfrac1{(1+y)^2},&y>0,\\0,&y\le0.\end{cases}}$$

:::

::: info 例题（2025 深圳·六）

设 $(X,Y)$ 的联合概率密度为

$$f(x,y)=\begin{cases}
12y^2,&0\le y\le x\le1,\\
0,&\text{其余}.
\end{cases}$$

求 $\mathrm{Cov}(X,Y)$ 和 $E(X^2+Y^2)$.

解：对非负整数 $a,b$，统一计算混合矩：

$$E(X^aY^b)=12\int_0^1\int_0^x x^ay^{b+2}\,\mathrm dy\,\mathrm dx
=\dfrac{12}{(b+3)(a+b+4)}.$$

于是 $EX=\dfrac45$，$EY=\dfrac35$，$E(XY)=\dfrac12$，$EX^2=\dfrac23$，$EY^2=\dfrac25$，从而

$$\boxed{\mathrm{Cov}(X,Y)=\dfrac12-\dfrac45\cdot\dfrac35=\dfrac1{50}},\qquad
\boxed{E(X^2+Y^2)=\dfrac23+\dfrac25=\dfrac{16}{15}}.$$

:::

### 联合分布的独立性

::: important 联合分布的独立性

$$
\boxed{\begin{aligned}
&X,Y\text{ 独立}\\
&\Longleftrightarrow F(x,y)=F_X(x)F_Y(y)
   \quad \forall (x,y)\in\mathbb R^2\\
&\Longleftrightarrow f(x,y)=f_X(x)f_Y(y)
   \quad \text{在 }\mathbb R^2\text{ 上几乎处处成立}&\text{（对于连续型随机变量）}\\
&\Longleftrightarrow p_{i,j}=p_{i\cdot}\cdot p_{\cdot j}\quad \forall (i,j)&\text{（对于离散型随机变量）}
\end{aligned}}.
$$

:::

::: info 例题（2026 深圳·二-2）

设 $X,Y$ 相互独立，且 $X\sim E(1)$、$Y\sim E(4)$，求 $P(X<Y)$.

由独立性，联合密度为 $f(x,y)=4e^{-x-4y}$（$x>0,y>0$），其余处为 $0$.因此

$$\boxed{P(X<Y)=\int_0^{+\infty}\int_x^{+\infty}4e^{-x-4y}\,\mathrm dy\,\mathrm dx
=\int_0^{+\infty}e^{-5x}\,\mathrm dx=\dfrac15}.$$

:::

### 二维均匀分布

记平面有界区域为 $G$ 且有面积 $S(G)$，则
$$\boxed{f(x,y)=\dfrac 1{S(G)}},$$
是二维均匀分布的概率密度，称 $(X,Y)$ 在 $G$ 上服从均匀分布.

## 二维正态分布

**若对任意 $a,b\in\mathbb R$，$aX+bY$ 都服从正态分布**（允许方差为 $0$ 的退化情形，且此时 $X,Y$ 本身显然也服从正态分布），则称 $(X,Y)$ 服从二维正态分布，记 $z_x=\dfrac{x-\mu_x}{\sigma_x},z_y=\dfrac{y-\mu_y}{\sigma_y}$，有

$$\boxed{\begin{aligned}
f(x,y)
&=\dfrac1{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[
-\dfrac{z_x^2
-2\rho z_x z_y
+z_y^2}{2(1-\rho^2)}
\right]
\\&=\dfrac1{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[
-\dfrac{\left(\dfrac{x-\mu_X}{\sigma_X}\right)^2
-2\rho\dfrac{(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}
+\left(\dfrac{y-\mu_Y}{\sigma_Y}\right)^2}{2(1-\rho^2)}
\right]
\end{aligned}}.$$

记作 $\boxed{(X,Y)\sim N(\mu_X,\mu_Y;\sigma_X,\sigma_Y;\rho)}$，其中 $\rho$ 是 $X,Y$ 的相关系数 $\dfrac{\mathrm{Cov}(X,Y)}{\sqrt{D(X)D(Y)}}=\dfrac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}$.

### 二维正态分布的性质

::: important 二维正态分布中不相关和独立的等价性

在 $(X,Y)$ 服从二维正态分布的条件下，有

$$\boxed{X,Y\text{ 不相关}\Longleftrightarrow X,Y\text{ 独立}}.$$

:::

二维正态分布有边缘概率密度

$$\boxed{
    \begin{aligned}
    f_X(x)=\dfrac1{\sigma_X\sqrt {2\pi}}\exp\left(-\dfrac{(x-\mu_X)^2}{2\sigma_X^2}\right) \\
    f_Y(y)=\dfrac1{\sigma_Y\sqrt {2\pi}}\exp\left(-\dfrac{(y-\mu_Y)^2}{2\sigma_Y^2}\right)
    \end{aligned}
    }.$$

**也就是说，$X,Y$ 的边缘分布均为正态分布，即**
$$\boxed{\begin{aligned}X\sim N(\mu_X,\sigma_X^2)\\ Y\sim N(\mu_Y,\sigma_Y^2)\end{aligned}}.$$

::: info 例题（2026 深圳·一-2）

设 $(X,Y)\sim N(1,0;1,1;0)$，求 $P(XY-Y<0)$.

由二维正态分布中不相关与独立的等价性，$X-1$ 与 $Y$ 独立，且均服从 $N(0,1)$.故

$$\begin{aligned}
P(XY-Y<0)&=P((X-1)Y<0)\\
&=P(X-1<0)P(Y>0)+P(X-1>0)P(Y<0)\\
&=\dfrac14+\dfrac14=\boxed{\dfrac12}.
\end{aligned}$$

:::

### 二维正态分布公式的推导

显然此时 $X\sim N(\mu_X,\sigma_X^2)$，$Y\sim N(\mu_Y,\sigma_Y^2)$.当 $\sigma_X,\sigma_Y>0$ 时，令

$$Z_X=\dfrac{X-\mu_X}{\sigma_X},\quad Z_Y=\dfrac{Y-\mu_Y}{\sigma_Y}.$$

记 $\rho=\mathrm{Cov}(Z_X,Z_Y)$，即 $X,Y$ 的相关系数，则

$$\begin{aligned}
\mathrm{Cov}(Z_X,Z_Y-\rho Z_X)
&=\mathrm{Cov}(Z_X,Z_Y)-\rho\,\mathrm{Cov}(Z_X,Z_X)
\\&=\rho-\rho D(Z_X)=0
\end{aligned}.$$

因此 $Z_X$ 与 $Z_Y-\rho Z_X$ 不相关.由于二者联合服从二维正态分布，所以 $Z_X$ 与 $Z_Y-\rho Z_X$ 独立.

$$\begin{aligned}
D(Z_Y-\rho Z_X)
&=D(Z_Y)+D(-\rho Z_X)+2\mathrm{Cov}(Z_Y,-\rho Z_X)
\\&=1+\rho^2-2\rho^2=1-\rho^2
\end{aligned}.$$

当 $|\rho|<1$ 时，将 $Z_Y-\rho Z_X$ 标准化，得到

$$V=\dfrac{Z_Y-\rho Z_X}{\sqrt{1-\rho^2}}\sim N(0,1).$$

此时 $Z_X,V$ 相互独立，且都服从标准正态分布，所以它们的联合概率密度为

$$f_1(z_X,v)=\dfrac1{2\pi}\exp\left(-\dfrac{z_X^2+v^2}{2}\right).$$

设 $f(x,y)$ 是 $(X,Y)$ 的联合概率密度，则

$$f_1(z_X,v)\,\mathrm dz_X\,\mathrm dv=f(x,y)\,\mathrm dx\,\mathrm dy.$$

将 $z_X=\dfrac{x-\mu_X}{\sigma_X}$，$v=\dfrac1{\sqrt{1-\rho^2}}\left(\dfrac{y-\mu_Y}{\sigma_Y}-\rho\dfrac{x-\mu_X}{\sigma_X}\right)$ 代入，得到

$$f_1(z_X,v)=\dfrac1{2\pi}\exp\left[
-\dfrac{(x-\mu_X)^2}{2\sigma_X^2}
-\dfrac{\left(\dfrac{y-\mu_Y}{\sigma_Y}-\rho\dfrac{x-\mu_X}{\sigma_X}\right)^2}{2(1-\rho^2)}
\right].$$

又因为

$$\begin{aligned}
\dfrac{\mathrm dz_X\,\mathrm dv}{\mathrm dx\,\mathrm dy}
&=\left|\dfrac{\partial(z_X,v)}{\partial(x,y)}\right|
=\begin{vmatrix}
\dfrac{\partial z_X}{\partial x}&\dfrac{\partial z_X}{\partial y}\\[6pt]
\dfrac{\partial v}{\partial x}&\dfrac{\partial v}{\partial y}
\end{vmatrix}
\\[6pt]&=\begin{vmatrix}
\dfrac1{\sigma_X}&0\\[6pt]
-\dfrac{\rho}{\sigma_X\sqrt{1-\rho^2}}&\dfrac1{\sigma_Y\sqrt{1-\rho^2}}
\end{vmatrix}
=\dfrac1{\sigma_X\sigma_Y\sqrt{1-\rho^2}}
\end{aligned}.$$

代入得

$$f(x,y)=\dfrac1{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[
-\dfrac{(x-\mu_X)^2}{2\sigma_X^2}
-\dfrac{\left(\dfrac{y-\mu_Y}{\sigma_Y}-\rho\dfrac{x-\mu_X}{\sigma_X}\right)^2}{2(1-\rho^2)}
\right].$$

整理得

$$f(x,y)=\dfrac1{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[
-\dfrac{\left(\dfrac{x-\mu_X}{\sigma_X}\right)^2
-2\rho\dfrac{(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}
+\left(\dfrac{y-\mu_Y}{\sigma_Y}\right)^2}{2(1-\rho^2)}
\right].$$

## 随机变量的变换——分布函数法

设 $(X,Y)$ 有联合概率密度 $f_{X,Y}(x,y)$，令 $Z=g(X,Y)$.要确定 $Z$ 的分布，可以使用分布函数法：

1. 确定积分区域 $G_z=\{(x,y)\mid g(x,y)\le z\}$，求分布函数

   $$F_Z(z)=P(Z\le z)=\iint_{G_z} f_{X,Y}(x,y)\,\mathrm dx\,\mathrm dy.$$

2. 若 $Z$ 有概率密度，可由 $f_Z(z)=F_Z'(z)$ 求出.若 $F_Z(z)$ 不易直接算出，也可以尝试将其改写成 $\displaystyle\int_{-\infty}^{z}h(u)\,\mathrm du$ 的形式，从而认出 $f_Z(z)=h(z)$.

### 随机变量的和与差

#### 泊松分布之和

对于离散型随机变量 $X,Y$，令 $Z=X+Y$，则

$$P(Z=k)=\sum_{x+y=k}P(X=x,Y=y).$$

若 $X,Y$ **独立**，则

$$\boxed{P(Z=k)=\sum_{x+y=k}P(X=x)P(Y=y)}.$$

若 $X,Y$ 独立且分别服从泊松分布 $P(\lambda_1),P(\lambda_2)$，则对于 $k=0,1,2,\ldots$，有

$$\begin{aligned}
P(Z=k)
&=\sum_{x=0}^{k}\dfrac{\lambda_1^x}{x!}e^{-\lambda_1}
  \dfrac{\lambda_2^{k-x}}{(k-x)!}e^{-\lambda_2}
\\&=\dfrac{e^{-(\lambda_1+\lambda_2)}}{k!}
  \sum_{x=0}^{k}\dfrac{k!}{x!(k-x)!}\lambda_1^x\lambda_2^{k-x}
\\&=\dfrac{e^{-(\lambda_1+\lambda_2)}}{k!}(\lambda_1+\lambda_2)^k
\end{aligned}.$$

::: important 泊松分布之和

若 $X,Y$ **独立**，且 $X\sim P(\lambda_1)$，$Y\sim P(\lambda_2)$，则

$$\boxed{X+Y\sim P(\lambda_1+\lambda_2)}.$$

:::

**泊松分布之差一般不是泊松分布**.

#### 卷积公式

对于具有联合概率密度的随机变量 $X,Y$，令 $Z=X+Y$.事件 $Z\le z$ 对应直线 $x+y=z$ 下方的半平面：

<!-- latex: width=0.40 -->
![直线 x+y=z 下方的积分区域 x+y≤z](./figures/sum-region.svg)

令 $u=x+y$，交换积分次序，得到

$$\begin{aligned}
F_Z(z)=P(Z\le z)
&=\int_{-\infty}^{+\infty}\left(\int_{-\infty}^{z-x}f_{X,Y}(x,y)\,\mathrm dy\right)\mathrm dx
\\&=\int_{-\infty}^{z}\left(\int_{-\infty}^{+\infty}f_{X,Y}(x,u-x)\,\mathrm dx\right)\mathrm du
\end{aligned}.$$

因此 $Z$ 的概率密度为

$$f_Z(z)=\int_{-\infty}^{+\infty}f_{X,Y}(x,z-x)\,\mathrm dx
=\int_{-\infty}^{+\infty}f_{X,Y}(z-y,y)\,\mathrm dy.$$

当 $X,Y$ **独立** 时，$f_{X,Y}(x,y)=f_X(x)f_Y(y)$，因此得到卷积公式.

::: important 卷积公式

若连续型随机变量 $X,Y$ 独立，令 $Z=X+Y$，则

$$\begin{aligned}\boxed{
f_{Z=X+Y}(z)=(f_X*f_Y)(z)}
&=\int_{-\infty}^{+\infty}f_X(x)f_Y(z-x)\,\mathrm dx
\\&=\int_{-\infty}^{+\infty}f_X(z-y)f_Y(y)\,\mathrm dy
\end{aligned}.$$

显然令 $Y=-X$，$f_Y(y)=f_X(-y)$，所以

$$\begin{aligned}\boxed{
f_{Z=X-Y}(z)=(f_X*f_{-Y})(z)}
&=\int_{-\infty}^{+\infty}f_X(x)f_Y(x-z)\,\mathrm dx
\\&=\int_{-\infty}^{+\infty}f_X(z-y)f_Y(-y)\,\mathrm dy
\end{aligned}.$$

:::

若 $X,Y$ 独立，且 $X\sim N(\mu_X,\sigma_X^2)$，$Y\sim N(\mu_Y,\sigma_Y^2)$，将密度代入卷积公式并配方可得

$$f_Z(z)=\dfrac{1}{\sqrt{2\pi(\sigma_X^2+\sigma_Y^2)}}
\exp\left[-\dfrac{(z-\mu_X-\mu_Y)^2}{2(\sigma_X^2+\sigma_Y^2)}\right].$$

::: info 例题（2025 深圳·五）

设 $(X,Y)$ 的联合概率密度为

$$f(x,y)=\begin{cases}
\dfrac{x+y}{2}e^{-(x+y)},&x>0,\ y>0,\\
0,&\text{其余}.
\end{cases}$$

求 $Z=X+Y$ 的概率密度.

解：直接使用联合密度.当 $z>0$ 时，$x>0$ 且 $z-x>0$ 等价于 $0<x<z$，故

$$f_Z(z)=\int_0^z f(x,z-x)\,\mathrm dx
=\int_0^z\dfrac z2e^{-z}\,\mathrm dx=\dfrac{z^2e^{-z}}2.$$

当 $z\le0$ 时密度为 $0$，所以

$$\boxed{f_Z(z)=\begin{cases}\dfrac{z^2e^{-z}}2,&z>0,\\0,&z\le0.\end{cases}}$$

:::

#### 正态分布之和差

::: important 正态分布之和差

若 $X,Y$ 独立，且 $X\sim N(\mu_X,\sigma_X^2)$，$Y\sim N(\mu_Y,\sigma_Y^2)$，则

$$\boxed{X\pm Y\sim N(\mu_X\pm \mu_Y,\sigma_X^2+\sigma_Y^2)}.$$

:::

### 随机变量的指对数变换

（不在教材要求之中）

若 $X>0$ 几乎处处，$Z=\ln X$，$X$ 的概率密度为 $f_X(x)$，则

$$\begin{aligned}
f_Z(z)
&=\lim_{\Delta z\to0^+}\dfrac{P(e^z\le X<e^{z+\Delta z})}{\Delta z}
\\&=f_X(e^z)\dfrac{\mathrm dx}{\mathrm dz},\qquad x=e^z.
\end{aligned}$$

因此

$$\boxed{f_Z(z)=e^z f_X(e^z)=x f_X(x),\qquad x=e^z}.$$

若 $X\in\mathbb R$，$Z=\exp(X)$，$X$ 的概率密度为 $f_X(x)$，则当 $z>0$ 时，

$$\begin{aligned}
f_Z(z)
&=\lim_{\Delta z\to0^+}\dfrac{P(\ln z\le X\le\ln(z+\Delta z))}{\Delta z}
\\&=f_X(\ln z)\dfrac{\mathrm dx}{\mathrm dz},\qquad x=\ln z.
\end{aligned}$$

因此

$$\boxed{f_Z(z)=\dfrac1z f_X(\ln z)=\dfrac1{e^x}f_X(x),\qquad z>0,\quad x=\ln z}.$$

当 $z\le0$ 时，$f_Z(z)=0$.以上密度等式几乎处处成立.

### 随机变量的积与商

（不在教材要求之中）

::: important 乘除法

设 $(X,Y)$ 有联合概率密度 $f(x,y)$，则

$$\boxed{\begin{aligned}
f_{Z=XY}(z)
&=\int_{-\infty}^{+\infty}f\left(x,\dfrac zx\right)\dfrac1{|x|}\,\mathrm dx
\\&=\int_{-\infty}^{+\infty}f\left(\dfrac zy,y\right)\dfrac1{|y|}\,\mathrm dy
\\
f_{Z=\frac YX}(z)
&=\int_{-\infty}^{+\infty}f(x,xz)|x|\,\mathrm dx
\end{aligned}}.$$

积分中分母为零的点略去.由于 $P(X=0)=0$，商 $Y/X$ 几乎处处有定义.

:::

当 $X,Y$ **独立**时，

$$\boxed{\begin{aligned}
f_{Z=XY}(z)
&=\int_{-\infty}^{+\infty}f_X(x)f_Y\left(\dfrac zx\right)\dfrac1{|x|}\,\mathrm dx
\\&=\int_{-\infty}^{+\infty}f_X\left(\dfrac zy\right)f_Y(y)\dfrac1{|y|}\,\mathrm dy
\\
f_{Z=\frac YX}(z)
&=\int_{-\infty}^{+\infty}f_X(x)f_Y(xz)|x|\,\mathrm dx
\end{aligned}}.$$

> **证明（$Z=XY$ 时）**
>
> **1. 积分法**
>
> $F_Z(z)=P(Z\le z)=P(XY\le z)$.当 $x>0$ 时，$xy\le z$ 等价于 $y\le z/x$；当 $x<0$ 时，等价于 $y\ge z/x$.所以
>
> $$\begin{aligned}
> F_Z(z)
> &=\int_{-\infty}^0\int_{z/x}^{+\infty} f(x,y)\,\mathrm dy\,\mathrm dx
> \\&\quad+\int_0^{+\infty}\int_{-\infty}^{z/x} f(x,y)\,\mathrm dy\,\mathrm dx.
> \end{aligned}$$
>
> 记 $y=v/x$，则 $\mathrm dy=\dfrac1x\,\mathrm dv$.当 $x<0$ 时，换元后积分上下限反向，因此
>
> $$\begin{aligned}
> F_Z(z)
> &=\int_{-\infty}^0\int_z^{-\infty}\dfrac1x f\left(x,\dfrac vx\right)\,\mathrm dv\,\mathrm dx
> \\&\quad+\int_0^{+\infty}\int_{-\infty}^z\dfrac1x f\left(x,\dfrac vx\right)\,\mathrm dv\,\mathrm dx
> \\&=\int_{-\infty}^{+\infty}\int_{-\infty}^z\dfrac1{|x|}f\left(x,\dfrac vx\right)\,\mathrm dv\,\mathrm dx
> \\&=\int_{-\infty}^z\left(\int_{-\infty}^{+\infty}\dfrac1{|x|}f\left(x,\dfrac vx\right)\,\mathrm dx\right)\mathrm dv.
> \end{aligned}$$
>
> 因此
>
> $$f_Z(z)=\int_{-\infty}^{+\infty}\dfrac1{|x|}f\left(x,\dfrac zx\right)\,\mathrm dx.\qquad\square$$

> **2. 对数变换法**
>
> $Z=XY$.先设 $X,Y$ **独立**且几乎处处为正，则 $\ln Z=\ln X+\ln Y$.
>
> 记 $A=\ln X$，$B=\ln Y$，$C=\ln Z$，此时 $A,B,C$ 都取实值，且
>
> $$f_A(a)=e^a f_X(e^a),\qquad f_B(b)=e^b f_Y(e^b).$$
>
> 因为 $C=A+B$，所以
>
> $$\begin{aligned}
> f_C(c)=(f_A*f_B)(c)
> &=\int_{-\infty}^{+\infty}f_A(t)f_B(c-t)\,\mathrm dt
> \\&=\int_{-\infty}^{+\infty}e^t f_X(e^t)e^{c-t}f_Y(e^{c-t})\,\mathrm dt
> \\&=e^c\int_{-\infty}^{+\infty}f_X(e^t)f_Y(e^{c-t})\,\mathrm dt.
> \end{aligned}$$
>
> $Z=\exp(C)$，则当 $z>0$ 时，
>
> $$f_Z(z)=\dfrac1z f_C(\ln z)
> =\int_{-\infty}^{+\infty}f_X(e^t)f_Y\left(\dfrac z{e^t}\right)\,\mathrm dt.$$
>
> 记 $x=e^t$，$t=\ln x$，$\mathrm dt=\dfrac1x\,\mathrm dx$，因此
>
> $$f_Z(z)=\int_0^{+\infty}f_X(x)f_Y\left(\dfrac zx\right)\dfrac1x\,\mathrm dx,\qquad z>0.$$
>
> 若 $X,Y$ 仍独立，但符号不固定，上式是 $X>0,Y>0$ 这一情形对总密度的贡献.其余情形同理，负的变量先取相反数再取对数.
>
> 当 $X,Y$ 均小于 $0$ 时，$Z=XY>0$，这一情形的贡献为
>
> $$\int_0^{+\infty}f_X(-x)f_Y\left(-\dfrac zx\right)\dfrac1x\,\mathrm dx
> =\int_{-\infty}^0 f_X(x)f_Y\left(\dfrac zx\right)\dfrac1{-x}\,\mathrm dx,\qquad z>0.$$
>
> 当 $X>0,Y<0$ 时，$Z=XY<0$，这一情形的贡献为
>
> $$\int_0^{+\infty}f_X(x)f_Y\left(-\dfrac{-z}{x}\right)\dfrac1x\,\mathrm dx
> =\int_0^{+\infty}f_X(x)f_Y\left(\dfrac zx\right)\dfrac1x\,\mathrm dx,\qquad z<0.$$
>
> 当 $X<0,Y>0$ 时，$Z=XY<0$，这一情形的贡献为
>
> $$\int_0^{+\infty}f_X(-x)f_Y\left(-\dfrac zx\right)\dfrac1x\,\mathrm dx
> =\int_{-\infty}^0 f_X(x)f_Y\left(\dfrac zx\right)\dfrac1{-x}\,\mathrm dx,\qquad z<0.$$
>
> 当 $z>0$ 时，把同号的两项相加；当 $z<0$ 时，把异号的两项相加.$\square$

::: info 例题（2026 深圳·六）

设 $X,Y$ 相互独立，均服从 $U(0,a)$，其中 $a>0$.求 $Z=\dfrac XY$ 的概率密度.

$(X,Y)$ 在正方形 $(0,a)^2$ 上均匀分布，$F_Z(z)=P(X\le zY)$ 等于相应区域面积除以 $a^2$.当 $0<z\le1$ 时，该区域为面积 $\dfrac{za^2}{2}$ 的三角形；当 $z>1$ 时，补集为面积 $\dfrac{a^2}{2z}$ 的三角形.因此

$$F_Z(z)=\begin{cases}
0,&z\le0,\\
\dfrac z2,&0<z\le1,\\
1-\dfrac1{2z},&z>1.
\end{cases}$$

求导得

$$\boxed{f_Z(z)=\begin{cases}
0,&z\le0,\\
\dfrac12,&0<z\le1,\\
\dfrac1{2z^2},&z>1.
\end{cases}}$$

:::

### 瑞利分布

若 $X,Y$ 独立且均服从 $N(0,\sigma^2)$，其中 $\sigma>0$，令 $Z=\sqrt{X^2+Y^2}$.当 $z>0$ 时，积分区域是半径为 $z$ 的圆盘.换用极坐标，得

$$\begin{aligned}
F_Z(z)
&=P(X^2+Y^2\le z^2)
=\iint_{x^2+y^2\le z^2}\dfrac{1}{2\pi\sigma^2}\exp\left(-\dfrac{x^2+y^2}{2\sigma^2}\right)\mathrm dx\,\mathrm dy
\\&=\int_0^{2\pi}\int_0^z\dfrac{1}{2\pi\sigma^2}\exp\left(-\dfrac{r^2}{2\sigma^2}\right)r\,\mathrm dr\,\mathrm d\theta
\\&=1-\exp\left(-\dfrac{z^2}{2\sigma^2}\right)
\end{aligned}.$$

::: important 瑞利分布

分布函数与概率密度分别为

$$\boxed{F_Z(z)=\begin{cases}
1-\exp\left(-\dfrac{z^2}{2\sigma^2}\right),& z>0,\\
0,& z\le 0
\end{cases}}.$$

$$\boxed{f_Z(z)=\begin{cases}
\dfrac{z}{\sigma^2}\exp\left(-\dfrac{z^2}{2\sigma^2}\right),& z>0,\\
0,& z\le 0
\end{cases}}.$$

这样的分布称为 **瑞利分布**.

:::

若弹着点相对靶心的两个坐标误差独立且服从同一零均值正态分布，则弹着点到靶心的距离服从瑞利分布.

### 最大值和最小值的分布

若 $X,Y$ **独立**，由 $\max\{X,Y\}\le z$ 等价于 $X\le z$ 且 $Y\le z$，得到

$$F_{\max\{X,Y\}}(z)=P(X\le z,Y\le z)=F_X(z)F_Y(z).$$

同理，$\min\{X,Y\}>z$ 等价于 $X>z$ 且 $Y>z$，因此

$$1-F_{\min\{X,Y\}}(z)=P(X>z,Y>z)=[1-F_X(z)][1-F_Y(z)].$$

::: important 最值分布

设 $X_1,\ldots,X_n$ 相互独立.若 $Z=\max\{X_1,\ldots,X_n\}$，则

$$\boxed{F_Z(z)=\prod_{k=1}^{n}F_{X_k}(z)}.$$

若 $Z=\min\{X_1,\ldots,X_n\}$，则

$$\boxed{1-F_Z(z)=\prod_{k=1}^{n}[1-F_{X_k}(z)]}.$$

:::

### 第 $k$ 小值的分布

设 $X_1,\ldots,X_n$ **独立同分布**，分布函数为 $F_X$.令 $Z=X_{(k)}$，则 $Z\le z$ 等价于至少有 $k$ 个样本值不超过 $z$.恰有 $i$ 个样本值不超过 $z$ 时，有 $C_n^i$ 种位置选法，其余 $n-i$ 个样本值都大于 $z$.因此

$$\boxed{F_Z(z)=P(X_{(k)}\le z)=\sum_{i=k}^n C_n^i[F_X(z)]^i[1-F_X(z)]^{n-i}}.$$

若求 $P(X_{(k)}<z)$，将式中的 $F_X(z)$ 换成 $F_X(z^-)=P(X<z)$.总体分布连续时，两者相同.

::: info 例题（2026 深圳·九）

设 $X_1,X_2,X_3$ 是来自总体 $E(\dfrac12)$ 的简单随机样本，求第二小值 $X_{(2)}$ 的期望.

当 $x>0$ 时，$F_X(x)=1-\exp\left(-\dfrac x2\right)$.由本节分布函数公式，

$$\begin{aligned}
F_{X_{(2)}}(x)&=3F_X(x)^2[1-F_X(x)]+F_X(x)^3\\
&=1-3e^{-x}+2\exp\left(-\dfrac{3x}{2}\right).
\end{aligned}$$

当 $x\le0$ 时分布函数为 $0$.对上式求导得密度 $f_{X_{(2)}}(x)=3e^{-x}-3\exp\left(-\dfrac{3x}{2}\right)$（$x>0$），其余处为 $0$.于是

$$\boxed{E[X_{(2)}]=\int_0^{+\infty}x\left[3e^{-x}-3\exp\left(-\dfrac{3x}{2}\right)\right]\,\mathrm dx
=3-\dfrac{3}{\left(\dfrac32\right)^2}=\dfrac53}.$$

:::

### 随机变量变换的分布定理（概率密度通式）

设 $(X,Y)$ 的联合概率密度为 $f_{X,Y}(x,y)$，且 $P((X,Y)\in A)=1$.设 $\mathbf{G}$ 是从区域 $A$ 到区域 $B$ 的向量变换：

$$(U,V)=\mathbf{G}(X,Y),\qquad (u,v)=\mathbf{G}(x,y)=(g_1(x,y),g_2(x,y)).$$

设 **$\mathbf{G}$ 有逆变换 $\mathbf{H}=\mathbf{G}^{-1}$**，其中 $(x,y)=\mathbf{H}(u,v)=(h_1(u,v),h_2(u,v))$，且 $\mathbf{G},\mathbf{H}$ 均连续可微.这里 $\mathbf{G}$ 必须是 **双射**；例如 $x\mapsto x^2$ 从 $\mathbb R$ 到 $[0,+\infty)$ 就不是双射.

记 $(U,V)$ 的联合概率密度为 $f_{U,V}(u,v)$.对变换前后相互对应的面积元，有

$$f_{X,Y}(x,y)\,\mathrm dx\,\mathrm dy=f_{U,V}(u,v)\,\mathrm du\,\mathrm dv.$$

因此，对应点处的密度满足

$$\boxed{\begin{aligned}
f_{X,Y}(x,y)
&=f_{U,V}(g_1(x,y),g_2(x,y))\left|\dfrac{\partial(u,v)}{\partial(x,y)}\right|
\\
f_{U,V}(u,v)
&=f_{X,Y}(h_1(u,v),h_2(u,v))\left|\dfrac{\partial(x,y)}{\partial(u,v)}\right|
\end{aligned}}.$$

其中两个绝对值分别是正变换与逆变换的雅可比行列式的绝对值.$f_{U,V}(u,v)$ 在 $B$ 外为 $0$.

## 条件分布

对离散型随机变量，若 $P(Y=y)>0$，可直接由条件概率求出 $X$ 在 $Y=y$ 下的分布：

$$F_{X\mid Y}(x\mid y)=\dfrac{P(X\le x,Y=y)}{P(Y=y)}.$$

对连续型随机变量，$P(Y=y)=0$，不能直接用上述比值.在 $f_Y(y)>0$ 且下列极限存在的点，通过缩小 $y$ 附近的区间来求条件分布：

$$\boxed{F_{X\mid Y}(x\mid y)=P(X\le x\mid Y=y)=\lim_{\Delta y\to 0^+}P(X\le x\mid y-\Delta y\le Y\le y+\Delta y)}.$$

条件概率密度与条件分布函数的关系是

$$\boxed{\begin{aligned}
F_{X\mid Y}(x\mid y)&=\int_{-\infty}^x f_{X\mid Y}(u\mid y)\,\mathrm du
\\
f_{X\mid Y}(x\mid y)&=\dfrac{\partial}{\partial x}F_{X\mid Y}(x\mid y)
\quad\text{（在条件概率密度的连续点）}
\end{aligned}}.$$

设 $(X,Y)$ 的联合分布函数为 $F(x,y)$，联合概率密度为 $f(x,y)$.在下列导数存在且 $f_Y(y)>0$ 时，有

$$\begin{aligned}
F_{X\mid Y}(x\mid y)
&=\lim_{\Delta y\to 0^+}\dfrac{P(X\le x,\ y-\Delta y\le Y\le y+\Delta y)}{P(y-\Delta y\le Y\le y+\Delta y)}
\\
&=\lim_{\Delta y\to 0^+}\dfrac{F(x,y+\Delta y)-F(x,y-\Delta y)}{F_Y(y+\Delta y)-F_Y(y-\Delta y)}
\\
&=\dfrac{\partial F(x,y)/\partial y}{F_Y'(y)}
=\int_{-\infty}^x \dfrac{f(u,y)}{f_Y(y)}\,\mathrm du
\end{aligned}.$$

::: important 条件概率密度公式

当相应的边缘概率密度为正时，

$$\boxed{\begin{aligned}
f_{X\mid Y}(x\mid y)&=\dfrac{f(x,y)}{f_Y(y)},\qquad f_Y(y)>0
\\
f_{Y\mid X}(y\mid x)&=\dfrac{f(x,y)}{f_X(x)},\qquad f_X(x)>0
\end{aligned}}.$$

:::

::: info 例题（2026 深圳·五）

已知 $X$ 的概率密度为 $f_X(x)=\dfrac{x+2}{6}$（$0<x<2$，其余处为 $0$）；在 $0<x<2$ 时，$Y$ 给定 $X=x$ 的条件密度为 $f_{Y\mid X}(y\mid x)=\dfrac{1+xy}{1+\dfrac x2}$（$0<y<1$，其余处为 $0$）.求联合密度、$Y$ 的边缘密度及 $X$ 给定 $Y=y$ 的条件密度.

由 $f(x,y)=f_X(x)f_{Y\mid X}(y\mid x)$，得

$$\boxed{f(x,y)=\begin{cases}
\dfrac{1+xy}{3},&0<x<2,\ 0<y<1,\\
0,&\text{其余}.
\end{cases}}$$

对 $x$ 积分，$0<y<1$ 时 $f_Y(y)=\displaystyle\int_0^2\dfrac{1+xy}{3}\,\mathrm dx$，故

$$\boxed{f_Y(y)=\begin{cases}
\dfrac{2(1+y)}3,&0<y<1,\\
0,&\text{其余}.
\end{cases}}$$

仅在 $f_Y(y)>0$，即 $0<y<1$ 时取条件密度，得到

$$\boxed{f_{X\mid Y}(x\mid y)=\dfrac{f(x,y)}{f_Y(y)}=\begin{cases}
\dfrac{1+xy}{2(1+y)},&0<x<2,\\
0,&\text{其余 }x.
\end{cases}\qquad 0<y<1}.$$

:::

### 条件分布与独立性

::: important 条件分布与独立性

当 $X,Y$ **独立** 时，$f(x,y)=f_X(x)f_Y(y)$，且 $F(x,y)=F_X(x)F_Y(y)$.因此在相应的边缘概率密度为正时，条件概率密度等于边缘概率密度：

$$\boxed{f_{X\mid Y}(x\mid y)=f_X(x),\qquad f_{Y\mid X}(y\mid x)=f_Y(y)}.$$

:::

::: info 例题（2025 深圳·二-2）

设 $(X,Y)$ 服从二维正态分布，均值分别为 $\mu_X,\mu_Y$，方差分别为 $\sigma_X^2,\sigma_Y^2$，相关系数为 $0$.求条件概率密度 $f_{X\mid Y}(x\mid y)$.

解：二维正态分布中，不相关等价于独立，故 $X,Y$ 独立，条件密度等于边缘密度：

$$\boxed{f_{X\mid Y}(x\mid y)=f_X(x)
=\dfrac1{\sigma_X\sqrt{2\pi}}\exp\left(-\dfrac{(x-\mu_X)^2}{2\sigma_X^2}\right),\qquad x\in\mathbb R.}$$

:::

### 正态分布的条件分布

设 $(X,Y)$ 服从二维正态分布，$\sigma_X,\sigma_Y>0$，且 $|\rho|<1$.记 $z_x=(x-\mu_X)/\sigma_X$，$z_y=(y-\mu_Y)/\sigma_Y$，则

$$\begin{aligned}
f(x,y)&=\dfrac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}
\exp\left(-\dfrac{z_x^2-2\rho z_x z_y+z_y^2}{2(1-\rho^2)}\right)
\\
f_Y(y)&=\dfrac{1}{\sqrt{2\pi}\sigma_Y}\exp\left(-\dfrac{z_y^2}{2}\right)
\end{aligned}.$$

由条件概率密度公式得

$$\begin{aligned}
f_{X\mid Y}(x\mid y)
&=\dfrac{f(x,y)}{f_Y(y)}
=\dfrac{1}{\sqrt{2\pi}\,\sigma_X\sqrt{1-\rho^2}}
\exp\left(-\dfrac{(z_x-\rho z_y)^2}{2(1-\rho^2)}\right)
\\
&=\dfrac{1}{\sqrt{2\pi}\,\sigma_X\sqrt{1-\rho^2}}
\exp\left(-\dfrac{\left[x-\left(\mu_X+\rho\dfrac{\sigma_X}{\sigma_Y}(y-\mu_Y)\right)\right]^2}{2\sigma_X^2(1-\rho^2)}\right)
\end{aligned}.$$

::: important 正态条件分布

二维正态分布的条件分布仍为正态分布：

$$\boxed{X\mid Y=y\sim N\left(\mu_X+\rho\dfrac{\sigma_X}{\sigma_Y}(y-\mu_Y),\ \sigma_X^2(1-\rho^2)\right)}.$$

交换 $X,Y$ 即可得到 $Y\mid X=x$ 的条件分布.

**当 $\rho=0$ 时，由二维正态分布的性质可知 $X,Y$ 独立.此时 $X\mid Y=y$ 与 $X$ 同分布：**

$$\boxed{X\mid Y=y\sim N(\mu_X,\sigma_X^2)}.$$

:::

