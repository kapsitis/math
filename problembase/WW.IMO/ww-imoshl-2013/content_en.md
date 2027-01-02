# <lo-sample/> WW.IMOSHL.2013.A1

Let $n$ be a positive integer and let $a_1,\ldots,a_{n-1}$ be arbitrary real numbers. Define the sequences $u_0,\ldots,u_n$ and $v_0,\ldots,v_n$ inductively by $u_0=u_1=v_0=v_1=1$, and

$$u_{k+1}=u_k+a_ku_{k-1},\qquad v_{k+1}=v_k+a_{n-k}v_{k-1}\qquad\text{for }k=1,\ldots,n-1.$$

Prove that $u_n=v_n$.

<small>

* domain:Alg
* source:France
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We prove by induction on $k$ that

$$u_k=\sum_{\substack{0<i_1<\cdots<i_t<k,\\ i_{j+1}-i_j\geqslant 2}}a_{i_1}\ldots a_{i_t}. \tag{1}$$

Note that we have one trivial summand equal to $1$ (which corresponds to $t=0$ and the empty sequence, whose product is $1$).

For $k=0,1$ the sum on the right-hand side only contains the empty product, so $(1)$ holds due to $u_0=u_1=1$. For $k\geqslant 1$, assuming the result is true for $0,1,\ldots,k$, we have

$$\begin{aligned}
u_{k+1}&=\sum_{\substack{0<i_1<\cdots<i_t<k,\\ i_{j+1}-i_j\geqslant 2}}a_{i_1}\ldots a_{i_t}
+\sum_{\substack{0<i_1<\cdots<i_t<k-1,\\ i_{j+1}-i_j\geqslant 2}}a_{i_1}\ldots a_{i_t}\cdot a_k\\
&=\sum_{\substack{0<i_1<\cdots<i_t<k+1,\\ i_{j+1}-i_j\geqslant 2,\\ k\notin\{i_1,\ldots,i_t\}}}a_{i_1}\ldots a_{i_t}
+\sum_{\substack{0<i_1<\cdots<i_t<k+1,\\ i_{j+1}-i_j\geqslant 2,\\ k\in\{i_1,\ldots,i_t\}}}a_{i_1}\ldots a_{i_t}\\
&=\sum_{\substack{0<i_1<\cdots<i_t<k+1,\\ i_{j+1}-i_j\geqslant 2}}a_{i_1}\ldots a_{i_t},
\end{aligned}$$

as required.

Applying $(1)$ to the sequence $b_1,\ldots,b_n$ given by $b_k=a_{n-k}$ for $1\leqslant k\leqslant n$, we get

$$v_k=\sum_{\substack{0<i_1<\cdots<i_t<k,\\ i_{j+1}-i_j\geqslant 2}}b_{i_1}\ldots b_{i_t}
=\sum_{\substack{n>i_1>\cdots>i_t>n-k,\\ i_j-i_{j+1}\geqslant 2}}a_{i_1}\ldots a_{i_t}. \tag{2}$$

For $k=n$ the expressions $(1)$ and $(2)$ coincide, so indeed $u_n=v_n$.


## Solution-2

Define recursively a sequence of multivariate polynomials by

$$P_0=P_1=1,\qquad P_{k+1}(x_1,\ldots,x_k)=P_k(x_1,\ldots,x_{k-1})+x_kP_{k-1}(x_1,\ldots,x_{k-2}),$$

so $P_n$ is a polynomial in $n-1$ variables for each $n\geqslant 1$. Two easy inductive arguments show that

$$u_n=P_n(a_1,\ldots,a_{n-1}),\qquad v_n=P_n(a_{n-1},\ldots,a_1),$$

so we need to prove $P_n(x_1,\ldots,x_{n-1})=P_n(x_{n-1},\ldots,x_1)$ for every positive integer $n$. The cases $n=1,2$ are trivial, and the cases $n=3,4$ follow from $P_3(x,y)=1+x+y$ and $P_4(x,y,z)=1+x+y+z+xz$.

Now we proceed by induction, assuming that $n\geqslant 5$ and the claim hold for all smaller cases. Using $F(a,b)$ as an abbreviation for $P_{|a-b|+1}(x_a,\ldots,x_b)$ (where the indices $a,\ldots,b$ can be either in increasing or decreasing order),

$$\begin{aligned}
F(n,1)&=F(n,2)+x_1F(n,3)=F(2,n)+x_1F(3,n)\\
&=(F(2,n-1)+x_nF(2,n-2))+x_1(F(3,n-1)+x_nF(3,n-2))\\
&=(F(n-1,2)+x_1F(n-1,3))+x_n(F(n-2,2)+x_1F(n-2,3))\\
&=F(n-1,1)+x_nF(n-2,1)=F(1,n-1)+x_nF(1,n-2)\\
&=F(1,n),
\end{aligned}$$

as we wished to show.


## Solution-3

Using matrix notation, we can rewrite the recurrence relation as

$$\begin{pmatrix}u_{k+1}\\u_{k+1}-u_k\end{pmatrix}=
\begin{pmatrix}u_k+a_ku_{k-1}\\a_ku_{k-1}\end{pmatrix}=
\begin{pmatrix}1+a_k&-a_k\\a_k&-a_k\end{pmatrix}
\begin{pmatrix}u_k\\u_k-u_{k-1}\end{pmatrix}$$

for $1\leqslant k\leqslant n-1$, and similarly

$$(v_{k+1};v_k-v_{k+1})=
\bigl(u_k+a_{n-k}v_{k-1};-a_{n-k}v_{k-1}\bigr)=
(v_k;v_{k-1}-v_k)
\begin{pmatrix}1+a_{n-k}&-a_{n-k}\\a_{n-k}&-a_{n-k}\end{pmatrix}$$

for $1\leqslant k\leqslant n-1$. Hence, introducing the $2\times 2$ matrices $A_k=\begin{pmatrix}1+a_k&-a_k\\a_k&-a_k\end{pmatrix}$ we have

$$\begin{pmatrix}u_{k+1}\\u_{k+1}-u_k\end{pmatrix}
=A_k\begin{pmatrix}u_k\\u_k-u_{k-1}\end{pmatrix}
\quad\text{and}\quad
(v_{k+1};v_k-v_{k+1})=(v_k;v_{k-1}-v_k)A_{n-k}.$$

for $1\leqslant k\leqslant n-1$. Since $\binom{u_1}{u_1-u_0}=\binom10$ and $(v_1;v_0-v_1)=(1;0)$, we get

$$\begin{pmatrix}u_n\\u_n-u_{n-1}\end{pmatrix}
=A_{n-1}A_{n-2}\cdots A_1\cdot\binom10
\quad\text{and}\quad
(v_n;v_{n-1}-v_n)=(1;0)\cdot A_{n-1}A_{n-2}\cdots A_1.$$

It follows that

$$(u_n)=(1;0)\begin{pmatrix}u_n\\u_n-u_{n-1}\end{pmatrix}
=(1;0)\cdot A_{n-1}A_{n-2}\cdots A_1\cdot\binom10
=(v_n;v_{n-1}-v_n)\binom10=(v_n).$$

### Comment 1

These sequences are related to the Fibonacci sequence; when $a_1=\cdots=a_{n-1}=1$, we have $u_k=v_k=F_{k+1}$, the $(k+1)$st Fibonacci number. Also, for every positive integer $k$, the polynomial $P_k(x_1,\ldots,x_{k-1})$ from Solution 2 is the sum of $F_{k+1}$ monomials.

### Comment 2

One may notice that the condition is equivalent to

$$\frac{u_{k+1}}{u_k}=1+\frac{a_k}{1+\frac{a_{k-1}}{1+\ldots+\frac{a_2}{1+a_1}}}
\qquad\text{and}\qquad
\frac{v_{k+1}}{v_k}=1+\frac{a_{n-k}}{1+\frac{a_{n-k+1}}{1+\ldots+\frac{a_{n-2}}{1+a_{n-1}}}}$$

so the problem claims that the corresponding continued fractions for $u_n/u_{n-1}$ and $v_n/v_{n-1}$ have the same numerator.

### Comment 3

An alternative variant of the problem is the following.

*Let $n$ be a positive integer and let $a_1,\ldots,a_{n-1}$ be arbitrary real numbers. Define the sequences $u_0,\ldots,u_n$ and $v_0,\ldots,v_n$ inductively by $u_0=v_0=0$, $u_1=v_1=1$, and*

$$u_{k+1}=a_ku_k+u_{k-1},\qquad v_{k+1}=a_{n-k}v_k+v_{k-1}\qquad\text{for }k=1,\ldots,n-1.$$

*Prove that $u_n=v_n$.*

All three solutions above can be reformulated to prove this statement; one may prove

$$u_n=v_n=\sum_{\substack{0=i_0<i_1<\cdots<i_t=n,\\ i_{j+1}-i_j\text{ is odd}}}a_{i_1}\ldots a_{i_{t-1}}\qquad\text{for }n>0$$

or observe that

$$\begin{pmatrix}u_{k+1}\\u_k\end{pmatrix}=\begin{pmatrix}a_k&1\\1&0\end{pmatrix}\begin{pmatrix}u_k\\u_{k-1}\end{pmatrix}\quad\text{and}\quad (v_{k+1};v_k)=(v_k;v_{k-1})\begin{pmatrix}a_k&1\\1&0\end{pmatrix}.$$

Here we have

$$\frac{u_{k+1}}{u_k}=a_k+\frac{1}{a_{k-1}+\frac{1}{a_{k-2}+\ldots+\frac{1}{a_1}}}=[a_k;a_{k-1},\ldots,a_1]$$

and

$$\frac{v_{k+1}}{v_k}=a_{n-k}+\frac{1}{a_{n-k+1}+\frac{1}{a_{n-k+2}+\ldots+\frac{1}{a_{n-1}}}}=[a_{n-k};a_{n-k+1},\ldots,a_{n-1}],$$

so this alternative statement is equivalent to the known fact that the continued fractions $[a_{n-1};a_{n-2},\ldots,a_1]$ and $[a_1;a_2,\ldots,a_{n-1}]$ have the same numerator.



# <lo-sample/> WW.IMOSHL.2013.A2

Prove that in any set of $2000$ distinct real numbers there exist two pairs $a>b$ and $c>d$ with $a\ne c$ or $b\ne d$, such that

$$\left|\frac{a-b}{c-d}-1\right|<\frac{1}{100000}.$$

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For any set $S$ of $n=2000$ distinct real numbers, let $D_1\leqslant D_2\leqslant\cdots\leqslant D_m$ be the distances between them, displayed with their multiplicities. Here $m=n(n-1)/2$. By rescaling the numbers, we may assume that the smallest distance $D_1$ between two elements of $S$ is $D_1=1$. Let $D_1=1=y-x$ for $x,y\in S$. Evidently $D_m=v-u$ is the difference between the largest element $v$ and the smallest element $u$ of $S$.

If $D_{i+1}/D_i<1+10^{-5}$ for some $i=1,2,\ldots,m-1$ then the required inequality holds, because $0\leqslant D_{i+1}/D_i-1<10^{-5}$. Otherwise, the reverse inequality

$$\frac{D_{i+1}}{D_i}\geqslant 1+\frac{1}{10^5}$$

holds for each $i=1,2,\ldots,m-1$, and therefore

$$v-u=D_m=\frac{D_m}{D_1}=\frac{D_m}{D_{m-1}}\cdots\frac{D_3}{D_2}\cdot\frac{D_2}{D_1}\geqslant\left(1+\frac{1}{10^5}\right)^{m-1}.$$

From $m-1=n(n-1)/2-1=1000\cdot1999-1>19\cdot10^5$, together with the fact that for all $n\geqslant 1$, $\left(1+\frac1n\right)^n\geqslant 1+\binom n1\cdot\frac1n=2$, we get

$$\left(1+\frac{1}{10^5}\right)^{19\cdot10^5}=\left(\left(1+\frac{1}{10^5}\right)^{10^5}\right)^{19}\geqslant 2^{19}=2^9\cdot2^{10}>500\cdot1000>2\cdot10^5,$$

and so $v-u=D_m>2\cdot10^5$.

Since the distance of $x$ to at least one of the numbers $u,v$ is at least $(u-v)/2>10^5$, we have

$$|x-z|>10^5.$$

for some $z\in\{u,v\}$. Since $y-x=1$, we have either $z>y>x$ (if $z=v$) or $y>x>z$ (if $z=u$). If $z>y>x$, selecting $a=z$, $b=y$, $c=z$ and $d=x$ (so that $b\ne d$), we obtain

$$\left|\frac{a-b}{c-d}-1\right|=\left|\frac{z-y}{z-x}-1\right|=\left|\frac{x-y}{z-x}\right|=\frac{1}{z-x}<10^{-5}.$$

Otherwise, if $y>x>z$, we may choose $a=y$, $b=z$, $c=x$ and $d=z$ (so that $a\ne c$), and obtain

$$\left|\frac{a-b}{c-d}-1\right|=\left|\frac{y-z}{x-z}-1\right|=\left|\frac{y-x}{x-z}\right|=\frac{1}{x-z}<10^{-5}.$$

The desired result follows.

### Comment

As the solution shows, the numbers $2000$ and $\frac{1}{100000}$ appearing in the statement of the problem may be replaced by any $n\in\mathbb Z_{>0}$ and $\delta>0$ satisfying

$$\delta(1+\delta)^{n(n-1)/2-1}>2.$$



# <lo-sample/> WW.IMOSHL.2013.A3

Let $\mathbb{Q}_{>0}$ be the set of positive rational numbers. Let $f:\mathbb{Q}_{>0}\to\mathbb{R}$ be a function satisfying the conditions

$$f(x)f(y)\geqslant f(xy), \tag{1}$$

$$f(x+y)\geqslant f(x)+f(y) \tag{2}$$

for all $x,y\in\mathbb{Q}_{>0}$. Given that $f(a)=a$ for some rational $a>1$, prove that $f(x)=x$ for all $x\in\mathbb{Q}_{>0}$.

<small>

* domain:Alg
* source:Bulgaria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote by $\mathbb{Z}_{>0}$ the set of positive integers.

Plugging $x=1$, $y=a$ into $(1)$ we get $f(1)\geqslant 1$. Next, by an easy induction on $n$ we get from $(2)$ that

$$f(nx)\geqslant nf(x)\quad\text{for all }n\in\mathbb{Z}_{>0}\text{ and }x\in\mathbb{Q}_{>0}. \tag{3}$$

In particular, we have

$$f(n)\geqslant nf(1)\geqslant n\quad\text{for all }n\in\mathbb{Z}_{>0}. \tag{4}$$

From $(1)$ again we have $f(m/n)f(n)\geqslant f(m)$, so $f(q)>0$ for all $q\in\mathbb{Q}_{>0}$.

Now, $(2)$ implies that $f$ is strictly increasing; this fact together with $(4)$ yields

$$f(x)\geqslant f(\lfloor x\rfloor)\geqslant\lfloor x\rfloor>x-1\quad\text{for all }x\geqslant 1.$$

By an easy induction we get from $(1)$ that $f(x)^n\geqslant f(x^n)$, so

$$f(x)^n\geqslant f(x^n)>x^n-1\quad\Longrightarrow\quad f(x)\geqslant\sqrt[n]{x^n-1}\quad\text{for all }x>1\text{ and }n\in\mathbb{Z}_{>0}.$$

This yields

$$f(x)\geqslant x\quad\text{for every }x>1. \tag{5}$$

(Indeed, if $x>y>1$ then $x^n-y^n=(x-y)(x^{n-1}+x^{n-2}y+\cdots+y^n)>n(x-y)$, so for a large $n$ we have $x^n-1>y^n$ and thus $f(x)>y$.)

Now, $(1)$ and $(5)$ give $a^n=f(a)^n\geqslant f(a^n)\geqslant a^n$, so $f(a^n)=a^n$. Now, for $x>1$ let us choose $n\in\mathbb{Z}_{>0}$ such that $a^n-x>1$. Then by $(2)$ and $(5)$ we get

$$a^n=f(a^n)\geqslant f(x)+f(a^n-x)\geqslant x+(a^n-x)=a^n$$

and therefore $f(x)=x$ for $x>1$. Finally, for every $x\in\mathbb{Q}_{>0}$ and every $n\in\mathbb{Z}_{>0}$, from $(1)$ and $(3)$ we get

$$nf(x)=f(n)f(x)\geqslant f(nx)\geqslant nf(x),$$

which gives $f(nx)=nf(x)$. Therefore $f(m/n)=f(m)/n=m/n$ for all $m,n\in\mathbb{Z}_{>0}$.

### Comment

The condition $f(a)=a>1$ is essential. Indeed, for $b\geqslant 1$ the function $f(x)=bx^2$ satisfies $(1)$ and $(2)$ for all $x,y\in\mathbb{Q}_{>0}$, and it has a unique fixed point $1/b\leqslant 1$.



# <lo-sample/> WW.IMOSHL.2013.A4

Let $n$ be a positive integer, and consider a sequence $a_1,a_2,\ldots,a_n$ of positive integers. Extend it periodically to an infinite sequence $a_1,a_2,\ldots$ by defining $a_{n+i}=a_i$ for all $i\geqslant 1$. If

$$a_1\leqslant a_2\leqslant\cdots\leqslant a_n\leqslant a_1+n \tag{1}$$

and

$$a_{a_i}\leqslant n+i-1 \qquad\text{for }i=1,2,\ldots,n, \tag{2}$$

prove that

$$a_1+\cdots+a_n\leqslant n^2.$$

<small>

* domain:Alg
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

First, we claim that

$$a_i\leqslant n+i-1 \qquad\text{for }i=1,2,\ldots,n. \tag{3}$$

Assume contrariwise that $i$ is the smallest counterexample. From $a_n\geqslant a_{n-1}\geqslant\cdots\geqslant a_i\geqslant n+i$ and $a_{a_i}\leqslant n+i-1$, taking into account the periodicity of our sequence, it follows that

$$a_i\text{ cannot be congruent to }i,\ i+1,\ldots,n-1,\text{ or }n\pmod n. \tag{4}$$

Thus our assumption that $a_i\geqslant n+i$ implies the stronger statement that $a_i\geqslant 2n+1$, which by $a_1+n\geqslant a_n\geqslant a_i$ gives $a_1\geqslant n+1$. The minimality of $i$ then yields $i=1$, and $(4)$ becomes contradictory. This establishes our first claim.

In particular we now know that $a_1\leqslant n$. If $a_n\leqslant n$, then $a_1\leqslant\cdots\leqslant\cdots a_n\leqslant n$ and the desired inequality holds trivially. Otherwise, consider the number $t$ with $1\leqslant t\leqslant n-1$ such that

$$a_1\leqslant a_2\leqslant\ldots\leqslant a_t\leqslant n<a_{t+1}\leqslant\ldots\leqslant a_n. \tag{5}$$

Since $1\leqslant a_1\leqslant n$ and $a_{a_1}\leqslant n$ by $(2)$, we have $a_1\leqslant t$ and hence $a_n\leqslant n+t$. Therefore if for each positive integer $i$ we let $b_i$ be the number of indices $j\in\{t+1,\ldots,n\}$ satisfying $a_j\geqslant n+i$, we have

$$b_1\geqslant b_2\geqslant\ldots\geqslant b_t\geqslant b_{t+1}=0.$$

Next we claim that $a_i+b_i\leqslant n$ for $1\leqslant i\leqslant t$. Indeed, by $n+i-1\geqslant a_{a_i}$ and $a_i\leqslant n$, each $j$ with $a_j\geqslant n+i$ (thus $a_j>a_{a_i}$) belongs to $\{a_i+1,\ldots,n\}$, and for this reason $b_i\leqslant n-a_i$.

It follows from the definition of the $b_i$s and $(5)$ that

$$a_{t+1}+\ldots+a_n\leqslant n(n-t)+b_1+\ldots+b_t.$$

Adding $a_1+\ldots+a_t$ to both sides and using that $a_i+b_i\leqslant n$ for $1\leqslant i\leqslant t$, we get

$$a_1+a_2+\cdots+a_n\leqslant n(n-t)+nt=n^2$$

as we wished to prove.


## Solution-2

In the first quadrant of an infinite grid, consider the increasing “staircase” obtained by shading in dark the bottom $a_i$ cells of the $i$th column for $1 \leqslant i \leqslant n$. We will prove that there are at most $n^2$ dark cells.

To do it, consider the $n \times n$ square $S$ in the first quadrant with a vertex at the origin. Also consider the $n \times n$ square directly to the left of $S$. Starting from its lower left corner, shade in light the leftmost $a_j$ cells of the $j$th row for $1 \leqslant j \leqslant n$. Equivalently, the light shading is obtained by reflecting the dark shading across the line $x=y$ and translating it $n$ units to the left. The figure below illustrates this construction for the sequence $6,6,6,7,7,7,8,12,12,14$.

![](WW.IMOSHL.2013.A4A.png)

We claim that there is no cell in $S$ which is both dark and light. Assume, contrariwise, that there is such a cell in column $i$. Consider the highest dark cell in column $i$ which is inside $S$. Since it is above a light cell and inside $S$, it must be light as well. There are two cases:

*Case 1.* $a_i \leqslant n$

If $a_i \leqslant n$ then this dark and light cell is $(i,a_i)$, as highlighted in the figure. However, this is the $(n+i)$-th cell in row $a_i$, and we only shaded $a_{a_i}<n+i$ light cells in that row, a contradiction.

*Case 2.* $a_i \geqslant n+1$

If $a_i \geqslant n+1$, this dark and light cell is $(i,n)$. This is the $(n+i)$-th cell in row $n$ and we shaded $a_n \leqslant a_1+n$ light cells in this row, so we must have $i \leqslant a_1$. But $a_1 \leqslant a_{a_1} \leqslant n$ by $(1)$ and $(2)$, so $i \leqslant a_1$ implies $a_i \leqslant a_{a_1} \leqslant n$, contradicting our assumption.

We conclude that there are no cells in $S$ which are both dark and light. It follows that the number of shaded cells in $S$ is at most $n^2$.

Finally, observe that if we had a light cell to the right of $S$, then by symmetry we would have a dark cell above $S$, and then the cell $(n,n)$ would be dark and light. It follows that the number of light cells in $S$ equals the number of dark cells outside of $S$, and therefore the number of shaded cells in $S$ equals $a_1+\cdots+a_n$. The desired result follows.


## Solution-3

As in Solution 1, we first establish that $a_i \leqslant n+i-1$ for $1 \leqslant i \leqslant n$. Now define $c_i=\max(a_i,i)$ for $1 \leqslant i \leqslant n$ and extend the sequence $c_1,c_2,\ldots$ periodically modulo $n$. We claim that this sequence also satisfies the conditions of the problem.

For $1 \leqslant i<j \leqslant n$ we have $a_i \leqslant a_j$ and $i<j$, so $c_i \leqslant c_j$. Also $a_n \leqslant a_1+n$ and $n<1+n$ imply $c_n \leqslant c_1+n$. Finally, the definitions imply that $c_{c_i} \in \{a_{a_i},a_i,a_i-n,i\}$ so $c_{c_i} \leqslant n+i-1$ by $(2)$ and $(3)$. This establishes $(1)$ and $(2)$ for $c_1,c_2,\ldots$.

Our new sequence has the additional property that

$$c_i \geqslant i \qquad \text{for } i=1,2,\ldots,n, \tag{6}$$

which allows us to construct the following visualization: Consider $n$ equally spaced points on a circle, sequentially labelled $1,2,\ldots,n$ (mod $n$), so point $k$ is also labelled $n+k$. We draw arrows from vertex $i$ to vertices $i+1,\ldots,c_i$ for $1\leqslant i\leqslant n$, keeping in mind that $c_i\geqslant i$ by (6). Since $c_i\leqslant n+i-1$ by (3), no arrow will be drawn twice, and there is no arrow from a vertex to itself. The total number of arrows is

$$\text{number of arrows}=\sum_{i=1}^{n}(c_i-i)=\sum_{i=1}^{n}c_i-\binom{n+1}{2}$$

Now we show that we never draw both arrows $i\to j$ and $j\to i$ for $1\leqslant i<j\leqslant n$. Assume contrariwise. This means, respectively, that

$$i<j\leqslant c_i \qquad \text{and} \qquad j<n+i\leqslant c_j.$$

We have $n+i\leqslant c_j\leqslant c_1+n$ by (1), so $i\leqslant c_1$. Since $c_1\leqslant n$ by (3), this implies that $c_i\leqslant c_{c_1}\leqslant n$ using (1) and (3). But then, using (1) again, $j\leqslant c_i\leqslant n$ implies $c_j\leqslant c_{c_i}$, which combined with $n+i\leqslant c_j$ gives us that $n+i\leqslant c_{c_i}$. This contradicts (2).

This means that the number of arrows is at most $\binom{n}{2}$, which implies that

$$\sum_{i=1}^{n}c_i\leqslant\binom{n}{2}+\binom{n+1}{2}=n^2.$$

Recalling that $a_i\leqslant c_i$ for $1\leqslant i\leqslant n$, the desired inequality follows.

### Comment 1

We sketch an alternative proof by induction. Begin by verifying the initial case $n=1$ and the simple cases when $a_1=1$, $a_1=n$, or $a_n\leqslant n$. Then, as in Solution 1, consider the index $t$ such that $a_1\leqslant\cdots\leqslant a_t\leqslant n<a_{t+1}\leqslant\cdots\leqslant a_n$. Observe again that $a_1\leqslant t$. Define the sequence $d_1,\ldots,d_{n-1}$ by

$$d_i=\begin{cases}a_{i+1}-1&\text{if }i\leqslant t-1\\a_{i+1}-2&\text{if }i\geqslant t\end{cases}$$

and extend it periodically modulo $n-1$. One may verify that this sequence also satisfies the hypotheses of the problem. The induction hypothesis then gives $d_1+\cdots+d_{n-1}\leqslant(n-1)^2$, which implies that

$$\sum_{i=1}^{n}a_i=a_1+\sum_{i=2}^{t}(d_{i-1}+1)+\sum_{i=t+1}^{n}(d_{i-1}+2)\leqslant t+(t-1)+2(n-t)+(n-1)^2=n^2.$$

### Comment 2

One unusual feature of this problem is that there are many different sequences for which equality holds. The discovery of such *optimal sequences* is not difficult, and it is useful in guiding the steps of a proof.

In fact, Solution 2 gives a complete description of the optimal sequences. Start with any lattice path $P$ from the lower left to the upper right corner of the $n\times n$ square $S$ using only steps up and right, such that the total number of steps along the left and top edges of $S$ is at least $n$. Shade the cells of $S$ below $P$ dark, and the cells of $S$ above $P$ light. Now reflect the light shape across the line $x=y$ and shift it up $n$ units, and shade it dark. As Solution 2 shows, the dark region will then correspond to an optimal sequence, and every optimal sequence arises in this way.



# <lo-sample/> WW.IMOSHL.2013.A5

Let $\mathbb{Z}_{\geqslant 0}$ be the set of all nonnegative integers. Find all the functions $f:\mathbb{Z}_{\geqslant 0}\to\mathbb{Z}_{\geqslant 0}$ satisfying the relation

$$f(f(f(n)))=f(n+1)+1 \tag{*}$$

for all $n\in\mathbb{Z}_{\geqslant 0}$.

<small>

* domain:Alg
* source:Serbia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(n)=n+1$ for all $n$; or $f(n)=n+1$ for even $n$, $f(n)=n+5$ for $n\equiv 1\pmod 4$ and $f(n)=n-3$ for $n\equiv 3\pmod 4$.

</small>

## Solution-1

**Answer:** There are two such functions: $f(n)=n+1$ for all $n\in\mathbb{Z}_{\geqslant 0}$, and

$$f(n)=\begin{cases}
n+1, & n\equiv 0\pmod 4\ \text{or}\ n\equiv 2\pmod 4,\\
n+5, & n\equiv 1\pmod 4,\\
n-3, & n\equiv 3\pmod 4
\end{cases}
\qquad\text{for all }n\in\mathbb{Z}_{\geqslant 0}. \tag{1}$$

**Common Preamble**

Throughout all the solutions, we write $h^k(x)$ to abbreviate the $k$th iteration of function $h$, so $h^0$ is the identity function, and $h^k(x)=\underbrace{h(\ldots h}_{k\text{ times}}(x)\ldots))$ for $k\geqslant 1$.

**Solution.** To start, we get from $(*)$ that

$$f^4(n)=f(f^3(n))=f\bigl(f(n+1)+1\bigr)\quad\text{and}\quad f^4(n+1)=f^3(f(n+1))=f\bigl(f(n+1)+1\bigr)+1,$$

thus

$$f^4(n)+1=f^4(n+1). \tag{2}$$

I. Let us denote by $R_i$ the range of $f^i$; note that $R_0=\mathbb{Z}_{\geqslant 0}$ since $f^0$ is the identity function. Obviously, $R_0\supseteq R_1\supseteq\ldots$. Next, from $(2)$ we get that if $a\in R_4$ then also $a+1\in R_4$. This implies that $\mathbb{Z}_{\geqslant 0}\setminus R_4$ — and hence $\mathbb{Z}_{\geqslant 0}\setminus R_1$ — is finite. In particular, $R_1$ is unbounded.

Assume that $f(m)=f(n)$ for some distinct $m$ and $n$. Then from $(*)$ we obtain $f(m+1)=f(n+1)$; by an easy induction we then get that $f(m+c)=f(n+c)$ for every $c\geqslant 0$. So the function $f(k)$ is periodic with period $|m-n|$ for $k\geqslant m$, and thus $R_1$ should be bounded, which is false. So, $f$ is injective.

II. Denote now $S_i=R_{i-1}\setminus R_i$; all these sets are finite for $i\leqslant 4$. On the other hand, by the injectivity we have $n\in S_i\iff f(n)\in S_{i+1}$. By the injectivity again, $f$ implements a bijection between $S_i$ and $S_{i+1}$, thus $|S_1|=|S_2|=\ldots$; denote this common cardinality by $k$. If $0\in R_3$ then $0=f(f(f(n)))$ for some $n$, thus from $(*)$ we get $f(n+1)=-1$ which is impossible. Therefore $0\in R_0\setminus R_3=S_1\cup S_2\cup S_3$, thus $k\geqslant 1$.

Next, let us describe the elements $b$ of $R_0\setminus R_3=S_1\cup S_2\cup S_3$. We claim that each such element satisfies at least one of three conditions $(i)$ $b=0$, $(ii)$ $b=f(0)+1$, and $(iii)$ $b-1\in S_1$. Otherwise $b-1\in\mathbb{Z}_{\geqslant 0}$, and there exists some $n>0$ such that $f(n)=b-1$; but then $f^3(n-1)=f(n)+1=b$, so $b\in R_3$.

This yields

$$3k=|S_1\cup S_2\cup S_3|\leqslant 1+1+|S_1|=k+2,$$

or $k\leqslant 1$. Therefore $k=1$, and the inequality above comes to equality. So we have $S_1=\{a\}$, $S_2=\{f(a)\}$, and $S_3=\{f^2(a)\}$ for some $a\in\mathbb{Z}_{\geqslant 0}$, and each one of the three options $(i)$, $(ii)$, and $(iii)$ should be realized exactly once, which means that

$$\{a,f(a),f^2(a)\}=\{0,a+1,f(0)+1\}. \tag{3}$$

III. From $(3)$, we get $a+1\in\{f(a),f^2(a)\}$ (the case $a+1=a$ is impossible). If $a+1=f^2(a)$ then we have $f(a+1)=f^3(a)=f(a+1)+1$ which is absurd. Therefore

$$f(a)=a+1. \tag{4}$$

Next, again from $(3)$ we have $0\in\{a,f^2(a)\}$. Let us consider these two cases separately.

*Case 1.* Assume that $a=0$, then $f(0)=f(a)=a+1=1$. Also from $(3)$ we get $f(1)=f^2(a)=f(0)+1=2$. Now, let us show that $f(n)=n+1$ by induction on $n$; the base cases $n\leqslant 1$ are established. Next, if $n\geqslant 2$ then the induction hypothesis implies

$$n+1=f(n-1)+1=f^3(n-2)=f^2(n-1)=f(n),$$

establishing the step. In this case we have obtained the first of two answers; checking that is satisfies $(*)$ is straightforward.

*Case 2.* Assume now that $f^2(a)=0$; then by $(3)$ we get $a=f(0)+1$. By $(4)$ we get $f(a+1)=f^2(a)=0$, then $f(0)=f^3(a)=f(a+1)+1=1$, hence $a=f(0)+1=2$ and $f(2)=3$ by $(4)$. To summarize,

$$f(0)=1,\quad f(2)=3,\quad f(3)=0.$$

Now let us prove by induction on $m$ that $(1)$ holds for all $n=4k,4k+2,4k+3$ with $k\leqslant m$ and for all $n=4k+1$ with $k<m$. The base case $m=0$ is established above. For the step, assume that $m\geqslant 1$. From $(*)$ we get $f^3(4m-3)=f(4m-2)+1=4m$. Next, by $(2)$ we have

$$f(4m)=f^4(4m-3)=f^4(4m-4)+1=f^3(4m-3)+1=4m+1.$$

Then by the induction hypothesis together with $(*)$ we successively obtain

$$\begin{aligned}
f(4m-3)&=f^3(4m-1)=f(4m)+1=4m+2,\\
f(4m+2)&=f^3(4m-4)=f(4m-3)+1=4m+3,\\
f(4m+3)&=f^3(4m-3)=f(4m-2)+1=4m,
\end{aligned}$$

thus finishing the induction step.

Finally, it is straightforward to check that the constructed function works:

$$\begin{aligned}
f^3(4k)&=4k+7=f(4k+1)+1, & f^3(4k+1)&=4k+4=f(4k+2)+1,\\
f^3(4k+2)&=4k+1=f(4k+3)+1, & f^3(4k+3)&=4k+6=f(4k+4)+1.
\end{aligned}$$


## Solution-2

**Answer:** There are two such functions: $f(n)=n+1$ for all $n\in\mathbb{Z}_{\geqslant 0}$, and

$$f(n)=\begin{cases}
n+1, & n\equiv 0\pmod 4\ \text{or}\ n\equiv 2\pmod 4,\\
n+5, & n\equiv 1\pmod 4,\\
n-3, & n\equiv 3\pmod 4
\end{cases}
\qquad\text{for all }n\in\mathbb{Z}_{\geqslant 0}. \tag{1}$$

**Common Preamble**

Throughout all the solutions, we write $h^k(x)$ to abbreviate the $k$th iteration of function $h$, so $h^0$ is the identity function, and $h^k(x)=\underbrace{h(\ldots h}_{k\text{ times}}(x)\ldots))$ for $k\geqslant 1$.

**Solution.** I. For convenience, let us introduce the function $g(n)=f(n)+1$. Substituting $f(n)$ instead of $n$ into $(*)$ we obtain

$$f^4(n)=f\bigl(f(n)+1\bigr)+1,\quad\text{or}\quad f^4(n)=g^2(n). \tag{5}$$

Applying $f$ to both parts of $(*)$ and using $(5)$ we get

$$f^4(n)+1=f\bigl(f(n+1)+1\bigr)+1=f^4(n+1). \tag{6}$$

Thus, if $g^2(0)=f^4(0)=c$ then an easy induction on $n$ shows that

$$g^2(n)=f^4(n)=n+c,\qquad n\in\mathbb{Z}_{\geqslant 0}. \tag{7}$$

This relation implies that both $f$ and $g$ are injective: if, say, $f(m)=f(n)$ then $m+c=f^4(m)=f^4(n)=n+c$. Next, since $g(n)\geqslant 1$ for every $n$, we have $c=g^2(0)\geqslant 1$. Thus from (7) again we obtain $f(n)\ne n$ and $g(n)\ne n$ for all $n\in\mathbb Z_{\geqslant 0}$.

II. Next, application of $f$ and $g$ to (7) yields

$$f(n+c)=f^5(n)=f^4(f(n))=f(n)+c\quad\text{and}\quad g(n+c)=g^3(n)=g(n)+c. \tag{8}$$

In particular, this means that if $m\equiv n\pmod c$ then $f(m)\equiv f(n)\pmod c$. Conversely, if $f(m)\equiv f(n)\pmod c$ then we get $m+c=f^4(m)\equiv f^4(n)=n+c\pmod c$. Thus,

$$m\equiv n\pmod c\iff f(m)\equiv f(n)\pmod c\iff g(m)\equiv g(n)\pmod c. \tag{9}$$

Now, let us introduce the function $\delta(n)=f(n)-n=g(n)-n-1$. Set

$$S=\sum_{n=0}^{c-1}\delta(n).$$

Using (8), we get that for every complete residue system $n_1,\ldots,n_c$ modulo $c$ we also have

$$S=\sum_{i=1}^{c}\delta(n_i).$$

By (9), we get that $\{f^k(n):n=0,\ldots,c-1\}$ and $\{g^k(n):n=0,\ldots,c-1\}$ are complete residue systems modulo $c$ for all $k$. Thus we have

$$c^2=\sum_{n=0}^{c-1}(f^4(n)-n)=\sum_{k=0}^{3}\sum_{n=0}^{c-1}(f^{k+1}(n)-f^k(n))=\sum_{k=0}^{3}\sum_{n=0}^{c-1}\delta(f^k(n))=4S$$

and similarly

$$c^2=\sum_{n=0}^{c-1}(g^2(n)-n)=\sum_{k=0}^{1}\sum_{n=0}^{c-1}(g^{k+1}(n)-g^k(n))=\sum_{k=0}^{1}\sum_{n=0}^{c-1}(\delta(g^k(n))+1)=2S+2c.$$

Therefore $c^2=4S=2\cdot 2S=2(c^2-2c)$, or $c^2=4c$. Since $c\ne 0$, we get $c=4$. Thus, in view of (8) it is sufficient to determine the values of $f$ on the numbers $0,1,2,3$.

III. Let $d=g(0)\geqslant 1$. Then $g(d)=g^2(0)=0+c=4$. Now, if $d\geqslant 4$, then we would have $g(d-4)=g(d)-4=0$ which is impossible. Thus $d\in\{1,2,3\}$. If $d=1$ then we have $f(0)=g(0)-1=0$ which is impossible since $f(n)\ne n$ for all $n$. If $d=3$ then $g(3)=g^2(0)=4$ and hence $f(3)=3$ which is also impossible. Thus $g(0)=2$ and hence $g(2)=g^2(0)=4$.

Next, if $g(1)=1+4k$ for some integer $k$, then $5=g^2(1)=g(1+4k)=g(1)+4k=1+8k$ which is impossible. Thus, since $\{g(n):n=0,1,2,3\}$ is a complete residue system modulo $4$, we get $g(1)=3+4k$ and hence $g(3)=g^2(1)-4k=5-4k$, leading to $k=0$ or $k=1$. So, we obtain either

$$f(0)=1,\ f(1)=2,\ f(2)=3,\ f(3)=4,\quad\text{or}\quad f(0)=1,\ f(1)=6,\ f(2)=3,\ f(3)=0,$$

thus arriving to the two functions listed in the answer.

Finally, one can check that these two function work as in Solution 1. One may simplify the checking by noticing that (8) allows us to reduce it to $n=0,1,2,3$.



# <lo-sample/> WW.IMOSHL.2013.A6

Let $m \neq 0$ be an integer. Find all polynomials $P(x)$ with real coefficients such that

$$(x^3-mx^2+1)P(x+1)+(x^3+mx^2+1)P(x-1)=2(x^3-mx+1)P(x) \tag{1}$$

for all real numbers $x$.

<small>

* domain:Alg
* source:Serbia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$P(x)=tx$ for any real number $t$.

</small>

## Solution-1

**Answer:** $P(x)=tx$ for any real number $t$.

Let $P(x)=a_nx^n+\cdots+a_0x^0$ with $a_n\neq 0$. Comparing the coefficients of $x^{n+1}$ on both sides gives $a_n(n-2m)(n-1)=0$, so $n=1$ or $n=2m$.

If $n=1$, one easily verifies that $P(x)=x$ is a solution, while $P(x)=1$ is not. Since the given condition is linear in $P$, this means that the linear solutions are precisely $P(x)=tx$ for $t\in\mathbb R$.

Now assume that $n=2m$. The polynomial $xP(x+1)-(x+1)P(x)=(n-1)a_nx^n+\cdots$ has degree $n$, and therefore it has at least one (possibly complex) root $r$. If $r\notin\{0,-1\}$, define $k=P(r)/r=P(r+1)/(r+1)$. If $r=0$, let $k=P(1)$. If $r=-1$, let $k=-P(-1)$. We now consider the polynomial $S(x)=P(x)-kx$. It also satisfies $(1)$ because $P(x)$ and $kx$ satisfy it. Additionally, it has the useful property that $r$ and $r+1$ are roots.

Let $A(x)=x^3-mx^2+1$ and $B(x)=x^3+mx^2+1$. Plugging in $x=s$ into $(1)$ implies that:

If $s-1$ and $s$ are roots of $S$ and $s$ is not a root of $A$, then $s+1$ is a root of $S$.

If $s$ and $s+1$ are roots of $S$ and $s$ is not a root of $B$, then $s-1$ is a root of $S$.

Let $a\geqslant 0$ and $b\geqslant 1$ be such that $r-a,r-a+1,\ldots,r,r+1,\ldots,r+b-1,r+b$ are roots of $S$, while $r-a-1$ and $r+b+1$ are not. The two statements above imply that $r-a$ is a root of $B$ and $r+b$ is a root of $A$.

Since $r-a$ is a root of $B(x)$ and of $A(x+a+b)$, it is also a root of their greatest common divisor $C(x)$ as integer polynomials. If $C(x)$ was a non-trivial divisor of $B(x)$, then $B$ would have a rational root $\alpha$. Since the first and last coefficients of $B$ are $1$, $\alpha$ can only be $1$ or $-1$; but $B(-1)=m>0$ and $B(1)=m+2>0$ since $n=2m$.

Therefore $B(x)=A(x+a+b)$. Writing $c=a+b\geqslant 1$ we compute

$$0=A(x+c)-B(x)=(3c-2m)x^2+c(3c-2m)x+c^2(c-m).$$

Then we must have $3c-2m=c-m=0$, which gives $m=0$, a contradiction. We conclude that $f(x)=tx$ is the only solution.


## Solution-2

**Answer:** $P(x)=tx$ for any real number $t$.

Multiplying $(1)$ by $x$, we rewrite it as

$$x(x^3-mx^2+1)P(x+1)+x(x^3+mx^2+1)P(x-1)=[(x+1)+(x-1)](x^3-mx+1)P(x).$$

After regrouping, it becomes

$$(x^3-mx^2+1)Q(x)=(x^3+mx^2+1)Q(x-1), \tag{2}$$

where $Q(x)=xP(x+1)-(x+1)P(x)$. If $\deg P\geqslant 2$ then $\deg Q=\deg P$, so $Q(x)$ has a finite multiset of complex roots, which we denote $R_Q$. Each root is taken with its multiplicity. Then the multiset of complex roots of $Q(x-1)$ is $R_Q+1=\{z+1:z\in R_Q\}$.

Let $\{x_1,x_2,x_3\}$ and $\{y_1,y_2,y_3\}$ be the multisets of roots of the polynomials $A(x)=x^3-mx^2+1$ and $B(x)=x^3+mx^2+1$, respectively. From (2) we get the equality of multisets

$$\{x_1,x_2,x_3\}\cup R_Q=\{y_1,y_2,y_3\}\cup(R_Q+1).$$

For every $r\in R_Q$, since $r+1$ is in the set of the right hand side, we must have $r+1\in R_Q$ or $r+1=x_i$ for some $i$. Similarly, since $r$ is in the set of the left hand side, either $r-1\in R_Q$ or $r=y_i$ for some $i$. This implies that, possibly after relabelling $y_1$, $y_2$, $y_3$, all the roots of (2) may be partitioned into three chains of the form $\{y_i,y_i+1,\ldots,y_i+k_i=x_i\}$ for $i=1,2,3$ and some integers $k_1,k_2,k_3\geqslant 0$.

Now we analyze the roots of the polynomial $A_a(x)=x^3+ax^2+1$. Using calculus or elementary methods, we find that the local extrema of $A_a(x)$ occur at $x=0$ and $x=-2a/3$; their values are $A_a(0)=1>0$ and $A_a(-2a/3)=1+4a^3/27$, which is positive for integers $a\geqslant -1$ and negative for integers $a\leqslant -2$. So when $a\in\mathbb Z$, $A_a$ has three real roots if $a\leqslant -2$ and one if $a\geqslant -1$.

Now, since $y_i-x_i\in\mathbb Z$ for $i=1,2,3$, the cubics $A_m$ and $A_{-m}$ must have the same number of real roots. The previous analysis then implies that $m=1$ or $m=-1$. Therefore the real root $\alpha$ of $A_1(x)=x^3+x^2+1$ and the real root $\beta$ of $A_{-1}(x)=x^3-x^2+1$ must differ by an integer. But this is impossible, because $A_1(-\frac32)=-\frac18$ and $A_1(-1)=1$ so $-1.5<\alpha<-1$, while $A_{-1}(-1)=-1$ and $A_{-1}(-\frac12)=\frac58$, so $-1<\beta<-0.5$.

It follows that $\deg P\leqslant 1$. Then, as shown in Solution 1, we conclude that the solutions are $P(x)=tx$ for all real numbers $t$.



# <lo-sample/> WW.IMOSHL.2013.C1

Let $n$ be a positive integer. Find the smallest integer $k$ with the following property: Given any real numbers $a_1,\ldots,a_d$ such that $a_1+a_2+\cdots+a_d=n$ and $0\leqslant a_i\leqslant 1$ for $i=1,2,\ldots,d$, it is possible to partition these numbers into $k$ groups (some of which may be empty) such that the sum of the numbers in each group is at most $1$.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=2n-1$.

</small>

## Solution-1

**Answer:** $k=2n-1$.

If $d=2n-1$ and $a_1=\cdots=a_{2n-1}=n/(2n-1)$, then each group in such a partition can contain at most one number, since $2n/(2n-1)>1$. Therefore $k\geqslant 2n-1$. It remains to show that a suitable partition into $2n-1$ groups always exists.

We proceed by induction on $d$. For $d\leqslant 2n-1$ the result is trivial. If $d\geqslant 2n$, then since

$$(a_1+a_2)+\ldots+(a_{2n-1}+a_{2n})\leqslant n$$

we may find two numbers $a_i,a_{i+1}$ such that $a_i+a_{i+1}\leqslant 1$. We “merge” these two numbers into one new number $a_i+a_{i+1}$. By the induction hypothesis, a suitable partition exists for the $d-1$ numbers $a_1,\ldots,a_{i-1},a_i+a_{i+1},a_{i+2},\ldots,a_d$. This induces a suitable partition for $a_1,\ldots,a_d$.


## Solution-2

**Answer:** $k=2n-1$.

We will show that it is even possible to split the sequence $a_1,\ldots,a_d$ into $2n-1$ *contiguous* groups so that the sum of the numbers in each groups does not exceed $1$. Consider a segment $S$ of length $n$, and partition it into segments $S_1,\ldots,S_d$ of lengths $a_1,\ldots,a_d$, respectively, as shown below. Consider a second partition of $S$ into $n$ equal parts by $n-1$ “empty dots”.

![](WW.IMOSHL.2013.C1A.png)

Assume that the $n-1$ empty dots are in segments $S_{i_1},\ldots,S_{i_{n-1}}$. (If a dot is on the boundary of two segments, we choose the right segment). These $n-1$ segments are distinct because they have length at most $1$. Consider the partition:

$$\{a_1,\ldots,a_{i_1-1}\},\{a_{i_1}\},\{a_{i_1+1},\ldots,a_{i_2-1}\},\{a_{i_2}\},\ldots\{a_{i_{n-1}}\},\{a_{i_{n-1}+1},\ldots,a_d\}.$$

In the example above, this partition is $\{a_1,a_2\},\{a_3\},\{a_4,a_5\},\{a_6\},\varnothing,\{a_7\},\{a_8,a_9,a_{10}\}$. We claim that in this partition, the sum of the numbers in this group is at most $1$.

For the sets $\{a_{i_t}\}$ this is obvious since $a_{i_t}\leqslant 1$. For the sets $\{a_{i_t}+1,\ldots,a_{i_{t+1}-1}\}$ this follows from the fact that the corresponding segments lie between two neighboring empty dots, or between an endpoint of $S$ and its nearest empty dot. Therefore the sum of their lengths cannot exceed $1$.


## Solution-3

**Answer:** $k=2n-1$.

First put all numbers greater than $\frac12$ in their own groups. Then, form the remaining groups as follows: For each group, add new $a_i$s one at a time until their sum exceeds $\frac12$. Since the last summand is at most $\frac12$, this group has sum at most $1$. Continue this procedure until we have used all the $a_i$s. Notice that the last group may have sum less than $\frac12$. If the sum of the numbers in the last two groups is less than or equal to $1$, we merge them into one group. In the end we are left with $m$ groups. If $m=1$ we are done. Otherwise the first $m-2$ have sums greater than $\frac12$ and the last two have total sum greater than $1$. Therefore $n>(m-2)/2+1$ so $m\leqslant 2n-1$ as desired.

### Comment 1

The original proposal asked for the minimal value of $k$ when $n=2$.

### Comment 2

More generally, one may ask the same question for real numbers between $0$ and $1$ whose sum is a real number $r$. In this case the smallest value of $k$ is $k=\lceil 2r\rceil-1$, as Solution 3 shows.

Solutions 1 and 2 lead to the slightly weaker bound $k\leqslant 2\lceil r\rceil-1$. This is actually the optimal bound for partitions into *consecutive* groups, which are the ones contemplated in these two solutions. To see this, assume that $r$ is not an integer and let $c=(r+1-\lceil r\rceil)/(1+\lceil r\rceil)$. One easily checks that $0<c<\frac12$ and $\lceil r\rceil(2c)+(\lceil r\rceil-1)(1-c)=r$, so the sequence

$$2c,\,1-c,\,2c,\,1-c,\,\ldots,\,1-c,\,2c$$

of $2\lceil r\rceil-1$ numbers satisfies the given conditions. For this sequence, the only suitable partition into consecutive groups is the trivial partition, which requires $2\lceil r\rceil-1$ groups.



# <lo-sample/> WW.IMOSHL.2013.C2

In the plane, $2013$ red points and $2014$ blue points are marked so that no three of the marked points are collinear. One needs to draw $k$ lines not passing through the marked points and dividing the plane into several regions. The goal is to do it in such a way that no region contains points of both colors.

Find the minimal value of $k$ such that the goal is attainable for every possible configuration of $4027$ points.

<small>

* domain:Comb
* source:Australia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=2013$.

</small>

## Solution-1

**Answer:** $k=2013$.

Firstly, let us present an example showing that $k\geqslant 2013$. Mark $2013$ red and $2013$ blue points on some circle alternately, and mark one more blue point somewhere in the plane. The circle is thus split into $4026$ arcs, each arc having endpoints of different colors. Thus, if the goal is reached, then each arc should intersect some of the drawn lines. Since any line contains at most two points of the circle, one needs at least $4026/2=2013$ lines.

It remains to prove that one can reach the goal using $2013$ lines. First of all, let us mention that for every two points $A$ and $B$ having the same color, one can draw two lines separating these points from all other ones. Namely, it suffices to take two lines parallel to $AB$ and lying on different sides of $AB$ sufficiently close to it: the only two points between these lines will be $A$ and $B$.

Now, let $P$ be the convex hull of all marked points. Two cases are possible.

*Case 1.* Assume that $P$ has a red vertex $A$. Then one may draw a line separating $A$ from all the other points, pair up the other $2012$ red points into $1006$ pairs, and separate each pair from the other points by two lines. Thus, $2013$ lines will be used.

*Case 2.* Assume now that all the vertices of $P$ are blue. Consider any two consecutive vertices of $P$, say $A$ and $B$. One may separate these two points from the others by a line parallel to $AB$. Then, as in the previous case, one pairs up all the other $2012$ blue points into $1006$ pairs, and separates each pair from the other points by two lines. Again, $2013$ lines will be used.

### Comment 1

Instead of considering the convex hull, one may simply take a line containing two marked points $A$ and $B$ such that all the other marked points are on one side of this line. If one of $A$ and $B$ is red, then one may act as in Case $1$; otherwise both are blue, and one may act as in Case $2$.


## Solution-2

**Answer:** $k=2013$.

Let us present a different proof of the fact that $k=2013$ suffices. In fact, we will prove a more general statement:

*If $n$ points in the plane, no three of which are collinear, are colored in red and blue arbitrarily, then it suffices to draw $\lfloor n/2\rfloor$ lines to reach the goal.*

We proceed by induction on $n$. If $n\leqslant 2$ then the statement is obvious. Now assume that $n\geqslant 3$, and consider a line $\ell$ containing two marked points $A$ and $B$ such that all the other marked points are on one side of $\ell$; for instance, any line containing a side of the convex hull works.

Remove for a moment the points $A$ and $B$. By the induction hypothesis, for the remaining configuration it suffices to draw $\lfloor n/2\rfloor-1$ lines to reach the goal. Now return the points $A$ and $B$ back. Three cases are possible.

*Case 1.* If $A$ and $B$ have the same color, then one may draw a line parallel to $\ell$ and separating $A$ and $B$ from the other points. Obviously, the obtained configuration of $\lfloor n/2\rfloor$ lines works.

*Case 2.* If $A$ and $B$ have different colors, but they are separated by some drawn line, then again the same line parallel to $\ell$ works.

*Case 3.* Finally, assume that $A$ and $B$ have different colors and lie in one of the regions defined by the drawn lines. By the induction assumption, this region contains no other points of one of the colors — without loss of generality, the only blue point it contains is $A$. Then it suffices to draw a line separating $A$ from all other points.

Thus the step of the induction is proved.

### Comment 2

One may ask a more general question, replacing the numbers $2013$ and $2014$ by any positive integers $m$ and $n$, say with $m\leqslant n$. Denote the answer for this problem by $f(m,n)$.

One may show along the lines of Solution 1 that $m\leqslant f(m,n)\leqslant m+1$; moreover, if $m$ is even then $f(m,n)=m$. On the other hand, for every odd $m$ there exists an $N$ such that $f(m,n)=m$ for all $m\leqslant n\leqslant N$, and $f(m,n)=m+1$ for all $n>N$.



# <lo-sample/> WW.IMOSHL.2013.C3

A crazy physicist discovered a new kind of particle which he called an *imon*, after some of them mysteriously appeared in his lab. Some pairs of imons in the lab can be *entangled*, and each imon can participate in many entanglement relations. The physicist has found a way to perform the following two kinds of operations with these particles, one operation at a time.

(i) If some imon is entangled with an odd number of other imons in the lab, then the physicist can destroy it.

(ii) At any moment, he may double the whole family of imons in his lab by creating a copy $I'$ of each imon $I$. During this procedure, the two copies $I'$ and $J'$ become entangled if and only if the original imons $I$ and $J$ are entangled, and each copy $I'$ becomes entangled with its original imon $I$; no other entanglements occur or disappear at this moment.

Prove that the physicist may apply a sequence of such operations resulting in a family of imons, no two of which are entangled.

<small>

* domain:Comb
* source:Japan
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us consider a graph with the imons as vertices, and two imons being connected if and only if they are entangled. Recall that a *proper coloring* of a graph $G$ is a coloring of its vertices in several colors so that every two connected vertices have different colors.

*Lemma.* Assume that a graph $G$ admits a proper coloring in $n$ colors ($n>1$). Then one may perform a sequence of operations resulting in a graph which admits a proper coloring in $n-1$ colors.

*Proof.* Let us apply repeatedly operation (i) to any appropriate vertices while it is possible. Since the number of vertices decreases, this process finally results in a graph where all the degrees are even. Surely this graph also admits a proper coloring in $n$ colors $1,\ldots,n$; let us fix this coloring.

Now apply the operation (ii) to this graph. A proper coloring of the resulting graph in $n$ colors still exists: one may preserve the colors of the original vertices and color the vertex $I'$ in a color $k+1\pmod n$ if the vertex $I$ has color $k$. Then two connected original vertices still have different colors, and so do their two connected copies. On the other hand, the vertices $I$ and $I'$ have different colors since $n>1$.

All the degrees of the vertices in the resulting graph are odd, so one may apply operation (i) to delete consecutively all the vertices of color $n$ one by one; no two of them are connected by an edge, so their degrees do not change during the process. Thus, we obtain a graph admitting a proper coloring in $n-1$ colors, as required. The lemma is proved.

Now, assume that a graph $G$ has $n$ vertices; then it admits a proper coloring in $n$ colors. Applying repeatedly the lemma we finally obtain a graph admitting a proper coloring in one color, that is — a graph with no edges, as required.


## Solution-2

Again, we will use the graph language.

I. We start with the following observation.

*Lemma.* Assume that a graph $G$ contains an isolated vertex $A$, and a graph $G^\circ$ is obtained from $G$ by deleting this vertex. Then, if one can apply a sequence of operations which makes a graph with no edges from $G^\circ$, then such a sequence also exists for $G$.

*Proof.* Consider any operation applicable to $G^\circ$ resulting in a graph $G_1^\circ$; then there exists a sequence of operations applicable to $G$ and resulting in a graph $G_1$ differing from $G_1^\circ$ by an addition of an isolated vertex $A$. Indeed, if this operation is of type (i), then one may simply repeat it in $G$.

Otherwise, the operation is of type $(ii)$, and one may apply it to $G$ and then delete the vertex $A'$ (it will have degree $1$).

Thus one may change the process for $G^\circ$ into a corresponding process for $G$ step by step.

In view of this lemma, if at some moment a graph contains some isolated vertex, then we may simply delete it; let us call this operation $(iii)$.

II. Let $V=\{A_1^0,\ldots,A_n^0\}$ be the vertices of the initial graph. Let us describe which graphs can appear during our operations. Assume that operation $(ii)$ was applied $m$ times. If these were the only operations applied, then the resulting graph $G_n^m$ has the set of vertices which can be enumerated as

$$V_n^m=\{A_i^j:1\leqslant i\leqslant n,\ 0\leqslant j\leqslant 2^m-1\},$$

where $A_i^0$ is the common “ancestor” of all the vertices $A_i^j$, and the binary expansion of $j$ (adjoined with some zeroes at the left to have $m$ digits) “keeps the history” of this vertex: the $d$th digit from the right is $0$ if at the $d$th doubling the ancestor of $A_i^j$ was in the original part, and this digit is $1$ if it was in the copy.

Next, the two vertices $A_i^j$ and $A_k^\ell$ in $G_n^m$ are connected with an edge exactly if either (1) $j=\ell$ and there was an edge between $A_i^0$ and $A_k^0$ (so these vertices appeared at the same application of operation $(ii)$); or (2) $i=k$ and the binary expansions of $j$ and $\ell$ differ in exactly one digit (so their ancestors became connected as a copy and the original vertex at some application of $(ii)$).

Now, if some operations $(i)$ were applied during the process, then simply some vertices in $G_n^m$ disappeared. So, in any case the resulting graph is some induced subgraph of $G_n^m$.

III. Finally, we will show that from each (not necessarily induced) subgraph of $G_n^m$ one can obtain a graph with no vertices by applying operations $(i)$, $(ii)$ and $(iii)$. We proceed by induction on $n$; the base case $n=0$ is trivial.

For the induction step, let us show how to apply several operations so as to obtain a graph containing no vertices of the form $A_n^j$ for $j\in\mathbb Z$. We will do this in three steps.

*Step 1.* We apply repeatedly operation $(i)$ to any appropriate vertices while it is possible. In the resulting graph, all vertices have even degrees.

*Step 2.* Apply operation $(ii)$ obtaining a subgraph of $G_n^{m+1}$ with all degrees being odd. In this graph, we delete one by one all the vertices $A_n^j$ where the sum of the binary digits of $j$ is even; it is possible since there are no edges between such vertices, so all their degrees remain odd. After that, we delete all isolated vertices.

*Step 3.* Finally, consider any remaining vertex $A_n^j$ (then the sum of digits of $j$ is odd). If its degree is odd, then we simply delete it. Otherwise, since $A_n^j$ is not isolated, we consider any vertex adjacent to it. It has the form $A_k^j$ for some $k<n$ (otherwise it would have the form $A_n^\ell$, where $\ell$ has an even digit sum; but any such vertex has already been deleted at Step 2). No neighbor of $A_k^j$ was deleted at Steps 2 and 3, so it has an odd degree. Then we successively delete $A_k^j$ and $A_n^j$.

Notice that this deletion does not affect the applicability of this step to other vertices, since no two vertices $A_i^j$ and $A_k^\ell$ for different $j$, $\ell$ with odd digit sum are connected with an edge. Thus we will delete all the remaining vertices of the form $A_n^j$, obtaining a subgraph of $G_{n-1}^{m+1}$. The application of the induction hypothesis finishes the proof.

### Comment

In fact, the graph $G_n^m$ is a Cartesian product of $G$ and the graph of an $m$-dimensional hypercube.



# <lo-sample/> WW.IMOSHL.2013.C4

Let $n$ be a positive integer, and let $A$ be a subset of $\{1,\ldots,n\}$. An *$A$-partition of $n$ into $k$ parts* is a representation of $n$ as a sum $n=a_1+\cdots+a_k$, where the parts $a_1,\ldots,a_k$ belong to $A$ and are not necessarily distinct. The *number of different parts* in such a partition is the number of (distinct) elements in the set $\{a_1,a_2,\ldots,a_k\}$.

We say that an $A$-partition of $n$ into $k$ parts is *optimal* if there is no $A$-partition of $n$ into $r$ parts with $r<k$. Prove that any optimal $A$-partition of $n$ contains at most $\sqrt[3]{6n}$ different parts.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If there are no $A$-partitions of $n$, the result is vacuously true. Otherwise, let $k_{\min}$ be the minimum number of parts in an $A$-partition of $n$, and let $n=a_1+\cdots+a_{k_{\min}}$ be an optimal partition. Denote by $s$ the number of different parts in this partition, so we can write $S=\{a_1,\ldots,a_{k_{\min}}\}=\{b_1,\ldots,b_s\}$ for some pairwise different numbers $b_1<\cdots<b_s$ in $A$.

If $s>\sqrt[3]{6n}$, we will prove that there exist subsets $X$ and $Y$ of $S$ such that $|X|<|Y|$ and $\sum_{x\in X}x=\sum_{y\in Y}y$. Then, deleting the elements of $Y$ from our partition and adding the elements of $X$ to it, we obtain an $A$-partition of $n$ into less than $k_{\min}$ parts, which is the desired contradiction.

For each positive integer $k\leqslant s$, we consider the $k$-element subset

$$S^k_{1,0}:=\{b_1,\ldots,b_k\}$$

as well as the following $k$-element subsets $S^k_{i,j}$ of $S$:

$$S^k_{i,j}:=\{b_1,\ldots,b_{k-i},b_{k-i+j+1},b_{s-i+2},\ldots,b_s\},\quad i=1,\ldots,k,\quad j=1,\ldots,s-k.$$

Pictorially, if we represent the elements of $S$ by a sequence of dots in increasing order, and represent a subset of $S$ by shading in the appropriate dots, we have:

![](WW.IMOSHL.2013.C4A.png)

Denote by $\Sigma^k_{i,j}$ the sum of elements in $S^k_{i,j}$. Clearly, $\Sigma^k_{1,0}$ is the minimum sum of a $k$-element subset of $S$. Next, for all appropriate indices $i$ and $j$ we have

$$\Sigma^k_{i,j}=\Sigma^k_{i,j+1}+b_{k-i+j+1}-b_{k-i+j+2}<\Sigma^k_{i,j+1}\quad\text{and}\quad\Sigma^k_{i,s-k}=\Sigma^k_{i+1,1}+b_{k-i}-b_{k-i+1}<\Sigma^k_{i+1,1}.$$

Therefore

$$1\leqslant\Sigma^k_{1,0}<\Sigma^k_{1,1}<\Sigma^k_{1,2}<\cdots<\Sigma^k_{1,s-k}<\Sigma^k_{2,1}<\cdots<\Sigma^k_{2,s-k}<\Sigma^k_{3,1}<\cdots<\Sigma^k_{k,s-k}\leqslant n.$$

To see this in the picture, we start with the $k$ leftmost points marked. At each step, we look for the rightmost point which can move to the right, and move it one unit to the right. We continue until the $k$ rightmost points are marked. As we do this, the corresponding sums clearly increase.

For each $k$ we have found $k(s-k)+1$ different integers of the form $\Sigma^k_{i,j}$ between $1$ and $n$. As we vary $k$, the total number of integers we are considering is

$$\sum_{k=1}^{s}\bigl(k(s-k)+1\bigr)=s\cdot\frac{s(s+1)}{2}-\frac{s(s+1)(2s+1)}{6}+s=\frac{s(s^2+5)}{6}>\frac{s^3}{6}>n.$$

Since they are between $1$ and $n$, at least two of these integers are equal. Consequently, there exist $1\leqslant k<k'\leqslant s$ and $X=S^k_{i,j}$ as well as $Y=S^{k'}_{i',j'}$ such that

$$\sum_{x\in X}x=\sum_{y\in Y}y,\quad\text{but}\quad |X|=k<k'=|Y|,$$

as required. The result follows.


## Solution-2

Assume, to the contrary, that the statement is false, and choose the minimum number $n$ for which it fails. So there exists a set $A \subseteq \{1,\ldots,n\}$ together with an optimal $A$-partition $n=a_1+\cdots+a_{k_{\min}}$ of $n$ refuting our statement, where, of course, $k_{\min}$ is the minimum number of parts in an $A$-partition of $n$. Again, we define $S=\{a_1,\ldots,a_{k_{\min}}\}=\{b_1,\ldots,b_s\}$ with $b_1<\cdots<b_s$; by our assumption we have $s>\sqrt[3]{6n}>1$. Without loss of generality we assume that $a_{k_{\min}}=b_s$. Let us distinguish two cases.

*Case 1.* $b_s\geqslant \frac{s(s-1)}{2}+1$.

Consider the partition $n-b_s=a_1+\cdots+a_{k_{\min}-1}$, which is clearly a minimum $A$-partition of $n-b_s$ with at least $s-1\geqslant 1$ different parts. Now, from $n<\frac{s^3}{6}$ we obtain

$$n-b_s\leqslant n-\frac{s(s-1)}{2}-1<\frac{s^3}{6}-\frac{s(s-1)}{2}-1<\frac{(s-1)^3}{6},$$

so $s-1>\sqrt[3]{6(n-b_s)}$, which contradicts the choice of $n$.

*Case 2.* $b_s\leqslant \frac{s(s-1)}{2}$.

Set $b_0=0$, $\Sigma_{0,0}=0$, and $\Sigma_{i,j}=b_1+\cdots+b_{i-1}+b_j$ for $1\leqslant i\leqslant j<s$. There are $\frac{s(s-1)}{2}+1>b_s$ such sums; so at least two of them, say $\Sigma_{i,j}$ and $\Sigma_{i',j'}$, are congruent modulo $b_s$ (where $(i,j)\ne(i',j')$). This means that $\Sigma_{i,j}-\Sigma_{i',j'}=rb_s$ for some integer $r$. Notice that for $i\leqslant j<k<s$ we have

$$0<\Sigma_{i,k}-\Sigma_{i,j}=b_k-b_j<b_s,$$

so the indices $i$ and $i'$ are distinct, and we may assume that $i>i'$. Next, we observe that $\Sigma_{i,j}-\Sigma_{i',j'}=(b_{i'}-b_{j'})+b_j+b_{i'+1}+\cdots+b_{i-1}$ and $b_{i'}\leqslant b_{j'}$ imply

$$-b_s<-b_{j'}<\Sigma_{i,j}-\Sigma_{i',j'}<(i-i')b_s,$$

so $0\leqslant r\leqslant i-i'-1$.

Thus, we may remove the $i$ terms of $\Sigma_{i,j}$ in our $A$-partition, and replace them by the $i'$ terms of $\Sigma_{i',j'}$ and $r$ terms equal to $b_s$, for a total of $r+i'<i$ terms. The result is an $A$-partition of $n$ into a smaller number of parts, a contradiction.

### Comment

The original proposal also contained a second part, showing that the estimate appearing in the problem has the correct order of magnitude:

*For every positive integer $n$, there exist a set $A$ and an optimal $A$-partition of $n$ that contains $\lfloor\sqrt[3]{2n}\rfloor$ different parts.*

The Problem Selection Committee removed this statement from the problem, since it seems to be less suitable for the competition; but for completeness we provide an outline of its proof here.

Let $k=\lfloor\sqrt[3]{2n}\rfloor-1$. The statement is trivial for $n<4$, so we assume $n\geqslant 4$ and hence $k\geqslant 1$. Let $h=\lfloor\frac{n-1}{k}\rfloor$. Notice that $h\geqslant \frac{n}{k}-1$.

Now let $A=\{1,\ldots,h\}$, and set $a_1=h$, $a_2=h-1$, $\ldots$, $a_k=h-k+1$, and $a_{k+1}=n-(a_1+\cdots+a_k)$. It is not difficult to prove that $a_k>a_{k+1}\geqslant 1$, which shows that

$$n=a_1+\ldots+a_{k+1}$$

is an $A$-partition of $n$ into $k+1$ different parts. Since $kh<n$, any $A$-partition of $n$ has at least $k+1$ parts. Therefore our $A$-partition is optimal, and it has $\lfloor\sqrt[3]{2n}\rfloor$ distinct parts, as desired.



# <lo-sample/> WW.IMOSHL.2013.C5

Let $r$ be a positive integer, and let $a_0,a_1,\ldots$ be an infinite sequence of real numbers. Assume that for all nonnegative integers $m$ and $s$ there exists a positive integer $n\in[m+1,m+r]$ such that

$$a_m+a_{m+1}+\cdots+a_{m+s}=a_n+a_{n+1}+\cdots+a_{n+s}.$$

Prove that the sequence is periodic, i.e. there exists some $p\geqslant 1$ such that $a_{n+p}=a_n$ for all $n\geqslant 0$.

<small>

* domain:Comb
* source:India
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For every indices $m\leqslant n$ we will denote $S(m,n)=a_m+a_{m+1}+\cdots+a_{n-1}$; thus $S(n,n)=0$. Let us start with the following lemma.

*Lemma.* Let $b_0,b_1,\ldots$ be an infinite sequence. Assume that for every nonnegative integer $m$ there exists a nonnegative integer $n\in[m+1,m+r]$ such that $b_m=b_n$. Then for every indices $k\leqslant\ell$ there exists an index $t\in[\ell,\ell+r-1]$ such that $b_t=b_k$. Moreover, there are at most $r$ distinct numbers among the terms of $(b_i)$.

*Proof.* To prove the first claim, let us notice that there exists an infinite sequence of indices $k_1=k,k_2,k_3,\ldots$ such that $b_{k_1}=b_{k_2}=\cdots=b_k$ and $k_i<k_{i+1}\leqslant k_i+r$ for all $i\geqslant 1$. This sequence is unbounded from above, thus it hits each segment of the form $[\ell,\ell+r-1]$ with $\ell\geqslant k$, as required.

To prove the second claim, assume, to the contrary, that there exist $r+1$ distinct numbers $b_{i_1},\ldots,b_{i_{r+1}}$. Let us apply the first claim to $k=i_1,\ldots,i_{r+1}$ and $\ell=\max\{i_1,\ldots,i_{r+1}\}$; we obtain that for every $j\in\{1,\ldots,r+1\}$ there exists $t_j\in[s,s+r-1]$ such that $b_{t_j}=b_{i_j}$. Thus the segment $[s,s+r-1]$ should contain $r+1$ distinct integers, which is absurd.

Setting $s=0$ in the problem condition, we see that the sequence $(a_i)$ satisfies the condition of the lemma, thus it attains at most $r$ distinct values. Denote by $A_i$ the ordered $r$-tuple $(a_i,\ldots,a_{i+r-1})$; then among $A_i$’s there are at most $r^r$ distinct tuples, so for every $k\geqslant 0$ two of the tuples $A_k,A_{k+1},\ldots,A_{k+r^r}$ are identical. This means that there exists a positive integer $p\leqslant r^r$ such that the equality $A_d=A_{d+p}$ holds infinitely many times. Let $D$ be the set of indices $d$ satisfying this relation.

Now we claim that $D$ coincides with the set of all nonnegative integers. Since $D$ is unbounded, it suffices to show that $d\in D$ whenever $d+1\in D$. For that, denote $b_k=S(k,p+k)$. The sequence $b_0,b_1,\ldots$ satisfies the lemma conditions, so there exists an index $t\in[d+1,d+r]$ such that $S(t,t+p)=S(d,d+p)$. This last relation rewrites as $S(d,t)=S(d+p,t+p)$. Since $A_{d+1}=A_{d+p+1}$, we have $S(d+1,t)=S(d+p+1,t+p)$, therefore we obtain

$$a_d=S(d,t)-S(d+1,t)=S(d+p,t+p)-S(d+p+1,t+p)=a_{d+p}$$

and thus $A_d=A_{d+p}$, as required.

Finally, we get $A_d=A_{d+p}$ for all $d$, so in particular $a_d=a_{d+p}$ for all $d$, QED.

### Comment 1

In the present proof, the upper bound for the minimal period length is $r^r$. This bound is not sharp; for instance, one may improve it to $(r-1)^r$ for $r\geqslant 3$..

On the other hand, this minimal length may happen to be greater than $r$. For instance, it is easy to check that the sequence with period $(3,-3,3,-3,3,-1,-1,-1)$ satisfies the problem condition for $r=7$.

### Comment 2

The conclusion remains true even if the problem condition only holds for every $s\geqslant N$ for some positive integer $N$. To show that, one can act as follows. Firstly, the sums of the form $S(i,i+N)$ attain at most $r$ values, as well as the sums of the form $S(i,i+N+1)$. Thus the terms $a_i=S(i,i+N+1)-S(i+1,i+N+1)$ attain at most $r^2$ distinct values. Then, among the tuples $A_k,A_{k+N},\ldots,A_{k+r^{2r}N}$ two are identical, so for some $p \leqslant r^{2r}$ the set $D=\{d: A_d=A_{d+Np}\}$ is infinite. The further arguments apply almost literally, with $p$ being replaced by $Np$.

After having proved that such a sequence is also necessarily periodic, one may reduce the bound for the minimal period length to $r^r$ — essentially by verifying that the sequence satisfies the original version of the condition.



# <lo-sample/> WW.IMOSHL.2013.C6

In some country several pairs of cities are connected by direct two-way flights. It is possible to go from any city to any other by a sequence of flights. The *distance* between two cities is defined to be the least possible number of flights required to go from one of them to the other. It is known that for any city there are at most $100$ cities at distance exactly three from it. Prove that there is no city such that more than $2550$ other cities have distance exactly four from it.

<small>

* domain:Comb
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us denote by $d(a,b)$ the distance between the cities $a$ and $b$, and by

$$S_i(a)=\{c:d(a,c)=i\}$$

the set of cities at distance exactly $i$ from city $a$.

Assume that for some city $x$ the set $D=S_4(x)$ has size at least $2551$. Let $A=S_1(x)$. A subset $A'$ of $A$ is said to be *substantial*, if every city in $D$ can be reached from $x$ with four flights while passing through some member of $A'$; in other terms, every city in $D$ has distance $3$ from some member of $A'$, or $D\subseteq\bigcup_{a\in A'}S_3(a)$. For instance, $A$ itself is substantial. Now let us fix some substantial subset $A^*$ of $A$ having the minimal cardinality $m=|A^*|$.

Since

$$m(101-m)\leqslant 50\cdot 51=2550,$$

there has to be a city $a\in A^*$ such that $|S_3(a)\cap D|\geqslant 102-m$. As $|S_3(a)|\leqslant 100$, we obtain that $S_3(a)$ may contain at most $100-(102-m)=m-2$ cities $c$ with $d(c,x)\leqslant 3$. Let us denote by $T=\{c\in S_3(a):d(x,c)\leqslant 3\}$ the set of all such cities, so $|T|\leqslant m-2$. Now, to get a contradiction, we will construct $m-1$ distinct elements in $T$, corresponding to $m-1$ elements of the set $A_a=A^*\setminus\{a\}$.

Firstly, due to the minimality of $A^*$, for each $y\in A_a$ there exists some city $d_y\in D$ which can only be reached with four flights from $x$ by passing through $y$. So, there is a way to get from $x$ to $d_y$ along $x$–$y$–$b_y$–$c_y$–$d_y$ for some cities $b_y$ and $c_y$; notice that $d(x,b_y)=2$ and $d(x,c_y)=3$ since this path has the minimal possible length.

Now we claim that all $2(m-1)$ cities of the form $b_y$, $c_y$ with $y\in A_a$ are distinct. Indeed, no $b_y$ may coincide with any $c_z$ since their distances from $x$ are different. On the other hand, if one had $b_y=b_z$ for $y\ne z$, then there would exist a path of length $4$ from $x$ to $d_z$ via $y$, namely $x$–$y$–$b_z$–$c_z$–$d_z$; this is impossible by the choice of $d_z$. Similarly, $c_y\ne c_z$ for $y\ne z$.

So, it suffices to prove that for every $y\in A_a$, one of the cities $b_y$ and $c_y$ has distance $3$ from $a$ (and thus belongs to $T$). For that, notice that $d(a,y)\leqslant 2$ due to the path $a$–$x$–$y$, while $d(a,d_y)\geqslant d(x,d_y)-d(x,a)=3$. Moreover, $d(a,d_y)\ne 3$ by the choice of $d_y$; thus $d(a,d_y)>3$. Finally, in the sequence $d(a,y)$, $d(a,b_y)$, $d(a,c_y)$, $d(a,d_y)$ the neighboring terms differ by at most $1$, the first term is less than $3$, and the last one is greater than $3$; thus there exists one which is equal to $3$, as required.

### Comment 1

The upper bound $2550$ is sharp. This can be seen by means of various examples; one of them is the “Roman Empire”: it has one capital, called “Rome”, that is connected to $51$ semicapitals by internally disjoint paths of length $3$. Moreover, each of these semicapitals is connected to $50$ rural cities by direct flights.

### Comment 2

Observe that, under the conditions of the problem, there exists no bound for the size of $S_1(x)$ or $S_2(x)$.

### Comment 3

The numbers $100$ and $2550$ appearing in the statement of the problem may be replaced by $n$ and $\left\lfloor\frac{(n+1)^2}{4}\right\rfloor$ for any positive integer $n$. Still more generally, one can also replace the pair $(3,4)$ of distances under consideration by any pair $(r,s)$ of positive integers satisfying $r<s\leqslant\frac{3}{2}r$.

To adapt the above proof to this situation, one takes $A=S_{s-r}(x)$ and defines the concept of substantiality as before. Then one takes $A^*$ to be a minimal substantial subset of $A$, and for each $y\in A^*$ one fixes an element $d_y\in S_s(x)$ which is only reachable from $x$ by a path of length $s$ by passing through $y$. As before, it suffices to show that for distinct $a,y\in A^*$ and a path $y=y_0-y_1-\ldots-y_r=d_y$, at least one of the cities $y_0,\ldots,y_{r-1}$ has distance $r$ from $a$. This can be done as above; the relation $s\leqslant\frac{3}{2}r$ is used here to show that $d(a,y_0)\leqslant r$.

Moreover, the estimate $\left\lfloor\frac{(n+1)^2}{4}\right\rfloor$ is also sharp for every positive integer $n$ and every positive integers $r$, $s$ with $r<s\leqslant\frac{3}{2}r$. This may be shown by an example similar to that in the previous comment.



# <lo-sample/> WW.IMOSHL.2013.C7

Let $n \geqslant 2$ be an integer. Consider all circular arrangements of the numbers $0,1,\ldots,n$; the $n+1$ rotations of an arrangement are considered to be equal. A circular arrangement is called *beautiful* if, for any four distinct numbers $0 \leqslant a,b,c,d \leqslant n$ with $a+c=b+d$, the chord joining numbers $a$ and $c$ does not intersect the chord joining numbers $b$ and $d$.

Let $M$ be the number of beautiful arrangements of $0,1,\ldots,n$. Let $N$ be the number of pairs $(x,y)$ of positive integers such that $x+y \leqslant n$ and $\gcd(x,y)=1$. Prove that

$$M=N+1.$$

<small>

* domain:Comb
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Given a circular arrangement of $[0,n]=\{0,1,\ldots,n\}$, we define a *$k$-chord* to be a (possibly degenerate) chord whose (possibly equal) endpoints add up to $k$. We say that three chords of a circle are *aligned* if one of them separates the other two. Say that $m \geqslant 3$ chords are aligned if any three of them are aligned. For instance, in Figure 1, $A$, $B$, and $C$ are aligned, while $B$, $C$, and $D$ are not.

![](WW.IMOSHL.2013.C7A.png)

Figure 1

![](WW.IMOSHL.2013.C7B.png)

Figure 2

**Claim.** In a beautiful arrangement, the $k$-chords are aligned for any integer $k$.

*Proof.* We proceed by induction. For $n \leqslant 3$ the statement is trivial. Now let $n \geqslant 4$, and proceed by contradiction. Consider a beautiful arrangement $S$ where the three $k$-chords $A$, $B$, $C$ are not aligned. If $n$ is not among the endpoints of $A$, $B$, and $C$, then by deleting $n$ from $S$ we obtain a beautiful arrangement $S\setminus\{n\}$ of $[0,n-1]$, where $A$, $B$, and $C$ are aligned by the induction hypothesis. Similarly, if $0$ is not among these endpoints, then deleting $0$ and decreasing all the numbers by $1$ gives a beautiful arrangement $S\setminus\{0\}$ where $A$, $B$, and $C$ are aligned. Therefore both $0$ and $n$ are among the endpoints of these segments. If $x$ and $y$ are their respective partners, we have $n \geqslant 0+x=k=n+y \geqslant n$. Thus $0$ and $n$ are the endpoints of one of the chords; say it is $C$.

Let $D$ be the chord formed by the numbers $u$ and $v$ which are adjacent to $0$ and $n$ and on the same side of $C$ as $A$ and $B$, as shown in Figure 2. Set $t=u+v$. If we had $t=n$, the $n$-chords $A$, $B$, and $D$ would not be aligned in the beautiful arrangement $S\setminus\{0,n\}$, contradicting the induction hypothesis. If $t<n$, then the $t$-chord from $0$ to $t$ cannot intersect $D$, so the chord $C$ separates $t$ and $D$. The chord $E$ from $t$ to $n-t$ does not intersect $C$, so $t$ and $n-t$ are on the same side of $C$. But then the chords $A$, $B$, and $E$ are not aligned in $S\setminus\{0,n\}$, a contradiction. Finally, the case $t>n$ is equivalent to the case $t<n$ via the beauty-preserving relabelling $x\mapsto n-x$ for $0 \leqslant x \leqslant n$, which sends $t$-chords to $(2n-t)$-chords. This proves the Claim.

Having established the Claim, we prove the desired result by induction. The case $n=2$ is trivial. Now assume that $n \geqslant 3$. Let $S$ be a beautiful arrangement of $[0,n]$ and delete $n$ to obtain the beautiful arrangement $T$ of $[0,n-1]$. The $n$–chords of $T$ are aligned, and they contain every point except $0$. Say $T$ is of *Type 1* if $0$ lies between two of these $n$–chords, and it is of *Type 2* otherwise; *i.e.*, if $0$ is aligned with the $n$–chords. We will show that each Type $1$ arrangement of $[0,n-1]$ arises from a unique arrangement of $[0,n]$, and each Type $2$ arrangement of $[0,n-1]$ arises from exactly two beautiful arrangements of $[0,n]$.

If $T$ is of Type $1$, let $0$ lie between chords $A$ and $B$. Since the chord from $0$ to $n$ must be aligned with $A$ and $B$ in $S$, $n$ must be on the other arc between $A$ and $B$. Therefore $S$ can be recovered uniquely from $T$. In the other direction, if $T$ is of Type $1$ and we insert $n$ as above, then we claim the resulting arrangement $S$ is beautiful. For $0<k<n$, the $k$–chords of $S$ are also $k$–chords of $T$, so they are aligned. Finally, for $n<k<2n$, notice that the $n$–chords of $S$ are parallel by construction, so there is an antisymmetry axis $\ell$ such that $x$ is symmetric to $n-x$ with respect to $\ell$ for all $x$. If we had two $k$–chords which intersect, then their reflections across $\ell$ would be two $(2n-k)$-chords which intersect, where $0<2n-k<n$, a contradiction.

If $T$ is of Type $2$, there are two possible positions for $n$ in $S$, on either side of $0$. As above, we check that both positions lead to beautiful arrangements of $[0,n]$.

Hence if we let $M_n$ be the number of beautiful arrangements of $[0,n]$, and let $L_n$ be the number of beautiful arrangements of $[0,n-1]$ of Type $2$, we have

$$M_n=(M_{n-1}-L_{n-1})+2L_{n-1}=M_{n-1}+L_{n-1}.$$

It then remains to show that $L_{n-1}$ is the number of pairs $(x,y)$ of positive integers with $x+y=n$ and $\gcd(x,y)=1$. Since $n\geqslant 3$, this number equals $\varphi(n)=\#\{x:1\leqslant x\leqslant n,\ \gcd(x,n)=1\}$.

To prove this, consider a Type $2$ beautiful arrangement of $[0,n-1]$. Label the positions $0,\ldots,n-1$ $(\bmod\ n)$ clockwise around the circle, so that number $0$ is in position $0$. Let $f(i)$ be the number in position $i$; note that $f$ is a permutation of $[0,n-1]$. Let $a$ be the position such that $f(a)=n-1$.

Since the $n$–chords are aligned with $0$, and every point is in an $n$–chord, these chords are all parallel and

$$f(i)+f(-i)=n \qquad \text{for all } i.$$

Similarly, since the $(n-1)$–chords are aligned and every point is in an $(n-1)$–chord, these chords are also parallel and

$$f(i)+f(a-i)=n-1 \qquad \text{for all } i.$$

Therefore $f(a-i)=f(-i)-1$ for all $i$; and since $f(0)=0$, we get

$$f(-ak)=k \qquad \text{for all } k. \tag{1}$$

Recall that this is an equality modulo $n$. Since $f$ is a permutation, we must have $(a,n)=1$. Hence $L_{n-1}\leqslant\varphi(n)$.

To prove equality, it remains to observe that the labeling $(1)$ is beautiful. To see this, consider four numbers $w,x,y,z$ on the circle with $w+y=x+z$. Their positions around the circle satisfy $(-aw)+(-ay)=(-ax)+(-az)$, which means that the chord from $w$ to $y$ and the chord from $x$ to $z$ are parallel. Thus $(1)$ is beautiful, and by construction it has Type $2$. The desired result follows.


## Solution-2

Notice that there are exactly $N$ irreducible fractions $f_1<\cdots<f_N$ in $(0,1)$ whose denominator is at most $n$, since the pair $(x,y)$ with $x+y\leqslant n$ and $(x,y)=1$ corresponds to the fraction $x/(x+y)$. Write $f_i=\frac{a_i}{b_i}$ for $1\leqslant i\leqslant N$.

We begin by constructing $N+1$ beautiful arrangements. Take any $\alpha\in(0,1)$ which is not one of the above $N$ fractions. Consider a circle of perimeter $1$. Successively mark points $0,1,2,\ldots,n$ where $0$ is arbitrary, and the clockwise distance from $i$ to $i+1$ is $\alpha$. The point $k$ will be at clockwise distance $\{k\alpha\}$ from $0$, where $\{r\}$ denotes the fractional part of $r$. Call such a circular arrangement *cyclic* and denote it by $A(\alpha)$. If the clockwise order of the points is the same in $A(\alpha_1)$ and $A(\alpha_2)$, we regard them as the same circular arrangement. Figure 3 shows the cyclic arrangement $A(3/5+\epsilon)$ of $[0,13]$ where $\epsilon>0$ is very small.

![](WW.IMOSHL.2013.C7C.png)

Figure 3

If $0\leqslant a,b,c,d\leqslant n$ satisfy $a+c=b+d$, then $a\alpha+c\alpha=b\alpha+d\alpha$, so the chord from $a$ to $c$ is parallel to the chord from $b$ to $d$ in $A(\alpha)$. Hence in a cyclic arrangement all $k$—chords are parallel. In particular every cyclic arrangement is beautiful.

Next we show that there are exactly $N+1$ distinct cyclic arrangements. To see this, let us see how $A(\alpha)$ changes as we increase $\alpha$ from $0$ to $1$. The order of points $p$ and $q$ changes precisely when we cross a value $\alpha=f$ such that $\{pf\}=\{qf\}$; this can only happen if $f$ is one of the $N$ fractions $f_1,\ldots,f_N$. Therefore there are at most $N+1$ different cyclic arrangements.

To show they are all distinct, recall that $f_i=a_i/b_i$ and let $\epsilon>0$ be a very small number. In the arrangement $A(f_i+\epsilon)$, point $k$ lands at $\frac{ka_i\pmod{b_i}}{b_i}+k\epsilon$. Therefore the points are grouped into $b_i$ clusters next to the points $0,\frac1{b_i},\ldots,\frac{b_i-1}{b_i}$ of the circle. The cluster following $\frac{k}{b_i}$ contains the numbers congruent to $ka_i^{-1}$ modulo $b_i$, listed clockwise in increasing order. It follows that the first number after $0$ in $A(f_i+\epsilon)$ is $b_i$, and the first number after $0$ which is less than $b_i$ is $a_i^{-1}\pmod{b_i}$, which uniquely determines $a_i$. In this way we can recover $f_i$ from the cyclic arrangement. Note also that $A(f_i+\epsilon)$ is not the trivial arrangement where we list $0,1,\ldots,n$ in order clockwise. It follows that the $N+1$ cyclic arrangements $A(\epsilon),A(f_1+\epsilon),\ldots,A(f_N+\epsilon)$ are distinct.

Let us record an observation which will be useful later:

$$\text{if } f_i<\alpha<f_{i+1}\text{ then }0\text{ is immediately after }b_{i+1}\text{ and before }b_i\text{ in }A(\alpha). \tag{2}$$

Indeed, we already observed that $b_i$ is the first number after $0$ in $A(f_i+\epsilon)=A(\alpha)$. Similarly we see that $b_{i+1}$ is the last number before $0$ in $A(f_{i+1}-\epsilon)=A(\alpha)$.

Finally, we show that any beautiful arrangement of $[0,n]$ is cyclic by induction on $n$. For $n\leqslant 2$ the result is clear. Now assume that all beautiful arrangements of $[0,n-1]$ are cyclic, and consider a beautiful arrangement $A$ of $[0,n]$. The subarrangement $A_{n-1}=A\setminus\{n\}$ of $[0,n-1]$ obtained by deleting $n$ is cyclic; say $A_{n-1}=A_{n-1}(\alpha)$.

Let $\alpha$ be between the consecutive fractions $\frac{p_1}{q_1}<\frac{p_2}{q_2}$ among the irreducible fractions of denominator at most $n-1$. There is at most one fraction $\frac{i}{n}$ in $(\frac{p_1}{q_1},\frac{p_2}{q_2})$, since $\frac{i}{n}<\frac{i}{n-1}\leqslant\frac{i+1}{n}$ for $0<i\leqslant n-1$.

*Case 1.* There is no fraction with denominator $n$ between $\frac{p_1}{q_1}$ and $\frac{p_2}{q_2}$.

In this case the only cyclic arrangement extending $A_{n-1}(\alpha)$ is $A_n(\alpha)$. We know that $A$ and $A_n(\alpha)$ can only differ in the position of $n$. Assume $n$ is immediately after $x$ and before $y$ in $A_n(\alpha)$. Since the neighbors of $0$ are $q_1$ and $q_2$ by $(2)$, we have $x,y\geqslant 1$.

![](WW.IMOSHL.2013.C7D.png)

Figure 4

In $A_n(\alpha)$ the chord from $n-1$ to $x$ is parallel and adjacent to the chord from $n$ to $x-1$, so $n-1$ is between $x-1$ and $x$ in clockwise order, as shown in Figure 4. Similarly, $n-1$ is between $y$ and $y-1$. Therefore $x$, $y$, $x-1$, $n-1$, and $y-1$ occur in this order in $A_n(\alpha)$ and hence in $A$ (possibly with $y=x-1$ or $x=y-1$).

Now, $A$ may only differ from $A_n(\alpha)$ in the location of $n$. In $A$, since the chord from $n-1$ to $x$ and the chord from $n$ to $x-1$ do not intersect, $n$ is between $x$ and $n-1$. Similarly, $n$ is between $n-1$ and $y$. Then $n$ must be between $x$ and $y$ and $A=A_n(\alpha)$. Therefore $A$ is cyclic as desired.

*Case 2.* There is exactly one $i$ with $\frac{p_1}{q_1}<\frac{i}{n}<\frac{p_2}{q_2}$.

In this case there exist two cyclic arrangements $A_n(\alpha_1)$ and $A_n(\alpha_2)$ of the numbers $0,\ldots,n$ extending $A_{n-1}(\alpha)$, where $\frac{p_1}{q_1}<\alpha_1<\frac{i}{n}$ and $\frac{i}{n}<\alpha_2<\frac{p_2}{q_2}$. In $A_{n-1}(\alpha)$, $0$ is the only number between $q_2$ and $q_1$ by $(2)$. For the same reason, $n$ is between $q_2$ and $0$ in $A_n(\alpha_1)$, and between $0$ and $q_1$ in $A_n(\alpha_2)$.

Letting $x=q_2$ and $y=q_1$, the argument of Case 1 tells us that $n$ must be between $x$ and $y$ in $A$. Therefore $A$ must equal $A_n(\alpha_1)$ or $A_n(\alpha_2)$, and therefore it is cyclic.

This concludes the proof that every beautiful arrangement is cyclic. It follows that there are exactly $N+1$ beautiful arrangements of $[0,n]$ as we wished to show.



# <lo-sample/> WW.IMOSHL.2013.C8

Players $A$ and $B$ play a paintful game on the real line. Player $A$ has a pot of paint with four units of black ink. A quantity $p$ of this ink suffices to blacken a (closed) real interval of length $p$. In every round, player $A$ picks some positive integer $m$ and provides $1/2^m$ units of ink from the pot. Player $B$ then picks an integer $k$ and blackens the interval from $k/2^m$ to $(k+1)/2^m$ (some parts of this interval may have been blackened before). The goal of player $A$ is to reach a situation where the pot is empty and the interval $[0,1]$ is not completely blackened.

Decide whether there exists a strategy for player $A$ to win in a finite number of moves.

<small>

* domain:Comb
* source:Austria
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:No. Such a strategy for player $A$ does not exist.

</small>

## Solution-1

**Answer:** No. Such a strategy for player $A$ does not exist.

We will present a strategy for player $B$ that guarantees that the interval $[0,1]$ is completely blackened, once the paint pot has become empty.

At the beginning of round $r$, let $x_r$ denote the largest real number for which the interval between $0$ and $x_r$ has already been blackened; for completeness we define $x_1=0$. Let $m$ be the integer picked by player $A$ in this round; we define an integer $y_r$ by

$$\frac{y_r}{2^m}\leqslant x_r<\frac{y_r+1}{2^m}.$$

Note that $I_0^r=[y_r/2^m,(y_r+1)/2^m]$ is the leftmost interval that may be painted in round $r$ and that still contains some uncolored point.

Player $B$ now looks at the *next* interval $I_1^r=[(y_r+1)/2^m,(y_r+2)/2^m]$. If $I_1^r$ still contains an uncolored point, then player $B$ blackens the interval $I_1^r$; otherwise he blackens the interval $I_0^r$. We make the convention that, at the beginning of the game, the interval $[1,2]$ is already blackened; thus, if $y_r+1=2^m$, then $B$ blackens $I_0^r$.

Our aim is to estimate the amount of ink used after each round. Firstly, we will prove by induction that, if before $r$th round the segment $[0,1]$ is not completely colored, then, before this move,

(i) the amount of ink used for the segment $[0,x_r]$ is at most $3x_r$; and

(ii) for every $m$, $B$ has blackened at most one interval of length $1/2^m$ to the right of $x_r$.

Obviously, these conditions are satisfied for $r=0$. Now assume that they were satisfied before the $r$th move, and consider the situation after this move; let $m$ be the number $A$ has picked at this move.

If $B$ has blackened the interval $I_1^r$ at this move, then $x_{r+1}=x_r$, and (i) holds by the induction hypothesis. Next, had $B$ blackened before the $r$th move any interval of length $1/2^m$ to the right of $x_r$, this interval would necessarily coincide with $I_1^r$. By our strategy, this cannot happen. So, condition (ii) also remains valid.

Assume now that $B$ has blackened the interval $I_0^r$ at the $r$th move, but the interval $[0,1]$ still contains uncolored parts (which means that $I_1^r$ is contained in $[0,1]$). Then condition (ii) clearly remains true, and we need to check (i) only. In our case, the intervals $I_0^r$ and $I_1^r$ are completely colored after the $r$th move, so $x_{r+1}$ either reaches the right endpoint of $I_1$ or moves even further to the right. So, $x_{r+1}=x_r+\alpha$ for some $\alpha>1/2^m$.

Next, any interval blackened by $B$ before the $r$th move which intersects $(x_r,x_{r+1})$ should be contained in $[x_r,x_{r+1}]$; by (ii), all such intervals have different lengths not exceeding $1/2^m$, so the total amount of ink used for them is less than $2/2^m$. Thus, the amount of ink used for the segment $[0,x_{r+1}]$ does not exceed the sum of $2/2^m$, $3x_r$ (used for $[0,x_r]$), and $1/2^m$ used for the segment $I_0^r$. In total it gives at most $3(x_r+1/2^m)<3(x_r+\alpha)=3x_{r+1}$. Thus condition $(i)$ is also verified in this case. The claim is proved.

Finally, we can perform the desired estimation. Consider any situation in the game, say after the $(r-1)$st move; assume that the segment $[0,1]$ is not completely black. By $(ii)$, in the segment $[x_r,1]$ player $B$ has colored several segments of different lengths; all these lengths are negative powers of $2$ not exceeding $1-x_r$; thus the total amount of ink used for this interval is at most $2(1-x_r)$. Using $(i)$, we obtain that the total amount of ink used is at most $3x_r+2(1-x_r)<3$. Thus the pot is not empty, and therefore $A$ never wins.

### Comment 1

Notice that this strategy works even if the pot contains initially only $3$ units of ink.

### Comment 2

There exist other strategies for $B$ allowing him to prevent emptying the pot before the whole interval is colored. On the other hand, let us mention some idea which *does not* work.

Player $B$ could try a strategy in which the set of blackened points in each round is an interval of the type $[0,x]$. Such a strategy cannot work (even if there is more ink available). Indeed, under the assumption that $B$ uses such a strategy, let us prove by induction on $s$ the following statement:

*For any positive integer $s$, player $A$ has a strategy picking only positive integers $m\leqslant s$ in which, if player $B$ ever paints a point $x\geqslant 1-1/2^s$ then after some move, exactly the interval $[0,1-1/2^s]$ is blackened, and the amount of ink used up to this moment is at least $s/2$.*

For the base case $s=1$, player $A$ just picks $m=1$ in the first round. If for some positive integer $k$ player $A$ has such a strategy, for $s+1$ he can first rescale his strategy to the interval $[0,1/2]$ (sending in each round half of the amount of ink he would give by the original strategy). Thus, after some round, the interval $[0,1/2-1/2^{s+1}]$ becomes blackened, and the amount of ink used is at least $s/4$. Now player $A$ picks $m=1/2$, and player $B$ spends $1/2$ unit of ink to blacken the interval $[0,1/2]$. After that, player $A$ again rescales his strategy to the interval $[1/2,1]$, and player $B$ spends at least $s/4$ units of ink to blacken the interval $[1/2,1-1/2^{s+1}]$, so he spends in total at least $s/4+1/2+s/4=(s+1)/2$ units of ink.

### Comment 3

In order to avoid finiteness issues, the statement could be replaced by the following one:

*Players $A$ and $B$ play a paintful game on the real numbers. Player $A$ has a paint pot with four units of black ink. A quantity $p$ of this ink suffices to blacken a (closed) real interval of length $p$. In the beginning of the game, player $A$ chooses (and announces) a positive integer $N$. In every round, player $A$ picks some positive integer $m\leqslant N$ and provides $1/2^m$ units of ink from the pot. The player $B$ picks an integer $k$ and blackens the interval from $k/2^m$ to $(k+1)/2^m$ (some parts of this interval may happen to be blackened before). The goal of player $A$ is to reach a situation where the pot is empty and the interval $[0,1]$ is not completely blackened.*

*Decide whether there exists a strategy for player $A$ to win.*

However, the Problem Selection Committee believes that this version may turn out to be harder than the original one.



# <lo-sample/> WW.IMOSHL.2013.G1

Let $ABC$ be an acute-angled triangle with orthocenter $H$, and let $W$ be a point on side $BC$. Denote by $M$ and $N$ the feet of the altitudes from $B$ and $C$, respectively. Denote by $\omega_1$ the circumcircle of $BWN$, and let $X$ be the point on $\omega_1$ which is diametrically opposite to $W$. Analogously, denote by $\omega_2$ the circumcircle of $CWM$, and let $Y$ be the point on $\omega_2$ which is diametrically opposite to $W$. Prove that $X$, $Y$ and $H$ are collinear.

<small>

* domain:Geom
* source:Thailand
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $L$ be the foot of the altitude from $A$, and let $Z$ be the second intersection point of circles $\omega_1$ and $\omega_2$, other than $W$. We show that $X$, $Y$, $Z$ and $H$ lie on the same line.

Due to $\angle BNC=\angle BMC=90^\circ$, the points $B$, $C$, $N$ and $M$ are concyclic; denote their circle by $\omega_3$. Observe that the line $WZ$ is the radical axis of $\omega_1$ and $\omega_2$; similarly, $BN$ is the radical axis of $\omega_1$ and $\omega_3$, and $CM$ is the radical axis of $\omega_2$ and $\omega_3$. Hence $A=BN\cap CM$ is the radical center of the three circles, and therefore $WZ$ passes through $A$.

Since $WX$ and $WY$ are diameters in $\omega_1$ and $\omega_2$, respectively, we have $\angle WZX=\angle WZY=90^\circ$, so the points $X$ and $Y$ lie on the line through $Z$, perpendicular to $WZ$.

![](WW.IMOSHL.2013.G1A.png)

The quadrilateral $BLHN$ is cyclic, because it has two opposite right angles. From the power of $A$ with respect to the circles $\omega_1$ and $BLHN$ we find $AL\cdot AH=AB\cdot AN=AW\cdot AZ$. If $H$ lies on the line $AW$ then this implies $H=Z$ immediately. Otherwise, by $\frac{AZ}{AH}=\frac{AL}{AW}$ the triangles $AHZ$ and $AWL$ are similar. Then $\angle HZA=\angle WLA=90^\circ$, so the point $H$ also lies on the line $XYZ$.

### Comment

The original proposal also included a second statement:

*Let $P$ be the point on $\omega_1$ such that $WP$ is parallel to $CN$, and let $Q$ be the point on $\omega_2$ such that $WQ$ is parallel to $BM$. Prove that $P$, $Q$ and $H$ are collinear if and only if $BW=CW$ or $AW\perp BC$.*

The Problem Selection Committee considered the first part more suitable for the competition.



# <lo-sample/> WW.IMOSHL.2013.G2

Let $\omega$ be the circumcircle of a triangle $ABC$. Denote by $M$ and $N$ the midpoints of the sides $AB$ and $AC$, respectively, and denote by $T$ the midpoint of the arc $BC$ of $\omega$ not containing $A$. The circumcircles of the triangles $AMT$ and $ANT$ intersect the perpendicular bisectors of $AC$ and $AB$ at points $X$ and $Y$, respectively; assume that $X$ and $Y$ lie inside the triangle $ABC$. The lines $MN$ and $XY$ intersect at $K$. Prove that $KA=KT$.

<small>

* domain:Geom
* source:Iran
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $O$ be the center of $\omega$, thus $O=MY\cap NX$. Let $\ell$ be the perpendicular bisector of $AT$ (it also passes through $O$). Denote by $r$ the operation of reflection about $\ell$. Since $AT$ is the angle bisector of $\angle BAC$, the line $r(AB)$ is parallel to $AC$. Since $OM\perp AB$ and $ON\perp AC$, this means that the line $r(OM)$ is parallel to the line $ON$ and passes through $O$, so $r(OM)=ON$. Finally, the circumcircle $\gamma$ of the triangle $AMT$ is symmetric about $\ell$, so $r(\gamma)=\gamma$. Thus the point $M$ maps to the common point of $ON$ with the arc $AMT$ of $\gamma$ — that is, $r(M)=X$.

Similarly, $r(N)=Y$. Thus, we get $r(MN)=XY$, and the common point $K$ of $MN$ and $XY$ lies on $\ell$. This means exactly that $KA=KT$.

![](WW.IMOSHL.2013.G2A.png)


## Solution-2

Let $L$ be the second common point of the line $AC$ with the circumcircle $\gamma$ of the triangle $AMT$. From the cyclic quadrilaterals $ABTC$ and $AMTL$ we get $\angle BTC=180^\circ-\angle BAC=\angle MTL$, which implies $\angle BTM=\angle CTL$. Since $AT$ is an angle bisector in these quadrilaterals, we have $BT=TC$ and $MT=TL$. Thus the triangles $BTM$ and $CTL$ are congruent, so $CL=BM=AM$.

Let $X'$ be the common point of the line $NX$ with the external bisector of $\angle BAC$; notice that it lies outside the triangle $ABC$. Then we have $\angle TAX'=90^\circ$ and $X'A=X'C$, so we get $\angle X'AM=90^\circ+\angle BAC/2=180^\circ-\angle X'AC=180^\circ-\angle X'CA=\angle X'CL$. Thus the triangles $X'AM$ and $X'CL$ are congruent, and therefore

$$\angle MX'L=\angle AX'C+(\angle CX'L-\angle AX'M)=\angle AX'C=180^\circ-2\angle X'AC=\angle BAC=\angle MAL.$$

This means that $X'$ lies on $\gamma$.

Thus we have $\angle TXN=\angle TXX'=\angle TAX'=90^\circ$, so $TX\parallel AC$. Then $\angle XTA=\angle TAC=\angle TAM$, so the cyclic quadrilateral $MATX$ is an isosceles trapezoid. Similarly, $NATY$ is an isosceles trapezoid, so again the lines $MN$ and $XY$ are the reflections of each other about the perpendicular bisector of $AT$. Thus $K$ belongs to this perpendicular bisector.

![](WW.IMOSHL.2013.G2B.png)

### Comment

There are several different ways of showing that the points $X$ and $M$ are symmetrical with respect to $\ell$. For instance, one can show that the quadrilaterals $AMON$ and $TXOY$ are congruent. We chose Solution 1 as a simple way of doing it. On the other hand, Solution 2 shows some other interesting properties of the configuration.

Let us define $Y'$, analogously to $X'$, as the common point of $MY$ and the external bisector of $\angle BAC$. One may easily see that in general the lines $MN$ and $X'Y'$ (which is the external bisector of $\angle BAC$) do not intersect on the perpendicular bisector of $AT$. Thus, any solution should involve some argument using the choice of the intersection points $X$ and $Y$.



# <lo-sample/> WW.IMOSHL.2013.G3

In a triangle $ABC$, let $D$ and $E$ be the feet of the angle bisectors of angles $A$ and $B$, respectively. A rhombus is inscribed into the quadrilateral $AEDB$ (all vertices of the rhombus lie on different sides of $AEDB$). Let $\varphi$ be the non-obtuse angle of the rhombus. Prove that $\varphi\leqslant\max\{\angle BAC,\angle ABC\}$.

<small>

* domain:Geom
* source:Serbia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $K$, $L$, $M$, and $N$ be the vertices of the rhombus lying on the sides $AE$, $ED$, $DB$, and $BA$, respectively. Denote by $d(X,YZ)$ the distance from a point $X$ to a line $YZ$. Since $D$ and $E$ are the feet of the bisectors, we have $d(D,AB)=d(D,AC)$, $d(E,AB)=d(E,BC)$, and $d(D,BC)=d(E,AC)=0$, which implies

$$d(D,AC)+d(D,BC)=d(D,AB)\quad\text{and}\quad d(E,AC)+d(E,BC)=d(E,AB).$$

Since $L$ lies on the segment $DE$ and the relation $d(X,AC)+d(X,BC)=d(X,AB)$ is linear in $X$ inside the triangle, these two relations imply

$$d(L,AC)+d(L,BC)=d(L,AB). \tag{1}$$

Denote the angles as in the figure below, and denote $a=KL$. Then we have $d(L,AC)=a\sin\mu$ and $d(L,BC)=a\sin\nu$. Since $KLMN$ is a parallelogram lying on one side of $AB$, we get

$$d(L,AB)=d(L,AB)+d(N,AB)=d(K,AB)+d(M,AB)=a(\sin\delta+\sin\varepsilon).$$

Thus the condition $(1)$ reads

$$\sin\mu+\sin\nu=\sin\delta+\sin\varepsilon. \tag{2}$$

![](WW.IMOSHL.2013.G3A.png)

If one of the angles $\alpha$ and $\beta$ is non-acute, then the desired inequality is trivial. So we assume that $\alpha,\beta<\pi/2$. It suffices to show then that $\psi=\angle NKL\leqslant\max\{\alpha,\beta\}$.

Assume, to the contrary, that $\psi>\max\{\alpha,\beta\}$. Since $\mu+\psi=\angle CKN=\alpha+\delta$, by our assumption we obtain $\mu=(\alpha-\psi)+\delta<\delta$. Similarly, $\nu<\varepsilon$. Next, since $KN\parallel ML$, we have $\beta=\delta+\nu$, so $\delta<\beta<\pi/2$. Similarly, $\varepsilon<\pi/2$. Finally, by $\mu<\delta<\pi/2$ and $\nu<\varepsilon<\pi/2$, we obtain

$$\sin\mu<\sin\delta\quad\text{and}\quad\sin\nu<\sin\varepsilon.$$

This contradicts $(2)$.

### Comment

One can see that the equality is achieved if $\alpha=\beta$ for every rhombus inscribed into the quadrilateral $AEDB$.



# <lo-sample/> WW.IMOSHL.2013.G4

Let $ABC$ be a triangle with $\angle B > \angle C$. Let $P$ and $Q$ be two different points on line $AC$ such that $\angle PBA = \angle QBA = \angle ACB$ and $A$ is located between $P$ and $C$. Suppose that there exists an interior point $D$ of segment $BQ$ for which $PD = PB$. Let the ray $AD$ intersect the circle $ABC$ at $R \neq A$. Prove that $QB = QR$.

<small>

* domain:Geom
* source:Georgia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote by $\omega$ the circumcircle of the triangle $ABC$, and let $\angle ACB = \gamma$. Note that the condition $\gamma < \angle CBA$ implies $\gamma < 90^\circ$. Since $\angle PBA = \gamma$, the line $PB$ is tangent to $\omega$, so $PA \cdot PC = PB^2 = PD^2$. By $\frac{PA}{PD} = \frac{PD}{PC}$ the triangles $PAD$ and $PDC$ are similar, and $\angle ADP = \angle DCP$.

Next, since $\angle ABQ = \angle ACB$, the triangles $ABC$ and $AQB$ are also similar. Then $\angle AQB = \angle ABC = \angle ARC$, which means that the points $D$, $R$, $C$, and $Q$ are concyclic. Therefore $\angle DRQ = \angle DCQ = \angle ADP$.

![](WW.IMOSHL.2013.G4A.png)

Figure 1

Now from $\angle ARB = \angle ACB = \gamma$ and $\angle PDB = \angle PBD = 2\gamma$ we get

$$\angle QBR = \angle ADB - \angle ARB = \angle ADP + \angle PDB - \angle ARB = \angle DRQ + \gamma = \angle QRB,$$

so the triangle $QRB$ is isosceles, which yields $QB = QR$.


## Solution-2

Again, denote by $\omega$ the circumcircle of the triangle $ABC$. Denote $\angle ACB = \gamma$. Since $\angle PBA = \gamma$, the line $PB$ is tangent to $\omega$.

Let $E$ be the second intersection point of $BQ$ with $\omega$. If $V'$ is any point on the ray $CE$ beyond $E$, then $\angle BEV' = 180^\circ - \angle BEC = 180^\circ - \angle BAC = \angle PAB$; together with $\angle ABQ = \angle PBA$ this shows firstly, that the rays $BA$ and $CE$ intersect at some point $V$, and secondly that the triangle $VEB$ is similar to the triangle $PAB$. Thus we have $\angle BVE = \angle BPA$. Next, $\angle AEV = \angle BEV - \gamma = \angle PAB - \angle ABQ = \angle AQB$; so the triangles $PBQ$ and $VAE$ are also similar.

Let $PH$ be an altitude in the isosceles triangle $PBD$; then $BH = HD$. Let $G$ be the intersection point of $PH$ and $AB$. By the symmetry with respect to $PH$, we have $\angle BDG = \angle DBG = \gamma = \angle BEA$; thus $DG \parallel AE$ and hence $\frac{BG}{GA} = \frac{BD}{DE}$. Thus the points $G$ and $D$ correspond to each other in the similar triangles $PAB$ and $VEB$, so $\angle DVB = \angle GPB = 90^\circ - \angle PBQ = 90^\circ - \angle VAE$. Thus $VD \perp AE$.

Let $T$ be the common point of $VD$ and $AE$, and let $DS$ be an altitude in the triangle $BDR$. The points $S$ and $T$ are the feet of corresponding altitudes in the similar triangles $ADE$ and $BDR$, so $\frac{BS}{SR}=\frac{AT}{TE}$. On the other hand, the points $T$ and $H$ are feet of corresponding altitudes in the similar triangles $VAE$ and $PBQ$, so $\frac{AT}{TE}=\frac{BH}{HQ}$. Thus $\frac{BS}{SR}=\frac{AT}{TE}=\frac{BH}{HQ}$, and the triangles $BHS$ and $BQR$ are similar.

Finally, $SH$ is a median in the right-angled triangle $SBD$; so $BH=HS$, and hence $BQ=QR$.

![](WW.IMOSHL.2013.G4B.png)

Figure 2


## Solution-3

Denote by $\omega$ and $O$ the circumcircle of the triangle $ABC$ and its center, respectively. From the condition $\angle PBA=\angle BCA$ we know that $BP$ is tangent to $\omega$.

Let $E$ be the second point of intersection of $\omega$ and $BD$. Due to the isosceles triangle $BDP$, the tangent of $\omega$ at $E$ is parallel to $DP$ and consequently it intersects $BP$ at some point $L$. Of course, $PD\parallel LE$. Let $M$ be the midpoint of $BE$, and let $H$ be the midpoint of $BR$. Notice that $\angle AEB=\angle ACB=\angle ABQ=\angle ABE$, so $A$ lies on the perpendicular bisector of $BE$; thus the points $L$, $A$, $M$, and $O$ are collinear. Let $\omega_1$ be the circle with diameter $BO$. Let $Q'=HO\cap BE$; since $HO$ is the perpendicular bisector of $BR$, the statement of the problem is equivalent to $Q'=Q$.

Consider the following sequence of projections (see Fig. 3).

1. Project the line $BE$ to the line $LB$ through the center $A$. (This maps $Q$ to $P$.)
2. Project the line $LB$ to $BE$ in parallel direction with $LE$. ($P\mapsto D$.)
3. Project the line $BE$ to the circle $\omega$ through its point $A$. ($D\mapsto R$.)
4. Scale $\omega$ by the ratio $\frac12$ from the point $B$ to the circle $\omega_1$. ($R\mapsto H$.)
5. Project $\omega_1$ to the line $BE$ through its point $O$. ($H\mapsto Q'$.)

We prove that the composition of these transforms, which maps the line $BE$ to itself, is the identity. To achieve this, it suffices to show three fixed points. An obvious fixed point is $B$ which is fixed by all the transformations above. Another fixed point is $M$, its path being $M\mapsto L\mapsto E\mapsto E\mapsto M\mapsto M$.

![](WW.IMOSHL.2013.G4C.png)

Figure 3

![](WW.IMOSHL.2013.G4D.png)

Figure 4

In order to show a third fixed point, draw a line parallel with $LE$ through $A$; let that line intersect $BE$, $LB$ and $\omega$ at $X$, $Y$ and $Z\ne A$, respectively (see Fig. 4). We show that $X$ is a fixed point. The images of $X$ at the first three transformations are $X\mapsto Y\mapsto X\mapsto Z$. From $\angle XBZ=\angle EAZ=\angle AEL=\angle LBA=\angle BZX$ we can see that the triangle $XBZ$ is isosceles. Let $U$ be the midpoint of $BZ$; then the last two transformations do $Z\mapsto U\mapsto X$, and the point $X$ is fixed.

### Comment

Verifying that the point $E$ is fixed seems more natural at first, but it appears to be less straightforward. Here we outline a possible proof.

Let the images of $E$ at the first three transforms above be $F$, $G$ and $I$. After comparing the angles depicted in Fig. 5 (noticing that the quadrilateral $AFBG$ is cyclic) we can observe that the tangent $LE$ of $\omega$ is parallel to $BI$. Then, similarly to the above reasons, the point $E$ is also fixed.

![](WW.IMOSHL.2013.G4E.png)

Figure 5



# <lo-sample/> WW.IMOSHL.2013.G5

Let $ABCDEF$ be a convex hexagon with $AB=DE$, $BC=EF$, $CD=FA$, and $\angle A-\angle D=\angle C-\angle F=\angle E-\angle B$. Prove that the diagonals $AD$, $BE$, and $CF$ are concurrent.

<small>

* domain:Geom
* source:Ukraine
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

In all three solutions, we denote $\theta=\angle A-\angle D=\angle C-\angle F=\angle E-\angle B$ and assume without loss of generality that $\theta\geqslant 0$.

**Solution.** Let $x=AB=DE$, $y=CD=FA$, $z=EF=BC$. Consider the points $P$, $Q$, and $R$ such that the quadrilaterals $CDEP$, $EFAQ$, and $ABCR$ are parallelograms. We compute

$$\begin{aligned}
\angle PEQ&=\angle FEQ+\angle DEP-\angle E=(180^\circ-\angle F)+(180^\circ-\angle D)-\angle E\\
&=360^\circ-\angle D-\angle E-\angle F=\tfrac12(\angle A+\angle B+\angle C-\angle D-\angle E-\angle F)=\theta/2.
\end{aligned}$$

Similarly, $\angle QAR=\angle RCP=\theta/2$.

![](WW.IMOSHL.2013.G5A.png)

If $\theta=0$, since $\triangle RCP$ is isosceles, $R=P$. Therefore $AB\parallel RC=PC\parallel ED$, so $ABDE$ is a parallelogram. Similarly, $BCEF$ and $CDFA$ are parallelograms. It follows that $AD$, $BE$ and $CF$ meet at their common midpoint.

Now assume $\theta>0$. Since $\triangle PEQ$, $\triangle QAR$, and $\triangle RCP$ are isosceles and have the same angle at the apex, we have $\triangle PEQ\sim\triangle QAR\sim\triangle RCP$ with ratios of similarity $y:z:x$. Thus

$$\triangle PQR\text{ is similar to the triangle with sidelengths }y,\ z,\text{ and }x. \tag{1}$$

Next, notice that

$$\frac{RQ}{QP}=\frac{z}{y}=\frac{RA}{AF}$$

and, using directed angles between rays,

$$\begin{aligned}
\angle(RQ,QP)&=\angle(RQ,QE)+\angle(QE,QP)\\
&=\angle(RQ,QE)+\angle(RA,RQ)=\angle(RA,QE)=\angle(RA,AF).
\end{aligned}$$

Thus $\triangle PQR\sim\triangle FAR$. Since $FA=y$ and $AR=z$, $(1)$ then implies that $FR=x$. Similarly $FP=x$. Therefore $CRFP$ is a rhombus.

We conclude that $CF$ is the perpendicular bisector of $PR$. Similarly, $BE$ is the perpendicular bisector of $PQ$ and $AD$ is the perpendicular bisector of $QR$. It follows that $AD$, $BE$, and $CF$ are concurrent at the circumcenter of $PQR$.


## Solution-2

**Common Preamble**

In all three solutions, we denote $\theta=\angle A-\angle D=\angle C-\angle F=\angle E-\angle B$ and assume without loss of generality that $\theta\geqslant 0$.

**Solution.** Let $X=CD\cap EF$, $Y=EF\cap AB$, $Z=AB\cap CD$, $X'=FA\cap BC$, $Y'=BC\cap DE$, and $Z'=DE\cap FA$. From $\angle A+\angle B+\angle C=360^\circ+\theta/2$ we get $\angle A+\angle B>180^\circ$ and $\angle B+\angle C>180^\circ$, so $Z$ and $X'$ are respectively on the opposite sides of $BC$ and $AB$ from the hexagon. Similar conclusions hold for $X$, $Y$, $Y'$, and $Z'$. Then

$$\angle YZX=\angle B+\angle C-180^\circ=\angle E+\angle F-180^\circ=\angle Y'Z'X',$$

and similarly $\angle ZXY=\angle Z'X'Y'$ and $\angle XYZ=\angle X'Y'Z'$, so $\triangle XYZ\sim\triangle X'Y'Z'$. Thus there is a rotation $R$ which sends $\triangle XYZ$ to a triangle with sides parallel to $\triangle X'Y'Z'$. Since $AB=DE$ we have $R(\overrightarrow{AB})=\overrightarrow{DE}$. Similarly, $R(\overrightarrow{CD})=\overrightarrow{FA}$ and $R(\overrightarrow{EF})=\overrightarrow{BC}$. Therefore

$$\overrightarrow{0}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EF}+\overrightarrow{FA}=(\overrightarrow{AB}+\overrightarrow{CD}+\overrightarrow{EF})+R(\overrightarrow{AB}+\overrightarrow{CD}+\overrightarrow{EF}).$$

If $R$ is a rotation by $180^\circ$, then any two opposite sides of our hexagon are equal and parallel, so the three diagonals meet at their common midpoint. Otherwise, we must have

$$\overrightarrow{AB}+\overrightarrow{CD}+\overrightarrow{EF}=\overrightarrow{0},$$

or else we would have two vectors with different directions whose sum is $\overrightarrow{0}$.

![](WW.IMOSHL.2013.G5B.png)

This allows us to consider a triangle $LMN$ with $\overrightarrow{LM}=\overrightarrow{EF}$, $\overrightarrow{MN}=\overrightarrow{AB}$, and $\overrightarrow{NL}=\overrightarrow{CD}$. Let $O$ be the circumcenter of $\triangle LMN$ and consider the points $O_1,O_2,O_3$ such that $\triangle AO_1B$, $\triangle CO_2D$, and $\triangle EO_3F$ are translations of $\triangle MON$, $\triangle NOL$, and $\triangle LOM$, respectively. Since $FO_3$ and $AO_1$ are translations of $MO$, quadrilateral $AFO_3O_1$ is a parallelogram and $O_3O_1=FA=CD=NL$. Similarly, $O_1O_2=LM$ and $O_2O_3=MN$. Therefore $\triangle O_1O_2O_3\cong\triangle LMN$. Moreover, by means of the rotation $R$ one may check that these triangles have the same orientation.

Let $T$ be the circumcenter of $\triangle O_1O_2O_3$. We claim that $AD$, $BE$, and $CF$ meet at $T$. Let us show that $C$, $T$, and $F$ are collinear. Notice that $CO_2=O_2T=TO_3=O_3F$ since they are all equal to the circumradius of $\triangle LMN$. Therefore $\triangle TO_3F$ and $\triangle CO_2T$ are isosceles. Using directed angles between rays again, we get

$$\angle(TF,TO_3)=\angle(FO_3,FT)\qquad\text{and}\qquad\angle(TO_2,TC)=\angle(CT,CO_2). \tag{2}$$

Also, $T$ and $O$ are the circumcenters of the congruent triangles $\triangle O_1O_2O_3$ and $\triangle LMN$ so we have $\angle(TO_3,TO_2)=\angle(ON,OM)$. Since $CO_2$ and $FO_3$ are translations of $NO$ and $MO$ respectively, this implies

$$\angle(TO_3,TO_2)=\angle(CO_2,FO_3). \tag{3}$$

Adding the three equations in $(2)$ and $(3)$ gives

$$\not\angle(TF,TC)=\not\angle(CT,FT)=-\not\angle(TF,TC)$$

which implies that $T$ is on $CF$. Analogous arguments show that it is on $AD$ and $BE$ also. The desired result follows.


## Solution-3

**Common Preamble**

In all three solutions, we denote $\theta=\angle A-\angle D=\angle C-\angle F=\angle E-\angle B$ and assume without loss of generality that $\theta\geqslant 0$.

**Solution.** Place the hexagon on the complex plane, with $A$ at the origin and vertices labelled clockwise. Now $A$, $B$, $C$, $D$, $E$, $F$ represent the corresponding complex numbers. Also consider the complex numbers $a$, $b$, $c$, $a'$, $b'$, $c'$ given by $B-A=a$, $D-C=b$, $F-E=c$, $E-D=a'$, $A-F=b'$, and $C-B=c'$. Let $k=|a|/|b|$. From $a/b'=-ke^{i\angle A}$ and $a'/b=-ke^{i\angle D}$ we get that $(a'/a)(b'/b)=e^{-i\theta}$ and similarly $(b'/b)(c'/c)=e^{-i\theta}$ and $(c'/c)(a'/a)=e^{-i\theta}$. It follows that $a'=ar$, $b'=br$, and $c'=cr$ for a complex number $r$ with $|r|=1$, as shown below.

![](WW.IMOSHL.2013.G5C.png)

We have

$$0=a+cr+b+ar+c+br=(a+b+c)(1+r).$$

If $r=-1$, then the hexagon is centrally symmetric and its diagonals intersect at its center of symmetry. Otherwise

$$a+b+c=0.$$

Therefore

$$A=0,\quad B=a,\quad C=a+cr,\quad D=c(r-1),\quad E=-br-c,\quad F=-br.$$

Now consider a point $W$ on $AD$ given by the complex number $c(r-1)\lambda$, where $\lambda$ is a real number with $0<\lambda<1$. Since $D\ne A$, we have $r\ne 1$, so we can define $s=1/(r-1)$. From $r\overline r=|r|^2=1$ we get

$$1+s=\frac{r}{r-1}=\frac{r}{r-r\overline r}=\frac{1}{1-\overline r}=-\overline s.$$

Now,

$$\begin{aligned}
W\text{ is on }BE &\iff c(r-1)\lambda-a\parallel a-(-br-c)=b(r-1)\iff c\lambda-as\parallel b\\
&\iff -a\lambda-b\lambda-as\parallel b\iff a(\lambda+s)\parallel b.
\end{aligned}$$

One easily checks that $r\ne\pm1$ implies that $\lambda+s\ne 0$ since $s$ is not real. On the other hand,

$$\begin{aligned}
W\text{ on }CF &\iff c(r-1)\lambda+br\parallel -br-(a+cr)=a(r-1)\iff c\lambda+b(1+s)\parallel a\\
&\iff -a\lambda-b\lambda-b\overline s\parallel a\iff b(\lambda+\overline s)\parallel a\iff b\parallel a(\lambda+s),
\end{aligned}$$

where in the last step we use that $(\lambda+s)(\lambda+\overline s)=|\lambda+s|^2\in\mathbb R_{>0}$. We conclude that $AD\cap BE=CF\cap BE$, and the desired result follows.



# <lo-sample/> WW.IMOSHL.2013.G6

Let the excircle of the triangle $ABC$ lying opposite to $A$ touch its side $BC$ at the point $A_1$. Define the points $B_1$ and $C_1$ analogously. Suppose that the circumcentre of the triangle $A_1B_1C_1$ lies on the circumcircle of the triangle $ABC$. Prove that the triangle $ABC$ is right-angled.

<small>

* domain:Geom
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote the circumcircles of the triangles $ABC$ and $A_1B_1C_1$ by $\Omega$ and $\Gamma$, respectively. Denote the midpoint of the arc $CB$ of $\Omega$ containing $A$ by $A_0$, and define $B_0$ as well as $C_0$ analogously. By our hypothesis the centre $Q$ of $\Gamma$ lies on $\Omega$.

*Lemma.* One has $A_0B_1=A_0C_1$. Moreover, the points $A$, $A_0$, $B_1$, and $C_1$ are concyclic. Finally, the points $A$ and $A_0$ lie on the same side of $B_1C_1$. Similar statements hold for $B$ and $C$.

*Proof.* Let us consider the case $A=A_0$ first. Then the triangle $ABC$ is isosceles at $A$, which implies $AB_1=AC_1$ while the remaining assertions of the Lemma are obvious. So let us suppose $A\ne A_0$ from now on.

By the definition of $A_0$, we have $A_0B=A_0C$. It is also well known and easy to show that $BC_1=CB_1$. Next, we have $\angle C_1BA_0=\angle ABA_0=\angle ACA_0=\angle B_1CA_0$. Hence the triangles $A_0BC_1$ and $A_0CB_1$ are congruent. This implies $A_0C_1=A_0B_1$, establishing the first part of the Lemma. It also follows that $\angle A_0C_1A=\angle A_0B_1A$, as these are exterior angles at the corresponding vertices $C_1$ and $B_1$ of the congruent triangles $A_0BC_1$ and $A_0CB_1$. For that reason the points $A$, $A_0$, $B_1$, and $C_1$ are indeed the vertices of some cyclic quadrilateral two opposite sides of which are $AA_0$ and $B_1C_1$.

Now we turn to the solution. Evidently the points $A_1$, $B_1$, and $C_1$ lie interior to some semicircle arc of $\Gamma$, so the triangle $A_1B_1C_1$ is obtuse-angled. Without loss of generality, we will assume that its angle at $B_1$ is obtuse. Thus $Q$ and $B_1$ lie on different sides of $A_1C_1$; obviously, the same holds for the points $B$ and $B_1$. So, the points $Q$ and $B$ are on the same side of $A_1C_1$.

Notice that the perpendicular bisector of $A_1C_1$ intersects $\Omega$ at two points lying on different sides of $A_1C_1$. By the first statement from the Lemma, both points $B_0$ and $Q$ are among these points of intersection; since they share the same side of $A_1C_1$, they coincide (see Figure 1).

![](WW.IMOSHL.2013.G6A.png)

Figure 1 Now, by the first part of the Lemma again, the lines $QA_0$ and $QC_0$ are the perpendicular bisectors of $B_1C_1$ and $A_1B_1$, respectively. Thus

$$\angle C_1B_0A_1=\angle C_1B_0B_1+\angle B_1B_0A_1=2\angle A_0B_0B_1+2\angle B_1B_0C_0=2\angle A_0B_0C_0=180^\circ-\angle ABC,$$

recalling that $A_0$ and $C_0$ are the midpoints of the arcs $CB$ and $BA$, respectively.

On the other hand, by the second part of the Lemma we have

$$\angle C_1B_0A_1=\angle C_1BA_1=\angle ABC.$$

From the last two equalities, we get $\angle ABC=90^\circ$, whereby the problem is solved.


## Solution-2

Let $Q$ again denote the centre of the circumcircle of the triangle $A_1B_1C_1$, that lies on the circumcircle $\Omega$ of the triangle $ABC$. We first consider the case where $Q$ coincides with one of the vertices of $ABC$, say $Q=B$. Then $BC_1=BA_1$ and consequently the triangle $ABC$ is isosceles at $B$. Moreover we have $BC_1=B_1C$ in any triangle, and hence $BB_1=BC_1=B_1C$; similarly, $BB_1=B_1A$. It follows that $B_1$ is the centre of $\Omega$ and that the triangle $ABC$ has a right angle at $B$.

So from now on we may suppose $Q\notin\{A,B,C\}$. We start with the following well known fact.

*Lemma.* Let $XYZ$ and $X'Y'Z'$ be two triangles with $XY=X'Y'$ and $YZ=Y'Z'$.

(i) If $XZ\ne X'Z'$ and $\angle YZX=\angle Y'Z'X'$, then $\angle ZXY+\angle Z'X'Y'=180^\circ$.

(ii) If $\angle YZX+\angle X'Z'Y'=180^\circ$, then $\angle ZXY=\angle Y'X'Z'$.

*Proof.* For both parts, we may move the triangle $XYZ$ through the plane until $Y=Y'$ and $Z=Z'$. Possibly after reflecting one of the two triangles about $YZ$, we may also suppose that $X$ and $X'$ lie on the same side of $YZ$ if we are in case $(i)$ and on different sides if we are in case $(ii)$. In both cases, the points $X$, $Z$, and $X'$ are collinear due to the angle condition (see Fig. $2$). Moreover we have $X\ne X'$, because in case $(i)$ we assumed $XZ\ne X'Z'$ and in case $(ii)$ these points even lie on different sides of $YZ$. Thus the triangle $XX'Y$ is isosceles at $Y$. The claim now follows by considering the equal angles at its base.

![](WW.IMOSHL.2013.G6B.png)

Figure $2(i)$

![](WW.IMOSHL.2013.G6C.png)

Figure $2(ii)$

Relabeling the vertices of the triangle $ABC$ if necessary we may suppose that $Q$ lies in the interior of the arc $AB$ of $\Omega$ not containing $C$. We will sometimes use tacitly that the six triangles $QBA_1$, $QA_1C$, $QCB_1$, $QB_1A$, $QC_1A$, and $QBC_1$ have the same orientation.

As $Q$ cannot be the circumcentre of the triangle $ABC$, it is impossible that $QA=QB=QC$ and thus we may also suppose that $QC\ne QB$. Now the above Lemma $(i)$ is applicable to the triangles $QB_1C$ and $QC_1B$, since $QB_1=QC_1$ and $B_1C=C_1B$, while $\angle B_1CQ=\angle C_1BQ$ holds as both angles appear over the same side of the chord $QA$ in $\Omega$ (see Fig. $3$). So we get

$$\angle CQB_1+\angle BQC_1=180^\circ. \tag{1}$$

We claim that $QC=QA$. To see this, let us assume for the sake of a contradiction that $QC\ne QA$. Then arguing similarly as before but now with the triangles $QA_1C$ and $QC_1A$ we get

$$\angle A_1QC+\angle C_1QA=180^\circ.$$

Adding this equation to $(1)$, we get $\angle A_1QB_1+\angle BQA=360^\circ$, which is absurd as both summands lie in the interval $(0^\circ,180^\circ)$.

This proves $QC=QA$; so the triangles $QA_1C$ and $QC_1A$ are congruent their sides being equal, which in turn yields

$$\angle A_1QC=\angle C_1QA. \tag{2}$$

Finally our Lemma $(ii)$ is applicable to the triangles $QA_1B$ and $QB_1A$. Indeed we have $QA_1=QB_1$ and $A_1B=B_1A$ as usual, and the angle condition $\angle A_1BQ+\angle QAB_1=180^\circ$ holds as $A$ and $B$ lie on different sides of the chord $QC$ in $\Omega$. Consequently we have

$$\angle BQA_1=\angle B_1QA. \tag{3}$$

From $(1)$ and $(3)$ we get

$$(\angle B_1QC+\angle B_1QA)+(\angle C_1QB-\angle BQA_1)=180^\circ,$$

i.e. $\angle CQA+\angle A_1QC_1=180^\circ$. In light of $(2)$ this may be rewritten as $2\angle CQA=180^\circ$ and as $Q$ lies on $\Omega$ this implies that the triangle $ABC$ has a right angle at $B$.

![](WW.IMOSHL.2013.G6D.png)

Figure 3

### Comment 1

One may also check that $Q$ is in the interior of $\Omega$ if and only if the triangle $ABC$ is acute-angled.

### Comment 2

The original proposal asked to prove the converse statement as well: if the triangle $ABC$ is right-angled, then the point $Q$ lies on its circumcircle. The Problem Selection Committee thinks that the above simplified version is more suitable for the competition.



# <lo-sample/> WW.IMOSHL.2013.N1

Let $\mathbb{Z}_{>0}$ be the set of positive integers. Find all functions $f:\mathbb{Z}_{>0}\to\mathbb{Z}_{>0}$ such that

$$m^2+f(n)\mid mf(m)+n$$

for all positive integers $m$ and $n$.

<small>

* domain:NT
* source:Malaysia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(n)=n$.

</small>

## Solution-1

**Answer:** $f(n)=n$.

Setting $m=n=2$ tells us that $4+f(2)\mid 2f(2)+2$. Since $2f(2)+2<2(4+f(2))$, we must have $2f(2)+2=4+f(2)$, so $f(2)=2$. Plugging in $m=2$ then tells us that $4+f(n)\mid 4+n$, which implies that $f(n)\leqslant n$ for all $n$.

Setting $m=n$ gives $n^2+f(n)\mid nf(n)+n$, so $nf(n)+n\geqslant n^2+f(n)$ which we rewrite as $(n-1)(f(n)-n)\geqslant 0$. Therefore $f(n)\geqslant n$ for all $n\geqslant 2$. This is trivially true for $n=1$ also.

It follows that $f(n)=n$ for all $n$. This function obviously satisfies the desired property.


## Solution-2

**Answer:** $f(n)=n$.

Setting $m=f(n)$ we get $f(n)(f(n)+1)\mid f(n)f(f(n))+n$. This implies that $f(n)\mid n$ for all $n$.

Now let $m$ be any positive integer, and let $p>2m^2$ be a prime number. Note that $p>mf(m)$ also. Plugging in $n=p-mf(m)$ we learn that $m^2+f(n)$ divides $p$. Since $m^2+f(n)$ cannot equal $1$, it must equal $p$. Therefore $p-m^2=f(n)\mid n=p-mf(m)$. But $p-mf(m)<p<2(p-m^2)$, so we must have $p-mf(m)=p-m^2$, i.e., $f(m)=m$.


## Solution-3

**Answer:** $f(n)=n$.

Plugging $m=1$ we obtain $1+f(n)\leqslant f(1)+n$, so $f(n)\leqslant n+c$ for the constant $c=f(1)-1$. Assume that $f(n)\neq n$ for some fixed $n$. When $m$ is large enough (e.g. $m\geqslant\max(n,c+1)$) we have

$$mf(m)+n\leqslant m(m+c)+n\leqslant 2m^2<2(m^2+f(n)),$$

so we must have $mf(m)+n=m^2+f(n)$. This implies that

$$0\neq f(n)-n=m(f(m)-m),$$

which is impossible for $m>|f(n)-n|$. It follows that $f$ is the identity function.



# <lo-sample/> WW.IMOSHL.2013.N2

Prove that for any pair of positive integers $k$ and $n$ there exist $k$ positive integers $m_1,m_2,\ldots,m_k$ such that

$$1+\frac{2^k-1}{n}=\left(1+\frac1{m_1}\right)\left(1+\frac1{m_2}\right)\cdots\left(1+\frac1{m_k}\right).$$

<small>

* domain:NT
* source:Japan
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We proceed by induction on $k$. For $k=1$ the statement is trivial. Assuming we have proved it for $k=j-1$, we now prove it for $k=j$.

*Case 1.* $n=2t-1$ for some positive integer $t$.

Observe that

$$1+\frac{2^j-1}{2t-1}=\frac{2(t+2^{j-1}-1)}{2t}\cdot\frac{2t}{2t-1}=\left(1+\frac{2^{j-1}-1}{t}\right)\left(1+\frac1{2t-1}\right).$$

By the induction hypothesis we can find $m_1,\ldots,m_{j-1}$ such that

$$1+\frac{2^{j-1}-1}{t}=\left(1+\frac1{m_1}\right)\left(1+\frac1{m_2}\right)\cdots\left(1+\frac1{m_{j-1}}\right),$$

so setting $m_j=2t-1$ gives the desired expression.

*Case 2.* $n=2t$ for some positive integer $t$.

Now we have

$$1+\frac{2^j-1}{2t}=\frac{2t+2^j-1}{2t+2^j-2}\cdot\frac{2t+2^j-2}{2t}=\left(1+\frac1{2t+2^j-2}\right)\left(1+\frac{2^{j-1}-1}{t}\right),$$

noting that $2t+2^j-2>0$. Again, we use that

$$1+\frac{2^{j-1}-1}{t}=\left(1+\frac1{m_1}\right)\left(1+\frac1{m_2}\right)\cdots\left(1+\frac1{m_{j-1}}\right).$$

Setting $m_j=2t+2^j-2$ then gives the desired expression.


## Solution-2

Consider the base $2$ expansions of the residues of $n-1$ and $-n$ modulo $2^k$:

$$\begin{aligned}
n-1&\equiv 2^{a_1}+2^{a_2}+\cdots+2^{a_r}\pmod{2^k} &&\text{where } 0\leqslant a_1<a_2<\ldots<a_r\leqslant k-1,\\
-n&\equiv 2^{b_1}+2^{b_2}+\cdots+2^{b_s}\pmod{2^k} &&\text{where } 0\leqslant b_1<b_2<\ldots<b_s\leqslant k-1.
\end{aligned}$$

Since $-1\equiv 2^0+2^1+\cdots+2^{k-1}\pmod{2^k}$, we have $\{a_1,\ldots,a_r\}\cup\{b_1,\ldots,b_s\}=\{0,1,\ldots,k-1\}$ and $r+s=k$. Write

$$\begin{aligned}
S_p&=2^{a_p}+2^{a_{p+1}}+\cdots+2^{a_r} &&\text{for } 1\leqslant p\leqslant r,\\
T_q&=2^{b_1}+2^{b_2}+\cdots+2^{b_q} &&\text{for } 1\leqslant q\leqslant s.
\end{aligned}$$

Also set $S_{r+1}=T_0=0$. Notice that $S_1+T_s=2^k-1$ and $n+T_s\equiv 0\pmod{2^k}$. We have

$$\begin{aligned}
1+\frac{2^k-1}{n}&=\frac{n+S_1+T_s}{n}=\frac{n+S_1+T_s}{n+T_s}\cdot\frac{n+T_s}{n}\\
&=\prod_{p=1}^{r}\frac{n+S_p+T_s}{n+S_{p+1}+T_s}\cdot\prod_{q=1}^{s}\frac{n+T_q}{n+T_{q-1}}\\
&=\prod_{p=1}^{r}\left(1+\frac{2^{a_p}}{n+S_{p+1}+T_s}\right)\cdot\prod_{q=1}^{s}\left(1+\frac{2^{b_q}}{n+T_{q-1}}\right),
\end{aligned}$$

so if we define

$$m_p=\frac{n+S_{p+1}+T_s}{2^{a_p}}\quad\text{for }1\leqslant p\leqslant r\quad\text{and}\quad m_{r+q}=\frac{n+T_{q-1}}{2^{b_q}}\quad\text{for }1\leqslant q\leqslant s,$$

the desired equality holds. It remains to check that every $m_i$ is an integer. For $1\leqslant p\leqslant r$ we have

$$n+S_{p+1}+T_s\equiv n+T_s\equiv 0\pmod{2^{a_p}}$$

and for $1\leqslant q\leqslant r$ we have

$$n+T_{q-1}\equiv n+T_s\equiv 0\pmod{2^{b_q}}.$$

The desired result follows.



# <lo-sample/> WW.IMOSHL.2013.N3

Prove that there exist infinitely many positive integers $n$ such that the largest prime divisor of $n^4+n^2+1$ is equal to the largest prime divisor of $(n+1)^4+(n+1)^2+1$.

<small>

* domain:NT
* source:Belgium
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $p_n$ be the largest prime divisor of $n^4+n^2+1$ and let $q_n$ be the largest prime divisor of $n^2+n+1$. Then $p_n=q_{n^2}$, and from

$$n^4+n^2+1=(n^2+1)^2-n^2=(n^2-n+1)(n^2+n+1)=((n-1)^2+(n-1)+1)(n^2+n+1)$$

it follows that $p_n=\max\{q_n,q_{n-1}\}$ for $n\geqslant 2$. Keeping in mind that $n^2-n+1$ is odd, we have

$$\gcd(n^2+n+1,n^2-n+1)=\gcd(2n,n^2-n+1)=\gcd(n,n^2-n+1)=1.$$

Therefore $q_n\ne q_{n-1}$.

To prove the result, it suffices to show that the set

$$S=\{n\in\mathbb Z_{\geqslant 2}\mid q_n>q_{n-1}\text{ and }q_n>q_{n+1}\}$$

is infinite, since for each $n\in S$ one has

$$p_n=\max\{q_n,q_{n-1}\}=q_n=\max\{q_n,q_{n+1}\}=p_{n+1}.$$

Suppose on the contrary that $S$ is finite. Since $q_2=7<13=q_3$ and $q_3=13>7=q_4$, the set $S$ is non-empty. Since it is finite, we can consider its largest element, say $m$.

Note that it is impossible that $q_m>q_{m+1}>q_{m+2}>\ldots$ because all these numbers are positive integers, so there exists a $k\geqslant m$ such that $q_k<q_{k+1}$ (recall that $q_k\ne q_{k+1}$). Next observe that it is impossible to have $q_k<q_{k+1}<q_{k+2}<\ldots$, because $q_{(k+1)^2}=p_{k+1}=\max\{q_k,q_{k+1}\}=q_{k+1}$, so let us take the smallest $\ell\geqslant k+1$ such that $q_\ell>q_{\ell+1}$. By the minimality of $\ell$ we have $q_{\ell-1}<q_\ell$, so $\ell\in S$. Since $\ell\geqslant k+1>k\geqslant m$, this contradicts the maximality of $m$, and hence $S$ is indeed infinite.

### Comment

Once the factorization of $n^4+n^2+1$ is found and the set $S$ is introduced, the problem is mainly about ruling out the case that

$$q_k<q_{k+1}<q_{k+2}<\ldots \tag{1}$$

might hold for some $k\in\mathbb Z_{>0}$. In the above solution, this is done by observing $q_{(k+1)^2}=\max(q_k,q_{k+1})$. Alternatively one may notice that $(1)$ implies that $q_{j+2}-q_j\geqslant 6$ for $j\geqslant k+1$, since every prime greater than $3$ is congruent to $-1$ or $1$ modulo $6$. Then there is some integer $C\geqslant 0$ such that $q_n\geqslant 3n-C$ for all $n\geqslant k$.

Now let the integer $t$ be sufficiently large (e.g. $t=\max\{k+1,C+3\}$) and set $p=q_{t-1}\geqslant 2t$. Then $p\mid(t-1)^2+(t-1)+1$ implies that $p\mid(p-t)^2+(p-t)+1$, so $p$ and $q_{p-t}$ are prime divisors of $(p-t)^2+(p-t)+1$. But $p-t>t-1\geqslant k$, so $q_{p-t}>q_{t-1}=p$ and $p\cdot q_{p-t}>p^2>(p-t)^2+(p-t)+1$, a contradiction.



# <lo-sample/> WW.IMOSHL.2013.N4

Determine whether there exists an infinite sequence of nonzero digits $a_1,a_2,a_3,\ldots$ and a positive integer $N$ such that for every integer $k>N$, the number $\overline{a_ka_{k-1}\ldots a_1}$ is a perfect square.

<small>

* domain:NT
* source:Iran
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No.

</small>

## Solution-1

**Answer:** No.

Assume that $a_1,a_2,a_3,\ldots$ is such a sequence. For each positive integer $k$, let $y_k=\overline{a_ka_{k-1}\ldots a_1}$. By the assumption, for each $k>N$ there exists a positive integer $x_k$ such that $y_k=x_k^2$.

I. For every $n$, let $5^{\gamma_n}$ be the greatest power of $5$ dividing $x_n$. Let us show first that $2\gamma_n\geqslant n$ for every positive integer $n>N$.

Assume, to the contrary, that there exists a positive integer $n>N$ such that $2\gamma_n<n$, which yields

$$y_{n+1}=\overline{a_{n+1}a_n\ldots a_1}=10^na_{n+1}+\overline{a_na_{n-1}\ldots a_1}=10^na_{n+1}+y_n=5^{2\gamma_n}\left(2^n5^{n-2\gamma_n}a_{n+1}+\frac{y_n}{5^{2\gamma_n}}\right).$$

Since $5\nmid y_n/5^{2\gamma_n}$, we obtain $\gamma_{n+1}=\gamma_n<n<n+1$. By the same arguments we obtain that $\gamma_n=\gamma_{n+1}=\gamma_{n+2}=\ldots$. Denote this common value by $\gamma$.

Now, for each $k\geqslant n$ we have

$$(x_{k+1}-x_k)(x_{k+1}+x_k)=x_{k+1}^2-x_k^2=y_{k+1}-y_k=a_{k+1}\cdot 10^k.$$

One of the numbers $x_{k+1}-x_k$ and $x_{k+1}+x_k$ is not divisible by $5^{\gamma+1}$ since otherwise one would have $5^{\gamma+1}\mid\bigl((x_{k+1}-x_k)+(x_{k+1}+x_k)\bigr)=2x_{k+1}$. On the other hand, we have $5^k\mid(x_{k+1}-x_k)(x_{k+1}+x_k)$, so $5^{k-\gamma}$ divides one of these two factors. Thus we get

$$5^{k-\gamma}\leqslant\max\{x_{k+1}-x_k,x_{k+1}+x_k\}<2x_{k+1}=2\sqrt{y_{k+1}}<2\cdot 10^{(k+1)/2},$$

which implies $5^{2k}<4\cdot 5^{2\gamma}\cdot 10^{k+1}$, or $(5/2)^k<40\cdot 5^{2\gamma}$. The last inequality is clearly false for sufficiently large values of $k$. This contradiction shows that $2\gamma_n\geqslant n$ for all $n>N$.

II. Consider now any integer $k>\max\{N/2,2\}$. Since $2\gamma_{2k+1}\geqslant 2k+1$ and $2\gamma_{2k+2}\geqslant 2k+2$, we have $\gamma_{2k+1}\geqslant k+1$ and $\gamma_{2k+2}\geqslant k+1$. So, from $y_{2k+2}=a_{2k+2}\cdot 10^{2k+1}+y_{2k+1}$ we obtain $5^{2k+2}\mid y_{2k+2}-y_{2k+1}=a_{2k+2}\cdot 10^{2k+1}$ and thus $5\mid a_{2k+2}$, which implies $a_{2k+2}=5$. Therefore,

$$(x_{2k+2}-x_{2k+1})(x_{2k+2}+x_{2k+1})=x_{2k+2}^2-x_{2k+1}^2=y_{2k+2}-y_{2k+1}=5\cdot 10^{2k+1}=2^{2k+1}\cdot 5^{2k+2}.$$

Setting $A_k=x_{2k+2}/5^{k+1}$ and $B_k=x_{2k+1}/5^{k+1}$, which are integers, we obtain

$$(A_k-B_k)(A_k+B_k)=2^{2k+1}. \tag{1}$$

Both $A_k$ and $B_k$ are odd, since otherwise $y_{2k+2}$ or $y_{2k+1}$ would be a multiple of $10$ which is false by $a_1\ne 0$; so one of the numbers $A_k-B_k$ and $A_k+B_k$ is not divisible by $4$. Therefore $(1)$ yields $A_k-B_k=2$ and $A_k+B_k=2^{2k}$, hence $A_k=2^{2k-1}+1$ and thus

$$x_{2k+2}=5^{k+1}A_k=10^{k+1}\cdot 2^{k-2}+5^{k+1}>10^{k+1},$$

since $k\geqslant 2$. This implies that $y_{2k+2}>10^{2k+2}$ which contradicts the fact that $y_{2k+2}$ contains $2k+2$ digits. The desired result follows.


## Solution-2

**Answer:** No.

Again, we assume that a sequence $a_1,a_2,a_3,\ldots$ satisfies the problem conditions, introduce the numbers $x_k$ and $y_k$ as in the previous solution, and notice that

$$y_{k+1}-y_k=(x_{k+1}-x_k)(x_{k+1}+x_k)=10^ka_{k+1} \tag{2}$$

for all $k>N$. Consider any such $k$. Since $a_1\ne 0$, the numbers $x_k$ and $x_{k+1}$ are not multiples of $10$, and therefore the numbers $p_k=x_{k+1}-x_k$ and $q_k=x_{k+1}+x_k$ cannot be simultaneously multiples of $20$, and hence one of them is not divisible either by $4$ or by $5$. In view of $(2)$, this means that the other one is divisible by either $5^k$ or by $2^{k-1}$. Notice also that $p_k$ and $q_k$ have the same parity, so both are even.

On the other hand, we have $x_{k+1}^2=x_k^2+10^ka_{k+1}\geqslant x_k^2+10^k>2x_k^2$, so $x_{k+1}/x_k>\sqrt{2}$, which implies that

$$1<\frac{q_k}{p_k}=1+\frac{2}{x_{k+1}/x_k-1}<1+\frac{2}{\sqrt{2}-1}<6. \tag{3}$$

Thus, if one of the numbers $p_k$ and $q_k$ is divisible by $5^k$, then we have

$$10^{k+1}>10^ka_{k+1}=p_kq_k\geqslant\frac{(5^k)^2}{6}$$

and hence $(5/2)^k<60$ which is false for sufficiently large $k$. So, assuming that $k$ is large, we get that $2^{k-1}$ divides one of the numbers $p_k$ and $q_k$. Hence

$$\{p_k,q_k\}=\{2^{k-1}\cdot 5^{r_k}b_k,\ 2\cdot 5^{k-r_k}c_k\}\quad\text{with nonnegative integers }b_k,\ c_k,\ r_k\text{ such that }b_kc_k=a_{k+1}.$$

Moreover, from $(3)$ we get

$$6>\frac{2^{k-1}\cdot 5^{r_k}b_k}{2\cdot 5^{k-r_k}c_k}\geqslant\frac{1}{36}\cdot\left(\frac{2}{5}\right)^k\cdot 5^{2r_k}\quad\text{and}\quad 6>\frac{2\cdot 5^{k-r_k}c_k}{2^{k-1}\cdot 5^{r_k}b_k}\geqslant\frac{4}{9}\cdot\left(\frac{5}{2}\right)^k\cdot 5^{-2r_k},$$

so

$$\alpha k+c_1<r_k<\alpha k+c_2\qquad\text{for }\alpha=\tfrac12\log_5\left(\tfrac52\right)<1\text{ and some constants }c_2>c_1. \tag{4}$$

Consequently, for $C=c_2-c_1+1-\alpha>0$ we have

$$(k+1)-r_{k+1}\leqslant k-r_k+C. \tag{5}$$

Next, we will use the following easy lemma.

*Lemma.* Let $s$ be a positive integer. Then $5^{s+2^s}\equiv 5^s\pmod{10^s}$.

*Proof.* Euler’s theorem gives $5^{2^s}\equiv 1\pmod{2^s}$, so $5^{s+2^s}-5^s=5^s(5^{2^s}-1)$ is divisible by $2^s$ and $5^s$.

Now, for every large $k$ we have

$$x_{k+1}=\frac{p_k+q_k}{2}=5^{r_k}\cdot 2^{k-2}b_k+5^{k-r_k}c_k\equiv 5^{k-r_k}c_k\pmod{10^{r_k}} \tag{6}$$

since $r_k\leqslant k-2$ by $(4)$; hence $y_{k+1}\equiv 5^{2(k-r_k)}c_k^2\pmod{10^{r_k}}$. Let us consider some large integer $s$, and choose the minimal $k$ such that $2(k-r_k)\geqslant s+2^s$; it exists by $(4)$. Set $d=2(k-r_k)-(s+2^s)$. By $(4)$ we have $2^s<2(k-r_k)<(\frac{2}{\alpha}-2)r_k-\frac{2c_1}{\alpha}$; if $s$ is large this implies $r_k>s$, so $(6)$ also holds modulo $10^s$. Then $(6)$ and the lemma give

$$y_{k+1}\equiv 5^{2(k-r_k)}c_k^2=5^{s+2^s}\cdot 5^dc_k^2\equiv 5^s\cdot 5^dc_k^2\pmod{10^s}. \tag{7}$$

By $(5)$ and the minimality of $k$ we have $d\leqslant 2C$, so $5^dc_k^2\leqslant 5^{2C}\cdot 81=D$. Using $5^4<10^3$ we obtain

$$5^s\cdot 5^dc_k^2<10^{3s/4}D<10^{s-1}$$

for sufficiently large $s$. This, together with $(7)$, shows that the $s$th digit from the right in $y_{k+1}$, which is $a_s$, is zero. This contradicts the problem condition.



# <lo-sample/> WW.IMOSHL.2013.N5

Fix an integer $k \geqslant 2$. Two players, called Ana and Banana, play the following *game of numbers*: Initially, some integer $n \geqslant k$ gets written on the blackboard. Then they take moves in turn, with Ana beginning. A player making a move erases the number $m$ just written on the blackboard and replaces it by some number $m'$ with $k \leqslant m' < m$ that is coprime to $m$. The first player who cannot move anymore loses.

An integer $n \geqslant k$ is called *good* if Banana has a winning strategy when the initial number is $n$, and *bad* otherwise.

Consider two integers $n,n' \geqslant k$ with the property that each prime number $p \leqslant k$ divides $n$ if and only if it divides $n'$. Prove that either both $n$ and $n'$ are good or both are bad.

<small>

* domain:NT
* source:Italy
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let us first observe that the number appearing on the blackboard decreases after every move; so the game necessarily ends after at most $n$ steps, and consequently there always has to be some player possessing a winning strategy. So if some $n \geqslant k$ is bad, then Ana has a winning strategy in the game with starting number $n$.

More precisely, if $n \geqslant k$ is such that there is a good integer $m$ with $n > m \geqslant k$ and $\gcd(m,n)=1$, then $n$ itself is bad, for Ana has the following winning strategy in the game with initial number $n$: She proceeds by first playing $m$ and then using Banana’s strategy for the game with starting number $m$.

Otherwise, if some integer $n \geqslant k$ has the property that every integer $m$ with $n > m \geqslant k$ and $\gcd(m,n)=1$ is bad, then $n$ is good. Indeed, if Ana can make a first move at all in the game with initial number $n$, then she leaves it in a position where the first player has a winning strategy, so that Banana can defeat her.

In particular, this implies that any two good numbers have a non-trivial common divisor. Also, $k$ itself is good.

For brevity, we say that $n \longrightarrow x$ is a *move* if $n$ and $x$ are two coprime integers with $n > x \geqslant k$.

*Claim 1. If $n$ is good and $n'$ is a multiple of $n$, then $n'$ is also good.*

*Proof.* If $n'$ were bad, there would have to be some move $n' \longrightarrow x$, where $x$ is good. As $n'$ is a multiple of $n$ this implies that the two good numbers $n$ and $x$ are coprime, which is absurd.

*Claim 2. If $r$ and $s$ denote two positive integers for which $rs \geqslant k$ is bad, then $r^2s$ is also bad.*

*Proof.* Since $rs$ is bad, there is a move $rs \longrightarrow x$ for some good $x$. Evidently $x$ is coprime to $r^2s$ as well, and hence the move $r^2s \longrightarrow x$ shows that $r^2s$ is indeed bad.

*Claim 3. If $p > k$ is prime and $n \geqslant k$ is bad, then $np$ is also bad.*

*Proof.* Otherwise we choose a counterexample with $n$ being as small as possible. In particular, $np$ is good. Since $n$ is bad, there is a move $n \longrightarrow x$ for some good $x$. Now $np \longrightarrow x$ cannot be a valid move, which tells us that $x$ has to be divisible by $p$. So we can write $x=p^r y$, where $r$ and $y$ denote some positive integers, the latter of which is not divisible by $p$.

Note that $y=1$ is impossible, for then we would have $x=p^r$ and the move $x \longrightarrow k$ would establish that $x$ is bad. In view of this, there is a least power $y^\alpha$ of $y$ that is at least as large as $k$. Since the numbers $np$ and $y^\alpha$ are coprime and the former is good, the latter has to be bad. Moreover, the minimality of $\alpha$ implies $y^\alpha < ky < py = \frac{x}{p^{r-1}} < \frac{n}{p^{r-1}}$. So $p^{r-1}\cdot y^\alpha < n$ and consequently all the numbers $y^\alpha,py^\alpha,\ldots,p^r\cdot y^\alpha=p(p^{r-1}\cdot y^\alpha)$ are bad due to the minimal choice of $n$. But now by Claim $1$ the divisor $x$ of $p^r\cdot y^\alpha$ cannot be good, whereby we have reached a contradiction that proves Claim $3$.

We now deduce the statement of the problem from these three claims. To this end, we call two integers $a,b\geqslant k$ *similar* if they are divisible by the same prime numbers not exceeding $k$. We are to prove that if $a$ and $b$ are similar, then either both of them are good or both are bad. As in this case the product $ab$ is similar to both $a$ and $b$, it suffices to show the following: if $c\geqslant k$ is similar to some of its multiples $d$, then either both $c$ and $d$ are good or both are bad.

Assuming that this is not true in general, we choose a counterexample $(c_0,d_0)$ with $d_0$ being as small as possible. By Claim $1$, $c_0$ is bad whilst $d_0$ is good. Plainly $d_0$ is strictly greater than $c_0$ and hence the quotient $\frac{d_0}{c_0}$ has some prime factor $p$. Clearly $p$ divides $d_0$. If $p\leqslant k$, then $p$ divides $c_0$ as well due to the similarity, and hence $d_0$ is actually divisible by $p^2$. So $\frac{d_0}{p}$ is good by the contrapositive of Claim $2$. Since $c_0\mid \frac{d_0}{p}$, the pair $(c_0,\frac{d_0}{p})$ contradicts the supposed minimality of $d_0$. This proves $p>k$, but now we get the same contradiction using Claim $3$ instead of Claim $2$. Thereby the problem is solved.


## Solution-2

We use the same analysis of the game of numbers as in the first five paragraphs of the first solution. Let us call a prime number $p$ *small* in case $p\leqslant k$ and *big* otherwise. We again call two integers *similar* if their sets of small prime factors coincide.

*Claim 4. For each integer $b\geqslant k$ having some small prime factor, there exists an integer $x$ similar to it with $b\geqslant x\geqslant k$ and having no big prime factors.*

*Proof.* Unless $b$ has a big prime factor we may simply choose $x=b$. Now let $p$ and $q$ denote a small and a big prime factor of $b$, respectively. Let $a$ be the product of all small prime factors of $b$. Further define $n$ to be the least non-negative integer for which the number $x=p^na$ is at least as large as $k$. It suffices to show that $b>x$. This is clear in case $n=0$, so let us assume $n>0$ from now on. Then we have $x<pk$ due to the minimality of $n$, $p\leqslant a$ because $p$ divides $a$ by construction, and $k<q$. Therefore $x<aq$ and, as the right hand side is a product of distinct prime factors of $b$, this implies indeed $x<b$.

Let us now assume that there is a pair $(a,b)$ of similar numbers such that $a$ is bad and $b$ is good. Take such a pair with $\max(a,b)$ being as small as possible. Since $a$ is bad, there exists a move $a\longrightarrow r$ for some good $r$. Since the numbers $k$ and $r$ are both good, they have a common prime factor, which necessarily has to be small. Thus Claim $4$ is applicable to $r$, which yields an integer $r'$ similar to $r$ containing small prime factors only and satisfying $r\geqslant r'\geqslant k$. Since $\max(r,r')=r<a\leqslant\max(a,b)$ the number $r'$ is also good. Now let $p$ denote a common prime factor of the good numbers $r'$ and $b$. By our construction of $r'$, this prime is small and due to the similarities it consequently divides $a$ and $r$, contrary to $a\longrightarrow r$ being a move. Thereby the problem is solved.

### Comment 1

Having reached Claim $4$ of Solution $2$, there are various other ways to proceed. For instance, one may directly obtain the following fact, which seems to be interesting in its own right:

*Claim 5. Any two good numbers have a common small prime factor.*

*Proof.* Otherwise there exists a pair $(b,b')$ of good numbers with $b'\geqslant b\geqslant k$ all of whose common prime factors are big. Choose such a pair with $b'$ being as small as possible. Since $b$ and $k$ are both good, there has to be a common prime factor $p$ of $b$ and $k$. Evidently $p$ is small and thus it cannot divide $b'$, which in turn tells us $b'>b$. Applying Claim $4$ to $b$ we get an integer $x$ with $b\geqslant x\geqslant k$ that is similar to $b$ and has no big prime divisors at all. By our assumption, $b'$ and $x$ are coprime, and as $b'$ is good this implies that $x$ is bad. Consequently there has to be some move $x\longrightarrow b^*$ such that $b^*$ is good. But now all the small prime factors of $b$ also appear in $x$ and thus they cannot divide $b^*$. Therefore the pair $(b^*,b)$ contradicts the supposed minimality of $b'$.

From that point, it is easy to complete the solution: assume that there are two similar integers $a$ and $b$ such that $a$ is bad and $b$ is good. Since $a$ is bad, there is a move $a \longrightarrow b'$ for some good $b'$. By Claim $5$, there is a small prime $p$ dividing $b$ and $b'$. Due to the similarity of $a$ and $b$, the prime $p$ has to divide $a$ as well, but this contradicts the fact that $a \longrightarrow b'$ is a valid move. Thereby the problem is solved.

### Comment 2

There are infinitely many good numbers, e.g. all multiples of $k$. The increasing sequence $b_0,b_1,\ldots$, of all good numbers may be constructed recursively as follows:

* Start with $b_0=k$.

* If $b_n$ has just been defined for some $n\geqslant 0$, then $b_{n+1}$ is the smallest number $b>b_n$ that is coprime to none of $b_0,\ldots,b_n$.

This construction can be used to determine the set of good numbers for any specific $k$ as explained in the next comment. It is already clear that if $k=p^\alpha$ is a prime power, then a number $b\geqslant k$ is good if and only if it is divisible by $p$.

### Comment 3

Let $P>1$ denote the product of all small prime numbers. Then any two integers $a,b\geqslant k$ that are congruent modulo $P$ are similar. Thus the infinite word $W_k=(X_k,X_{k+1},\ldots)$ defined by

$$X_i=\begin{cases}
A & \text{if } i \text{ is bad}\\
B & \text{if } i \text{ is good}
\end{cases}$$

for all $i\geqslant k$ is periodic and the length of its period divides $P$. As the prime power example shows, the true period can sometimes be much smaller than $P$. On the other hand, there are cases where the period is rather large; e.g., if $k=15$, the sequence of good numbers begins with $15,18,20,24,30,36,40,42,45$ and the period of $W_{15}$ is $30$.

### Comment 4

The original proposal contained two questions about the game of numbers, namely $(a)$ to show that if two numbers have the same prime factors then either both are good or both are bad, and $(b)$ to show that the word $W_k$ introduced in the previous comment is indeed periodic. The Problem Selection Committee thinks that the above version of the problem is somewhat easier, even though it demands to prove a stronger result.



# <lo-sample/> WW.IMOSHL.2013.N6

Determine all functions $f:\mathbb{Q}\longrightarrow\mathbb{Z}$ satisfying

$$f\left(\frac{f(x)+a}{b}\right)=f\left(\frac{x+a}{b}\right) \tag{1}$$

for all $x\in\mathbb{Q}$, $a\in\mathbb{Z}$, and $b\in\mathbb{Z}_{>0}$. (Here, $\mathbb{Z}_{>0}$ denotes the set of positive integers.)

<small>

* domain:NT
* source:Israel
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are three kinds of such functions, which are: all constant functions, the floor function, and the ceiling function.

</small>

## Solution-1

**Answer:** There are three kinds of such functions, which are: all constant functions, the floor function, and the ceiling function.

I. We start by verifying that these functions do indeed satisfy (1). This is clear for all constant functions. Now consider any triple $(x,a,b)\in\mathbb{Q}\times\mathbb{Z}\times\mathbb{Z}_{>0}$ and set

$$q=\left\lfloor\frac{x+a}{b}\right\rfloor.$$

This means that $q$ is an integer and $bq\leqslant x+a<b(q+1)$. It follows that $bq\leqslant\lfloor x\rfloor+a<b(q+1)$ holds as well, and thus we have

$$\left\lfloor\frac{\lfloor x\rfloor+a}{b}\right\rfloor=\left\lfloor\frac{x+a}{b}\right\rfloor,$$

meaning that the floor function does indeed satisfy (1). One can check similarly that the ceiling function has the same property.

II. Let us now suppose conversely that the function $f:\mathbb{Q}\longrightarrow\mathbb{Z}$ satisfies (1) for all $(x,a,b)\in\mathbb{Q}\times\mathbb{Z}\times\mathbb{Z}_{>0}$. According to the behaviour of the restriction of $f$ to the integers we distinguish two cases.

*Case 1: There is some $m\in\mathbb{Z}$ such that $f(m)\ne m$.*

Write $f(m)=C$ and let $\eta\in\{-1,+1\}$ and $b$ denote the sign and absolute value of $f(m)-m$, respectively. Given any integer $r$, we may plug the triple $(m,rb-C,b)$ into (1), thus getting $f(r)=f(r-\eta)$. Starting with $m$ and using induction in both directions, we deduce from this that the equation $f(r)=C$ holds for all integers $r$. Now any rational number $y$ can be written in the form $y=\frac pq$ with $(p,q)\in\mathbb{Z}\times\mathbb{Z}_{>0}$, and substituting $(C-p,p-C,q)$ into (1) we get $f(y)=f(0)=C$. Thus $f$ is the constant function whose value is always $C$.

*Case 2: One has $f(m)=m$ for all integers $m$.*

Note that now the special case $b=1$ of (1) takes a particularly simple form, namely

$$f(x)+a=f(x+a)\qquad\text{for all }(x,a)\in\mathbb{Q}\times\mathbb{Z}. \tag{2}$$

Defining $f\left(\frac12\right)=\omega$ we proceed in three steps.

*Step A. We show that $\omega\in\{0,1\}$.*

If $\omega\leqslant 0$, we may plug $\left(\frac12,-\omega,1-2\omega\right)$ into (1), obtaining $0=f(0)=f\left(\frac12\right)=\omega$. In the contrary case $\omega\geqslant 1$ we argue similarly using the triple $\left(\frac12,\omega-1,2\omega-1\right)$.

*Step B. We show that $f(x)=\omega$ for all rational numbers $x$ with $0<x<1$.*

Assume that this fails and pick some rational number $\frac ab\in(0,1)$ with minimal $b$ such that $f\left(\frac ab\right)\ne\omega$. Obviously, $\gcd(a,b)=1$ and $b\geqslant 2$. If $b$ is even, then $a$ has to be odd and we can substitute $\left(\frac12,\frac{a-1}{2},\frac b2\right)$ into (1), which yields

$$f\left(\frac{\omega+(a-1)/2}{b/2}\right)=f\left(\frac ab\right)\ne\omega. \tag{3}$$

Recall that $0\leqslant (a-1)/2<b/2$. Thus, in both cases $\omega=0$ and $\omega=1$, the left-hand part of (3) equals $\omega$ either by the minimality of $b$, or by $f(\omega)=\omega$. A contradiction.

Thus $b$ has to be odd, so $b=2k+1$ for some $k\geqslant 1$. Applying (1) to $(\frac12,k,b)$ we get

$$f\left(\frac{\omega+k}{b}\right)=f\left(\frac12\right)=\omega. \tag{4}$$

Since $a$ and $b$ are coprime, there exist integers $r\in\{1,2,\ldots,b\}$ and $m$ such that $ra-mb=k+\omega$. Note that we actually have $1\leqslant r<b$, since the right hand side is not a multiple of $b$. If $m$ is negative, then we have $ra-mb>b\geqslant k+\omega$, which is absurd. Similarly, $m\geqslant r$ leads to $ra-mb<br-br=0$, which is likewise impossible; so we must have $0\leqslant m\leqslant r-1$.

We finally substitute $(\frac{k+\omega}{b},m,r)$ into (1) and use (4) to learn

$$f\left(\frac{\omega+m}{r}\right)=f\left(\frac ab\right)\neq\omega.$$

But as above one may see that the left hand side has to equal $\omega$ due to the minimality of $b$. This contradiction concludes our step B.

*Step C.* Now notice that if $\omega=0$, then $f(x)=\lfloor x\rfloor$ holds for all rational $x$ with $0\leqslant x<1$ and hence by (2) this even holds for all rational numbers $x$. Similarly, if $\omega=1$, then $f(x)=\lceil x\rceil$ holds for all $x\in\mathbb Q$. Thereby the problem is solved.

### Comment 1

An alternative treatment of Steps B and C from the second case, due to the proposer, proceeds as follows. Let square brackets indicate the floor function in case $\omega=0$ and the ceiling function if $\omega=1$. We are to prove that $f(x)=[x]$ holds for all $x\in\mathbb Q$, and because of Step A and (2) we already know this in case $2x\in\mathbb Z$. Applying (1) to $(2x,0,2)$ we get

$$f(x)=f\left(\frac{f(2x)}{2}\right),$$

and by the previous observation this yields

$$f(x)=\left[\frac{f(2x)}{2}\right]\qquad\text{for all }x\in\mathbb Q. \tag{5}$$

An easy induction now shows

$$f(x)=\left[\frac{f(2^n x)}{2^n}\right]\qquad\text{for all }(x,n)\in\mathbb Q\times\mathbb Z_{>0}. \tag{6}$$

Now suppose first that $x$ is not an integer but can be written in the form $\frac pq$ with $p\in\mathbb Z$ and $q\in\mathbb Z_{>0}$ both being odd. Let $d$ denote the multiplicative order of $2$ modulo $q$ and let $m$ be any large integer. Plugging $n=dm$ into (6) and using (2) we get

$$f(x)=\left[\frac{f(2^{dm}x)}{2^{dm}}\right]=\left[\frac{f(x)+(2^{dm}-1)x}{2^{dm}}\right]=\left[x+\frac{f(x)-x}{2^{dm}}\right].$$

Since $x$ is not an integer, the square bracket function is continuous at $x$; hence as $m$ tends to infinity the above formula gives $f(x)=[x]$. To complete the argument we just need to observe that if some $y\in\mathbb Q$ satisfies $f(y)=[y]$, then (5) yields $f(\frac y2)=f(\frac{[y]}2)=\left[\frac{[y]}2\right]=[\frac y2]$.


## Solution-2

**Answer:** There are three kinds of such functions, which are: all constant functions, the floor function, and the ceiling function.

Here we just give another argument for the second case of the above solution. Again we use equation $(2)$. It follows that the set $S$ of all zeros of $f$ contains for each $x\in\mathbb Q$ exactly one term from the infinite sequence $\ldots,x-2,x-1,x,x+1,x+2,\ldots$.

Next we claim that

$$\text{if }(p,q)\in\mathbb Z\times\mathbb Z_{>0}\text{ and }\frac pq\in S,\text{ then }\frac p{q+1}\in S\text{ holds as well.}\tag{7}$$

To see this we just plug $(\frac pq,p,q+1)$ into $(1)$, thus getting $f(\frac p{q+1})=f(\frac pq)=0$.

From this we get that

$$\text{if }x,y\in\mathbb Q,\ x>y>0,\text{ and }x\in S,\text{ then }y\in S.\tag{8}$$

Indeed, if we write $x=\frac pq$ and $y=\frac rs$ with $p,q,r,s\in\mathbb Z_{>0}$, then $ps>qr$ and $(7)$ tells us

$$0=f\left(\frac pq\right)=f\left(\frac{pr}{qr}\right)=f\left(\frac{pr}{qr+1}\right)=\ldots=f\left(\frac{pr}{ps}\right)=f\left(\frac rs\right).$$

Essentially the same argument also establishes that

$$\text{if }x,y\in\mathbb Q,\ x<y<0,\text{ and }x\in S,\text{ then }y\in S.\tag{9}$$

From $(8)$ and $(9)$ we get $0\in S\subseteq(-1,+1)$ and hence the real number $\alpha=\sup(S)$ exists and satisfies $0\leqslant\alpha\leqslant 1$.

Let us assume that we actually had $0<\alpha<1$. Note that $f(x)=0$ if $x\in(0,\alpha)\cap\mathbb Q$ by $(8)$, and $f(x)=1$ if $x\in(\alpha,1)\cap\mathbb Q$ by $(9)$ and $(2)$. Let $K$ denote the unique positive integer satisfying $K\alpha<1\leqslant(K+1)\alpha$. The first of these two inequalities entails $\alpha<\frac{1+\alpha}{K+1}$, and thus there is a rational number $x\in(\alpha,\frac{1+\alpha}{K+1})$. Setting $y=(K+1)x-1$ and substituting $(y,1,K+1)$ into $(1)$ we learn

$$f\left(\frac{f(y)+1}{K+1}\right)=f\left(\frac{y+1}{K+1}\right)=f(x).$$

Since $\alpha<x<1$ and $0<y<\alpha$, this simplifies to

$$f\left(\frac1{K+1}\right)=1.$$

But, as $0<\frac1{K+1}\leqslant\alpha$, this is only possible if $\alpha=\frac1{K+1}$ and $f(\alpha)=1$. From this, however, we get the contradiction

$$0=f\left(\frac1{(K+1)^2}\right)=f\left(\frac{\alpha+0}{K+1}\right)=f\left(\frac{f(\alpha)+0}{K+1}\right)=f(\alpha)=1.$$

Thus our assumption $0<\alpha<1$ has turned out to be wrong and it follows that $\alpha\in\{0,1\}$. If $\alpha=0$, then we have $S\subseteq(-1,0]$, whence $S=(-1,0]\cap\mathbb Q$, which in turn yields $f(x)=\lceil x\rceil$ for all $x\in\mathbb Q$ due to $(2)$. Similarly, $\alpha=1$ entails $S=[0,1)\cap\mathbb Q$ and $f(x)=\lfloor x\rfloor$ for all $x\in\mathbb Q$. Thereby the solution is complete.

### Comment 2

It seems that all solutions to this problems involve some case distinction separating the constant solutions from the unbounded ones, though the “descriptions” of the cases may be different depending on the work that has been done at the beginning of the solution. For instance, these two cases can also be “$f$ is periodic on the integers” and “$f$ is not periodic on the integers”. The case leading to the unbounded solutions appears to be the harder one.

In most approaches, the cases leading to the two functions $x \longmapsto \lfloor x\rfloor$ and $x \longmapsto \lceil x\rceil$ can easily be treated parallelly, but sometimes it may be useful to know that there is some symmetry in the problem interchanging these two functions. Namely, if a function $f:\mathbb{Q}\longrightarrow\mathbb{Z}$ satisfies $(1)$, then so does the function $g:\mathbb{Q}\longrightarrow\mathbb{Z}$ defined by $g(x)=-f(-x)$ for all $x\in\mathbb{Q}$. For that reason, we could have restricted our attention to the case $\omega=0$ in the first solution and, once $\alpha\in\{0,1\}$ had been obtained, to the case $\alpha=0$ in the second solution.



# <lo-sample/> WW.IMOSHL.2013.N7

Let $\nu$ be an irrational positive number, and let $m$ be a positive integer. A pair $(a,b)$ of positive integers is called *good* if

$$a\lceil b\nu\rceil-b\lfloor a\nu\rfloor=m. \tag{*}$$

A good pair $(a,b)$ is called *excellent* if neither of the pairs $(a-b,b)$ and $(a,b-a)$ is good. (As usual, by $\lfloor x\rfloor$ and $\lceil x\rceil$ we denote the integer numbers such that $x-1<\lfloor x\rfloor\leqslant x$ and $x\leqslant\lceil x\rceil<x+1$.)

Prove that the number of excellent pairs is equal to the sum of the positive divisors of $m$.

<small>

* domain:NT
* source:U.S.A.
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For positive integers $a$ and $b$, let us denote

$$f(a,b)=a\lceil b\nu\rceil-b\lfloor a\nu\rfloor.$$

We will deal with various values of $m$; thus it is convenient to say that a pair $(a,b)$ is *$m$-good* or *$m$-excellent* if the corresponding conditions are satisfied.

To start, let us investigate how the values $f(a+b,b)$ and $f(a,b+a)$ are related to $f(a,b)$. If $\{a\nu\}+\{b\nu\}<1$, then we have $\lfloor(a+b)\nu\rfloor=\lfloor a\nu\rfloor+\lfloor b\nu\rfloor$ and $\lceil(a+b)\nu\rceil=\lceil a\nu\rceil+\lceil b\nu\rceil-1$, so

$$f(a+b,b)=(a+b)\lceil b\nu\rceil-b(\lfloor a\nu\rfloor+\lfloor b\nu\rfloor)=f(a,b)+b(\lceil b\nu\rceil-\lfloor b\nu\rfloor)=f(a,b)+b$$

and

$$f(a,b+a)=a(\lceil b\nu\rceil+\lceil a\nu\rceil-1)-(b+a)\lfloor a\nu\rfloor=f(a,b)+a(\lceil a\nu\rceil-1-\lfloor a\nu\rfloor)=f(a,b).$$

Similarly, if $\{a\nu\}+\{b\nu\}\geqslant 1$ then one obtains

$$f(a+b,b)=f(a,b)\quad\text{and}\quad f(a,b+a)=f(a,b)+a.$$

So, in both cases one of the numbers $f(a+b,a)$ and $f(a,b+a)$ is equal to $f(a,b)$ while the other is greater than $f(a,b)$ by one of $a$ and $b$. Thus, exactly one of the pairs $(a+b,b)$ and $(a,b+a)$ is excellent (for an appropriate value of $m$).

Now let us say that the pairs $(a+b,b)$ and $(a,b+a)$ are the *children* of the pair $(a,b)$, while this pair is their *parent*. Next, if a pair $(c,d)$ can be obtained from $(a,b)$ by several passings from a parent to a child, we will say that $(c,d)$ is a *descendant* of $(a,b)$, while $(a,b)$ is an *ancestor* of $(c,d)$ (a pair is neither an ancestor nor a descendant of itself). Thus each pair $(a,b)$ has two children, it has a unique parent if $a\ne b$, and no parents otherwise. Therefore, each pair of distinct positive integers has a unique ancestor of the form $(a,a)$; our aim is now to find how many $m$-excellent descendants each such pair has.

Notice now that if a pair $(a,b)$ is $m$-excellent then $\min\{a,b\}\leqslant m$. Indeed, if $a=b$ then $f(a,a)=a=m$, so the statement is valid. Otherwise, the pair $(a,b)$ is a child of some pair $(a',b')$. If $b=b'$ and $a=a'+b'$, then we should have $m=f(a,b)=f(a',b')+b'$, so $b=b'=m-f(a',b')<m$. Similarly, if $a=a'$ and $b=b'+a'$ then $a<m$.

Let us consider the set $S_m$ of all pairs $(a,b)$ such that $f(a,b)\leqslant m$ and $\min\{a,b\}\leqslant m$. Then all the ancestors of the elements in $S_m$ are again in $S_m$, and each element in $S_m$ either is of the form $(a,a)$ with $a\leqslant m$, or has a unique ancestor of this form. From the arguments above we see that all $m$-excellent pairs lie in $S_m$.

We claim now that the set $S_m$ is finite. Indeed, assume, for instance, that it contains infinitely many pairs $(c,d)$ with $d>2m$. Such a pair is necessarily a child of $(c,d-c)$, and thus a descendant of some pair $(c,d')$ with $m<d'\leqslant 2m$. Therefore, one of the pairs $(a,b)\in S_m$ with $m<b\leqslant 2m$ has infinitely many descendants in $S_m$, and all these descendants have the form $(a,b+ka)$ with $k$ a positive integer. Since $f(a,b+ka)$ does not decrease as $k$ grows, it becomes constant for $k\geqslant k_0$, where $k_0$ is some positive integer. This means that $\{a\nu\}+\{(b+ka)\nu\}<1$ for all $k\geqslant k_0$. But this yields $1>\{(b+ka)\nu\}=\{(b+k_0a)\nu\}+(k-k_0)\{a\nu\}$ for all $k>k_0$, which is absurd.

Similarly, one can prove that $S_m$ contains finitely many pairs $(c,d)$ with $c>2m$, thus finitely many elements at all.

We are now prepared for proving the following crucial lemma.

**Lemma.** Consider any pair $(a,b)$ with $f(a,b)\neq m$. Then the number $g(a,b)$ of its $m$-excellent descendants is equal to the number $h(a,b)$ of ways to represent the number $t=m-f(a,b)$ as $t=ka+\ell b$ with $k$ and $\ell$ being some nonnegative integers.

*Proof.* We proceed by induction on the number $N$ of descendants of $(a,b)$ in $S_m$. If $N=0$ then clearly $g(a,b)=0$. Assume that $h(a,b)>0$; without loss of generality, we have $a\leqslant b$. Then, clearly, $m-f(a,b)\geqslant a$, so $f(a,b+a)\leqslant f(a,b)+a\leqslant m$ and $a\leqslant m$, hence $(a,b+a)\in S_m$ which is impossible. Thus in the base case we have $g(a,b)=h(a,b)=0$, as desired.

Now let $N>0$. Assume that $f(a+b,b)=f(a,b)+b$ and $f(a,b+a)=f(a,b)$ (the other case is similar). If $f(a,b)+b\neq m$, then by the induction hypothesis we have

$$g(a,b)=g(a+b,b)+g(a,b+a)=h(a+b,b)+h(a,b+a).$$

Notice that both pairs $(a+b,b)$ and $(a,b+a)$ are descendants of $(a,b)$ and thus each of them has strictly less descendants in $S_m$ than $(a,b)$ does.

Next, each one of the $h(a+b,b)$ representations of $m-f(a+b,b)=m-b-f(a,b)$ as the sum $k'(a+b)+\ell'b$ provides the representation $m-f(a,b)=ka+\ell b$ with $k=k'<k'+\ell'+1=\ell$. Similarly, each one of the $h(a,b+a)$ representations of $m-f(a,b+a)=m-f(a,b)$ as the sum $k'a+\ell'(b+a)$ provides the representation $m-f(a,b)=ka+\ell b$ with $k=k'+\ell'\geqslant\ell'=\ell$. This correspondence is obviously bijective, so

$$h(a,b)=h(a+b,b)+h(a,b+a)=g(a,b),$$

as required.

Finally, if $f(a,b)+b=m$ then $(a+b,b)$ is $m$-excellent, so $g(a,b)=1+g(a,b+a)=1+h(a,b+a)$ by the induction hypothesis. On the other hand, the number $m-f(a,b)=b$ has a representation $0\cdot a+1\cdot b$ and sometimes one more representation as $ka+0\cdot b$; this last representation exists simultaneously with the representation $m-f(a,b+a)=ka+0\cdot(b+a)$, so $h(a,b)=1+h(a,b+a)$ as well. Thus in this case the step is also proved.

Now it is easy to finish the solution. There exists a unique $m$-excellent pair of the form $(a,a)$, and each other $m$-excellent pair $(a,b)$ has a unique ancestor of the form $(x,x)$ with $x<m$. By the lemma, for every $x<m$ the number of its $m$-excellent descendants is $h(x,x)$, which is the number of ways to represent $m-f(x,x)=m-x$ as $kx+\ell x$ (with nonnegative integer $k$ and $\ell$). This number is $0$ if $x\nmid m$, and $m/x$ otherwise. So the total number of excellent pairs is

$$1+\sum_{x\mid m,\ x<m}\frac{m}{x}=1+\sum_{d\mid m,\ d>1}d=\sum_{d\mid m}d,$$

as required.

### Comment

Let us present a sketch of an outline of a different solution. The plan is to check that the number of excellent pairs does not depend on the (irrational) number $\nu$, and to find this number for some appropriate value of $\nu$. For that, we first introduce some geometrical language. We deal only with the excellent pairs $(a,b)$ with $a\ne b$.

*Part I.* Given an irrational positive $\nu$, for every positive integer $n$ we introduce two integral points $F_\nu(n)=(n,\lfloor n\nu\rfloor)$ and $C_\nu(n)=(n,\lceil n\nu\rceil)$ on the coordinate plane $Oxy$. Then $(*)$ reads as $[OF_\nu(a)C_\nu(b)]=m/2$; here $[\cdot]$ stands for the signed area. Next, we rewrite in these terms the condition on a pair $(a,b)$ to be excellent. Let $\ell_\nu$, $\ell_\nu^+$, and $\ell_\nu^-$ be the lines determined by the equations $y=\nu x$, $y=\nu x+1$, and $y=\nu x-1$, respectively.

*a).* Firstly, we deal with all excellent pairs $(a,b)$ with $a<b$. Given some value of $a$, all the points $C$ such that $[OF_\nu(a)C]=m/2$ lie on some line $f_\nu(a)$; if there exist any good pairs $(a,b)$ at all, this line has to contain at least one integral point, which happens exactly when $\gcd(a,\lfloor a\nu\rfloor)\mid m$.

Let $P_\nu(a)$ be the point of intersection of $\ell_\nu^+$ and $f_\nu(a)$, and let $p_\nu(a)$ be its abscissa; notice that $p_\nu(a)$ is irrational if it is nonzero. Now, if $(a,b)$ is good, then the point $C_\nu(b)$ lies on $f_\nu(a)$, which means that the point of $f_\nu(a)$ with abscissa $b$ lies between $\ell_\nu$ and $\ell_\nu^+$ and is integral. If in addition the pair $(a,b-a)$ is not good, then the point of $f_\nu(a)$ with abscissa $b-a$ lies above $\ell_\nu^+$ (see Fig. $1$). Thus, the pair $(a,b)$ with $b>a$ is excellent exactly when $p_\nu(a)$ lies between $b-a$ and $b$, and the point of $f_\nu(a)$ with abscissa $b$ is integral (which means that this point is $C_\nu(b)$).

Notice now that, if $p_\nu(a)>a$, then the number of excellent pairs of the form $(a,b)$ (with $b>a$) is $\gcd(a,\lfloor a\nu\rfloor)$.

![](WW.IMOSHL.2013.N7A.png)

Figure 1

![](WW.IMOSHL.2013.N7B.png)

Figure 2

*b).* Analogously, considering the pairs $(a,b)$ with $a>b$, we fix the value of $b$, introduce the line $c_\nu(b)$ containing all the points $F$ with $[OFC_\nu(b)]=m/2$, assume that this line contains an integral point (which means $\gcd(b,\lceil b\nu\rceil)\mid m$), and denote the common point of $c_\nu(b)$ and $\ell_\nu^-$ by $Q_\nu(b)$, its abscissa being $q_\nu(b)$. Similarly to the previous case, we obtain that the pair $(a,b)$ is excellent exactly when $q_\nu(a)$ lies between $a-b$ and $a$, and the point of $c_\nu(b)$ with abscissa $a$ is integral (see Fig. $2$). Again, if $q_\nu(b)>b$, then the number of excellent pairs of the form $(a,b)$ (with $a>b$) is $\gcd(b,\lceil b\nu\rceil)$.

*Part II, sketchy.* Having obtained such a description, one may check how the number of excellent pairs changes as $\nu$ grows. (Having done that, one may find this number for one appropriate value of $\nu$; for instance, it is relatively easy to make this calculation for $\nu\in\left(1,1+\frac1m\right)$.)

Consider, for the initial value of $\nu$, some excellent pair $(a,t)$ with $a>t$. As $\nu$ grows, this pair eventually stops being excellent; this happens when the point $Q_\nu(t)$ passes through $F_\nu(a)$. At the same moment, the pair $(a+t,t)$ becomes excellent instead.

This process halts when the point $Q_\nu(t)$ eventually disappears, i.e. when $\nu$ passes through the ratio of the coordinates of the point $T=C_\nu(t)$. Hence, the point $T$ afterwards is regarded as $F_\nu(t)$. Thus, all the old excellent pairs of the form $(a,t)$ with $a>t$ disappear; on the other hand, the same number of excellent pairs with the first element being $t$ just appear.

Similarly, if some pair $(t,b)$ with $t<b$ is initially $\nu$-excellent, then at some moment it stops being excellent when $P_\nu(t)$ passes through $C_\nu(b)$; at the same moment, the pair $(t,b-t)$ becomes excellent. This process eventually stops when $b-t<t$. At this moment, again the second element of the pair becomes fixed, and the first one starts to increase.

These ideas can be made precise enough to show that the number of excellent pairs remains unchanged, as required.

We should warn the reader that the rigorous elaboration of Part II is technically quite involved, mostly by the reason that the set of moments when the collection of excellent pairs changes is infinite. Especially much care should be applied to the limit points of this set, which are exactly the points when the line $\ell_\nu$ passes through some point of the form $C_\nu(b)$.

The same ideas may be explained in an algebraic language instead of a geometrical one; the same technicalities remain in this way as well.
