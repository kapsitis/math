# <lo-sample/> WW.BW.2013.A1

Determine all sequences $a_0,a_1,a_2,\ldots$ of positive reals such that

$$a_{n^2+m^2}=a_n^n a_m^m$$

for all $n,m$.

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$a_n=c^n$, where $c$ is any positive real number

</small>

## Solution-1

These sequences are given by $a_n=c^n$ for any positive real $c$.

*Proof:* Evidently $a_n=c^n$ satisfies the equation. To prove that there are no other solutions we show that $a_1$ determines the entire sequence. This proves the claim because any $a_1$ may be obtained by a choice of $c$.

To this end notice

$$a_p^p a_q^q=a_n^n a_m^m$$

for any $p,q,n,m$ such that

$$p^2+q^2=n^2+m^2,$$

which determines $a_p$ in terms of $a_q,a_n,a_m$ when the latter relation holds. This is the case, in particular, when $p$ is odd and

$$q=\frac{p-5}{2},\quad n=p-2,\quad m=\frac{p+3}{2}$$

or $p$ is even and

$$q=\frac{p-10}{2},\quad n=p-4,\quad m=\frac{p+6}{2}.$$

Since $q,n,m$ are non-negative and less than $p$ when $p\geq 5$ and $p\geq 10$, respectively, the entire sequence is thus given recursively when $a_n$ is known for $n=0,1,2,3,4,6,8$.

Now let $a_1$ be given. We have

$$a_0=a_0^0a_0^0=1.$$

The given equation determines any of $a_k,a_n,a_m$ in terms of the two others when

$$k=n^2+m^2.$$

With

$$\begin{aligned}
(n,m)&=(1,1),(2,0),(2,1),(5,0),\\
(k,n)&=(25,4),\\
(n,m)&=(5,5),\\
(k,n)&=(50,1),\\
(n,m)&=(3,0),(3,1),(10,0),(2,2),\\
(k,n)&=(100,8)
\end{aligned}$$

we thus get in turn $a_n$ for $n=2,4,5,25,3,50,7,9,10,100,8,6$. This proves the claim.



# <lo-sample/> WW.BW.2013.A2

For a positive integer $n$ assume that $n$ numbers have been chosen from the table

$$\begin{array}{cccc}
0 & 1 & \cdots & n-1 \\
n & n+1 & \cdots & 2n-1 \\
\vdots & \vdots & \ddots & \vdots \\
(n-1)n & (n-1)n+1 & \cdots & n^2-1
\end{array}$$

with no two of them from the same row or the same column. What is the maximal product of these $n$ numbers?

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$(n-1)^n\,n!$

</small>

## Solution-1

The product is

$$
\prod_{i=1}^{n}(a_i+b_{p(i)}),
$$

for some permutation $p$ of $1,\ldots,n$, where $a_i=(i-1)n$ and $b_i=i-1$. Assume that $i+p(i)\ne n+1$ for some $i$ and let the least such $i$ be chosen. Since $j+p(j)=n+1$ for $j<i$ then $k=p(i)<n+1-i$ and $l=p^{-1}(n+1-i)>i$. Replacing $p$ with $((n+1-i)k)p$ replaces the factor $(a_i+b_k)(a_l+b_{n+1-i})$ with $(a_i+b_{n+1-i})(a_l+b_k)$ thus increasing this factor by

$$
(a_i+b_{n+1-i})(a_l+b_k)-(a_i+b_k)(a_l+b_{n+1-i})=(a_i-a_l)(b_k-b_{n+1-i})>0.
$$

For any $p$ such that $i+p(i)\ne n+1$ for some $i$ the product may thus be increased by choosing another $p$. (If zero is one of the chosen numbers any choice which avoids the zero will increase the product.) We therefore get the maximum by choosing $p(i)=n+1-i$, that is, taking the product along the diagonal from the upper right to the lower left corners of the table. This product is

$$
\prod_{1}^{n} i(n-1)=(n-1)^n n!.
$$



# <lo-sample/> WW.BW.2013.A3

Let $a_1=1,a_2=10$ and $a_{n+1}=2a_n+3a_{n-1},n>1$. Then the infinite sum

$$P(x)=\sum_{i=1}^{\infty}a_i x^i,$$

is defined and finite for $x\in]-\frac{1}{3},\frac{1}{3}[$. Find all $y\in\mathbb{Z}$ such that

$$P\left(\frac{1}{y}\right)\in\mathbb{Z}.$$

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$y=-8$

</small>

## Solution-1

Notice that $a_{n+1}+a_n=3(a_n+a_{n-1})$, and let $b_n=a_n+a_{n-1}$, $b>1$. Then $b_2=11$ and $b_n=11\cdot 3^{n-2}$, $n>1$. Using this gives

$$\begin{aligned}
(1+x)P(x)&=a_1+\sum_{i=2}^{\infty}a_ix^i+\sum_{i=2}^{\infty}a_{i-1}x^i=\\
&=a_1x+\sum_{i=2}^{\infty}b_ix^i=\\
&=x+\frac{11}{9}\sum_{i=2}^{\infty}(3x)^i=\\
&=x+\frac{11}{9}\cdot\frac{9x^2}{1-3x}=\\
&=\frac{8x^2+x}{1-3x}
\end{aligned}$$

when $x\in]-\frac13,\frac13[$. Hence

$$P(x)=\frac{8x^2+x}{(1-3x)(1+x)}\text{ for all }x\in]-\frac13,\frac13[,$$

and

$$P\left(\frac1y\right)=\frac{8+y}{(y-3)(y+1)}=\frac{(y+1)+7}{(y-3)(y+1)}=\frac{(y-3)+11}{(y-3)(y+1)}$$

for all $y\in\mathbb Z$ and $|y|>3$. Assume $P(\frac1y)\in\mathbb Z$ for some $y\in\mathbb Z$ and $|y|>3$. Then $y+1\mid 7$ and $y-3\mid 11$, and it is easy to see that $y=-8$ is the only possibility. Since $P(-\frac18)=0$, $y=-8$ is indeed a solution.



# <lo-sample/> WW.BW.2013.A4

Find all polynomials $P$ with non-negative integer coefficients such that for all primes $p$ and postive integers $n$ there exist a prime $q$ and a positive integer $m$ such that $P(p^n)=q^m$.

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$P(t)=t^m$ and $P(t)=q^m$, where $m$ is a positive integer and $q$ is a prime

</small>

## Solution-1

Notice that among the constant polynomials the only solutions are $P(t)=q^m$ where $q$ is a prime and $m$ a positive integer. Assume that

$$P(t)=a_k t^k+\cdots a_0,$$

where $a_k\neq 0$ and $a_0,a_1,\ldots,a_k$ are non-negative integers, is a polynomial that fullfills the conditions.

First consider the case $a_0\neq 1$. Since $a_0$ is a non-negative integer different from $1$, there exists a prime $p$ such that $p$ divides $a_0$, and hence $p$ divides $P(p^n)$ for all $n$. Thus $P(p^n)$ is a power of $p$ for all positive integers $n$. If there exists a $k'<k$ such that $a_{k'}\neq 0$, then for sufficiently large $n$ we have

$$(p^n)^k>a_{k-1}(p^n)^{k-1}+\cdots+a_0>0,$$

and hence $P(p^n)\not\equiv 0\pmod{p^{nk}}$, but this contradicts $P(p^n)=p^m$ for some integer $m$ since obviously $m$ must be greater than $nk$. We conclude that in this case $P(t)=a_k t^k$, and it is easy to see that only $a_k=1$ is a possibility.

Now consider the case $a_0=1$. Let $Q(t)=P(P(t))$. Now $Q$ must as well as $P$ satisfy the conditions. Since $Q(0)=P(P(0))=P(1)>1$ and $Q$ is not constant, we know from the previous that $Q(t)=t^k$, which contradicts that $Q(0)>1$. Hence there are no solutions in this case.

Thus all polynomials that satisfy the conditions are $P(t)=t^m$ where $m$ is a positive integer, and $P(t)=q^m$ where $q$ is a prime and $m$ is a positive integer.



# <lo-sample/> WW.BW.2013.A5

Prove the inequality

$$\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n}\geq\frac{2(n-k+1)}{n+k}$$

for all pairs $(n,k)$ of positive integers such that $k\leq n$.

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Applying AM-HM to $k,k+1,\ldots,n$ gives

$$\frac{n-k+1}{\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n}}\leq \frac{k+(k+1)+\ldots+n}{n-k+1}$$

As $k,k+1,\ldots,n$ form an arithmetic sequence, the r.h.s. equals the AM of the first and the last terms, i.e., $\frac{k+n}{2}$. Taking reciprocals and multiplying by $n-k+1$ now leads to the desired result.


## Solution-2

For arbitrary positive $a$ and $b$, we have $\frac{1}{a}+\frac{1}{b}\geq \frac{4}{a+b}$ since $(a+b)^2\geq 4ab$.

If $k$ and $n$ have different parity then applying this inequality to all pairs $\left(\frac{1}{k+i},\frac{1}{n-i}\right)$ gives

$$\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n-1}+\frac{1}{n}\geq \frac{n-k+1}{2}\cdot\frac{4}{k+n}=\frac{2(n-k+1)}{k+n}.$$

If $k$ and $n$ have the same parity then, analogously,

$$\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n-1}+\frac{1}{n}\geq \frac{n-k}{2}\cdot\frac{4}{k+n}+\frac{1}{\frac{k+n}{2}}=\frac{2(n-k)}{k+n}+\frac{2}{k+n}=\frac{2(n-k+1)}{k+n}.$$


## Solution-3

Applying Cauchy to $\sqrt{k},\ldots,\sqrt{n}$ and their reciprocals gives

$$\left(\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n}\right)\cdot(k+(k+1)+\ldots+n)\geq (n-k+1)^2.$$

As $k+(k+1)+\ldots+n=\frac{k+n}{2}\cdot(n-k+1)$, this implies

$$\frac{1}{k}+\frac{1}{k+1}+\ldots+\frac{1}{n}\geq \frac{(n-k+1)^2\cdot 2}{(k+n)(n-k+1)}=\frac{2(n-k+1)}{k+n}.$$



# <lo-sample/> WW.BW.2013.A6

Let $0 \leq a, b, c \leq 1$ be distinct real numbers. Determine the minimum value of

$$\frac{1}{|a-b|^3}+\frac{1}{|b-c|^3}+\frac{1}{|c-a|^3}.$$

<small>

* domain:Alg
* source:Finland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$17$

</small>

## Solution-1

The answer is $17$ and is obtained when $a=1$, $b=\frac{1}{2}$, $c=0$ (or some permutation of this).

Without loss of generality, let $a \geq b \geq c$ and $b=\frac{a+c}{2}+t$ where $-\frac{a+c}{2}<t<\frac{a+c}{2}$. Then

$$\frac{1}{|a-b|^3}+\frac{1}{|b-c|^3}+\frac{1}{|c-a|^3}=\frac{1}{(\frac{a-c}{2}+t)^3}+\frac{1}{(\frac{a-c}{2}-t)^3}+\frac{1}{(a-c)^3}.$$

We show that this expression is minimal when $t=0$. By AM-GM, we get

$$\frac{1}{(\frac{a-c}{2}+t)^3}+\frac{1}{(\frac{a-c}{2}-t)^3}\geq \frac{2}{\sqrt{(\frac{a-c}{2}+t)^3(\frac{a-c}{2}-t)^3}}=\frac{2}{\sqrt{((\frac{a-c}{2})^2-t^2)^3}},$$

which is clearly minimal when $t=0$. Therefore, the expression we want to minimize is always at least

$$\frac{2}{(\frac{a-c}{2})^3}+\frac{1}{(a-c)^3}=\frac{17}{(a-c)^3}\geq 17.$$

Since we already saw that $17$ can be achieved, it is the minimum.

### Remark

This inequality is quite non-standard, as the minimum definitely does not occur when some variables are equal, nor does it occur when all the variables are on the boundary, i.e. $0$ or $1$. It is also a bit surprising that the answer is a rather large integer. Standard inequalities do not easily work directly, since they would be equalities if some variables were equal.



# <lo-sample/> WW.BW.2013.A7

A polynomial $P$ with integer coefficients satisfies

$$P(x_1)=P(x_2)=\cdots=P(x_k)=54$$

and

$$P(y_1)=P(y_2)=\cdots=P(y_n)=2013$$

for distinct integers $x_1,\ldots,x_k; y_1,\ldots,y_n$. Determine the maximal value of $kn$.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$6$

</small>

## Solution-1

Letting $Q(x)=P(x)-54$, we see that $Q$ has $k$ zeroes at $x_1,\ldots,x_k$, while $Q(y_i)=1959$ for $i=1,\ldots,n$. We notice that $1959=3\cdot 653$, and an easy check shows that $653$ is a prime number. As

$$Q(x)=\prod_{j=1}^{k}(x-x_j)S(x),$$

and $S(x)$ is a polynomial with integer coefficients, we have

$$Q(y_1)=\prod_{j=1}^{k}(y_1-x_j)S(x_j)=1959.$$

Now all numbers $a_i=y_i-x_1$ have to be in the set $\{\pm1,\pm3,\pm653,\pm1959\}$. Clearly, $n$ can be at most $4$, and if $n=4$, then two of the $a_j$’s are $\pm1$, one has absolute value $3$ and the fourth one has absolute value $653$. Assuming $a_1=1$, $a_2=-1$, $x_1$ has to be the average of $y_1$ and $y_2$. Let $|y_3-x_1|=3$. If $k\geq 2$, then $x_2\neq x_1$, and the set of numbers $b_i=y_i-x_2$ has the same properties as the $a_i$’s. Then $x_2$ is the average of, say $y_2$ and $y_3$ or $y_3$ and $y_1$. In either case $|y_4-x_2|\neq 653$. So if $k\geq 2$, then $n\leq 3$. In a quite similar fashion one shows that $k\geq 3$ implies $n\leq 2$.

The polynomial $P(x)=653x^2(x^2-4)+2013$ shows the $nk=6$ indeed is possible.



# <lo-sample/> WW.BW.2013.A8

Let $\mathbb{R}$ denote the set of real numbers. Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that

$$f(xf(y)+y)+f(-f(x))=f(yf(x)-y)+y$$

for all $x,y\in\mathbb{R}$.

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=x+1$

</small>

## Solution-1

Let $f(0)=c$. We make the following substitutions in the initial equation:

1) $x=0,y=0\implies f(0)+f(-c)=f(0)\implies f(-c)=0$.

2) $x=0,y=-c\implies f(-c)+f(-c)=f(c-c^2)-c\implies f(c-c^2)=c$.

3) $x=-c,y=-c\implies f(-c)+f(0)=f(c)-c\implies f(c)=2c$.

4) $x=0,y=c\implies f(c)+f(-c)=f(c^2-c)+c\implies f(c^2-c)=c$.

5) $x=-c,y=c^2-c\implies f(-c)+f(0)=f(c-c^2)+c^2-c\implies c=c^2\implies c=0$ or $1$.

Suppose that $c=0$. Let $f(-1)=d+1$. We make the following substitutions in the initial equation:

1) $x=0\implies f(y)+f(0)=f(-y)+y\implies y-f(y)=-f(-y)$ for any $y\in\mathbb{R}$.

2) $y=0\implies f(0)+f(-f(x))=f(0)\implies f(-f(x))=0$ for any $x\in\mathbb{R}$.

3) $x=-1\implies f(y-f(y))+0=f(dy)+y\implies f(dy)=-y+f(-f(-y))=-y$ for any $y\in\mathbb{R}$.

Thus, for any $x\in\mathbb{R}$ we have $f(x)=f(-f(dx))=0$. However, this function does not satisfy the initial equation. Suppose that $c=1$. We take $x=0$ in the initial equation:

$$f(y)+f(-c)=f(0)+y\implies f(y)=y+1$$

for any $y\in\mathbb{R}$. The function satisfies the initial equation.

**Answer:** $f(x)\equiv x+1$.



# <lo-sample/> WW.BW.2013.A9

Polynomials $P(x)$ and $Q(x)$ of rational coefficients are sums of three squares of polynomials of rational coefficients. Show that polynomial $P(x)\cdot Q(x)$ is a sum of four squares of polynomials of rational coefficients.

<small>

* domain:Alg
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Thesis follows from equality:

$$\begin{aligned}
(a^2+b^2+c^2)(x^2+y^2+z^2) &= (a^2x^2+b^2y^2+c^2z^2)+(a^2y^2+b^2x^2)+(b^2z^2+c^2y^2)+(a^2z^2+c^2x^2) =\\
&= (ax+by+cz)^2+(ay-bx)^2+(az-cx)^2+(bz-cy)^2.
\end{aligned}$$



# <lo-sample/> WW.BW.2013.A10

Prove that the following inequality is satisfied for any positive real numbers $x,y,z$:

$$\frac{x^3}{y^2+z^2}+\frac{y^3}{x^2+z^2}+\frac{z^3}{x^2+y^2}\geq\frac{x+y+z}{2}$$

<small>

* domain:Alg
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The inequality is symmetric, so we may assume $x\leq y\leq z$. Then we have

$$x^3\leq y^3\leq z^3 \qquad\text{and}\qquad \frac{1}{y^2+z^2}\leq\frac{1}{x^2+z^2}\leq\frac{1}{x^2+y^2}.$$

Therefore, by the rearrangement inequality we have:

$$\frac{x^3}{y^2+z^2}+\frac{y^3}{x^2+z^2}+\frac{z^3}{x^2+y^2}\geq\frac{y^3}{y^2+z^2}+\frac{z^3}{x^2+z^2}+\frac{x^3}{x^2+y^2}$$

$$\frac{x^3}{y^2+z^2}+\frac{y^3}{x^2+z^2}+\frac{z^3}{x^2+y^2}\geq\frac{z^3}{y^2+z^2}+\frac{x^3}{x^2+z^2}+\frac{y^3}{x^2+y^2}$$

$$\frac{x^3}{y^2+z^2}+\frac{y^3}{x^2+z^2}+\frac{z^3}{x^2+y^2}\geq\frac{1}{2}\left(\frac{y^3+z^3}{y^2+z^2}+\frac{x^3+z^3}{x^2+z^2}+\frac{x^3+y^3}{x^2+y^2}\right)$$

What’s more, by the rearrangement inequality we have:

$$x^3+y^3\geq xy^2+x^2y$$

$$2x^3+2y^3\geq(x^2+y^2)(x+y)$$

$$\frac{x^3+y^3}{x^2+y^2}\geq\frac{x+y}{2}$$

Applying it to the previous inequality we obtain:

$$\frac{x^3}{y^2+z^2}+\frac{y^3}{x^2+z^2}+\frac{z^3}{x^2+y^2}\geq\frac{1}{2}\left(\frac{y+z}{2}+\frac{x+z}{2}+\frac{x+y}{2}\right)$$

Which is thesis.



# <lo-sample/> WW.BW.2013.A11

Prove that for positive $a, b, c$ and $l>m$

$$\frac{a^{3l}+a^{3m}+1}{a^l+b^{l-m}a^m+b^l}+\frac{b^{3l}+b^{3m}+1}{b^l+c^{l-m}b^m+c^l}+\frac{c^{3l}+c^{3m}+1}{c^l+a^{l-m}c^m+a^l}\geq a^m+b^m+c^m.$$

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Observe that Cauchy–Schwarz inequality can be written in the form

$$\frac{x}{a}+\frac{y}{b}+\frac{z}{c}\geq \frac{(\sqrt{x}+\sqrt{y}+\sqrt{z})^2}{a+b+c}.$$

All sums in the following inequalities are cyclic

$$\begin{aligned}
\sum\frac{a^{3l}+a^{3m}+1}{a^l+b^{l-m}a^m+b^l}
&\geq \sum\frac{3a^{l+m}}{a^l+b^{l-m}a^m+b^l}
&&\text{/AM-GM in the numerators/}\\
&=3\sum\frac{a^{2l}}{a^{l-m}a^l+b^{l-m}a^l+b^la^{l-m}}\geq
&&\text{/cancel by }a^{m-l}\text{/}\\
&\geq 3\frac{(a^l+b^l+c^l)^2}{(a^{l-m}+b^{l-m}+c^{l-m})(a^l+b^l+c^l)}=
&&\text{/Cauchy–Schwarz for the whole sum/}\\
&=3\frac{a^l+b^l+c^l}{a^{l-m}+b^{l-m}+c^{l-m}}\geq a^m+b^m+c^m.
&&\text{/Chebyshev’s sum inequality/}
\end{aligned}$$



# <lo-sample/> WW.BW.2013.A12

A set $a_1 \geq a_2 \geq \cdots \geq a_{100n}$ of positive numbers has the following property. For any subset of $2n+1$ numbers, the sum of $n$ maximal numbers in this subset is greater than the sum of the remaining $n+1$ numbers. Prove that

$$(n+1)(a_1+a_2+\cdots+a_n)>a_{n+1}+a_{n+2}+\cdots+a_{100n}.$$

<small>

* domain:Alg
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us sum up all the inequalities for each subset of consecutive $(2n+1)$ numbers in our set:

$$\begin{aligned}
a_1+a_2+\cdots+a_n &\geq a_{n+1}+a_{n+2}+\cdots+a_{2n+1},\\
a_2+a_3+\cdots+a_{n+1} &\geq a_{n+2}+a_{n+3}+\cdots+a_{2n+2},\\
&\ldots\ldots\ldots\ldots\\
a_{n+1}+a_{n+2}+\cdots+a_{2n} &\geq a_{2n+1}+a_{2n+2}+\cdots+a_{3n+1},\\
&\ldots\ldots\ldots\ldots
\end{aligned}$$

We obtain the following inequality

$$\begin{aligned}
a_1+2a_2+3a_3+\cdots+na_n+(n-1)a_{n+1}+(n-2)a_{n+2}+\cdots+1\cdot a_{2n-1}+0\cdot a_{2n} &\geq\\
&\geq a_{2n+1}+a_{2n+2}+\ldots
\end{aligned}$$

(the last $2n$ summands in the right hand side have non trivial multiplicities from $1$ to $n$, but we may replace these multiplicities by $1$’s). Now it remains to add to this inequality the following $n$ trivial inequalities

$$\begin{aligned}
n(a_1-a_{n+1})&\geq 0,\\
(n-1)(a_2-a_{n+2})&\geq 0,\\
&\ldots\ldots\ldots\\
1\cdot(a_n-a_{2n})&\geq 0.
\end{aligned}$$



# <lo-sample/> WW.BW.2013.A13

Prove the inequality

$$\frac{a}{a+\sqrt{(a+b)(a+c)}}+\frac{b}{b+\sqrt{(b+c)(b+a)}}+\frac{c}{c+\sqrt{(c+a)(c+b)}}\leq 1,$$

in which $a$, $b$ and $c$ are assumed to be positive numbers.

<small>

* domain:Alg
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

From the Cauchy–Schwarz’ Inequality follows

$$
\sqrt{(x+y)(z+x)}\geq \sqrt{xz}+\sqrt{yx},
$$

from which

$$
\begin{aligned}
\frac{a}{a+\sqrt{(a+b)(a+c)}}+\frac{b}{b+\sqrt{(b+c)(b+a)}}+\frac{c}{c+\sqrt{(c+a)(c+b)}}&\leq\\
\leq\frac{a}{a+\sqrt{ab}+\sqrt{ac}}+\frac{b}{b+\sqrt{bc}+\sqrt{ba}}+\frac{c}{c+\sqrt{ca}+\sqrt{cb}}&=\\
=\frac{\sqrt a}{\sqrt a+\sqrt b+\sqrt c}+\frac{\sqrt b}{\sqrt b+\sqrt c+\sqrt a}+\frac{\sqrt c}{\sqrt c+\sqrt a+\sqrt b}&=1.
\end{aligned}
$$



# <lo-sample/> WW.BW.2013.C1

In a one man game there are $n$ boxes numbered $1,2,3,\ldots,n$. In the beginning there are $21k$ balls in box $k$, $k=1,2,3,\ldots,n$. In each turn you take two balls from box $k$, put one of the balls in box $k-1$, and throw the last ball away, $1<k\leq n$. For which $n$ is it possible to get an equal number of balls in each box after a finite number of turns?

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1,2,3,6$

</small>

## Solution-1

It is possible for $n=1,2,3,6$.

A ball in box $i$, $i=1,2,\ldots,n$, is given the value $2^{n-i}$. In the beginning, the sum of the values of all the balls is

$$S_n=21\left(1\cdot 2^{n-1}+2\cdot 2^{n-2}+\cdots+n\cdot 2^{n-n}\right)$$

When two balls are taken from box $i$, $i=2,3,\ldots,n$, and one is added to box $i-1$, then $S_n$ is changed by $-2\cdot 2^{n-i}+2^{n-(i-1)}=0$, i.e. $S_n$ is an invariant.

We prove by induction on $n$ that $S_n=42(2^n-1)-21n$, $n=1,2,3,\ldots$. For $n=1$ it is easy to check that $S_1=42(2^1-1)-21\cdot 1=21$ is true. Assume that $S_n=42(2^n-1)-21n$. Then

$$\begin{aligned}
S_{n+1}&=21\left(1\cdot 2^{n+1-1}+2\cdot 2^{n+1-2}+\cdots+n\cdot 2^{n+1-n}+(n+1)\cdot 2^{n+1-(n+1)}\right)=\\
&=21\left(2(1\cdot 2^{n-1}+2\cdot 2^{n-2}+\cdots+n\cdot 2^{n-n})+n+1\right)=\\
&=2S_n+21(n+1)=\\
&=2\left(42(2^n-1)-21n\right)+21(n+1)=\\
&=42(2^{n+1}-1)-42-42n+21n+21=\\
&=42(2^{n+1}-1)-21(n+1)
\end{aligned}$$

and the induction is done.

If it is possible to get an equal number of balls in each box, then

$$S_n=a(2^{n-1}+2^{n-2}+\cdots+2^0)=a(2^n-1),$$

where $a$ is the number of balls in each box. Hence $2^n-1$ divides $S_n=42(2^n-1)-21n$, and then $2^n-1$ also divides $21n$. If $n>7$, then $2^n-1>21n>0$ which is impossible when $2^n-1$ divides $21n$.

We just have to check $n=1,2,3,4,5,6,7$. If $n=4$, then $2^4-1=15$ does not divide $21\cdot 4$. If $n=5$, then $2^5-1=31$ does not divide $7\cdot 5$, and if $n=7$, then $2^7-1=127$ does not divide $21\cdot 7$.

Now we are left with $n=1,2,3,6$. If $n=1$ there is an equal number of balls in each box from the very beginning.

If $n=2$, it is possible to obtain $28$ balls in each box the following way: Take two balls from box $2$ and put one in box $1$, and repeat this seven times.

If $n=3$, it is possible to obtain $33$ balls in each box the following way: Take two balls from box $3$ and put one in box $2$, and repeat this $15$ times. Take two balls from box $2$ and put one in box $1$, and repeat this $12$ times.

If $n=6$, it is possible to obtain $40$ balls in each box the following way: Take two balls from box $6$ and put one in box $5$, and repeat this $43$ times. Take two balls from box $5$ and put one in box $4$, and repeat this $54$ times. Take two balls from box $4$ and put one in box $3$, and repeat this $49$ times. Take two balls from box $3$ and put one in box $2$, and repeat this $36$ times. Take two balls from box $2$ and put one in box $1$, and repeat this $19$ times.

### Remark

The number $21$ can of course be changed to any other number. The reason $21$ is chosen is that it is the least number that yields several more solutions than the trivial one.



# <lo-sample/> WW.BW.2013.C2

For which positive integers $k$ can the integers $1,2,3,\ldots,(2k)^2$ be arranged as a $2k\times 2k$ table in such a way that all row sums and column sums were of the same parity, opposite to that of $k$?

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For all $k\geq 2$

</small>

## Solution-1

**Answer:** for all $k\geq 2$.

Such an arrangement is impossible for $k=1$. In order to make all row sums and column sums even, both odd numbers should occur in the same row and also in the same column, which is impossible. In the rest, let $0$ and $1$ denote any even and odd number, respectively. For $k=2$, one suitable arrangement is shown below:

$$\begin{array}{cccc}
1&1&1&0\\
1&1&0&1\\
1&0&0&0\\
0&1&0&0
\end{array}$$

We now show how to obtain a suitable arrangement for $k+1$ from any suitable arrangement for $k$. Add $0,1$ to the end of the first $k-1$ rows and add $1,0$ to the end of the following $k+1$ rows. This fills the $2k\times 2$ strip appearing in the right end of the table. Fill the $2\times 2k$ strip below the original part of the table similarly. Let the remaining $2\times 2$ corner be $\begin{array}{cc}0&1\\1&0\end{array}$. Then the parity of the sum of each old row and column is inverted. Each new column or row contains either $k$ or $k+2$ odd numbers, whence the parity of the row and column sums is the opposite to that of $k+1$. Hence the extended table meets the requirements.



# <lo-sample/> WW.BW.2013.C3

There are some lamps in a row. Initially, some of the lamps are on, and the rest are off. We may change the states of the lamps by the following operations:

**(1)** Change the state of the rightmost lamp;

**(2)** Change the states of two consecutive lamps that are either both on or both off.

Is it necessarily possible to use the operations $(1)$ and $(2)$ so that all the lights become off?

<small>

* domain:Comb
* source:Finland
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

The answer is yes. To simplify notations, consider the sequence of lamps as a word on letters $a$ and $b$ (for example, $abb$ means on, off, off). Let $n$ be the number of lamps. We show by induction on $n$ that any word of length $n$ can be transformed into any other word of length $n$ by repeatedly switching the last letter or two equal consecutive letters. After that, the problem is solved: any initial word can be transformed into $bb\ldots b$ (all the lights are off). For $n=1$ or $n=2$ this is trivial, so assume $n\geq 3$. Let $w$ be a word of length $n+1$. By symmetry, we may assume that $w=aw'$ (so $w$ starts with $a$). By the induction hypothesis, $w'$ can be changed to any other word of length $n$. Therefore, we can reach from $w$ any word starting with $a$. Hence we only need to show that words starting with $b$ can be obtained from $w$. Again by the induction assumption, $w'$ can be replaced with $aa\ldots a$ ($n$ times). Then we have the word $aaa\ldots a$ ($n+1$ times), which can be replaced with $bba\ldots a$ ($a$ occurs $n-1$ times). Since the word $ba\ldots a$ has length $n$, it can be replaced with any other word of the same length, so any word starting with $b$ can be obtained from $w$.

### Remark

For small values of $n$ it is easy to see that all the lamps can always be turned off, and that in fact any position can be reached from any other. Therefore, it is natural to guess that the answer is affirmative and to proceed by induction on $n$. It also seems plausible that there is an algorithmic solution to this problem.



# <lo-sample/> WW.BW.2013.C4

Let $k$ and $n$ be two integers satisfying $1\leq k<n$. Consider $kn+1$ rooks placed on a $n\times n$–chessboard. Prove that among them one may find $k+1$ rooks no two of which attack each other.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us first of all consider the case $k=1$. Now $n \geq 2$, there are $n+1$ rooks on an $n \times n$–chessboard, and we are to prove that some pair of them does not attack each other. Observe that the box principle tells us that there has to be some column $C$ containing at least two rooks. As $C$ consists of $n$ cells only, there has to be some rook $y$ that is not in $C$. Evidently $y$ attacks at most one rook from $C$, for which reason there has to be a rook $x$ in $C$ not attacked by $y$. The rooks $x$ and $y$ are as desired and thereby the case $k=1$ is solved.

Let us now prove the statement from the problem by induction on $n$. In the base case, $n=2$, we necessarily have $k=1$, so we already know that the claim holds. Now let some $n \geq 3$ and some $k$ with $n>k \geq 1$ be given and suppose that the claim holds with $n-1$ in place of $n$ and all relevant values of $k$. As the case $k=1$ has been considered already, we may even suppose $n>k>1$. As there are $n$ columns and $kn+1$ rooks, the box principle implies that there exists some column $C$ containing at least $k+1$ rooks. So denoting the number of rooks in $C$ by $r$, we have $k+1 \leq r \leq n$ and consequently $(n-r)(r-k-1) \geq 0$.

Now let the $r$ lines, to which the rooks from $C$ belong, contain $b_1,b_2,\ldots,b_r$ rooks, respectively. Clearly

$$b_1+b_2+\ldots+b_r \leq nk+1,$$

and, as

$$nk+1<nk+n+(n-r)(r-k-1)=r(n+k+1-r),$$

it follows that there has to be some $i \in \{1,2,\ldots,r\}$ satisfying $b_i<n+k+1-r$, i.e. $b_i \leq n+k-r$. This means that there is line $D$ such that

* some rook $x$ belongs to both $C$ and $D$, and
* there are at most $r+(n+k-r)-1=n+k-1$ rooks belonging to $C$ or $D$.

Removing $C$ and $D$ from the chessboard we obtain an $(n-1)\times(n-1)$–board $S$ on which at least $(nk+1)-(n+k-1)=(n-1)(k-1)+1$ rooks have been placed. Applying the induction hypothesis with $n-1$ and $k-1$ to this arrangement we find $k$ rooks $y_1,\ldots,y_k$ on $S$ no two of which attack each other. Now the $k+1$ rooks $x,y_1,\ldots,y_k$ are as desired, the induction is complete, and the problem solved.

### Remark

Adding some obvious cases, one could also put the slightly weaker assumption $n \geq k \geq 0$ into the statement of the problem. This would allow to shorten the first paragraph of the above solution to saying: note that the case $k=0$ is trivial.


## Solution-2

For $i \in \{0,1,\ldots,k+1\}$ we let $(\boxplus)_i$ be the following statement: “There are $i$ distinct column $C_1,\ldots,C_i$ of the chessboard such that if $1 \leq j \leq i$, then $C_j$ contains at least $k+2-j$ rooks.”

Since $(\boxplus)_0$ is vacuously true, there has to be a largest $i$ with $0 \leq i \leq k+1$ for which $(\boxplus)_i$ holds. Let us assume for a moment that $i < k+1$. Note that each of the the $i$ columns $C_1,\ldots,C_i$ witnessing $(\boxplus_i)$ contains at most $n$ rooks. Moreover, each of the remaining $n-i$ columns contains at most $k-i$ rooks, for otherwise one of them could play the rôle of $C_{i+1}$ and thus give $(\boxplus)_{i+1}$, contrary to the maximality of $i$. These considerations show that there are at most $in+(n-i)(k-i)=nk-i(k-i)\leq nk<nk+1$ rooks on the chessboard, which is a contradiction. We have thereby proved that $i=k+1$, i.e. that $(\boxplus)_{k+1}$ holds. Let the columns $C_1,\ldots,C_{k+1}$ exemplify this.

Next, for each $i\in\{0,1,\ldots,k+1\}$ we let $(*)_i$ denote the following statement: “One can select for each $j$ with $k+2-i\leq j\leq k+1$ some rook $x_j$ from $C_j$ such that no two of the chosen rooks attack each other.” Again, $(*)_0$ holds vacuously, so there is a largest $i$ with $0\leq i\leq k+1$ for which $(*)_i$ holds. For the sake of a contradiction we assume $i<k+1$. Let the rooks $x_{k+2-i},\ldots,x_{k+1}$ be as described in $(*)_i$. Plainly they occupy $i$ rows, and, as the column $C_{k+1-i}$ has been chosen so as to contain at least $i+1$ rooks, there is a rook $x_{k+1-i}$ belonging to it but not to any of those rows. Now the rooks $x_{k+1-i},\ldots,x_{k+1}$ witness the truth of $(*)_{i+1}$, which contradicts the supposed maximality of $i$. This proves $i=k+1$, and thereby that $(*)_{k+1}$ holds, which in turn solves the problem.

### Remark

The number $kn+1$ appearing in the statement of the problem is optimal, i.e. one can place $kn$ rooks on an $n\times n$–chessboard in such a way that among any $k+1$ of them there are two that attack each other. E.g. one may place the rooks in all cells of the first $k$ rows.



# <lo-sample/> WW.BW.2013.C5

A capitalist returns from a business trip and brings $n$ gifts for his $n$ children. For $i\in\{1,2,\ldots,n\}$, his $i$–th oldest child considers $x_i$ of these items to be desirable. Assume that the numbers $x_1,\ldots,x_n$ are positive and satisfy

$$\frac{1}{x_1}+\ldots+\frac{1}{x_n}\leq 1.$$

Prove that the children may distribute the gifts among themselves in such a way that each child receives a gift that it likes.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Evidently the age of the children is immaterial, so we may suppose

$$1\leq x_1\leq x_2\leq \ldots\leq x_n.$$

Let us now consider the following procedure. First the oldest child chooses its favourite present and keeps it, then the second oldest child chooses its favourite remaining present, and so it goes on until either the presents are distributed in the expected way or some unlucky child is forced to take a present it does not like.

Let us assume, for the sake of a contradiction, that the latter happens, say to the $k$–th oldest child, where $1\leq k\leq n$. Since the oldest child likes at least one of the items their father brought, we must have $k\geq 2$. Moreover, at the moment the $k$–th child is to make its decision, only $k-1$ items are gone so far, which means that $x_k\leq k-1$.

For this reason, we have

$$\frac{1}{x_1}+\ldots+\frac{1}{x_k}\geq \underbrace{\frac{1}{k-1}+\ldots+\frac{1}{k-1}}_{k}=\frac{k}{k-1}>1,$$

contrary to our assumption. This proves that the procedure considered above always leads to a distribution of the presents to the children of the desired kind, whereby the problem is solved.



# <lo-sample/> WW.BW.2013.C6

Players $A$ and $B$ play a game: given a positive integer $n$, one has to choose a divisor $m$ of $n$ which is greater than $1$ and smaller than $n$ and replace $n$ with $n-m$. Player $A$ makes the first move, players move alternately. The player who can’t make a move loses the game. For which starting positive number $n$ player $B$ has a winning strategy?

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All odd $n$ and $n=2\cdot 4^k$, where $k$ is a non-negative integer

</small>

## Solution-1

Firstly note that for given $n$ exactly one player has a winning strategy. We’ll show by induction that $B$ has a winning strategy if $n$ is odd.

First step of induction is clear. Assume $n$ is odd and $B$ has a winning strategy for all odd integers smaller than $n$. If player $A$ can’t make a move, $B$ wins. In other case, $A$ chooses a divisor $m$. Note that $m\mid n-m$ and $m<n-m$, because $m\leq \frac{n}{3}$ as $n$ is odd. Therefore $B$ may choose $m$ (in particular can make a move) and pass a number $n-2m$ to player $A$. The number is odd and smaller than $n$, so the thesis is correct by induction.

Now, let $n$ be even, but not a power of $2$. In that case $n$ has an odd divisor greater than one. Player $A$ may choose an odd divisor and pass an odd integer to player $B$. Then we have a situation where $B$ starts with an odd integer, so $A$ has a winning strategy.

Consider now $n=2^k$ for positive integer $k$. Once again we’ll prove it by induction. Thesis: for odd $k$ player $B$ has a winning strategy and for even $k$ player $A$ has a winning strategy. Base: for $k=1$ player $B$ has a winning strategy as $A$ can’t make the first move. For $k=2$ player $A$ may win, passing $2$ to player $B$. The step of induction is split to two parts:

* Assume $A$ has a winning strategy for $2^k$, then player $B$ has one for $2^{k+1}$. Let $n=2^{k+1}$. Player $A$ has to choose a divisor $2^l$ for $1\leq l\leq k$. If he chooses $2^k$, he passes $n-2^k=2^k$ to player $B$. By induction player $B$ has a winning strategy. If $A$ chooses smaller divisor, passes an even integer, which is not a power of $2$ as $2^k<n-2^l<n=2^{k+1}$. We have already proved that starting player (in that case $B$) has a winning strategy for such number.

* Assume $B$ has a winning strategy for $2^k$, then player $A$ has one for $2^{k+1}$. Let $n=2^{k+1}$. It is sufficient for player $A$ to choose a divisor $2^k$, then he passes number $2^k$ to $B$. By induction second player (in this case $A$) has a winning strategy.

To sum up: player $B$ has a winning strategy for odd $n$ and for $n=2\cdot 4^k$ for non-negative integer $k$.



# <lo-sample/> WW.BW.2013.C7

There are $n$ rooms in a sauna, each has unlimited capacity. At one time a room may be attended by people of the same gender (males or females). What’s more, males want to share a room only with males that they don’t know and females want to share a room only with females that they know. What’s the biggest number $k$ such that any $k$ couples can visit the sauna at the same time, knowing that two males know each other if and only if their wives know each other?

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=n-1$

</small>

## Solution-1

First we’ll show it by induction that it is possible for $n-1$ pairs to visit the sauna at the same time. Base of induction is clear.

Assume that $n-2$ pairs may be placed in $n-1$ rooms. Take additional pair. Let $k$ be the number of pairs that they know and $m$ be the number of rooms taken by males.

If $m>k$, there is a room with males that aren’t known by the additional guy. Then he may enter the room and his wife may enter an empty room ($n$-th room).

If $m\leq k$ we have $n-2-k<n-1-m$. There are $n-2-k$ females that the additional woman doesn’t know and $n-1-m$ rooms taken by females (or empty). It means, that there is a room taken only by females (maybe $0$) that the additional woman know, so she may join them. The additional man may enter the $n$-th room.

Now we only have to show that it is the biggest number. For $n$ pairs that don’t know each other, men need to be placed in different rooms, so they need $n$ rooms. Then there is no place for women.



# <lo-sample/> WW.BW.2013.C8

The degree of each vertex in a graph $G$ does not exceed $100$. We remove edges of this graph. In one step we can remove an arbitrary set of edges without common endpoints which is *maximal* (in a sense that if we add to this set any of remaining edges, then there will appear two edges with common endpoint). Prove that all the edges will be removed after at most $199$ steps.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It follows from the fact that for any edge $AB$, if it has not been removed yet, the operation decreases the sum of degrees $d(A)+d(B)$ by at least $1$.



# <lo-sample/> WW.BW.2013.C9

The set of vertices of the graph $G$ is a set of $2014$ points in general position on the plane. The segment $AB$ is an edge of the graph iff each of the two (open) half-planes of line $AB$ contains $1006$ points. Prove that $G$ does not contain a Hamiltionian path (i.e. a path that passes through every vertex exactly once).

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Each vertex of the convex hull has degree $1$ in the graph $G$. (When we rotate the line that passes through such point the numbers of other points in the half-planes change monotonically.) The convex hull contains at least $3$ vertices, so $G$ has at least three “leaves”. Therefore there is no Hamiltonian path in it.



# <lo-sample/> WW.BW.2013.C10

Does there exist a figure on the squared plane that can be split onto dominoes by exactly $17$ ways?

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

**Answer:** yes, this figure exists. It is shown on the picture.

![](WW.BW.2013.C10A.png)

If cell $A$ belongs to the horizontal domino, then we have the following forced picture.

![](WW.BW.2013.C10B.png)

Each of the $3 \times 2$ boxes can be split on dominoes by $3$ ways, so we have here $9$ ways. If cell $A$ belongs to vertical domino, then we have the following forced picture.

![](WW.BW.2013.C10C.png)

Each of the $2 \times 2$ boxes can be split on dominoes by $2$ ways, so we have here $8$ ways.



# <lo-sample/> WW.BW.2013.C11

Let $B_n$ be a number of ways to partition a $n$-element set onto non-empty parts. For example, $B_3=5$ because we have the following partitions of the $3$-element set $\{a,b,c\}$:

$$\{a,b,c\};\qquad \{a\},\{b,c\};\qquad \{a,c\},\{b\};\qquad \{a,b\},\{c\};\qquad \{a\},\{b\},\{c\}.$$

Prove that for every positive integer $m$ and prime number $p$,

$$B_{p^m}\equiv m+1\pmod p.$$

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $R_m$ be a set of residues modulo $p^m$. For each residue $y\in R_m$ define a shift of the set $R_m$ by the rule $f_y(x)=(x+y)\bmod p^m$. If $A\subset R_m$ we denote by $f_y(A)$ the set we get by applying $f_y$ element-wise to $A$. If $P=(P_1,P_2,\ldots,P_k)$ is a partition, then we denote by $f_y(P)$ the partition $(f_y(P_1),f_y(P_2),\ldots,f_y(P_k))$. We call a partition *fixed* under this action if $f_y(P)=P$ for each $y$. The problem statement follows from $2$ facts:

1) If for some partition $P$ and for some $a$ we have $f_a(P)\ne P$, then the number of different partitions of the form $f_y(P)$ is a power of $p$.

2) If for some partition $P$ and for all $a$ we have $f_a(P)=P$, then $P$ is a partition for which there exists $j$ such that every subset of $P$ consists of (all) elements which are congruent to each other modulo $p^{m-j}$.

It follows from 1) that the number of fixed partitions is equivalent to $B_{p^m}$ modulo $p$. It follows from 2) that the number of fixed partitions equals $m+1$.

*Proof of 1)* Let $f_{a_1}(P),\ldots,f_{a_k}(P)$ be the maximal collection of pairwise different partitions, denote the set $\{a_1,\ldots,a_k\}$ by $O$; and let $S=\{s\in R_m\mid f_s(P)=P\}$. Then it is easy to see that $R_m$ is a direct sum of $S$ and $O$. Hence, $|O|$ is a power of $p$.

*Proof of 2)* Suppose you have some fixed partition $P$ with elements $a$ and $b$ inside subsets $A$ and $B$ (respectively). Then clearly $f_{b-a}(a)=b$, and since $P$ is fixed this means $f_{b-a}(A)=B$. Hence for a fixed partition $P$, all subsets of $P$ must be the same size, and therefore some power of $p$.

Suppose to the contrary that we have a fixed partition $P$ with elements $a$, $b$ in the same $p^j$-element subset $A$ which satisfy $a\not\equiv b\pmod{p^{m-j}}$. Now $f_{b-a}(a)=b$, and so $A$ is permuted by the action of $f_{b-a}$. Hence for any integer $r$, the $r$-fold composition of the map $f_{b-a}$, namely, the map $f_{r(b-a)}$, again takes $a$ to some element of $A$. Now clearly $f_{r(b-a)}(a)\equiv f_{s(b-a)}(a)\pmod{p^m}$ if and only if

$$a+r(b-a)\equiv a+s(b-a)\pmod{p^m}.$$

Since $a\not\equiv b\pmod{p^{m-j}}$, however, this congruence forces $r-s\equiv 0\pmod{p^{j+1}}$. Hence for $r$ between $1$ and $p^{j+1}$, the elements $f_{r(b-a)}(a)$ are distinct elements of $A$. It follows that $|A|>p^j$, a contradiction.



# <lo-sample/> WW.BW.2013.C12

A cube $10\times 10\times 10$ is splitted onto $1000$ unit cubes. The $5\times 5\times 5$ sub-cube in the corner of the big cube is colored black, all other small cubes are white. In one operation we can change colors of each of $10$ cubes, whose centers lay on a line which is parallel to one of eges of the big cube. Prove that after applying any number of operations, the number of black cubes will never be less than $125$.

<small>

* domain:Comb
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Choose an arbitrary unit black cube and construct its $8$ images under reflections with respect to planes that pass through the center of big cube parallel to one of the faces of the big cube. Thus we represent the big cube as a union of $125$ sets, each consists of $8$ cubes. It is evident that each of these sets will always contain at least one black cube.



# <lo-sample/> WW.BW.2013.C13

Livia has a deck of $n$ cards. She proceeds to discard the cards of the deck according to the following pattern: In each consecutive round, she will remove the cards numbered $1, 2, 4, 6, 8, \ldots$ (i.e., the card numbered $1$ and all the cards with an even number), to produce a thinner deck. This procedure is then repeated ad infinitum. How many such rounds are required to reduce the deck to nil?

<small>

* domain:Comb
* source:Sweden
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\lfloor\log_2(n+1)\rfloor$

</small>

## Solution-1

Denote the number of rounds required by $r(n)$. We claim that $r(n)=\lfloor\log_2(n+1)\rfloor$. In other words, if

$$2^m \leq n+1 < 2^{m+1},$$

then $r(n)=m$. This is evidently true when $n=0$. We proceed by induction.
Consider an $n>0$, for which $2^m \leq n+1 < 2^{m+1}$.

* If $n$ is odd, then the first round reduces the number of cards to $n'=\frac{n-1}{2}$. Since

  $$2^{m-1} \leq n'+1=\frac{n+1}{2}<2^m,$$

  we have $r(n')=m-1$ by induction, and therefore $r(n)=r(n')+1=m$.

* If $n$ is even, then the first round reduces the number of cards to $n'=\frac{n}{2}-1$. We have

  $$n'+1=\frac{n}{2}<\frac{2^{m+1}-1}{2}<2^m,$$

  and also, since in this case actually $2^m \leq n$,

  $$n'+1=\frac{n}{2}\geq 2^{m-1}.$$

  Therefore, by induction, $r(n')=m-1$, and hence $r(n)=r(n')+1=m$.



# <lo-sample/> WW.BW.2013.C14

Prove that there are at least $2013$ different values of $m$, such that $m \times m$ square grid can be cut along grid lines into pieces $D_1,D_2,\ldots,D_n$, such that $D_i$ consists of exactly $i$ cells.

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The sum of areas of $D_1,\ldots,D_n$ should be a perfect square:

$$1+2+\cdots+n=m^2\Rightarrow \tag{1}$$

$$\frac{n(n+1)}{2}=m^2\Rightarrow$$

$$(2n+1)^2=8m^2+1$$

If we denote $x=2n+1$ and $y=2m$ then we have to find $2013$ solutions to the equation $x^2=2y^2+1$ such that $x$ is odd and $y$ is even. In fact, there are infinitely many. The first one $x_1=3,y_1=2$ is easy to find, others can be obtained with the recurrence relation:

$$\begin{cases}
x_{i+1}=3x_i+4y_i\\
y_{i+1}=2x_i+3y_i
\end{cases}$$

It is easy to check that it works:

$$\begin{aligned}
x_i^2&=2y_i^2+1\Leftrightarrow\\
9x_i^2+24x_iy_i+16y_i^2&=8x_i^2+24x_iy_i+18y_i^2+1\Leftrightarrow\\
(4x_i+3y_i)^2&=2(3x_i+2y_i)^2+1\Leftrightarrow\\
x_{i+1}^2&=2y_{i+1}^2+1
\end{aligned}$$

If the relation $(1)$ is satisfied, then to finish the solution we have to show how to cut the square into $n$ pieces $D_1,\ldots,D_n$. This can be done in many ways, for example, moving ”like a snake”through the rows of the square and cutting off one cell for $D_1$, two cells for $D_2$, e.t.c. (see Fig. $2$), it is evident that all pieces will be connected.

![](WW.BW.2013.C14A.png)

Figure 2



# <lo-sample/> WW.BW.2013.C15

In two endpoints of the main diagonal of the cube numbers $0$ and $2013$ are written, remaining $6$ vertices of the cube contain real numbers $x_1,\ldots,x_6$. On each edge of the cube the difference between the numbers at its endpoints is written, $S$ is the sum of squares of the numbers written on the edges. For which numbers $x_1,\ldots,x_6$ the value of $S$ is minimal?

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\frac{2\cdot 2013}{5}$ in the three vertices adjacent to $0$, $\frac{3\cdot 2013}{5}$ in the three vertices adjacent to $2013$

</small>

## Solution-1

**Answer:**

$$\{x_1,\ldots,x_6\}=\left\{\frac{2\cdot2013}{5},\frac{2\cdot2013}{5},\frac{2\cdot2013}{5},\frac{3\cdot2013}{5},\frac{3\cdot2013}{5},\frac{3\cdot2013}{5}\right\}$$

The function

$$(x-a)^2+(x-b)^2+(x-c)^2$$

attains its minimum when $x=\frac{a+b+c}{3}$. Let’s call the vertices of the cube adjacent, if they are connected with an edge. If $S$ is minimal then numbers $x_1\ldots,x_6$ are such that any of them is the arithmetic mean of the numbers written on adjacent vertices (otherwise, $S$ can be made smaller). This gives us $6$ equalities:

$$\left\{\begin{aligned}
x_1&=\frac{x_4+x_5}{3}\\
x_2&=\frac{x_4+x_6}{3}\\
x_3&=\frac{x_5+x_6}{3}\\
x_4&=\frac{x_1+x_2+2013}{3}\\
x_5&=\frac{x_1+x_3+2013}{3}\\
x_6&=\frac{x_2+x_3+2013}{3}
\end{aligned}\right.$$

Here $x_1,x_2,x_3$ are written on vertices that are adjacent to the vertex that contains $0$. By solving this system we get the answer.

![](WW.BW.2013.C15A.png)


## Solution-2

$$\begin{aligned}
S ={} &(x_1^2+x_2^2+x_3^2+(x_4-x_1)^2+(x_4-x_2)^2+(x_5-x_1)^2+(x_5-x_3)^2+\\
&(x_6-x_2)^2+(x_6-x_3)^2+(2013-x_4)^2+(2013-x_5)^2+(2013-x_6)^2=\\
={}&\left(\frac12x_1^2+(x_4-x_1)^2+\frac12(2013-x_4)^2\right)
+\left(\frac12x_1^2+(x_5-x_1)^2+\frac12(2013-x_5)^2\right)+\\
&+\left(\frac12x_2^2+(x_4-x_2)^2+\frac12(2013-x_4)^2\right)
+\left(\frac12x_2^2+(x_6-x_2)^2+\frac12(2013-x_6)^2\right)+\\
&+\left(\frac12x_3^2+(x_5-x_3)^2+\frac12(2013-x_5)^2\right)
+\left(\frac12x_3^2+(x_6-x_3)^2+\frac12(2013-x_6)^2\right)
\end{aligned}$$

Consider the expression

$$\begin{aligned}
S_1&=\left(\frac12x_1^2+(x_4-x_1)^2+\frac12(2013-x_4)^2\right)=\\
&=\left(\frac{x_1}{2}\right)^2+\left(\frac{x_1}{2}\right)^2+(x_4-x_1)^2+\left(\frac{2013-x_4}{2}\right)^2+\left(\frac{2013-x_4}{2}\right)^2
\end{aligned}$$

and note that

$$\left(\frac{x_1}{2}\right)+\left(\frac{x_1}{2}\right)+(x_4-x_1)+\left(\frac{2013-x_4}{2}\right)+\left(\frac{2013-x_4}{2}\right)=2013$$

If the sum of $5$ numbers is fixed, then the sum of their squares is minimal if all of them are equal. It follows that:

$$\frac{x_1}{2}=x_4-x_1=\frac{2013-x_4}{2}$$

from where we get $x_1=2\cdot 2013/5$ and $x_4=3\cdot 2013/5$. Values for $x_2,x_3,x_5,x_6$ can be obtained similarly.



# <lo-sample/> WW.BW.2013.C16

A game is played on a regular triangle which is split into $n^2$ equal smaller regular triangles by lines that are parallel to one of the sides of the triangle. Denote a ”line of triangles” to be all triangles that are placed between two adjacent parallel lines that forms the grid.

In the beginning of the game all triangles are white. At each move one line of triangles that contains at least one white triangle is colored black. Situation with $n=6$ after possible $4$ moves is shown in Figure 1. The game ends when all triangles are colored black. Find the smallest and largest possible number of moves in the game.

![](WW.BW.2013.C16.png)

Figure 1

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:The smallest number is $n$, the largest number is $3n-2$

</small>

## Solution-1

**Answer:** The smallest possible number of moves is $n$ and the largest possible number of moves is $3n-2$.

If all the moves are done with lines parallel to one side of the triangle, then the game will end after $n$ moves. Let’s show that the number of moves cannot be smaller. There will be a move that colors the corner triangle, we can assume that this move is done, coloring all the bottom line of the triangle (it can only increase the number of black squares). Move order is irrelevant, if we do this move as the first move then in remaining $(n-1)$ moves we have to color black $(n-1)^2$ triangle.

Now lets show that the game can last $3n-2$ moves. If $n=1$ then it is evident. Assume that we have proved it for $n=k$. For $n=k+1$ we start the game with three moves A, B and C coloring two rightmost corners and the rightmost line. We have used $3$ moves and reduced the field to the situation when $n=k$ (Fig. 4).

![](WW.BW.2013.C16A.png)

Figure 4 At last we show that there cannot be more than $3n-2$ moves. If all $n$ lines parallel to one side of the triangle is colored then the game ends. Therefore the number of moves made before the last move cannot be larger than $3(n-1)$ what gives the total number of moves not larger than $3n-2$.



# <lo-sample/> WW.BW.2013.G1

In an acute triangle $ABC$ with $AC > AB$ let $D$ be the projection of $A$ on $BC$, let $E$ and $F$ be the projections of $D$ on $AB$ and $AC$ and let $G$ and $H$ be the second intersections of the line $AD$ with $EF$ and the circumcircle of triangle $ABC$. Prove

$$AG \cdot AH = AD^2.$$

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G1A.png)

From similar right triangles we get

$$\frac{BE}{AE}=\frac{\frac{BD}{AD}ED}{\frac{AD}{BD}ED}=\left(\frac{BD}{AD}\right)^2$$

and analogously

$$\frac{CF}{AF}=\left(\frac{CD}{AD}\right)^2.$$

Now, because $AC>AB$, the lines $BC$ and $EF$ intesect in a point $X$ on the extension of segment $BC$ beyond $B$. Menelaos’ theorem gives

$$BX\frac{CF}{AF}=CX\frac{BE}{AE},\quad CX\frac{DG}{AG}=DX\frac{CF}{AF},\quad DX\frac{BE}{AE}=BX\frac{DG}{AG}.$$

Adding these relations and rearranging terms we arrive at

$$BC\frac{DG}{AG}=BD\frac{CF}{AF}+CD\frac{BE}{AE}=BC\frac{BD\cdot CD}{AD^2}=BC\frac{AD\cdot HD}{AD^2}=BC\frac{HD}{AD},$$

whence

$$\frac{DG}{AG}=\frac{HD}{AD}.$$

Hence follows

$$\frac{AD}{AG}=\frac{AG+DG}{AG}=\frac{AD+HD}{AD}=\frac{AH}{AD},$$

which is equivalent to the problem’s assertion.


## Solution-2

![](WW.BW.2013.G1B.png)

Inversion in the circle with centre $A$ and radius $AD$ maps the line $BC$ and the circle with diameter $AD$, passing through $E$ and $F$, therefore $B$ and $E$ and $C$ and $F$, therefore the circumcircle and the line $EF$ and therefore $H$ and $G$ onto one another. Hence the assertion follows.



# <lo-sample/> WW.BW.2013.G2

Three line segments, all of length $1$, form a connected figure on the plane. Any point that is common to two of these line segments is an endpoint of both segments. Find the maximum area of the convex hull of the figure.

<small>

* domain:Geom
* source:Estonia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\frac{3\sqrt3}{4}$

</small>

## Solution-1

**Answer:** $\frac{3}{4}\sqrt{3}$.

Clearly all vertices of the convex hull are some endpoints of the line segments. As the figure is connected, there are at most $4$ different locations of the endpoints of line segments. Hence the convex hull is either a quadrilateral or a triangle. We can assume that there are exactly $4$ different locations of the endpoints of the line segments, as having only $3$ meeting points would imply that the convex hull is an equilateral triangle with side length $1$ whose area $S=\frac{1}{4}\sqrt{3}$ is clearly not the maximum.

Therefore, if the convex hull is a triangle then one of the endpoints of the line segments lies inside the triangle. We have the following three cases:

* If all line segments meet inside the triangle then the convex hull consists of three triangles, each of which has two side lengths equal to $1$. Let the angles between the line segments be $\alpha$, $\beta$, $\gamma$. As $\alpha$, $\beta$, $\gamma$ are all less than $180^\circ$, we obtain

  $$S=\frac{1}{2}(\sin\alpha+\sin\beta+\sin\gamma)\leq\frac{3}{2}\sin\frac{\alpha+\beta+\gamma}{3}=\frac{3}{2}\sin120^\circ=\frac{3}{4}\sqrt{3}$$

  by Jensen’s inequality. The bound $\frac{3}{4}\sqrt{3}$ is achieved when all angles between the line segments are $120^\circ$.

* If exactly two lines meet inside the triangle then the convex hull is a triangle with one side length equal to $1$ and one more side length less than $2$ by triangle inequality. Hence $S<\frac{1}{2}\cdot2=1<\frac{3}{4}\sqrt{3}$.

* If exactly one line segment ends inside the triangle then the triangle has two sides of length $1$, whence $S\leq\frac{1}{2}<\frac{3}{4}\sqrt{3}$.

If the convex hull is a quadrilateral, all line segments end at some vertex of the quadrilateral. We have the following two cases:

* If a line segment coincides with a diagonal of the quadrilateral then other two line segments must coincide with sides of the quadrilateral. So the convex hull consists of two triangles which both have two sides of length $1$. Hence $S\leq2\cdot\frac{1}{2}=1<\frac{3}{4}\sqrt{3}$.

* If no line segment coincides with any diagonal then the line segments form $3$ consecutive sides of the convex hull. Let the broken line formed by the line segments be $ABCD$. Consider two subcases:

  * If $\angle ABC+\angle BCD\leq180^\circ$ then, assuming w.l.o.g. that $\angle ABC\geq\angle BCD$, point $D$ lies either inside or on the boundary of the rhomboid $ABCB'$ with side length $1$. Hence $S\leq1<\frac{3}{4}\sqrt{3}$.

  * If $\angle ABC+\angle BCD>180^\circ$ then rays $AB$ and $DC$ meet at some point $E$. Let $\beta=\angle EBC$, $\gamma=\angle BCE$ and $\alpha=\angle CEB$. Then $|EB|=\frac{\sin\gamma}{\sin\alpha}$ and $|EC|=\frac{\sin\beta}{\sin\alpha}$ by the law of sines in triangle $EBC$, and we obtain

    $$\begin{aligned}
    S&=\frac{1}{2}(|EA|\cdot|ED|-|EB|\cdot|EC|)\sin\alpha\\
    &=\frac{1}{2}(|EB|+|EC|+1)\sin\alpha\\
    &=\frac{1}{2}(\sin\alpha+\sin\beta+\sin\gamma)\\
    &\leq\frac{3}{2}\sin\frac{\alpha+\beta+\gamma}{3}=\frac{3}{2}\sin60^\circ=\frac{3}{4}\sqrt{3}
    \end{aligned}$$

    by Jensen’s inequality.

Consequently, the maximum area of the convex hull is $\frac{3}{4}\sqrt{3}$.



# <lo-sample/> WW.BW.2013.G3

A triangle $ABC$ satisfies $AB < AC$. Let $I$ be the center of the excircle tangent to the side $AC$. Point $P$ lies inside of the angle $BAC$, but outside of the triangle $ABC$ and satisfies $\angle CPB = \angle PBA + \angle ACP$. Prove that $AP \leq AI$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G3A.png)

Let $D$ be the middle of the arc $BC$, that contains point $A$, of the circumcircle of the triangle $ABC$. Then point $D$ lies on the segment $AI$. Note that points $B,A,D,C$ lie on the circumcircle of the triangle $ABC$ in that order as $AB < AC$. Then note, that the equation $DB = DC = DI$ holds. The first equation is clear, the second follows from:

$$\angle DCI = \frac{1}{2}\angle ACB + 90^\circ - \angle DCB = 90^\circ - \frac{1}{2}\angle ABC = 90^\circ - \frac{1}{2}\angle CDI;$$

$$\angle DIC = 180^\circ - \angle CDI - \angle DCI = 90^\circ - \frac{1}{2}\angle CDI = \angle DCI.$$

Let $o_1$ be the circle of the center $D$ and radius $DI$ and $o_2$ be the circle of the center $A$ and radius $AI$. From the equality given in the problem it follows that point $P$ lies on the circle $o_1$. Circles $o_1$ and $o_2$ are tangent, the first one lies inside of the second one. In particular, point $P$ lies inside of the circle $o_2$, so $AP \leq AI$.



# <lo-sample/> WW.BW.2013.G4

Trapezoid $ABCD$ of bases $AB$ and $CD$ is such that the circumcircle of the triangle $BCD$ intersects line $AD$ in a point $E$ which is distinct from $A$ and $D$. Prove that the circumcircle of the triangle $ABE$ is tangent to the line $BC$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G4A.png)

If point $E$ lies on the segment $AD$ it is sufficient to prove $\angle CBE = \angle BAE$. It is true, since both angles are equal to $180^\circ - \angle ADC$. If point $D$ lies on the segment $AE$ we have $\angle CBE = \angle CDE = \angle BAE$, which proves the thesis. In the end, if point $A$ lies on the segment $DE$ we have $180^\circ - \angle CBE = \angle CDE = \angle BAE$.


## Solution-2

By $\angle$ denote a directed angle modulo $\pi$. Since $ABCD$ is a trapezoid, $\angle BAE = \angle CDE$, and since $BCDE$ is cyclic, $\angle CDE = \angle CBE$. Hence $\angle BAE = \angle CBE$, and the result follows.



# <lo-sample/> WW.BW.2013.G5

$D$ is a point inside triangle $ABC$. The circle $S_1$ inscribed in the triangle $ABD$ touches the circle $S_2$ inscribed in the triangle $CBD$. Prove that the intersection point of outer common tangent lines of circles $S_1$ and $S_2$ lies on the line $AC$.

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let the rays $CD$ and $AD$ intersect sides $AB$ and $BC$ in the points $X$ and $Y$ correspondingly. Denote by $K$, $L$, $M$, $P$, $Q$ the tangent points of circles $S_1$ and $S_2$ and segments $BD$, $AD$, $CD$, $AB$, $BC$ (see the picture). Then

$$AD+BC=AL+LD+BQ+CQ=AP+DM+BP+CM=AB+CD.$$

So the sums of opposite sides of the quadrangle $ABCD$ are equal. Though the quadrangle is not convex, that means that it is circumscribed or, in other words, $DXBY$ is a circumscribed quadrangle, let $S_3$ be its incircle. Monge’s theorem claims that outer center of similarity of $S_1$ and $S_2$ belongs to the line that passes through outer centers of similarity of $S_1$, $S_3$ and of $S_2$, $S_3$, i.e. it lies on the line $AC$. This observation is equivalent to the problem statement.

![](WW.BW.2013.G5A.png)



# <lo-sample/> WW.BW.2013.G6

$A$ and $B$ are points on a given circle. Points $C$ and $D$ move along the circle such that $C$ and $D$ are on the same side of the line $AB$ and the length of the segment $CD$ does not change. $I_1$ and $I_2$ are incenters of the triangles $ABC$ and $ABD$. Prove that there exists a circle such that in every moment the line $I_1I_2$ touches this circle.

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G6A.png)

Let $M$ be a midpoint of the second arc $AB$. Then it is well-known, that $MI_1 = MA = MB$ (lemma of P. Mansion) and similarly $MI_2 = MA = MB$. Observe that $\angle I_1MI_2 = \angle CMD = \operatorname{const}$. Therefore the points $I_1$ and $I_2$ move along the circle with the center $M$ and radius $AM$, and the length $I_1I_2$ is constant. Hence all possible segments $I_1I_2$ touch some smaller circle with center $M$.



# <lo-sample/> WW.BW.2013.G7

Circles $S_1$ and $S_2$ intersect in points $P$ and $Q$ and lay incide an inscribed quadrilateral $ABCD$. $S_1$ touches the sides $AB$, $BC$ and $AD$; $S_2$ touches the sides $CD$, $BC$ and $AD$. The lines $PQ$, $AB$, $CD$ meet in one point. Prove that $BC\parallel AD$.

<small>

* domain:Geom
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G7A.png)

Proof by contradiction. Let $X$ be the intersection point of lines $AB$ and $CD$, $Y$ be the intersection point of lines $BC$ and $AD$. Let $O_1$ and $O_2$ be the centers of the circles. then points $O_1$ and $O_2$ belong to the bisector of angle $BYA$. Therefore $PQ$ is perpendicular to this bisector. Since the quadrilateral $ABCD$ is inscribed, the bisectors of angles $BYA$ and $BXC$ are perpendicular, hence $PQ$ is a bisector of the angle $BXC$. It is clear that the symmetry with respect to this bisector maps one circle onto another. Therefore the circles are equal and so $BC\parallel AD$.



# <lo-sample/> WW.BW.2013.G8

Consider a triangle $ABC$, satisfying $BC < \frac{AC+AB}{2}$. Prove that $\angle BAC < \frac{\angle CBA+\angle ACB}{2}$.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $BC=a$, $CA=b$, $AB=c$, $\angle BAC=A$, $\angle CBA=B$, $\angle ACB=C$.

We prove the contrapositive. Suppose that $A\geq \frac{B+C}{2}$, so that $A\geq 60^\circ$ and $\cos A\leq \frac12$. Then the Law of Cosines gives

$$a^2=b^2+c^2-2bc\cos A\geq b^2+c^2-bc=\frac{(b+c)^2+3(b-c)^2}{4}\geq\frac{(b+c)^2}{4}=\left(\frac{b+c}{2}\right)^2,$$

yielding $a\geq \frac{b+c}{2}$, as desired.



# <lo-sample/> WW.BW.2013.G9

Consider a tetrahedron bounded by four right-angled triangles. It is known that three of its edges have the same length $s$. Compute its volume.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{s^3}{6}$

</small>

## Solution-1

![](WW.BW.2013.G9A.png)

The three equal edges clearly cannot bound a face by themselves, for then this triangle would be equilateral and not right-angled. Nor can they be incident to the same vertex, for then the opposite face would again be equilateral.

Hence we may name the tetrahedron $ABCD$ in such a way that $AB = BC = CD = s$. The angles $\angle ABC$ and $\angle BCD$ must then be right, and $AC = BD = s\sqrt{2}$. Suppose that $\angle ADC$ is right. Then by the Pythagorean Theorem applied to $ACD$, we find $AD = s$. The reverse of the Pythagorean Theorem applied to $ABD$, we see that $\angle DAB$ is right too. The quadrilateral $ABCD$ then has four right angles, and so must be a square. From this contradiction, we conclude that $\angle ADC$ is not right. Since we already know that $AC > CD$, $\angle CAD$ cannot be right either, and the right angle of $ACD$ must be $\angle ACD$. The Pythagorean Theorem gives $AD = s\sqrt{3}$. From the reverse of the Pythagorean Theorem, we may now conclude that $\angle ABD$ is right. Consequently, $AB$ is perpendicular to $BCD$, and the volume of the tetrahedron may be simply calculated as

$$\frac{AB\cdot BC\cdot CD}{6}=\frac{s^3}{6}.$$



# <lo-sample/> WW.BW.2013.G10

Let $ABC$ be a triangle, and let $X$, $Y$, $Z$ be points on $BC$, $CA$, $AB$, respectively. Suppose that $AX$, $BY$ and $CZ$ intersect in a point $P$. Prove that

$$\frac{AP}{AX}+\frac{BP}{BY}+\frac{CP}{CZ}=2.$$

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assign weights $p$, $q$, $r$ to the vertices $A$, $B$, $C$, respectively, in such a way that the centre of mass is $P$. Draw the line $L$ through $P$, parallel to $BC$. Let $d$ denote the distance of $A$ to $L$, and let $h$ denote the distance of $A$ to $BC$. Since the triangle will be in static equilibrium when balanced (horizontally) upon $L$, we infer that $pd=(q+r)(h-d)$. This leads to

$$\frac{p}{q+r}=\frac{h-d}{d}=\frac{AX-AP}{AP},$$

which is equivalent to

$$\frac{AP}{AX}=\frac{q+r}{p+q+r}.$$

Since one may similarly derive

$$\frac{BP}{BY}=\frac{r+p}{p+q+r}\qquad\text{and}\qquad\frac{CP}{CZ}=\frac{p+q}{p+q+r},$$

the desired conclusion follows by summation.



# <lo-sample/> WW.BW.2013.G11

Two circles of the same radius, $K$ and $L$, intersect in two points, one of which is $P$. Denote by $A$ and $B$, respectively, the points diametrically opposite to $P$ on each of $K$ and $L$. Yet another circle of the same radius is brought to pass through $P$, intersecting $K$ and $L$ in the points $X$ and $Y$, respectively.
Show that the line $XY$ is parallel to the line $AB$.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G11A.png)

Let $M$ be the third circle, and denote by $Z$ the point on $M$ diametrically opposite to $P$.  
Since $\angle AXP = \angle PXZ = 90^\circ$, the three points $A$, $X$, $Z$ are collinear. Likewise, the three points $B$, $Y$, $Z$ are collinear. Point $P$ is equidistant to the three vertices of triangle $ABZ$, for $PA = PB = PZ$ is the common diameter of the circles. Therefore $P$ is the circumcentre of $ABZ$, which means the perpendiculars $PX$ and $PY$ bisect the sides $AZ$ and $BZ$. Ergo, $X$ and $Y$ are midpoints on $AZ$ and $BZ$, which leads to the desired conclusion $XY \parallel AB$.



# <lo-sample/> WW.BW.2013.G12

A circle $\omega$ is tangent to the side $BC$ of a triangle $ABC$ at point $T$. The side $AB$ intersects $\omega$ at points $P$ and $R$ ($A$ is closer to $P$ than $R$); the side $AC$ intersects $\omega$ at points $Q$ and $S$ ($A$ is closer to $Q$ than $S$). The lines $AT$, $BQ$ and $CP$ are concurrent. Prove that the lines $AT$, $BS$ and $CR$ are also concurrent.

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G12A.png)

By Ceva’s theorem,

$$AP\cdot BT\cdot CQ=BP\cdot CT\cdot AQ \tag{2}$$

By the power of the point,

$$BT^2=BR\cdot BP \tag{3}$$

$$CT^2=CS\cdot CQ \tag{4}$$

$$AP\cdot AR=AQ\cdot AS \tag{5}$$

Combining $(2)$ with $(3)$, $(4)$, $(5)$, we obtain

$$AS\cdot BT\cdot \frac{CT^2}{CS}=\frac{BT^2}{BR}\cdot CT\cdot AR \tag{6}$$

Simplifying the terms, we get

$$AS\cdot CT\cdot BR=BT\cdot AR\cdot CS \tag{7}$$

That means that the lines $AT$, $BS$ and $CR$ are concurrent by the converse of Ceva’s theorem.



# <lo-sample/> WW.BW.2013.G13

$A$ and $B$ are two convex polygons without common points. None of them is fully contained inside the other one. Prove that there exists such a line $l$ that does not intersect each of the polygons and $A$ and $B$ lie on the different sides of $l$.

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G13A.png)

Take a point $P$ on $A$ and a point $Q$ on $B$ such that $|PQ|$ is minimal possible. We will prove that the perpendicular bisector of $PQ$ fits the definition of $l$.

Draw a circle $\omega$ with center $P$ and radius $|PQ|$, and denote the perpendicular bisector of $PQ$ as $t$. Suppose that some segment $s$ of $B$ that passes through $Q$ intersects $t$. Then the line on which $s$ lies intersects $\omega$ in some point $R$ other than $Q$. Then there is some point on the segment $RQ$ that belongs to $s$ and is closer to $P$ than $Q$ is, contradiction. Hence none of the $B$ segments that pass through $Q$ intersect $t$. Since $B$ is convex, none of the other $B$ segments also intersect $t$, thus $B$ does not intersect $t$. Similarly we prove that $A$ also does not intersect $t$, and the proof is complete.



# <lo-sample/> WW.BW.2013.G14

Four circles with a common center are drawn in a plane, the distances between adjacent circles are equal. Prove that it is not possible to draw a square with each vertex lying on a different circle.

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

![](WW.BW.2013.G14A.png)

First we prove the following lemma:

**Lemma 1.** *If $ABCD$ is a square then for arbitrary point $E$*

$$EA^2+EC^2=EB^2+ED^2.$$

*Proof.* Let $A'$, $C'$ be projections of $E$ on sides $AB$, and $CD$ respectively. Then

$$EA^2+EC^2=(EA'^2+AA'^2)+(EC'^2+CC'^2)$$

$$EB^2+ED^2=(EA'^2+A'B^2)+(EC'^2+C'D^2)$$

As $A'B=CC'$ and $AA'=C'D$ then $EA^2+EC^2=EB^2+ED^2$. Note that $E$ does not have to be inside the square, it is true for arbitrary point.

Now let $O$ be the common center of circles and $ABCD$ be a square with each vertex on a different circle, assume that $A$ lies on the largest circle. If $a$ is the radius of the smallest circle and $p$ be the distance between circles then radii of the circles are $a$, $a+p$, $a+2p$ and $a+3p$, these are also distances from $O$ to the vertices of the square $ABCD$, $OA=a+3p$. Consider the value $OA^2+OC^2-OB^2-OD^2$. Its smallest possible value is attained when $OC=a$, therefore

$$OA^2+OC^2-OB^2-OD^2\geq (a+3p)^2+a^2-(a+p)^2-(a+2p)^2=4p^2>0,$$

which contradicts the lemma.



# <lo-sample/> WW.BW.2013.N1

We call a positive integer $n$ *delightful* if there exists an integer $x$, $1<x<n$, such that

$$1+2+\cdots+(x-1)=(x+1)+(x+2)+\cdots+n.$$

Does there exist a delightful number $N$ satisfying

$$2013^{2013}<\frac{N}{2013^{2013}}<2013^{2013}+4.$$

<small>

* domain:NT
* source:Denmark
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

Consider a delightful number $n$. Then there exists an integer $x$, $1<x<n$ satisfying

$$\sum_{i=1}^{x-1}i=\sum_{i=x+1}^{n}i=\sum_{i=1}^{n}i-\sum_{i=1}^{x}i$$

$$\Updownarrow$$

$$x^2=x+2\cdot\frac{(x-1)x}{2}=x+2\sum_{i=1}^{x-1}i=\sum_{i=1}^{x-1}i+\sum_{i=1}^{x}i=\sum_{i=1}^{n}i=\frac{n(n+1)}{2}.$$

Now $n$ and $n+1$ are relatively prime so one of them is divisible by $2$ and the other one must then be a perfect, odd square, as $x^2$ is on the LHS. Now consider the inequality

$$\left(2013^{2013}\right)^2<n<\left(2013^{2013}\right)^2+4\cdot2013^{2013}=\left(2013^{2013}+2\right)^2-4.$$

The only perfect square in this interval is clearly $\left(2013^{2013}+1\right)^2$ which is even. Therefore neither $n$ nor $n+1$ can be an odd, perfect square. Hence no delightful number $N$ satisfy the condition.



# <lo-sample/> WW.BW.2013.N2

For any positive integer $k$ define

$$R(k)=1\underbrace{22\ldots22}_{k}1.$$

Find all positive integers $n$ such that

$$2013\mid R(10^n).$$

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no such $n$

</small>

## Solution-1

First observe that

$$R(k)=11\cdot\underbrace{11\ldots11}_{k+1}.$$

Next observe that

$$\underbrace{11\ldots11}_{k+1}=\frac{10^{k+1}}{9}.$$

This reduces the problem to finding all $n$ such that

$$2013=3\cdot11\cdot61\mid11\cdot\frac{10^{10^n+1}-1}{9}.$$

For this to be true we must have

$$10^{10^n+1}\equiv1\pmod{61} \tag{8}$$

Let $r$ be the order of $10$ modulo $61$. We know that $r\mid\phi(61)=60$, and $r\mid10^n+1$ for $(8)$ to be true. But $\gcd(60,10^n+1)\mid3$, so $r$ has to be $1$ or $3$. Since

$$10^3\equiv24\pmod{61},$$

this is clearly not the case, and therefore there is no $n$ such that $2013\mid R(10^n)$.



# <lo-sample/> WW.BW.2013.N3

Let $n$ be a positive integer greater than $1$. The teacher writes $n+1$ positive integers on the blackboard, whereby the last of them, let it be $c$, is not divisible by $n$. Can Mary always denote the first $n$ integers written by the teacher by $a_1,\ldots,a_n$ in such an order that the product $(a_1-a_2)\cdot(a_2-a_3)\cdot\ldots\cdot(a_{n-1}-a_n)\cdot(a_n-a_1)$ were congruent to either $0$ or $c$ modulo $n$?

<small>

* domain:NT
* source:Estonia
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

**Answer:** Yes.

If some two of the first $n$ integers are congruent modulo $n$ then Mary can choose them consecutively and obtain a product divisible by $n$. Hence we may assume in the rest that the first $n$ integers written by the teacher are pairwise incongruent modulo $n$. This means that these $n$ integers cover all residues modulo $n$. If $n$ is composite then Mary can find integers $k$ and $l$ such that $n=kl$ and $2\leq k\leq l\leq n-2$. Let Mary denote $a_1,a_2,a_3,a_4$ such that $a_1\equiv k$, $a_2\equiv 0$, $a_3\equiv l+1$ and $a_4\equiv 1$. The remaining numbers can be denoted in arbitrary order. The product is divisible by $n$ as the product of the first and the third factor is $(k-0)\cdot((l+1)-1)=kl=n$. If $n$ is prime then the numbers $ci$, where $i=0,1,\ldots,n-1$, cover all residues modulo $n$. Let Mary denote the numbers in such a way that $a_i\equiv c(n-i)$ for every $i=1,\ldots,n$. Then every factor in the product is congruent to $c$ modulo $n$, meaning that the product is congruent to $c^n$ modulo $n$. But $c^n\equiv c$ by Fermat’s theorem, and Mary has done.



# <lo-sample/> WW.BW.2013.N4

Let $p$ be a prime number. Find all triples $(a,b,c)$ of integers (not necessarily positive) such that

$$a^b b^c c^a=p.$$

<small>

* domain:NT
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For $p>2$: $(p,1,1)$, $(-p,1,-1)$ and their cyclic permutations; for $p=2$: $(2,1,1)$, $(2,1,-1)$, $(2,2,-1)$, $(-2,2,-1)$ and their cyclic permutations

</small>

## Solution-1

**Answer:** if $p>2$ then $(p,1,1)$ and $(-p,1,-1)$ together with cyclic permutations; if $p=2$ then $(2,1,1)$, $(2,1,-1)$, $(2,2,-1)$ and $(-2,2,-1)$ together with cyclic permutations.

Suppose $a$, $b$, $c$ satisfy the equation. As $p$ is positive, this implies that $|a|^b|b|^c|c|^a=p$. Clearly none of $a$, $b$, $c$ can be zero.

Observe that $\gcd(a,b,c)=1$. Indeed, if $d\mid a$, $d\mid b$, $d\mid c$ then the exponent of $p$ in the canonical representation of each of the positive rational numbers $|a|^b$, $|b|^c$, $|c|^a$ is divisible by $d$. Hence the exponent of $p$ in the canonical representation of the product $|a|^b|b|^c|c|^a$ is divisible by $d$. As this product equals to $p$, we get $|d|=1$.

Consider now arbitrary prime number $q$ different from $p$. Let $\alpha$, $\beta$, $\gamma$ be the exponents of $q$ in the canonical representation of the positive integers $|a|$, $|b|$, $|c|$, respectively. Then $\alpha b+\beta c+\gamma a=0$ whereby not all exponents $\alpha$, $\beta$, $\gamma$ are positive because $\gcd(a,b,c)=1$. Consequently, if some of $\alpha$, $\beta$, $\gamma$ is positive then there must be exactly two positive exponents among $\alpha$, $\beta$, $\gamma$. W.l.o.g., assume $\alpha>0$, $\beta>0$, $\gamma=0$. Then $\alpha b+\beta c=0$, implying $\alpha|b|=\beta|c|$. Hence $|b|$ divides $\beta|c|$. As $q^\beta$ divides $|b|$ while $q^\beta$ is relatively prime to $|c|$, this implies $q^\beta\mid\beta$ and $q^\beta\leq\beta$ which is impossible. This means that actually $\alpha=\beta=\gamma=0$ and $|a|$, $|b|$, $|c|$ are all powers of $p$.

Hence the equation rewrites to $p^{\alpha b}p^{\beta c}p^{\gamma a}=p$ where $\alpha$, $\beta$, $\gamma$ are now the exponents of $p$ in the canonical representation of $|a|$, $|b|$, $|c|$, respectively. This is equivalent to $\alpha b+\beta c+\gamma a=1$. By $\gcd(a,b,c)=1$, one of $\alpha$, $\beta$, $\gamma$ must be zero, and clearly, one of the summands $\alpha b$, $\beta a$, $\gamma a$ must be positive. W.l.o.g., let $\alpha b>0$, i.e., $\alpha>0$ and $b>0$. Now there are three cases.

* If $\beta=0$ and $\gamma=0$ then $b=1$ and $|c|=1$. Furthermore, $\alpha b+\beta c+\gamma a=1$ reduces to $\alpha=1$, whence $|a|=p$. If $p>2$ then the exponents of $a$ and $c$ in the original equation, $b$ and $a$, are both odd, whence $a$ and $c$ must have the same sign to make the product $a^bb^cc^a$ positive. Both triples $(p,1,1)$ and $(-p,1,-1)$ satisfy the original equation. If $p=2$ then $c^a$ is positive anyway, hence $a$ must be positive. Both triples $(2,1,1)$ and $(2,1,-1)$ satisfy the original equation.

* If $\beta=0$ and $\gamma>0$ then $b=1$. Furthermore, $\alpha b+\beta c+\gamma a=1$ reduces to $\alpha+\gamma a=1$, whence $a<0$. We obtain $p^\alpha\leq\gamma p^\alpha=\gamma|a|=\alpha-1<\alpha$ which is impossible.

* If $\beta>0$ and $\gamma=0$ then $|c|=1$. Furthermore, $\alpha b+\beta c+\gamma a=1$ reduces to $\alpha b+\beta c=1$, which gives $c=-1$ and $\alpha p^\beta=1+\beta$ as the only possibility. If $p>2$ then this leads to contradiction similar to the previous case. If $p=2$ then $\alpha=\beta=1$ is the only solution. This leads to triples $(2,2,-1)$ and $(-2,2,-1)$ which both satisfy the original equation.



# <lo-sample/> WW.BW.2013.N5

Let $X=\{x_0,\ldots,x_{n-1}\}$ be an $n$-element set of real numbers such that $0<|x_0|\leq\ldots\leq|x_{n-1}|$. Prove that the sums of elements of all subsets of $X$ are $2^n$ consecutive members of an arithmetic sequence in some order if and only if

$$|x_0|:\ldots:|x_{n-1}|=2^0:\ldots:2^{n-1}.$$

<small>

* domain:NT
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $d>0$ be the difference of the arithmetic sequence of sums of elements of subsets. We prove by induction on $n$ that $|x_i|=d\cdot 2^i$ for $0\leq i<n$. The claim holds trivially for $n=1$. Assume now that the claim holds for $n-1$ numbers.

Let $s$ be the smallest among the $2^n$ sums and $s'$ be the second smallest. The sum $s$ is obviously obtained by the subset $N$ of all negative elements of $X$. In order to obtain $s'$ as the sum, some (possibly $0$) negative elements are excluded and some (possibly $0$) positive elements are included. It can be easily verified that the only possibility is either just excluding $x_0$ from $N$ if $x_0\in N$ or just including $x_0$ into $N$ if $x_0\notin N$ (other changes would increase the sum more). Hence $d=s'-s=|x_0|$.

Leave $x_0$ out from $X$. Exactly half of all sums remain; other sums differ from corresponding sums by $|x_0|$ to the same direction. As $d=|x_0|$, this means that, in the arithmetic sequence of sums, exactly one member out of every two consecutive members is dropped. Thus the result is an arithmetic sequence with difference $2d$. By the induction hypothesis, $|x_i|=2d\cdot 2^{i-1}=d\cdot 2^i$ for $1\leq i<n$. Including $|x_0|=d=d\cdot 2^0$ completes the induction step.

To prove the reverse direction, let $|x_i|=d\cdot 2^i$ for $0\leq i<n$. Consider two different subsets of $X$; suppose their elements sum up to the same number. Assume w.l.o.g. that these two subsets are disjoint. Then every $x_k$ that occurs in one or another subset can be expressed as a linear combination of others with coefficients $1$ and $-1$. But if $x_k$ is the largest by absolute value term occurring in these two subsets then this is impossible since $|x_k|=d\cdot 2^k>d\cdot(2^0+\ldots+2^{k-1})=|x_0|+\ldots+|x_{k-1}|$. Consequently, all subsets of $X$ have different sums of elements.

Let $s$ and $t$ be the sums of all negative and all positive elements of $X$, respectively. Clearly, $s$ is the smallest and $t$ is the largest sum of elements of a subset. Their difference is

$$t-s=|x_0|+\ldots+|x_{n-1}|=d\cdot(2^0+\ldots+2^{n-1})=d\cdot(2^n-1).$$

As all sums of elements of subsets are integral multiples of $d$, this implies that exactly $2^n$ of them lie on the interval $[s;t]$. By pairwise distinctness, sums of elements of all subsets of $X$ cover all integral multiples of $d$ between $s$ and $t$, hence forming an arithmetic sequence.



# <lo-sample/> WW.BW.2013.N6

Find all pairs $(x,y)$ of integers such that $y^3-1=x^4+x^2$.

<small>

* domain:NT
* source:Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(x,y)=(0,1)$

</small>

## Solution-1

If $x=0$, we get the solutions $(x,y)=(0,\pm1)$. These solutions will turn out to be the only ones. From now on, assume $x\neq 0$. We add $1$ to both sides and factor: $y^3=x^4+x^2+1=(x^2+x+1)(x^2-x+1)$. We show that the factors $x^2+x+1$ and $x^2-x+1$ are co-prime. Assume that a prime $p$ divides both of them. Then $p\mid x^2+x+1-(x^2-x+1)=2x$. Since $x^2+x+1$ is always odd, $p\mid x$. But then $p$ does not divide $x^2+x+1$, a contradiction. Since $x^2+x+1$ and $x^2-x+1$ have no prime factors in common and their product is a cube, both of them are cubes by a consequence of the fundamental theorem of arithmetic. Therefore, $x^2+x+1=a^3$ and $x^2-x+1=b^3$ for some non-negative integers $a$ and $b$.

If $x<0$, we may write $x=-x'$ and obtain $x'^2-x'+1=a^3,x'^2+x'+1=b^3$, which is the same pair of equations with $a$ and $b$ interchanged. Therefore we only need to consider the case $x>0$. The first equation implies that $a>x^{\frac23}$. But since clearly $b<a$ we get

$$x^2-x+1=b^3\leq (a-1)^3=a^3-3a^2+3a-1\leq a^3-3a^2+3a\leq a^3-2a^2=x^2+x+1-2a^2<x^2+x+1-2x^{\frac43}$$

when $2a^2\leq 3a^2-3a$, i.e. $a^2\geq 3a$ which holds for $a\geq 3$. Clearly $a=2$ is impossible and $a=1$ means $x=0$. We got $x^2-x+1<x^2+x+1-2x^{\frac43}$ which means $0\leq 2x-2x^{\frac43}$. Hence $x=1$, but then $3$ would be a cube, a contradiction.

### Remark

There are many ways to guess the factorization $x^4+x^2+1=(x^2+x+1)(x^2-x+1)$. Writing $x^4+x+1=(x^2+1)^2-x^2$ we immediately obtain it. Another way to see it is to write $p(x)=x^4+x^2+1$ and notice that $p(0)=1\cdot 1,p(1)=3\cdot 1,p(2)=7\cdot 3$, so there probably is a quadratic factor $q(x)$ for which $q(0)=1,q(1)=3,q(2)=7$ (clearly, there cannot be linear factors). It is easy to see then that $q(x)=x^2+x+1$ and to complete the factorization by long division. One more way is to write $x^4+x^2+1=(x^2+ax+b)(x^2+cx+d)$ and compare the coefficients.

It is well-known that if $s$ and $t$ are co-prime integers whose product is a perfect $k$th power, then $s$ and $t$ both are perfect $k$th powers. The proof goes like this. Let $a=p_1^{\alpha_1}\ldots p_h^{\alpha_h},b=q_1^{\beta_1}\ldots q_\ell^{\beta_\ell}$ and $x=r_1^{\gamma_1}\ldots r_m^{\gamma_m}$ be the prime factorizations of $a,b$ and $x$. In the prime factorization of $x^k$, every exponent is divisible by $k$, so the same must hold for the factorization of $st$. But $s$ and $t$ are co-prime, so the exponents of primes in $s$ and $t$ must be divisible by $k$. Therefore $s$ and $t$ are perfect $k$th powers.



# <lo-sample/> WW.BW.2013.N7

We let $a_0=a>0$ be an integer and $a_n=5a_{n-1}+4$. Can we choose $a$ so that $a_{54}$ is a multiple of $2013$?

<small>

* domain:NT
* source:Finland
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

Let $x_n=\frac{a_n}{5^n}$. Then $x_0=a$ and $5^n x_n=a_n=5a_{n-1}+4=5^n x_{n-1}+4$. So $x_n=x_{n-1}+\frac{4}{5^n}$. By induction,

$$x_n=x_0+\left(\frac45+\frac4{5^2}+\cdots+\frac4{5^n}\right)=a+\frac45\left(1+\frac15+\cdots+\frac1{5^{n-1}}\right)=a+\frac45\cdot\frac{1-\frac1{5^n}}{1-\frac15}=a+1-\frac1{5^n}.$$

So $a_n=5^n x_n=5^n(a+1)-1$. Now $2013$ and $5^n$ are relatively prime. So there is a $b$, $0<b<2013$, also relatively prime to $2013$, such that $5^{54}=2013c+b$. To have $2013$ as a factor of $a_{54}$, it suffices to find an integer $y$ such that $(a+1)b-1=2013y$. But this is a linear Diophantine equation in $a+1$ and $y$; it has an infinite family of solutions, among them such that $a+1\geq 2$.



# <lo-sample/> WW.BW.2013.N8

Prove that for any positive integer $n$ there exist positive integers $x_1,x_2,\ldots x_{2013}$ such that:

(i) the number $x_1^2+x_2^2+\ldots+x_k^2$ is a perfect square for any positive integer $k\leq 2013$;

(ii) if the number $x_1^2+x_2^2+\ldots+x_k^2+y^2$ is a perfect square for some positive integers $k<2013$ and $y$ then $y\leq x_{k+1}$;

(iii) the number $x_2^2+x_3^2+\ldots+x_{2013}^2$ is divisible by $4^n+9^n$;

(iv) numbers $x_{2013}$ and $4^n+9^n$ are co-prime.

<small>

* domain:NT
* source:Lithuania
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us denote $a=4^n+9^n$ and $y_k^2=x_1^2+x_2^2+\ldots+x_k^2$ with $y_k>0$ for $k=1,2,\ldots,2013$.

Let us take any odd positive integer as $x_1=y_1$ and consecutively obtain $x_{k+1}=\frac{y_k^2-1}{2}$ and $y_{k+1}=\frac{y_k^2+1}{2}$ for $k=1,2,\ldots,2012$. Note that $y_1$ being odd leads to $y_1^2\equiv 1\pmod 4$ and $y_2=\frac{y_1^2+1}{2}$ being an odd integer. Similarly, $y_3,y_4,\ldots,y_{2013}$ are all odd integers. Thus, $x_1,x_2,\ldots,x_{2013}$ are integers as well.

The equality

$$x_{k+1}^2+y_k^2=\left(\frac{y_k^2-1}{2}\right)^2+y_k^2=\left(\frac{y_k^2+1}{2}\right)^2=y_{k+1}^2$$

leads to

$$y_{k+1}^2=y_k^2+x_{k+1}^2=y_{k-1}^2+x_k^2+x_{k+1}^2=\ldots=x_1^2+x_2^2+\ldots+x_{k+1}^2$$

and ensures (i).

If the number $x_1^2+x_2^2+\ldots+x_k^2+y^2=y_k^2+y^2$ is a perfect square for some positive integers $k<2013$, say, $y_k^2+y^2=z^2$, then $y_k^2=(z-y)(z+y)=d_1d_2$, where $d_1=z-y$, $d_2=z+y$. We have $y=\frac{d_2-d_1}{2}\leq\frac{y_k^2-1}{2}=x_{k+1}$. We used the fact that $y_k^2=d_1d_2$ for the inequality. This shows that (ii) holds.

Now we have to choose $x_1=y_1$ to ensure (iii) and (iv). There exists such a positive integer $b$ that $b^2+1$ is divisible by $a$ (we can take $b\equiv 2^n3^{-n}\pmod a$). Obviously, $a$ and $8b$ are co-prime. Let us take $y_1=2b-1$. Then

$$y_2=\frac{y_1^2+1}{2}\equiv\frac{(2b-1)^2+1}{2}\equiv 2b^2-2b+1\equiv-2-2b+1\equiv-1-2b\pmod a$$

and

$$y_3=\frac{y_2^2+1}{2}\equiv\frac{(2b+1)^2+1}{2}\equiv-1+2b\equiv y_1\pmod a.$$

Similarly, $y_1\equiv y_3\equiv y_5\equiv\ldots\equiv y_{2013}\pmod a$. Thus, $x_2^2+x_3^2+\ldots+x_{2013}^2=y_{2013}^2-y_1^2$ is divisible by $a$ and (iii) holds.

Finally, $y_{2012}\equiv\frac{(2b-1)^2+1}{2}\equiv-1-2b\pmod a$ and $x_{2013}^2=y_{2013}^2-y_{2012}^2\equiv(2b-1)^2-(2b+1)^2=-8b$. Since $a$ and $-8b$ are co-prime (iv) holds.



# <lo-sample/> WW.BW.2013.N9

Solve the equation

$$3\cdot 5^x-2\cdot 6^y=3$$

in positive integers $x,y$.

<small>

* domain:NT
* source:Poland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(x,y)=(1,1)$ and $(2,2)$

</small>

## Solution-1

After dividing the equation by $3$ we get:

$$5^x-1=4\cdot 6^{y-1}$$

For $y>2$ the right side of equation is divisible by $9$. Then $x$ would have to be divisible by $6$ (analysis of residues modulo $9$ of powers of $5$). Then the left side of equation would be divisible by $7$, which is impossible. The only pairs are $(1,1),(2,2)$.



# <lo-sample/> WW.BW.2013.N10

Let $x$ and $y$ be non-negative integer solutions of the equation

$$2x^2-17xy+y^2+x=0.$$

Prove that $x$ is a perfect square.

<small>

* domain:NT
* source:Saint Petersburg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $x$ is divisible by $p$, then it is easy to see that $y$ is also divisible by $p$. Substitute $x=p^ax_1$, $y=p^by_1$ in the equation. Then we obtain

$$p^{2b}y_1^2=p^a(p^b17x_1y_1-p^a2x_1^2-x_1),$$

hence $a=2b$ is even. (For $p=2$ we have analogous observations.) Therefore $x$ is a perfect square.



# <lo-sample/> WW.BW.2013.N11

Find all pairs of natural numbers $p>q$ such that

$$\frac{p+1}{p}\cdot\frac{q+1}{q}=\frac{2013}{2011}.$$

<small>

* domain:NT
* source:Latvia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(p,q)=(2012,2011)$, $(4022,1341)$, $(12066,1097)$, $(34187,1036)$, $(62341,1022)$, $(185012,1011)$, $(675696,1007)$, $(2025077,1006)$

</small>

## Solution-1

As $2011$ is a prime, then either $p$ or $q$ is divisible by $2011$. Assume that $2011\mid p$, then $p=2011k$ for some $k$. Substituting that we get:

$$\frac{2011k+1}{2011k}\cdot\frac{q+1}{q}=\frac{2013}{2011},$$

what leads to

$$\frac{q+1}{q}=\frac{2013k}{2011k+1}\Rightarrow\frac{1}{q}=\frac{2k-1}{2011k+1}\Rightarrow q=\frac{2011k+1}{2k-1}$$

As $q$ is a natural number, then such is also $2q=\frac{4022k+2}{2k-1}$, therefore

$$2k-1\mid 4022k+2\Rightarrow 2k-1\mid 4022k+2-2011(2k-1)\Rightarrow 2k-1\mid 2013.$$

It means that $2k-1$ is a divisor of $2013=3\cdot11\cdot61$. All $8$ divisors lead to a solution:

$$\begin{aligned}
2k-1&=1 &\Rightarrow\quad p&=2012,q=2011\\
2k-1&=3 &\Rightarrow\quad p&=4022,q=1341\\
2k-1&=11 &\Rightarrow\quad p&=12066,q=1097\\
2k-1&=11\cdot3 &\Rightarrow\quad p&=34187,q=1036\\
2k-1&=61 &\Rightarrow\quad p&=62341,q=1022\\
2k-1&=61\cdot3 &\Rightarrow\quad p&=185012,q=1011\\
2k-1&=61\cdot11 &\Rightarrow\quad p&=675696,q=1007\\
2k-1&=61\cdot11\cdot3 &\Rightarrow\quad p&=2025077,q=1006
\end{aligned}$$

Because of the condition $p>q$ the values of $p$ and $q$ in the first solution were interchanged.
