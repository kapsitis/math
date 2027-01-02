# <lo-sample/> WW.BW.2014.A1

Show that

$$\cos(56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)=\frac{1}{2^{23}}.$$

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We start by rewriting the expression as follows:

$$\cos(56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)=\frac{\sin(56^\circ)\cdot\cos(56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)}{\sin(56^\circ)}.$$

Now, by applying the addition formula $\sin(x)\cos(x)=\sin(2x)/2$, we obtain

$$\begin{aligned}
\frac{\sin(56^\circ)\cdot\cos(56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)}{\sin(56^\circ)}&=\\
&=\frac{\sin(2\cdot56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)}{2\cdot\sin(56^\circ)}.
\end{aligned}$$

We observe that we can do the same trick again. In this way, by applying the addition formula $23$ times, we get

$$\cos(56^\circ)\cdot\cos(2\cdot56^\circ)\cdot\ldots\cdot\cos(2^{23}\cdot56^\circ)=\frac{\sin(2^{24}\cdot56^\circ)}{2^{23}\cdot\sin(56^\circ)}.$$

The last step is to prove that $\sin(2^{24}\cdot56^\circ)=\sin56^\circ$. If we can show that

$$2^{24}\cdot56=360\cdot k+56$$

for some integer $k$, then the desired equality follows by the periodicity of $\sin$. We have

$$k=\frac{2^{24}\cdot56-56}{360}=7\cdot\frac{2^{24}-1}{45},$$

and since $\varphi(45)=24$, the Euler-Fermat theorem implies that $k$ is indeed an integer, as claimed.



# <lo-sample/> WW.BW.2014.A2

Let $a_0,a_1,\ldots,a_N$ be real numbers satisfying $a_0=a_N=0$ and

$$a_{i+1}-2a_i+a_{i-1}=a_i^2$$

for $i=1,2,\ldots,N-1$. Prove that $a_i\leqslant 0$ for $i=1,2,\ldots,N-1$.

<small>

* domain:Alg
* source:Norway
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume the contrary. Then, there is an index $i$ for which $a_i=\max_{0\leqslant j\leqslant N}a_j$ and $a_i>0$. This $i$ cannot be equal to $0$ or $N$, since $a_0=a_N=0$. Thus, from $a_i\geqslant a_{i-1}$ and $a_i\geqslant a_{i+1}$ we obtain $0<a_i^2=(a_{i+1}-a_i)+(a_{i-1}-a_i)\leqslant 0$, which is a contradiction.



# <lo-sample/> WW.BW.2014.A3

Let $a,b,c>0$ and $abc=1$. Prove that

$$\frac{a^{2014}}{1+2bc}+\frac{b^{2014}}{1+2ca}+\frac{c^{2014}}{1+2ab}\geqslant\frac{3}{ab+bc+ca}.$$

<small>

* domain:Alg
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Rewrite it as $\left(\sum\frac{a^{2014}}{1+2bc}\right)\left(\sum\frac{1}{a}\right)\geqslant 3$. Observe that $\frac{a^{2014}}{1+2bc}=\frac{a^{2015}}{a+2}$ and $\sum\frac{1}{a}\geqslant\frac{1}{3}\sum\frac{a+2}{a}$. Thus

$$
\left(\sum\frac{a^{2014}}{1+2bc}\right)\left(\sum\frac{1}{a}\right)\geqslant\frac{1}{3}\left(\sum\frac{a^{2015}}{a+2}\right)\left(\sum\frac{a+2}{a}\right)\geqslant\frac{1}{3}\left(\sum a^{1007}\right)^2\geqslant\frac{1}{3}\cdot9=3.
$$



# <lo-sample/> WW.BW.2014.A4

Real numbers $x$ and $y$ are such that $x^4y^2+y^4+2x^3y+6x^2y+x^2+8\leqslant 0$. Prove that $x\geqslant -1/6$.

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By removing $y^4$ from the left hand side of our inequality, we see that the inequality $x^4y^2+2x^2(x+3)y+x^2+8\leqslant 0$ holds. This is a quadratic inequality with respect to $y$ whose discriminant is equal to $4x^4(6x+1)$. If $x<-1/6$, then the discriminant is negative, so that the left hand side must be positive for each real $y$, a contradiction.



# <lo-sample/> WW.BW.2014.A5

Positive numbers $a$, $b$, $c$ satisfy $\frac{1}{a}+\frac{1}{b}+\frac{1}{c}=3$. Prove the inequality

$$\frac{1}{\sqrt{a^3+b}}+\frac{1}{\sqrt{b^3+c}}+\frac{1}{\sqrt{c^3+a}}\leqslant\frac{3}{\sqrt{2}}.$$

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Apply a lot of AM-GM inequalities:

$$\begin{aligned}
\frac1{\sqrt{a^3+b}}+\frac1{\sqrt{b^3+c}}+\frac1{\sqrt{c^3+a}}
&\leqslant \frac1{\sqrt{2a\sqrt{ab}}}+\frac1{\sqrt{2b\sqrt{bc}}}+\frac1{\sqrt{2c\sqrt{ca}}}=\\
&=\frac1{\sqrt2}\left(\frac{\sqrt{a\sqrt{ab}}}{a\sqrt{ab}}+\frac{\sqrt{b\sqrt{bc}}}{b\sqrt{bc}}+\frac{\sqrt{c\sqrt{ca}}}{c\sqrt{ca}}\right)\leqslant\\
&\leqslant\frac1{2\sqrt2}\left(\frac{a+\sqrt{ab}}{a\sqrt{ab}}+\frac{b+\sqrt{bc}}{b\sqrt{bc}}+\frac{c+\sqrt{ca}}{c\sqrt{ca}}\right)=\\
&=\frac1{2\sqrt2}\left(3+\frac1{\sqrt{ab}}+\frac1{\sqrt{bc}}+\frac1{\sqrt{ca}}\right)=\\
&=\frac1{2\sqrt2}\left(3+\frac{\sqrt{ab}}{ab}+\frac{\sqrt{bc}}{bc}+\frac{\sqrt{ca}}{ca}\right)\leqslant\\
&\leqslant\frac1{2\sqrt2}\left(3+\frac{a+b}{2ab}+\frac{b+c}{2bc}+\frac{c+a}{2ac}\right)=\frac3{\sqrt2}.
\end{aligned}$$



# <lo-sample/> WW.BW.2014.A6

Let $a$, $b$, and $c$ be positive real numbers with $1+a+b+c=2abc$. Prove the inequality

$$\frac{ab}{1+a+b}+\frac{bc}{1+b+c}+\frac{ca}{1+c+a}\geqslant\frac{3}{2}.$$

<small>

* domain:Alg
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We set $x=\frac1a+1$, $y=\frac1b+1$, and $z=\frac1c+1$. Then we have the identity

$$\begin{aligned}
\frac{ab}{a+b+1}&=\frac{ab(1+c)}{(1+a+b)(1+c)}=\frac{ab+abc}{1+a+b+c+ac+bc}\\
&=\frac{ab+abc}{2abc+ac+bc}=\frac{\frac1c+1}{\frac1a+1+\frac1b+1}=\frac{z}{x+y}.
\end{aligned}$$

Similarly, we can prove $\frac{bc}{b+c+1}=\frac{x}{y+z}$ and $\frac{ca}{c+a+1}=\frac{y}{z+x}$.  
Thus the assertion is equivalent to Nesbitt’s inequality $\frac{z}{x+y}+\frac{x}{y+z}+\frac{y}{z+x}\geqslant\frac32$.


## Solution-2

Adding $1+1+1=3$ to both sides, the inequality we seek to show is seen to be equivalent to

$$\frac{(1+a)(1+b)}{1+a+b}+\frac{(1+b)(1+c)}{1+b+c}+\frac{(1+c)(1+a)}{1+c+a}\geqslant\frac92.$$

In other words, we are to prove that the arithmetic mean of the three fractions on the left hand side is at least $\frac32$. To this end it suffices to check that their harmonic mean is at least $\frac32$, i.e., that

$$2\geqslant\frac{1+a+b}{(1+a)(1+b)}+\frac{1+b+c}{(1+b)(1+c)}+\frac{1+c+a}{(1+c)(1+a)}.$$

Curiously, this always holds with inequality. Indeed, a straightforward computation reveals that the expression on the right hand side equals

$$\begin{aligned}
&\frac{(1+a+b)(1+c)+(1+b+c)(1+a)+(1+c+a)(1+b)}{(1+a)(1+b)(1+c)}\\
&=\frac{3+3(a+b+c)+2(ab+bc+ca)}{1+(a+b+c)+(ab+bc+ca)+abc}=2,
\end{aligned}$$

where in the last step we have used the assumption $1+a+b+c=2abc$.

### Comment

Both solutions may easily continued to show that equality holds if and only if $a=b=c=\frac{1+\sqrt3}{2}$.



# <lo-sample/> WW.BW.2014.A7

Let $a_0,a_1,\ldots,a_N$ be real numbers where $a_0=a_N=0$. Prove the inequality

$$a_1^2+a_2^2+\cdots+a_{N-1}^2\leqslant C\left((a_1-a_0)^2+(a_2-a_1)^2+\cdots+(a_N-a_{N-1})^2\right),$$

where $C=\frac{N^2}{4}$.

*Note for organizers:* $C$ can be improved. The optimal factor is $C=(4\sin^2(\pi/2N))^{-1}$.

<small>

* domain:Alg
* source:Norway
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $b_i=a_i-a_{i-1}$, and note that $a_0=a_N=0$ implies $a_i=\sum_{k=1}^i b_k=-\sum_{k=i+1}^N b_k$.

**Case 1:** $C=\frac{N^2}{4}$.

Split the left hand side of

$$a_1^2+a_2^2+\cdots+a_{N-1}^2\leqslant \frac{N^2}{4}\left((a_1-a_0)^2+(a_2-a_1)^2+\cdots+(a_N-a_{N-1})^2\right)$$

into two parts $L_1=\sum_{i=1}^{M-1}a_i^2$, and $L_2=\sum_{i=M}^{N-1}a_i^2$, where $M=\lceil\frac N2\rceil$ and let $R=\sum_{i=1}^N b_i^2$.

Now, for $i<M$ we have by QM-AM

$$a_i^2=\left(\sum_{k=1}^i b_k\right)^2\leqslant i\sum_{k=1}^i b_k^2\leqslant iR.$$

Therefore

$$L_1=\sum_{i=1}^{M-1}a_i^2\leqslant\sum_{i=1}^{M-1}iR=\frac{M(M-1)}2R.$$

For $i\geqslant M$ we use the same technique, but “from the other side”

$$a_i^2=\left(\sum_{k=i+1}^N b_k\right)\leqslant(N-i)\sum_{k=i+1}^N b_k^2\leqslant(N-i)R.$$

So

$$L_2=\sum_{i=M}^{N-1}a_i^2\leqslant\sum_{i=M}^{N-1}(N-i)R=\frac{(N-M)(N-M+1)}2R.$$

The sum of our two equalities is

$$L_1+L_2\leqslant\frac{(N-M)(N-M+1)+M(M-1)}2R.$$

Recalling that $M=\lceil\frac{N}{2}\rceil$, and checking the two cases $N$ odd and $N$ even, we see that

$$\frac{(N-M)(N-M+1)+M(M-1))}{2}\leqslant\frac{N^2}{4}.$$

**Case 2:** $C=\frac{N^2}{8}+\frac{N}{4}$.

Split both sides of

$$a_1^2+a_2^2+\cdots+a_{N-1}^2\leqslant\frac{N^2}{4}\left((a_1-a_0)^2+(a_2-a_1)^2+\cdots+(a_N-a_{N-1})^2\right)$$

into two parts $L_1=\sum_{i=1}^{M-1}a_i^2$, $L_2=\sum_{i=M}^{N-1}a_i^2$, $R_1=\sum_{i=1}^{M-1}b_i^2$, $R_2=\sum_{i=M}^{N}b_i^2$, where $M=\lceil\frac{N}{2}\rceil$.

Now, for $i<M$ we have by QM-AM

$$a_i^2=\left(\sum_{k=1}^{i}b_k\right)^2\leqslant i\sum_{k=1}^{i}b_k^2\leqslant iR_1.$$

Therefore

$$L_1=\sum_{i=1}^{M-1}a_i^2\leqslant\sum_{i=1}^{M-1}iR_1=\frac{M(M-1)}{2}R_1.$$

For $i\geqslant M$ we use the same technique, but “from the other side”

$$a_i^2=\left(\sum_{k=i+1}^{N}b_k\right)\leqslant(N-i)\sum_{k=i+1}^{N}b_k^2\leqslant(N-i)R_2.$$

So

$$L_2=\sum_{i=M}^{N-1}a_i^2\leqslant\sum_{i=M}^{N-1}(N-i)R_2=\frac{(N-M)(N-M+1)}{2}R_2.$$

The sum of our two equalities is

$$\begin{aligned}
L_1+L_2&\leqslant\frac{M(M-1)}{2}R_1+\frac{(N-M)(N-M+1)}{2}R_2\\
&\leqslant\max\left\{\frac{M(M-1)}{2},\frac{(N-M)(N-M+1)}{2}\right\}(R_1+R_2)
\end{aligned}$$

Recalling that $M=\lceil\frac{N}{2}\rceil$, and checking the two cases $N$ odd and $N$ even, we see that

$$\max\left\{\frac{M(M-1)}{2},\frac{(N-M)(N-M+1)}{2}\right\}\leqslant\frac{N^2}{8}+\frac{N}{4}.$$

**Case 3:** $C=(4\sin^2(\pi/2N))^{-1}$ **(Sketch of proof).**

The right hand side $\sum_{i=1}^{N}(a_i-a_{i-1}^2)$ expands to

$$\sum_{i=1}^{N-1}2a_i^2-a_i a_{i-1}-a_i a_{i+1}=-\mathbf{a}^{\top}B\mathbf{a},$$

where $\mathbf{a}=[a_1,\ldots,a_{N-1}]^{\top}$, and $B$ is the $(N-1)\times(N-1)$ discrete Laplacian matrix. $B$ is symmetric negative definite, and its eigenvalues can be calculated. The smallest (in absolute value) eigenvalue is $-4\sin(\pi/2N)^2$.



# <lo-sample/> WW.BW.2014.A8

For fixed positive integers $a$ and $b$, find all strictly increasing functions $f$ from positive integers to positive integers such that, for any positive integer $n>a$,

$$f(f(n-a)+n)=n+b.$$

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no such functions

</small>

## Solution-1

**Answer:** There are no such functions.

Observe that $f(n)\geqslant n$ for each $n$, since $f$ is strictly increasing. Consequently, $n+b=f(f(n-a)+n)\geqslant f(n-a)+n$. Hence, $b\geqslant f(n-a)\geqslant n-a$ holds for each positive integer $n>a$, which is impossible.



# <lo-sample/> WW.BW.2014.A9

Find all functions $f$ defined on all real numbers and taking real values such that

$$f(f(y))+f(x-y)=f(xf(y)-x)$$

for all real numbers $x$, $y$.

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$

</small>

## Solution-1

**Answer:** $f(x)=0$.

Substituting $x=y=0$ to the original equality gives $f(f(0))+f(0)=f(0)$, implying

$$f(f(0))=0. \tag{1}$$

Taking $x=\frac{f(0)}{2}$ and $y=f(0)$ in the original equality gives

$$f(f(f(0)))+f\left(-\frac{f(0)}{2}\right)=f\left(\frac{f(0)}{2}\cdot f(f(y))-\frac{f(0)}{2}\right).$$

Applying $(1)$ here leads to $f(0)+f\left(-\frac{f(0)}{2}\right)=f\left(-\frac{f(0)}{2}\right)$ which implies

$$f(0)=0. \tag{2}$$

Furthermore, substitute $y=0$ into the original equation. We obtain $f(f(0))+f(x)=f(xf(0)-x)$, which in the light of $(2)$ reduces to

$$f(x)=f(-x) \tag{3}$$

for all $x$. Finally, substitute $x=0$ into the original equation. In the light of $(2)$ and $(3)$, we obtain $f(f(y))+f(y)=0$, i.e.,

$$f(f(y))=-f(y) \tag{4}$$

for all real numbers $y$. Now, for all $y$,

$$\begin{aligned}
f(y)&=-f(f(y)) &&\text{(by $(4)$)}\\
&=f(f(f(y))) &&\text{(by $(4)$)}\\
&=f(-f(y)) &&\text{(by $(4)$)}\\
&=f(f(y)) &&\text{(by $(3)$)}\\
&=-f(y), &&\text{(by $(4)$)}
\end{aligned}$$

implying $f(y)=0$.



# <lo-sample/> WW.BW.2014.A10

Let $f:\mathbb{R}\to\mathbb{R}$ be a strictly increasing function, and $f(x)>x$ for every $x$. Assume that

$$f(x)+f^{-1}(x)=2x$$

for all $x\in\mathbb{R}$. Show that $f(x)=x+f(0)$ for all $x\in\mathbb{R}$.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Set $g(x)=f(x)-x$. Then $g(x)>0$ for all $x$. Let $g(x)=c$ for some $x$. So $f(x)=x+c$. Then $x=f^{-1}(x+c)$, $2x+2c=f(x+c)+f^{-1}(x+c)=f(x+c)+x$, and $g(x+c)=f(x+c)-(x+c)=c$. By induction, then $g(x+kc)=c$ for $k\in\mathbb{N}$.

We show that $g$ only assumes one value. Since $g(0)=f(0)$, this value then has to be $f(0)$. Assume $g(x_0)=a$ for some $x_0$ and let $0<b<a$. Set $d=a-b$. Now for $x_0\leqslant x'<x_0+d$ we have $f(x')\geqslant f(x)$ and $g(x')=f(x')-x'>f(x_0)-(x_0+d)=g(x)-d=a+b-a=b$. So $g$ does not take the value $b$ in the interval $[x_0,x_0+d[$. Now assume that $g$ does not take the value $b$ in the interval $[x_0+(k-1)d,x_0+kd[$ for some $k\geqslant 1$. Let $x'\in[x_0+kd,x_0+(k+1)d[$. Then $x'+b\in[x_0+a+(k-1)d,x_0+a+kd[$. But $g(x_0+a)=a$, and the induction hypothesis, which can be applied to the situation where the $x$-axis has been shifted by $a$, shows that $f(x'+b)$ cannot be $b$. But if $f(x')=b$, then $f(x'+b)=b$. So $f$ does not take the value $b$ in $[x_0+kd,x_0+(k+1)d]$. By induction, $f$ does not take the value $b$ for any $x>x_0$. If $f(x_1)=b$, then $f(x_1+kb)=b$ for all $k$, which clearly leads to a contradiction.

The assumption $f(x)>x$ might be removed, but the proof might be somewhat more complicated.



# <lo-sample/> WW.BW.2014.A11

A function $f$ defined on the set of real numbers $\mathbb{R}$ and taking nonnegative real values satisfies the condition

$$f(x+y)\leqslant 2\max\{f(x),f(y)\}$$

for all $x,y\in\mathbb{R}$. Is it true that for each positive integer $k$ the inequality

$$f(x_1+\cdots+x_k)\leqslant 2\bigl(f(x_1)+\cdots+f(x_k)\bigr)$$

holds for all $x_1,\ldots,x_k\in\mathbb{R}$?

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

**Answer:** Yes.

The required inequality obviously holds for $k=1$. For $k\geqslant 2$ we will prove the next (stronger) inequality

$$\frac{f(x_1+\cdots+x_k)}{2}\leqslant f(x_1)+\cdots+f(x_k)-\min\{f(x_1),\ldots,f(x_k)\}\tag{1}$$

for arbitrary $x_1,\ldots,x_k\in\mathbb{R}$.

The proof is by induction on $k$. For $k=2$ we have

$$\frac{f(x_1+x_2)}{2}\leqslant\max\{f(x_1),f(x_2)\}=f(x_1)+f(x_2)-\min\{f(x_1),f(x_2)\},$$

which is $(1)$. Suppose that $(1)$ holds for some $k\geqslant 2$. Take any $x_1,\ldots,x_{k+1}\in\mathbb{R}$. Without restriction of generality we may assume that

$$f(x_1)\leqslant f(x_2)\leqslant f(x_3)\leqslant\ldots\leqslant f(x_{k+1}).\tag{2}$$

As the minimum among $f(x_j)$, $1\leqslant j\leqslant k+1$, is $f(x_1)$, in order to prove $(1)$ for $k+1$ (and so complete the induction step) it remains to show that

$$\frac{f(x_1+x_2+x_3+\cdots+x_{k+1})}{2}\leqslant f(x_2)+f(x_3)+\cdots+f(x_{k+1}).\tag{3}$$

Applying $(1)$ to the list of $k$ numbers $x_1+x_2,x_3,\ldots,x_{k+1}$ we obtain

$$\frac{f(x_1+x_2+x_3+\cdots+x_{k+1})}{2}\leqslant f(x_1+x_2)+f(x_3)+\cdots+f(x_{k+1})-M,\tag{4}$$

where, by $(1)$ and $(2)$,

$$M=\min\{f(x_1+x_2),f(x_3),\ldots,f(x_{k+1})\}=\min\{f(x_1+x_2),f(x_3)\}.$$

In case $f(x_1+x_2)\leqslant f(x_3)$, we have $M=f(x_1+x_2)$, so the right hand side of $(4)$ equals $f(x_3)+\cdots+f(x_{k+1})$. This implies $(3)$. In the alternative case, $f(x_1+x_2)>f(x_3)$, we have $M=f(x_3)$. Then the right hand side of $(4)$ equals $f(x_1+x_2)+f(x_4)+\cdots+f(x_{k+1})$ (the terms $f(x_4),\ldots,f(x_{k+1})$ appear only for $k\geqslant 3$). By the condition on $f$ and $(2)$, we obtain

$$f(x_1+x_2)\leqslant 2\max\{f(x_1),f(x_2)\}=2f(x_2)\leqslant f(x_2)+f(x_3),$$

which yields $(3)$ too.



# <lo-sample/> WW.BW.2014.A12

Given positive real numbers $a$, $b$, $c$, $d$ that satisfy equalities

$$a^2+d^2-ad=b^2+c^2+bc \qquad \text{and} \qquad a^2+b^2=c^2+d^2,$$

find all possible values of the expression $\frac{ab+cd}{ad+bc}$.

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$\frac{\sqrt3}{2}$

</small>

## Solution-1

**Answer:** $\frac{\sqrt{3}}{2}$.

Let $A_1BC_1$ be a triangle with $A_1B=b$, $BC_1=c$ and $\angle A_1BC_1=120^\circ$, and $C_2DA_2$ be another triangle with $C_2D=d$, $DA_2=a$ and $\angle C_2DA_2=60^\circ$. By the law of cosines and the assumption $a^2+d^2-ad=b^2+c^2+bc$, we have $A_1C_1=A_2C_2$. Thus the two triangles can be put together to form a quadrilateral $ABCD$ with $AB=b$, $BC=c$, $CD=d$, $DA=a$ and $\angle ABC=120^\circ$, $\angle CDA=60^\circ$. Then $\angle DAB+\angle BCD=360^\circ-(\angle ABC+\angle CDA)=180^\circ$.

Suppose $\angle DAB>90^\circ$; then $\angle BCD<90^\circ$ whence $a^2+b^2<BD^2<c^2+d^2$, contradicting the assumption $a^2+b^2=c^2+d^2$. By symmetry, $\angle DAB<90^\circ$ also leads to contradiction. Hence $\angle DAB=\angle BCD=90^\circ$. Now calculate the area of $ABCD$ in two ways; on one hand, it equals $\frac12ad\sin60^\circ+\frac12bc\sin120^\circ$ or $\frac{\sqrt{3}}4(ad+bc)$; on the other hand, it equals $\frac12ab+\frac12cd$ or $\frac12(ab+cd)$. Consequently,

$$\frac{ab+cd}{ad+bc}=\frac{\frac{\sqrt{3}}4}{\frac12}=\frac{\sqrt{3}}2.$$


## Solution-2

**Answer:** $\frac{\sqrt{3}}{2}$.

(This is the only submitted problem when the organizers decided to change the subject from **Geometry**, as proposed, to **Algebra** and gave this alternative solution.)

Setting $T^2=a^2+b^2=c^2+d^2$, where $T>0$, we can write

$$a=T\sin\alpha,\quad b=T\cos\alpha,\quad c=T\sin\beta,\quad d=T\cos\beta$$

for some $\alpha,\beta\in(0,\pi/2)$. With this notation, the first equality gives

$$\sin^2\alpha+\cos^2\beta-\sin\alpha\cos\beta=\sin^2\beta+\cos^2\alpha+\cos\alpha\sin\beta.$$

Hence, $\cos(2\beta)-\cos(2\alpha)=\sin(\alpha+\beta)$. Since $\cos(2\beta)-\cos(2\alpha)=2\sin(\alpha-\beta)\sin(\alpha+\beta)$ and $\sin(\alpha+\beta)\neq0$, this yields $\sin(\alpha-\beta)=1/2$. Thus, in view of $\alpha-\beta\in(-\pi/2,\pi/2)$ we deduce that $\cos(\alpha-\beta)=\sqrt{1-\sin^2(\alpha-\beta)}=\sqrt{3}/2$.

Now, observing that $ab+cd=\frac{T^2}{2}(\sin(2\alpha)+\sin(2\beta))=T^2\sin(\alpha+\beta)\cos(\alpha-\beta)$ and $ad+bc=T^2\sin(\alpha+\beta)$, we obtain $(ab+cd)/(ad+bc)=\cos(\alpha-\beta)=\sqrt{3}/2$.



# <lo-sample/> WW.BW.2014.A13

Does there exist a positive integer $m$ and a polynomial $P(x)$ with real coefficients for which $x^m+x+2=P(P(x))$ for all real $x$?

<small>

* domain:Alg
* source:Finland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** No.

The case $m=1$ is trivial, since in that case the only possibility is $P(x)=Ax+B$ for some integers $A$ and $B$, but by comparing the coefficients we see that $A^2=2$, a contradiction. Now let $m>1$. It is well-known that $a-b\mid P(a)-P(b)$ (this is seen directly by writing out $P(a)-P(b)$ or by noticing that $a\equiv b\pmod{a-b}$ implies $P(a)\equiv P(b)\pmod{a-b}$). Therefore for all integers $x$

$$P(P(x))-x\equiv P(P(x))-P(x)\equiv 0\pmod{P(x)-x},$$

so

$$P(x)-x\mid x^m+2.$$

for all integers $x$ (by convention, $0$ divides $0$ and no other integer, but this case does not occur in what follows). The divisibility relation gives in particular $P(0)\in\{\pm1,\pm2\}$, $P(1)\in\{-2,0,2,4\}$.

First assume $P(0)=1$. Then $P(1)=P(P(0))=2$, so $P(2)=P(P(1))=4$, which is impossible as $P(2)\equiv P(0)\equiv 1\pmod 2$.

Second let $P(0)=-1$. Then $P(-1)=2$, and moreover $P(2)=P(P(-1))=(-1)^m+1\equiv 0\pmod 2$, which is again a contradiction.

Third let $P(0)=2$. In this case $P(2)=P(P(0))=2$, so $2=P(P(2))=2^m+4$, a contradiction.

Finally let $P(0)=-2$. We have $P(-2)=P(P(0))=2$, so $P(2)=P(P(-2))=(-2)^m$. This implies $(-2)^m-2\mid 2^m+2$. If $m$ is even, this can only happen for $m\leqslant 2$. The case $m=1$ was impossible and $m$, which is the degree of $P(P(x))$, must be a perfect square, so $m\neq 2$. If $m$ is odd, we have $P(-1)+1\mid 1$, so $P(-1)\in\{-2,0\}$. If $P(-1)=0$, then $2=P(0)=-2$; absurd. If $P(-1)=-2$, we get $P(-2)=P(P(-1))=0$, and then $P(0)=P(P(-2))=-2^m$. As $P(0)=-2$, we get $m=1$, so there are no solutions.


## Solution-2

**Answer:** No.

We notice that there exists a polynomial $Q(x)$ with integer coefficients of the form $x^m+2=(P(x)-x)Q(x)$. Indeed, if $a(x)$ and $b(x)$ are polynomials, then the polynomial $a(x)-b(x)$ divides the polynomial $P(a(x))-P(b(x))$ by the same argument as before, and from this it follows that $P(x)-x$ divides the polynomial $x^m+2$. On the other hand, $x^m+2$ is irreducible in the set of polynomials with integer coefficients by the well-known Eisenstein’s criterion for the prime $2$ (or one can just assume $x^m+2=$ $(a_rx^r+\ldots+a_0)(b_sx^s+\ldots+b_0)$ and compare the coefficients modulo $2$ to get a contradiction). Now $P(x)-x$ is a divisor of the polynomial $x^m+2$, so $m=1$ or $P(x)-x$ is constant. In either case, $m=1$, and this was easily seen to be a contradiction.



# <lo-sample/> WW.BW.2014.A14

Prove that, for any positive integers $d$ and $m$, a polynomial of degree $d$ with real coefficients cannot be expressed by a product of $m$ periodic functions. (A function $f:\mathbb{R}\to\mathbb{R}$ is called *periodic* if there exists a constant $T=T(f)>0$ such that $f(x+T)=f(x)$ for all $x\in\mathbb{R}$.)

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Suppose first that a nonconstant polynomial $p$ has a real root, say, at $x=x_0$ and $p(x)=f_1(x)\cdots f_m(x)$ with periodic $f_i$, $i=1,\ldots,m$. Then at least one function $f_i$ is zero at $x=x_0$. If $T=T(f_i)>0$ is a period of $f_i$, then $f_i(x_0+kT)=f_i(x_0+(k-1)T)=\cdots=f(x_0)=0$ for each $k\in\mathbb{N}$. Hence, $p(x_0+kT)=0$ for every $k\in\mathbb{N}$. This is impossible, since $p$ cannot have infinitely many roots.

Assume next that $p$ has no real roots. Consider a class $K$ of functions $\mathbb{R}\to\mathbb{R}$ that are nonconstants and can be written as $p_1/p_2$, where $p_1,p_2$ are polynomials with real coefficients having no real roots. (In particular, selecting $p_2=1$ and $p_1=p$, we see that $p\in K$.) We first claim that if $q(x)\in K$ and $a>0$, then $q(x+a)/q(x)\in K$.

To prove the claim observe that if $q(x)=p_1(x)/p_2(x)$, then $q(x+a)/q(x)$ is a quotient of two polynomials without real roots $p_1(x+a)p_2(x)$ and $p_2(x+a)p_1(x)$. These two polynomials have the same degree and the same leading coefficient. Thus, if their quotient were equal to a constant $c$ (for all $x\in\mathbb{R}$), then $c=1$, and so $q(x+a)=q(x)$ for all $x\in\mathbb{R}$. Then, $q(x+ka)=q(x)$ for all $k\in\mathbb{N}$ and all $x\in\mathbb{R}$, so, in particular, $q(ka)=q(0)$. This implies that the polynomial $p_2(x)(q(x)-q(0))$ has a root at $x=ak$ for each $k\in\mathbb{N}$. This is only possible when $q(x)-q(0)=0$ for all $x\in\mathbb{R}$. Thus, $q(x)$ is a constant. Then, by the definition of $K$, $q\notin K$, a contradiction. This completes the proof of the claim.

Now, by induction on $m$, we will show that no $q\in K$ can be expressed by a product of $m$ periodic functions. Firstly, by the above claim, each $q\in K$ is not periodic, so $m$ cannot be $1$. Assume that no $q\in K$ can be expressed by a product of less than $m$ periodic functions, where $m\geqslant 2$, but some $q\in K$ can be written as $q(x)=f_1(x)\cdots f_m(x)$ with some periodic functions $f_1,\ldots,f_m$. Select $a>0$ as a period of $f_m$, so that $f_m(x+a)=f_m(x)$ for all $x\in\mathbb{R}$. Dividing $q(x+a)=f_1(x+a)\cdots f_m(x+a)$ by $q(x)=f_1(x)\cdots f_m(x)$ (none of the functions $f_i$ is zero at a real $x$, since $q(x)\neq 0$ for all $x\in\mathbb{R}$) we find that

$$\frac{q(x+a)}{q(x)}=\frac{f_1(x+a)}{f_1(x)}\cdots\frac{f_{m-1}(x+a)}{f_{m-1}(x)}.$$

By the above claim, the left hand side belongs to $K$ and is a product of $m-1$ periodic functions $f_i(x+a)/f_i(x)$, $i=1,\ldots,m-1$, which is impossible, by our assumption. This completes the proof.



# <lo-sample/> WW.BW.2014.C1

We are to paint $n$ seats in a row, each red or green. We call painting odd, if each monochromatic sequence is of odd length. By monochromatic sequence we mean a sequence of seats in one color, which is bounded by seats of the other color or a wall. Count how many ways of odd painting are there.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$2f_n$, where $f_n$ is the $n$-th Fibonacci number

</small>

## Solution-1

**Answer:** $2f_n$, where $f_n$ is the $n$-th element of the Fibonacci sequence.

Let $g_k,r_k$ be the numbers of possible odd paintings of $k$ seats such that the first seat is painted green or red respectively. Obviously $g_k=r_k$ for any $k$. Note that $g_k=r_{k-1}+g_{k-2}=g_{k-1}+g_{k-2}$ as $r_{k-1}$ is the number of odd paintings with first seat green and second seat red and $g_{k-2}$ is the number of odd paintings with first and second seats green. What is more $g_1=g_2=1$, so $g_k$ is $k$-th element of Fibonacci sequence. Hence $g_n+r_n=2f_n$.



# <lo-sample/> WW.BW.2014.C2

Let $V$ be the ”corner” shape that consists of three unit squares (Figure 1) and let $F_n$ be the $n$th Fibonacci number. Prove that there exists a figure on a square grid that has exactly $F_n$ tilings into shapes $V$. For example, $2 \times 3$ rectangle has exactly two tilings (Figure 2).

![](WW.BW.2014.C2.png)

Figure 1: Shape $V$

![](WW.BW.2014.C2-2.png)

Figure 2

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider the sequence of figures $A_1, B_1, A_2, B_2, \ldots$ shown in Figure 3:

![](WW.BW.2014.C2A.png)

Figure 3: Figures $A_1$, $B_1$, $A_2$ and $B_2$

Let $a_1, b_1, a_2, b_2, \ldots$ be the number of tilings for them. One can see that $a_1 = 2$ (Figure 4), $b_1 = 3$, $a_n = a_{n-1} + b_{n-1}$ (Figure 5 top row) and $b_n = a_n + b_{n-1}$ (Figure 5 bottom row). Red dots show the cell for which we are considering both possible coverings with $V$ and black ”corners” denote forced moves. Therefore the sequence $a_1, b_1, a_2, b_2, a_3, \ldots$ is exactly the sequence of Fibonacci numbers without first two numbers $1$. Figure $V$ itself has exactly $1$ tiling.

![](WW.BW.2014.C2B.png)

Figure 4

![](WW.BW.2014.C2C.png)

Figure 5

### Note

It is possible to find a figure that has $n$ tilings for any number $n$ (not only Fibonacci numbers), but the construction is more complex.



# <lo-sample/> WW.BW.2014.C3

Let $p_1, \ldots, p_{30}$ be a permutation of numbers $1, 2, \ldots, 30$. For how many permutations the equality $\sum_{k=1}^{30}|p_k-k|=450$ holds?

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$(15!)^2$

</small>

## Solution-1

**Answer:** $(15!)^2$.

Let us define pairs $(a_i,b_i)$ such that $\{a_i,b_i\}=\{p_i,i\}$ and $a_i\geqslant b_i$. Then for every $i=1,\ldots,30$ we have $|p_i-i|=a_i-b_i$ and

$$\sum_{i=1}^{30}|p_i-i|=\sum_{i=1}^{30}(a_i-b_i)=\sum_{i=1}^{30}a_i-\sum_{i=1}^{30}b_i.$$

It is clear that the sum $\displaystyle\sum_{i=1}^{30}a_i-\sum_{i=1}^{30}b_i$ is maximal when

$$\{a_1,a_2,\ldots,a_{30}\}=\{16,17,\ldots,30\}\quad\text{and}\quad\{b_1,b_2,\ldots,b_{30}\}=\{1,2,\ldots,15\}$$

and the maximal value equals $2(16+\cdots+30-1-\cdots-15)=450$. The number of such permutations is $(15!)^2$.



# <lo-sample/> WW.BW.2014.C4

A rectangle of size $m \times n$ consisting of $m \cdot n$ squares of size $1 \times 1$ is given. Compute the sum of areas of all subrectangles consisting of some of the $m \cdot n$ squares.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{m(m+1)(m+2)n(n+1)(n+2)}{36}$

</small>

## Solution-1

**Answer:**

$$\frac{m(m+1)(m+2)n(n+1)(n+2)}{36}.$$

For each square $1 \times 1$ we will count by how many rectangles it is consisted. Take a square from $i$-th column and $j$-th row. It is consisted by $i(m-i+1)j(n-j+1)$ rectangles, as we may choose one of $i$ lines on the left side of the square to be the left side of a rectangle, one of $(m-i+1)$ lines on the right to be the right side and similarly with top and bottom sides. Then the sum of areas is equal to:

$$\begin{aligned}
\sum_{i=1}^{m}\sum_{j=1}^{n} i(m-i+1)j(n-j+1)
&= \left(\sum_{i=1}^{m} i(m-i+1)\right)\left(\sum_{j=1}^{n} j(n-j+1)\right) = \\
&= \frac{m(m+1)(m+2)}{6}\cdot\frac{n(n+1)(n+2)}{6}.
\end{aligned}$$

The equality $\sum_{j=1}^{n} j(n-j+1)=\frac{n(n+1)(n+2)}{6}$ is true as both sides are the number of choices of three numbers from the set $\{1,2,\ldots,n+2\}$. It may be also proved by induction.



# <lo-sample/> WW.BW.2014.C5

Let $n \geqslant 4$ be an even integer. In how many ways can one select four different positive integers $k$, $1 \leqslant k \leqslant n$, so that the sum of two of the chosen numbers equals the sum of the other two?

<small>

* domain:Comb
* source:Finland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{(n-2)(2n^2-5n)}{24}$

</small>

## Solution-1

**Answer:**

$$\frac{(n-2)(2n^2-5n)}{24}.$$

Letting $a$ be the smallest and $b$ the largest of the chosen numbers, the sum in the problem has to be $a+b$. So given $a$ and $b$, the other numbers $c$ and $d$ have to satisfy $a<c,d<b$ and $c+d=a+b$. For the smaller of $c$, $d$, say $c$, one can take any number larger than $a$ but smaller than the average of $a$ and $b$, and the choice $c$ uniquely determines $d$. So if $b-a=2p+1$ or $b-a=2p+2$, there are $p$ possible choices of $c$. Assume $n=2m$. Then the largest possible $b-a=2m-1=2(m-1)+1$, and there is just one possible pair $(a,b)=(1,2m)=(1,n)$. For $b-a=n-q$ there are $q$ possible pairs $(a,b)$. The $p$ possible choices of $c$ thus appear when $q=n-2p-2$ and $q=n-2p-1$, or altogether in $2n-4p-3$ cases. So the total number of choices is

$$\begin{aligned}
\sum_{p=1}^{m-2}(2n-4p-3)p+m-1
&=(2n-3)\sum_{p=1}^{m-2}p-4\sum_{p=1}^{m-2}p^2+m-1\\
&=\frac12(2n-3)(m-2)(m-1)-\frac46(m-2)(m-1)(2m-3)+(m-1).
\end{aligned}$$

Using $2m=n$, the last sum is easily simplified into

$$\frac{(n-2)(2n^2-5n)}{24}.$$

The restriction "$n$ even" can be removed, but then there are two essentially similar but slightly different sums to be done. "$n$ odd" would be infinitesimally easier, because there would not be the single last term.



# <lo-sample/> WW.BW.2014.C6

A square-shaped pizza with a side length $30\,\mathrm{cm}$ is cut into pieces. All cuts are parallel to the sides, and the total length of them is $240\,\mathrm{cm}$. Show that there is a piece which has an area at least $36\,\mathrm{cm}^2$.

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $s_1,\ldots,s_n$ be areas of the pieces, and $p_1,\ldots,p_n$ their perimeters. Then $\sum p_i=4\cdot 30+2\cdot 240=600$, and $\sum s_i=900$.

Let the smallest rectangle that can be drawn around the $i$-th piece of pizza have sides $a_i$ and $b_i$. Then

$$\sqrt{s_i}\leqslant\sqrt{a_i b_i}\leqslant\frac{a_i+b_i}{2}\leqslant\frac{p_i}{4}.$$

Thus

$$\sum s_i\leqslant\max\sqrt{s_i}\cdot\sum\sqrt{s_i}\leqslant\max\sqrt{s_i}\cdot\sum\frac{p_i}{4}=\max\sqrt{s_i}\cdot 600/4=150\max\sqrt{s_i}.$$

Hence $\max\sqrt{s_i}\geqslant 900/150=6$ entailing that there is a piece with an area at least $36\,\mathrm{cm}^2$.



# <lo-sample/> WW.BW.2014.C7

Two players play a game on an $N \times N$ board. The players alternately mark a cell in such a way that there is never a diagonal on the board containing two marked cells. For which $N > 0$ does the starting player have a winning strategy?

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For all odd $N$

</small>

## Solution-1

**Answer:** For $N$ is odd.

We call the starting player $A$ and the other player $B$.

If $N$ is even $B$ has a winning strategy by symmetry. Every time $A$ places a mark on cell $(a,b)$, $B$ marks the cell $(N-a+1,b)$. Since $N$ is even $N-a+1 \neq a$ for any $a$. Further every cell in a diagonal going through $(N-a+1,b)$ has the form $(N-a+1 \pm l,b+l)$ for some $l \in \mathbb{Z}$, and if any such cell is marked, then so (by symmetry) is $(a \pm l,b+l)$, which lies on a diagonal going through $(a,b)$. Thus $(a,b)$ is a legal move if and only if $(N-a+1,b)$ is a legal move. Thus $B$ can make a move for every move by $A$, and since the game is finite $B$ wins.

If $N$ is odd $A$ has a winning strategy by symmetry. $A$ starts by marking the center cell of the board, and after that whenever $B$ plays at $(a,b)$, $A$ marks the cell $(N+1-a,N+1-b)$. The two marks cannot lie on the same diagonal, since that diagonal would then also contain the center cell. Further since the board is symmetric around the center cell, the move $(a,b)$ is legal if and only if the move $(N+1-a,N+1-b)$ is legal. So $A$ can make a move for every move by $B$, and since the game is finite, $A$ wins.



# <lo-sample/> WW.BW.2014.C8

Albert and Betty play the following game. There are two bowls on a table; a red bowl and a blue bowl. At the beginning of the game there are $100$ blue balls in the red bowl and $100$ red balls in the blue bowl. In each turn a player must take one of the following moves:

a) Take two balls of different colors from one bowl and throw the balls away.

b) Take two red balls from the blue bowl and put them in the red bowl.

c) Take two blue balls from the red bowl and put them in the blue bowl.

They take turns alternately, and Albert starts. The player who first take the last red ball from the blue bowl or the last blue ball from the red bowl wins. Determine who has a winning strategy.

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:Betty has a winning strategy

</small>

## Solution-1

**Answer:** Betty has a winning strategy.

Betty follows this strategy: If Albert makes move b), then Betty makes move c) and vice verse. If Albert makes move a) from one bowl, Betty makes move a) from the other bowl. The only exception of this rule is if Betty can make a winning move, that is a move where she removes the last blue ball from the red bowl, or the last red ball from the blue bowl. In this case she makes her winning move.

First we prove that it is possible to follow this strategy. Let

$$\begin{aligned}
b &= (\#\text{ blue balls in the blue bowl}, \#\text{ red balls in the blue bowl})\\
r &= (\#\text{ red balls in the red bowl}, \#\text{ blue balls in the red bowl}).
\end{aligned}$$

At the beginning $b=r=(100,0)$. If $b=r$ and Albert takes a move b), then it must be possible for Betty to take a move c) and again leave a situation where $b=r$ to Albert. The same happens when Albert takes a move c). If $b=r$ and Albert takes a move a) from one bowl, then it is possible for Betty to take a move a) from the other bowl and again leave a situation where $b=r$. Hence by following this strategy Betty always leaves a situation to Albert where $b=r$ if she is not taking a winning move.

Now we prove that using this strategy Betty wins. Assume that at some point Albert wins, that is he takes a winning move. Since $r=b$ before the move, we must have $b=r=(1,s)$, $s\geqslant 1$, or $b=r=(2,t)$ before the move. But that means that either $b$ or $r$ was $(1,s)$, $s\geqslant 1$, or $(2,t)$ when Betty made her last move, but that is a contradiction because in this situation Betty would have taken a winning move, and the game would have stopped. Hence Betty wins.

Notice that there is one situation from which no legal move is possible, and that is $b=r=(1,0)$. When Betty follows the above strategy, this situation will never occur.



# <lo-sample/> WW.BW.2014.C9

What is the least number of cells that must be marked on an $n \times n$ board such that there is no series of diagonal cells of length $> \frac{n}{2}$ without a mark?

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$n$

</small>

## Solution-1

**Answer:** $n$.

For any $n$ it is possible to set $n$ marks on the board and get the desired property, if they are simply put on every field on row $\lceil \frac{n}{2} \rceil$. We now show that $n$ is also the minimum amount of marks needed.

If $n$ is odd there are $2n$ series of diagonal cells with length $> \frac{n}{2}$ and both end cells on the edge of the board, and since every mark on the board can at most lie on two of these diagonals, it is necessary to set at least $n$ marks to have a mark on every one of them.

If $n$ is even there are $2n-2$ series of diagonal cells with length $> \frac{n}{2}$ and both end cells on the edge of the board. We call one of these diagonals even if every coordinate $(x,y)$ on it satisfies $2 \mid x-y$ and odd else. It can easily be seen that this is well defined. Now by symmetry there are equally many odd and even diagonals, so there must be $n-1$ of each. Any mark set on the board can at most sit on two diagonals and these two have to be of the same kind. Thus we will need $\frac{n}{2}$ marks for the even diagonals, since there are $n-1$ of them, and $2 \nmid n-1$, and similarly we need $\frac{n}{2}$ marks for the the odd diagonals. So we need at least $n$ marks to get the desired property.



# <lo-sample/> WW.BW.2014.C10

There is a big crowd of boys and girls. Is it always possible to give them hats of $100$ colors (everybody gets one hat) such that if some boy is familiar with at least $2014$ girls then all these girls have hats of at least $2$ colors and the same for girls holds: if some girl is familiar with at least $2014$ boys then all these boys have hats of at least $2$ colors?

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** No.

Let $D=100$, $p=2014$ for clarity. We take a set $S_1$ consisting of $(p-1)D+1$ elements as the first part of graph $G$ (“boys”). As the second part $S_2$ of $G$ (“girls”), we take the set of all $p$-element samplings from $S_1$ and join every such sampling with all its elements in $S_1$. If we try to color $G$ with $D$ colors, then by the Dirichlet principle in the set $S_1$ one can find $p$ vertices of the same color and this means that for correspondent $p$-element sampling in $S_2$ the condition does not hold.



# <lo-sample/> WW.BW.2014.C11

Is it possible to subdivide a convex $2014$-gon, by means of diagonals that do not intersect, into triangles, in such a way that each vertex be incident to an odd number of triangles?

<small>

* domain:Comb
* source:Sweden
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

No, it is not possible. First, note that each triangulated polygon can be *bicoloured*: The triangles may each be assigned either of two colours, black and white, in such a way that the colours alternate (i. e. adjacent triangles have opposite colours). This is easily shown inductively, since a triangulated polygon can be cut into two smaller ones across a diagonal.

It is clear that a triangulated polygon has an odd number of triangles incident at each vertex if and only if its edges are uniformly coloured in a single colour.

We now prove that, if $n$ is not divisible by $3$ (which $2014$ clearly isn’t), there exists no triangulated $n$-gon having an odd number of triangles incident at each vertex. For, towards a contradiction, consider the smallest such $n$-gon, and, without loss of generality, suppose its edges to be black.

We first assume there exists a diagonal cutting the $n$-gon into two smaller polygons $P$ and $Q$, neither of which is a triangle. Say the two pieces have $p$ and $q$ vertices, respectively, where $p,q\geqslant 4$ and $p+q-2=n$.

Since the two triangles adjacent at the cutting line have opposing colours, one of the pieces, say $P$, will have received a black edge at the cut, and so will still have all its edges coloured black. The other, $Q$, will have a white edge exposed at the cut line, to which we now adjoin a black triangle. Call this augmented polygon $Q'$. Both $P$ and $Q'$ will then be bicoloured with black edges. Since $P$ and $Q'$ have $p<n$ and $q+1<n$ vertices, respectively, our hypothesis on the minimality of $n$ may be applied to show that both numbers $p$ and $q+1$ are divisible by $3$. But then so is $n=p+(q+1)-3$.

Hence all diagonals of the $n$-gon cut off a triangle. This can only happen if $n\leqslant 6$, and it is easy to verify that a square and a pentagon cannot be triangulated in the manner stipulated.



# <lo-sample/> WW.BW.2014.C12

$G$ and $G'$ are graphs (without loops and multiple edges) on the same set of $100$ vertices. Two vertices are connected by an edge in the graph $G'$ iff the sum of their degrees in the graph $G$ is at least $100$. The graph $G'$ has a Hamiltonian cycle (i.e. a cycle of length $100$ that passes through all the vertices). Prove that $G$ also has a Hamiltonian cycle.

*Possible adaptation.* There are $100$ cities in some country. Some pairs of cities are connected by (two-sided) flights of the company “Super-Air”. The number of “Super-Air” flights that start in the city is called its importance. The company “Concur-Air” establishes (two-sided) flights between every two cities whose total importance is at least $100$. It happens that there exists closed round trip of “Concur-Air” flights that visit one time every city in the country. Prove that “Super-Air” has an analogous round trip also.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Lemma.** *Let a graph $H$ has $100$ vertices and contains a Hamiltonian path (not cycle) that starts at the vertex $A$ and ends in $B$. If the sum of degrees of vertices $A$ and $B$ is at least $100$, then the graph $H$ contains a Hamiltonian cycle.*

*Proof.* Let $N=\deg A$, then $\deg B\geq 100-N$. Let us number the vertices along the Hamiltonian path: $C_1=A$, $C_2$, $\ldots$, $C_{100}=B$. Let $C_p$, $C_q$, $C_r$, $\ldots$ be $N$ vertices which are connected directly with $A$. Consider $N$ preceding vertices: $C_{p-1}$, $C_{q-1}$, $C_{r-1}$, $\ldots$. Since the remaining part of the graph $H$ contains $100-N$ vertices (including $B$) and $\deg B\geq 100-N$, we conclude that at least one vertex under consideration, say $C_{r-1}$, is connected directly with $B$. Then

$$A=C_1\to C_2\to\cdots\to C_{r-1}\to B=C_{100}\to C_{99}\to\cdots\to C_r\to A$$

is a Hamiltonian cycle.

**Solution.** Now let us solve the problem. Assume that there is no a Hamiltonian cycle in the graph $G$. Consider arbitrary two vertices $A$ and $B$ not connected by an edge in the graph $G$ but connected in $G'$. The latter means that $\deg A+\deg B\geq 100$ in the graph $G$. Let us add edge $AB$ to the graph $G$. By the lemma there was no a Hamiltonian path from $A$ to $B$ in the graph $G$. Therefore the graph $G$ still does not contain a Hamiltonian cycle after adding the new edge. By repeating of this operation we will obtain that all the vertices connected by an edge in the graph $G'$ are connected also in the graph $G$ and at the same moment the graph $G$ has no a Hamiltonian cycle (in contrast with $G'$). A contradiction.



# <lo-sample/> WW.BW.2014.G1

Let $\Gamma$ be the circumcircle of acute triangle $ABC$. The perpendicular to $AB$ from $C$ meets $AB$ at $D$ and $\Gamma$ again at $E$. The bisector of angle $C$ meets $AB$ at $F$ and $\Gamma$ again at $G$. The line $GD$ meets $\Gamma$ again at $H$ and the line $HF$ meets $\Gamma$ again at $I$. Prove that $AI = EB$.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since $CG$ bisects $\angle ACB$, we have $\angle AHG=\angle ACG=\angle GCB$. Thus, from the triangle $ADH$ we find that $\angle HDB=\angle HAB+\angle AHG=\angle HCB+\angle GCB=\angle GCH$. It follows that a pair of opposite angles in the quadrilateral $CFDH$ are supplementary, whence $CFDH$ is a cyclic quadrilateral. Thus, $\angle GCE=\angle FCD=\angle FHD=\angle IHG=\angle ICG$. In view of $\angle ACG=\angle GCB$ we obtain $\angle ACI=\angle ECB$, which implies $AI=EB$.

![](WW.BW.2014.G1A.png)



# <lo-sample/> WW.BW.2014.G2

Let $ABC$ be a triangle with circumcircle $\omega$. Let $D$, $E$ and $F$ be points on the sides $BC$, $CA$ and $AB$ such that the circumcircle of the triangle $DEF$ touches $\omega$ at $A$. Let $G$ and $H$ be the intersection points of the circumcircles of the triangles $BDE$ and $CDF$ with $\omega$ (different from $B$, $C$), respectively. Prove that the lines $GE$ and $HF$ intersect on $AD$.

<small>

* domain:Geom
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The dilation which maps the circumcircle of the triangle $DEF$ onto $\omega$ maps $E$ and $F$ to $C$ and $B$, respectively. Hence $EF$ is parallel to $BC$. Let $X$ be the intersection point of $AD$ with $\omega$ (different from $A$), let $Y$ be the intersection point of $AD$ with $GE$ and let $Z$ be the intersection point of $AD$ with $HF$. Then $\angle GXA = \angle GBA = \angle CBA - \angle CBG = \angle EFA - \angle DBG = \angle EDA - \angle DEX = \angle EYD = \angle GYA$, i.e. $X$ and $Y$ agree. Similarly one shows that $X$ and $Z$ agree. In conclusion, $AD$, $GE$ and $HF$ intersect on $\omega$.

![](WW.BW.2014.G2A.png)



# <lo-sample/> WW.BW.2014.G3

Triangle $ABC$ is given. Let $M$ be a midpoint of segment $AB$ and $T$ be a midpoint of arc $BC$ not containing $A$ of circumcircle of $ABC$. Let $K$ be a point inside triangle $ABC$ such that $MATK$ is an isosceles trapezoid with $AT\parallel MK$. Show that $AK = KC$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $TK$ intersects circumcircle of $ABC$ in points $T,S$. Then $\angle ABS=\angle ATS=\angle BAT$ so $ASBT$ is trapezoid. So $MK\parallel AT\parallel SB$ and $M$ is a midpoint of $AB$ thus $K$ is a midpoint of $TS$. But $\angle TAC=\angle BAT=\angle ATS$ so $ACTS$ is an inscribed trapezoid, so it is isosceles. Therefore $KA=KC$ as $K$ is a midpoint of $TS$.



# <lo-sample/> WW.BW.2014.G4

Points $X,Y,Z$ lie on a line $k$ in this order. Let $\omega_1,\omega_2,\omega_3$ be three circles of diameters $XZ,XY,YZ$, respectively. Line $l$ passing through point $Y$ intersects $\omega_1$ at points $A$ and $D$, $\omega_2$ at $B$ and $\omega_3$ at $C$ in such manner that points $A,B,Y,C,D$ lie on $l$ in this order. Prove that $AB = CD$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $E$ be the second intersection of line $XB$ with circle $\omega_1$ and $F$ be the second intersection of line $ZC$ with $\omega_1$. Note that $\angle XEZ=\angle ZFX=90^\circ$. What is more $XE\parallel ZF$ as $XE\perp BC\perp ZE$. Hence $XEZF$ is a rectangle and $AD\perp XE$, so $AB=CD$.



# <lo-sample/> WW.BW.2014.G5

Let $ABCD$ be a square inscribed in circle $\omega$ and let $P$ be a variable point on shorter arc $AB$ of $\omega$. Let $CP\cap BD = R$ and $DP\cap AC = S$. Show that triangles $ARB$ and $DSR$ have equal areas.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $T=PC\cap AB$. Then $\angle BTC=90^\circ-\angle PCB=90^\circ-\angle PDB=90^\circ-\angle SBD=\angle BSC$, thus points $B,S,T,C$ are concyclic. So $\angle TSC=90^\circ$, and therefore $TS\parallel BD$. Hence

$$[DSR]=[DTR]=[DTB]-[TBR]=[CTB]-[TBR]=[CRB]=[ARB],$$

where $[\mathcal F]$ denotes the area of $\mathcal F$.



# <lo-sample/> WW.BW.2014.G6

Let $ABC$ be a triangle with $AB \ne AC$. The angle bisector of $\angle BAC$ intersects $BC$ in $D$. The circle with diameter $AD$ intersects $AC$ again in $P$, and $BC$ again in $Q$. The point $R \ne Q$ lies on the line parallel to $AD$ through $Q$. Suppose that $AQ = AR$. Prove that the points $B$, $P$, $Q$, and $R$ lie on a common circle.

<small>

* domain:Geom
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $g$ be the exterior angle bisector of $\angle BAC$. Consider the reflection about $g$. As $QR$ is parallel to $AD$, and hence orthogonal to $g$, the condition $AQ = AR$ implies that this reflection maps $Q$ to $R$. It is clear that the reflection maps $B$ and $P$ to some points $B'$ on $AC$ and $P'$ on $AB$, respectively. As $PP'B'B$ is an isosceles trapezium, there exists a circle $\omega$ passing through its vertices.

![](WW.BW.2014.G6A.png)

Suppose that $D$ lies between $C$ and $Q$, the other case being similar. Notice that $AD \parallel PP'$, as both of these lines are orthogonal to $g$. We now have

$$\angle DQP = \angle DAP = \angle DAC = \angle BAD = \angle BP'P,$$

which implies that $Q$ lies on $\omega$. As the reflection at $g$ preserves $\omega$, the point $R$ also lies on $\omega$. Hence the four points $B$, $P$, $Q$, and $R$ lie on a common circle.


## Solution-2

Again we suppose $AB < AC$ for definiteness. Since

$$\begin{aligned}
\angle PQR + \angle BAQ &= \angle PQA + \angle AQR + \angle BAQ = \angle PDA + \angle QAD + \angle BAQ\\
&= \angle PDA + \angle BAD = \angle PDA + DAP = 90^\circ,
\end{aligned}$$

we have

$$\angle PQR=\angle CBA. \tag{1}$$

It follows from Thales’ theorem that the triangles $AQC$ and $DPC$ are similar, whence

$$\frac{AQ}{DP}=\frac{AC}{DC}.$$

By the angle bisector theorem and $AQ=AR$ this entails

$$\frac{AR}{DP}=\frac{AB}{BD}.$$

Moreover

$$\begin{aligned}
\angle RAB&=\angle RAQ-\angle BAQ=180^\circ-2\angle QAD-\angle BAQ=180^\circ-2\angle BAD+\angle BAQ\\
&=\angle CBA+\angle ACB+\angle BAQ=90^\circ+\angle ACB=\angle PDB,
\end{aligned}$$

so the triangles $RAB$ and $PDB$ are similar. Consequently we have $\angle ABR=\angle QBP$, and hence also $\angle PBR=\angle CBA$. Together with $(1)$ this shows that the points $B$, $P$, $Q$, and $R$ are indeed concyclic.



# <lo-sample/> WW.BW.2014.G7

Let $ABCD$ be a convex quadrilateral such that the line $BD$ bisects the angle $ABC$. Suppose that the circumcircle of triangle $ABC$ intersects the sides $AD$ and $CD$ in the points $P$ and $Q$, respectively. The line through $D$ and parallel to $AC$ intersects the lines $BC$ and $BA$ at the points $R$ and $S$, respectively. Prove that the points $P$, $Q$, $R$ and $S$ lie on a common circle.

<small>

* domain:Geom
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since $\angle SDP=\angle CAP=\angle RBP$, the quadrilateral $BRDP$ is cyclic (see Figure 1). Similarly, the quadrilateral $BSDQ$ is cyclic. Let $X$ be the second intersection point of the segment $BD$ with the circumcircle of the triangle $ABC$. Then

$$\angle AXB=\angle ACB=\angle DRB,$$

and moreover $\angle ABX=\angle DBR$. It means that triangles $ABX$ and $DBR$ are similar. Thus

$$\angle RPB=\angle RDB=\angle XAB=\angle XPB,$$

which implies that the points $R$, $X$ and $P$ are collinear. Analogously, we show that the points $S$, $X$ and $Q$ are collinear.

Thus we obtain $RX\cdot XP=DX\cdot XB=SX\cdot XQ$, which proves that the points $P$, $Q$, $R$ and $S$ lie on a common circle.

![](WW.BW.2014.G7A.png)

Figure 1


## Solution-2

If $AB = BC$, then the points $R$ and $S$ are symmetric to each other with respect to the line $BD$. Also the points $P$ and $Q$ are symmetric to each other with respect to the line $BD$. Therefore $RSPQ$ is an isosceles trapezoid and the claim follows.

So assume that $AB \neq BC$. Denote by $\omega$ the circumcircle of the triangle $ABC$ (see Figure 2). Since the lines $AC$ and $SR$ are parallel, the dilation with center $B$, which takes $A$ to $S$, also takes $C$ to $R$ and the circle $\omega$ to the circumcircle $\omega_1$ of $BSR$. This implies that $\omega$ and $\omega_1$ are tangent at $B$.

Note that $\angle RDQ = \angle DCA = \angle DPQ$, which means that the circumcircle $\omega_2$ of the triangle $PQD$ is tangent to the line $RS$ at $D$.

Denote by $K$ the intersection point of the line $RS$ with the common tangent to $\omega$ and $\omega_1$ at $B$. Then we have

$$\angle KBD = \angle KBR + \angle CBD = \angle DSB + \angle SBD = \angle KDB,$$

which implies that $KD = KB$. Therefore the powers of the point $K$ with respect to the circles $\omega$ and $\omega_2$ are equal, so $K$ lies on their radical axis. This implies that the points $K$, $P$ and $Q$ are collinear. Finally, we obtain

$$KR \cdot KS = KB^2 = KD^2 = KP \cdot KQ,$$

which shows that the points $P$, $Q$, $R$ and $S$ lie on a common circle.

![](WW.BW.2014.G7B.png)

Figure 2


## Solution-3

Denote by $X'$ the image of the point $X$ under some fixed inversion with center $B$.

At the beginning of Solution 2 we noticed that the circumcircles of the triangles $ABC$ and $SBR$ are tangent at the point $B$. Therefore the images of these two circles under the considered inversion become two parallel lines $A'C'$ and $S'R'$ (see Figure 3).

Since $D$ lies on the line $RS$ and also on the angle bisector of $\angle ABC$, the point $D'$ lies on the circumcircle of the triangle $BR'S'$ and also on the angle bisector of $\angle A'BC'$.

Since the point $P$, other than $A$, is the intersection point of the line $AD$ and the circumcircle of the triangle $ABC$, point $P'$, other than $A'$, is the intersection point of the circumcircle of the triangle $BA'D'$ and the line $A'C'$. Similarly, the point $Q'$ is the intersection point of the circumcircle of the triangle $BC'D'$ and the line $A'C'$.

Therefore we obtain

$$\angle D'Q'P'=\angle C'BD'=\angle A'BD'=\angle D'P'Q'$$

and

$$\angle D'R'S'=\angle D'BS'=\angle R'BD'=\angle R'S'D'.$$

It implies that the points $P'$ and $S'$ are symmetric to the points $Q'$ and $R'$ with respect to the line passing through $D'$ and perpendicular to the lines $A'C'$ and $S'R'$. Thus $P'S'R'Q'$ is an isosceles trapezoid, so the points $P'$, $S'$, $R'$ and $Q'$ lie on a common circle. Therefore also the points $P$, $Q$, $R$ and $S$ lie on a common circle.

![](WW.BW.2014.G7C.png)

Figure 3



# <lo-sample/> WW.BW.2014.G8

Let $AB$ be a common chord of different circles $\Gamma_1$ and $\Gamma_2$ and let $P$ be a point not collinear with $A$ and $B$. Assume that the line $AP$ meets $\Gamma_1$ and $\Gamma_2$ again in $K$ and $L$, respectively, the line $BP$ meets $\Gamma_1$ and $\Gamma_2$ again in $M$ and $N$, respectively, and that all the points mentioned so far are different. Let $O_1$ and $O_2$ be the circumcentres of triangles $KMP$ and $LNP$, respectively. Prove that $O_1O_2$ is perpendicular to $AB$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since the quadrilaterals $ABMK$ and $ABNL$ are cyclic, $KM$ and $LN$ are both antiparallel to $AB$ with respect to $\angle APB$, so they are parallel. Triangles $KMP$ and $LNP$ are then homothetic with respect to $P$, so $O_1O_2$ passes through $P$. Now if $PH$ is the height from $P$ in triangle $KMP$ then $PH$ and $PO_1$ are isogonal and therefore antiparallel with respect to $\angle APB$. Since $KM$ and $AB$ are also antiparallel with respect to this angle and $PH \perp KM$, we have $PO_1 \perp AB$ and therefore $O_1O_2 \perp AB$.

![](WW.BW.2014.G8A.png)



# <lo-sample/> WW.BW.2014.G9

Diagonal $AC$ of a convex quadrilateral $ABCD$ is a bisector of angle $A$ and $\angle A+\angle C=90^\circ$. A point $P$ on the segment $AC$ is inside the triangle $ABD$ and is such that $\angle BPD=90^\circ$. $CQ$ is a diameter of the circumcircle $CBD$. Prove that the line $PQ$ passes through the midpoint of arc $DAB$.

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Lemma.** *If $P$ and $Q$ are points inside an isosceles triangle $ABC$ ($AB=AC$), such that $\angle ACP=\angle QBC$, $\angle ABP=\angle QCB$, then the line $PQ$ passes through $A$.*

*Technical proof.* Applying trigonometrical Ceva theorem

$$\frac{\sin\angle PAC}{\sin\angle PAB}=\frac{\sin\angle PCA}{\sin\angle PCB}\cdot\frac{\sin\angle PBC}{\sin\angle PBA}=\frac{\sin\angle QBC}{\sin\angle QBA}\cdot\frac{\sin\angle QCA}{\sin\angle QCB}=\frac{\sin\angle QAC}{\sin\angle QAB},$$

we conclude that rays $AP$ and $AQ$ coincide.

*Conceptual proof.* Let $P'$ be a point that is symmetrical to the point $P$ with respect to midperpendicular $BC$. Given equalities of angles mean that $P'$ and $Q$ are isogonal conjugate in the triangle $ABC$. So $\angle CAQ=\angle BAP'=\angle CAP$, i.e. rays $AP$ and $AQ$ coincide.

**Solution.** Without loss of generality $AD\leqslant AB$. Let $M$ be a midpoint of arc $DAB$, $N$ be an intersection point of $AC$ and the circumcircle $ABD$. Choose on the segment $AC$ a point $P'$ such that $AD/AP'=AC/AB$. Then the triangles $AP'D$ and $ABC$ are similar (by angle and the adjacent sides). Triangles $ADC$ and $AP'B$ are similar by analogous reasons. Then $\angle ADP'=\angle ACB$ and $\angle ABP'=\angle ACD$.

Now observe that $\angle ACB+\angle ACD=90^\circ-\angle BAD$. On the other hand the same sum equals $\angle ADP'+\angle ABP'=\angle BP'D-\angle BAD$. Therefore $\angle BP'D=90^\circ$ and $P=P'$. Then

$$\angle MDP=\angle ADP-\angle ADM=\angle ACB-\angle ANM=90^\circ-\angle DBC=\angle QBD.$$

By analogous reasons $\angle MBP=\angle QDB$. Then points $P$, $Q$, $M$ are collinear by the lemma.



# <lo-sample/> WW.BW.2014.G10

The quadrilateral $Q$ has a longest side of length $b$ and a shortest side of length $a$. Form a new quadrilateral $Q'$ by joining the successive midpoints of the edges of $Q$. Supposing that $Q$ and $Q'$ are similar, prove that $\frac{b}{a}<1+\sqrt{2}$.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

$Q'$ is a Varignon parallelogram, so that $Q$ is also a parallelogram. Let $v$ be the acute or right angle of $Q$. The diagonals $p$ and $q$ of $Q$, which are twice the sides of $Q'$, satisfy

$$p^2=a^2+b^2-2ab\cos v \qquad \text{and} \qquad q^2=a^2+b^2+2ab\cos v.$$

The similarity of $Q$ and $Q'$ yields

$$\frac{a^2+b^2-2ab\cos v}{a^2+b^2+2ab\cos v}=\frac{a}{b},$$

which simplifies to

$$b^2-a^2=2ab\cos v<2ab.$$

From this inequality we deduce $(\frac{b}{a})^2-1<2\frac{b}{a}$, which is readily seen to imply $\frac{b}{a}<1+\sqrt{2}$.



# <lo-sample/> WW.BW.2014.G11

The sum of angles $A$ and $C$ of a convex quadrilateral $ABCD$ is less than $180^\circ$. Prove that

$$AB\cdot CD+AD\cdot BC<AC(AB+AD).$$

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $s$ be a circumcircle $ABD$. Then the point $C$ is outside this circle but inside the angle $BAD$.

Apply the inversion with the center $A$ and radius $1$. This inversion maps the circle $s$ to the line $s'=B'D'$, where $B'$ and $D'$ are images of $B$ and $D$. The point $C$ goes to the point $C'$ inside the triangle $AB'D'$. Therefore $B'C'+C'D'<AB'+AC'$.

Now, due to inversion properties we have $B'C'=BC/AB\cdot AC$, $C'D'=CD/AC\cdot AD$, $AB'=1/AB$, $AC'=1/AC$. And so $BC/AB\cdot AC+CD/AC\cdot AD<1/AB+1/AC$. Multiplying by $AB\cdot AC\cdot AD$ we obtain a desirable inequality.


## Solution-2

Consider an inscribed quadrilateral $A'B'C'D'$ with sides of the same lengths as $ABCD$ (it exists because we can draw these $4$ sides in a big circle and after that continuously decrease its radius). Then $\angle B'+\angle D'=180^\circ<\angle B+\angle D$, therefore $\angle B'<\angle B$ or $\angle D'<\angle D$ and hence $A'C'<AC$ by cosine theorem.

So the inequality under consideration for $A'B'C'D'$ is stronger than that for $ABCD$. But the inequality for $A'B'C'D'$ immediately follows from Ptolemy’s theorem.



# <lo-sample/> WW.BW.2014.N1

Does there exist positive real numbers $a$ and $b$ such that $\lfloor an+b\rfloor$ is a prime for each positive integer $n$?

<small>

* domain:NT
* source:Latvia
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** No, there are no such numbers.

Consider the sequence $x_i=\lfloor ai+b\rfloor$. We can estimate the difference

$$x_{i+1}-x_i=\lfloor a(i+1)+b\rfloor-\lfloor ai+b\rfloor<a(i+1)+b-(ai+b-1)=a+1$$

and see that it is bounded. As there are arbitrary long sequences of consecutive composite numbers (for example $k!+2,k!+3,\ldots,k!+k$) and $\{x_i\}$ is unbounded then $x_i$ cannot all be primes.



# <lo-sample/> WW.BW.2014.N2

Let $p$ be a prime number. Find

$$1!\cdot 2^2+2!\cdot 3^2+3!\cdot 4^2+\ldots+(p-3)!\cdot(p-2)^2\pmod p.$$

<small>

* domain:NT
* source:Poland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$-3$

</small>

## Solution-1

**Answer:** $-3$.

It can be shown by induction that $1!\cdot 2^2+2!\cdot 3^2+3!\cdot 4^2+\ldots+(p-3)!\cdot(p-2)^2=(p-1)!-2$ which is equal to $-3\pmod p$ by Wilson theorem.



# <lo-sample/> WW.BW.2014.N3

Determine whether $712!+1$ is a prime number.

<small>

* domain:NT
* source:Poland
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:No, it is composite (divisible by $719$)

</small>

## Solution-1

**Answer:** It is composite.

We will show that $719$ is a prime factor of given number. All congruences are considered modulo $719$. By Wilson’s theorem $718!\equiv -1$. What is more $713\cdot 714\cdot 715\cdot 716\cdot 717\cdot 718\equiv (-6)(-5)(-4)(-3)(-2)(-1)\equiv 720\equiv 1$. Hence $712!\equiv -1$ so $712!+1$ is divisible by $719$. Note that $719$ is the smallest prime greater then $712$.



# <lo-sample/> WW.BW.2014.N4

Determine all quadruples of consecutive positive integers such that three of the numbers are sides and one the area of a right triangle. (Units of length and area are compatible.)

<small>

* domain:NT
* source:Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(3,4,5,6)$

</small>

## Solution-1

**Answer:** $(3, 4, 5, 6)$.

Letting $a$ and $b$ be the legs and $c$ the hypotenuse, we have $a^2+b^2=c^2$. At least two of the numbers $a, b, c$ are consecutive, so they are of different parity. It is not possible that only one of the numbers is odd. So there are two odd numbers, and one of them has to be $c$. We can assume that $a$ is odd. Then $c=a+2$. Now either $b=a+1$ or $b=a-1$. In the first case $(b-1)^2+b^2=(b+1)^2$, or $b^2=4b$, $b=4$, $a=3$, $c=5$. The area of a $(3, 4, 5)$ triangle is $6$, so $(3, 4, 5, 6)$ is a solution. Then assume $b=a-1$. This leads to $a^2+(a-1)^2=(a+2)^2$ or $a^2-6a-3=0$. So $a$ has to divide $3$. But one easily sees that the equation is not satisfied for any $a\in\{\pm1,\pm3\}$.



# <lo-sample/> WW.BW.2014.N5

Do there exist pairwise distinct rational numbers $x$, $y$ and $z$ such that

$$\frac{1}{(x-y)^2}+\frac{1}{(y-z)^2}+\frac{1}{(z-x)^2}=2014?$$

<small>

* domain:NT
* source:Estonia
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** No.

Let $a=x-y$ and $b=y-z$, then

$$\begin{aligned}
\frac{1}{(x-y)^2}+\frac{1}{(y-z)^2}+\frac{1}{(z-x)^2}
&=\frac{1}{a^2}+\frac{1}{b^2}+\frac{1}{(a+b)^2}\\
&=\frac{b^2(a+b)^2+a^2(a+b)^2+a^2b^2}{a^2b^2(a+b)^2}\\
&=\left(\frac{a^2+b^2+ab}{ab(a+b)}\right)^2.
\end{aligned}$$

On the other hand, $2014$ is not a square of a rational number. Hence such numbers do not exist.



# <lo-sample/> WW.BW.2014.N6

Prove that for any positive integer $d$ it is possible to find two distinct positive integers $n_1$ and $n_2$ such that

* $n_2$ can be obtained from $n_1$ by permuting its digits,
* both $n_1$ and $n_2$ are divisible by $d$,
* none of them starts with ”$0$”.

Denote by $|x|$ the number of digits in $x$. Prove that there exists $d$ such that $|n_1|>2|d|$ for any pair $(n_1,n_2)$ satisfying above properties.

<small>

* domain:NT
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

One can take $n_1=\overline{dd0}$ and $n_2=\overline{d0d}$. They consist of the same digits, they are different (the middle digit is nonzero for $n_1$ and zero for $n_2$) and both of them are divisible by $d$.

For $d=5$ one can easily check, that there are no two-digit numbers $n_1$ and $n_2$ satisfying this property.



# <lo-sample/> WW.BW.2014.N7

A sequence of positive integers $\{s_i\}$ is constructed in the following way: $s_1=2$, and for all $i>1$ $s_i$ is the least number that is larger than $s_{i-1}$ and contains digit:

* “$2$” if $i=1\pmod 4$
* “$0$” if $i=2\pmod 4$
* “$1$” if $i=3\pmod 4$
* “$4$” if $i=4\pmod 4$.

This sequence starts with $2,10,11,14,20,30,31,34,42,50,\ldots$. Does $\{s_i\}$ contains number **(A)** $2001$, **(B)** $2004$ ?

<small>

* domain:NT
* source:Latvia
* questionType:A:QTY_DecideExistence
* questionType:B:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:**(A)** Yes; **(B)** No

</small>

## Solution-1

One can easily notice that $s_{i+1}\leqslant s_i+10$ (at least one of ten consecutive numbers contains the necessary digit) and therefore $s_{i+4}\leqslant s_i+40$. It means that there is such $k$, that $1895\leqslant s_{4k}\leqslant 1934$ and as $s_{4k}$ contains digit $4$ it can be only one of the numbers $\{1904,1914,1924,1934\}$.

If we continue the sequence in the first three cases then we get the following sequences:

* $1904,1912,1920,1921,1924,1925,1930,1931,1934,\ldots$
* $1914,1920,1930,1931,1934,\ldots$
* $1924,1925,1930,1931,1934,\ldots$

We see that in all cases $s_{4k}=1934$ for some $k$. It remains to construct the sequence starting from $1934$

$$\begin{aligned}
&1934,1942,1950,1951,1954,1962,1970,1971,1974,1982,1990,1991,\\
&1994,2000,2001,2010,2014,\ldots
\end{aligned}$$

to see that $2001$ belongs to $\{s_i\}$, but $2004$ does not.



# <lo-sample/> WW.BW.2014.N8

Show that there exist two distinct positive integers $a,b$, each having exactly $2014$ digits (in base ten; initial zeroes disallowed), with the following properties.

* The digits of $b$ are those of $a$ in reverse order.
* When a digit in each of $a$ and $b$ is deleted at random, and the resulting numbers are denoted $a'$ and $b'$, respectively, then

  $$\frac{a'}{b'}=\frac{a}{b}$$

  with a likelihood exceeding $99\%$.

<small>

* domain:NT
* source:Sweden
* questionType:QTY_ProveExistence
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Note that, for any natural number $m$, we have

$$1\underbrace{33\ldots 33}_{m}2=\underbrace{11\ldots 11}_{m+1}\cdot 12 \qquad \text{and} \qquad 2\underbrace{33\ldots 33}_{m}1=\underbrace{11\ldots 11}_{m+1}\cdot 21,$$

so that

$$\frac{1\underbrace{33\ldots 33}_{m}2}{2\underbrace{33\ldots 33}_{m}1}=\frac{12}{21},$$

irrespective of the value of $m$. Consequently, if we choose

$$a=1\underbrace{33\ldots 33}_{2012}2 \qquad \text{and} \qquad b=2\underbrace{33\ldots 33}_{2012}1,$$

then $\frac{a'}{b'}=\frac{a}{b}=\frac{12}{21}$ whenever the digits erased are two $3$’s, which occurs with probability

$$\frac{2012^2}{2014^2}=1-\frac{4}{2014}+\frac{4}{2014^2}>1-\frac{4}{2000}=99.8\%.$$



# <lo-sample/> WW.BW.2014.N9

Let $T(a)$ be the sum of digits of $a$. For which $R\in\mathbb{N}$ does there exist an $n\in\mathbb{N}$ such that $\frac{T(n^2)}{T(n)}=R$?

### Remark

Can be made easier by setting $R=2014$ and changing to $\frac{T(n^2)}{T(n)}>2014$.

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All positive integers $R$

</small>

### Comment

Can be made easier by setting $R=2014$ and changing to $\frac{T(n^2)}{T(n)}>2014$.

## Solution-1

**Answer:** All positive integers $R$.

Let $R\in\mathbb{N}$ and consider the number

$$N=\sum_{k=0}^{R-1}10^{2^k}.$$

We see that $T(N)=R$. Now

$$N^2=\left(\sum_{k=0}^{R-1}10^{2^k}\right)^2=\sum_{0\leqslant a,b<R}10^{2^a+2^b},$$

and since $2^a+2^b=2^c+2^d$ if and only if $(a,b)=(c,d)$ or $(a,b)=(d,c)$, there is never a carry in the summation $\sum_{0\leqslant a,b<R}10^{2^a+2^b}$, and we can write

$$T(N^2)=\sum_{0\leqslant a,b<R}T(10^{2^a+2^b})=R^2.$$

So $\frac{T(n^2)}{T(n)}=R$.



# <lo-sample/> WW.BW.2014.N10

Let $p^n$ be a prime power. Find the number of quadruples $(a_1,a_2,a_3,a_4)$ with $a_i\in\{0,1,\ldots,p^n-1\}$ for $i=1,2,3,4$, such that

$$p^n\mid(a_1a_2+a_3a_4+1).$$

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$p^{3n}-p^{3n-2}$

</small>

## Solution-1

**Answer:**

$$p^{3n}-p^{3n-2}.$$

We have $p^n-p^{n-1}$ choices for $a_1$ such that $p \nmid a_1$. In this case any of the $p^n\cdot p^n$ choices of $a_3$ and $a_4$, there is a unique choice of $a_2$. Namely

$$a_2 \equiv a_1^{-1}(-1-a_3a_4) \pmod{p^n}.$$

This gives $p^{2n}(p^n-p^{n-1})$ quadruples.

If $p \mid a_1$ then obviously we have $p \nmid a_3$, since otherwise the condition

$$p^n \mid (a_1a_2+a_3a_4+1)$$

is violated. Now if $p \mid a_1$, $p \nmid a_3$, for any choice of $a_2$ there is a unique choice of $a_4$, namely

$$a_4 \equiv a_3^{-1}(-1-a_1a_2) \pmod{p^n}.$$

Thus for these $p^{n-1}$ choices of $a_1$ and $p^n-p^{n-1}$ choices of $a_3$, we have for each of the $p^n$ choices of $a_2$ a unique $a_4$. That is $p^{n-1}(p^n-p^{n-1})p^n$ quadruples in this case.

All in all the total number of quadruples is

$$p^{2n}(p^n-p^{n-1})+p^{n-1}(p^n-p^{n-1})p^n=p^{3n}-p^{3n-2}.$$



# <lo-sample/> WW.BW.2014.N11

Let $m$ and $n$ be positive integers, assumed relatively prime. Determine all possible values of

$$\gcd(2^m-2^n,2^{m^2+mn+n^2}-1).$$

<small>

* domain:NT
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$1$ and $7$

</small>

## Solution-1

We may assume $m\geqslant n$. It is well known that

$$\gcd(2^p-1,2^q-1)=2^{\gcd(p,q)}-1,$$

so that

$$\begin{aligned}
\gcd(2^m-2^n,2^{m^2+mn+n^2}-1)&=\gcd(2^{m-n}-1,2^{m^2+mn+n^2}-1)\\
&=2^{\gcd(m-n,m^2+mn+n^2)}-1.
\end{aligned}$$

Next, consider a divisor $d\mid m-n$. We must have $\gcd(m,d)=1$, since $m$ and $n$ are relatively prime. It follows that $0\equiv m^2+mn+n^2\equiv 3m^2\pmod d$ is equivalent to $d\mid 3$, and we infer that

$$\gcd(m-n,m^2+mn+n^2)=\gcd(m-n,3),$$

which is $1$ or $3$.

Hence $\gcd(2^m-2^n,2^{m^2+mn+n^2}-1)$ may only assume the values $1$ and $7$. Both values are possible, since $m=2$, $n=1$ gives

$$\gcd(2^2-2^1,2^{2^2+2\cdot1+1^2}-1)=\gcd(2,2^7-1)=1,$$

and $m=1$, $n=1$ gives

$$\gcd(2^1-2^1,2^{1^2+1\cdot1+1^2}-1)=\gcd(0,2^3-1)=7.$$



# <lo-sample/> WW.BW.2014.N12

Consider a sequence $a_k$ of integers such that $a_1$ and $a_2$ are arbitrary integers and $a_{k+1}$ for $k\geqslant 2$ is determined by the formula

$$a_{k+1}=\frac{a_k+a_{k-1}}{2015^i},$$

where $2015^i$ is a maximal power of $2015$ that divides $a_k+a_{k-1}$. Prove that if this sequence is periodical then its period is divisible by $3$.

<small>

* domain:NT
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If all the numbers in the sequence are even, we can divide all the numbers in the sequence by the maximal possible power of $2$. In this way we obtain a new sequence of integers which is determined by the same recurrence formula and has the same period, but now it necessarily contains an odd number. Consider this new sequence modulo $2$. Since the number $2015$ is odd, it has no influence to the calculations modulo $2$, so we may think that modulo $2$ this sequence is given by the Fibonacci recurrence $a_{k+1}=a_k+a_{k-1}$. Then it has the following form $\ldots,1,0,1,1,0,1,1,0,1,\ldots$, so that the period of such a sequence is divisible by $3$.



# <lo-sample/> WW.BW.2014.N13

Let $S$ be a finite set of positive rational numbers. Let $x_1,x_2,x_3,\ldots$ be a sequence such that $x_1=0$ and for every positive integer $n$ there exists some $q_n\in S$ such that $x_{n+1}=\sqrt{x_n+q_n}$. Suppose that all the numbers $x_1,x_2,x_3,\ldots$ are rational. Show that there are only finitely many distinct members in the sequence $x_1,x_2,x_3,\ldots$.

<small>

* domain:NT
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $x_n=\frac{y_n}{z_n}$ where $y_n,z_n\geqslant 0$ are coprime integers, and similarly let $q_n=\frac{a_n}{b_n}$, where $a_n,b_n\geqslant 0$ are coprime integers. Then

$$x_{n+1}^2=\frac{y_{n+1}^2}{z_{n+1}^2}=x_n+q_n=\frac{b_ny_n+a_nz_n}{b_nz_n}.$$

Let $d_n=\gcd(b_ny_n+a_nz_n,b_nz_n)$. As the representation of a positive rational number as a reduced fraction is unique, we obtain $y_{n+1}^2=\frac{b_ny_n+a_nz_n}{d_n}$ and $z_{n+1}^2=\frac{b_nz_n}{d_n}$ (if $y_{n+1}^2$ and $z_{n+1}^2$ had a common prime factor, it would also divide $y_{n+1}$ and $z_{n+1}$, which is impossible). Now let $M$ be the maximum of all the $a_n$ and $b_n$, which is finite as $S$ is a finite set. Then $z_{n+1}\leqslant\sqrt{Mz_n}$. We have $z_1=1\leqslant M$, and by induction we see that $z_n\leqslant M$ holds for all $n$. Moreover, $y_{n+1}\leqslant\sqrt{M(y_n+z_n)}\leqslant\sqrt{M(y_n+M)}$. We have $y_1=0$ and by induction we see that $y_n\leqslant 2M^2$ since $\sqrt{M(2M^2+M)}\leqslant 2M^2$. We conclude that $y_n$ and $z_n$ are bounded by constants, so there are only finitely many distinct members in the sequence $x_1,x_2,\ldots$.



# <lo-sample/> WW.BW.2014.N14

Let $(a_i)_{i\in\mathbb{N}_0}$ be a periodic sequence of positive integers with period $d$. Let $b_0=a_0$ and recursively $b_{i+1}=a_{i+1}^{b_i}$ for $i=1,2,\ldots$. Show that $(b_i)_{i\in\mathbb{N}_0}$ is eventually periodic modulo $n$ with period $d$ for all $n\in\mathbb{N}$.

<small>

* domain:NT
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

First of all $(b_i)_{i\in\mathbb N_0}$ is bounded if and only if $a_i=1$ for some $i=0,\ldots,d-1$. If this is the case then $b_{i+j\cdot d}=1$ for all $j\in\mathbb N$ and thus by the recursion $(b_i)_{i\in\mathbb N_0}$ is actually periodic with period $d$, which is stronger than what we want to show.

So let us assume that $(b_i)_{i\in\mathbb N_0}$ is unbounded. In this case $b_{i+1}=a_{i+1}^{b_i}>b_i$ for all $i$. We will do this case by induction on $n$. For $n=1$ we just have a constant sequence.

Let $n>1$ and assume that $(b_i)_{i\in\mathbb N_0}$ is eventually periodic modulo $n'$ with period $d$ for all $n'<n$. Fix $i\in\{1,\ldots,d\}$, then we will show that $(b_{i+j\cdot d})_{j\in\mathbb N}$ is eventually constant modulo $n$. This will show the eventual $d$-periodicity.

Let $p_1,\ldots,p_k$ be the primes dividing both $a_i$ and $n$, and let $n=p_1^{e_1}\cdot\ldots\cdot p_k^{e_k}\cdot m$ with $p_l\nmid m$ for all $l=1,\ldots,n$. Then since $(b_i)_{i\in\mathbb N_0}$ is strictly increasing, we have for $j$ large enough that $b_{i-1+j\cdot d}\geqslant\max(e_1,e_2,\ldots,e_k)$ and hence that $p_1^{e_1}\cdot\ldots\cdot p_k^{e_k}$ divides $b_{i+j\cdot d}=a_i^{b_{i-1+j\cdot d}}$.

Now we will show that eventually

$$b_{i+j\cdot d}\equiv b_{i+(j+1)\cdot d}\pmod m$$

because then it follows that $(b_i)_{i\in\mathbb N_0}$ is eventually periodic modulo $n$.

By the induction hypothesis from some point $k_0$ the sequence $(b_{i-1+j\cdot d})_{j\in\mathbb N_0}$ is constant modulo $\varphi(m)$ (with $\varphi$ the Euler function), since $\varphi(m)<n$. But this gives by the Euler-Fermat theorem for $k>k_0$

$$b_{i-1+j\cdot d}\equiv b_{i-1+(j+1)\cdot d}\pmod{\varphi(m)} \quad\Rightarrow\quad a_i^{b_{i-1+j\cdot d}}\equiv a_i^{b_{i-1+(j+1)\cdot d}}\pmod m$$

By the $d$-periodicity of $(a_i)_{i\in\mathbb N_0}$, we know that $a_i=a_{i-1+j\cdot d}=a_{i-1+(j+1)\cdot d}$. So the above translates into

$$a_{i+j\cdot d}^{b_{i-1+j\cdot d}}\equiv a_{i+(j+1)\cdot d}^{b_{i-1+(j+1)\cdot d}}\pmod m \quad\Leftrightarrow\quad b_{i+j\cdot d}\equiv b_{i+(j+1)\cdot d}\pmod m$$

This shows the desired $d$-periodicity, which finishes the induction.



# <lo-sample/> WW.BW.2014.N15

A doubly infinite sequence $a_n$, for $n\in\mathbb{Z}$, has each $a_n$ equal to either $0$ or $1$. Prove that there exist numbers $p$ and $q>1$ such that $a_{p+k}=a_{p+q+k}$ for $k=0,1,\ldots,q-1$.

<small>

* domain:NT
* source:Sweden
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The problem asks us to prove the existence of two identical runs of length $q>1$ in succession. Suppose the contrary.

(a) The run $010$ must extend to $00100$, since $1010$ and $0101$ are excluded.

(b) The run $000$ must extend to $10001$, since $0000$ is excluded.

(c) The run $000$ must extend to $1100011$. For $000$ extends to $10001$ by (b). If this were continued to $100010$, it would extend further to $10001000$ by (a), which is impossible. Hence we must have $100011$, and, by symmetry, the same argument works on the left.

(d) The sequence does not contain $010$. If it did, we would have $00100$ by (a), which cannot continue to $001001$, so it must be $001000$, which contradicts (c).

(e) The sequence does not contain $101$. This follows from (d) and the apparent symmetry between $0$ and $1$.

(f) The run $01$ must extend to $0011$ by (d) and (e).

(g) The run $10$ must extend to $1100$ by (d) and (e).

(h) The sequence does not contain $001100$. Suppose it does. If it continues on the right as $0011001$, it would extend to $00110011$ by (f) and give a contradiction. Hence it continues on the right as $0011000$. By symmetry, it will be continued on the left as $00011000$. By (c), we get $0001100011$ and again a contradiction.

(i) The sequence does not contain $110011$ by (h) and symmetry.

(j) The run $000$ must extend to $111000111$. Perforce, we already have $1100011$ by (c). A continuation $11000110$ on the right would extend by (g) into $110001100$, contradicting (h). Hence we get $11000111$, and by symmetry also $111000111$.

(k) The run $111$ must extend to $000111000$ by (j) and symmetry.

(l) The sequence does not contain $000$. For by (j), this would extend to $111000111$, which must continue as $111000111000$ by (k).

(m) The sequence does not contain $10$. For this would extend to $1100$ by $(g)$, then $11001$ by $(l)$ and $110011$ by $(f)$, contradicting $(i)$.

(n) The sequence does not contain $01$ by $(m)$ and symmetry.

(o) By $(m)$ and $(n)$, the sequence can contain neither $01$ nor $10$, and so must be constant, which is absurd.



# <lo-sample/> WW.BW.2014.N16

Let $\omega(n)$ denote the number of distinct prime factors of a positive integer $n$. Show that there are infinitely many positive integers $n$ such that $\omega(n)<\omega(n+1)<\omega(n+2)$.

<small>

* domain:NT
* source:Finland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Choose $n=2^m$. Then we want to have $\omega(2^m)=1<\omega(2^m+1)<\omega(2^m+2)=1+\omega(2^{m-1}+1)$ for infinitely many positive integers $m$. Suppose there are only finitely many such $m$. Then there exists $N$ such that for all $n\geqslant N$ either $2^m+1$ is prime or $\omega(2^m+1)\geqslant\omega(2^{m-1}+1)+1$. It is well-known that $2^m+1$ can be prime only if $m$ is a power of two (indeed, if an odd prime $p$ divides $m$, then $2^{\frac{m}{p}}+1\mid 2^m+1$). Hence for all large enough $k$ our counter assumption leads to $\omega(2^m+1)\geqslant\omega(2^{m-1}+1)+1$ for $m=2^k+1,2^k+2,\ldots,2^{k+1}-1$. Iterating this, we get

$$\omega\left(2^{2^{k+1}-1}+1\right)\geqslant 2^k.$$

However, then for all large enough $k$,

$$2^{2^{k+1}-1}+1\geqslant 2\cdot 3\cdot 5^{2^k-2},$$

while it is clear that $2^{2^{k+1}-1}+1\leqslant 4^{2^k}<5^{2^k-2}$, when $k$ is large enough. This is a contradiction, so the claim is proved.



# <lo-sample/> WW.BW.2014.N17

Let $q$ be a fixed positive rational number. Call number $x$ *charismatic* if there exist a positive integer $n$ and integers $\alpha_1,\alpha_2,\ldots,\alpha_n$ such that

$$x=(q+1)^{\alpha_1}\cdot(q+2)^{\alpha_2}\cdot\ldots\cdot(q+n)^{\alpha_n}.$$

**(A)** Prove that $q$ can be chosen in such a way that every positive rational number turns out to be charismatic.

**(B)** Is it true for every $q$ that, for every charismatic number $x$, the number $x+1$ is charismatic too?

<small>

* domain:NT
* source:Estonia
* questionType:A:QTY_ProveExistence
* questionType:B:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:**(B)** No

</small>

## Solution-1

**Answer:** **(B)** No.

**(A)** Take $q=1$ and let $x$ be any positive rational number. Let $n=p-1$ where $p$ is the largest prime number that divides either the numerator or the denominator of $x$. Then all prime numbers occurring in the canonical representation of $x$ with non-zero exponent are in the form $1+i$ with $1\leqslant i\leqslant n$. In order to obtain a product required in the definition of charismaticity, equip such prime numbers with their exponent in the canonical representation of $x$ and take all other exponents $\alpha_i$ to be zero.

**(B)** Take $q=\frac13$ and $x=1$. Since $1=(q+1)^0$, the number $x$ chosen is charismatic. Suppose that $2$ is charismatic. Then there exist a positive integer $n$ and integers $\alpha_1,\alpha_2,\ldots,\alpha_n$ such that

$$\left(\frac13+1\right)^{\alpha_1}\cdot\left(\frac13+2\right)^{\alpha_2}\cdot\ldots\cdot\left(\frac13+n\right)^{\alpha_n}=2.$$

This is equivalent to

$$(3\cdot1+1)^{\alpha_1}\cdot(3\cdot2+1)^{\alpha_2}\cdot\ldots\cdot(3\cdot n+1)^{\alpha_n}=2\cdot3^{\alpha_1+\alpha_2+\cdots+\alpha_n}.$$

Obviously $\alpha_1+\alpha_2+\ldots+\alpha_n=0$ since the bases of powers in the l.h.s. are not divisible by $3$ and $3$ therefore does not occur in the canonical representation of the product of these powers. Thus

$$(3\cdot1+1)^{\alpha_1}\cdot(3\cdot2+1)^{\alpha_2}\cdot\ldots\cdot(3\cdot n+1)^{\alpha_n}=2.$$

Let the positive exponents be $\alpha_{i_1},\ldots,\alpha_{i_k}$ and the negative exponents be $\alpha_{j_1},\ldots,\alpha_{j_l}$. The condition obtained is equivalent to

$$\frac{(3i_1+1)^{\alpha_{i_1}}\cdot\ldots\cdot(3i_k+1)^{\alpha_{i_k}}}{(3j_1+1)^{|\alpha_{j_1}|}\cdot\ldots\cdot(3j_l+1)^{|\alpha_{j_l}|}}=2$$

which is in turn equivalent to

$$(3i_1+1)^{\alpha_{i_1}}\cdot\ldots\cdot(3i_k+1)^{\alpha_{i_k}}=2\cdot(3j_1+1)^{|\alpha_{j_1}|}\cdot\ldots\cdot(3j_l+1)^{|\alpha_{j_l}|}.$$

The l.h.s. and r.h.s. of this equality are congruent to $1$ and $2$ modulo $3$, respectively. The contradiction shows that $2$ is not charismatic, whence the condition checked is not true.



# <lo-sample/> WW.BW.2014.N18

Find integers $0<a_1<a_2<a_3<a_4$ such that for any $1\leqslant k<l\leqslant 4$ number $a_k\cdot a_l+1$ is a square of an integer.

<small>

* domain:NT
* source:Poland
* questionType:QTY_ConstructExample
* responseFormat:RSP_SolutionFull
* answer:For example, $2,4,12,420$

</small>

## Solution-1

**Answer:** For example $2,4,12,420$.

For $a_1=2$ and $a_2=4$ we look for a number $a_3$ such that $2a_3+1$ and $4a_3+1$ are squares, say $b^2$ and $c^2$ respectively. Then we have $2b^2-c^2=1$, which is Pell’s equation. Consider two consecutive solutions of this Pell’s equation: $(5,7)$ and $(29,41)$. Take $2a_3+1=5^2$ and $2a_4+1=29^2$, which gives us $a_3=12,a_4=420$. Now it’s enough to observe that $a_3\cdot a_4+1$ is a square, which is easy to count. What is more (and unnecessary in this problem) we could have taken any two consecutive solutions of this Pell’s equation.



# <lo-sample/> WW.BW.2014.N19

Find all pairs of positive integers $(a,b)$ for which both numbers $4ab+1$ and $ab^3+1$ are perfect squares.

<small>

* domain:NT
* source:Lithuania
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(a,b)=\left(\frac{n(n+1)}{2},2\right)$, where $n$ is any positive integer

</small>

## Solution-1

**Answer:** $(a,b)=(n(n+1)/2,2)$, where $n\in\mathbb{N}$.

Suppose there exist integers $x,y\geqslant 2$ such that

$$4ab+1=x^2\quad\text{and}\quad ab^3+1=y^2.$$

If $b=1$, then $3$ is the difference of two squares: $(2y)^2-x^2=3$. This is only possible when $x^2=1$, a contradiction. We next show that the inequality $b\geqslant 3$ also leads to a contradiction, and then investigate the remaining possibility $b=2$.

Observe that $ab+1$ is not a perfect square. (Indeed, if $ab+1=z^2$, then $(2z)^2-x^2=3$. As above, this is impossible, since $x\geqslant 2$.) Also, $ab$ is not a perfect square. (If it is, then both $4ab$ and $4ab+1$ are perfect squares, which is impossible.) Thus, the smallest solution (often called a *fundamental solution*) of the Pell equation

$$X^2-abY^2=1$$

in positive integers is $(X,Y)=(X_1,Y_1)=(x,2)$. Since $(y,b)$ is another solution of the same Pell equation and $b>2$, we must have

$$y+b\sqrt{ab}=(x+2\sqrt{ab})^k=(X_1+Y_1\sqrt{ab})^k=X_k+Y_k\sqrt{ab}$$

for some integer $k\geqslant 2$. If $k\geqslant 3$, then $b=Y_k\geqslant Y_3=6x^2+8ab>b$, a contradiction. If, otherwise, $k=2$, then $b=Y_2=2x$. Hence, $1=x^2-4ab=x^2-8ax=x(x-8a)$, which is impossible, by $x\geqslant 2$.

We have thus proved that the only possibility when both numbers $4ab+1$ and $ab^3+1$ can be perfect squares is $b=2$. Then they are both equal, so it remains to determine all $a\in\mathbb{N}$ for which the number $4ab+1=ab^3+1=8a+1$ is a perfect square. Clearly, it must be the square of an odd integer greater than $1$, namely, $8a+1=(2n+1)^2$ with some $n\in\mathbb{N}$. This happens exactly for $a=n(n+1)/2$, with $n\in\mathbb{N}$, as claimed.
