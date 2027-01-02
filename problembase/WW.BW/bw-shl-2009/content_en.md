# <lo-sample/> WW.BW.2009.A1

About a monic polynomial $p(x)$ of degree $n \geq 2$ is known that all its complex roots $\alpha$ are real and satisfy $\alpha \leq 1$ and that $p(2) = 3^n$. Which values can $p(1)$ have?

(A *monic* polynomial $p(x)$ of degree $n$ is one whose coefficient of $x^n$ is equal to one.)

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All values in $[0,2^n]$

</small>

## Solution-1

Let $\prod_{i=1}^{n}(x-\alpha_i)$ be the factorisation of $p(x)$. Then, $\alpha_i\leq 1$, $i=1\ldots n$, whence $p(1)\geq 0$. By the $\mathcal{AG}$ theorem,

$$\begin{aligned}
3^n=p(2)&=\prod_{i=1}^{n}(2-\alpha_i)=\prod_{i=1}^{n}(1+(1-\alpha_i))=\sum_{k=0}^{n}\sum_{1\leq i_1<\cdots<i_k\leq n}\prod_{j=1}^{k}(1-\alpha_{i_j})\\
&\geq \sum_{k=0}^{n}\binom{n}{k}\left(\prod_{i=1}^{n}(1-\alpha_i)\right)^{\frac{k}{n}}=\sum_{k=0}^{n}\binom{n}{k}p(1)^{\frac{k}{n}}=\left(1+p(1)^{\frac{1}{n}}\right)^n,
\end{aligned}$$

so $p(1)\leq (3-1)^n=2^n$.

Let $\alpha_2=\ldots\alpha_n=\alpha$. For any $\alpha$ in the interval $-1\leq\alpha\leq 1$, the equation

$$p(2)=(2-\alpha_1)(2-\alpha)^{n-1}=3^n$$

has a unique solution with respect to $\alpha_1$. This $\alpha_1$ is a continuous function of $\alpha$. Since $2-\alpha\leq 3$, we have $2-\alpha_1\geq 3$, or $\alpha_1\leq -1\leq 1$. In particular, $\alpha_1=-1$ for $\alpha=-1$. When $\alpha$ goes continuously from $-1$ to $1$, the value of $p(1)=(1-\alpha_1)(1-\alpha)^{n-1}$ goes continuously from $2^n$ to $0$. Thus, $p(1)$ can have any value in the interval $0\leq p(1)\leq 2^n$, and these are the possible values.



# <lo-sample/> WW.BW.2009.A2

A tinker takes a rectangular tin leaf, cuts off $4$ equal squares in the corners of this leaf, then rotate by $90^\circ$ the rectangular parts along the sides of the leaf and obtain a bath of the form of the parallelepiped without upper face. The bath is supposed to be installed horizontally for keeping some liquid.

For the next $2$ baths the tinker has two tin leafs depicted on the figure below. Unfortunately, both leafs have holes denoted by $A$ and $B$ on the figure. Prove that the maximum volume of liquid that can be kept in the baths (produced by the above described technology) are equal.

![](WW.BW.2009.A2.png)

![](WW.BW.2009.A2-2.png)

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We may denote the size of the squares by $x$, express the volumes in terms of $x$ (the result is a cubic polynomial of $x$) and then find the maximum using derivatives.

But it is more efficient to observe that the hole $A$ in the first bath will be at distance $10$ from the top of the bath. Therefore the strip of width $10$ along the sides of the first tin leaf will never contact with liquid. Hence we can delete (mentally) this strip (it is bounded by dashed line in the figure). Analogously we can delete the strip of width $15$ in the second leaf. Then the remaining “useful” parts of leafs are equal rectangles.

![](WW.BW.2009.A2A.png)

![](WW.BW.2009.A2B.png)



# <lo-sample/> WW.BW.2009.A3

Nonnegative integers $a_1, \ldots, a_{100}$ satisfy the inequality

$$\begin{aligned}
a_1\cdot(a_1-1)\cdot\ldots\cdot(a_1-20)+a_2\cdot(a_2-1)\cdot\ldots\cdot(a_2-20)+a_{100}\cdot(a_{100}-1)\cdot\ldots\cdot(a_{100}-20) &\leq \\
100\cdot99\cdot98\cdot\ldots\cdot79.&
\end{aligned}$$

Prove that $a_1+\cdots+a_{100}\leq 9900$.

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider a function

$$f(x)=\begin{cases}0,&x\in[0,20]\\x(x-1)\ldots(x-20),&x\geq 20.\end{cases}$$

Then for any nonnegative integer $a$ we have the equality $f(a)=a\cdot(a-1)\cdot\ldots\cdot(a-20)$ and we can write the given inequality as follows:

$$f(a_1)+\cdots+f(a_{100})\leq 100\cdot99\cdot98\cdot\ldots\cdot79.$$

The function $f$ is convex, therefore we have Jensen inequality:

$$f\left(\frac{a_1+\cdots+a_{100}}{100}\right)\leq\frac{f(a_1)+\cdots+f(a_{100})}{100}.$$

The right hand side does not exceed $99\cdot98\cdot\ldots\cdot79=f(99)$. Hence $f(\frac{a_1+\cdots+a_{100}}{100})\leq f(99)$. But $f(x)$ is a non decreasing function for $x\geq 0$, therefore, $\frac{a_1+\cdots+a_{100}}{100}\leq 99$ and $a_1+\cdots+a_{100}\leq 9900$.



# <lo-sample/> WW.BW.2009.A4

Find all positive integers $n$ with the following property. Every function $f:\mathbf{R}\to\mathbf{R}$ such that

$$f\left(\frac{a+b}{2}\right)=\frac{f(a)+f(b)}{2}\quad\text{for every }a,b\in\mathbf{R},$$

satisfies also the condition

$$f\left(\frac{x_1+x_2+\ldots+x_n}{n}\right)=\frac{f(x_1)+f(x_2)+\ldots+f(x_n)}{n}\tag{*}$$

for every $x_1,x_2,\ldots,x_n\in\mathbf{R}$.

<small>

* domain:Alg
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All positive integers $n$

</small>

## Solution-1

Suppose that $n$ has the property in the problem. Then for every function $f$, if $(*)$ holds then

$$\begin{aligned}
f\left(\frac{x_1+x_2+\ldots+x_{2n}}{2n}\right)
&=f\left(\frac1n\left(\frac{x_1+x_2}{2}+\frac{x_3+x_4}{2}+\ldots+\frac{x_{2n-1}+x_{2n}}{2}\right)\right)\\
&=\frac1n\left(f\left(\frac{x_1+x_2}{2}\right)+f\left(\frac{x_3+x_4}{2}\right)+\ldots+f\left(\frac{x_{2n-1}+x_{2n}}{2}\right)\right)\\
&=\frac1n\left(\frac{f(x_1)+f(x_2)}{2}+\frac{f(x_3)+f(x_4)}{2}+\ldots+\frac{f(x_{2n-1})+f(x_{2n})}{2}\right)\\
&=\frac1{2n}(f(x_1)+f(x_2)+\ldots+f(x_{2n})),
\end{aligned}$$

so also $(*)$ for $n'=2n$ and $f$ holds.

Let us substitute $x_n=\frac{x_1+x_2+\ldots+x_{n-1}}{n-1}$ in $(*)$. Then

$$\begin{aligned}
f\left(\frac{x_1+x_2+\ldots+x_{n-1}}{n-1}\right)
&=f\left(\frac{x_1+x_2+\ldots+x_n}{n}\right)=\frac1n(f(x_1)+f(x_2)+\ldots+f(x_n))\\
&=\frac1n\left(f(x_1)+f(x_2)+\ldots+f(x_{n-1})+f\left(\frac{x_1+x_2+\ldots+x_{n-1}}{n-1}\right)\right).
\end{aligned}$$

Therefore $f\left(\frac{x_1+x_2+\ldots+x_{n-1}}{n-1}\right)=\frac{f(x_1)+f(x_2)+\ldots+f(x_{n-1})}{n-1}$, so $f$ and $n'=n-1$ also satisfy $(*)$. This way, using the induction and the backward induction, it is easy to check that the solution of the problem is the set of **all** positive integers.



# <lo-sample/> WW.BW.2009.A5

Let $n$ be a positive integer. Consider sums

$$S_n=\sum_{m=0}^{n}(-1)^{j_m}m^2,$$

where $j_m\in\{0,1\}$. Show that it is always possible to choose the numbers $j_m$ in such a way that $0\leq S_n\leq 4$.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since

$$(n+2)^2-(n+1)^2-n^2+(n-1)^2=4,$$

we can always choose $8$ consecutive indices such that the corresponding terms in the sum add up to zero. As the first term is a zero anyway, it suffices to note that $1^2=1$, $2^2-1^2=3$, $3^2-2^2-1^2=4$, $4^2-3^2-2^2-1^2=2$, $5^2-4^2-3^2+2^2-1^2=3$ and $6^2-5^2-4^2+3^2-2^2+1^2=1$.



# <lo-sample/> WW.BW.2009.A6

Determine integers $a$, $b$ and $c$ such that the polynomials

$$P(x)=x^9-x^7-31x^2-26x-17\quad\text{and}\quad Q(x)=x^{13}-x^{11}-ax^2-bx-c$$

have a common factor.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ConstructExample
* responseFormat:RSP_SolutionFull
* answer:$a=355$, $b=298$, $c=193$

</small>

## Solution-1

Consider the sequence $(a_n)$ defined by $a_0=a_1=a_2=1$ and $a_{n+3}=a_{n+2}+a_{n+1}+a_n$ for $n\geq 0$. The sequence is $1$, $1$, $1$, $3$, $5$, $9$, $17$, $31$, $57$, $105$, $193$, $355$, $\ldots$. If now

$$p_n(x)=\sum_{k=0}^{n}a_kx^{n-k},$$

then for $n\geq 3$ a straightforward computation shows that

$$(x^3-x^2-x-1)p_n(x)=x^{n+3}-x^{n+1}-a_{n+1}x^2-(a_n+a_{n-1})x-a_n.$$

We observe that $31=a_7$, $26=a_6+a_5$ and $17=a_6$. So $x^9-x^7-31x^2-26x-17=(x^3-x^2-x-1)p_6(x)$. In a similar way, choosing $a=-a_{11}=-355$, $b=-(a_{10}+a_9)=-298$ and $c=-a_{10}=-193$ we make $x^{13}-x^{11}-ax^2-bx-c=(x^3-x^2-x-1)p_{10}(x)$.



# <lo-sample/> WW.BW.2009.A7

Determine all functions $f:\mathbf{R}\to\mathbf{R}^{+}$ satisfying

$$f(x+y)=f(x)f(y)\left(1+(f(y)-1)^{2009}\right)$$

for all $x,y\in\mathbf{R}$. (Here $\mathbf{R}^{+}$ is the set of all positive real numbers.)

<small>

* domain:Alg
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=1$

</small>

## Solution-1

Let first $y=0$:

$$f(x)=f(x)f(0)(1+(f(0)-1)^{2009}).$$

$f(x)>0$ may be divided away:

$$1=f(0)(1+(f(0)-1)^{2009}).$$

The right-hand side is strictly increasing in $f(0)$, so there is a unique solution $f(0)=1$.

Now let $x=0$:

$$f(y)=f(0)f(y)(1+(f(y)-1)^{2009})$$

Dividing away $f(y)$ yields

$$1=1+(f(y)-1)^{2009},$$

which implies $f(y)=1$. Conversely, it is trivial to verify that $f(t)=1$ solves the functional equation.



# <lo-sample/> WW.BW.2009.A8

Find all integer solutions to the equation

$$(1+(x-1)^2)^{x^2+1}+(4-(x-2)^2)^{(x-1)^2}=2.$$

<small>

* domain:Alg
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$x=0$ and $x=1$

</small>

## Solution-1

The equation may be rewritten as

$$(x^2-2x+2)^{x^2+1}+(x(4-x))^{(x-1)^2}=2,$$

from which we see that if $x$ is even, the second term of the left-hand side will be divisible by $4$. So is the first term, provided the exponent be greater than $1$, which happens iff $x\ne 0$. Thus the only even solution is $x=0$.

We now consider the odd solutions. In this case, the second term has even exponent, hence is positive, as is the first term. Since they sum to $2$, they must equal $0$, $1$ or $2$. From this, we get the only odd solution $x=1$.

Consequently, the solutions of the equation are $x=0$ and $x=1$.



# <lo-sample/> WW.BW.2009.A9

Characterise all non-negative real numbers $a$ and $b$ such that the equation

$$\sqrt{x+2\sqrt{a}}-\sqrt{x-2\sqrt{a}}=2b$$

has at least one real solution. (All roots are assumed to be real.)

<small>

* domain:Alg
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$b\geq 0$ and $a\geq b^4$

</small>

## Solution-1

Squaring the equation yields

$$x+2\sqrt{a}+x-2\sqrt{a}-2\sqrt{x^2-4a}=4b^2 \quad\Leftrightarrow\quad \sqrt{x^2-4a}=x-2b^2.$$

After squaring again, we obtain

$$x^2-4a=x^2-4b^2x+4b^4 \quad\Leftrightarrow\quad x=b^2+\frac{a}{b^2}.$$

The equation therefore has the unique solution $x=b^2+\frac{a}{b^2}$, if indeed it has one.

It is now only a question of retracing the above steps to exclude the possibility of it being a false root. First of all, by AM–GM,

$$x=b^2+\frac{a}{b^2}\geq 2\sqrt{a},$$

so that $x=b^2+\frac{a}{b^2}$ makes sense as input in the original equation. Squaring the original equation does not produce any false roots, as both sides are negative. Squaring

$$\sqrt{x^2-4a}=x-2b^2$$

produces a genuine root iff $x-2b^2\geq 0$, that is, iff $a\geq b^4$.

Consequently, the precise conditions for a real root are $b\geq 0$ and $a\geq b^4$.



# <lo-sample/> WW.BW.2009.A10

Determine all integers $n>1$ for which the inequality

$$x_1^2+x_2^2+\ldots+x_n^2\geq (x_1+x_2+\ldots+x_{n-1})x_n$$

holds for all real $x_1,x_2,\ldots,x_n$.

<small>

* domain:Alg
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=2,3,4,5$

</small>

## Solution-1

Setting $x_1=x_2=\ldots=x_{n-1}=1$ and $x_n=2$ yields $(n-1)+4\geq(n-1)2$ and $n\leq 5$.

Now let $n\leq 5$. Then the inequality reads as

$$x_n^2-(x_1+x_2+\ldots+x_{n-1})x_n+(x_1^2+x_2^2+\ldots+x_{n-1}^2)\geq 0.$$

By the Cauchy-Schwarz inequality or the inequality of arithmetic and quadratic means we have

$$4(x_1^2+x_2^2+\ldots+x_{n-1}^2)\geq (n-1)(x_1^2+x_2^2+\ldots+x_{n-1}^2)\geq (x_1+x_2+\ldots+x_{n-1})^2.$$

Hence

$$\begin{aligned}
x_n^2-(x_1+x_2+\ldots+x_{n-1})x_n+(x_1^2+x_2^2+\ldots+x_{n-1}^2)&\geq\\
&\geq x_n^2-(x_1+x_2+\ldots+x_{n-1})x_n+\frac14(x_1+x_2+\ldots+x_{n-1})^2=\\
&= \left(x_n-\frac12(x_1+x_2+\ldots+x_{n-1})\right)^2\\
&\geq 0.
\end{aligned}$$



# <lo-sample/> WW.BW.2009.A11

The sequence $(f_i)_{i=0}^{\infty}$ is defined by $f_0=f_1=1$ and $f_{i+2}=f_{i+1}+f_i$ $(i\geq 0)$. Find all real solutions of the equation

$$x^{2010}=f_{2009}x+f_{2008}.$$

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$x=\frac{1\pm\sqrt5}{2}$

</small>

## Solution-1

**Answer:** $x=\frac{1\pm\sqrt5}{2}$.

We will first prove that if some $x$ satisfies the equation $x^2=x+1$, then for all $n\geq 2$ we must also have $x^n=f_{n-1}x+f_{n-2}$.

The proof proceeds by mathematical induction. The case $n=2$ is given by the precondition; for $n=3$ we get

$$x^3=x\cdot x^2=x(x+1)=x^2+x=2x+1.$$

For $n\geq 4$ we obtain:

$$\begin{aligned}
x^n&=x^{n-2}\cdot x^2=x^{n-2}(x+1)=x^{n-1}+x^{n-2}=\\
&=f_{n-2}x+f_{n-3}+f_{n-3}x+f_{n-4}=\\
&=f_{n-1}x+f_{n-2}.
\end{aligned}$$

Since the equation $x^2=x+1$ has solutions $x=\frac{1\pm\sqrt5}{2}$, these values must also satisfy $x^{2010}=f_{2009}x+f_{2008}$. On the other hand, since the graph of the function $y=x^{2010}$ is “bowl-like” and the graph of the function $y=f_{2009}x+f_{2008}$ is a straight line, they can not have more than two intersection points. Hence, we have found all the solutions.



# <lo-sample/> WW.BW.2009.A12

Let $a$, $b$, $c$ be positive real numbers which satisfy $2a^2+b^2=9c^2$. Prove inequality

$$\frac{2c}{a}+\frac{c}{b}\geq\sqrt{3}.$$

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Using AM-GM inequality, obtain

$$\begin{aligned}
\left(\frac{2c}{a}+\frac{c}{b}\right)^2
&=\frac{(2b+a)^2c^2}{a^2b^2}
=\frac{(2b+a)^2(2a^2+b^2)}{9a^2b^2}=\\
&=\frac{(b+b+a)^2(a^2+a^2+b^2)}{9a^2b^2}
\geq \frac{\left(3\sqrt[3]{b^2a}\right)^2\left(3\sqrt[3]{a^4b^2}\right)}{9a^2b^2}
=\frac{27a^2b^2}{9a^2b^2}=3.
\end{aligned}$$


## Solution-2

Like in the Solution $1$,

$$\left(\frac{2c}{a}+\frac{c}{b}\right)^2=\frac{(2b+a)^2(2a^2+b^2)}{9a^2b^2}=\frac{1}{9}\left(2+\frac{a}{b}\right)^2\left(2+\frac{b^2}{a^2}\right).$$

Denote $x=\frac{a}{b}$. Then we have to prove that

$$\frac{1}{9}(2+x)^2\left(2+\frac{1}{x^2}\right)\geq 3,$$

or equivalently

$$(2+x)^2(2x^2+1)\geq 27x^2.$$

The last inequality holds since

$$(2+x)^2(2x^2+1)-27x^2=2(x-1)^2(x^2+6x+2)\geq 0.$$

for every positive $x$.

### Remark

In the Solution $2$ after introducing $x$ it is possible to find the minimum of the $x$-function using derivative.



# <lo-sample/> WW.BW.2009.A13

Let $a,b,c$ be positive numbers such that $a,b,c>1$ and

$$\frac{1}{a}+\frac{1}{b}+\frac{1}{c}=2.$$

Prove that $\sqrt{a+b+c}\geq\sqrt{a-1}+\sqrt{b-1}+\sqrt{c-1}$.

<small>

* domain:Alg
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

From Cauchy-Schwartz we get

$$(a+b+c)\left(\frac{a-1}{a}+\frac{b-1}{b}+\frac{c-1}{c}\right)\geq\left(\sqrt{a-1}+\sqrt{b-1}+\sqrt{c-1}\right)^2.$$

As

$$\frac{a-1}{a}+\frac{b-1}{b}+\frac{c-1}{c}=3-\frac{1}{a}+\frac{1}{b}+\frac{1}{c}=1,$$

we get what is needed.



# <lo-sample/> WW.BW.2009.A14

Some computer is operating with real numbers. Develop an algorithm for calculating $ac-bd$ and $ad+bc$ from given real numbers $a,b,c,d$, using only three operations of multiplication. (The number of additions and subtractions can be arbitrary but no division is aloud.)

<small>

* domain:Alg
* source:Latvia
* questionType:QTY_ConstructExample
* responseFormat:RSP_SolutionFull
* answer:Calculate $x=(a+b)(c+d)$, $y=ac$, $z=bd$; then $ac-bd=y-z$ and $ad+bc=x-y-z$

</small>

## Solution-1

Calculate $x=(a+b)(c+d)$, $y=ac$, $z=bd$. Then $ac-bd=y-z$ and $ad+bc=x-y-z$.



# <lo-sample/> WW.BW.2009.N1

Determine all integral solutions of the equation

$$x^2y=(x+y)^2+1.$$

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(x,y)=(-1,1)$, $(-1,2)$, $(5,2)$, $(5,13)$

</small>

## Solution-1

We have $y>0$. Also, $y\mid x^2+1$, so we can write $x^2+1=ay$, where $a>0$. Hence follows

$$a(x^2y-(x+y)^2-1)-y(x^2a-(x+a)^2-1)=(a-y)(-x^2+ay-1)=0,$$

so $x$ satisfies

$$x^2a=(x+a)^2+1.$$

Thus, $x$ satisfies

$$x^2z=(x+z)^2+1 \tag{*}$$

for $z=y$ and $z=a$.

If $y<|x|$, we have $|x+y|<2|x|$, whence $x^2y<4x^2+1$, so $y\leq 4$. Since $y\mid x^2+1$, and $-1$ is not a quadratic residue modulo $3$ or $4$, then, in fact, $y\leq 2$. If $y\geq |x|$, we have $|x+y|\leq 2y$, whence

$$ay^2=x^2y+y\leq 4y^2+y+1.$$

Hence follows either $y=1$ or $a\leq 4$. In the latter case, since $a\mid x^2+1$, and $-1$ is not a quadratic residue modulo $3$ or $4$, then, in fact, $a\leq 2$. In any case, thus, either $y\leq 2$ or $a\leq 2$. In particular, $x$ satisfies $(*)$ with $z=1$ or $z=2$.

For $z=1$, $(*)$ gives $x=-1$. For $z=2$, the solutions of $(*)$ are $x=-1$ and $x=5$. Thus, in any case, $x=-1$ or $x=5$. For $x=-1$, one gets from $y\mid x^2+1=2$ that $y=1$ or $y=2$. For $x=5$, the values $y=1$ and $a=1$ are ruled out because they imply that $(*)$ is satisfied with $z=1$ and therefore $x=-1\ne 5$, a contradiction. Therefore, $y=2$ or $a=2$. From $a=2$ and $ay=x^2+1=26$ follows $y=13$. The possible $(x,y)$ are thus $(-1,1)$, $(-1,2)$, $(5,2)$ and $(5,13)$. An easy way to check that these pairs satisfy the given equation is the following. The equation can be written $y^2-x(x-2)y+x^2+1=0$. By construction, the two values $y_1$ and $y_2$ of $y$ corresponding to a given $x$ satisfy $y_1y_2=x^2+1$. It is therefore sufficient to check $y_1+y_2=x(x-2)$. This holds in both cases.



# <lo-sample/> WW.BW.2009.N2

Determine the smallest number $ab+c$, which can be obtained from six different positive integers $a,b,c,d,e,f$, which fulfill $ab+c=de+f$.

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$11$

</small>

## Solution-1

Let’s call a $3$-set of positive integers a *party* and $ab+c$ a *product-sum* in the party $\{a,b,c\}$. Let $m(A)$ denote the smallest product-sum of the party $A$. If $a<b<c$ then $ab+c<ac+b<bc+a$ and hence $m(\{a,b,c\})=ab+c$. Let’s also write $\{a,b,c\}\leq\{d,e,f\}$ if $a<b<c$, $d < e < f$, $a \leq d$, $b \leq e$, $c \leq f$. If $A$ and $B$ are parties and $A \leq B$ then $m(A) \leq m(B)$

Let $A$ and $B$ be to disjoint parties and without loss generality we assume that $1 \notin B$. If $B = \{2,3,4\}$ then $m(A) \geq m(\{1,5,6\}) = 11$. If $B \neq \{2,3,4\}$ then $m(B) \geq m(\{2,3,5\}) = 11$. The smallest possible common product-sum of $A$ and $B$ is then $11$. This common product-sum can be obtained, since $1 \cdot 4 + 7 = 2 \cdot 3 + 5$.



# <lo-sample/> WW.BW.2009.N3

The equation $x^3-ax^2-b=0$ has $3$ integer roots. Prove that $b=dk^2$, where $d$ and $k$ are integer and $d$ divides $a$.

<small>

* domain:NT
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It is sufficient to prove for each prime $p$ that if $b$ is divisible by $p^{2k-1}$ but not divisible by $p^{2k}$ for some positive integer $k$, then $p$ divides $a$.

Let $u$, $v$, $w$ be the prime roots of the equation. Then by Viète’s formulas $u+v+w=a$, $uv+uw+vw=0$, $uvw=b$. Let $u$ be divisible by $p$. It follows from the equality $vw=-u(v+w)$ that $v$ or $w$ is divisible by $p$. Let $v$ be divisible by $p$. If $w$ is not divisible by $p$ then $u$ and $v$ are divisible by the same power of $p$ and hence if $b$ is divisible by $p^{(2k-1)}$ for some positive integer $k$, it also has to be divisible by $p^{(2k)}$, contradicting our initial assumptions about $p$. Hence, $w$ is also divisible by $p$ and $a=u+v+w$ is divisible by $p$, too.



# <lo-sample/> WW.BW.2009.N4

Suppose that for a prime number $p$ and integers $a,b,c$ the following holds:

$$6\mid p+1,\quad p\mid a+b+c,\quad p\mid a^4+b^4+c^4.$$

Prove that $p\mid a,b,c$.

<small>

* domain:NT
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Observe that $p \mid a^4+b^4+(-a-b)^4=2(a^2+ab+b^2)^2$. Thus, since $p \neq 2$, we have $p \mid a^2+ab+b^2$ which implies that $p \mid (a^2+ab+b^2)(a-b)=a^3-b^3$. From this fact and Fermat’s little theorem we obtain the following congruences, with $p=6n-1$:

$$b \equiv b^p \equiv b^p b^{p-1}=b^{3(4n-1)} \equiv a^{3(4n-1)}=a^p a^{p-1} \equiv a \pmod p.$$

Therefore $a \equiv b \pmod p$ and, similarly, $a \equiv c \pmod p$. Consequently,

$$0 \equiv a+b+c \equiv 3a \equiv 3b \equiv 3c \pmod p$$

so $p \mid a,b,c$, in view of $p \neq 3$.



# <lo-sample/> WW.BW.2009.N5

Find all positive integers $x$, $y$ and $n$ such that

$$x^n-y^n=2010.$$

<small>

* domain:NT
* source:Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1$ and $x=y+2010$ ($y$ is any positive integer)

</small>

## Solution-1

We first notice that $x>y$ and $x \equiv y \pmod 2$. The prime factor decomposition of $2010$ is $2010=2 \cdot 3 \cdot 5 \cdot 67$. For even $n$, $x^n \equiv y^n \pmod 4$. This is not possible, so $n$ is odd. If $n=1$, the equations has as solutions all numbers $x$ and $y$ such that $x=2010+y$. Now assume $n=2k+1 \geq 3$. Factorize the polynomial:

$$(x-y)\left(x^{n-1}+x^{n-2}y+\cdots+y^{n-1}\right).$$

Clearly, $2 \mid (x-y)$. If $3$ divides either of $x$ and $y$, it also has to divide the other. The same goes with $5$. Assume now $3 \nmid x$, $3 \nmid y$. Then $x^2 \equiv 1 \pmod 3$ and $y^2\equiv 1\pmod 3$, and $x^n=x(x^2)^k\equiv x\pmod 3$, and similarly $y^n\equiv y\pmod 3$. We see that $3|(x-y)$. Also, if $5\nmid x$, $5\nmid y$, $x^4\equiv 1\pmod 5$ and $y^4\equiv 1$ (One can verify this directly, or resort to Fermat’s little theorem.). So if $n=4p+1$, one gets as above $x-y\equiv 0\pmod 5$, and if $n=4p+3$, $x^3\equiv y^3\pmod 5$. It is easy to check that the last relation also implies $5|(x-y)$. From the above we see that in fact $30|(x-y)$. Since

$$x^{n-1}+x^{n-2}y+\cdots+y^{n-1}\geq x-y,$$

the equation $67=(x^{n-1}+x^{n-2}y+\cdots+y^{n-1})$ must hold. If $n\geq 5$, we must have $x\leq 4$. As $y\leq 4$, $x=y=0$ is the only possibility. If $n=3$, we have to have $x^2+xy+y^2=67$. The equation is clearly impossible for $x=y+30q$, $q>0$. So $x=y$, and $3x^2=67$, again an impossibility.



# <lo-sample/> WW.BW.2009.N6

Show that for each integer $n$,

$$\frac{1}{1+n}\binom{4n+1}{2n}$$

is an integer.

<small>

* domain:NT
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It is easy to see that

$$\begin{aligned}
\frac{1}{1+n}\binom{4n+1}{2n}
&=\frac{(4n)!(4n+1)}{((2n)!)^2(n+1)(2n+1)}\\
&=\frac{(4n)!\cdot 2(4n+1)}{(2n)!(2n-2)!(2n-1)(2n)(2n+1)(2n+2)}
\end{aligned}\tag{1}$$

$$\begin{aligned}
\frac{1}{(2n-1)\cdot(2n)}-\frac{1}{(2n+1)(2n+2)}
&=\frac{4n^2+6n+2-4n^2+2n}{(2n-1)(2n)(2n+1)(2n+2)}\\
&=\frac{8n+2}{(2n-1)(2n)(2n+1)(2n+2)}.
\end{aligned}\tag{2}$$

So the right hand side of the first identity equals

$$\begin{aligned}
&\frac{(4n)!}{(2n)!(2n-2)!}\left(\frac{1}{(2n-1)(2n)}-\frac{1}{(2n+1)(2n+2)}\right)\\
&=\frac{(4n)!}{((2n)!)^2}-\frac{(4n)!}{(2n-2)!(2n+2)!}
=\binom{4n}{2n}-\binom{4n}{2n-2}.
\end{aligned}\tag{3}$$

The last number clearly is an integer.



# <lo-sample/> WW.BW.2009.N7

Let $a$, $b$ and $n$ be positive integers with $\operatorname{GCD}(a,b)=2009$. Prove that

$$\operatorname{GCD}(n^a-1,n^b-1)=n^{2009}-1.$$

<small>

* domain:NT
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

A more general assertion is that

$$\operatorname{GCD}(n^a-1,n^b-1)=n^{\operatorname{GCD}(a,b)}-1.$$

Write $a=dp$, $b=dq$, and $m=n^d$, where $d=\operatorname{GCD}(a,b)$ and $p$ and $q$ are relatively prime. The statement is then that

$$\operatorname{GCD}(m^p-1,m^q-1)=m-1.$$

Clearly $m-1$ is a divisor of both $m^p-1$ and $m^q-1$. Conversely, suppose that $x$ divides both $m^p-1$ and $m^q-1$, so that

$$m^p\equiv m^q\equiv 1\pmod{x}.$$

We use Bzout’s Identity to produce two numbers $s$ and $t$ with the property that

$$sp+tq=1.$$

Then

$$m=m^{sp+tq}=(m^p)^s(m^q)^t\equiv 1\pmod{x};$$

hence $x\mid m-1$, and the claim follows.

*Variant.* Observe that the statement is trivial if $p=q$. If $p>q$, then

$$m^p-1=m^{p-q}(m^q-1)+(m^{p-q}-1),$$

and therefore, by Euclid’s Algorithm,

$$\operatorname{GCD}(m^p-1,m^q-1)=\operatorname{GCD}(m^q-1,m^{p-q}-1).$$

Iterating this argument gives

$$\operatorname{GCD}(m^p-1,m^q-1)=\cdots=\operatorname{GCD}(m-1,m-1)=m-1.$$



# <lo-sample/> WW.BW.2009.N8

Determine all positive integers $n$ such that there exists a partition of the set $\{n,n+1,n+2,\ldots,n+8\}$ such that the product of all elements of the first subset coincides with the product of all elements of the second subset.

<small>

* domain:NT
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no such $n$

</small>

## Solution-1

We will prove that there is no such $n$.

Assume the contrary. Obviously, the members of $\{n,n+1,n+2,\ldots,n+8\}$ can have prime factors $p\leq 7$ only. Otherwise exactly one member contains this factor and hence only one product will have this factor.

Among the $9$ numbers there are exactly $5$ odd if $n$ is odd or there are exactly $4$ odd if $n$ is even. In any case there are $4$ odd numbers all greater or equal $2$, i.e., these $4$ numbers are all products of the primes $3$, $5$ and $7$ only. Two odd integers, which are multiples of $5$ or $7$, differ by at least $2*5$ or $2*7$, respectively. Therefore, exactly one of the $4$ odd numbers is divisible by $5$ or $7$, respectively. Consequently, there are two of the $4$ odd numbers which have prime factor $3$ only. i.e. are powers of $3$ (like $3$ and $9$). Among the $9$ numbers there is exactly one divisible by $9$. Therefore the other number divisible by $3$ must be $3$ itself. Eventually, $3$ is a member of the set, i.e. the set is $\{1,2,\ldots,9\}$, $\{2,3,\ldots,10\}$ or $\{3,4,\ldots,11\}$. In every case there is exactly one member divisible by $7$, which is impossible.



# <lo-sample/> WW.BW.2009.N9

Determine all pairs $(m,n)$ of positive integers satisfying

$$2^m=3^n+5.$$

<small>

* domain:NT
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(m,n)=(3,1)$ and $(5,3)$

</small>

## Solution-1

It is easy to find that $(3,1)$ and $(5,3)$ are solutions and that there are no solutions with $m=1,2,4$.

Now let $m\geq 6$. We will prove that there is no solution.

Assume that there is a solution $(m,n)$ with $m\geq 6$. Then $64\mid 2^m$. Hence, $3^n\equiv 59\pmod{64}$. $3^n$ runs through the remainders $3,9,27,17,51,25,33,35,41,59,49,19,57,43,1$ mod $64$. Therefore $n=16k+11$ with some positive integer $k$. By Fermat theorem we have $3^{16}\equiv 1\pmod{17}$ and consequently $3^n\equiv 3^{11}\equiv 7\pmod{17}$ and

$$3^n+5\equiv 12\pmod{17}.$$

The remainders of $2^m$ mod $17$ are: $2,4,8,16,15,13,9,1$, i.e.,

$$2^m\not\equiv 12\pmod{17}.$$

This contradiction completes the proof.



# <lo-sample/> WW.BW.2009.N10

Determine all positive integers $n$, for which $2^{n+1}-n^2$ is a prime number.

<small>

* domain:NT
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1$ and $n=3$

</small>

## Solution-1

This occurs exactly if $n=1$ or $n=3$.

To see this, first note that if $n$ is even, then $2^{n+1}-n^2$ is a multiple of $4$ and hence in particular composite. Now let $n$ be odd. Writing $n=2m-1$ for some positive integer $m$, we find

$$2^{n+1}-n^2=(2^m)^2-(2m-1)^2=[2^m+(2m-1)]\cdot[2^m-(2m-1)].$$

Note that if $m\geq 3$, then, e.g. by Bernoulli’s inequality, we have $2^{m-1}>m$ and hence $2^m-(2m-1)>1$, wherefore the above factorization indicates that $2^{n+1}-n^2$ is again composite. It remains to observe that if $n\in\{1,3\}$, then $2^{n+1}-n^2$ is indeed a prime number.



# <lo-sample/> WW.BW.2009.N11

Let $\delta(n)$ denote the number of positive divisors of positive integer $n$. Prove that there exist infinitely many positive integers that can not be represented in the form

$$\left(\frac{2\sqrt{n}}{\delta(n)}\right)^2$$

for positive integers $n$.

<small>

* domain:NT
* source:Estonia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $k$ be an arbitrary odd number and suppose that

$$\left(\frac{2\sqrt n}{\delta(n)}\right)^2=k^2.$$

Taking the square root, one gets $\frac{2\sqrt n}{\delta(n)}=k$, leading to

$$\sqrt n=\frac{k\cdot\delta(n)}{2}. \tag{4}$$

Hence $\sqrt n$ is rational, meaning that $n$ is a perfect square.

Let $n=s^2$ where $s>0$. Substituting to $(4)$ and moving $2$ to the left-hand side again, one gets

$$2s=k\cdot\delta(s^2). \tag{5}$$

The factor $\delta(s^2)$ is odd since all positive divisors of $s^2$ except for $s$ can be grouped to pairs $\left(d,\frac{s^2}{d}\right)$. Also $k$ is odd by assumption. Thus the right-hand side of $(5)$ is odd while the left-hand side is even.

The contradiction shows that the squares of odd integers can not be represented in the form given. The desired claim now follows from the facts that there are infinitely many odd positive integers and the squares of different positive integers are different.

### Remark

The claim of the problem as it is can be intuitively interpreted as follows: the well-known upper bound of the number of positive divisors $(2\sqrt n)$ cannot be very arbitrary number of times greater than the actual number of positive divisors.



# <lo-sample/> WW.BW.2009.G1

Assume that triangle $ABC$ is not equilateral and that both $\beta=\angle ABC$ and $\gamma=\angle ACB$ are larger than $30^\circ$. Let $O$ be the orthocentre of triangle $ABC$. Let the triangles $ACB'$ and $ABC'$ be equilateral with $B$ and $B'$ on opposite sides of $AC$ and $C$ and $C'$ on opposite sides of $AB$. Let $B''$ and $C''$ be such interior points of the segments $BB'$ and $CC'$ that $BB''=\frac12\left(1-\frac{\tan(90^\circ-\beta)}{\tan 60^\circ}\right)BB'$ and $CC''=\frac12\left(1-\frac{\tan(90^\circ-\gamma)}{\tan 60^\circ}\right)CC'$. Prove $\angle B''OC''=120^\circ$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let the triangles $ACB'''$ and $ABC'''$ be equilateral with $B$ and $B'''$ on the same side of $AC$ and $C$ and $C'''$ on the same side of $AB$. Note that $O$ is an interior point of segment $B'''B'$ and $B'''O=\frac12\left(1-\frac{\tan(90^\circ-\beta)}{\tan 60^\circ}\right)B'''B'$. Segment $OB''$ is therefore parallel to and has the same direction as segment $B'''B$. These segments do not vanish because triangle $ABC$ is not equilateral. It is seen analogously that segment $OC''$ does not vanish and is parallel to and has the same direction as segment $C'''C$. Since triangle $AC'''C$ is produced from triangle $ABB'''$ by a $60^\circ$ rotation about the point $A$, we have $\angle B''OC''=\angle\left(\overrightarrow{BB'''},\overrightarrow{C'''C}\right)=180^\circ-\angle\left(\overrightarrow{BB'''},\overrightarrow{CC'''}\right)=180^\circ-60^\circ=120^\circ$.



# <lo-sample/> WW.BW.2009.G2

$M$ is the midpoint of the side $AC$ of triangle $ABC$, $L$ is a point on the segment $BC$. The line $LM$ intersects the ray $BA$ in the point $K$. $P$ is the point on the segment $BM$ such that $PM$ is a bisector of angle $LPK$. The line $\ell$ passes through $A$ and is parallel to $BM$. Prove that the projection of the point $M$ onto the line $\ell$ belongs to the line $PK$.

### Remark

The problem has difficult modification: prove that the line $PK$ always passes through some fixed point independently of the initial choice of the point $L$.

![](WW.BW.2009.G2.png)

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $X$ and $S$ be the intersection points of the line $\ell$ and segments $PK$ and $MK$. Draw the line that passes through the point $C$ and is parallel to $BM$. Let $Y$ and $T$ be the intersection points of this line with rays $PL$ and $ML$.

Triangles $AMS$ and $CMT$ are equal and symmetrical with respect to the point $M$ and $CY/YT=BP/PM=AX/XS$. Therefore the points $X$ and $Y$ correspond to each other in this symmetry and $PM$ is the midline of the triangle $PXY$. But $PM$ is also a bisector in this triangle. Hence $MX\perp BM$ and $X$ is a projection of the point $M$ on the line $\ell$.

![](WW.BW.2009.G2A.png)



# <lo-sample/> WW.BW.2009.G3

In a quadrilateral $ABCD$ we have $AB\parallel CD$ and $AB=2CD$. A line $\ell$ is perpendicular to $CD$ and contains the point $C$. The circle with the centre $D$ and the radius $DA$ intersects the line $\ell$ at points $P$ and $Q$. Prove that $AP\perp BQ$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $S$ be the intersection of diagonals of the given quadrilateral.

![](WW.BW.2009.G3A.png)

The segment $AC$ is a median of the triangle $APQ$ and by the Tales theorem $AS = 2SC$, so $S$ is the centroid of the triangle $APQ$. The point $D$ is the circumcenter of the triangle $APQ$, thus the line $e = DS$ is the Euler line of the triangle $APQ$. We have $B \in e$ and again by the Tales theorem $BS = 2DS$, so by the property of the Euler line $B$ is the orthocentre of the triangle $APQ$. It implies that $AP \perp BQ$.



# <lo-sample/> WW.BW.2009.G4

Point $H$ is the orthocenter of a triangle $ABC$ and segments $AD$, $BE$, $CF$ are its altitudes. Points $I_1,I_2,I_3$ are incenters of triangles $EHF,DHF,DHE$, respectively. Prove that lines $AI_1,BI_2,CI_3$ intersect at one point.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote $\angle BAC = \alpha$, $\angle ABC = \beta$, $\angle ACB = \gamma$ and observe that simple angle-chasing shows that $\angle HEF = 90^\circ - \beta$, $\angle HFE = 90^\circ - \gamma$, $\angle AEF = \beta$ and $\angle AFE = \gamma$. Since the lines $AI_1$, $EI_1$ and $FI_1$ intersect in one point we obtain by Trigonometric Ceva Theorem for triangle $AEF$ the following equality

$$\frac{\sin\angle CAI_1}{\sin\angle BAI_1}\cdot\frac{\sin(45^\circ+\frac{\gamma}{2})}{\sin(45^\circ-\frac{\gamma}{2})}\cdot\frac{\sin(45^\circ-\frac{\beta}{2})}{\sin(45^\circ+\frac{\beta}{2})}=1.$$

Writing similar relations for triangles $BDF$ and $CDE$ and multiplying all three of them gives us

$$\frac{\sin\angle CAI_1}{\sin\angle BAI_1}\cdot\frac{\sin\angle ABI_2}{\sin\angle CBI_2}\cdot\frac{\sin\angle BCI_3}{\sin\angle ACI_3}=1.$$

Again by Trigonometric Ceva Theorem the lines $AI_1, BI_2, CI_3$ intersect in one point and the proof is finished.

![](WW.BW.2009.G4A.png)



# <lo-sample/> WW.BW.2009.G5

The triangle $ABC$ is isosceles with $AB=AC$. The point $P$ inside $ABC$ satisfies two conditions:

(i) $A$ lies on the trisector line of $\angle BPC$, i.e. $AP$ meets $BC$ at $Q$ such that $\angle BPC=3\cdot\angle QPC$;

(ii) $\angle BPQ=\angle BAC$.

Show that $Q$ trisects $BC$, i.e. $BC=3\cdot QC$.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $AQ$ meet the circumscribed triangle of $ABC$ again at $R$. Then $\angle BRP=\angle BCA$. Because $\angle BPR=\angle BAC$, we must have $\angle PBR=\angle ABC$. Since $ABC$ is isosceles, so is $PBR$. Let $PS$ be an altitude of $PBR$. Since $\angle BPS=\angle SPR$, we have $\angle SPR=\angle RPC$. Also, $\angle PRC=\angle ABC=\angle PRB$. This implies that the triangles $PSR$ and $PCR$ are congruent, and $PS=PC$. By the sine theorem,

$$\frac{BQ}{\sin(\angle BPQ)}=\frac{BP}{\sin(\angle BQP)}=\frac{BP}{\sin(\angle PQC)},$$

and

$$\frac{PC}{\sin(\angle PQC)}=\frac{QC}{\sin(\angle QPC)}.$$

But $\sin(\angle BPQ)=2\sin(\angle BPS)\cos(\angle BPS)$, and we have indeed

$$BQ=\frac{BP\cdot 2\sin(\angle BPS)\cos(\angle BPS)}{\sin(\angle PQC)}=\frac{2PS\sin(\angle QPC)}{\sin(PQC)}=2\frac{PC\sin(\angle QPC)}{\sin(\angle PQC)}=2QC.$$



# <lo-sample/> WW.BW.2009.G6

Let $AB$ be the diameter of the circle $\Gamma$ with centre $O$ and let $C$ and $D$ be points on $\Gamma$, on different sides on $AB$ and such that $AD$ and $CB$ intersect at $R$. The circumscribed circles of the triangles $AOC$ and $BOD$ meet also at $Q$. $CD$ and $AB$ meet at $P$. Show that $Q$, $P$ and $R$ are collinear.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2009.G6A.png)

There is no loss in generality if we assume that $R$ and $D$ are on the same side of $AB$. We first show that $A$, $Q$, $B$ and $R$ are concyclic. To this end, we note that $\angle AQB=\angle AQO+\angle OQR=\angle ACO+180^\circ-\angle ODB=\angle CAO+90^\circ+\angle BAD=90^\circ+\angle CAR=90^\circ+(90^\circ-\angle ARC)=180^\circ-\angle ARC$. We have used the facts that $OAC$ is isosceles, $AOQC$ and $DBQO$ are cyclic quadrilaterals and $\angle BDA=\angle ACB=90^\circ$. Also, with similar arguments, we can show that $CQDR$ is a cyclic quadrilateral, for instance because $\angle CQD=360^\circ-\angle CQO-\angle OQD=180^\circ+\angle CAO-\angle OBD=90^\circ+\angle CAO+\angle OAD=90^\circ+\angle CAR=180^\circ-\angle ARC$. Denote by $\Gamma_1$ and $\Gamma_2$ the circumcircles of the quadrilaterals $ARBQ$ and $CQDR$, respectively. The power of $P$ with respect to $\Gamma_1$ is $PA\cdot PB$ and the power $P$ with respect to $\Gamma_2$ is $PC\cdot PD$. But considering the power of $P$ with respect to $\Gamma$, we see that $PA\cdot PB=PC\cdot PD$.

Consequently $P$ is a point of the radical axis of $\Gamma_1$ and $\Gamma_2$. But since $\Gamma_1$ and $\Gamma_2$ meet at $Q$ and $R$, this radical axis is just the line $PR$.



# <lo-sample/> WW.BW.2009.G7

Six circular mint cookies, each of radius greater than $1$, are given. Show that it is impossible to place them all upon a circular plate of radius $3$ without overlaps.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Place the cookies upon the plate, denote the centre of the plate by $O$, and the centra of the cookies, in anticlockwise order, by $P_j$, $1 \leq j \leq 6$. Since the radii are greater than $1$, the points $P_j$ are at a distance at least $1$ from the edge of the plate, which means $|OP_j| \leq 2$. Moreover, by the Pigeonhole Principle (or something of that kind), some angle $\angle P_kOP_{k+1} \leq 60^\circ$. This means the points $P_k$ and $P_{k+1}$ are located inside a circle sector of centre $O$, radius $2$, and central angle $60^\circ$. It is then “evident” that $|P_kP_{k+1}| \leq 2$, which means the corresponding cookies overlap.

*Proof of “evident” statement, for those who do not believe.* By the Law of Cosines,

$$
\begin{aligned}
|P_kP_{k+1}|^2 &= |OP_k|^2+|OP_{k+1}|^2-2|OP_k||OP_{k+1}|\cos\angle P_kOP_{k+1}\\
&= |OP_k|^2+|OP_{k+1}|^2-2|OP_k||OP_{k+1}|\cos 60^\circ\\
&= |OP_k|^2+|OP_{k+1}|^2-|OP_k||OP_{k+1}| \leq 4,
\end{aligned}
$$

because of the evident inequality

$$
x^2+y^2 \leq 1+x^2y^2 \leq 1+xy,
$$

valid for $0 \leq x,y \leq 1$.



# <lo-sample/> WW.BW.2009.G8

For which $n\geq 2$ is it possible to find $n$ pairwise non-similar triangles $A_1,A_2,\ldots,A_n$ so that each one of them can be divided into $n$ triangles, similar to $A_1,A_2,\ldots,A_n$?

<small>

* domain:Geom
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For all $n\geq 2$

</small>

## Solution-1

We can construct such triangles $A_i$ with angles $\alpha$, $i\alpha$, $(2n-i)\alpha$, where $\alpha=\frac{\pi}{2n+1}$. These triangles are non-similar to each other as the biggest angle of each triangle is different. Triangles $A_i$ and $A_{i+1}$ can be joined into a bigger triangle, as the largest angle of $A_i$ and second largest angle of $A_{i+1}$ add up to $\pi$. Construction of triangle $A_i$ is shown on the picture.

![](WW.BW.2009.G8A.png)

Alternatively, we can consider a regular $(2n+1)$-gon and triangulate using diagonals.

![](WW.BW.2009.G8B.png)

![](WW.BW.2009.G8C.png)

![](WW.BW.2009.G8D.png)

![](WW.BW.2009.G8E.png)



# <lo-sample/> WW.BW.2009.G9

A square $1 \times 1$ is cut into some quadrangles. Prove that the sum of the squares of all sides of all quadrangles isn’t less than $4$.

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>




# <lo-sample/> WW.BW.2009.C1

Two boys $A$ and $B$ have a bag with $2009$ coloured balls: $2007$ balls are green and two are blue. They play a game with the following rules:
When a boy gets the bag he draws two balls from it. If the two balls have the same colour he continues to draw one ball at a time until he draws a ball with the other colour than the first two drawn balls. At that time the bag is turned over to the other boy. If there is only one ball left in the bag, when it is turned over to a boy, he draws that ball. The game is over when the bag is empty. The winner is the boy with most balls when the bag is empty. What is the probability that $B$ wins if $A$ starts.

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{1005}{4018}$

</small>

## Solution-1

If we imagine all the balls is drawn one at a time, and placed in a long row in the same order as drawn, then there are $\binom{2009}{2}=2008\times 1004=2017036$ different ways to place the blue balls.

We divide in four cases depending on the first two drawn balls ($b$ for blue and $g$ for green) and count how many games $B$ wins:

$bb$: One game. $B$ wins, because $A$ only gets three balls.

$gb$: $B$ gets the bag after the first move, and he wins if he draws at least $1004$ green balls before the bag is turned back to $A$. Ie. the last blue ball is placed among the last $2009-(1004+2)=1003$ balls. Therefore $B$ wins $1003$ games.

$bg$: Same af $gb$ and $B$ wins $1003$ games.

$gg$: $A$ keeps the bag after the first move. If the first blue ball is number three in the row, $B$ gets the bag, and the situation is as above only with $1002$ games with $B$ as the winner. If the first blue ball is number $4$ in the row then $B$ wins $1001$ games etc downto if the first blue ball is number $1004$, then $B$ wins $1$ game. That gives $1002+1001+\ldots 2+1=501\cdot 1003$ games with $B$ as the winner.

That sums up to $1+2\cdot 1003+501\cdot 1003=504510$ games, which $B$ wins. The probability that $B$ wins is $\frac{504510}{2017035}=\frac{1005}{4018}$



# <lo-sample/> WW.BW.2009.C2

Find the number of broken lines in the first quadrant of the square grid, that start at point $(0,0)$, end at point $(2n,0)$, have no self-intersections and such that all their segments are the vectors of the form $(1,1)$, $(1,-1)$ or $(-1,1)$. (For $n=2$ we have $3$ broken lines, see the figure.)

![](WW.BW.2009.C2.png)

![](WW.BW.2009.C2-2.png)

![](WW.BW.2009.C2-3.png)

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$(2n-1)!!=1\cdot 3\cdot 5\cdots(2n-1)$

</small>

## Solution-1

**Answer:** $(2n-1)!!=1\cdot 3\cdot 5\cdots(2n-1)$.

Let the broken line contain $a$ edges of the form $(1,1)$, $b$ edges of the form $(-1,1)$ and $c$ edges of the form $(1,-1)$. Then

$$a+b-c=0,\qquad a-b+c=2n,$$

because the total shift is $0$ in the vertical direction and $2n$ in the horizontal direction. Therefore $a=n$.

Let $(x_1,y_1),\ldots,(x_n,y_n)$ be the endpoints the upward edges (i.e. edges of the form $(1,1)$) listed in the order along the broken line. Then $(x_i,y_i)$ lies on the line $x+y=2i$, the steps of the form $(-1,1)$, $(1,-1)$ move us along this line and therefore we have $(2i+1)$ possible positions for the point $(x_{i+1},y_{i+1})$.

![](WW.BW.2009.C2A.png)

Thus

$$y_1\in\{1\},\quad y_2\in\{1,2,3\},\quad\ldots,\quad y_n\in\{1,2,3,\ldots,(2n-1)\}.$$

It is obvious that for any choice of values for $y_i$ we can construct the uniquely defined broken line.



# <lo-sample/> WW.BW.2009.C3

The parliament of some country consists of several persons, some of them are friends. Computer prints all the lists of the members of the parliament such that no two persons in one list are friends. The number of these lists (including empty list) equals $M$. The members of the parliament want to constitute two committees — the senior committee $A$ and the minor committee $B$, such that:

1) committees can be empty, they can intersect or even coincide;

2) the presence of friends inside each committee are allowed, but no person of committee $A$ has a friend in committee $B$ (we assume that nobody is a friend of himself); 3) in the joint sessions of committees $A$ and $B$ all the persons can be split into two groups with no friends inside each group.

Prove that the number of ways to choose these committees equals $M^2$.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider the graph $G$ in which the parliamentaries correspond to vertices and friends are depicted by edges. We will identify the specified sets of vertices and the subgraphs of $G$ that contain all the edges of graph $G$ between these vertices. With this assumption we see that for any possible committees $A$ and $B$ there are no edges between $A$ and $B$, and the subgraph $A\cup B$ is bipartite.

Let $L$ be the set of lists printed by the computer. Let $C$ be the set of pairs of lists $(A,B)$ of members of all possible committees. The statement of the problem will be proved if we will construct a $1$-to-$1$ map between sets $L\times L$ and $C$. To do this we consider all bipartite subgraphs in $G$ and for each bipartite subgraph $W$ we fix its bipartition $W=W_1\cup W_2$. Observe that for each two lists $L_1$, $L_2$ the subgraph $L_1\cup L_2$ is bipartite because it has a bipartition $L_1\cup(L_2\setminus L_1)$.

Now let us describe our $1$-to-$1$ map. For any two lists $L_1$, $L_2$ consider $W_1$ and $W_2$ — the standard bipartition of $W=L_1\cup L_2$. Then our map sends $(L_1,L_2)$ to $(A,B)$, where

$$A=(L_1\cap W_1)\cup(L_2\cap W_2),\qquad B=(L_1\cap W_2)\cup(L_2\cap W_1).$$

The pair $(A,B)$ is a correct pair of committees because $A\cup B=W$ has bipartition and each person of $A$ has no friends in $B$. Indeed, no person in $L_1\cap W_1$ has friends in $L_1\cap W_2$, since there are no at all friends in $L_1$; the person in $L_1\cap W_1$ has no also friends in $L_2\cap W_1$, since there are no friends in $W_1$; the same true for $L_2\cap W_2$ part of $A$.

Let us try to apply the same construction to two committees $A$ and $B$. Then $A\cup B=W=W_1\cup W_2$ and we obtain

$$K_1=(A\cap W_1)\cup(B\cap W_2),\qquad K_2=(A\cap W_2)\cup(B\cap W_1).$$

The lists $K_1$ and $K_2$ does not contain friends by the analogous reasons.

Thus our map transforms lists to committees and vice versa. It remains to observe that the map is $1$-to-$1$ because it is an involution (it coincides with its inverse map)!



# <lo-sample/> WW.BW.2009.C4

Find the maximum $n$ for which there exists a set of $n$ numbers such that these numbers are not divisible by $7$, $11$, and $13$ but the sum of any two of them is divisible by either $7$, or $11$, or $13$.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$n=8$

</small>

## Solution-1

**Answer:** $n=8$.

Example: take all the numbers $a$ such that $a\equiv\pm1\pmod 7$, $a\equiv\pm1\pmod {11}$, $a\equiv\pm1\pmod {13}$. Due to Chinese reminder theorem we have exactly $8$ numbers in the interval from $1$ to $1001$ ($1$, $155$, $274$, $428$, $573$, $727$, $846$, $1000$). It is obvious that these numbers satisfy the statement of the problem.

Now assume that $n>8$. The following reasons is a pure logic, but we formulate it in the language of graphs. Draw the following graph. Let the vertices of the graph be our numbers. Draw a red edge between vertices if the sum of the corresponding numbers is divisible by $7$. Observe that the red graph is bipartite because otherwise it contains an odd cycle and then all the numbers in this cycle must be divisible by $7$. Draw green and blue edges analogously if the sums are divisible by $11$ or by $13$. The green and the blue graph are also bipartite. Since $n>8$, we can find two vertices that belong to the same part in all the three graphs. This means there are no edges between these vertices, therefore the sum of the corresponding numbers is not divisible by $7$, $11$, $13$. A contradiction.



# <lo-sample/> WW.BW.2009.C5

Consider a $p^2 \times p^2$ board where $p$ is a prime. Prove that one can chose $p^3$ squares of the board such that no centres of the four of them span a rectangle with the sides parallel to the sides of the board.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us assign the coordinates $(i,j)$ to the squares of the board, in a natural way, with $i,j\in\{0,1,\ldots,p^2-1\}$. Consider the following set of the squares

$$S=\{(ap+b,cp+d): 0\leq a,b,c,d<p\text{ and }ac\equiv b+d\pmod p\}.$$

There is $p^3$ elements of $S$ since for every $a,b,c\in\{0,1,\ldots,p-1\}$ there exists the unique $d\in\{0,1,\ldots,p-1\}$ which satisfies the above congruence.

Suppose that some four squares from $S$ form a rectangle with the sides parallel to the sides of the board. Then they have the coordinates of the form

$$(ap+b,cp+d),\quad (ep+f,cp+d),\quad (ap+b,gp+h),\quad (ep+f,gp+h),$$

where

$$\begin{cases}
ac\equiv b+d\pmod p,\\
ec\equiv f+d\pmod p,\\
ag\equiv b+h\pmod p,\\
eg\equiv f+h\pmod p.
\end{cases}$$

Thus

$$0\equiv ac-ec-eg+ag=(a-e)(c-g)\pmod p,$$

so $a=e$ or $c=g$, since $p$ is a prime. But if $a=e$ then $b=f$. Similarly, if $c=g$ then $d=h$. In both cases we have a degenerated rectangle. Therefore $S$ is the set of $p^3$ with no unwanted rectangle.



# <lo-sample/> WW.BW.2009.C6

Suppose that every point of the plane has been coloured white or black. We say that a line $\ell$ is an antisymmetry-axis of that colouring if every two different points symmetric with respect to $\ell$ have different colours. Decide if there exists a colouring such that for every line $k$ there is an antisymmetry-axis $\ell \parallel k$.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

We will show that such a colouring does not exist.

Suppose on the contrary that we can colour the plane so that for every line $l$ there is an antisymmetry-axis parallel to $l$. Consider antisymmetry-axes $l_1,l_2,l_3,l_4$ parallel to the lines $y=x$, $y=-x$, $x=0$, $y=0$ respectively. Without loss of generality we can assume that the coordinate system has been chosen so that the lines $l_1,l_2,l_3,l_4$ are given by the formulas

$$y=x;\quad y=-x;\quad x=a;\quad y=b \tag{6}$$

for some $a,b\in R$.

If $|a|=|b|$ (or one of $a,b$ is equal to $0$) then $(a,b)$ (or $(0,0)$) is the common point for three of the antisymmetry-axes $l_1,l_2,l_3,l_4$, say $l_1$, $l_2$ and $l_3$. Then consider a triangle $ABC$ such that $l_1$, $l_2$ and $l_3$ are the bisectors of the sides of the triangle $ABC$. Then every two vertices of the triangle $ABC$ should have different colours, which is impossible. That contradiction implies that we have $|a|\ne|b|$ and $a,b\ne 0$.

Consider any point $P_0$ that lies at none of the following lines:

$$y=x;\quad y=-x;\quad x=-a;\quad y=-b.$$

Observe that in four consecutive symmetric reflections of $P_0$ in the lines $(6)$ we obtain four points $P_1,P_2,P_3,P_4$ such that $P_i\neq P_{i+1}$ for $i=0,1,2,3$. Thus, by antisymmetry property, $P_4$ has the same colour as $P_0$. Moreover it is easy to calculate that $\overrightarrow{P_0P_4}=[2a,2b]$, thus the bisector of the segment $P_0P_4$ is not an antisymmetry-axis. Analogously we can show (by the proper choice of $P_0$) that there is no antisymmetry-axis perpendicular to the vector $[a,b]$. That leads to contradiction with the assumption that the colouring in question exists.



# <lo-sample/> WW.BW.2009.C7

Let $n > 2$ be a natural number. In the country there are $n$ cities and every two of them are connected by a direct road. We enumerate roads with numbers $1, 2, \ldots, m$ (we can assign the same number to several roads, even if they are going from the same city), where $m$ is a natural number. The $ID$ of a city is a sum of numbers assigned to roads which are going from it. Find the smallest $m$ such that it is possible to enumerate the roads in such way that ID’s of the cities are all distinct.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$m=3$

</small>

## Solution-1

We will show that $m=3$ for every $n>2$. Firstly we show that $m\geq 3$. It is clear that $m\geq 2$, so suppose that $m=2$. We have $n$ cities, at the possible numbers for the sum of number assigned to roads going out from the given city are $n-1,n,n+2,\ldots,2n-2$ (the smallest possible sum is $1+1+\ldots+1=n$ and the largest is $2+2+\ldots+2=2n-2$). Since there are exactly $n$ of them, every number is ID for some city. But it means that there is a city with every road having a number $1$ and a city with every road having a number $2$. But this is a contradiction since these cities are connected.

Now we will show that we can enumerate the roads with numbers $1,2,3$ such that the condition will be satisfied. Suppose that $n=2k$. We will construct our enumeration in steps. To the all roads from the first city assign the number $1$. Do the same with the second but assign the number $2$ to the road going to $2k-1$-th city. For the third city assign $2$ to $2k-1,2k-2$-th cities. Continue this operation to $k$-th city. Then the situation is: cities $1,2,\ldots,k$ have the ID $2k-1,2k,2k+1,3k-2$ respectively (and we have finished assigning the number to their roads) and the cities $k+1,k+2,\ldots,2k-1$ have the ID’s $k,k+1,\ldots,2k-2,2k-1$ respectively. So now it suffices to assign number $3$ to every road between cities $k+1,k+2,\ldots,2k-1$ and it is to see that all ID’s are different. For the odd $n$ we use very similar argument.



# <lo-sample/> WW.BW.2009.C8

In a party of eight persons, each pair of persons either know each other or do not know each other. Each person knows exactly two of the other people.

Is the following situation possible: (i) no three persons know each other but (ii) there are no four persons such that no two of these know each other?

<small>

* domain:Comb
* source:Finland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

![](WW.BW.2009.C8A.png)

As each person in the party is acquainted to three others, the number of acquaintance relations must be $\frac{1}{2}\cdot 8\cdot 3=12$. Assume $A$ is one of the persons in the party. Denote by $B$, $C$ and $D$ the three persons $A$ knows. To meet condition (i), none of $B$, $C$ and $D$ know each other. So each of them has to know two persons in the set $S=\{E,F,G,H\}$. Up to know, we have used $9$ acquaintances, so there are exactly $3$ acquaintance relations between members $S$. Again, no three persons in $S$ are to know each other. On the other hand, if one of the persons, say $E$, is acquainted to all three others, $F$, $G$ and $H$, the set $\{A,F,G,H\}$ would violate condition (ii). So the only possibility is that the acquaintance relations are arranged in a linear manner: we may name the persons in such a manner that $E$ knows $F$, $F$ knows $G$ and $G$ knows $H$. Now $E$ knows exactly two persons in the set $T=\{B,C,D\}$. We may assume that they are $B$ and $C$. $F$ knows exactly one person in the set $T$ and this person must be $D$. $G$ cannot be acquainted with $D$, so his acquaintance in $T$ is either $B$ or $C$. If it is $B$, then $C$ and $D$ can be the acquaintances of $H$, and if it is $C$, then $H$ can be acquainted to $B$ and $D$. In fact, we can always name the members in $T$ to conform with the former alternative.

The construction has provided an arrangement consistent with (i); to see that (ii) is fulfilled, we just need to check for each member that among the four members not acquainted to the first one, there is at least one pair of acquaintances. Indeed: for $A$ such a pair is $(E,F)$, for $B$, $(C,H)$, for $C$, $(D,F)$, for $D$, $(C,E)$, for $E$, $(A,D)$, for $F$, $(A,C)$, for $G$, $(A,D)$ and for $H$, $(A,B)$. – We note that there is essentially one solution, up to a renaming of the members.



# <lo-sample/> WW.BW.2009.C9

In the very large Baltic-Way-City (in the far future) there are $16$ hospitals. Every night exactly $4$ of them must be on duty for emergencies. Is it possible to arrange the schedule in such a way that after $20$ days every pair of hospitals were on duty exactly once? If not, prove the non-existence. If yes, give a schedule.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

The answer is yes. Let the hospitals numbered by $1,2,\ldots,16$. The hospitals on duty are the $4$ on the rows.

$$\begin{array}{|c|c|c|c|}
\hline
1&2&3&4\\ \hline
5&6&7&8\\ \hline
9&10&11&12\\ \hline
13&14&15&16\\ \hline
\end{array}$$

$$\begin{array}{|c|c|c|c|}
\hline
1&5&9&13\\ \hline
2&8&10&15\\ \hline
3&6&11&16\\ \hline
4&7&12&14\\ \hline
\end{array}$$

$$\begin{array}{|c|c|c|c|}
\hline
1&6&10&14\\ \hline
2&7&9&16\\ \hline
3&5&12&15\\ \hline
4&8&11&13\\ \hline
\end{array}$$

$$\begin{array}{|c|c|c|c|}
\hline
1&7&11&15\\ \hline
2&6&12&13\\ \hline
3&8&9&14\\ \hline
4&5&10&16\\ \hline
\end{array}$$

$$\begin{array}{|c|c|c|c|}
\hline
1&8&12&16\\ \hline
2&5&11&14\\ \hline
3&7&10&13\\ \hline
4&6&9&15\\ \hline
\end{array}$$

### Comment 1

As the schedule shows the arrangement is in such a way that on the days $1$-$4$ every hospital appears exactly once. The same is true for the other $4$ groups of days.

### Comment 2

It is known that the schedule is unique (up to isomorphism).



# <lo-sample/> WW.BW.2009.C10

Consider $n \geq 4$ persons at a party. Suppose that whenever $4 \leq r \leq n$, it is not possible to arrange any $r$ of these persons in a circle such that each of them knows the two others he stands next to. Prove that on the whole there are at most $\frac{3}{2}(n-1)$ acquaintances among these persons.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It suffices to show that every graph $\mathcal G=(V,E)$ with $|V|=n\geq 1$ and $|E|>\frac{3}{2}(n-1)$ contains for some $r\in\{4,5,\ldots,n\}$ a cycle $C_r$ possessing exactly $r$ vertices. If this was not the case, take a counterexample $\mathcal G=(V,E)$ with $|V|+|E|$ minimum. Clearly, $\mathcal G$ has at least four vertices, since $\frac{3}{2}(n-1)<|E|\leq\frac{1}{2}n(n-1)$. Also, there is some vertex $x\in V$ whose degree is at most two, for otherwise $|E|\geq\frac{3}{2}|V|$, whence we could remove an arbitrary edge of $\mathcal G$ to get a a smaller counterexample. Moreover, if $x$ is either isolated or has degree one, then by deleting $x$ possibly together with the edge incident with it, we also arrived at a counterexample smaller than $\mathcal G$. Hence $x$ has exactly two neighbours, say $y$ and $z$. Let $\mathcal G'=(V',E')$ denote the graph obtained from $\mathcal G$ by removing $x$, the edges $xy$ and $xz$ and, if it exists, also the edge $yz$. Observe that in $\mathcal G'$ there cannot exist a path from $y$ to $z$, for in $\mathcal G$ any such path could be completed via $x$ to a cycle of the requested kind. Thus there is a partition $V'=A\cup B$ with $A,B\neq\emptyset$ such that there is no edge between $A$ and $B$ in $\mathcal G$. By minimality of $\mathcal G$, it follows that

$$|E'|\leq\frac{3}{2}(|A|-1)+\frac{3}{2}(|B|-1)$$

and therefore we have

$$|E|\leq 3+|E'|\leq\frac{3}{2}(|A|+|B|)=\frac{3}{2}(|V|-1),$$

contrary to the hypothesis.



# <lo-sample/> WW.BW.2009.C11

A king has $10$ fools. Each fool amuses the king by weeks that start and end at Sunday midnight, whereby for every $n=1,\ldots,10$, there exists a fool whose every two consecutive working weeks are separated by exactly $n$ free weeks. When no fool is present, the king feels bored. How many consecutive days at most is it possible to avoid the king feeling bored under such circumstances?

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$2009$ days

</small>

## Solution-1

We find the maximum number of consecutive weeks during which it can be that at least one fool is working. Call such weeks *joyful*. Denote the fools by numbers $2$ to $11$ according to the number of weeks in the complete work cycle.

Let $G$ be a work schedule of the fools that enables the maximum number of consecutive joyful weeks. If $2$ and $4$ have a common working week then every working week of $4$ is also a working week of $2$. Consecutively, in the schedule obtained from $G$ by shifting the working weeks of $4$ by one week, all weeks that are joyful in $G$ are still joyful. Analogously, if $8$ shares a working week with $2$ or $4$ then the working weeks of $8$ can be shifted so that they would not coincide with that of $2$ or $4$ while no joyful week would be lost. Thus, without loss of generality, assume that the working weeks of $2$, $4$ and $8$ do not coincide in $G$. Then precisely every $8$th week has the property that noone of $2$, $4$ and $8$ is working.

As $3$ and $8$ are coprime, $3$ covers every $3$rd of the weeks during which noone of $2$, $4$ and $8$ is working. Analogously to what was done above, assume without loss of generality that the working weeks of $6$ do not coincide with that of $2$ or $3$. Then also $6$ covers every $3$rd of the weeks during which noone of $2$, $4$ and $8$ is working and precisely every $24$th week has the property that noone of $2$, $3$, $4$, $6$ and $8$ is working. Call these weeks *suspicious*.

Analogously to that was done above, assume without loss of generality that $9$ coves some suspicious week. As $\operatorname{lcm}(24,9)=24\cdot 3$, he covers every $3$rd suspicious week. Also assume that $5$ and $10$ do not have common working weeks. As $\operatorname{lcm}(24,5)=\operatorname{lcm}(24,10)=24\cdot 5$, each of them covers every $5$th suspicious week. Also, $7$ and $11$ cover every $7$th and every $11$th suspicious week, respectively. Hence we are facing a subproblem that considers only the suspicious weeks and the schedule is made for one $3$, two $5$s, one $7$ and one $11$.

The relative position of the working weeks of one $3$ and one $5$ is not important (by Chinese remainder theorem). By symmetry, there are only two in principle different ways to insert the second $5$: he is shifted with respect to the other $5$ either by one or by two suspicious weeks. Correspondingly, we get the following schedules (where $\bullet$ denotes suspicious weeks during which either $3$ or one of the $5$s is working and $\circ$ denotes the remaining suspicious weeks):

$$
\begin{aligned}
(1)\quad&\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\circ\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\circ\ldots\\
(2)\quad&\bullet\bullet\circ\bullet\circ\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\bullet\bullet\circ\bullet\circ\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\ldots
\end{aligned}
$$

As $7$ and $15$ are coprime, each of the schedules $(1)$ and $(2)$ gives rise to only one schedule with $7$ (by Chinese remainder theorem again). These are

$$
\begin{array}{l}
(1')\quad\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\bullet\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\bullet\circ\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\circ\bullet\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\circ\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\bullet\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\circ\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\bullet\bullet\bullet\circ\circ\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\circ\\
\phantom{(1')\quad}\bullet\bullet\bullet\bullet\circ\circ\bullet\bullet\bullet\bullet\circ\bullet\bullet\circ\circ\ldots
\end{array}
\qquad\text{and}\qquad
\begin{array}{l}
(2')\quad\bullet\bullet\circ\bullet\circ\circ\bullet\bullet\bullet\bullet\circ\bullet\bullet\bullet\bullet\\
\phantom{(2')\quad}\bullet\bullet\circ\bullet\circ\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\\
\phantom{(2')\quad}\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\\
\phantom{(2')\quad}\bullet\bullet\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\\
\phantom{(2')\quad}\bullet\bullet\circ\bullet\circ\circ\bullet\circ\bullet\bullet\bullet\bullet\bullet\bullet\circ\\
\phantom{(2')\quad}\bullet\bullet\bullet\bullet\circ\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\\
\phantom{(2')\quad}\bullet\bullet\circ\bullet\circ\circ\bullet\circ\bullet\bullet\circ\bullet\bullet\bullet\circ\ldots,
\end{array}
$$

respectively.

Adding $11$ to schedule $(1')$ leads to maximum $8$ consecutive covered suspicious weeks, but adding it to schedule $(2')$ gives maximum $11$ of them. Thus, the maximum distance of two uncovered suspicious weeks is $24\cdot 12=288$ weeks and the corresponding number of consecutive joyful weeks is $287$. Then the king can avoid feeling bored during $287\cdot 7=2009$ days.



# <lo-sample/> WW.BW.2009.C12

Let $n$ be a positive integer. In a triangular grid of side length $n$, one object is located at each node. The following steps are permitted: choose three nodes that are pairwise neighbours to each other and cyclicly interchange the objects at these nodes. For which $n$ is it possible to rotate the whole set of objects by $120^\circ$ with respect to the center of the grid?

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For all positive integers $n$

</small>

## Solution-1

**Answer:** Yes.

We show that there exists an order of the nodes of the grid such that, choosing the nodes in this order, one can always bring the desired object to the chosen node so that the objects at the nodes chosen before do not move.

Indeed, choose nodes row-by-row, starting from the shortest one. It is easy to see that $n-2$ rows can be filled correctly without any problems. In the last two rows, take the node in a corner of the grid first and let each following node be the one neighbouring to the current node not being chosen yet and locating in the different row. Again it is easy to see that all nodes except perhaps for the last two can be filled in the desired way without problems.

Prove now that the objects at the last two nodes magically happen to be in the right order. Observe that any shuffling of objects in the grid corresponds to a permutation of the object set. Let $\varsigma$ be the permutation to which the desired $120^\circ$ turn corresponds. If $\varsigma$ were odd, the composition $\varsigma\circ\varsigma\circ\varsigma$ were odd which is false since this is the unit permutation. Thus $\varsigma$ is even. Each allowed step is a composition of two transpositions and therefore is also even. Consequently, odd permutations do not occur in the process. Thus the state differing by one transposition from the state corresponding to $\varsigma$ is not possible and we have done.
