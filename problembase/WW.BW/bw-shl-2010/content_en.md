# <lo-sample/> WW.BW.2010.A1

Find all quadruples of real numbers $(a,b,c,d)$ satisfying the system of equations

$$\begin{cases}
(b+c+d)^{2010}=3a\\
(a+c+d)^{2010}=3b\\
(a+b+d)^{2010}=3c\\
(a+b+c)^{2010}=3d.
\end{cases}$$

<small>

* domain:Alg
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(0,0,0,0)$ and $\left(\frac13,\frac13,\frac13,\frac13\right)$

</small>

## Solution-1

There are two solutions: $(0,0,0,0)$ and $(\frac13,\frac13,\frac13,\frac13)$.

If $(a,b,c,d)$ satisfies the equations, then we may as well assume $a\leq b\leq c\leq d$. These are non-negative because an even power of a real number is always non-negative. It follows that

$$b+c+d\geq a+c+d\geq a+b+d\geq a+b+c$$

and since $x\mapsto x^{2010}$ is increasing for $x\geq 0$ we have that

$$3a=(b+c+d)^{2010}\geq(a+c+d)^{2010}\geq(a+b+d)^{2010}\geq(a+b+c)^{2010}=3d.$$

We conclude that $a=b=c=d$ and all the equations take the form $(3a)^{2010}=3a$, so $a=0$ or $3a=1$. Finally, it is clear that $a=b=c=d=0$ and $a=b=c=d=\frac13$ solve the system.



# <lo-sample/> WW.BW.2010.A2

Solve in positive integers $x$, $y$, $z$, $t$, with $x\geq y\geq z$:

$$t!=x!+2y!+3z!.$$

<small>

* domain:Alg
* source:Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(x,y,z,t)=(1,1,1,3)$, $(3,3,2,4)$, $(5,5,5,6)$

</small>

## Solution-1

Since $t>x$, $(x+1)!\leq t!\leq(1+2+3)x!=6x!$. So $x+1\leq 6$ and $x\leq 5$. Consider the possible values of $x$.

If $x=1$, the equality is $t!=6$. So $(x,y,z,t)=(1,1,1,2)$ is a solution.

If $x=2$, $3!\leq t!\leq 6\cdot 2!<4!$. So $t=3$, and we have to solve $6=2+2y!+3z!\geq 7$. No solution.

If $x=3$, $4!\leq t!\leq 6\cdot 3!<5!$. So $t=4$ and we have to solve $24=6+2y!+3z!$. For parity reasons, $z\geq 2$. Of the remaining possibilities, $y=3$, $z=2$ gives a solution. So $(3,3,2,4)$ is another solution.

If $x=4$, $5!\leq t!\leq 6\cdot 4!<6!$. So $t=5$, and the equation to solve is $96=2y!+3z!$. Clearly $z<4$. Then $2y!+3z!\leq 2\cdot 24+3\cdot 6<96$. No solutions.

Finally, if $x=5$, $6!\leq t!\leq 6\cdot 5!=6!$. Clearly $(5,5,5,6)$ is a solution, but if $z<5$, $x!+2y!+3z!<6!$.



# <lo-sample/> WW.BW.2010.A3

Let $1<r<2$ be a rational number. Prove that there exist three integers $k$, $m$, $n$ such that

$$r=\frac{k^3+m^3}{k^3+n^3}.$$

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $r=\frac pq$ with $1\leq q\leq p\leq 2q$. First notice that for any $k$, $m$ and $n$,

$$\frac{k^3+m^3}{k^3+n^3}=\frac{k+m}{k+n}\cdot\frac{k^2-km+m^2}{k^2-kn+n^2}.$$

We have that $k^2-km+m^2=k^2-kn+n^2$ if and only if $m^2-n^2=k(m-n)$. Now assume $k=m+n$ and $m\neq n$. Then

$$\frac{k^3+m^3}{k^3+n^3}=\frac{k+m}{k+n}=\frac{k+m}{2k-m}$$

and the system

$$\begin{cases}
k+m=3p\\
2k-m=3q
\end{cases}$$

has the solution $k=p+q$, $m=2p-q$ where $k$ and $m$ are positive integers. Finally $n=k-m=2q-p$.



# <lo-sample/> WW.BW.2010.A4

The polynomial $P(x)=2x^3-30x^2+cx$ takes consecutive integer values for three consecutive integers. Determine these values.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$244$, $245$, $246$

</small>

## Solution-1

Assume $P(m-1)=n-1$, $P(m)=n$ and $P(m+1)=n+1$. We have

$$\pm1=(n\pm1)-1=P(m\pm1)-P(m)=\pm6m^2+6m\pm2\mp60m-30\pm c$$

and adding these two equations together we get

$$0=12m-60$$

so $m=5$. Put $m=5$ into either of the equations in the first display to get $c=149$. Finally, $P(5)=245$, so the values are $244$, $245$, and $246$.



# <lo-sample/> WW.BW.2010.A5

Let $x$ be a positive acute angle. Prove that

$$\cos^2(x)\cot(x)+\sin^2(x)\tan(x)\geq 1.$$

<small>

* domain:Alg
* source:Norway
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The geometric-arithmetic inequality gives

$$\cos x\sin x\leq \frac{\cos^2 x+\sin^2 x}{2}=\frac12.$$

It follows that

$$1=(\cos^2 x+\sin^2 x)^2=\cos^4 x+\sin^4 x+2\cos^2 x\sin^2 x\leq \cos^4 x+\sin^4 x+\tfrac12$$

so

$$\cos^4 x+\sin^4 x\geq \tfrac12\geq \cos x\sin x.$$

The required inequality follows.



# <lo-sample/> WW.BW.2010.A6

Let $x_1,x_2,\ldots,x_n$ $(n\geq 2)$ be real numbers greater than $1$. Suppose that $|x_i-x_{i+1}|<1$ for $i=1,2,\ldots,n-1$. Prove that

$$\frac{x_1}{x_2}+\frac{x_2}{x_3}+\ldots+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1}<2n-1.$$

<small>

* domain:Alg
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The proof is by induction on $n$.

We establish first the base case $n=2$. Suppose that $x_1>1$, $x_2>1$, $|x_1-x_2|<1$ and moreover $x_1\leq x_2$. Then

$$\frac{x_1}{x_2}+\frac{x_2}{x_1}\leq 1+\frac{x_2}{x_1}<1+\frac{x_1+1}{x_1}=2+\frac1{x_1}<2+1=2\cdot 2-1.$$

Now we proceed to the inductive step, and assume that the numbers $x_1,x_2,\ldots,x_n,x_{n+1}>1$ are given such that $|x_i-x_{i+1}|<1$ for $i=1,2,\ldots,n-1,n$. Let

$$S=\frac{x_1}{x_2}+\frac{x_2}{x_3}+\ldots+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1},\qquad S'=\frac{x_1}{x_2}+\frac{x_2}{x_3}+\ldots+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_{n+1}}+\frac{x_{n+1}}{x_1}.$$

The inductive assumption is that $S<2n-1$ and the goal is that $S'<2n+1$. From the above relations involving $S$ and $S'$ we see that it suffices to prove the inequality

$$\frac{x_n}{x_{n+1}}+\frac{x_{n+1}-x_n}{x_1}\leq 2.$$

We consider two cases. If $x_n\leq x_{n+1}$, then using the conditions $x_1>1$ and $x_{n+1}-x_n<1$ we obtain

$$\frac{x_n}{x_{n+1}}+\frac{x_{n+1}-x_n}{x_1}\leq 1+\frac{x_{n+1}-x_n}{x_1}<1+\frac1{x_1}<2,$$

and if $x_n>x_{n+1}$, then using the conditions $x_n<x_{n+1}+1$ and $x_{n+1}>1$ we get

$$\frac{x_n}{x_{n+1}}+\frac{x_{n+1}-x_n}{x_1}<\frac{x_n}{x_{n+1}}<\frac{x_{n+1}+1}{x_{n+1}}=1+\frac1{x_{n+1}}<1+1=2.$$

The induction is now complete.



# <lo-sample/> WW.BW.2010.A7

Prove the inequality for positive real numbers $x_1,x_2,\ldots,x_n$:

$$\begin{aligned}
\frac{x_1}{x_2+x_3}+\frac{x_2}{x_3+x_4}+\ldots+\frac{x_{n-2}}{x_{n-1}+x_n}+\frac{x_{n-1}}{x_n+x_1}+\frac{x_n}{x_1+x_2}\\
\geq \frac{x_2}{x_1+x_2}+\frac{x_3}{x_2+x_3}+\ldots+\frac{x_n}{x_{n-1}+x_n}+\frac{x_1}{x_n+x_1}.
\end{aligned}$$

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Observe that the product of $n$ fractions $\frac{x_k+x_{k+1}}{x_{k+1}+x_{k+2}}$ is equal to $1$ (we assume that $x_{n+1}=x_1$, etc.). Then by the Cauchy inequality we conclude that

$$\sum_{k=1}^{n}\frac{x_k+x_{k+1}}{x_{k+1}+x_{k+2}}\geq n=\sum_{k=1}^{n}\frac{x_{k+1}+x_{k+2}}{x_{k+1}+x_{k+2}}.$$

Hence

$$\sum_{k=1}^{n}\frac{x_k}{x_{k+1}+x_{k+2}}\geq \sum_{k=1}^{n}\frac{x_{k+2}}{x_{k+1}+x_{k+2}}=\sum_{k=1}^{n}\frac{x_{k+1}}{x_k+x_{k+1}}.$$



# <lo-sample/> WW.BW.2010.A8

Let $a$, $b$ and $c$ be positive real numbers with $1+a+b+c=2abc$. Prove the inequality

$$\frac{ab}{1+a+b}+\frac{bc}{1+b+c}+\frac{ca}{1+c+a}\geq \frac{3}{2}.$$

<small>

* domain:Alg
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We set $x=\frac1a+1$, $y=\frac1b+1$ and $z=\frac1c+1$. Then we have the following identity:

$$
\begin{aligned}
\frac{ab}{a+b+1}
&=\frac{ab(1+c)}{(1+a+b)(1+c)}
=\frac{ab+abc}{1+a+b+c+ac+bc}\\
&=\frac{ab+abc}{2abc+ac+bc}
=\frac{\frac1c+1}{\frac1a+1+\frac1b+1}
=\frac{z}{x+y}.
\end{aligned}
$$

In an analogous way, we can show that $\frac{bc}{b+c+1}=\frac{x}{y+z}$ and $\frac{ca}{c+a+1}=\frac{y}{z+x}$. Thus the assertion is equivalent to Nesbitt’s inequality

$$
\frac{z}{x+y}+\frac{x}{y+z}+\frac{y}{z+x}\geq \frac32
$$

which can be proved by applying the harmonic-arithmetic inequality to the triple $(x+y,y+z,x+z)$.



# <lo-sample/> WW.BW.2010.A9

Find all positive integers $n$ for which there exists a positive real number $C$ such that

$$\sum_{1\leq i<j\leq n}x_ix_j\leq C(x_1x_2+\ldots+x_{n-1}x_n+x_nx_1)$$

for all positive real numbers $x_1,\ldots,x_n$.

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1,2,3$

</small>

## Solution-1

**Answer:** $1$, $2$, $3$.

For $n=1$, $n=2$ or $n=3$, the inequality holds trivially for all positive $C$, for all $C\geq\frac12$, and for all $C\geq 1$, respectively.

Suppose $n\geq 4$. Let two positive real numbers $s$ and $t$ such that $s<t$ be fixed, and choose numbers $x_1,x_2,\ldots,x_n$ to be alternately equal to $s$ and $t$. Since the l.h.s. of the inequality contains the term $x_2x_4$ among others, it is greater than $t^2$. The r.h.s. equals $(n-1)st+x_nx_1$, but $x_nx_1=sx_n\leq st$, so the r.h.s. is not greater than $nst$. Hence

$$
\frac{\displaystyle\sum_{1\leq i<j\leq n}x_ix_j}{x_1x_2+\ldots+x_{n-1}x_n+x_nx_1}>\frac{t^2}{nst}=\frac{t}{ns}
$$

By choosing $s$ and $t$, one can make this ratio arbitrarily large.



# <lo-sample/> WW.BW.2010.A10

Let $a,b,c,d$ be real numbers such that $a,b\leq c,d$. Prove

$$(a+b+c+d)^2\geq 8(ac+bd).$$

When does equality hold?

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:Equality holds if and only if $a+d=b+c$ and either $a=d$ or $b=c$

</small>

## Solution-1

We have

$$
\begin{aligned}
D&=(a+b+c+d)^2-8(ac+bd)\\
&=(a+c)^2-4ac+(b+d)^2-4bd+2[(a+c)(b+d)-2ac-2bd]\\
&=(c-a)^2+(d-b)^2+2[(d-a)(c-b)-(b-a)(d-c)].
\end{aligned}
\tag{1}
$$

Without loss of generality $a\leq b$ can be assumed. Then, if $c>d$, the first term in the expression $(1)$ is positive and the following terms non-negative, so $D>0$. If $c\leq d$ we have

$$
(b-a)(d-c)\leq(c-a)(d-b), \tag{2}
$$

so

$$
D\geq(c-a-d+b)^2+2(d-a)(c-b)\geq 0. \tag{3}
$$

Equality in the second inequality in $(3)$ requires $a+d=b+c$ and either $a=d$ or $b=c$. When either $a=d$ or $b=c$ we have equality in $(2)$ and, therefore, in the first inequality in $(3)$. Thus for $a\leq b$ we have $D=0$ if and only if $a+d=b+c$ and either $a=d$ or $b=c$. Since both $D$ and this condition are symmetric in the pairs $(a,d)$ and $(b,c)$, the condition holds for $b>a$, as well.


## Solution-2

The number $D$ defined in Solution 1 is the discriminant of the quadratic polynomial

$$
q(x)=(x-a)(x-c)+(x-b)(x-d)
$$

This polynomial is positive when $x$ is sufficiently large and non-positive for $a,b\leq x\leq c,d$. It therefore has at a real root, so $D\geq 0$.



# <lo-sample/> WW.BW.2010.A11

Find all polynomials $P(x)$ with real coefficients such that

$$(x-2010)P(x+67)=xP(x)$$

for every integer $x$.

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$P(x)=c(x-67)(x-2\cdot 67)\ldots(x-30\cdot 67)$, where $c$ is any real number

</small>

## Solution-1

Taking $x=0$ in the given equality leads to $-2010P(67)=0$, implying $P(67)=0$. Whenever $i$ is an integer such that $1\leq i<30$ and $P(i\cdot 67)=0$, taking $x=i\cdot 67$ leads to $(i\cdot 67-2010)P((i+1)\cdot 67)=0$; as $i\cdot 67<2010$ for $i<30$, this implies $P((i+1)\cdot 67)=0$. Thus, by induction, $P(i\cdot 67)=0$ for all $i=1,2,\ldots,30$. Hence

$$P(x)\equiv(x-67)(x-2\cdot 67)\ldots(x-30\cdot 67)Q(x)$$

where $Q(x)$ is another polynomial.

Substituting this expression for $P$ in the original equality, one obtains

$$(x-2010)\cdot x(x-67)\ldots(x-29\cdot 67)Q(x+67)=x(x-67)(x-2\cdot 67)\ldots(x-30\cdot 67)Q(x)$$

which is equivalent to

$$x(x-67)(x-2\cdot 67)\ldots(x-30\cdot 67)(Q(x+67)-Q(x))=0. \tag{4}$$

By conditions of the problem, this holds for every integer $x$. Hence there are infinitely many roots of polynomial $Q(x+67)-Q(x)$, implying that $Q(x+67)-Q(x)\equiv 0$. Let $c=Q(0)$; then $Q(i\cdot 67)=c$ for every integer $i$ by easy induction. Thus polynomial $Q(x)-c$ has infinitely many roots whence $Q(x)\equiv c$.

Consequently, $P(x)=c(x-67)(x-2\cdot 67)\ldots(x-30\cdot 67)$ for some real number $c$. As equation $(4)$ shows, all such polynomials fit.



# <lo-sample/> WW.BW.2010.A12

Find all functions from the set of the real numbers to the set of the real numbers which satisfy the functional equation

$$f(f(x+y))=f(x^2-y^2)+4xyf(x+y)$$

for all real numbers $x$ and $y$

<small>

* domain:Alg
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$, $f(x)=x^2$, $f(x)=-x^2$

</small>

## Solution-1

Let $u=x+y$ and $v=x-y$. If the function $f$ satisfies the equation, then

$$f^2(u)=f(uv)+(u^2-v^2)f(u).$$

Setting $u=1$ gives $f^2(1)=f(v)+(1-v^2)f(1)$. Setting also $v=1$ gives $f^2(1)=f(1)$ so we have

$$f(v)=cv^2\qquad\text{where }c=f(1).$$

From $f^2(1)=f(1)$ we now get

$$c^3=f(c)=f^2(1)=f(1)=c$$

so $c\in\{0,\pm1\}$. Finally

$$c(cu^2)^2=c(uv)^2+(u^2-v^2)cu^2$$

if $c^3=c$ so the functions $f_c(x)=cx^2$ for $c\in\{0,\pm1\}$ do indeed give solutions.



# <lo-sample/> WW.BW.2010.A13

Let $\mathbb{R}$ denote the set of real numbers. Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that

$$f(x^2)+f(xy)=f(x)f(y)+yf(x)+xf(x+y)$$

for all $x,y\in\mathbb{R}$.

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$, $f(x)=-x$, $f(x)=2-x$

</small>

## Solution-1

Setting $x=0$ in the equation we get $f(0)f(y)=(2-y)f(0)$. If $f(0)\ne 0$, then $f(y)=2-y$ and it is easy to verify that this is a solution to the equation.

Now assume $f(0)=0$. Setting $y=0$ in the equation we get $f(x^2)=xf(x)$. Interchanging $x$ and $y$ and subtracting from the original equation we get

$$xf(x)-yf(y)=yf(x)-xf(y)+(x-y)f(x+y)$$

or equivalently

$$(x-y)(f(x)+f(y))=(x-y)f(x+y).$$

For $x\ne y$ we therefore have $f(x+y)=f(x)+f(y)$. Since $f(0)=0$ this clearly also holds for $x=0$, and for $x=y\ne 0$ we have

$$f(2x)=f\left(\tfrac{x}{3}\right)+f\left(\tfrac{5x}{3}\right)=f\left(\tfrac{x}{3}\right)+f\left(\tfrac{2x}{3}\right)+f(x)=f(x)+f(x).$$

Setting $x=y$ in the original equation, using $f(x^2)=xf(x)$ and $f(2x)=2f(x)$ we get

$$0=f(x)^2+xf(x)=f(x)(f(x)+x).$$

This holds for all $x$ if either $f(x)=0$ for all $x$, or if $f(x)=-x$. It is easy to verify that both are solutions to the original equation.



# <lo-sample/> WW.BW.2010.A14

A function $f$ is defined on the set of positive integers $N$ and takes positive integers as its values. It is known that for all $n\geq 3$

$$f(n)=\left\lceil\sqrt{f(n-1)f(n-2)+n}\right\rceil$$

Prove that there is an integer $n$ such that $f(n)=n$.

### Note

If $x$ is a real number, then $\lceil x\rceil$ is the integer that satisfies $\lceil x\rceil-1<x\leq\lceil x\rceil$.

<small>

* domain:Alg
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

First note that if $f(n-2)>n-2$ and $f(n-1)>n-1$, then

$$f(n)\geqslant \left\lceil\sqrt{(n-1)(n-2)+n}\right\rceil=\left\lceil\sqrt{(n-1)^2+1}\right\rceil=n. \tag{5}$$

Let’s assume that $f(n)\ne n$ for all $n$. Then $f(1)>1$ and we have two cases $f(2)>2$ or $f(2)=1$.

**Case 1:** If $f(2)>2$, then we get $f(n)>n$ for all $n$ by induction using (5) (equality is not possible by assumption). Now we show that this is impossible. Consider another function $g(n)$ satisfying the same equation $g(n)=\left\lceil\sqrt{g(n-1)g(n-2)+n}\right\rceil$ with starting values $g(1)=g(2)=\max(f(1),f(2))=k$. Clearly $f(n)\leqslant g(n)$ for all $n$. But the function $g$ can easily be computed:

**Lemma.** $g(2i+1)=g(2i+2)=k+i$ for $0\leqslant i\leqslant k-2$.

The Lemma gives us the contradiction $2k-2<f(2k-2)\leqslant g(2k-2)=2k-2$.

*Proof of the Lemma.* We proceed by induction. For $i=0$ we have $g(1)=g(2)=k$. If the case for $i-1$ has already been proven, then

$$\begin{aligned}
g(2i+1)&=\left\lceil\sqrt{(k+i-1)^2+2i+1}\right\rceil=\left\lceil\sqrt{(k+i)^2-2k+3}\right\rceil=k+i,\\
g(2i+2)&=\left\lceil\sqrt{(k+i-1)(k+i)+2i+2}\right\rceil=\left\lceil\sqrt{(k+i)^2-k+i+2}\right\rceil=k+i.
\end{aligned}$$

**Case 2:** If $f(2)=1$, then $f(1)\geqslant 2$ so $f(3)\geqslant\left\lceil\sqrt{1\cdot 2+3}\right\rceil=3$. As $f(3)\ne 3$ we have $f(3)\geqslant 4$. There are three cases.

* If $f(3)\geqslant 13$, then $f(4)\geqslant\left\lceil\sqrt{13\cdot 1+4}\right\rceil=5$ and we get $f(n)>n$ for $n\geqslant 3$ by induction using (5). From this we get a contradiction as in case 1.
* If $6\leqslant f(3)\leqslant 12$, then $f(4)=\left\lceil\sqrt{f(3)\cdot 1+4}\right\rceil=4$ and we have a contradiction.
* If $4\leqslant f(3)\leqslant 5$, then $f(4)=\left\lceil\sqrt{f(3)\cdot 1+4}\right\rceil=3$ and $f(5)=\left\lceil\sqrt{f(3)\cdot 3+5}\right\rceil=5$ so we have a contradiction.



# <lo-sample/> WW.BW.2010.A15

Let $x_1$ and $x_2$ be real numbers and $0<p<1$. Define $x_n=px_{n-1}+(1-p)x_{n-2}$ for $n=3,4,\ldots$. Show that the sequence $(x_n)$ converges and determine $\lim_{n\to\infty}x_n$.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{x_2+(1-p)x_1}{2-p}$

</small>

## Solution-1

Set $q=1-p$. Let $n\geqslant 4$. Then

$$\begin{aligned}
x_{n+1}-x_{n-1}&=px_n+qx_{n-1}-px_{n-2}-qx_{n-3}\\
&=p^2x_{n-1}+pqx_{n-2}+qx_{n-1}-px_{n-2}-qx_{n-3}\\
&=p^2x_{n-1}+p(q-1)x_{n-2}+q(x_{n-1}-x_{n-3})\\
&=p^2x_{n-1}-p^2x_{n-2}+q(x_{n-1}-x_{n-3})\\
&=p^2x_{n-1}-px_{n-1}+pqx_{n-3}+q(x_{n-1}-x_{n-3})\\
&=-pqx_{n-1}+pqx_{n-3}+q(x_{n-1}-x_{n-3})\\
&=q^2(x_{n-1}-x_{n-3}).
\end{aligned}$$

So

$$x_{2n+1}-x_1=\sum_{k=1}^{n}(x_{2k+1}-x_{2k-1})=(x_3-x_1)\sum_{k=0}^{n-1}q^{2k}\to\frac{x_3-x_1}{1-q^2}.$$

Similarly,

$$x_{2n}-x_2\to\frac{x_4-x_2}{1-q^2}.$$

But

$$\frac{x_3-x_1}{1-q^2}+x_1=\frac{px_2+qx_1-q^2x_1}{1-q^2}=\frac{px_2+pqx_1}{p(1+q)}=\frac{x_2+qx_1}{1+q}$$

and

$$\frac{x_4-x_2}{1-q^2}+x_2=\frac{px_3+qx_2-q^2x_2}{1-q^2}=\frac{px_3+qx_2}{1+q}=\frac{px_2+qx_1+qx_2}{1+q}=\frac{x_2+qx_1}{1+q}.$$

So the sequences $(x_{2k+1})$ and $(x_{2k})$ both converge to the same limit. So $(x_n)$ converges and its limit is

$$\frac{x_2+qx_1}{1+q}=\frac{x_2+(1-p)x_1}{2-p}.$$



# <lo-sample/> WW.BW.2010.C1

The $n \times n$ board is colored in $n$ colors such that the main diagonal (from top-left to right-bottom) is colored in the first color; the two adjacent diagonals are colored in the second color; the two next diagonals (one from above and one from below) are colored in the third color, etc.; the two corners (top-right and bottom-left) are colored in $n$-th color. It happens that it is possible to place on the board $n$ non-attacking rooks such that no two rooks stand on the cells of the same color. Prove that $n \equiv 0$ or $1 \pmod 4$.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Use the usual coordinate system for which the cells of the main diagonal have coordinates $(k,k)$, where $k=1,\ldots,n$. Let $(k,f(k))$ be the coordinates of the $k$-th rook. Then by color restrictions for rooks we have

$$\sum_{k=1}^{n}(f(k)-k)^2=\sum_{i=0}^{n-1}i^2=\frac{n(n-1)(2n-1)}{6}.$$

Since the rooks are non-attacking we have

$$\sum_{k=1}^{n}(f(k))^2=\sum_{i=1}^{n}i^2=\frac{n(n+1)(2n+1)}{6}.$$

By subtracting these equalities we obtain

$$\sum_{k=1}^{n}kf(k)=\frac{n(2n^2+9n+1)}{12}.$$

Now it is trivial to check that the last number is integer if and only if $n\equiv 0$ or $1\pmod 4$.



# <lo-sample/> WW.BW.2010.C2

There are a few cities in a country; one of them is the capital. There is a direct flight between any two of the cities, and any flight connecting two given cities has the same price. Suppose that all trips that begin and end in the same city and go exactly once through every other city have the same total cost. Prove that all trips that begin and end in the same city, miss the capital and go exactly once through every remaining city have the same total cost.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $C$ be the capital and $C_1,C_2,\ldots,C_n$ be the remaining cities. Denote by $d(x,y)$ the price of the connection between the cities $x$ and $y$, and let $\sigma$ be the total price of a round trip going exactly once through each city.

Now consider a round trip missing the capital and visiting every other city exactly once; let $s$ be the total price of that trip. Suppose $C_i$ and $C_j$ are two consecutive cities on the route. Replacing the flight $C_i\to C_j$ by two flights: from $C_i$ to the capital and from the capital to $C_j$, we get a round trip through all cities, with total price $\sigma$. It follows that $\sigma=s+d(C,C_i)+d(C,C_j)-d(C_i,C_j)$, so it remains to show that the quantity $\alpha(i,j)=d(C,C_i)+d(C,C_j)-d(C_i,C_j)$ is the same for all $2$-element subsets $\{i,j\}\subset\{1,2,\ldots,n\}$.

For this purpose, note that $\alpha(i,j)=\alpha(i,k)$ whenever $i$, $j$, $k$ are three distinct indices; indeed, this equality is equivalent to $d(C_j,C)+d(C,C_i)+d(C_i,C_k)=d(C_j,C_i)+d(C_i,C)+d(C,C_k)$, which is true by considering any trip from $C_k$ to $C_j$ going through all cities except $C$ and $C_i$ exactly once and completing this trip to a round trip in two ways: $C_j\to C\to C_i\to C_k$ and $C_j\to C_i\to C\to C_k$. Therefore the values of $\alpha$ coincide on any pair of $2$-element sets sharing a common element. But then clearly $\alpha(i,j)=\alpha(i,j')=\alpha(i',j')$ for all indices $i$, $j$, $i'$, $j'$ with $i\ne j$, $i'\ne j'$, and the solution is complete.



# <lo-sample/> WW.BW.2010.C3

On a rectangular board with $n$ rows and $n+1$ columns, some tokens are placed. Prove that it is always possible to choose a non-trivial number of columns, such that in each row of these, there is an even number of tokens.

<small>

* domain:Comb
* source:Sweden
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The case $n=1$ is easily checked. Proceed by induction. A board with $n$ rows and $n+1$ columns may be considered as a map

$$A:[n+1]\times[n]\to\{0,1\},$$

where $A(x,y)=1$ indicates the presence of a token on square $(x,y)$, and $A(x,y)=0$ the absence of one. If now column $n+1$ is empty, we may choose that one. Suppose then that column $n+1$ is non-empty, and, without loss of generality, that $A(n+1,n)=1$. Define a new board

$$B:[n+1]\times[n]\to\{0,1\}$$

by

$$B(x,y)=\begin{cases}
A(x,y)+A(n+1,y)\pmod 2 & \text{if }x\leq n\text{ and }A(x,n)=1,\\
A(x,y) & \text{otherwise.}
\end{cases}$$

Notice that the board $B$ is obtained by adding the $(n+1)$-st column of $A$ (modulo $2$) to the $y$-th column of $A$ if there is a token on square $(y,n)$. Then the only column of $B$ that contains a token in row $n$ is the $(n+1)$-st. Considering the first $n$ columns and $n-1$ rows of $B$, we can by induction choose some columns of this smaller board with an even number of tokens in each row. Choose the same rows from boards $A$ and $B$. If $A$ and $B$ differ in two of these chosen columns, say $i$ and $j$, then it is because we added the last column of $A$ to columns $i$ and $j$ in $A$ to obtain the corresponding columns of $B$. But then we have added an even number of tokens to each row in these two columns. Pairing off the different chosen columns, we end with at most one column that is different. If there are none, we are done, otherwise we add column $n+1$ to the chosen ones to pair off the last chosen column that differs between $A$ and $B$.

(The problem amounts to the trivial observation that $n+1$ vectors in $\mathbb{Z}_2^n$ are linearly dependent, or that a system of $n$ equations in $n+1$ unknowns (over $\mathbb{Z}_2$) always has a non-trivial solution. The above solution describes in essence the successive elimination of such a system.)



# <lo-sample/> WW.BW.2010.C4

Find out whether or not there exist two disjoint infinite sets $A$ and $B$ in the plane satisfying the following conditions:

(i) No three points in $A \cup B$ are collinear and the distance of any pair of points in $A \cup B$ is at least $1$.

(ii) There is a point of $A$ in any triangle whose vertices are in $B$ and there is a point of $B$ in every triangle whose vertices are in $A$.

<small>

* domain:Comb
* source:Finland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No, such sets do not exist

</small>

## Solution-1

We first observe that for some set $S$ of five points in $A$, the convex hull of $S$ contains no further points of $A$. For let $S_1$ be a set of five points in $A$, and let $P$, $Q\in S_1$ be such that $S_1$ is in the half plane determined by the line $PQ$. We may suppose that $S_1$ is on the left hand side as one walks from $P$ to $Q$. There is, because of (i), only a finite number of points of $A$ in the convex hull of $S_1$. If one turns a line around $P$ counterclockwise, there will be three first positions of the line such that the line meets points of $S_1$. Assuming these points to be $P_1$, $P_2$, and $P_3$, one obtains the set $\{P,Q,P_1,P_2,P_3\}=S$ such that the only points of $A$ in the convex hull of $S$ are precisely those of $S$. Now assume the convex hull of $S$ is a pentagon $\Pi$ with the points of $S$ as its vertices. $\Pi$ can be divided into three triangles, each of which contain a point of $B$. But these in turn contain a point of $A$, not belonging to $S$. If the convex hull of $S$ is a quadrilateral, the vertices and the one point of $S$ in the interior generate four disjoint triangles, four points of $B$, two disjoint triangles with vertices in $B$, and two points of $A$ in the interior of the quadrangle. Again a contradiction. If, finally, the convex hull of $S$ is a triangle, there will be five disjoint triangles with the points of $S$ as the vertices, five points of $B$ inside the convex hull of $S$, and three points of $A$ inside the pentagon formed by these five points. A contradiction.



# <lo-sample/> WW.BW.2010.C5

Albert, Ben and Carla are looking at the dust in the air, and Ben says that if there are $1000$ dust grains in a $10\text{cm}\times 10\text{cm}\times 10\text{cm}$ box, then no matter how they are situated, he can choose a point such that there are at least $10$ dust grains in a distance of at most $2$ cm from the point, but Albert does not believe him. Carla says that no matter how the dust grains are situated, she can choose a point such that there are at least $10$ dust grains in a distance of at most $2$ cm and at least $1$ cm from the point, but Ben does not believe her. Determine who is right, Albert, Ben or Carla.

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:Carla is right

</small>

## Solution-1

Carla is right. Take each dust grain and colour all points in a distance of at most $2\mathrm{cm}$ and at least $1\mathrm{cm}$ from the grain. Then we have coloured a volume of $1000\cdot\frac{4}{3}\cdot\pi\cdot(2^3-1^3)=\frac{28000}{3}\pi\mathrm{cm}^3>28000\mathrm{cm}^3$ counted with multiplicity. All the coloured points are contained in a $14\mathrm{cm}\times14\mathrm{cm}\times14\mathrm{cm}$ box of volume $14^3=2744\mathrm{cm}^3$. Hence there is a point that is coloured at least $10$ times, and then there are at least $10$ points in a distance of at most $2\mathrm{cm}$ and at least $1\mathrm{cm}$ from this point.



# <lo-sample/> WW.BW.2010.C6

In a group of $30$ people, every member initially had a hat. One day each member sent his hat to a different member (a member could have received more than one hat). Prove that there exists a subgroup of $10$ people such that no member of the subgroup has received a hat from another member of the subgroup.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $S$ be the given group of $30$ people. Consider all subsets $A\subset S$ such that no member of $A$ received a hat from a member of $A$. Among such subsets, let $T$ be a subset of maximal cardinality. The assertion of the problem is that $|T|\geq 10$.

Let $U\subset S$ consist of all people that have received a hat from a person belonging to $T$. Now consider any member $x\in S\setminus(T\cup U)$. Since $x\notin U$, no member of $T$ sent his hat to $x$. It follows that no member of $T$ sent a hat to a person from $T\cup\{x\}$. But the maximality of $T$ implies that some person from $T\cup\{x\}$ sent his hat to a person from the same subset. This means that $x$ sent his hat to a person from $T$. Consequently, all members of the subset $S\setminus(T\cup U)$ sent their hats to people in $T$. In particular, $S\setminus(T\cup U)$ has the property described in the beginning. The maximality of $T$ gives $|S\setminus(T\cup U)|\leq |T|$. Finally, we obviously have $|U|\leq |T|$, so

$$|T|\geq |S\setminus(T\cup U)|=|S|-|T|-|U|\geq |S|-2|T|,$$

or $|T|\geq \frac{1}{3}|S|=10$, as desired.



# <lo-sample/> WW.BW.2010.C7

The numbers from $1$ to $2010$ are partitioned into three subsets $A$, $B$, and $C$, each containing exactly $670$ elements. Prove that there exist three numbers, one in each set, such that one is the sum of the other two.

<small>

* domain:Comb
* source:Sweden
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume no such numbers exist. Without loss of generality, assume $1,2,\ldots,n-1\in A$, but $n\in B$. Consider an $x\in C$, and suppose that $x-1\notin A$.

If $x-1\in B$, the triple $(1,x-1,x)$ satisfies the condition. So suppose $x-1\in C$. Then $x-n\in A$ would yield a triple $(x-n,n,x)$, and $x-n\in B$ a triple $(n-1,x-n,x-1)$; hence we may assume $x-n\in C$. $x-n-1\in A$ would yield a triple $(x-n-1,n,x-1)$, and $x-n-1\in B$ a triple $(n-1,x-n-1,x)$. It follows that $x-n-1\in C$. It may now be shown by induction that the numbers $x-kn$ and $x-kn-1$ will belong to $C$ for all natural numbers $k$. But this is clearly impossible, as the consecutive numbers $1,\ldots,n-1$ are all in $A$.

Our assumption that $x-1\notin A$ was thus erroneous, and we conclude that, in fact, $x-1\in A$. Consequently, whenever $x\in C$, we must have $x-1\in A$. But $A$ and $C$ have the same number of elements. Therefore, also the converse holds: $x+1\in C$ whenever $x\in A$. Since $1\in A$, it follows that $2\in C$, and we have arrived at a contradiction.



# <lo-sample/> WW.BW.2010.C8

The entries of an $8 \times 8$ chessboard are numbered by the numbers $1, 2\ldots, 64$ in such a way that the sum of the four numbers in each of its parts of one of the forms is divisible by the same integer $N$. For which of the integers $3, 4, 5$ is this possible?

![](WW.BW.2010.C8.png)

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:Only for $N=4$

</small>

## Solution-1

Let’s investigate the following five chessboard cells:

![](WW.BW.2010.C8A.png)

Numbers in cells “A” and “B” must have the same remainder modulo $N$, because shaded cells are common for two forms (shaded cells $+$ “A” and shaded cells $+$ “B”). Investigating all possible form placements, we will get that numbers in cells marked by the same lowercase letter must have the same remainder modulo $N$.

$$\begin{array}{|c|c|c|c|c|c|c|c|}
\hline
a&b&c&d&a&b&c&d\\ \hline
e&f&g&h&e&f&g&h\\ \hline
c&d&a&b&c&d&a&b\\ \hline
g&h&e&f&g&h&e&f\\ \hline
a&b&c&d&a&b&c&d\\ \hline
e&f&g&h&e&f&g&h\\ \hline
c&d&a&b&c&d&a&b\\ \hline
g&h&e&f&g&h&e&f\\ \hline
\end{array}$$

For $8\times 8$ chessboard there will be $8$ groups with $8$ cells in each group having the same remainder modulo $N$. In case of $N=3$ or $N=5$ it is not possible to split all numbers in such groups. If $N=4$ one valid distribution of numbers modulo $4$ is:

$$\begin{array}{|c|c|c|c|c|c|c|c|}
\hline
1&2&3&0&1&2&3&0\\ \hline
0&3&2&1&0&3&2&1\\ \hline
3&0&1&2&3&0&1&2\\ \hline
2&1&0&3&2&1&0&3\\ \hline
1&2&3&0&1&2&3&0\\ \hline
0&3&2&1&0&3&2&1\\ \hline
3&0&1&2&3&0&1&2\\ \hline
2&1&0&3&2&1&0&3\\ \hline
\end{array}$$



# <lo-sample/> WW.BW.2010.C9

There is a pile of $1000$ matches. Two players each take turns and can take up to $5$ matches. It is also allowed at most $10$ times during the whole game to take $6$ matches. (There are no restrictions who uses this possibility, for example $1$ exceptional move can be done by the first player, and, say, $3$ moves by the second.) Whoever takes the last match wins. Determine who wins this game.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:The second player wins

</small>

## Solution-1

**Answer:** the second player wins.

Let $r$ be the number of the remaining exceptional moves in the current position (at the beginning of the game $r=10$ and $r$ decreases during the game). The winning strategy of the second player is the following. After his move the number of matches in the pile must have the form $6n+r$, where $n>r$, or $7n$, where $n\leq r$ (observe that $6n+r=7n$ for $n=r$).

At the beginning of the game the initial number of matches $1000=6\cdot 165+10$ agrees with this strategy.

What happens during two consecutive moves?

Consider the case $n>r$ first. If the first player takes $k=1,2,\ldots 5$ matches (and hence $r$ is not changing during his move) then the second player takes $6-k$ matches. So players take $6$ matches together and the pile contains now $6(n-1)+r$ matches.

If the first player takes $6$ matches, then $r$ decreases by $1$. The second player takes $1$ match. After his turn the pile contains $6(n-1)+(r-1)$ matches as he wish.

Now consider the case $n\leq r$. In this situation we have much enough exceptional moves, and we may assume that now each move the players can take up to $6$ matches. Then if the first player takes $k$ matches, the second player takes $7-k$ matches.



# <lo-sample/> WW.BW.2010.C10

Let $n$ be an integer with $n \geq 3$. Consider all dissections of a convex $n$-gon into triangles by $n-3$ diagonals that have no common points inside the polygon, and all colourings of the triangles with black and white so that triangles with a common side are always of a different colour. Find the least possible number of black triangles.

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\left\lfloor\frac{n-1}{3}\right\rfloor$

</small>

## Solution-1

**Answer:** $\left\lfloor\frac{n-1}{3}\right\rfloor$.

Let $f(n)$ denote the minimum number of black triangles in an $n$-gon. It is clear that $f(3)=0$ and that $f(n)$ is at least $1$ for $n=4,5,6$. It is easy to see that for $n=4,5,6$ there is a coloring with only one black triangle, so $f(n)=1$ for $n=4,5,6$.

First we prove by induction that $f(n)\leq\left\lfloor\frac{n-1}{3}\right\rfloor$. The case for $n=3,4,5$ has already been established. Given an $(n+3)$-gon, draw a diagonal that splits it into an $n$-gon and a $5$-gon. Color the $n$-gon with at most $\left\lfloor\frac{n-1}{3}\right\rfloor$ black triangles. We can then color the $5$-gon compatibly with only one black triangle so $f(n+3)\leq\left\lfloor\frac{n-1}{3}\right\rfloor+1=\left\lfloor\frac{n+3-1}{3}\right\rfloor$.

Now we prove by induction that $f(n)\geq\left\lfloor\frac{n-1}{3}\right\rfloor$. The case for $n=3,4,5$ has already been established. Given an $(n+3)$-gon, we color it with $f(n+3)$ black triangles and pick one of the black triangles. It separates three polygons from the $(n+3)$-gon, say an $(a+1)$-gon, $(b+1)$-gon and a $(c+1)$-gon such that $n+3=a+b+c$. We write $r_m$ for the remainder of the integer $m$ when divided by $3$. Then

$$\begin{aligned}
f(n+3)&\geq f(a+1)+f(b+1)+f(c+1)+1\\
&\geq \left\lfloor\frac a3\right\rfloor+\left\lfloor\frac b3\right\rfloor+\left\lfloor\frac c3\right\rfloor+1\\
&=\frac{a-r_a}{3}+\frac{b-r_b}{3}+\frac{c-r_c}{3}+1\\
&=\frac{n+3-1-r_n}{3}+\frac{4+r_n-(r_a+r_b+r_c)}{3}\\
&=\left\lfloor\frac{n+3-1}{3}\right\rfloor+\frac{4+r_n-(r_a+r_b+r_c)}{3}.
\end{aligned}$$

Since $0\leq r_n,r_a,r_b,r_c\leq 2$, we have that $4+r_n-(r_a+r_b+r_c)\geq 4+0-6=-2$. But since this number is divisible by $3$, it is in fact $\geq 0$. This completes the induction.


## Solution-2

**Answer:** $\left\lfloor\frac{n-1}{3}\right\rfloor$.

Call two triangles *neighbours* if they have a common side. Let the dissections of convex $n$-gons together with appropriate colourings be called *$n$-colourings*.

Observe that all triangles of an arbitrary $n$-colouring can be listed, starting with an arbitrary triangle and always continuing the list by a triangle that is a neighbour to some triangle already in the list. Indeed, suppose that some triangle $\triangle$ is missing from the list. Choose a point $A$ inside a triangle in the list, as well as a point $D$ inside $\triangle$. By convexity, the line segment $AD$ is entirely inside the polygon. As the vertices of the triangles are vertices of the polygon, $AD$ crosses the sides of the triangles only outside their vertices. Hence any consecutive triangles that $AD$ passes through are neighbours. The first triangle that ray $AD$ visits and that is not in the list is one that the list can be continued with.

Consider such a list of all triangles that starts with a white triangle. Each triangle has at most three neighbours and each black triangle has at least one neighbour occurring in the list before it. Thus at most two neighbours of any black triangle are following it in the list. Each white triangle except for the first one is a neighbour of some triangle preceding it in the list, and according to the construction, that triangle is black. Hence among all triangles except for the first one, there are at most twice as many white triangles as there are black triangles. Altogether, this means $w\leq 2b+1$ where $b$ and $w$ are the numbers of black and white triangles in the construction, respectively. Observe that this formula holds also if there are no white triangles.

Hence there are at most $3b+1$ triangles altogether, i.e., $n-2\leq 3b+1$. In integers, this implies $b\geq \lceil\frac n3\rceil-1$ which is equivalent to $b\geq \lfloor\frac{n-1}{3}\rfloor$.

This number of black triangles can be achieved as follows. Number all vertices of the polygon by $0$ through $n-1$.

If $n=3k$, $k\in\mathbb Z^+$, then draw diagonals $(0,3i-1)$, $(3i-1,3i+1)$, $(3i+1,0)$ for all $i=1,\ldots,k-1$. Colour black every triangle whose vertices are $0$, $3i-1$ and $3i+1$ for some $i=1,\ldots,k-1$.

If $n=3k-1$ or $n=3k-2$ then take a described $3k$-colouring and cut out $1$ or $2$ white triangles, respectively (e.g., triangles with vertices $0,1,2$ and $0,n-1,n-2$).



# <lo-sample/> WW.BW.2010.C11

Two players, Maker and Breaker are playing the following game: Maker starts, and the players take turns choosing distinct numbers from the set $\{0,1,\ldots,10\}$. Maker wins, if some of his chosen numbers form a strictly increasing arithmetic progression of length four, Breaker wins, if she manages to prevent this. Which of the players has a winning strategy?

<small>

* domain:Comb
* source:Finland
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:Breaker has a winning strategy

</small>

## Solution-1

We observe first that there are only two arithmetic progression of the desired kind that avoid the pair $\{4,7\}$, namely $(0,1,2,3)$ and $(0,3,6,9)$. Therefore, if Breaker manages to choose these as her first two moves, she wins: The two progressions have only two common points, $0$ and $3$. Thus, after the first three moves of Maker, at most one of these progressions is occupied by three moves of Maker. Breaker first picks the remaining element of that progression (or either of the progressions, if Maker has not chosen three elements from either) as her third move, and has time to kill (i.e., pick an element from) the remaining progression by her fourth move, which guarantees her win.

By symmetry, the pair $\{10-7,10-4\}=\{3,6\}$ is equally good as $\{4,7\}$ for Breaker. Let us show that $\{4,9\}$ is also this kind of a critical pair: Suppose that Breaker’s first two moves occupy this pair. The progressions $(0,1,2,3)$, $(5,6,7,8)$ and $(1,3,5,7)$ are the only strictly increasing progressions of length four from the set $\{0,1,\ldots,10\}$ that avoid $\{4,9\}$. The first two progressions are disjoint, and both meat $(1,3,5,7)$ in two elements. We may assume that from the first three moves of Maker, at most one is from the set $\{0,1,2,3\}$. If all three are from $\{5,6,7,8\}$, Breaker first kills the progression $(5,6,7,8)$ by picking the remaining free element, and then picks $1$ or $3$, whichever is free. If one of the first three moves of Maker is from $\{0,1,2,3\}$, then Breaker first kills two progressions by picking an element from $\{1,3,5,7\}$ and then has time to kill the remaining progression by her fourth move.

By symmetry, also $\{10-9,10-4\}=\{1,6\}$ is critical. However, now we see that Maker cannot occupy all critical sets in time: If his first move is $a\ne 4$, the Breaker moves $4$ and occupies either $\{4,7\}$ or $\{4,9\}$ by her second move. If Maker’s first pick is $4$, then Breaker picks $6$ and succeeds in occupying either $\{3,6\}$ or $\{1,6\}$.



# <lo-sample/> WW.BW.2010.C12

Bob tries to create a game for two players. He has decided that the game is to be played on a board with $n \times m$ squares. The first player marks not more than $x$ squares on the board. Then the second player tries to find $p$ squares in a row, horizontally, vertically or diagonally that have not been marked by the first player. The second player wins if he or she can find such squares, and the first player wins if the second player does not find such squares before the sun goes down.

Alice claims that if $p$ is a prime greater than $3$ and $x=\lfloor\frac{mn}{p}\rfloor$, then the first player can always win by marking the correct squares.

Prove that Alice is correct.

<small>

* domain:Comb
* source:Norway
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider first a board with $n\times pm$ squares, where squares with coordinates that can be written as $(x,y)=(i+ap,2i+bp)$ for some integers $a$, $b$ and $i$ are marked.

We will first show that there are no $p$ squares in a row that are not marked. Consider any fixed square $(x_0,y_0)$. The column containing this square has coordinates $(x_0,y)$, and solving the system

$$\begin{aligned}
i+ap&=x_0\\
2i+bp&=y
\end{aligned}$$

gives $y=bp+2(x_0-ap)=2x_0+p(b-a)$. Since $a$ and $b$ can be any integers it follows that every $p$th square is marked (ie. those that are kongruent to $2x_0$ modulo $p$). This meens that exactly $\frac{pm}{p}=m$ squares are marked in this column, and there are not $p$ unmarked squares in a row.

We now find which squares in the row containing $(x_0,y_0)$ are marked by solving the following system.

$$\begin{aligned}
i+ap&=x\\
2i+bp&=y_0
\end{aligned}$$

We get $2x=y_0+p(a-b)$, and since $2$ is relatively prime to $p$ we know that this equation has at least one solution. Also, if $x$ is a solution for some $a$ and $b$, then $x+kp$ are solutions for any integer $k$, and we proceed as before - every $p$th square is marked, and thus no $p$ squares in a row are unmarked.

For the diagonals containing $(x_0,y_0)$ the coordinates are $(x_0+t,y_0+t)$ and $(x_0+t,y_0-t)$ leading to equations

$$\begin{aligned}
i+ap&=x_0+t\\
2i+bp&=y_0+t
\end{aligned}$$

or

$$\begin{aligned}
i+ap&=x_0-t\\
2i+bp&=y_0+t
\end{aligned}$$

with respective solutions $t=(2a-b)p-2x_0+y_0$ and $3t=(b-2a)p+2x_0-y_0$. In the latter case we have to use that $3$ is relatively prime to $p$.

Now we go to the case where the board is $n\times m$. Alice has realized that the second player can cut the $n\times pm$ board into $p$ boards of size $n\times m$, and pick the one with the fewest number of marks. Since the total number of marks is $nm$ ($m$ columns with $n$ marks each), she knows that not all of them can have more than $\frac{nm}{p}$ marks, and thus at least one must have $\frac{nm}{p}$ or less. Since only integer number of marks is possible, the smallest must have at most $\lfloor\frac{nm}{p}\rfloor$. We have proved that noone can find $p$ unmarked squares in a row on the big board, so surely noone can find $p$ in a row on any of the smaller boards, proving Alice’s claim.



# <lo-sample/> WW.BW.2010.G1

In a rectangle $ABCD$ where $AB = 2BC$ the diagonals intersect in a point $E$, the angle bisector of the angle $\angle CAD$ intersect the side $CD$ in a point $F$ and the diagonal $BD$ in a point $G$, and $EG = 25$. Determine the length of $FC$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$FC=25+15\sqrt5$

</small>

## Solution-1

Let $x=BC$. Then $BD=\sqrt{5}x$ and $DE=\frac{\sqrt{5}}{2}x$. Since the angle bisector divides the opposite site in the ratio of the adjacent sides, $DG=\frac{2}{\sqrt{5}}GE$ and $DF=\frac{1}{\sqrt{5}}FC$. Hence

$$\frac{\sqrt{5}}{2}x=DE=DG+GE=\frac{2}{\sqrt{5}}GE+GE=10\sqrt{5}+25,$$

and then $x=20+10\sqrt{5}$. We now have

$$40+20\sqrt{5}=2x=DC=DF+FC=\frac{1}{\sqrt{5}}FC+FC,$$

and hence $FC=(40+20\sqrt{5})\frac{\sqrt{5}}{1+\sqrt{5}}=25+15\sqrt{5}$.



# <lo-sample/> WW.BW.2010.G2

Let $A_1A_2A_3A_4$ be a trapezoid (that is not a parallelogram).

**(A)** Show that the lengths of its sides $A_1A_2$, $A_2A_3$, $A_3A_4$, $A_4A_1$ (in this order) do not form an arithmetic progression.

**(B)** Show that there is a trapezoid $A_1A_2A_3A_4$ such that the lengths of its sides $A_1A_2$, $A_2A_3$, $A_3A_4$, $A_4A_1$ form an arithmetic progression after the order of the numbers is changed.

<small>

* domain:Geom
* source:Norway
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_ProveExistence
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume that the lengths of the sides form an arithmetic progression with the first term $a$ and the difference $d$. Suppose that sides $AB$ and $CD$ are parallel, $|AB|>|CD|$ and let $E$ be a point on $AB$ such that $|BE|=|CD|$. Then $|DE|=|CB|$ as opposite sides of a parallelogram, so $|AD|$ and $|DE|$ are two non-consequent terms of the arithmetic progression and $|AD|-|DE|=\pm 2d$. Further, $|AE|=|AB|-|DC|=2d$. We get a contradiction to the triangle inequality $|AE|>||AD|-|DE||$.

We take a triangle with sides $3,3,2$ and add a parallelogram with sides $1$ and $2$ on the side of length $2$ to obtain a trapezoid. Then the lengths of the sides are $1,2,4,3$.



# <lo-sample/> WW.BW.2010.G3

Does there exist a non-equilateral triangle, such that the angle between any two of its medians equals $120^\circ$?

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

No. Let $ABC$ be a triangle satisfying the condition. Assume that $AA'$ is its shortest median, and denote by $M$ the centroid. The Law of Sines gives

$$\frac{\sin\angle MBC}{\sin\angle MA'B}=\frac{MA'}{MB}=\frac{MA}{2MB}\leq\frac{1}{2}.$$

Hence $\angle MBC\leq 30^\circ$, with equality iff $\angle MA'B=90^\circ$ and $MA=MB$. Similarly, it is shown that $\angle MCB\leq 30^\circ$. But

$$\angle MBC+\angle MCB=180^\circ-\angle BMC=60^\circ,$$

so there must in fact be equality everywhere. All medians are equal, and the medians coincide with the altitudes. The triangle is equilateral.



# <lo-sample/> WW.BW.2010.G4

Assume that all angles of a triangle $ABC$ are acute. Let $D$ and $E$ be points on the sides $AC$ and $BC$ of the triangle such that $A, B, D$, and $E$ lie on the same circle. Further suppose the circle through $D, E$, and $C$ intersects the side $AB$ in two points $X$ and $Y$. Show that the midpoint of $XY$ is the foot of the altitude from $C$ to $AB$.

<small>

* domain:Geom
* source:Norway
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We write the power of the point $A$ with respect to the circle $\gamma$ trough $D$, $E$, and $C$:

$$|AX||AY|=|AD||AC|=|AC|^2-|AC||CD|.$$

Similarly, if we calculate the power of $B$ with respect to $\gamma$ we get

$$|BX||BY|=|BC|^2-|BC||CE|.$$

We have also that $|AC||CD|=|BC||CE|$, the power of the point $C$ with respect to the circle through $A,B,D$, and $E$. Further if $M$ is the middle point of $XY$ then

$$|AX||AY|=|AM|^2-|XM|^2 \quad\text{and}\quad |BX||BY|=|BM|^2-|XM|^2.$$

Combining the four displayed identities we get

$$|AM|^2-|BM|^2=|AC|^2-|BC|^2.$$

By the theorem of Pythagoras the same holds for the point $H$ on $AB$ such that $CH$ is the altitude of the triangle $ABC$. Then since $H$ lies on the side $AB$ we get

$$|AB|(|AM|-|BM|)=|AM|^2-|BM|^2=|AC|^2-|BC|^2=|AH|^2-|BH|^2=|AB|(|AH|-|BH|).$$

We conclude that $M=H$.



# <lo-sample/> WW.BW.2010.G5

Let $ABCD$ be a square and let $S$ be the point of intersection of its diagonals $AC$ and $BD$. Two circles $k$, $k'$ go through $A$, $C$ and $B$, $D$; respectively. Furthermore, $k$ and $k'$ intersect in exactly two different points $P$ and $Q$. Prove that $S$ lies on $PQ$.

<small>

* domain:Geom
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It is clear that $PQ$ is the radical axis of $k$ and $k'$. The power of $S$ with respect to $k$ is $-|AS|\cdot|CS|$ and the power of $S$ with respect to $k'$ is $-|BS|\cdot|DS|$. Because $ABCD$ is a square, these two numbers are clearly the same. Thus, $S$ has the same power with respect to $k$ and $k'$ and lies on the radical axis $PQ$ of $k$ and $k'$.



# <lo-sample/> WW.BW.2010.G6

A lizard wants to walk from one corner to the diametrically opposite corner of a regular dodecahedron with edge length $1$. Prove that the lizard has to walk a distance of at least $4$.

(A regular dodecahedron is a Platonic solid consisting of twelve regular pentagons.)

<small>

* domain:Geom
* source:Norway
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By unfolding the dodecahedron we see that there are two possible paths we need to consider.

![](WW.BW.2010.G6A.png)

Let $\theta$ be the angle between two diagonals in a regular pentagon. Then the angle at each vertex is $3\theta$. Let $d$ denote the length of the diagonal in the pentagons. Then considerations of similar triangles give

$$\frac{d-1}{1}=\frac{1}{d}$$

so $d^2=d+1$ or $d=\frac{1+\sqrt5}{2}$.

In the first case the law of cosine gives

$$|AB|^2=1+(3d)^2-6d\cos\theta$$

and

$$1=1+d^2-2d\cos\theta.$$

so

$$|AB|^2=1+9d^2-3d^2=1+6d^2=7+6d=10+3\sqrt5>10+3\times2=16.$$

Therefore $|AB|>4$.

In the second case the law of cosine gives

$$|DC|^2=1+(2+d)^2-2(2+d)\cos3\theta$$

and

$$d^2=1+1-2\cos3\theta$$

so

$$|DC|^2=1+(2+d)^2+(2+d)(d^2-2).$$

Expanding and using $d^2=d+1$ we get that

$$|DC|^2=7d+5=\frac12(17+7\sqrt5)$$

so $|DC|>4$ if and only if $7\sqrt5>15$, or equivalently $5>225/49$ which is clearly true.



# <lo-sample/> WW.BW.2010.G7

Given a circle such that it is possible to fit inside it six circles with radius $r$ so that they do not overlap. Prove that it is also possible to fit inside it seven circles with radius $r$ so that they do not overlap.

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We prove that the radius if a big circle is at least $3r$. If so then seven circles can be fitted inside it in a standard way as in figure 2.

Assume the contrary – that the radius of it is less than $3r$. Denote the center of the big circle – $O$ and the centers of small circles – $A_1,A_2,\ldots,A_6$ respectively. We see that none of the $A_1,A_2,\ldots,A_6$ can coincide with $O$ – in that case no other circle would fit inside. All distances $OA_1, OA_2, \ldots, OA_6$ are less than $2r$ – because all $A_1, A_2, \ldots, A_6$ should be a distance of at least $r$ from the border of the big circle. At least one of six angles $A_1OA_2, A_2OA_3, \ldots, A_6OA_1$, is less or equal than $60^\circ$ (figure $1$), assume that it is angle $A_1OA_2$. It follows that $A_1A_2$ cannot be the longest side of a triangle $A_1OA_2$, because $A_1OA_2$ is not the greatest angle of this triangle. Therefore $A_1A_2 \leq \max(OA_1, OA_2) < 2r$ from where it follows that circles with centers $A_1$ and $A_2$ overlap – a contradiction.

![](WW.BW.2010.G7A.png)

![](WW.BW.2010.G7B.png)



# <lo-sample/> WW.BW.2010.G8

The circles $C_1$ and $C_2$ intersect at $A$ and $B$. The points $P$ and $Q$ are on $C_2$, $P$ in the interior and $Q$ in the exterior of $C_1$. The lines $AP$ and $BP$ meet $C_1$ also at $X$ and $Y$, respectively, while the lines $QA$ and $QB$ meet $C_1$ also at $Z$ and $T$. Show that $XY = ZT$.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $\angle APB=\alpha$, $\angle AYB=\beta$. Then $\angle YPA=180^\circ-\alpha$ and $\angle XAY=180^\circ-(180^\circ-\alpha)-\beta=\alpha-\beta$. As $AQBP$ is cyclic, $\angle AQB=180^\circ-\alpha$. As $\angle ATB=\beta$, $\angle ZAT=\beta+180^\circ-\alpha=180^\circ-(\alpha-\beta)$. Now a chord subtended by some angle $\phi$ is equal to a chord subtended by $180^\circ-\phi$, and we are done.



# <lo-sample/> WW.BW.2010.G9

Let $AD$, $BE$ and $CF$ be the angle bisectors of triangle $ABC$. Assume

$$\frac{1}{AE}+\frac{1}{AF}=\left(\frac{1}{\sqrt{AB}}+\frac{1}{\sqrt{AC}}\right)^2.$$

Prove that $AE+AF=BC$.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $AB=c$, $BC=a$, $CA=b$. By the well-known property of angle bisectors,

$$AE=\frac{c}{a+c}\cdot b,\qquad AF=\frac{b}{a+b}\cdot c.$$

The equality of the problem now implies

$$\frac{1}{AE}+\frac{1}{AF}=\frac{a+c}{bc}+\frac{a+b}{bc}=\left(\frac{1}{\sqrt c}+\frac{1}{\sqrt b}\right)^2=\frac{b+2\sqrt{bc}+c}{bc},$$

or $a=\sqrt{bc}$. So we have, indeed,

$$AE+AF=\frac{bc}{a+c}+\frac{bc}{a+b}=\frac{bc}{\sqrt c(\sqrt b+\sqrt c)}+\frac{bc}{\sqrt b(\sqrt c+\sqrt b)}=\sqrt{bc}=a.$$



# <lo-sample/> WW.BW.2010.G10

A convex $n$-gon encloses a circle of radius $r$, and is itself enclosed within a circle of radius $R$. Prove that

$$\frac{r}{R}\leq \cos\frac{180^\circ}{n}.$$

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Fix a circle of radius $s$. We seek to maximise the area of a convex $n$-gon enclosed within this circle. It may be assumed that the $n$-gon is actually inscribed in the circle, for its area can only increase if the side lengths be extended, so that the polygon become inscribed. Its area is now easily seen to be

$$A=\sum_{k=1}^{n}\frac{1}{2}s^2\sin\alpha_k,$$

where the $\alpha_k$ are the central angles subtended by the sides of the polygon. They will satisfy the relation $\sum_{k=1}^{n}\alpha_k=360^\circ$. The area is clearly not maximal if some $\alpha_k>180^\circ$, so we assume all $\alpha_k\leq 180^\circ$. The sine function is concave on the interval $[0^\circ,180^\circ]$, and Jensen’s Inequality yields

$$A=\frac{1}{2}ns^2\sum_{k=1}^{n}\frac{1}{n}\sin\alpha_k\leq\frac{1}{2}ns^2\sin\left(\frac{1}{n}\sum_{k=1}^{n}\alpha_k\right)=\frac{1}{2}ns^2\sin\frac{360^\circ}{n},$$

with equality iff all $\alpha_k$ are equal.

We now seek to minimise the area of a convex $n$-gon enclosing the circle. Again, it may be assumed that the $n$-gon is actually circumscribed the circle. Its area is

$$B=\sum_{k=1}^{n}s^2\tan\frac{\beta_k}{2},$$

where the $\beta_k$ are the central angles the circle is divided into by the points of tangency. They satisfy $\sum_{k=1}^{n}\beta_k=360^\circ$. Evidently all $\frac{\beta_k}{2}$ belong to the interval $[0^\circ,90^\circ]$, on which the tangent function is convex. Jensen’s Inequality gives

$$B=ns^2\sum_{k=1}^{n}\frac{1}{n}\tan\frac{\beta_k}{2}\geq ns^2\tan\left(\sum_{k=1}^{n}\frac{\beta_k}{2n}\right)=ns^2\tan\frac{180^\circ}{n}.$$

Let us now return to the original problem. Denoting the area of the polygon by $C$, we have

$$nr^2\tan\frac{180^\circ}{n}\leq C\leq \frac{1}{2}nR^2\sin\frac{360^\circ}{n}.$$

Together these inequalities yield

$$\begin{aligned}
1&\leq \frac{\frac{1}{2}nR^2\sin\frac{360^\circ}{n}}{nr^2\tan\frac{180^\circ}{n}}\\
&=\frac{R^2\sin\frac{180^\circ}{n}\cos\frac{180^\circ}{n}}{r^2\frac{\sin\frac{180^\circ}{n}}{\cos\frac{180^\circ}{n}}}
=\frac{R^2}{r^2}\cos^2\frac{180^\circ}{n},
\end{aligned}$$

from which the claim follows.



# <lo-sample/> WW.BW.2010.G11

In an acute triangle $ABC$, the segment $CD$ is an altitude and $H$ is the orthocenter. Given that the circumcenter of the triangle lies on the line containing the bisector of the angle $DHB$, determine all possible values of $\angle CAB$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$\angle CAB=60^\circ$

</small>

## Solution-1

The value is $\angle CAB=60^\circ$.

Denote by $\ell$ the line containing the angle bisector of $DHB$, and let $E$ be the point where the ray $\overrightarrow{CD}$ intersects the circumcircle of the triangle $ABC$ again. The rays $\overrightarrow{HD}$ and $\overrightarrow{HB}$ are symmetric with respect to $\ell$ by the definition of $\ell$. On the other hand, if the circumcenter of $ABC$ lies on $\ell$, then the circumcircle is symmetric with respect to $\ell$. It follows that the intersections of the rays $\overrightarrow{HD}$ and $\overrightarrow{HB}$ with the circle, which are $E$ and $B$, are symmetric with respect to $\ell$. Moreover, since $H\in\ell$, we conclude that $HE=HB$.

However, as $E$ lies on the circumcircle of $ABC$, we have

$$\angle ABE=\angle ACE=90^\circ-\angle CAB=\angle HBA.$$

This proves that the points $H$ and $E$ are symmetric with respect to the line $AB$. Thus $HB=EB$ and the triangle $BHE$ is equilateral. Finally, $\angle CAB=\angle CEB=60^\circ$.

Obviously the value $\angle CAB=60^\circ$ is attained for an equilateral triangle $ABC$.



# <lo-sample/> WW.BW.2010.G12

Given an acute-angled triangle, describe all interior points whose orthogonal projections on the sides form a triangle similar to the original one.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:Six points (not necessarily distinct), one for each permutation of the vertices; one of them is the circumcentre

</small>

## Solution-1

Let the triangle be $ABC$. Pick an interior point $P$, and call its orthogonal projections on the sides $A'$, $B'$, $C'$, respectively. Denote $A_1=\angle CAP$, $A_2=\angle PAB$, $B_1=\angle ABP$, etc. The quadrilateral $AC'PB'$ is cyclic, whence $\angle PC'B'=A_1$ and $\angle PB'C'=A_2$. Applying the same argument on the quadrilaterals $BA'PC'$ and $CB'PA'$ yields the following angles of $A'B'C'$:

$$\begin{aligned}
\angle A'&=B_1+C_2\\
\angle B'&=C_1+A_2\\
\angle C'&=A_1+B_2.
\end{aligned}$$

Three essentially distinct cases present themselves.

*Case 1:* $ABC \sim B'C'A'$. We get the following system of equations:

$$\begin{aligned}
C_1+C_2&=B_1+C_2\\
A_1+A_2&=C_1+A_2\\
B_1+B_2&=A_1+B_2,
\end{aligned}$$

with the solution $A_1=B_1=C_1$.

There is a unique point $P$ fulfilling this, which may be seen as follows. Cevians $AX$, $BY$, $CZ$ subtending equal angles $\delta=\angle CAX=\angle ABY=\angle BCZ$ will cut out a triangle in the middle of $ABC$. As $\delta$ increases, the triangle will shrink, and by continuity, it will at some instant be degenerate. Since the three intersection points cannot be simply collinear, they must in fact coincide in the sought point $P$.

Another way to establish the existence and uniqueness of $P$ is to calculate

$$\begin{aligned}
\angle BPC&=180^\circ-B_2-C_1=180^\circ-B\\
\angle CPA&=180^\circ-C_2-A_1=180^\circ-C\\
\angle APB&=180^\circ-A_2-B_1=180^\circ-A,
\end{aligned}$$

and observe that the locus of points $X$ such that $\angle BXC$ has a fixed value is the arc of a circle. The three equations above give three arcs, and the unique intersection point of any two of them must also lie on the third one.

*Case 2:* $ABC \sim A'C'B'$. We get the following system of equations:

$$\begin{aligned}
A_1+A_2&=B_1+C_2\\
C_1+C_2&=C_1+A_2\\
B_1+B_2&=A_1+B_2,
\end{aligned}$$

with the solution $A_2=C_2$ and $A_1=B_1$. As above, this criterion specifies a unique point $P$.

*Case 3:* $ABC \sim A'B'C'$. We get the following system of equations:

$$\begin{aligned}
A_1+A_2&=B_1+C_2\\
B_1+B_2&=C_1+A_2\\
C_1+C_2&=A_1+B_2,
\end{aligned}$$

which leads to

$$\begin{aligned}
\angle BPC&=180^\circ-B_2-C_1=2A\\
\angle CPA&=180^\circ-C_2-A_1=2B\\
\angle APB&=180^\circ-A_2-B_1=2C.
\end{aligned}$$

This shows that the point $P$ in this case is the circumcentre.

Consequently, each permutation of the three vertices produces similarity for a unique point $P$, leading to a total of six points (which may not always be distinct).



# <lo-sample/> WW.BW.2010.G13

The points $M$ and $N$ are chosen on the bisector $AL$ of a triangle $ABC$ such that $\angle ABM = \angle ACN = 23^\circ$. $X$ is a point inside the triangle such that $BX = CX$ and $\angle BXC = 2\angle BML$. Find $\angle MXN$.

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$46^\circ$

</small>

## Solution-1

**Answer:** $\angle MXN=2\angle ABM=46^\circ$.

Let $\angle BAC=2\alpha$. The triangles $ABM$ and $ACN$ are similar, therefore $\angle CNL=\angle BML=\alpha+23^\circ$. Let $K$ be the midpoint of the arc $BC$ of the circumcircle of the triangle $ABC$. Then $K$ belongs to the the line $AL$ and $\angle KBC=\alpha$. Both $X$ and $K$ belong to the perpendicular bisector of the segment $BC$, hence $\angle BXK=\frac12\angle BXC=\angle BML$, so the quadrilateral $BMXK$ is inscribed. Then

$$\angle XMN=\angle XBK=\angle XBC+\angle KBC=(90^\circ-\angle BML)+\alpha=90^\circ-(\angle BML-\alpha)=67^\circ.$$

Analogously we have $\angle CXK=\frac12\angle BXC=\angle CNL$, therefore the quadrilateral $CXNK$ is inscribed also and $\angle XNM=\angle XCK=67^\circ$. Thus, the triangle $MXN$ is equilateral and $\angle MXN = 180^\circ - 2\cdot 67^\circ = 46^\circ$.

![](WW.BW.2010.G13A.png)



# <lo-sample/> WW.BW.2010.G14

Let $ABC$ be a scalene and non-right triangle. Let $A'$ be the second intersection point of the median drawn from $A$ with the circumcircle of the triangle. Let the tangents to the circumcircle of $ABC$ at points $A$ and $A'$ intersect at $A''$. Similarly define points $B''$ and $C''$. Prove that $A''$, $B''$, $C''$ are collinear.

<small>

* domain:Geom
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $M$ be the centroid and $O$ the circumcentre of the triangle $ABC$. As $ABC$ is scalene, $M \neq O$. We will show that the points $A''$, $B''$ and $C''$ lie on the radical axis of the circumcircle of $ABC$ and the circle with diameter $MO$.

Let $N$ be the intersection of the line $A''O$ and line $AA'$. Now $A''O$ is perpendicular to $AA'$ as $A''O$ is the line of symmetry for tangents $A''A$, $A''A'$. Hence $N$ lies on the circle with diameter $MO$. As the radius drawn to the point of tangency is perpendicular to the tangent, we have that $A''AO$ is a right triangle and $AN$ is an altitude for this triangle. Hence, by Euclid’s theorem, $|A''A|^2 = |A''N|\cdot |A''O|$. Here, the l.h.s. and r.h.s. are the powers of $A''$ w.r.t. the circumcircle of $ABC$ and w.r.t. the circle with diameter $MO$, respectively. Hence $A''$ indeed lies on the radical axis of these two circles. Similarly $B''$, $C''$ lie on the same radical axis and thus they are collinear.


## Solution-2

Let $M$ denote the centroid of the triangle and $O$ its circumcenter. Let $r$ be the radius of the circumcircle. Consider the line through $M$ orthogonal to $OM$ and let $E$ and $E'$ be its intersections with the circumcircle. Let $E''$ be the intersection of the tangents to the circumcircle at $E$ and $E'$. Then symmetry shows that $OM$ goes through $E''$. The triangles $OME'$ and $OE'E''$ are right angled and share another angle and are thus similar so $OE''/OE' = OE'/OM$ so $OE''\cdot OM = r^2$.

Now take another line through $M$ (other than $OM$). Let $F$ and $F'$ be its intersections with the circumcircle. Let $F''$ be the intersection of the tangents to the circumcircle at $F$ and $F'$. Let $G$ be the midpoint of $FF'$. Then $OG$ is orthogonal to $FF'$. Then symmetry shows that $OG$ goes through $F''$. The triangles $OGF'$ and $OF'F''$ are right angled and share another angle and are thus similar so $OF''/OF' = OF'/OG$ so $OF''\cdot OG = r^2$.

Let $\theta = \angle GOM$. Then $\cos\theta = OG/OM$ so we see that $\cos\theta = OE''/OF''$. Thus $\angle OE''F''$ is right. We thus see that for any choice of $F$ then the point $F''$ lies on the line through $E''$ which is orthogonal to $OM$. This establishes that $A''$, $B''$ and $C''$ are collinear.



# <lo-sample/> WW.BW.2010.G15

Let $ABC$ be a given triangle. Let $\Gamma_A$, $\Gamma_B$ and $\Gamma_C$ be circles with radius $\rho$, centers $A'$, $B'$ $C'$ respectively, and both the legs of angle $\angle BAC$ are tangents to $\Gamma_A$, both legs af $\angle ABC$ are tangents to $\Gamma_B$, both legs of angle $\angle BCA$ are tangents to $\Gamma_C$. The circle $\Gamma$ touches each af the circles $\Gamma_A$, $\Gamma_B$ and $\Gamma_C$ in exactly one point such that all three circles are inside of $\Gamma$, or they are all outside of $\Gamma$. Let $O'$, $I$ and $O$ be the center of $\Gamma$, the incenter of triangle $ABC$ and the circumcenter of triangle $ABC$, respectively.

Show that $O'$ lies on the line $\mathrm{IO}$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

A multiplication with $\frac{r}{\rho}(=k)$ from $A$ moves $A'$ to $I$ ($r$ is the radius i the incircle of triangle $ABC$). Multiplications with the same factor from $B$ and $C$ moves $B'$ and $C'$, respectively, to $I$ (then $\overrightarrow{AI}=k\overrightarrow{AA'}$, $\overrightarrow{BI}=k\overrightarrow{BB'}$ og $\overrightarrow{CI}=k\overrightarrow{CC'}$). Hence a multiplication from $I$ exists, such that $A'$, $B'$ og $C'$ moves to $A$, $B$ og $C$, respectively. The circle with center $O'$ and radius either $R-\rho$ or $R+\rho$ is the circumcircle of triangle $A'B'C'$ ($R$ is the radius of $\Gamma$). This circle moves to the circumcircle of triangle $ABC$ by the multiplicationen from $I$, which moves the triangle $A'B'C'$ to $ABC$. Hence a multiplication from I moves $O'$ to $O$ and the desired result has been shown.



# <lo-sample/> WW.BW.2010.G16

Let $M$ be the centroid of a non-equilateral triangle $ABC$. Let $A$ and $A'$ lie on opposite sides of the line $BC$ such that the triangle $BCA'$ is equilateral, and let $A''$ be such an internal point of the segment $AA'$ that $A''A' = 2AA''$. Let the points $B', B'', C', C''$ be defined analogously. Prove that the triangle $A''B''C''$ is equilateral centred at $M$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $A'''$ be the point such that $CABA'''$ is a parallelogram, and let the points $B'''$ and $C'''$ be defined analogously. Because $ABC$ is not equilateral, we have $A''' \neq A'$.

From $\overrightarrow{AM}=\frac13\overrightarrow{AA'''}$ and $\overrightarrow{AA''}=\frac13\overrightarrow{AA'}$ we get $\overrightarrow{MA''}=\frac13\overrightarrow{A'''A'}$. Similarly $\overrightarrow{MB''}=\frac13\overrightarrow{B'''B'}$ and $\overrightarrow{MC''}=\frac13\overrightarrow{C'''C'}$. A parallel displacement by the vector $\overrightarrow{BA}$ followed by a $60^\circ$ rotation about $A$ in the direction $ABC$ maps $BA'A'''$ to $AB'''B'$. Therefore a $120^\circ$ rotation in the opposite direction $ACB$ maps $\overrightarrow{A'''A'}$ to $\overrightarrow{B'''B'}$. This rotation then also maps $\overrightarrow{MA''}$ to $\overrightarrow{MB''}$. By the same reasoning it maps $\overrightarrow{MB''}$ to $\overrightarrow{MC''}$. Hence $A''B''C''$ is equilateral centred at $M$.


## Solution-2

Let $\rho$ be rotation by $60^\circ$ in the direction of $ACB$. Calculating, we have

$$\begin{aligned}
\overrightarrow{MA''}&=\overrightarrow{MA}+\frac13\overrightarrow{AA'}\\
&=-\frac13(\overrightarrow{AB}+\overrightarrow{AC})+\frac13(\overrightarrow{AB}+\rho\overrightarrow{BC})\\
&=\frac13\rho\overrightarrow{BC}-\frac13\overrightarrow{AC}
\end{aligned}$$

and

$$\begin{aligned}
\overrightarrow{MB''}&=\overrightarrow{MB}+\frac13\overrightarrow{BB'}\\
&=-\frac13(\overrightarrow{BA}+\overrightarrow{BC})+\frac13(\overrightarrow{BA}+\rho^{-1}\overrightarrow{AC})\\
&=\frac13\rho^{-1}\overrightarrow{AC}-\frac13\overrightarrow{BC}.
\end{aligned}$$

As $\rho^3=-\operatorname{Id}$ we see that $\rho^2\overrightarrow{MA''}=\overrightarrow{MB''}$ and $\rho^2$ is rotation by $120^\circ$. By symmetry we have $\rho^2\overrightarrow{MB''}=\overrightarrow{MC''}$. We conclude that $A''B''C''$ is equilateral centered at $M$.



# <lo-sample/> WW.BW.2010.G17

The point $L$ is the internal point of the side $AC$ of the isosceles triangle $ABC$ ($AB = BC$). The circle $\omega$ goes through $B$ and is tangent to $AC$ at $L$. It intersects the line $AB$ at points $B$ and $D$ and the line $BC$ at points $B$ and $E$. Let $M$ be the midpoint of the segment $DE$ and let $N \ne L$ be the intersection of the lines $BM$ and $AC$. Given that $\frac{AN}{CN} = \frac{AL}{CL} > 1$ prove that the angle $ALB$ equals $60^\circ$.

<small>

* domain:Geom
* source:Lithuania
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If both $D$ and $E$ lie on the sides of the triangle, or if both of them lie on the extensions of those sides, then the point $N$ lies on the segment $AC$. However, on the segment $AC$ there is only one point $N$ for which $\frac{AN}{CN}=\frac{AL}{CL}$. As $L$ is such a point we have a contradiction to $N\ne L$. So one of the points $D$ and $E$ lies on the lateral side of the triangle $ABC$ and the other one lies on the extension of another lateral side. The tangent-secant theorem implies that

$$AL^2=AB\cdot AD\quad\text{and}\quad CL^2=CB\cdot CE=AB\cdot CE. \tag{1}$$

Therefore $1<\frac{AL^2}{CL^2}=\frac{AB\cdot AD}{AB\cdot CE}=\frac{AD}{CE}$ so $AD>CE$. Thus, $D$ is the point that lies on the extension of the side so $AD=AB+BD$ and $CE=BC-BE=AB-BE$. From these equalities combined with $(1)$ we obtain $AL^2=AB(AB+BD)$ and $CL^2=AB(AB-BE)$ so

$$BD=(AL^2-AB^2)/AB\quad\text{and}\quad BE=(AB^2-CL^2)/AB. \tag{2}$$

![](WW.BW.2010.G17A.png)

The law of sines gives

$$\frac{\sin\angle CNB}{BC}=\frac{\sin\angle CBN}{CN}\quad\text{and}\quad\frac{\sin\angle ABN}{AN}=\frac{\sin\angle ANB}{AB}.$$

It also gives

$$\frac{\sin\angle DBM}{MD}=\frac{\sin\angle BMD}{BD}\quad\text{and}\quad\frac{\sin\angle BME}{BE}=\frac{\sin\angle EBM}{ME}.$$

From these four equations, using that $AB=BC$, $MD=ME$, $\angle CNB=\angle ANB$, $\angle CBN=\angle EBM$ and that $\sin$ agrees on the supplementary angles $\angle ABN$ and $\angle DBM$, and also on the supplementary angles $\angle BMD$ and $\angle BME$, we get

$$\frac{AN}{CN}=\frac{\sin\angle ABN}{\sin\angle CBN}=\frac{\sin\angle DBM}{\sin\angle EBM}=\frac{BE}{BD}.$$

Let $F$ be the midpoint of $AC$. Using the equality $\frac{AN}{CN}=\frac{BE}{BD}$ and $(2)$ we obtain

$$\frac{AL}{CL}=\frac{AN}{CN}=\frac{BE}{BD}=\frac{(AB^2-CL^2)/AB}{(AL^2-AB^2)/AB}.$$

Simplifying this gives us

$$AB^2=AL^2-AL\cdot CL+CL^2.$$

Now $AL>CL$, so $AL=AF+FL$ and $CL=AF-FL$ give

$$AB^2=(AF+FL)^2-(AF+FL)(AF-FL)+(AF-FL)^2=AF^2+3FL^2.$$

In the right triangle $ABF$ we have $AB^2=AF^2+BF^2$ so $BF^2=3FL^2$. In the right triangle $BFL$ we have $\tan\angle BLF=\frac{BF}{FL}=\sqrt{3}$ so $\angle ALB=\angle BLF=60^\circ$.



# <lo-sample/> WW.BW.2010.N1

Find all positive integers $n$ such that the decimal representation of $n^2$ consists of odd digits only.

<small>

* domain:NT
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1$ and $n=3$

</small>

## Solution-1

The only such numbers are $n=1$ and $n=3$.

If $n$ is even, then so is the last digit of $n^2$. If $n$ is odd and divisible by $5$, then $n=10k+5$ for some integer $k\geq 0$ and the second-to-last digit of $n^2=(10k+5)^2=100k^2+100k+25$ equals $2$.

Thus we may restrict ourselves to numbers of the form $n=10k\pm m$, where $m\in\{1,3\}$. Then

$$n^2=(10k\pm m)^2=100k^2\pm 20km+m^2=20k(5k\pm m)+m^2$$

and since $m^2\in\{1,9\}$, the second-to-last digit of $n^2$ is even unless the number $20k(5k-m)$ is equal to zero. We therefore have $n^2=m^2$ so $n=1$ or $n=3$. These numbers indeed satisfy the required condition.



# <lo-sample/> WW.BW.2010.N2

Let $p$ be a prime number. For each $k$, $1\leq k\leq p-1$, there exists an integer $m$, $1\leq m\leq p-1$, such that $mk\equiv 1\pmod p$. We will denote this integer by $\frac{1}{k}$. Prove that the sequence

$$1,\quad 1+\frac{1}{2},\quad 1+\frac{1}{2}+\frac{1}{3},\quad \ldots,\quad 1+\frac{1}{2}+\cdots+\frac{1}{p-1}$$

(addition modulo $p$) contains at most $(p+1)/2$ distinct elements.

<small>

* domain:NT
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Calculating modulo $p$ we have that $(p-k)\frac1k=-1$ so $\frac1{p-k}=-\frac1k$. If $p$ is odd, we set $m=\frac{p-1}{2}$ and it follows that

$$\sum_{k=1}^{p-1}\frac1k=\sum_{k=1}^{m}\left(\frac1k+\frac1{p-k}\right)=0.$$

For $\ell$ such that $m<\ell<p-1$ we calculate the $\ell$-th term in the sequence

$$\sum_{k=1}^{\ell}\frac1k=\sum_{k=1}^{\ell}\frac1k-\sum_{k=1}^{p-1}\frac1k=-\sum_{k=\ell+1}^{p-1}\frac1k=-\sum_{k=1}^{p-\ell-1}\frac1{p-k}=\sum_{k=1}^{p-\ell-1}\frac1k$$

and see that it is equal to one of the first $m-1$ terms in the sequence. We conclude that there are at most $m+1=\frac{p+1}{2}$ distinct terms in the sequence (the first $m$ and the last one).

If $p$ is the even prime $2$, then the sequence contains only one term $1$, and $1<(2+1)/2$.



# <lo-sample/> WW.BW.2010.N3

Consider positive integers that can be expressed in the form $\binom{n}{k}$ where $n\geq 4$ and $2\leq k\leq n-2$. Prove that every such integer has at least two distinct prime divisors.

<small>

* domain:NT
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume that there exists a prime $p$ and positive integers $n$, $k$, $t$ such that

$$p^t=\binom nk=\frac nk\cdot\frac{n-1}{k-1}\cdot\ldots\cdot\frac{n-k+1}{1}$$

Denote by $\operatorname{ord}(x)$ the exponent of $p$ in the prime decomposition of $x$. Let $m$ be the number from the set $\{n-k+1,\ldots,n\}$ having the greatest value of $\operatorname{ord}(x)$. Since $\operatorname{ord}(a+b)=\min\{\operatorname{ord}(a),\operatorname{ord}(b)\}$ for integers $a,b$, we have

$$\operatorname{ord}(m+j)=\operatorname{ord}(j)\qquad\text{for }j\in\{1,\ldots,n-m\}$$

and

$$\operatorname{ord}(m-j)=\operatorname{ord}(j)\qquad\text{for }j\in\{1,\ldots,m-n+k-1\}.$$

It follows that

$$\begin{aligned}
\operatorname{ord}(n\cdot\ldots\cdot(m+1)\cdot m\cdot(m-1)\cdot\ldots\cdot(n-k+1))&=\\
&=\operatorname{ord}((n-m)\cdot\ldots\cdot1\cdot m\cdot1\cdot\ldots\cdot(m-n+k-1)).
\end{aligned}$$

But

$$\binom{k-1}{n-m}=\frac{(k-1)!}{(m-n+k-1)!(n-m)!}$$

so

$$t=\operatorname{ord}\left(\binom nk\right)=\operatorname{ord}\left(\frac{m}{k\binom{k-1}{n-m}}\right)\leq\operatorname{ord}m.$$

That however contradicts that $p^t=\binom nk>n\geq m$ when $2\leq k\leq n-2$.



# <lo-sample/> WW.BW.2010.N4

Determine if there exists a set of $8$ consecutive positive integers that can be partitioned into two subsets with equal products of elements.

<small>

* domain:NT
* source:Poland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

We shall prove that no such set exists.

Suppose that such a set exists and let $n$ be its smallest element. Consider any prime divisor $p$ of any of the numbers $n+i$, where $1\leqslant i\leqslant 6$. If our set can be partitioned into two subsets with equal products of elements, then in each of these subsets there exists a number divisible by $p$. It follows that there exists an index $j\ne i$, $0\leqslant j\leqslant 7$, such that the number $n+j$ is divisible by $p$. Consequently, the difference $(n+i)-(n+j)=i-j$ is divisible by $p$ as well. Note however that $|i-j|\leqslant 6$, thus $p\leqslant 5$.

There are exactly three odd numbers in the set $\{n+1,n+2,\ldots,n+6\}$. In fact, they are three consecutive odd numbers greater than $1$, thus exactly one of them is divisible by $3$ and at most one is divisible by $5$. Therefore at least one of these odd numbers has another prime divisor. On the other hand, we have seen above that the only possible prime divisors of these numbers are $3$ and $5$. We have arrived at a contradiction.



# <lo-sample/> WW.BW.2010.N5

Prove that there exists an integer which is divisible by $2010$ and whose decimal notation contains exactly two different digits.

<small>

* domain:NT
* source:Latvia
* questionType:QTY_ProveExistence
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $\varphi$ be Euler’s totient function. The Fermat-Euler theorem states that if $a$ and $n$ are relatively prime, then

$$a^{\varphi(n)}\equiv 1\pmod n.$$

Now $201=3\times 67$ is relatively prime to $10=2\times 5$ and we therefore have that $201$ divides $10^{\varphi(201)}-1$. It follows that $2010$ divides the number

$$10(10^{\varphi(201)}-1).$$

All the digits of this number in decimal notation, except the last one, are $9$.


## Solution-2

We will be looking for an integer of the form “one or several ones followed by one or several zeroes”: $1....10...0$. To find such a number, let’s investigate remainders of numbers consisting of $1,2,\ldots,2010$ ones: $1,11,111,1111,\ldots$ when divided by $2010$. There are two possibilities:

a) One of these numbers is divisible by $2010$ (remainder is $0$). Assume that this is a number with $n$ ones. Then by simple adding $0$ at the end of decimal notation we get the necessary number: $11..110$ ($n$ ones and one zero);

b) There are two equivalent remainders. Assume that these are numbers with $n$ and $m$ ones ($n>m$). Then by subtracting these numbers we got the necessary number: $11..10..0$ ($n-m$ ones and $m$ zeroes).

### Remark

Actual number value is $1111111111111111111111111111111110$ ($33$ ones followed by zero), but of course, students are not asked to find this exact value.



# <lo-sample/> WW.BW.2010.N6

Let $r$ be a positive integer. The following game is being played on a rectangular board divided into $20\times 12$ unit squares. One is allowed to move a piece from a square to another, if the distance between (the centres of) these squares is $\sqrt r$. The goal is to find a sequence of moves leading from the bottom left corner to the bottom right corner.

**(A)** Show that the goal is impossible to fulfill if $r$ is divisible by $2$ or $3$.

**(B)** Prove that the task is possible when $r=73$.

**(C)** Is there any solution when $r=97$?

<small>

* domain:NT
* source:Finland
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_ProveExistence
* questionType:C:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:**(C)** No

</small>

## Solution-1

We use coordinates $(x,y)$, $0\leqslant x\leqslant 19$, $0\leqslant y\leqslant 11$, for the squares of the rectangle, so that the task it to reach $(19,0)$ from $(0,0)$.

**(A)** If $r$ is even, then $a+b$ is even for any solution of the Diophantine equation $a^2+b^2=r$, so that the parity of the sum of the coordinates is preserved under the moves. If $3$ divides $r$, then $a\equiv b\equiv 0\pmod 3$ for all the solutions of this equation, as $c^2\equiv 0\pmod 3$ or $c^2\equiv 1\pmod 3$, for any integer $c$. Hence, the residue class modulo $3$ of the $x$-coordinate is invariant under the moves. However, $19(=19+0)$ is neither even nor divisible by $3$.

**(B)** Consider now the case $r=73=8^2+3^2$. Set $(x,y)\to(x',y')$, if one can move the piece from $(x,y)$ to $(x',y')$. Suppose for the moment that we know a path from $(0,0)$ to $(19,0)$. Let $a$ be the number of the moves on the path increasing the $x$-coordinate by $8$ subtracted by the number of the moves decreasing $x$ by $8$. Define $b$ similarly for $3$. Let $\alpha$ be the number of moves on the path which increase $y$ by $8$, and define $\beta$ similarly for $3$. Then we must have

$$
\begin{aligned}
&\begin{cases}
8a+3b=19\\
3(\alpha-(a-\alpha)+8(\beta-(b-\beta)))=0
\end{cases}\\
\Longleftrightarrow\quad
&\begin{cases}
8a+3b=19\\
6\alpha+16\beta=3a+8b.
\end{cases}
\end{aligned}
$$

Trying the solution $a=2$, $b=1$ of the first equation, the second one reduces to $6\alpha+16\beta=16\equiv 3\alpha+8\beta=7$, which has a solution $\alpha=-3$, $\beta=2$. In conclusion, $3\cdot(-8,-3)+5\cdot(8,-3)+2\cdot(3,8)+1\cdot(-3,8)=(19,0)$. All we have to do is to make these moves in the right order, so that we keep within the boundaries. This way one can find the path

$$
\begin{aligned}
(0,0)&\to(3,8)\to(11,5)\to(19,2)\to(16,10)\to(8,7)\\
&\to(0,4)\to(8,1)\to(11,9)\to(3,6)\to(11,3)\to(19,0).
\end{aligned}
$$

**(C)** Suppose $r=97$. Note that $97=9^2+4^2$, but apart from the changes of the signs and the order of the variables there are no other solutions to the corresponding Diophantine equation. Divide the board into two areas $A$ and $B$, $B$ being the set of all squares $(x,y)$ such that $4\leq y\leq 7$, and $A$ being the rest. An immediate observation is that moves into direction $(\pm9,\pm4)$ are only possible from a square of $A$ to a square of $A$. On the other hand, the moves $(\pm4,\pm9)$ always switch between areas $A$ and $B$. Consequently, assuming that we start moving the piece from the origin $(0,0)$, the $x$-coordinate remains even when the piece is in $A$, and odd when it is in $B$. On the other hand, $(19,0)\in A$ and $19$ is odd, so that $(19,0)$ is not within the reach of the piece.



# <lo-sample/> WW.BW.2010.N7

For which $k$ do there exist $k$ distinct primes $p_1,p_2,\ldots,p_k$ such that

$$p_1^2+p_2^2+\cdots+p_k^2=2010?$$

<small>

* domain:NT
* source:Latvia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:Only for $k=7$

</small>

## Solution-1

We show that it is possible only if $k=7$.

The $15$ smallest prime squares are:

$$4,9,25,49,121,169,289,361,529,841,961,1369,1681,1849,2209.$$

Since $2209>2010$ we see that $k\leq 14$.

Now we note that $p^2\equiv 1\mod 8$ if $p$ is an odd prime. We also have that $2010\equiv 2\pmod 8$. If all the primes are odd, then writing the original equation modulo $8$ we get

$$k\cdot 1\equiv 2\pmod 8$$

so either $k=2$ or $k=10$.

$k=2$: As $2010\equiv 0\pmod 3$ and $x^2\equiv 0$ or $x^2\equiv 1\pmod 3$ we conclude that $p_1\equiv p_2\equiv 0\pmod 3$. But that is impossible.

$k=10$: The sum of first $10$ odd prime squares is already greater than $2010$ ($961+841+529+\cdots>2010$) so this is impossible.

Now we consider the case when one of the primes is $2$. Then the original equation modulo $8$ takes the form

$$4+(k-1)\cdot 1\equiv 2\pmod 8$$

so $k\equiv 7\pmod 8$ and therefore $k=7$.

For $k=7$ there are $4$ possible solutions:

$$
\begin{aligned}
4+9+49+169+289+529+961&=2010,\\
4+9+25+121+361+529+961&=2010,\\
4+9+25+49+121+841+961&=2010,\\
4+9+49+121+169+289+1369&=2010.
\end{aligned}
$$

Finding them should not be too hard. We are already assuming that $4$ is included. Considerations modulo $3$ show that $9$ must also be included. The square $1681$ together with the $6$ smallest prime squares gives a sum already greater than $2010$, so only prime squares up to $37^2=1369$ can be considered. If $25$ is included, then for the remaining $4$ prime squares considerations modulo $10$ one can see that $3$ out of $4$ prime squares from $\{121,361,841,961\}$ have to be used and two of four cases are successful. If $25$ is not included, then for the remaining $5$ places again from considerations modulo $10$ one can see, that $4$ of them will be from the set $\{49,169,289,529,1369\}$ and two out of five cases are successful.



# <lo-sample/> WW.BW.2010.N8

Evaluate the sum $\displaystyle\sum_{k=1}^{2010}\gcd(k,2010)\cos\left(\frac{2\pi k}{2010}\right)$.

<small>

* domain:NT
* source:Saint Petersburg
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$528$

</small>

## Solution-1

**Answer:** $\varphi(2010)=528$ (where $\varphi(n)$ denotes Euler’s totient function).

It is well known that

$$\sum_{k=1}^{n}\cos\left(\frac{2\pi k}{n}\right)=0\qquad\text{if }n\geq 2. \tag{6}$$

We need to calculate the sum

$$S=\cos\left(\frac{2\pi}{2010}\right)+2\cos\left(\frac{2\pi\cdot 2}{2010}\right)+3\cos\left(\frac{2\pi\cdot 3}{2010}\right)+2\cos\left(\frac{2\pi\cdot 4}{2010}\right)+5\cos\left(\frac{2\pi\cdot 5}{2010}\right)+\ldots$$

We can try to write it as linear combination of sums like $(6)$:

$$S=\sum_{\ell=1}^{2010}\cos\left(\frac{2\pi\ell}{2010}\right)+\sum_{\ell=1}^{1005}\cos\left(\frac{2\pi\cdot 2\ell}{2010}\right)+2\sum_{\ell=1}^{670}\cos\left(\frac{2\pi\cdot 3\ell}{2010}\right)+4\sum_{\ell=1}^{402}\cos\left(\frac{2\pi\cdot 5\ell}{2010}\right)+\ldots$$

We claim that

$$S=\sum_{d\mid 2010}\varphi(d)\sum_{\ell=1}^{2010/d}\cos\left(\frac{2\pi\cdot d\ell}{2010}\right). \tag{7}$$

Indeed, each expression $\frac{k}{2010}$ can be written in the form $\frac{d\ell}{2010}$ where $d$ is a common divisor of $k$ and $2010$ and therefore $d$ is divisor of $\gcd(k,2010)$. Now if we collect together in the sum $(7)$ all the expressions that are equal to $\cos\left(\frac{2\pi k}{2010}\right)$ we can rewrite the sum $(7)$ in the form

$$S=\sum_{k=1}^{2010}\left(\sum_{d\mid\gcd(k,2010)}\varphi(d)\right)\cos\left(\frac{2\pi\cdot k}{2010}\right).$$

The expression in the parenthesis equals $\gcd(k,2010)$ by the famous Gauss equality $\sum_{d\mid n}\varphi(d)=n$. (This equality is almost evident: write down $n$ fractions $\frac1n,\frac2n,\ldots,\frac nn$ and cancel each fraction. You will obtain fractions with denominators that are divisors of $n$. The number of fractions with denominator $k$ equals $\varphi(k)$.) It remains to observe that all the summands in the (outer) sum $(7)$ are equal to $0$ by the formula $(6)$ except the summand corresponding to $d=2010$ that is equal to $\varphi(2010)$.



# <lo-sample/> WW.BW.2010.N9

For any positive integer $n$, define

$$X_n=\frac{n!}{2010n^2+2010n+1}.$$

Show that $X_n$ is an integer for infinitly many $n$.

<small>

* domain:NT
* source:Norway
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The idea is to find infinitely many $n$ such that $2010n^2+2010n+1$ has a factor that is close to, but not greater than $n$, and then close the deal by finding some additional finite factors, resulting in a factorization of $2010n^2+2010n+1$.

If $n$ is big, we can, for any (small) $k$ reduce the number $2010n^2+2010n+1$ modulo $n-k$:

$$2010n^2+2010n+1\equiv 2010k^2+2010k+1\pmod{n-k}$$

Now, if $n-k=2010k^2+2010k+1$, then it follows that $n-k$ divides $2010n^2+2010n+1$. Thus we define, for any positive integer $k$,

$$n_k=2010k^2+2010k+1+k=2010k^2+2011k+1$$

For convenience we define the known factor $a_k=2010k^2+2010k+1$, so that $n_k=a_k+k$. This gives us the first factorization of $2010n_k^2+2010n_k+1$,

$$\begin{aligned}
2010n_k^2+2010n_k+1&=2010(a_k+k)^2+2010(a_k+k)+1\\
&=2010(a_k^2+2a_kk+k^2)+2010a_k+2010k+1\\
&=2010a_k^2+4020a_kk+2010a_k+2010k^2+2010k+1\\
&=a_k(2010a_k+4020k+2010+1)\\
&=a_k(2010a_k+4020k+2011)
\end{aligned}$$

Now we only need to show that for infinitely many $k$ we can write $2010a_k+4020k+2011$ as a product of factors less than $n_k$ and different from $a_k$. We expand,

$$\begin{aligned}
2010a_k+4020k+2011&=2010(2010k^2+2010k+1)+4020k+2011\\
&=2010^2k^2+(2010^2+4020)k+4021
\end{aligned}$$

Finally, if $k$ is divisible by $4021$, then so is the last expression, giving a nice factorization of $2010n_k^2+2010n_k+1$:

$$2010n_k^2+2010n_k+1=4021a_k\left(\frac{2010^2}{4021}k^2+\frac{2010^2+4020}{4021}k+1\right)$$

Recall that $a_k=2010k^2+2010k+1$.

Since $\frac{2010^2}{4021}<2010$ we have that $2010<\left(\frac{2010^2}{4021}k^2+\frac{2010^2+4020}{4021}k+1\right)<a_k<n_k$ when $k$ is sufficiently large.

Thus, for any sufficiently large $k$ divisible by $4021$ we know that $n_k$ is such that $2010n_k^2+2010n_k+1$ can be written as a product of three different factors all less than $n_k$, proving that there are infinitely many $n$ such $X_n$ is an integer.

### Note

Since both $a_k$ and $\frac{2010^2}{4021}k^2+\frac{2010^2+4020}{4021}k+1$ are expressed as polynomials of degree two in $k$, the two polynomials are either identical or share the same value for at most two $k$. However, since we need that the latter must be less than $n_k$ we keep the argument above.



# <lo-sample/> WW.BW.2010.N10

Let $n$ be a fixed positive integer. Does there exist an infinite subset $A$ of the set $\mathbb N$ of positive integers such that for every pairwise distinct $a_1,\ldots,a_n\in A$ the numbers $a_1+\cdots+a_n$ and $a_1\cdots a_n$ are coprime?

<small>

* domain:NT
* source:Germany
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes for all $n\geq 2$; no for $n=1$

</small>

## Solution-1

For $n=1$ the statement is obviously false. We assert that it is true for all $n>1$.

We first consider the sequence $x_0,x_1,\ldots$ of positive integers which is recursively defined by $x_0=n$ and $x_{k+1}=(x_0+\cdots+x_k)!+1$ for $k\geq 0$. We claim that the set $A:=\{x_k\mid k\geq 1\}$ satisfies the condition.

Suppose the contrary that there exist $1\leq i_1<\cdots<i_n$ such that $x_{i_1}+\cdots+x_{i_n}$ and $x_{i_1}\cdots x_{i_n}$ have a common prime factor $p$. Then there exist a $j\in\{1,\ldots,n\}$ such that $p\mid x_{i_j}$. From the definition of the sequence $(x_1,x_2,\ldots)$ we get $x_k\equiv 1\pmod p$ for every integer $k>i_j$. This implies $p\mid x_{i_1}+\ldots x_{i_{j-1}}+n-j=:S$. Because of $S>0$ and $S\leq x_0+\cdots+x_{i_j-1}$ we have $p\mid (x_0+\cdots+x_{i_j-1})!=x_{i_j}-1$ which contradicts $p\mid x_{i_j}$.

Thus, for every pairwise distinct $a_1,\ldots,a_n\in A$ the numbers $a_1+\cdots+a_n$ and $a_1\cdots a_n$ are indeed coprime.



# <lo-sample/> WW.BW.2010.N11

Let $n$ be Tracey’s favourite positive integer. Suppose that her opponent initially writes a certain positive integer $m$ on the blackboard and that whenever a positive integer $a$ is already written on the blackboard then Tracey is permitted to also write the numbers $17\cdot a$ and $[\sqrt a]$ on it. Prove that whichever number her opponent selects in the beginning, Tracey can always achieve that $n$ appears on the blackboard as well.

<small>

* domain:NT
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Fix $m$ and let $T$ refer to the set of all those positive integer whose presence on the blackboard Tracey can enforce. If $k$ denotes the least element of $T$, then clearly $k\leq [\sqrt{k}]\leq\sqrt{k}$, whence $k=1$. Therefore $1\in T$, from which it inductively follows that all powers of $17$ likewise belong to $T$. Now choose a positive integer $r$ so excessively large that $2^r>16\cdot n$. Then by Bernoulli’s inequality we obtain

$$\left(\frac{n+1}{n}\right)^{2^r}\geq 1+\frac{2^r}{n}>17$$

and hence

$$(n+1)^{2^r}>17\cdot n^{2^r}.$$

Thus if $17^{s-1}$ denotes the largest power of $17$ below $n^{2^r}$, then

$$n^{2^r}\leqslant 17^s<17n^{2^r}<(n+1)^{2^r}.$$

In particular, there exists an element of $T$ in the interval $[n^{2^r},(n+1)^{2^r})$, wherefore it is permissible to define $\rho$ to be the least non-negative integer for which there exists some

$$b\in[n^{2^\rho},(n+1)^{2^\rho})\cap T.$$

If we had $\rho>0$, then clearly

$$\lfloor\sqrt b\rfloor\in[n^{2^{\rho-1}},(n+1)^{2^{\rho-1}})\cap T,$$

which meant that $\rho-1$ contradicted the minimality of $\rho$. For this reason, we have $\rho=0$ and as there is only one possibility what an element from $[n,n+1)\cap T$ could be, we deduce $n\in T$. In English, this says that Tracey can manage to achieve her goal.



# <lo-sample/> WW.BW.2010.N12

For a positive integer $k$, let $d(k)$ denote the number divisors of $k$ (e.g. $d(12)=6$) and let $s(k)$ denote the digit sum of $k$ (e.g. $s(12)=3$). A positive integer $n$ is said to be *amusing* if there exists a positive integer $k$ such that $d(k)=s(k)=n$. What is the smallest amusing odd integer greater than $1$?

<small>

* domain:NT
* source:Iceland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$9$

</small>

## Solution-1

The answer is $9$. For every $k$ we have $s(k)\equiv k\pmod 9$. Calculating remainders modulo $9$ we have the following table

$$\begin{array}{c|ccccccccc}
m&0&1&2&3&4&5&6&7&8\\ \hline
m^2&0&1&4&0&7&7&0&4&1\\
m^6&0&1&1&0&1&1&0&1&1
\end{array}$$

If $d(k)=3$, then $k=p^2$ with $p$ a prime, but $p^2\equiv 3\pmod 9$ is impossible. This shows that $3$ is not an amusing number. If $d(k)=5$, then $k=p^4$ with $p$ a prime, but $p^4\equiv 5\pmod 9$ is impossible. This shows that $5$ is not an amusing number. If $d(k)=7$, then $k=p^6$ with $p$ a prime, but $p^6\equiv 7\pmod 9$ is impossible. This shows that $7$ is not an amusing number. To see that $9$ is amusing, note that $d(36)=s(36)=9$.
