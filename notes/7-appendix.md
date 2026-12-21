---
title: 7-附录
category:
    - 概率论
    - 数学
icon: book
---

<!-- latex: clearpage -->
# 附录

## 分布式、期望和方差

表中概率质量与概率密度在支撑外均为 $0$.

### 离散型

记 $\displaystyle \mathbb N=\{0,1,2,\ldots\}$，$\displaystyle \mathbb N_+=\{1,2,\ldots\}$.

<!-- latex: cols=0.18,0.42,0.35 -->
| 分布 | 分布式 | 期望与方差 |
| --- | --- | --- |
| 退化分布<br>$\displaystyle \delta_a$ | $\displaystyle P(X=a)=1$<br>$\displaystyle x=a$ | $\displaystyle E(X)=a$<br>$\displaystyle D(X)=0$ |
| 0-1 分布<br>$\displaystyle B(1,p)$ | $\displaystyle P(X=0)=1-p,\quad P(X=1)=p$<br>$\displaystyle x\in\{0,1\}$ | $\displaystyle E(X)=p$<br>$\displaystyle D(X)=p(1-p)$ |
| 二项分布<br>$\displaystyle B(n,p)$ | $\displaystyle P(X=k)=C_n^kp^k(1-p)^{n-k}$<br>$\displaystyle k\in[0,n]\cap\mathbb N$ | $\displaystyle E(X)=np$<br>$\displaystyle D(X)=np(1-p)$ |
| 泊松分布<br>$\displaystyle P(\lambda)$ | $\displaystyle P(X=k)=\dfrac{\lambda^k}{k!}e^{-\lambda}$<br>$\displaystyle k\in\mathbb N$ | $\displaystyle E(X)=\lambda$<br>$\displaystyle D(X)=\lambda$ |
| 几何分布<br>$\displaystyle G(p)$ | $\displaystyle P(X=k)=(1-p)^{k-1}p$<br>$\displaystyle k\in\mathbb N_+$ | $\displaystyle E(X)=\dfrac1p$<br>$\displaystyle D(X)=\dfrac{1-p}{p^2}$ |
| 超几何分布<br>$\displaystyle H(n,N,M)$ | $\displaystyle P(X=k)=\dfrac{C_M^kC_{N-M}^{n-k}}{C_N^n}$<br>$\displaystyle k\in[\max(0,n-N+M),\min(n,M)]\cap\mathbb N$ | $\displaystyle E(X)=\dfrac{nM}{N}$<br>$\displaystyle D(X)=n\dfrac MN\left(1-\dfrac MN\right)\dfrac{N-n}{N-1}$ |

超几何的方差公式适用于 $N>1$；$N=1$ 时方差为 $0$.

### 一维连续型

<!-- latex: cols=0.175,0.375,0.40 nobreak-rows=6,7 -->
| 分布 | 分布式 | 期望与方差 |
| --- | --- | --- |
| 均匀分布<br>$\displaystyle U[a,b]$ | $\displaystyle f(x)=\dfrac1{b-a}$<br>$\displaystyle a<x<b$ | $\displaystyle E(X)=\dfrac{a+b}{2}$<br>$\displaystyle D(X)=\dfrac{(b-a)^2}{12}$ |
| 指数分布<br>$\displaystyle E(\lambda)$ | $\displaystyle f(x)=\lambda e^{-\lambda x}$<br>$\displaystyle x>0$ | $\displaystyle E(X)=\dfrac1\lambda$<br>$\displaystyle D(X)=\dfrac1{\lambda^2}$ |
| 正态分布<br>$\displaystyle N(\mu,\sigma^2)$ | $\displaystyle f(x)=\dfrac{1}{\sqrt{2\pi}\,\sigma}\exp\left[-\dfrac{(x-\mu)^2}{2\sigma^2}\right]$<br>$\displaystyle x\in\mathbb R$ | $\displaystyle E(X)=\mu$<br>$\displaystyle D(X)=\sigma^2$ |
| 正态平方[1]<br>$\displaystyle X=Y^2$ | $\displaystyle f_X(x)=\dfrac{f_Y(\sqrt x)+f_Y(-\sqrt x)}{2\sqrt x}$<br>$\displaystyle x>0$ | $\displaystyle E(X)=\mu^2+\sigma^2$<br>$\displaystyle D(X)=2\sigma^4+4\mu^2\sigma^2$ |
| 瑞利分布<br>$\displaystyle \operatorname{Rayleigh}(\sigma)$ | $\displaystyle f(x)=\dfrac{x}{\sigma^2}\exp\left(-\dfrac{x^2}{2\sigma^2}\right)$<br>$\displaystyle x>0$ | $\displaystyle E(X)=\sigma\sqrt{\dfrac\pi2}$<br>$\displaystyle D(X)=\dfrac{4-\pi}{2}\sigma^2$ |
| 卡方分布<br>$\displaystyle \chi^2(\nu)$ | —<br>$\displaystyle x>0$ | $\displaystyle E(X)=\nu$<br>$\displaystyle D(X)=2\nu$ |
| $\displaystyle t$ 分布<br>$\displaystyle t(\nu)$ | —<br>$\displaystyle x\in\mathbb R$ | $\displaystyle E(X)=0\quad(\nu>1)$<br>$\displaystyle D(X)=\dfrac{\nu}{\nu-2}\quad(\nu>2)$ |
| $\displaystyle F$ 分布<br>$\displaystyle F(\nu_1,\nu_2)$ | —<br>$\displaystyle x>0$ | $\displaystyle E(X)=\dfrac{\nu_2}{\nu_2-2}\quad(\nu_2>2)$<br>$\displaystyle D(X)=\dfrac{2\nu_2^2(\nu_1+\nu_2-2)}{\nu_1(\nu_2-2)^2(\nu_2-4)}\quad(\nu_2>4)$ |

- [1] 设 $Y\sim N(\mu,\sigma^2)$、$X=Y^2$，则 $Z=\dfrac{Y-\mu}{\sigma}\sim N(0,1)$.由 $Z^2\sim\chi^2(1)$，得 $E(Z^2)=1$、$D(Z^2)=2$.又 $E(Z)=E(Z^3)=0$，故 $\mathrm{Cov}(Z^2,Z)=0$.因此

  $$\begin{aligned}
  E(X)&=E\bigl[(\sigma Z+\mu)^2\bigr]=\sigma^2+\mu^2,\\
  D(X)&=D\bigl[(\sigma Z+\mu)^2\bigr]=D(\sigma^2 Z^2+2\sigma\mu Z)\\
      &=\sigma^4D(Z^2)+4\sigma^2\mu^2D(Z)+4\sigma^3\mu\mathrm{Cov}(Z^2,Z)\\
      &=2\sigma^4+4\sigma^2\mu^2.
  \end{aligned}$$


### 二维连续型

二维均匀的区域为 $G$、面积为 $S(G)$.二维正态记 $z_x=\dfrac{x-\mu_X}{\sigma_X}$、$z_y=\dfrac{y-\mu_Y}{\sigma_Y}$，其中 $\rho$ 为相关系数，表中密度适用于 $\lvert\rho\rvert<1$.

<!-- latex: cols=0.205,0.39,0.355 -->
| 分布 | 分布式 | 期望与方差 |
| --- | --- | --- |
| 二维均匀分布<br>$\displaystyle U(G)$ | $\displaystyle f(x,y)=\dfrac1{S(G)}$<br>$\displaystyle (x,y)\in G$ | $\displaystyle E(X)=\dfrac{\displaystyle\iint_G x\,\mathrm dA}{S(G)}$<br>$\displaystyle D(X)=\dfrac{\displaystyle\iint_G (x-E(X))^2\,\mathrm dA}{S(G)}$ |
| 二维正态分布<br>$\displaystyle N(\mu_X,\mu_Y;\sigma_X,\sigma_Y;\rho)$ | $\displaystyle f(x,y)=\dfrac{\exp\left[-\dfrac{z_x^2-2\rho z_xz_y+z_y^2}{2(1-\rho^2)}\right]}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}$<br>$\displaystyle (x,y)\in\mathbb R^2$ | $\displaystyle E(X)=\mu_X,\quad E(Y)=\mu_Y$<br>$\displaystyle D(X)=\sigma_X^2,\quad D(Y)=\sigma_Y^2$ |
| 二维正态条件分布 | $X\mid Y=y\sim N\!\left(\mu_X+\rho\dfrac{\sigma_X}{\sigma_Y}(y-\mu_Y),\,\sigma_X^2(1-\rho^2)\right)$ | $\displaystyle E(X\mid Y=y)=\mu_X+\rho\dfrac{\sigma_X}{\sigma_Y}(y-\mu_Y)$<br>$\displaystyle D(X\mid Y=y)=\sigma_X^2(1-\rho^2)$ |


<!-- latex: clearpage -->
## 统计量的分布

各组内为简单随机样本；双样本的两组相互独立.涉及样本方差时，每组样本量至少为 $2$.

### 一般总体

记 $\mu=E(X)$、$\sigma^2=D(X)$、$\mu_4=E[(X-\mu)^4]$，总体分布函数为 $F$.期望和方差公式要求相应的总体矩有限.

<!-- latex: cols=0.36,0.61 -->
| 统计量 | 分布或期望/方差 |
| --- | --- |
| 样本均值 $\bar X$ | $E(\bar X)=\mu$<br>$D(\bar X)=\dfrac{\sigma^2}{n}$ |
| 样本方差 $S^2$ | $E(S^2)=\sigma^2$<br>$D(S^2)=\dfrac1n\left(\mu_4-\dfrac{n-3}{n-1}\sigma^4\right)$ |
| 二阶样本中心矩 $S^{*2}$ | $E(S^{*2})=\dfrac{n-1}{n}\sigma^2$<br>$D(S^{*2})=\left(\dfrac{n-1}{n}\right)^2D(S^2)$ |
| $k$ 阶样本原点矩 $A_k=\dfrac1n\displaystyle\sum_{i=1}^n X_i^k$ | $E(A_k)=E(X^k)$<br>$D(A_k)=\dfrac{D(X^k)}{n}$ |
| 最小值 $X_{(1)}$ | $F_{X_{(1)}}(x)=1-[1-F(x)]^n$ |
| 最大值 $X_{(n)}$ | $F_{X_{(n)}}(x)=F(x)^n$ |
| 第 $k$ 个顺序统计量 $X_{(k)}$ | $F_{X_{(k)}}(x)=\displaystyle\sum_{j=k}^n C_n^j F(x)^j[1-F(x)]^{n-j}$ |

当 $0<\sigma^2<\infty$ 且样本量大时，$\bar X$ 近似服从 $N\!\left(\mu,\dfrac{\sigma^2}{n}\right)$.

### 正态总体

#### 单样本

总体为 $N(\mu,\sigma^2)$，$S$ 为样本标准差.

<!-- latex: cols=0.36,0.61 -->
| 统计量 | 分布或期望/方差 |
| --- | --- |
| 样本均值 $\bar X$ | $N\!\left(\mu,\dfrac{\sigma^2}{n}\right)$ |
| 样本方差 $S^2$ | $\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2(n-1)$ |
| 二阶样本中心矩 $S^{*2}$ | $\dfrac{nS^{*2}}{\sigma^2}\sim\chi^2(n-1)$ |

#### 双样本

总体分别为 $N(\mu_X,\sigma_X^2)$ 和 $N(\mu_Y,\sigma_Y^2)$.

<!-- latex: cols=0.36,0.61 -->
| 统计量 | 分布或期望/方差 |
| --- | --- |
| 双样本均值差 $\bar X-\bar Y$ | $N\!\left(\mu_X-\mu_Y,\dfrac{\sigma_X^2}{n_X}+\dfrac{\sigma_Y^2}{n_Y}\right)$ |

<!-- latex: clearpage -->
### 二项和泊松分布总体

<!-- latex: cols=0.36,0.61 -->
| 统计量 | 分布或期望/方差 |
| --- | --- |
| 二项样本和 $\displaystyle\sum_{i=1}^n X_i$（$X_i\sim B(m,p)$） | $B(nm,p)$；$m=1$ 时就是伯努利试验的成功次数 |
| 泊松样本和 $\displaystyle\sum_{i=1}^n X_i$（$X_i\sim P(\lambda)$） | $P(n\lambda)$ |

二项样本和在 $nm$ 足够大且 $p$ 固定于 $(0,1)$ 时，近似服从 $N(nmp,nmp(1-p))$.

## 枢轴量的分布

记 $S^{*2}$ 为二阶样本中心矩.

### 单个正态总体

<!-- latex: cols=0.38,0.44,0.13 -->
| 对象 | 枢轴量 | 分布 |
| --- | --- | --- |
| 均值 $\mu$（$\sigma^2$ 已知） | $\dfrac{\sqrt n(\bar X-\mu)}{\sigma}$ | $N(0,1)$ |
| 均值 $\mu$（$\sigma^2$ 未知） | $\dfrac{\sqrt n(\bar X-\mu)}{S}$ | $t(n-1)$ |
| 方差 $\sigma^2$（$\mu$ 未知） | $\dfrac{(n-1)S^2}{\sigma^2}=\dfrac{nS^{*2}}{\sigma^2}$ | $\chi^2(n-1)$ |

正态样本中，$\bar X$ 与 $S^2$ 独立.对一般总体，若 $0<\sigma^2<\infty$，第一行的标准化样本均值依分布收敛于 $N(0,1)$.

### 两个正态总体

记 $\nu_X=n_X-1$、$\nu_Y=n_Y-1$、$\nu=\nu_X+\nu_Y$.合并方差为

$$S_w^2=\dfrac{\nu_XS_X^2+\nu_YS_Y^2}{\nu}.$$

<!-- latex: cols=0.38,0.44,0.13 -->
| 对象 | 枢轴量 | 分布 |
| --- | --- | --- |
| 均值差 $\mu_X-\mu_Y$（方差相等但未知） | $\dfrac{(\bar X-\bar Y)-(\mu_X-\mu_Y)}{S_w\sqrt{\dfrac1{n_X}+\dfrac1{n_Y}}}$ | $t(\nu)$ |
| 共同方差 $\sigma^2$（两总体同方差） | $\dfrac{\nu S_w^2}{\sigma^2}$ | $\chi^2(\nu)$ |
| 方差比 $\dfrac{\sigma_X^2}{\sigma_Y^2}$（不要求方差相等） | $\dfrac{S_X^2}{S_Y^2}\cdot\dfrac{\sigma_Y^2}{\sigma_X^2}$ | $F(\nu_X,\nu_Y)$ |

