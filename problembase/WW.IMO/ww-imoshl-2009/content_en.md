# <lo-sample/> WW.IMOSHL.2009.A1

Find the largest possible integer $k$, such that the following statement is true:

Let $2009$ arbitrary non-degenerated triangles be given. In every triangle the three sides are colored, such that one is blue, one is red and one is white. Now, for every color separately, let us sort the lengths of the sides. We obtain

$$\begin{aligned}
b_1\leq b_2\leq\ldots\leq b_{2009}&\qquad\text{the lengths of the blue sides,}\\
r_1\leq r_2\leq\ldots\leq r_{2009}&\qquad\text{the lengths of the red sides,}\\
\text{and}\qquad w_1\leq w_2\leq\ldots\leq w_{2009}&\qquad\text{the lengths of the white sides.}
\end{aligned}$$

Then there exist $k$ indices $j$ such that we can form a non-degenerated triangle with side lengths $b_j$, $r_j$, $w_j$.

<small>

* domain:Alg
* source:Czech Republic
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=1$

</small>

## Solution-1

We will prove that the largest possible number $k$ of indices satisfying the given condition is one.

Firstly we prove that $b_{2009}$, $r_{2009}$, $w_{2009}$ are always lengths of the sides of a triangle. Without loss of generality we may assume that $w_{2009}\geq r_{2009}\geq b_{2009}$. We show that the inequality $b_{2009}+r_{2009}>w_{2009}$ holds. Evidently, there exists a triangle with side lengths $w$, $b$, $r$ for the white, blue and red side, respectively, such that $w_{2009}=w$. By the conditions of the problem we have $b+r>w$, $b_{2009}\geq b$ and $r_{2009}\geq r$. From these inequalities it follows

$$b_{2009}+r_{2009}\geq b+r>w=w_{2009}.$$

Secondly we will describe a sequence of triangles for which $w_j,b_j,r_j$ with $j<2009$ are not the lengths of the sides of a triangle. Let us define the sequence $\Delta_j$, $j=1,2,\ldots,2009$, of triangles, where $\Delta_j$ has

a blue side of length $2j$,

a red side of length $j$ for all $j\leq 2008$ and $4018$ for $j=2009$,

and a white side of length $j+1$ for all $j\leq 2007$, $4018$ for $j=2008$ and $1$ for $j=2009$.

Since

$$\begin{aligned}
(j+1)+j&>2j&\geq j+1&>j, &\text{if }&j\leq 2007,\\
2j+j&>4018>2j&&>j, &\text{if }&j=2008,\\
4018+1&>2j&=4018&>1, &\text{if }&j=2009,
\end{aligned}$$

such a sequence of triangles exists. Moreover, $w_j=j$, $r_j=j$ and $b_j=2j$ for $1\leq j\leq 2008$. Then

$$w_j+r_j=j+j=2j=b_j,$$

i.e., $b_j$, $r_j$ and $w_j$ are not the lengths of the sides of a triangle for $1\leq j\leq 2008$.



# <lo-sample/> WW.IMOSHL.2009.A2

Let $a$, $b$, $c$ be positive real numbers such that $\frac{1}{a}+\frac{1}{b}+\frac{1}{c}=a+b+c$. Prove that

$$\frac{1}{(2a+b+c)^2}+\frac{1}{(2b+c+a)^2}+\frac{1}{(2c+a+b)^2}\leqslant\frac{3}{16}.$$

<small>

* domain:Alg
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For positive real numbers $x$, $y$, $z$, from the arithmetic-geometric-mean inequality,

$$2x+y+z=(x+y)+(x+z)\geqslant 2\sqrt{(x+y)(x+z)},$$

we obtain

$$\frac{1}{(2x+y+z)^2}\leqslant\frac{1}{4(x+y)(x+z)}.$$

Applying this to the left-hand side terms of the inequality to prove, we get

$$\begin{aligned}
&\frac{1}{(2a+b+c)^2}+\frac{1}{(2b+c+a)^2}+\frac{1}{(2c+a+b)^2}\\
&\qquad\leqslant\frac{1}{4(a+b)(a+c)}+\frac{1}{4(b+c)(b+a)}+\frac{1}{4(c+a)(c+b)}\\
&\qquad=\frac{(b+c)+(c+a)+(a+b)}{4(a+b)(b+c)(c+a)}=\frac{a+b+c}{2(a+b)(b+c)(c+a)}.
\end{aligned}\tag{1}$$

A second application of the inequality of the arithmetic-geometric mean yields

$$a^2b+a^2c+b^2a+b^2c+c^2a+c^2b\geqslant 6abc,$$

or, equivalently,

$$9(a+b)(b+c)(c+a)\geqslant 8(a+b+c)(ab+bc+ca).\tag{2}$$

The supposition $\frac{1}{a}+\frac{1}{b}+\frac{1}{c}=a+b+c$ can be written as

$$ab+bc+ca=abc(a+b+c).\tag{3}$$

Applying the arithmetic-geometric-mean inequality $x^2y^2+x^2z^2\geqslant 2x^2yz$ thrice, we get

$$a^2b^2+b^2c^2+c^2a^2\geqslant a^2bc+ab^2c+abc^2,$$

which is equivalent to

$$(ab+bc+ca)^2\geqslant 3abc(a+b+c).\tag{4}$$

Combining $(1)$, $(2)$, $(3)$, and $(4)$, we will finish the proof:

$$\begin{aligned}
\frac{a+b+c}{2(a+b)(b+c)(c+a)}
&=\frac{(a+b+c)(ab+bc+ca)}{2(a+b)(b+c)(c+a)}\cdot\frac{ab+bc+ca}{abc(a+b+c)}\cdot\frac{abc(a+b+c)}{(ab+bc+ca)^2}\\
&\leq \frac{9}{2\cdot 8}\cdot 1\cdot\frac{1}{3}=\frac{3}{16}.
\end{aligned}$$


## Solution-2

Equivalently, we prove the homogenized inequality

$$\frac{(a+b+c)^2}{(2a+b+c)^2}+\frac{(a+b+c)^2}{(a+2b+c)^2}+\frac{(a+b+c)^2}{(a+b+2c)^2}\leq \frac{3}{16}(a+b+c)\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right)$$

for all positive real numbers $a$, $b$, $c$. Without loss of generality we choose $a+b+c=1$. Thus, the problem is equivalent to prove for all $a,b,c>0$, fulfilling this condition, the inequality

$$\frac{1}{(1+a)^2}+\frac{1}{(1+b)^2}+\frac{1}{(1+c)^2}\leq\frac{3}{16}\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right). \tag{5}$$

Applying Jensen’s inequality to the function $f(x)=\dfrac{x}{(1+x)^2}$, which is concave for $0\leq x\leq 2$ and increasing for $0\leq x\leq 1$, we obtain

$$\alpha\frac{a}{(1+a)^2}+\beta\frac{b}{(1+b)^2}+\gamma\frac{c}{(1+c)^2}\leq(\alpha+\beta+\gamma)\frac{A}{(1+A)^2},\quad\text{where}\quad A=\frac{\alpha a+\beta b+\gamma c}{\alpha+\beta+\gamma}.$$

Choosing $\alpha=\dfrac{1}{a}$, $\beta=\dfrac{1}{b}$, and $\gamma=\dfrac{1}{c}$, we can apply the harmonic-arithmetic-mean inequality

$$A=\frac{3}{\frac{1}{a}+\frac{1}{b}+\frac{1}{c}}\leq\frac{a+b+c}{3}=\frac{1}{3}<1.$$

Finally we prove $(5)$:

$$\begin{aligned}
\frac{1}{(1+a)^2}+\frac{1}{(1+b)^2}+\frac{1}{(1+c)^2}
&\leq\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right)\frac{A}{(1+A)^2}\\
&\leq\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right)\frac{\frac{1}{3}}{(1+\frac{1}{3})^2}
=\frac{3}{16}\left(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}\right).
\end{aligned}$$



# <lo-sample/> WW.IMOSHL.2009.A3

Determine all functions $f$ from the set of positive integers into the set of positive integers such that for all $x$ and $y$ there exists a non degenerated triangle with sides of lengths

$$x,\quad f(y)\quad\text{and}\quad f(y+f(x)-1).$$

<small>

* domain:Alg
* source:France
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=x$

</small>

## Solution-1

The identity function $f(x)=x$ is the only solution of the problem.

If $f(x)=x$ for all positive integers $x$, the given three lengths are $x$, $y=f(y)$ and $z=f(y+f(x)-1)=x+y-1$. Because of $x\geq 1$, $y\geq 1$ we have $z\geq \max\{x,y\}>|x-y|$ and $z<x+y$. From this it follows that a triangle with these side lengths exists and does not degenerate. We prove in several steps that there is no other solution.

*Step 1.* We show $f(1)=1$.

If we had $f(1)=1+m>1$ we would conclude $f(y)=f(y+m)$ for all $y$ considering the triangle with the side lengths $1$, $f(y)$ and $f(y+m)$. Thus, $f$ would be $m$-periodic and, consequently, bounded. Let $B$ be a bound, $f(x)\leq B$. If we choose $x>2B$ we obtain the contradiction $x>2B\geq f(y)+f(y+f(x)-1)$.

*Step 2.* For all positive integers $z$, we have $f(f(z))=z$.

Setting $x=z$ and $y=1$ this follows immediately from Step 1.

*Step 3.* For all integers $z\geq 1$, we have $f(z)\leq z$.

Let us show, that the contrary leads to a contradiction. Assume $w+1=f(z)>z$ for some $z$. From Step 1 we know that $w\geq z\geq 2$. Let $M=\max\{f(1),f(2),\ldots,f(w)\}$ be the largest value of $f$ for the first $w$ integers. First we show, that no positive integer $t$ exists with

$$f(t)>\frac{z-1}{w}\cdot t+M, \tag{1}$$

otherwise we decompose the smallest value $t$ as $t=wr+s$ where $r$ is an integer and $1\leq s\leq w$. Because of the definition of $M$, we have $t>w$. Setting $x=z$ and $y=t-w$ we get from the triangle inequality

$$z+f(t-w)>f((t-w)+f(z)-1)=f(t-w+w)=f(t).$$

Hence,

$$f(t-w)\geq f(t)-(z-1)>\frac{z-1}{w}(t-w)+M,$$

a contradiction to the minimality of $t$.

Therefore the inequality (1) fails for all $t\geq 1$, we have proven

$$f(t)\leq \frac{z-1}{w}\cdot t+M, \tag{2}$$

instead.

Now, using (2), we finish the proof of Step 3. Because of $z\leqslant w$ we have $\dfrac{z-1}{w}<1$ and we can choose an integer $t$ sufficiently large to fulfill the condition

$$\left(\frac{z-1}{w}\right)^2t+\left(\frac{z-1}{w}+1\right)M<t.$$

Applying (2) twice we get

$$f\bigl(f(t)\bigr)\leqslant\frac{z-1}{w}f(t)+M\leqslant\frac{z-1}{w}\left(\frac{z-1}{w}t+M\right)+M<t$$

in contradiction to Step 2, which proves Step 3.

*Final step.* Thus, following Step 2 and Step 3, we obtain

$$z=f(f(z))\leqslant f(z)\leqslant z$$

and $f(z)=z$ for all positive integers $z$ is proven.



# <lo-sample/> WW.IMOSHL.2009.A4

Let $a$, $b$, $c$ be positive real numbers such that $ab+bc+ca\leqslant 3abc$. Prove that

$$\sqrt{\frac{a^2+b^2}{a+b}}+\sqrt{\frac{b^2+c^2}{b+c}}+\sqrt{\frac{c^2+a^2}{c+a}}+3\leqslant\sqrt{2}\left(\sqrt{a+b}+\sqrt{b+c}+\sqrt{c+a}\right).$$

<small>

* domain:Alg
* source:Belarus
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Starting with the terms of the right-hand side, the quadratic-arithmetic-mean inequality yields

$$\begin{aligned}
\sqrt{2}\sqrt{a+b}&=2\sqrt{\frac{ab}{a+b}}\sqrt{\frac12\left(2+\frac{a^2+b^2}{ab}\right)}\\
&\geqslant 2\sqrt{\frac{ab}{a+b}}\cdot\frac12\left(\sqrt{2}+\sqrt{\frac{a^2+b^2}{ab}}\right)=\sqrt{\frac{2ab}{a+b}}+\sqrt{\frac{a^2+b^2}{a+b}}
\end{aligned}$$

and, analogously,

$$\sqrt{2}\sqrt{b+c}\geqslant\sqrt{\frac{2bc}{b+c}}+\sqrt{\frac{b^2+c^2}{b+c}},\qquad
\sqrt{2}\sqrt{c+a}\geqslant\sqrt{\frac{2ca}{c+a}}+\sqrt{\frac{c^2+a^2}{c+a}}.$$

Applying the inequality between the arithmetic mean and the squared harmonic mean will finish the proof:

$$\sqrt{\frac{2ab}{a+b}}+\sqrt{\frac{2bc}{b+c}}+\sqrt{\frac{2ca}{c+a}}\geqslant 3\cdot\sqrt{\frac{3}{\sqrt{\frac{a+b}{2ab}}^{2}+\sqrt{\frac{b+c}{2bc}}^{2}+\sqrt{\frac{c+a}{2ca}}^{2}}}=3\cdot\sqrt{\frac{3abc}{ab+bc+ca}}\geqslant 3.$$



# <lo-sample/> WW.IMOSHL.2009.A5

Let $f$ be any function that maps the set of real numbers into the set of real numbers. Prove that there exist real numbers $x$ and $y$ such that

$$f(x-f(y))>yf(x)+x.$$

<small>

* domain:Alg
* source:Belarus
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume that

$$f(x-f(y))\leq yf(x)+x \quad \text{for all real } x,y. \tag{1}$$

Let $a=f(0)$. Setting $y=0$ in $(1)$ gives $f(x-a)\leq x$ for all real $x$ and, equivalently,

$$f(y)\leq y+a \quad \text{for all real } y. \tag{2}$$

Setting $x=f(y)$ in $(1)$ yields in view of $(2)$

$$a=f(0)\leq yf(f(y))+f(y)\leq yf(f(y))+y+a.$$

This implies $0\leq y(f(f(y))+1)$ and thus

$$f(f(y))\geq -1 \quad \text{for all } y>0. \tag{3}$$

From $(2)$ and $(3)$ we obtain $-1\leq f(f(y))\leq f(y)+a$ for all $y>0$, so

$$f(y)\geq -a-1 \quad \text{for all } y>0. \tag{4}$$

Now we show that

$$f(x)\leq 0 \quad \text{for all real } x. \tag{5}$$

Assume the contrary, i.e. there is some $x$ such that $f(x)>0$. Take any $y$ such that

$$y<x-a \quad \text{and} \quad y<\frac{-a-x-1}{f(x)}.$$

Then in view of $(2)$

$$x-f(y)\geq x-(y+a)>0$$

and with $(1)$ and $(4)$ we obtain

$$yf(x)+x\geq f(x-f(y))\geq -a-1,$$

whence

$$y\geq \frac{-a-x-1}{f(x)}$$

contrary to our choice of $y$. Thereby, we have established $(5)$.

Setting $x=0$ in $(5)$ leads to $a=f(0)\leq 0$ and $(2)$ then yields

$$f(x)\leq x \quad \text{for all real } x. \tag{6}$$

Now choose $y$ such that $y>0$ and $y>-f(-1)-1$ and set $x=f(y)-1$. From $(1)$, $(5)$ and $(6)$ we obtain

$$f(-1)=f(x-f(y))\leqslant yf(x)+x=yf(f(y)-1)+f(y)-1\leqslant y(f(y)-1)-1\leqslant-y-1,$$

i.e. $y\leqslant-f(-1)-1$, a contradiction to the choice of $y$.


## Solution-2

Assume that

$$f(x-f(y))\leqslant yf(x)+x\quad\text{for all real }x,y. \tag{7}$$

Let $a=f(0)$. Setting $y=0$ in $(7)$ gives $f(x-a)\leqslant x$ for all real $x$ and, equivalently,

$$f(y)\leqslant y+a\quad\text{for all real }y. \tag{8}$$

Now we show that

$$f(z)\geqslant 0\quad\text{for all }z\geqslant 1. \tag{9}$$

Let $z\geqslant 1$ be fixed, set $b=f(z)$ and assume that $b<0$. Setting $x=w+b$ and $y=z$ in $(7)$ gives

$$f(w)-zf(w+b)\leqslant w+b\quad\text{for all real }w. \tag{10}$$

Applying $(10)$ to $w,w+b,\ldots,w+(n-1)b$, where $n=1,2,\ldots$, leads to

$$\begin{aligned}
f(w)-z^nf(w+nb)={}&(f(w)-zf(w+b))+z(f(w+b)-zf(w+2b))\\
&+\cdots+z^{n-1}(f(w+(n-1)b)-zf(w+nb))\\
\leqslant{}&(w+b)+z(w+2b)+\cdots+z^{n-1}(w+nb).
\end{aligned}$$

From $(8)$ we obtain

$$f(w+nb)\leqslant w+nb+a$$

and, thus, we have for all positive integers $n$

$$f(w)\leqslant(1+z+\cdots+z^{n-1}+z^n)w+(1+2z+\cdots+nz^{n-1}+nz^n)b+z^na. \tag{11}$$

With $w=0$ we get

$$a\leqslant(1+2z+\cdots+nz^{n-1}+nz^n)b+az^n. \tag{12}$$

In view of the assumption $b<0$ we find some $n$ such that

$$a>(nb+a)z^n \tag{13}$$

because the right hand side tends to $-\infty$ as $n\to\infty$. Now $(12)$ and $(13)$ give the desired contradiction and $(9)$ is established. In addition, we have for $z=1$ the strict inequality

$$f(1)>0. \tag{14}$$

Indeed, assume that $f(1)=0$. Then setting $w=-1$ and $z=1$ in $(11)$ leads to

$$f(-1)\leqslant-(n+1)+a$$

which is false if $n$ is sufficiently large.

To complete the proof we set $t=\min\{-a,-2/f(1)\}$. Setting $x=1$ and $y=t$ in $(7)$ gives

$$f(1-f(t))\leqslant tf(1)+1\leqslant-2+1=-1. \tag{15}$$

On the other hand, by (8) and the choice of $t$ we have $f(t)\leqslant t+a\leqslant 0$ and hence $1-f(t)\geqslant 1$. The inequality (9) yields

$$f(1-f(t))\geqslant 0,$$

which contradicts (15).



# <lo-sample/> WW.IMOSHL.2009.A6

Suppose that $s_1,s_2,s_3,\ldots$ is a strictly increasing sequence of positive integers such that the subsequences

$$s_{s_1},\ s_{s_2},\ s_{s_3},\ \ldots \qquad \text{and} \qquad s_{s_1+1},\ s_{s_2+1},\ s_{s_3+1},\ \ldots$$

are both arithmetic progressions. Prove that $s_1,s_2,s_3,\ldots$ is itself an arithmetic progression.

<small>

* domain:Alg
* source:United States of America
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $D$ be the common difference of the progression $s_{s_1},s_{s_2},\ldots$. Let for $n=1,2,\ldots$

$$d_n=s_{n+1}-s_n.$$

We have to prove that $d_n$ is constant. First we show that the numbers $d_n$ are bounded. Indeed, by supposition $d_n\geqslant 1$ for all $n$. Thus, we have for all $n$

$$d_n=s_{n+1}-s_n\leqslant d_{s_n}+d_{s_n+1}+\cdots+d_{s_{n+1}-1}=s_{s_{n+1}}-s_{s_n}=D.$$

The boundedness implies that there exist

$$m=\min\{d_n:n=1,2,\ldots\}\quad\text{and}\quad M=\max\{d_n:n=1,2,\ldots\}.$$

It suffices to show that $m=M$. Assume that $m<M$. Choose $n$ such that $d_n=m$. Considering a telescoping sum of $m=d_n=s_{n+1}-s_n$ items not greater than $M$ leads to

$$D=s_{s_{n+1}}-s_{s_n}=s_{s_n+m}-s_{s_n}=d_{s_n}+d_{s_n+1}+\cdots+d_{s_n+m-1}\leqslant mM \tag{1}$$

and equality holds if and only if all items of the sum are equal to $M$. Now choose $n$ such that $d_n=M$. In the same way, considering a telescoping sum of $M$ items not less than $m$ we obtain

$$D=s_{s_{n+1}}-s_{s_n}=s_{s_n+M}-s_{s_n}=d_{s_n}+d_{s_n+1}+\cdots+d_{s_n+M-1}\geqslant Mm \tag{2}$$

and equality holds if and only if all items of the sum are equal to $m$. The inequalities $(1)$ and $(2)$ imply that $D=Mm$ and that

$$\begin{aligned}
d_{s_n}&=d_{s_n+1}=\cdots=d_{s_{n+1}-1}=M &&\text{if }d_n=m,\\
d_{s_n}&=d_{s_n+1}=\cdots=d_{s_{n+1}-1}=m &&\text{if }d_n=M.
\end{aligned}$$

Hence, $d_n=m$ implies $d_{s_n}=M$. Note that $s_n\geqslant s_1+(n-1)\geqslant n$ for all $n$ and moreover $s_n>n$ if $d_n=n$, because in the case $s_n=n$ we would have $m=d_n=d_{s_n}=M$ in contradiction to the assumption $m<M$. In the same way $d_n=M$ implies $d_{s_n}=m$ and $s_n>n$. Consequently, there is a strictly increasing sequence $n_1,n_2,\ldots$ such that

$$d_{s_{n_1}}=M,\quad d_{s_{n_2}}=m,\quad d_{s_{n_3}}=M,\quad d_{s_{n_4}}=m,\quad\ldots.$$

The sequence $d_{s_1},d_{s_2},\ldots$ is the sequence of pairwise differences of $s_{s_1+1},s_{s_2+1},\ldots$ and $s_{s_1},s_{s_2},\ldots$, hence also an arithmetic progression. Thus $m=M$.


## Solution-2

Let the integers $D$ and $E$ be the common differences of the progressions $s_{s_1},s_{s_2},\ldots$ and $s_{s_1+1},s_{s_2+1},\ldots$, respectively. Let briefly $A=s_{s_1}-D$ and $B=s_{s_1+1}-E$. Then, for all positive integers $n$,

$$s_{s_n}=A+nD,\qquad s_{s_n+1}=B+nE.$$

Since the sequence $s_1,s_2,\ldots$ is strictly increasing, we have for all positive integers $n$

$$s_{s_n}<s_{s_n+1}\leq s_{s_{n+1}},$$

which implies

$$A+nD<B+nE\leq A+(n+1)D,$$

and thereby

$$0<B-A+n(E-D)\leq D,$$

which implies $D-E=0$ and thus

$$0\leq B-A\leq D. \tag{3}$$

Let $m=\min\{s_{n+1}-s_n:n=1,2,\ldots\}$. Then

$$B-A=(s_{s_1+1}-E)-(s_{s_1}-D)=s_{s_1+1}-s_{s_1}\geq m \tag{4}$$

and

$$D=A+(s_1+1)D-(A+s_1D)=s_{s_{s_1+1}}-s_{s_{s_1}}=s_{B+D}-s_{A+D}\geq m(B-A). \tag{5}$$

From $(3)$ we consider two cases.

*Case 1.* $B-A=D$.

Then, for each positive integer $n$, $s_{s_n+1}=B+nD=A+(n+1)D=s_{s_{n+1}}$, hence $s_{n+1}=s_n+1$ and $s_1,s_2,\ldots$ is an arithmetic progression with common difference $1$.

*Case 2.* $B-A<D$. Choose some positive integer $N$ such that $s_{N+1}-s_N=m$. Then

$$\begin{aligned}
m(A-B+D-1)&=m((A+(N+1)D)-(B+ND+1))\\
&\leq s_{A+(N+1)D}-s_{B+ND+1}=s_{s_{s_{N+1}}}-s_{s_{s_N+1}+1}\\
&=(A+s_{N+1}D)-(B+(s_N+1)D)=(s_{N+1}-s_N)D+A-B-D\\
&=mD+A-B-D,
\end{aligned}$$

i.e.,

$$(B-A-m)+(D-m(B-A))\leq 0. \tag{6}$$

The inequalities $(4)$-$(6)$ imply that

$$B-A=m\quad\text{and}\quad D=m(B-A).$$

Assume that there is some positive integer $n$ such that $s_{n+1}>s_n+m$. Then

$$m(m+1)\leq m(s_{n+1}-s_n)\leq s_{s_{n+1}}-s_{s_n}=(A+(n+1)D)-(A+nD)=D=m(B-A)=m^2,$$

a contradiction. Hence $s_1,s_2,\ldots$ is an arithmetic progression with common difference $m$.



# <lo-sample/> WW.IMOSHL.2009.A7

Find all functions $f$ from the set of real numbers into the set of real numbers which satisfy for all real $x,y$ the identity

$$f(xf(x+y))=f(yf(x))+x^2.$$

<small>

* domain:Alg
* source:Japan
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=x$ and $f(x)=-x$

</small>

## Solution-1

It is no hard to see that the two functions given by $f(x)=x$ and $f(x)=-x$ for all real $x$ respectively solve the functional equation. In the sequel, we prove that there are no further solutions.

Let $f$ be a function satisfying the given equation. It is clear that $f$ cannot be a constant. Let us first show that $f(0)=0$. Suppose that $f(0)\ne 0$. For any real $t$, substituting $(x,y)=(0,\frac{t}{f(0)})$ into the given functional equation, we obtain

$$f(0)=f(t), \tag{1}$$

contradicting the fact that $f$ is not a constant function. Therefore, $f(0)=0$. Next for any $t$, substituting $(x,y)=(t,0)$ and $(x,y)=(t,-t)$ into the given equation, we get

$$f(tf(t))=f(0)+t^2=t^2,$$

and

$$f(tf(0))=f(-tf(t))+t^2,$$

respectively. Therefore, we conclude that

$$f(tf(t))=t^2,\quad f(-tf(t))=-t^2,\qquad\text{for every real }t. \tag{2}$$

Consequently, for every real $v$, there exists a real $u$, such that $f(u)=v$. We also see that if $f(t)=0$, then $0=f(tf(t))=t^2$ so that $t=0$, and thus $0$ is the only real number satisfying $f(t)=0$.

We next show that for any real number $s$,

$$f(-s)=-f(s). \tag{3}$$

This is clear if $f(s)=0$. Suppose now $f(s)<0$, then we can find a number $t$ for which $f(s)=-t^2$. As $t\ne 0$ implies $f(t)\ne 0$, we can also find number $a$ such that $af(t)=s$. Substituting $(x,y)=(t,a)$ into the given equation, we get

$$f(tf(t+a))=f(af(t))+t^2=f(s)+t^2=0,$$

and therefore, $tf(t+a)=0$, which implies $t+a=0$, and hence $s=-tf(t)$. Consequently, $f(-s)=f(tf(t))=t^2=-(-t^2)=-f(s)$ holds in this case.

Finally, suppose $f(s)>0$ holds. Then there exists a real number $t\ne 0$ for which $f(s)=t^2$. Choose a number $a$ such that $tf(a)=s$. Substituting $(x,y)=(t,a-t)$ into the given equation, we get $f(s)=f(tf(a))=f((a-t)f(t))+t^2=f((a-t)f(t))+f(s)$. So we have $f((a-t)f(t))=0$, from which we conclude that $(a-t)f(t)=0$. Since $f(t)\ne 0$, we get $a=t$ so that $s=tf(t)$ and thus we see $f(-s)=f(-tf(t))=-t^2=-f(s)$ holds in this case also. This observation finishes the proof of $(3)$.

By substituting $(x,y)=(s,t)$, $(x,y)=(t,-s-t)$ and $(x,y)=(-s-t,s)$ into the given equation, we obtain

$$\begin{aligned}
f(sf(s+t)) &= f(tf(s))+s^2,\\
f(tf(-s)) &= f((-s-t)f(t))+t^2,
\end{aligned}$$

and

$$f((-s-t)f(-t))=f(sf(-s-t))+(s+t)^2,$$

respectively. Using the fact that $f(-x)=-f(x)$ holds for all $x$ to rewrite the second and the third equation, and rearranging the terms, we obtain

$$\begin{aligned}
f(tf(s))-f(sf(s+t)) &= -s^2,\\
f(tf(s))-f((s+t)f(t)) &= -t^2,\\
f((s+t)f(t))+f(sf(s+t)) &= (s+t)^2.
\end{aligned}$$

Adding up these three equations now yields $2f(tf(s))=2ts$, and therefore, we conclude that $f(tf(s))=ts$ holds for every pair of real numbers $s,t$. By fixing $s$ so that $f(s)=1$, we obtain $f(x)=sx$. In view of the given equation, we see that $s=\pm1$. It is easy to check that both functions $f(x)=x$ and $f(x)=-x$ satisfy the given functional equation, so these are the desired solutions.


## Solution-2

As in Solution $1$ we obtain $(1)$, $(2)$ and $(3)$.

Now we prove that $f$ is injective. For this purpose, let us assume that $f(r)=f(s)$ for some $r\ne s$. Then, by $(2)$

$$r^2=f(rf(r))=f(rf(s))=f((s-r)f(r))+r^2,$$

where the last statement follows from the given functional equation with $x=r$ and $y=s-r$. Hence, $h=(s-r)f(r)$ satisfies $f(h)=0$ which implies $h^2=f(hf(h))=f(0)=0$, i.e., $h=0$. Then, by $s\ne r$ we have $f(r)=0$ which implies $r=0$, and finally $f(s)=f(r)=f(0)=0$. Analogously, it follows that $s=0$ which gives the contradiction $r=s$.

To prove $|f(1)|=1$ we apply $(2)$ with $t=1$ and also with $t=f(1)$ and obtain $f(f(1))=1$ and $(f(1))^2=f(f(1)\cdot f(f(1)))=f(f(1))=1$.

Now we choose $\eta\in\{-1,1\}$ with $f(1)=\eta$. Using that $f$ is odd and the given equation with $x=1,y=z$ (second equality) and with $x=-1,y=z+2$ (fourth equality) we obtain

$$\begin{aligned}
f(z)+2\eta &= \eta(f(z\eta)+2)=\eta(f(f(z+1))+1)=\eta(-f(-f(z+1))+1)\\
&= -\eta f((z+2)f(-1))=-\eta f((z+2)(-\eta))=\eta f((z+2)\eta)=f(z+2).
\end{aligned}\tag{4}$$

Hence,

$$f(z+2\eta)=\eta f(\eta z+2)=\eta(f(\eta z)+2\eta)=f(z)+2.$$

Using this argument twice we obtain

$$f(z+4\eta)=f(z+2\eta)+2=f(z)+4.$$

Substituting $z=2f(x)$ we have

$$f(2f(x))+4=f(2f(x)+4\eta)=f(2f(x+2)),$$

where the last equality follows from $(4)$. Applying the given functional equation we proceed to

$$f(2f(x+2))=f(xf(2))+4=f(2\eta x)+4$$

where the last equality follows again from $(4)$ with $z=0$, i.e., $f(2)=2\eta$. Finally, $f(2f(x))=f(2\eta x)$ and by injectivity of $f$ we get $2f(x)=2\eta x$ and hence the two solutions.



# <lo-sample/> WW.IMOSHL.2009.C1

Consider $2009$ cards, each having one gold side and one black side, lying in parallel on a long table. Initially all cards show their gold sides. Two players, standing by the same long side of the table, play a game with alternating moves. Each move consists of choosing a block of $50$ consecutive cards, the leftmost of which is showing gold, and turning them all over, so those which showed gold now show black and vice versa. The last player who can make a legal move wins.

**(A)** Does the game necessarily end?

**(B)** Does there exist a winning strategy for the starting player?

<small>

* domain:Comb
* source:New Zealand
* questionType:A:QTY_DecideUniversal
* questionType:B:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:**(A)** Yes; **(B)** No (the non-starting player always wins).

</small>

## Solution-1

**(A)** We interpret a card showing black as the digit $0$ and a card showing gold as the digit $1$. Thus each position of the $2009$ cards, read from left to right, corresponds bijectively to a nonnegative integer written in binary notation of $2009$ digits, where leading zeros are allowed. Each move decreases this integer, so the game must end.

**(B)** We show that there is no winning strategy for the starting player. We label the cards from right to left by $1,\ldots,2009$ and consider the set $S$ of cards with labels $50i$, $i=1,2,\ldots,40$. Let $g_n$ be the number of cards from $S$ showing gold after $n$ moves. Obviously, $g_0=40$. Moreover, $|g_n-g_{n+1}|=1$ as long as the play goes on. Thus, after an odd number of moves, the non-starting player finds a card from $S$ showing gold and hence can make a move. Consequently, this player always wins.



# <lo-sample/> WW.IMOSHL.2009.C2

For any integer $n \geq 2$, let $N(n)$ be the maximal number of triples $(a_i,b_i,c_i)$, $i=1,\ldots,N(n)$, consisting of nonnegative integers $a_i,b_i$ and $c_i$ such that the following two conditions are satisfied:

(1) $a_i+b_i+c_i=n$ for all $i=1,\ldots,N(n)$,

(2) If $i\ne j$, then $a_i\ne a_j$, $b_i\ne b_j$ and $c_i\ne c_j$.

Determine $N(n)$ for all $n\geq 2$.

<small>

* domain:Comb
* source:Romania
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$N(n)=\left\lfloor\frac{2n}{3}\right\rfloor+1$

</small>

### Comment

The original problem was formulated for $m$-tuples instead for triples. The numbers $N(m,n)$ are then defined similarly to $N(n)$ in the case $m=3$. The numbers $N(3,n)$ and $N(n,n)$ should be determined. The case $m=3$ is the same as in the present problem. The upper bound for $N(n,n)$ can be proved by a simple generalization. The construction of a set of triples attaining the bound can be easily done by induction from $n$ to $n+2$.

## Solution-1

Let $n\geq 2$ be an integer and let $\{T_1,\ldots,T_N\}$ be any set of triples of nonnegative integers satisfying the conditions (1) and (2). Since the $a$-coordinates are pairwise distinct we have

$$\sum_{i=1}^{N} a_i \geq \sum_{i=1}^{N}(i-1)=\frac{N(N-1)}{2}.$$

Analogously,

$$\sum_{i=1}^{N} b_i \geq \frac{N(N-1)}{2}\quad\text{and}\quad \sum_{i=1}^{N} c_i \geq \frac{N(N-1)}{2}.$$

Summing these three inequalities and applying (1) yields

$$3\frac{N(N-1)}{2}\leq \sum_{i=1}^{N}a_i+\sum_{i=1}^{N}b_i+\sum_{i=1}^{N}c_i=\sum_{i=1}^{N}(a_i+b_i+c_i)=nN,$$

hence $3\frac{N-1}{2}\leq n$ and, consequently,

$$N\leq \left\lfloor\frac{2n}{3}\right\rfloor+1.$$

By constructing examples, we show that this upper bound can be attained, so $N(n)=\lfloor\frac{2n}{3}\rfloor+1$.

We distinguish the cases $n=3k-1$, $n=3k$ and $n=3k+1$ for $k\geqslant 1$ and present the extremal examples in form of a table.

$n=3k-1$  
$\left\lfloor\frac{2n}{3}\right\rfloor+1=2k$

| $a_i$ | $b_i$ | $c_i$ |
|---|---|---|
| $0$ | $k+1$ | $2k-2$ |
| $1$ | $k+2$ | $2k-4$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $k-1$ | $2k$ | $0$ |
| $k$ | $0$ | $2k-1$ |
| $k+1$ | $1$ | $2k-3$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $2k-1$ | $k-1$ | $1$ |

$n=3k$  
$\left\lfloor\frac{2n}{3}\right\rfloor+1=2k+1$

| $a_i$ | $b_i$ | $c_i$ |
|---|---|---|
| $0$ | $k$ | $2k$ |
| $1$ | $k+1$ | $2k-2$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $k$ | $2k$ | $0$ |
| $k+1$ | $0$ | $2k-1$ |
| $k+2$ | $1$ | $2k-3$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $2k$ | $k-1$ | $1$ |

$n=3k+1$  
$\left\lfloor\frac{2n}{3}\right\rfloor+1=2k+1$

| $a_i$ | $b_i$ | $c_i$ |
|---|---|---|
| $0$ | $k$ | $2k+1$ |
| $1$ | $k+1$ | $2k-1$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $k$ | $2k$ | $1$ |
| $k+1$ | $0$ | $2k$ |
| $k+2$ | $1$ | $2k-2$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $2k$ | $k-1$ | $2$ |

It can be easily seen that the conditions $(1)$ and $(2)$ are satisfied and that we indeed have $\left\lfloor\frac{2n}{3}\right\rfloor+1$ triples in each case.

### Comment

A cute combinatorial model is given by an equilateral triangle, partitioned into $n^2$ congruent equilateral triangles by $n-1$ equidistant parallels to each of its three sides. Two chess-like bishops placed at any two vertices of the small triangles are said to *menace* one another if they lie on a same parallel. The problem is to determine the largest number of bishops that can be placed so that none menaces another. A bishop may be assigned three coordinates $a,b,c$, namely the numbers of sides of small triangles they are off each of the sides of the big triangle. It is readily seen that the sum of these coordinates is always $n$, therefore fulfilling the requirements.



# <lo-sample/> WW.IMOSHL.2009.C3

Let $n$ be a positive integer. Given a sequence $\varepsilon_1,\ldots,\varepsilon_{n-1}$ with $\varepsilon_i=0$ or $\varepsilon_i=1$ for each $i=1,\ldots,n-1$, the sequences $a_0,\ldots,a_n$ and $b_0,\ldots,b_n$ are constructed by the following rules:

$$a_0=b_0=1,\quad a_1=b_1=7,$$

$$a_{i+1}=\begin{cases}2a_{i-1}+3a_i,&\text{if }\varepsilon_i=0,\\3a_{i-1}+a_i,&\text{if }\varepsilon_i=1,\end{cases}\qquad\text{for each }i=1,\ldots,n-1,$$

$$b_{i+1}=\begin{cases}2b_{i-1}+3b_i,&\text{if }\varepsilon_{n-i}=0,\\3b_{i-1}+b_i,&\text{if }\varepsilon_{n-i}=1,\end{cases}\qquad\text{for each }i=1,\ldots,n-1.$$

Prove that $a_n=b_n$.

<small>

* domain:Comb
* source:Russian Federation
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For a binary word $w=\sigma_1\ldots\sigma_n$ of length $n$ and a letter $\sigma\in\{0,1\}$ let $w\sigma=\sigma_1\ldots\sigma_n\sigma$ and $\sigma w=\sigma\sigma_1\ldots\sigma_n$. Moreover let $\overline{w}=\sigma_n\ldots\sigma_1$ and let $\emptyset$ be the empty word (of length $0$ and with $\overline{\emptyset}=\emptyset$). Let $(u,v)$ be a pair of two real numbers. For binary words $w$ we define recursively the numbers $(u,v)^w$ as follows:

$$(u,v)^\emptyset=v,\quad (u,v)^0=2u+3v,\quad (u,v)^1=3u+v,$$

$$(u,v)^{w\sigma\varepsilon}=\begin{cases}2(u,v)^w+3(u,v)^{w\sigma},&\text{if }\varepsilon=0,\\3(u,v)^w+(u,v)^{w\sigma},&\text{if }\varepsilon=1.\end{cases}$$

It easily follows by induction on the length of $w$ that for all real numbers $u_1,v_1,u_2,v_2,\lambda_1$ and $\lambda_2$

$$(\lambda_1u_1+\lambda_2u_2,\lambda_1v_1+\lambda_2v_2)^w=\lambda_1(u_1,v_1)^w+\lambda_2(u_2,v_2)^w \tag{1}$$

and that for $\varepsilon\in\{0,1\}$

$$(u,v)^{\varepsilon w}=(v,(u,v)^\varepsilon)^w. \tag{2}$$

Obviously, for $n\geq 1$ and $w=\varepsilon_1\ldots\varepsilon_{n-1}$, we have $a_n=(1,7)^w$ and $b_n=(1,7)^{\overline{w}}$. Thus it is sufficient to prove that

$$(1,7)^w=(1,7)^{\overline{w}} \tag{3}$$

for each binary word $w$. We proceed by induction on the length of $w$. The assertion is obvious if $w$ has length $0$ or $1$. Now let $w\sigma\varepsilon$ be a binary word of length $n\geq 2$ and suppose that the assertion is true for all binary words of length at most $n-1$.

Note that $(2,1)^\sigma=7=(1,7)^\emptyset$ for $\sigma\in\{0,1\}$, $(1,7)^0=23$, and $(1,7)^1=10$.

First let $\varepsilon=0$. Then in view of the induction hypothesis and the equalities $(1)$ and $(2)$, we obtain

$$\begin{aligned}
(1,7)^{w\sigma 0}&=2(1,7)^w+3(1,7)^{w\sigma}=2(1,7)^{\overline{w}}+3(1,7)^{\sigma\overline{w}}=2(2,1)^{\sigma\overline{w}}+3(1,7)^{\sigma\overline{w}}\\
&=(7,23)^{\sigma\overline{w}}=(1,7)^{0\sigma\overline{w}}.
\end{aligned}$$

Now let $\varepsilon=1$. Analogously, we obtain

$$\begin{aligned}
(1,7)^{w\sigma 1} &= 3(1,7)^w+(1,7)^{w\sigma}=3(1,7)^{\overline w}+(1,7)^{\sigma\overline w}=3(2,1)^{\sigma\overline w}+(1,7)^{\sigma\overline w}\\
&=(7,10)^{\sigma\overline w}=(1,7)^{1\sigma\overline w}.
\end{aligned}$$

Thus the induction step is complete, $(3)$ and hence also $a_n=b_n$ are proved.

### Comment

The original solution uses the relation

$$(1,7)^{\alpha\beta w}=((1,7)^w,(1,7)^{\beta w})^\alpha,\quad \alpha,\beta\in\{0,1\},$$

which can be proved by induction on the length of $w$. Then $(3)$ also follows by induction on the length of $w$:

$$(1,7)^{\alpha\beta w}=((1,7)^w,(1,7)^{\beta w})^\alpha=((1,7)^{\overline w},(1,7)^{\overline w\beta})^\alpha=(1,7)^{\overline w\beta\alpha}.$$

Here $w$ may be the empty word.



# <lo-sample/> WW.IMOSHL.2009.C4

For an integer $m \geqslant 1$, we consider partitions of a $2^m \times 2^m$ chessboard into rectangles consisting of cells of the chessboard, in which each of the $2^m$ cells along one diagonal forms a separate rectangle of side length $1$. Determine the smallest possible sum of rectangle perimeters in such a partition.

<small>

* domain:Comb
* source:Netherlands
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$(m+1)2^{m+2}$

</small>

## Solution-1

For a $k \times k$ chessboard, we introduce in a standard way coordinates of the vertices of the cells and assume that the cell $C_{ij}$ in row $i$ and column $j$ has vertices $(i-1,j-1)$, $(i-1,j)$, $(i,j-1)$, $(i,j)$, where $i,j \in \{1,\ldots,k\}$. Without loss of generality assume that the cells $C_{ii}$, $i=1,\ldots,k$, form a separate rectangle. Then we may consider the boards $B_k=\bigcup_{1\leqslant i<j\leqslant k} C_{ij}$ below that diagonal and the congruent board $B'_k=\bigcup_{1\leqslant j<i\leqslant k} C_{ij}$ above that diagonal separately because no rectangle can simultaneously cover cells from $B_k$ and $B'_k$. We will show that for $k=2^m$ the smallest total perimeter of a rectangular partition of $B_k$ is $m2^{m+1}$. Then the overall answer to the problem is $2\cdot m2^{m+1}+4\cdot 2^m=(m+1)2^{m+2}$.

First we inductively construct for $m \geqslant 1$ a partition of $B_{2^m}$ with total perimeter $m2^{m+1}$. If $m=0$, the board $B_{2^m}$ is empty and the total perimeter is $0$. For $m \geqslant 0$, the board $B_{2^{m+1}}$ consists of a $2^m \times 2^m$ square in the lower right corner with vertices $(2^m,2^m)$, $(2^m,2^{m+1})$, $(2^{m+1},2^m)$, $(2^{m+1},2^{m+1})$ to which two boards congruent to $B_{2^m}$ are glued along the left and the upper margin. The square together with the inductive partitions of these two boards yield a partition with total perimeter $4\cdot 2^m+2\cdot m2^{m+1}=(m+1)2^{m+2}$ and the induction step is complete.

Let

$$D_k=2k\log_2 k.$$

Note that $D_k=m2^{m+1}$ if $k=2^m$. Now we show by induction on $k$ that the total perimeter of a rectangular partition of $B_k$ is at least $D_k$. The case $k=1$ is trivial (see $m=0$ from above). Let the assertion be true for all positive integers less than $k$. We investigate a fixed rectangular partition of $B_k$ that attains the minimal total perimeter. Let $R$ be the rectangle that covers the cell $C_{1k}$ in the lower right corner. Let $(i,j)$ be the upper left corner of $R$. First we show that $i=j$. Assume that $i<j$. Then the line from $(i,j)$ to $(i+1,j)$ or from $(i,j)$ to $(i,j-1)$ must belong to the boundary of some rectangle in the partition. Without loss of generality assume that this is the case for the line from $(i,j)$ to $(i+1,j)$.

*Case 1.* No line from $(i,l)$ to $(i+1,l)$ where $j<l<k$ belongs to the boundary of some rectangle of the partition.

Then there is some rectangle $R'$ of the partition that has with $R$ the common side from $(i,j)$ to $(i,k)$. If we join these two rectangles to one rectangle we get a partition with smaller total perimeter, a contradiction.

*Case 2.* There is some $l$ such that $j<l<k$ and the line from $(i,l)$ to $(i+1,l)$ belongs to the boundary of some rectangle of the partition.

Then we replace the upper side of $R$ by the line $(i+1,j)$ to $(i+1,k)$ and for the rectangles whose lower side belongs to the line from $(i,j)$ to $(i,k)$ we shift the lower side upwards so that the new lower side belongs to the line from $(i+1,j)$ to $(i+1,k)$. In such a way we obtain a rectangular partition of $B_k$ with smaller total perimeter, a contradiction.

Now the fact that the upper left corner of $R$ has the coordinates $(i,i)$ is established. Consequently, the partition consists of $R$, of rectangles of a partition of a board congruent to $B_i$ and of rectangles of a partition of a board congruent to $B_{k-i}$. By the induction hypothesis, its total perimeter is at least

$$2(k-i)+2i+D_i+D_{k-i}\geqslant 2k+2i\log_2 i+2(k-i)\log_2(k-i). \tag{1}$$

Since the function $f(x)=2x\log_2 x$ is convex for $x>0$, Jensen’s inequality immediately shows that the minimum of the right hand sight of $(1)$ is attained for $i=k/2$. Hence the total perimeter of the optimal partition of $B_k$ is at least $2k+2k/2\log_2 k/2+2(k/2)\log_2(k/2)=D_k$.


## Solution-2

We start as in Solution 1 and present another proof that $m2^{m+1}$ is a lower bound for the total perimeter of a partition of $B_{2^m}$ into $n$ rectangles. Let briefly $M=2^m$. For $1\leqslant i\leqslant M$, let $r_i$ denote the number of rectangles in the partition that cover some cell from row $i$ and let $c_j$ be the number of rectangles that cover some cell from column $j$. Note that the total perimeter $p$ of all rectangles in the partition is

$$p=2\left(\sum_{i=1}^{M}r_i+\sum_{i=1}^{M}c_i\right).$$

No rectangle can simultaneously cover cells from row $i$ and from column $i$ since otherwise it would also cover the cell $C_{ii}$. We classify subsets $S$ of rectangles of the partition as follows. We say that $S$ is of type $i$, $1\leqslant i\leqslant M$, if $S$ contains all $r_i$ rectangles that cover some cell from row $i$, but none of the $c_i$ rectangles that cover some cell from column $i$. Altogether there are $2^{n-r_i-c_i}$ subsets of type $i$. Now we show that no subset $S$ can be simultaneously of type $i$ and of type $j$ if $i\neq j$. Assume the contrary and let without loss of generality $i<j$. The cell $C_{ij}$ must be covered by some rectangle $R$. The subset $S$ is of type $i$, hence $R$ is contained in $S$. $S$ is of type $j$, thus $R$ does not belong to $S$, a contradiction. Since there are $2^n$ subsets of rectangles of the partition, we infer

$$2^n\geqslant\sum_{i=1}^{M}2^{n-r_i-c_i}=2^n\sum_{i=1}^{M}2^{-(r_i+c_i)}. \tag{2}$$

By applying Jensen’s inequality to the convex function $f(x)=2^{-x}$ we derive

$$\frac{1}{M}\sum_{i=1}^{M}2^{-(r_i+c_i)}\geqslant 2^{-\frac{1}{M}\sum_{i=1}^{M}(r_i+c_i)}=2^{-\frac{p}{2M}}. \tag{3}$$

From $(2)$ and $(3)$ we obtain

$$1\geqslant M2^{-\frac{p}{2M}}$$

and equivalently

$$p\geqslant m2^{m+1}.$$



# <lo-sample/> WW.IMOSHL.2009.C5

Five identical empty buckets of $2$-liter capacity stand at the vertices of a regular pentagon. Cinderella and her wicked Stepmother go through a sequence of rounds: At the beginning of every round, the Stepmother takes one liter of water from the nearby river and distributes it arbitrarily over the five buckets. Then Cinderella chooses a pair of neighboring buckets, empties them into the river, and puts them back. Then the next round begins. The Stepmother’s goal is to make one of these buckets overflow. Cinderella’s goal is to prevent this. Can the wicked Stepmother enforce a bucket overflow?

<small>

* domain:Comb
* source:Netherlands
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:No.

</small>

## Solution-1

No, the Stepmother cannot enforce a bucket overflow and Cinderella can keep playing forever. Throughout we denote the five buckets by $B_0, B_1, B_2, B_3,$ and $B_4$, where $B_k$ is adjacent to bucket $B_{k-1}$ and $B_{k+1}$ ($k=0,1,2,3,4$) and all indices are taken modulo $5$. Cinderella enforces that the following three conditions are satisfied at the beginning of every round:

(1) Two adjacent buckets (say $B_1$ and $B_2$) are empty.

(2) The two buckets standing next to these adjacent buckets (here $B_0$ and $B_3$) have total contents at most $1$.

(3) The remaining bucket (here $B_4$) has contents at most $1$.

These conditions clearly hold at the beginning of the first round, when all buckets are empty.

Assume that Cinderella manages to maintain them until the beginning of the $r$-th round ($r\geq 1$). Denote by $x_k$ ($k=0,1,2,3,4$) the contents of bucket $B_k$ at the beginning of this round and by $y_k$ the corresponding contents after the Stepmother has distributed her liter of water in this round.

By the conditions, we can assume $x_1=x_2=0$, $x_0+x_3\leq 1$ and $x_4\leq 1$. Then, since the Stepmother adds one liter, we conclude $y_0+y_1+y_2+y_3\leq 2$. This inequality implies $y_0+y_2\leq 1$ or $y_1+y_3\leq 1$. For reasons of symmetry, we only consider the second case.

Then Cinderella empties buckets $B_0$ and $B_4$.

At the beginning of the next round $B_0$ and $B_4$ are empty (condition (1) is fulfilled), due to $y_1+y_3\leq 1$ condition (2) is fulfilled and finally since $x_2=0$ we also must have $y_2\leq 1$ (condition (3) is fulfilled).

Therefore, Cinderella can indeed manage to maintain the three conditions (1)–(3) also at the beginning of the $(r+1)$-th round. By induction, she thus manages to maintain them at the beginning of every round. In particular she manages to keep the contents of every single bucket at most $1$ liter. Therefore, the buckets of $2$-liter capacity will never overflow.


## Solution-2

We prove that Cinderella can maintain the following two conditions and hence she can prevent the buckets from overflow:

($1'$) Every two non-adjacent buckets contain a total of at most $1$.

($2'$) The total contents of all five buckets is at most $\frac{3}{2}$.

We use the same notations as in the first solution. The two conditions again clearly hold at the beginning. Assume that Cinderella maintained these two conditions until the beginning of the $r$-th round. A pair of non-neighboring buckets $(B_i,B_{i+2})$, $i=0,1,2,3,4$ is called *critical* if $y_i+y_{i+2}>1$. By condition $(2')$, after the Stepmother has distributed her water we have $y_0+y_1+y_2+y_3+y_4\leqslant\frac52$. Therefore,

$$(y_0+y_2)+(y_1+y_3)+(y_2+y_4)+(y_3+y_0)+(y_4+y_1)=2(y_0+y_1+y_2+y_3+y_4)\leqslant 5,$$

and hence there is a pair of non-neighboring buckets which is not critical, say $(B_0,B_2)$. Now, if both of the pairs $(B_3,B_0)$ and $(B_2,B_4)$ are critical, we must have $y_1<\frac12$ and Cinderella can empty the buckets $B_3$ and $B_4$. This clearly leaves no critical pair of buckets and the total contents of all the buckets is then $y_1+(y_0+y_2)\leqslant\frac32$. Therefore, conditions $(1')$ and $(2')$ are fulfilled.

Now suppose that without loss of generality the pair $(B_3,B_0)$ is not critical. If in this case $y_0\leqslant\frac12$, then one of the inequalities $y_0+y_1+y_2\leqslant\frac32$ and $y_0+y_3+y_4\leqslant\frac32$ must hold. But then Cinderella can empty $B_3$ and $B_4$ or $B_1$ and $B_2$, respectively and clearly fulfill the conditions.

Finally consider the case $y_0>\frac12$. By $y_0+y_1+y_2+y_3+y_4\leqslant\frac52$, at least one of the pairs $(B_1,B_3)$ and $(B_2,B_4)$ is not critical. Without loss of generality let this be the pair $(B_1,B_3)$. Since the pair $(B_3,B_0)$ is not critical and $y_0>\frac12$, we must have $y_3\leqslant\frac12$. But then, as before, Cinderella can maintain the two conditions at the beginning of the next round by either emptying $B_1$ and $B_2$ or $B_4$ and $B_0$.

### Comments on GREEDY approaches

A natural approach for Cinderella would be a GREEDY strategy as for example: *Always remove as much water as possible from the system.* It is straightforward to prove that GREEDY can avoid buckets of capacity $\frac52$ from overflowing: If before the Stepmothers move one has $x_0+x_1+x_2+x_3+x_4\leqslant\frac32$ then after her move the inequality $Y=y_0+y_1+y_2+y_3+y_4\leqslant\frac52$ holds. If now Cinderella removes the two adjacent buckets with maximum total contents she removes at least $\frac{2Y}{5}$ and thus the remaining buckets contain at most $\frac35\cdot Y\leqslant\frac32$.

But GREEDY is in general not strong enough to settle this problem as can be seen in the following example:

* In an initial phase, the Stepmother brings all the buckets (after her move) to contents of at least $\frac12-2\epsilon$, where $\epsilon$ is an arbitrary small positive number. This can be done by always splitting the $1$ liter she has to distribute so that all buckets have the same contents. After her $r$-th move the total contents of each of the buckets is then $c_r$ with $c_1=1$ and $c_{r+1}=1+\frac35\cdot c_r$ and hence $c_r=\frac52-\frac32\cdot\left(\frac35\right)^{r-1}$. So the contents of each single bucket indeed approaches $\frac12$ (from below). In particular, any two adjacent buckets have total contents strictly less than $1$ which enables the Stepmother to always refill the buckets that Cinderella just emptied and then distribute the remaining water evenly over all buckets.
* After that phase GREEDY faces a situation like this $(\frac12-2\epsilon,\frac12-2\epsilon,\frac12-2\epsilon,\frac12-2\epsilon,\frac12-2\epsilon)$ and leaves a situation of the form $(x_0,x_1,x_2,x_3,x_4)=(\frac12-2\epsilon,\frac12-2\epsilon,\frac12-2\epsilon,0,0)$.
* Then the Stepmother can add the amounts $(0,\frac14+\epsilon,\epsilon,\frac34-2\epsilon,0)$ to achieve a situation like this: $(y_0,y_1,y_2,y_3,y_4)=(\frac12-2\epsilon,\frac34-\epsilon,\frac12-\epsilon,\frac34-2\epsilon,0)$.
* Now $B_1$ and $B_2$ are the adjacent buckets with the maximum total contents and thus GREEDY empties them to yield $(x_0,x_1,x_2,x_3,x_4)=(\frac12-2\epsilon,0,0,\frac34-2\epsilon,0)$.
* Then the Stepmother adds $(\frac58,0,0,\frac38,0)$, which yields $(\frac98-2\epsilon,0,0,\frac98-2\epsilon,0)$.
* Now GREEDY can only empty one of the two nonempty buckets and in the next step the Stepmother adds her liter to the other bucket and brings it to $\frac{17}{8}-2\epsilon$, i.e. an overflow.

**A harder variant.** Five identical empty buckets of capacity $b$ stand at the vertices of a regular pentagon. Cinderella and her wicked Stepmother go through a sequence of rounds: At the beginning of every round, the Stepmother takes one liter of water from the nearby river and distributes it arbitrarily over the five buckets. Then Cinderella chooses a pair of neighboring buckets, empties them into the river, and puts them back. Then the next round begins. The Stepmother’s goal is to make one of these buckets overflow. Cinderella’s goal is to prevent this. Determine all bucket capacities $b$ for which the Stepmother can enforce a bucket to overflow.


## Solution-3

*Solution to the harder variant.*

The answer is $b < 2$.

The previous proof shows that for all $b \geqslant 2$ the Stepmother cannot enforce overflowing. Now if $b < 2$, let $R$ be a positive integer such that $b < 2 - 2^{1-R}$. In the first $R$ rounds the Stepmother now ensures that at least one of the (nonadjacent) buckets $B_1$ and $B_3$ have contents of at least $1 - 2^{1-r}$ at the beginning of round $r$ ($r = 1, 2, \ldots, R$). This is trivial for $r = 1$ and if it holds at the beginning of round $r$, she can fill the bucket which contains at least $1 - 2^{1-r}$ liters with another $2^{-r}$ liters and put the rest of her water – $1 - 2^{-r}$ liters – in the other bucket. As Cinderella now can remove the water of at most one of the two buckets, the other bucket carries its contents into the next round.

At the beginning of the $R$-th round there are $1 - 2^{1-R}$ liters in $B_1$ or $B_3$. The Stepmother puts the entire liter into that bucket and produces an overflow since $b < 2 - 2^{1-R}$.



# <lo-sample/> WW.IMOSHL.2009.C6

On a $999 \times 999$ board a *limp rook* can move in the following way: From any square it can move to any of its adjacent squares, i.e. a square having a common side with it, and every move must be a turn, i.e. the directions of any two consecutive moves must be perpendicular. A *non-intersecting route* of the limp rook consists of a sequence of pairwise different squares that the limp rook can visit in that order by an admissible sequence of moves. Such a non-intersecting route is called *cyclic*, if the limp rook can, after reaching the last square of the route, move directly to the first square of the route and start over.

How many squares does the longest possible cyclic, non-intersecting route of a limp rook visit?

<small>

* domain:Comb
* source:Bulgaria
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$998^2-4=4\cdot(499^2-1)=996000$

</small>

## Solution-1

The answer is $998^2-4=4\cdot(499^2-1)$ squares.

First we show that this number is an upper bound for the number of cells a limp rook can visit. To do this we color the cells with four colors $A$, $B$, $C$ and $D$ in the following way: for $(i,j)\equiv(0,0)\pmod 2$ use $A$, for $(i,j)\equiv(0,1)\pmod 2$ use $B$, for $(i,j)\equiv(1,0)\pmod 2$ use $C$ and for $(i,j)\equiv(1,1)\pmod 2$ use $D$. From an $A$-cell the rook has to move to a $B$-cell or a $C$-cell. In the first case, the order of the colors of the cells visited is given by $A,B,D,C,A,B,D,C,A,\ldots$, in the second case it is $A,C,D,B,A,C,D,B,A,\ldots$. Since the route is closed it must contain the same number of cells of each color. There are only $499^2$ $A$-cells. In the following we will show that the rook cannot visit all the $A$-cells on its route and hence the maximum possible number of cells in a route is $4\cdot(499^2-1)$.

Assume that the route passes through every single $A$-cell. Color the $A$-cells in black and white in a chessboard manner, i.e. color any two $A$-cells at distance $2$ in different color. Since the number of $A$-cells is odd the rook cannot always alternate between visiting black and white $A$-cells along its route. Hence there are two $A$-cells of the same color which are four rook-steps apart that are visited directly one after the other. Let these two $A$-cells have row and column numbers $(a,b)$ and $(a+2,b+2)$ respectively.

![](WW.IMOSHL.2009.C6A.png)

There is up to reflection only one way the rook can take from $(a,b)$ to $(a+2,b+2)$. Let this way be $(a,b)\to(a,b+1)\to(a+1,b+1)\to(a+1,b+2)\to(a+2,b+2)$. Also let without loss of generality the color of the cell $(a,b+1)$ be $B$ (otherwise change the roles of columns and rows).

Now consider the $A$-cell $(a,b+2)$. The only way the rook can pass through it is via $(a-1,b+2)\to(a,b+2)\to(a,b+3)$ in this order, since according to our assumption after every $A$-cell the rook passes through a $B$-cell. Hence, to connect these two parts of the path, there must be a path connecting the cell $(a,b+3)$ and $(a,b)$ and also a path connecting $(a+2,b+2)$ and $(a-1,b+2)$.

But these four cells are opposite vertices of a convex quadrilateral and the paths are outside of that quadrilateral and hence they must intersect. This is due to the following fact:

The path from $(a,b)$ to $(a,b+3)$ together with the line segment joining these two cells form a closed loop that has one of the cells $(a-1,b+2)$ and $(a+2,b+2)$ in its inside and the other one on the outside. Thus the path between these two points must cross the previous path.

But an intersection is only possible if a cell is visited twice. This is a contradiction.

Hence the number of cells visited is at most $4\cdot(499^2-1)$.

The following picture indicates a recursive construction for all $n\times n$-chessboards with $n\equiv 3\pmod 4$ which clearly yields a path that misses exactly one $A$-cell (marked with a dot, the center cell of the $15\times 15$-chessboard) and hence, in the case of $n=999$ crosses exactly $4\cdot(499^2-1)$ cells.

![](WW.IMOSHL.2009.C6B.png)



# <lo-sample/> WW.IMOSHL.2009.C7

**Variant 1.** A grasshopper jumps along the real axis. He starts at point $0$ and makes $2009$ jumps to the right with lengths $1,2,\ldots,2009$ in an arbitrary order. Let $M$ be a set of $2008$ positive integers less than $1005\cdot 2009$. Prove that the grasshopper can arrange his jumps in such a way that he never lands on a point from $M$.

**Variant 2.** Let $n$ be a nonnegative integer. A grasshopper jumps along the real axis. He starts at point $0$ and makes $n+1$ jumps to the right with pairwise different positive integral lengths $a_1,a_2,\ldots,a_{n+1}$ in an arbitrary order. Let $M$ be a set of $n$ positive integers in the interval $(0,s)$, where $s=a_1+a_2+\cdots+a_{n+1}$. Prove that the grasshopper can arrange his jumps in such a way that he never lands on a point from $M$.

<small>

* domain:Comb
* source:Russian Federation
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Solution of Variant 1.*

We construct the set of landing points of the grasshopper.

*Case 1.* $M$ does not contain numbers divisible by $2009$.

We fix the numbers $2009k$ as landing points, $k=1,2,\ldots,1005$. Consider the open intervals $I_k=(2009(k-1),2009k)$, $k=1,2,\ldots,1005$. We show that we can choose exactly one point outside of $M$ as a landing point in $1004$ of these intervals such that all lengths from $1$ to $2009$ are realized. Since there remains one interval without a chosen point, the length $2009$ indeed will appear. Each interval has length $2009$, hence a new landing point in an interval yields with a length $d$ also the length $2009-d$. Thus it is enough to implement only the lengths from $D=\{1,2,\ldots,1004\}$. We will do this in a greedy way. Let $n_k$, $k=1,2,\ldots,1005$, be the number of elements of $M$ that belong to the interval $I_k$. We order these numbers in a decreasing way, so let $p_1,p_2,\ldots,p_{1005}$ be a permutation of $\{1,2,\ldots,1005\}$ such that $n_{p_1}\geq n_{p_2}\geq\cdots\geq n_{p_{1005}}$. In $I_{p_1}$ we do not choose a landing point. Assume that landing points have already been chosen in the intervals $I_{p_2},\ldots,I_{p_m}$ and the lengths $d_2,\ldots,d_m$ from $D$ are realized, $m=1,\ldots,1004$. We show that there is some $d\in D\setminus\{d_2,\ldots,d_m\}$ that can be implemented with a new landing point in $I_{p_{m+1}}$. Assume the contrary. Then the $1004-(m-1)$ other lengths are obstructed by the $n_{p_{m+1}}$ points of $M$ in $I_{p_{m+1}}$. Each length $d$ can be realized by two landing points, namely $2009(p_{m+1}-1)+d$ and $2009p_{m+1}-d$, hence

$$n_{p_{m+1}}\geq 2(1005-m). \tag{1}$$

Moreover, since $|M|=2008=n_1+\cdots+n_{1005}$,

$$2008\geq n_{p_1}+n_{p_2}+\cdots+n_{p_{m+1}}\geq (m+1)n_{p_{m+1}}. \tag{2}$$

Consequently, by $(1)$ and $(2)$,

$$2008\geq 2(m+1)(1005-m).$$

The right hand side of the last inequality obviously attains its minimum for $m=1004$ and this minimum value is greater than $2008$, a contradiction.

*Case 2.* $M$ does contain a number $\mu$ divisible by $2009$.

By the pigeonhole principle there exists some $r\in\{1,\ldots,2008\}$ such that $M$ does not contain numbers with remainder $r$ modulo $2009$. We fix the numbers $2009(k-1)+r$ as landing points, $k=1,2,\ldots,1005$. Moreover, $1005\cdot 2009$ is a landing point. Consider the open intervals $I_k=(2009(k-1)+r,2009k+r)$, $k=1,2,\ldots,1004$. Analogously to Case $1$, it is enough to show that we can choose in $1003$ of these intervals exactly one landing point outside of $M\setminus\{\mu\}$ such that each of the lengths of $D=\{1,2,\ldots,1004\}\setminus\{r\}$ are implemented. Note that $r$ and $2009-r$ are realized by the first and last jump and that choosing $\mu$ would realize these two differences again. Let $n_k$, $k=1,2,\ldots,1004$, be the number of elements of $M\setminus\{\mu\}$ that belong to the interval $I_k$ and $p_1,p_2,\ldots,p_{1004}$ be a permutation of $\{1,2,\ldots,1004\}$ such that $n_{p_1}\geqslant n_{p_2}\geqslant\cdots\geqslant n_{p_{1004}}$. With the same reasoning as in Case $1$ we can verify that a greedy choice of the landing points in $I_{p_2},I_{p_3},\ldots,I_{p_{1004}}$ is possible. We only have to replace $(1)$ by

$$n_{p_{m+1}}\geqslant 2(1004-m)$$

($D$ has one element less) and $(2)$ by

$$2007\geqslant n_{p_1}+n_{p_2}+\cdots+n_{p_{m+1}}\geqslant(m+1)n_{p_{m+1}}.$$

### Comment

The cardinality $2008$ of $M$ in the problem is the maximum possible value. For $M=\{1,2,\ldots,2009\}$, the grasshopper necessarily lands on a point from $M$.


## Solution-2

*Solution of Variant 2.*

First of all we remark that the statement in the problem implies a strengthening of itself: Instead of $|M|=n$ it is sufficient to suppose that $|M\cap(0,s-\overline a]|\leqslant n$, where $\overline a=\min\{a_1,a_2,\ldots,a_{n+1}\}$. This fact will be used in the proof.

We prove the statement by induction on $n$. The case $n=0$ is obvious. Let $n>0$ and let the assertion be true for all nonnegative integers less than $n$. Moreover let $a_1,a_2,\ldots,a_{n+1},s$ and $M$ be given as in the problem. Without loss of generality we may assume that $a_{n+1}<a_n<\cdots<a_2<a_1$. Set

$$T_k=\sum_{i=1}^{k}a_i\quad\text{for }k=0,1,\ldots,n+1.$$

Note that $0=T_0<T_1<\cdots<T_{n+1}=s$. We will make use of the induction hypothesis as follows:

*Claim 1.* It suffices to show that for some $m\in\{1,2,\ldots,n+1\}$ the grasshopper is able to do at least $m$ jumps without landing on a point of $M$ and, in addition, after these $m$ jumps he has jumped over at least $m$ points of $M$.

*Proof.* Note that $m=n+1$ is impossible by $|M|=n$. Now set $n'=n-m$. Then $0\leqslant n'<n$. The remaining $n'+1$ jumps can be carried out without landing on one of the remaining at most $n'$ forbidden points by the induction hypothesis together with a shift of the origin. This proves the claim.

An integer $k\in\{1,2,\ldots,n+1\}$ is called *smooth*, if the grasshopper is able to do $k$ jumps with the lengths $a_1,a_2,\ldots,a_k$ in such a way that he never lands on a point of $M$ except for the very last jump, when he may land on a point of $M$.

Obviously, $1$ is smooth. Thus there is a largest number $k^*$, such that all the numbers $1,2,\ldots,k^*$ are smooth. If $k^*=n+1$, the proof is complete. In the following let $k^*\leqslant n$.

*Claim 2.* We have

$$T_{k^*}\in M\quad\text{and}\quad |M\cap(0,T_{k^*})|\geqslant k^*. \tag{3}$$

*Proof.* In the case $T_{k^*}\notin M$ any sequence of jumps that verifies the smoothness of $k^*$ can be extended by appending $a_{k^*+1}$, which is a contradiction to the maximality of $k^*$. Therefore we have $T_{k^*}\in M$. If $|M\cap(0,T_{k^*})|<k^*$, there exists an $l\in\{1,2,\ldots,k^*\}$ with $T_{k^*+1}-a_l\notin M$. By the induction hypothesis with $k^*-1$ instead of $n$, the grasshopper is able to reach $T_{k^*+1}-a_l$ with $k^*$ jumps of lengths from $\{a_1,a_2,\ldots,a_{k^*+1}\}\setminus\{a_l\}$ without landing on any point of $M$. Therefore $k^*+1$ is also smooth, which is a contradiction to the maximality of $k^*$. Thus Claim 2 is proved.

Now, by Claim 2, there exists a smallest integer $\overline{k}\in\{1,2,\ldots,k^*\}$ with

$$T_{\overline{k}}\in M\quad\text{and}\quad |M\cap(0,T_{\overline{k}})|\geqslant\overline{k}.$$

*Claim 3.* It is sufficient to consider the case

$$|M\cap(0,T_{\overline{k}-1})|\leqslant\overline{k}-1. \tag{4}$$

*Proof.* If $\overline{k}=1$, then $(4)$ is clearly satisfied. In the following let $\overline{k}>1$. If $T_{\overline{k}-1}\in M$, then $(4)$ follows immediately by the minimality of $\overline{k}$. If $T_{\overline{k}-1}\notin M$, by the smoothness of $\overline{k}-1$, we obtain a situation as in Claim 1 with $m=\overline{k}-1$ provided that $|M\cap(0,T_{\overline{k}-1})|\geqslant\overline{k}-1$. Hence, we may even restrict ourselves to $|M\cap(0,T_{\overline{k}-1})|\leqslant\overline{k}-2$ in this case and Claim 3 is proved.

Choose an integer $v\geqslant 0$ with $|M\cap(0,T_{\overline{k}})|=\overline{k}+v$. Let $r_1>r_2>\cdots>r_l$ be exactly those indices $r$ from $\{\overline{k}+1,\overline{k}+2,\ldots,n+1\}$ for which $T_{\overline{k}}+a_r\notin M$. Then

$$n=|M|=|M\cap(0,T_{\overline{k}})|+1+|M\cap(T_{\overline{k}},s)|\geqslant\overline{k}+v+1+(n+1-\overline{k}-l)$$

and consequently $l\geqslant v+2$. Note that

$$T_{\overline{k}}+a_{r_1}-a_1<T_{\overline{k}}+a_{r_1}-a_2<\cdots<T_{\overline{k}}+a_{r_1}-a_{\overline{k}}<T_{\overline{k}}+a_{r_2}-a_{\overline{k}}<\cdots<T_{\overline{k}}+a_{r_{v+2}}-a_{\overline{k}}<T_{\overline{k}}$$

and that this are $\overline{k}+v+1$ numbers from $(0,T_{\overline{k}})$. Therefore we find some $r\in\{\overline{k}+1,\overline{k}+2,\ldots,n+1\}$ and some $s\in\{1,2,\ldots,\overline{k}\}$ with $T_{\overline{k}}+a_r\notin M$ and $T_{\overline{k}}+a_r-a_s\notin M$. Consider the set of jump lengths $B=\{a_1,a_2,\ldots,a_{\overline{k}},a_r\}\setminus\{a_s\}$. We have

$$\sum_{x\in B}x=T_{\overline{k}}+a_r-a_s$$

and

$$T_{\overline{k}}+a_r-a_s-\min(B)=T_{\overline{k}}-a_s\leqslant T_{\overline{k}-1}.$$

By $(4)$ and the strengthening, mentioned at the very beginning with $\overline{k}-1$ instead of $n$, the grasshopper is able to reach $T_{\overline{k}}+a_r-a_s$ by $\overline{k}$ jumps with lengths from $B$ without landing on any point of $M$. From there he is able to jump to $T_{\overline{k}}+a_r$ and therefore we reach a situation as in Claim 1 with $m=\overline{k}+1$, which completes the proof.



# <lo-sample/> WW.IMOSHL.2009.C8

For any integer $n \geq 2$, we compute the integer $h(n)$ by applying the following procedure to its decimal representation. Let $r$ be the rightmost digit of $n$.

(1) If $r = 0$, then the decimal representation of $h(n)$ results from the decimal representation of $n$ by removing this rightmost digit $0$.

(2) If $1 \leq r \leq 9$ we split the decimal representation of $n$ into a maximal right part $R$ that solely consists of digits not less than $r$ and into a left part $L$ that either is empty or ends with a digit strictly smaller than $r$. Then the decimal representation of $h(n)$ consists of the decimal representation of $L$, followed by two copies of the decimal representation of $R-1$. For instance, for the number $n = 17{,}151{,}345{,}543$, we will have $L = 17{,}151$, $R = 345{,}543$ and $h(n) = 17{,}151{,}345{,}542{,}345{,}542$.

Prove that, starting with an arbitrary integer $n \geq 2$, iterated application of $h$ produces the integer $1$ after finitely many steps.

<small>

* domain:Comb
* source:Austria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We identify integers $n \geq 2$ with the digit-strings, briefly strings, of their decimal representation and extend the definition of $h$ to all non-empty strings with digits from $0$ to $9$. We recursively define ten functions $f_0,\ldots,f_9$ that map some strings into integers for $k = 9,8,\ldots,1,0$. The function $f_9$ is only defined on strings $x$ (including the empty string $\varepsilon$) that entirely consist of nines. If $x$ consists of $m$ nines, then $f_9(x) = m+1$, $m = 0,1,\ldots$. For $k \leq 8$, the domain of $f_k(x)$ is the set of all strings consisting only of digits that are $\geq k$. We write $x$ in the form $x_0kx_1kx_2k\ldots x_{m-1}kx_m$ where the strings $x_s$ only consist of digits $\geq k+1$. Note that some of these strings might equal the empty string $\varepsilon$ and that $m = 0$ is possible, i.e. the digit $k$ does not appear in $x$. Then we define

$$f_k(x) = \sum_{s=0}^{m} 4^{f_{k+1}(x_s)}.$$

We will use the following obvious fact:

*Fact 1.* If $x$ does not contain digits smaller than $k$, then $f_i(x) = 4^{f_{i+1}(x)}$ for all $i = 0,\ldots,k-1$. In particular, $f_i(\varepsilon) = 4^{9-i}$ for all $i = 0,1,\ldots,9$.

Moreover, by induction on $k = 9,8,\ldots,0$ it follows easily:

*Fact 2.* If the nonempty string $x$ does not contain digits smaller than $k$, then $f_i(x) > f_i(\varepsilon)$ for all $i = 0,\ldots,k$.

We will show the essential fact:

*Fact 3.* $f_0(n) > f_0(h(n))$.

Then the empty string will necessarily be reached after a finite number of applications of $h$. But starting from a string without leading zeros, $\varepsilon$ can only be reached via the strings $1 \to 00 \to 0 \to \varepsilon$. Hence also the number $1$ will appear after a finite number of applications of $h$.

*Proof of Fact 3.* If the last digit $r$ of $n$ is $0$, then we write $n = x_0 0\ldots 0x_{m-1}0\varepsilon$ where the $x_i$ do not contain the digit $0$. Then $h(n) = x_0 0\ldots 0x_{m-1}$ and $f_0(n)-f_0(h(n)) = f_0(\varepsilon) > 0$.

So let the last digit $r$ of $n$ be at least $1$. Let $L = yk$ and $R = zr$ be the corresponding left and right parts where $y$ is some string, $k \leq r-1$ and the string $z$ consists only of digits not less than $r$. Then $n=ykzr$ and $h(n)=ykz(r-1)z(r-1)$. Let $d(y)$ be the smallest digit of $y$. We consider two cases which do not exclude each other.

*Case 1.* $d(y)\geqslant k$.

Then

$$f_k(n)-f_k(h(n))=f_k(zr)-f_k(z(r-1)z(r-1)).$$

In view of Fact 1 this difference is positive if and only if

$$f_{r-1}(zr)-f_{r-1}(z(r-1)z(r-1))>0.$$

We have, using Fact 2,

$$f_{r-1}(zr)=4^{f_r(zr)}=4^{f_r(z)+4^{f_{r+1}(\varepsilon)}}\geqslant 4\cdot 4^{f_r(z)}>4^{f_r(z)}+4^{f_r(z)}+4^{f_r(\varepsilon)}=f_{r-1}(z(r-1)z(r-1)).$$

Here we use the additional definition $f_{10}(\varepsilon)=0$ if $r=9$. Consequently, $f_k(n)-f_k(h(n))>0$ and according to Fact 1, $f_0(n)-f_0(h(n))>0$.

*Case 2.* $d(y)\leqslant k$.

We prove by induction on $d(y)=k,k-1,\ldots,0$ that $f_i(n)-f_i(h(n))>0$ for all $i=0,\ldots,d(y)$. By Fact 1, it suffices to do so for $i=d(y)$. The initialization $d(y)=k$ was already treated in Case 1. Let $t=d(y)<k$. Write $y$ in the form $utv$ where $v$ does not contain digits $\leqslant t$. Then, in view of the induction hypothesis,

$$f_t(n)-f_t(h(n))=f_t(vkzr)-f_t(vkz(r-1)z(r-1))=4^{f_{t+1}(vkzr)}-4^{f_{t+1}(vkz(r-1)z(r-1))}>0.$$

Thus the inequality $f_{d(y)}(n)-f_{d(y)}(h(n))>0$ is established and from Fact 1 it follows that $f_0(n)-f_0(h(n))>0$.


## Solution-2

We identify integers $n\geqslant 2$ with the digit-strings, briefly strings, of their decimal representation and extend the definition of $h$ to all non-empty strings with digits from $0$ to $9$. Moreover, let us define that the empty string, $\varepsilon$, is being mapped to the empty string. In the following all functions map the set of strings into the set of strings. For two functions $f$ and $g$ let $g\circ f$ be defined by $(g\circ f)(x)=g(f(x))$ for all strings $x$ and let, for non-negative integers $n$, $f^n$ denote the $n$-fold application of $f$. For any string $x$ let $s(x)$ be the smallest digit of $x$, and for the empty string let $s(\varepsilon)=\infty$. We define nine functions $g_1,\ldots,g_9$ as follows: Let $k\in\{1,\ldots,9\}$ and let $x$ be a string. If $x=\varepsilon$ then $g_k(x)=\varepsilon$. Otherwise, write $x$ in the form $x=yzr$ where $y$ is either the empty string or ends with a digit smaller than $k$, $s(z)\geqslant k$ and $r$ is the rightmost digit of $x$. Then $g_k(x)=zr$.

*Lemma 1.* We have $g_k\circ h=g_k\circ h\circ g_k$ for all $k=1,\ldots,9$.

*Proof of Lemma 1.* Let $x=yzr$ be as in the definition of $g_k$. If $y=\varepsilon$, then $g_k(x)=x$, whence

$$g_k(h(x))=g_k(h(g_k(x))). \tag{1}$$

So let $y\ne\varepsilon$.

*Case 1.* $z$ contains a digit smaller than $r$.

Let $z=uav$ where $a<r$ and $s(v)\geqslant r$. Then

$$h(x)=\begin{cases}
yuav & \text{if } r=0,\\
yuav(r-1)v(r-1) & \text{if } r>0
\end{cases}$$

and

$$h(g_k(x))=h(zr)=h(uavr)=\begin{cases}uav & \text{if } r=0,\\ uav(r-1)v(r-1) & \text{if } r>0.\end{cases}$$

Since $y$ ends with a digit smaller than $k$, $(1)$ is obviously true.

*Case 2.* $z$ does not contain a digit smaller than $r$.  
Let $y=uv$ where $u$ is either the empty string or ends with a digit smaller than $r$ and $s(v)\geqslant r$. We have

$$h(x)=\begin{cases}uvz & \text{if } r=0,\\ uvz(r-1)vz(r-1) & \text{if } r>0\end{cases}$$

and

$$h(g_k(x))=h(zr)=\begin{cases}z & \text{if } r=0,\\ z(r-1)z(r-1) & \text{if } r>0.\end{cases}$$

Recall that $y$ and hence $v$ ends with a digit smaller than $k$, but all digits of $v$ are at least $r$. Now if $r>k$, then $v=\varepsilon$, whence the terminal digit of $u$ is smaller than $k$, which entails

$$g_k(h(x))=z(r-1)z(r-1)=g_k(h(g_k(x))).$$

If $r\leqslant k$, then

$$g_k(h(x))=z(r-1)=g_k(h(g_k(x)))\, ,$$

so that in both cases $(1)$ is true. Thus Lemma $1$ is proved.

*Lemma 2.* Let $k\in\{1,\ldots,9\}$, let $x$ be a non-empty string and let $n$ be a positive integer. If $h^n(x)=\varepsilon$ then $(g_k\circ h)^n(x)=\varepsilon$.

*Proof of Lemma 2.* We proceed by induction on $n$. If $n=1$ we have

$$\varepsilon=h(x)=g_k(h(x))=(g_k\circ h)(x).$$

Now consider the step from $n-1$ to $n$ where $n\geqslant 2$. Let $h^n(x)=\varepsilon$ and let $y=h(x)$. Then $h^{n-1}(y)=\varepsilon$ and by the induction hypothesis $(g_k\circ h)^{n-1}(y)=\varepsilon$. In view of Lemma $1$,

$$\begin{aligned}
\varepsilon&=(g_k\circ h)^{n-2}((g_k\circ h)(y))=(g_k\circ h)^{n-2}(g_k(h(y)))\\
&=(g_k\circ h)^{n-2}(g_k(h(g_k(y))))=(g_k\circ h)^{n-2}(g_k(h(g_k(h(x)))))=(g_k\circ h)^n(x).
\end{aligned}$$

Thus the induction step is complete and Lemma $2$ is proved.

We say that the non-empty string $x$ *terminates* if $h^n(x)=\varepsilon$ for some non-negative integer $n$.

*Lemma 3.* Let $x=yzr$ where $s(y)\geqslant k$, $s(z)\geqslant k$, $y$ ends with the digit $k$ and $z$ is possibly empty. If $y$ and $zr$ terminate then also $x$ terminates.

*Proof of Lemma 3.* Suppose that $y$ and $zr$ terminate. We proceed by induction on $k$. Let $k=0$. Obviously, $h(yw)=yh(w)$ for any non-empty string $w$. Let $h^n(zr)=\varepsilon$. It follows easily by induction on $m$ that $h^m(yzr)=yh^m(zr)$ for $m=1,\ldots,n$. Consequently, $h^n(yzr)=y$. Since $y$ terminates, also $x=yzr$ terminates.

Now let the assertion be true for all nonnegative integers less than $k$ and let us prove it for $k$ where $k\geqslant 1$. It turns out that it is sufficient to prove that $yg_k(h(zr))$ terminates. Indeed:

*Case 1.* $r=0$.  
Then $h(yzr)=yz=yg_k(h(zr))$.

*Case 2.* $0<r\leqslant k$.  
We have $h(zr)=z(r-1)z(r-1)$ and $g_k(h(zr))=z(r-1)$. Then $h(yzr)=yz(r-1)yz(r-$ $1)=yg_k(h(zr))yg_k(h(zr))$ and we may apply the induction hypothesis to see that if $yg_kh(zr))$ terminates, then $h(yzr)$ terminates.

*Case 3.* $r>k$.

Then $h(yzr)=yh(zr)=yg_k(h(zr))$.

Note that $yg_k(h(zr))$ has the form $yz'r'$ where $s(z')\geq k$. By the same arguments it is sufficient to prove that $yg_k(h(z'r'))=y(g_k\circ h)^2(zr)$ terminates and, by induction, that $y(g_k\circ h)^m(zr)$ terminates for some positive integer $m$. In view of Lemma $2$ there is some $m$ such that $(g_k\circ h)^m(zr)=\epsilon$, so $x=yzr$ terminates if $y$ terminates. Thus Lemma $3$ is proved.

Now assume that there is some string $x$ that does not terminate. We choose $x$ minimal. If $x\geq 10$, we can write $x$ in the form $x=yzr$ of Lemma $3$ and by this lemma $x$ terminates since $y$ and $zr$ are smaller than $x$. If $x\leq 9$, then $h(x)=(x-1)(x-1)$ and $h(x)$ terminates again by Lemma $3$ and the minimal choice of $x$.


## Solution-3

We commence by introducing some terminology. Instead of integers, we will consider the set $S$ of all strings consisting of the digits $0,1,\ldots,9$, including the empty string $\epsilon$. If $(a_1,a_2,\ldots,a_n)$ is a nonempty string, we let $\rho(a)=a_n$ denote the *terminal digit* of $a$ and $\lambda(a)$ be the string with the last digit removed. We also define $\lambda(\epsilon)=\epsilon$ and denote the set of non-negative integers by $\mathbb{N}_0$.

Now let $k\in\{0,1,2,\ldots,9\}$ denote any digit. We define a function $f_k:S\longrightarrow S$ on the set of strings: First, if the terminal digit of $n$ belongs to $\{0,1,\ldots,k\}$, then $f_k(n)$ is obtained from $n$ by deleting this terminal digit, i.e $f_k(n)=\lambda(n)$. Secondly, if the terminal digit of $n$ belongs to $\{k+1,\ldots,9\}$, then $f_k(n)$ is obtained from $n$ by the process described in the problem. We also define $f_k(\epsilon)=\epsilon$. Note that up to the definition for integers $n\leq 1$, the function $f_0$ coincides with the function $h$ in the problem, through interpreting integers as digit strings. The argument will be roughly as follows. We begin by introducing a straightforward generalization of our claim about $f_0$. Then it will be easy to see that $f_9$ has all these stronger properties, which means that is suffices to show for $k\in\{0,1,\ldots,8\}$ that $f_k$ possesses these properties provided that $f_{k+1}$ does.

We continue to use $k$ to denote any digit. The operation $f_k$ is said to be *separating*, if the followings holds: Whenever $a$ is an initial segment of $b$, there is some $N\in\mathbb{N}_0$ such that $f_k^N(b)=a$. The following two notions only apply to the case where $f_k$ is indeed separating, otherwise they remain undefined. For every $a\in S$ we denote the least $N\in\mathbb{N}_0$ for which $f_k^N(a)=\epsilon$ occurs by $g_k(a)$ (because $\epsilon$ is an initial segment of $a$, such an $N$ exists if $f_k$ is separating). If for every two strings $a$ and $b$ such that $a$ is a terminal segment of $b$ one has $g_k(a)\leq g_k(b)$, we say that $f_k$ is *coherent*. In case that $f_k$ is separating and coherent we call the digit $k$ *seductive*.

As $f_9(a)=\lambda(a)$ for all $a$, it is obvious that $9$ is seductive. Hence in order to show that $0$ is seductive, which clearly implies the statement of the problem, it suffices to take any $k\in\{0,1,\ldots,8\}$ such that $k+1$ is seductive and to prove that $k$ has to be seductive as well. Note that in doing so, we have the function $g_{k+1}$ at our disposal. We have to establish two things and we begin with

*Step 1.* $f_k$ is separating.

Before embarking on the proof of this, we record a useful observation which is easily proved by induction on $M$.

**Claim 1.** For any strings $A$, $B$ and any positive integer $M$ such that $f_k^{M-1}(B)\neq\epsilon$, we have

$$f_k^M(AkB)=Akf_k^M(B).$$

Now we call a pair $(a,b)$ of strings *wicked* provided that $a$ is an initial segment of $b$, but there is no $N\in\mathbb{N}_0$ such that $f_k^N(b)=a$. We need to show that there are none, so assume that there were such pairs. Choose a wicked pair $(a,b)$ for which $g_{k+1}(b)$ attains its minimal possible value. Obviously $b\neq\epsilon$ for any wicked pair $(a,b)$. Let $z$ denote the terminal digit of $b$. Observe that $a\neq b$, which means that $a$ is also an initial segment of $\lambda(b)$. To facilitate the construction of the eventual contradiction, we prove

**Claim 2.** There cannot be an $N\in\mathbb{N}_0$ such that

$$f_k^N(b)=\lambda(b).$$

*Proof of Claim 2.* For suppose that such an $N$ existed. Because $g_{k+1}(\lambda(b))<g_{k+1}(b)$ in view of the coherency of $f_{k+1}$, the pair $(a,\lambda(b))$ is not wicked. But then there is some $N'$ for which $f_k^{N'}(\lambda(b))=a$ which entails $f_k^{N+N'}(b)=a$, contradiction. Hence Claim $2$ is proved.

It follows that $z\leq k$ is impossible, for otherwise $N=1$ violated Claim $2$.

Also $z>k+1$ is impossible: Set $B=f_k(b)$. Then also $f_{k+1}(b)=B$, but $g_{k+1}(B)<g_{k+1}(b)$ and $a$ is an initial segment of $B$. Thus the pair $(a,B)$ is not wicked. Hence there is some $N\in\mathbb{N}_0$ with $a=f_k^N(B)$, which, however, entails $a=f_k^{N+1}(b)$.

We are left with the case $z=k+1$. Let $L$ denote the left part and $R=R^*(k+1)$ the right part of $b$. Then we have symbolically

$$f_k(b)=LR^*kR^*k,\quad f_k^2(b)=LR^*kR^*\quad\text{and}\quad f_{k+1}(b)=LR^*.$$

Using that $R^*$ is a terminal segment of $LR^*$ and the coherency of $f_{k+1}$, we infer

$$g_{k+1}(R^*)\leq g_{k+1}(LR^*)<g_{k+1}(b).$$

Hence the pair $(\epsilon,R^*)$ is not wicked, so there is some minimal $M\in\mathbb{N}_0$ with $f_k^M(R^*)=\epsilon$ and by Claim $1$ it follows that $f_k^{2+M}(b)=LR^*k$. Finally, we infer that $\lambda(b)=LR^*=f_k(LR^*k)=f_k^{3+M}(b)$, which yields a contradiction to Claim $2$.

This final contradiction establishes that $f_k$ is indeed separating.

**Step 2.** $f_k$ is coherent.

To prepare the proof of this, we introduce some further pieces of terminology. A nonempty string $(a_1,a_2,\ldots,a_n)$ is called a *hypostasis*, if $a_n<a_i$ for all $i=1,\ldots,n-1$. Reading an arbitrary string $a$ backwards, we easily find a, possibly empty, sequence $(A_1,A_2,\ldots,A_m)$ of hypostases such that $\rho(A_1)\leq\rho(A_2)\leq\cdots\leq\rho(A_m)$ and, symbolically, $a=A_1A_2\ldots A_m$. The latter sequence is referred to as the *decomposition* of $a$. So, for instance, $(20,0,9)$ is the decomposition of $2009$ and the string $50$ is a hypostasis. Next we explain when we say about two strings $a$ and $b$ that $a$ is *injectible* into $b$. The definition is by induction on the length of $b$. Let $(B_1,B_2,\ldots,B_n)$ be the decomposition of $b$ into hypostases. Then $a$ is injectible into $b$ if for the decomposition $(A_1,A_2,\ldots,A_m)$ of $a$ there is a strictly increasing function $H:\{1,2,\ldots,m\}\longrightarrow\{1,2,\ldots,n\}$ satisfying

$$\rho(A_i)=\rho(B_{H(i)})\text{ for all }i=1,\ldots,m;$$

$\lambda(A_i)$ is injectible into $\lambda(B_{H(i)})$ for all $i=1,\ldots,m$.

If one can choose $H$ with $H(m)=n$, then we say that $a$ is *strongly injectible* into $b$. Obviously, if $a$ is a terminal segment of $b$, then $a$ is strongly injectible into $b$.

*Claim 3.* If $a$ and $b$ are two nonempty strings such that $a$ is strongly injectible into $b$, then $\lambda(a)$ is injectible into $\lambda(b)$.

*Proof of Claim 3.* Let $(B_1,B_2,\ldots,B_n)$ be the decomposition of $b$ and let $(A_1,A_2,\ldots,A_m)$ be the decomposition of $a$. Take a function $H$ exemplifying that $a$ is strongly injectible into $b$. Let $(C_1,C_2,\ldots,C_r)$ be the decomposition of $\lambda(A_m)$ and let $(D_1,D_2,\ldots,D_s)$ be the decomposition of $\lambda(B_n)$. Choose a strictly increasing $H':\{1,2,\ldots,r\}\longrightarrow\{1,2,\ldots,s\}$ witnessing that $\lambda(A_m)$ is injectible into $\lambda(B_n)$. Clearly, $(A_1,A_2,\ldots,A_{m-1},C_1,C_2,\ldots,C_r)$ is the decomposition of $\lambda(a)$ and $(B_1,B_2,\ldots,B_{n-1},D_1,D_2,\ldots,D_s)$ is the decomposition of $\lambda(b)$. Then the function $H'':\{1,2,\ldots,m+r-1\}\longrightarrow\{1,2,\ldots,n+s-1\}$ given by $H''(i)=H(i)$ for $i=1,2,\ldots,m-1$ and $H''(m-1+i)=n-1+H'(i)$ for $i=1,2,\ldots,r$ exemplifies that $\lambda(a)$ is injectible into $\lambda(b)$, which finishes the proof of the claim.

A pair $(a,b)$ of strings is called *aggressive* if $a$ is injectible into $b$ and nevertheless $g_k(a)>g_k(b)$. Observe that if $f_k$ was incoherent, which we shall assume from now on, then such pairs existed. Now among all aggressive pairs we choose one, say $(a,b)$, for which $g_k(b)$ attains its least possible value. Obviously $f_k(a)$ cannot be injectible into $f_k(b)$, for otherwise the pair $(f_k(a),f_k(b))$ was aggressive and contradicted our choice of $(a,b)$. Let $(A_1,A_2,\ldots,A_m)$ and $(B_1,B_2,\ldots,B_n)$ be the decompositions of $a$ and $b$ and take a function $H:\{1,2,\ldots,m\}\longrightarrow\{1,2,\ldots,n\}$ exemplifying that $a$ is indeed injectible into $b$. If we had $H(m)<n$, then $a$ was also injectible into the number $b'$ whose decomposition is $(B_1,B_2,\ldots,B_{n-1})$ and by separativity of $f_k$ we obtained $g_k(b')<g_k(b)$, whence the pair $(a,b')$ was also aggressive, contrary to the minimality condition imposed on $b$. Therefore $a$ is strongly injectible into $b$. In particular, $a$ and $b$ have a common terminal digit, say $z$. If we had $z\leq k$, then $f_k(a)=\lambda(a)$ and $f_k(b)=\lambda(b)$, so that by Claim 3, $f_k(a)$ was injectible into $f_k(b)$, which is a contradiction. Hence, $z\geq k+1$.

Now let $r$ be the minimal element of $\{1,2,\ldots,m\}$ for which $\rho(A_r)=z$. Then the maximal right part of $a$ consisting of digits $\geq z$ is equal to $R_a$, the string whose decomposition is $(A_r,A_{r+1},\ldots,A_m)$. Then $R_a-1$ is a hypostasis and $(A_1,\ldots,A_{r-1},R_a-1,R_a-1)$ is the decomposition of $f_k(a)$. Defining $s$ and $R_b$ in a similar fashion with respect to $b$, we see that $(B_1,\ldots,B_{s-1},R_b-1,R_b-1)$ is the decomposition of $f_k(b)$. The definition of injectibility then easily entails that $R_a$ is strongly injectible into $R_b$. It follows from Claim 3 that $\lambda(R_a)=\lambda(R_a-1)$ is injectible into $\lambda(R_b)=\lambda(R_b-1)$, whence the function $H':\{1,2,\ldots,r+1\}\longrightarrow\{1,2,\ldots,s+1\}$, given by $H'(i)=H(i)$ for $i=1,2,\ldots,r-1$, $H'(r)=s$ and $H'(r+1)=s+1$ exemplifies that $f_k(a)$ is injectible into $f_k(b)$, which yields a contradiction as before.

This shows that aggressive pairs cannot exist, whence $f_k$ is indeed coherent, which finishes the proof of the seductivity of $k$, whereby the problem is finally solved.



# <lo-sample/> WW.IMOSHL.2009.G1

Let $ABC$ be a triangle with $AB=AC$. The angle bisectors of $A$ and $B$ meet the sides $BC$ and $AC$ in $D$ and $E$, respectively. Let $K$ be the incenter of triangle $ADC$. Suppose that $\angle BEK=45^\circ$. Find all possible values of $\angle BAC$.

<small>

* domain:Geom
* source:Belgium
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$\angle BAC=60^\circ$ or $\angle BAC=90^\circ$ are possible values and the only possible values.

</small>

## Solution-1

**Answer:** $\angle BAC=60^\circ$ or $\angle BAC=90^\circ$ are possible values and the only possible values.

Let $I$ be the incenter of triangle $ABC$, then $K$ lies on the line $CI$. Let $F$ be the point, where the incircle of triangle $ABC$ touches the side $AC$; then the segments $IF$ and $ID$ have the same length and are perpendicular to $AC$ and $BC$, respectively.

![](WW.IMOSHL.2009.G1A.png)

Figure 1

![](WW.IMOSHL.2009.G1B.png)

Figure 2

Let $P$, $Q$ and $R$ be the points where the incircle of triangle $ADC$ touches the sides $AD$, $DC$ and $CA$, respectively. Since $K$ and $I$ lie on the angle bisector of $\angle ACD$, the segments $ID$ and $IF$ are symmetric with respect to the line $IC$. Hence there is a point $S$ on $IF$ where the incircle of triangle $ADC$ touches the segment $IF$. Then segments $KP$, $KQ$, $KR$ and $KS$ all have the same length and are perpendicular to $AD$, $DC$, $CA$ and $IF$, respectively. So – regardless of the value of $\angle BEK$ – the quadrilateral $KRFS$ is a square and $\angle SFK=\angle KFC=45^\circ$.

Consider the case $\angle BAC=60^\circ$ (see Figure 1). Then triangle $ABC$ is equilateral. Furthermore we have $F=E$, hence $\angle BEK=\angle IFK=\angle SEK=45^\circ$. So $60^\circ$ is a possible value for $\angle BAC$.

Now consider the case $\angle BAC=90^\circ$ (see Figure 2). Then $\angle CBA=\angle ACB=45^\circ$. Furthermore, $\angle KIE=\frac12\angle CBA+\frac12\angle ACB=45^\circ$, $\angle AEB=180^\circ-90^\circ-22.5^\circ=67.5^\circ$ and $\angle EIA=\angle BID=180^\circ-90^\circ-22.5^\circ=67.5^\circ$. Hence triangle $IEA$ is isosceles and a reflection of the bisector of $\angle IAE$ takes $I$ to $E$ and $K$ to itself. So triangle $IKE$ is symmetric with respect to this axis, i.e. $\angle KIE=\angle IEK=\angle BEK=45^\circ$. So $90^\circ$ is a possible value for $\angle BAC$, too.

If, on the other hand, $\angle BEK=45^\circ$ then $\angle BEK=\angle IEK=\angle IFK=45^\circ$. Then

* either $F=E$, which makes the angle bisector $BI$ be an altitude, i.e., which makes triangle $ABC$ isosceles with base $AC$ and hence equilateral and so $\angle BAC=60^\circ$,

* or $E$ lies between $F$ and $C$, which makes the points $K$, $E$, $F$ and $I$ concyclic, so $45^\circ=\angle KFC=\angle KFE=\angle KIE=\angle CBI+\angle ICB=2\cdot\angle ICB=90^\circ-\frac12\angle BAC$, and so $\angle BAC=90^\circ$,

* or $F$ lies between $E$ and $C$, then again, $K$, $E$, $F$ and $I$ are concyclic, so $45^\circ=\angle KFC=180^\circ-\angle KFE=\angle KIE$, which yields the same result $\angle BAC=90^\circ$. (However, for $\angle BAC=90^\circ$ $E$ lies, in fact, between $F$ and $C$, see Figure 2. So this case does not occur.)

This proves $90^\circ$ and $60^\circ$ to be the only possible values for $\angle BAC$.


## Solution-2

Denote angles at $A$, $B$ and $C$ as usual by $\alpha$, $\beta$ and $\gamma$. Since triangle $ABC$ is isosceles, we have $\beta=\gamma=90^\circ-\frac{\alpha}{2}<90^\circ$, so $\angle ECK=45^\circ-\frac{\alpha}{4}=\angle KCD$. Since $K$ is the incenter of triangle $ADC$, we have $\angle CDK=\angle KDA=45^\circ$; furthermore $\angle DIC=45^\circ+\frac{\alpha}{4}$. Now, if $\angle BEK=45^\circ$, easy calculations within triangles $BCE$ and $KCE$ yield

$$\begin{aligned}
\angle KEC&=180^\circ-\tfrac{\beta}{2}-45^\circ-\beta=135^\circ-\tfrac32\beta=\tfrac32(90^\circ-\beta)=\tfrac34\alpha,\\
\angle IKE&=\tfrac34\alpha+45^\circ-\tfrac{\alpha}{4}=45^\circ+\tfrac{\alpha}{2}.
\end{aligned}$$

So in triangles $ICE$, $IKE$, $IDK$ and $IDC$ we have (see Figure 3)

$$\begin{aligned}
\frac{IC}{IE}&=\frac{\sin\angle IEC}{\sin\angle ECI}=\frac{\sin(45^\circ+\frac34\alpha)}{\sin(45^\circ-\frac{\alpha}{4})},&
\frac{IE}{IK}&=\frac{\sin\angle EKI}{\sin\angle IEK}=\frac{\sin(45^\circ+\frac{\alpha}{2})}{\sin45^\circ},\\
\frac{IK}{ID}&=\frac{\sin\angle KDI}{\sin\angle IKD}=\frac{\sin45^\circ}{\sin(90^\circ-\frac{\alpha}{4})},&
\frac{ID}{IC}&=\frac{\sin\angle ICD}{\sin\angle CDI}=\frac{\sin(45^\circ-\frac{\alpha}{4})}{\sin90^\circ}.
\end{aligned}$$

![](WW.IMOSHL.2009.G1C.png)

Figure 3

Multiplication of these four equations yields

$$1=\frac{\sin(45^\circ+\frac34\alpha)\sin(45^\circ+\frac{\alpha}{2})}{\sin(90^\circ-\frac{\alpha}{4})}.$$

But, since

$$\begin{aligned}
\sin\left(90^\circ-\tfrac{\alpha}{4}\right)&=\cos\tfrac{\alpha}{4}=\cos\left((45^\circ+\tfrac34\alpha)-(45^\circ+\tfrac{\alpha}{2})\right)\\
&=\cos\left(45^\circ+\tfrac34\alpha\right)\cos\left(45^\circ+\tfrac{\alpha}{2}\right)+\sin\left(45^\circ+\tfrac34\alpha\right)\sin\left(45^\circ+\tfrac{\alpha}{2}\right),
\end{aligned}$$

this is equivalent to

$$\sin(45^\circ+\tfrac34\alpha)\sin(45^\circ+\tfrac{\alpha}{2})=\cos(45^\circ+\tfrac34\alpha)\cos(45^\circ+\tfrac{\alpha}{2})+\sin(45^\circ+\tfrac34\alpha)\sin(45^\circ+\tfrac{\alpha}{2})$$

and finally

$$\cos(45^\circ+\tfrac34\alpha)\cos(45^\circ+\tfrac{\alpha}{2})=0.$$

But this means $\cos(45^\circ+\frac{3}{4}\alpha)=0$, hence $45^\circ+\frac{3}{4}\alpha=90^\circ$, i.e. $\alpha=60^\circ$ or $\cos(45^\circ+\frac{\alpha}{2})=0$, hence $45^\circ+\frac{\alpha}{2}=90^\circ$, i.e. $\alpha=90^\circ$. So these values are the only two possible values for $\alpha$.

On the other hand, both $\alpha=90^\circ$ and $\alpha=60^\circ$ yield $\angle BEK=45^\circ$, this was shown in Solution 1.



# <lo-sample/> WW.IMOSHL.2009.G2

Let $ABC$ be a triangle with circumcenter $O$. The points $P$ and $Q$ are interior points of the sides $CA$ and $AB$, respectively. The circle $k$ passes through the midpoints of the segments $BP$, $CQ$, and $PQ$. Prove that if the line $PQ$ is tangent to circle $k$ then $OP=OQ$.

<small>

* domain:Geom
* source:Russian Federation
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $K$, $L$, $M$, $B'$, $C'$ be the midpoints of $BP$, $CQ$, $PQ$, $CA$, and $AB$, respectively (see Figure 1). Since $CA\parallel LM$, we have $\angle LMP=\angle QPA$. Since $k$ touches the segment $PQ$ at $M$, we find $\angle LMP=\angle LKM$. Thus $\angle QPA=\angle LKM$. Similarly it follows from $AB\parallel MK$ that $\angle PQA=\angle KLM$. Therefore, triangles $APQ$ and $MKL$ are similar, hence

$$\frac{AP}{AQ}=\frac{MK}{ML}=\frac{\frac{QB}{2}}{\frac{PC}{2}}=\frac{QB}{PC}. \tag{1}$$

Now (1) is equivalent to $AP\cdot PC=AQ\cdot QB$ which means that the power of points $P$ and $Q$ with respect to the circumcircle of $\triangle ABC$ are equal, hence $OP=OQ$.

![](WW.IMOSHL.2009.G2A.png)

Figure 1

### Comment

The last argument can also be established by the following calculation:

$$\begin{aligned}
OP^2-OQ^2 &= OB'^2+B'P^2-OC'^2-C'Q^2\\
&= (OA^2-AB'^2)+B'P^2-(OA^2-AC'^2)-C'Q^2\\
&= (AC'^2-C'Q^2)-(AB'^2-B'P^2)\\
&= (AC'-C'Q)(AC'+C'Q)-(AB'-B'P)(AB'+B'P)\\
&= AQ\cdot QB-AP\cdot PC.
\end{aligned}$$

With (1), we conclude $OP^2-OQ^2=0$, as desired.


## Solution-2

Again, denote by $K$, $L$, $M$ the midpoints of segments $BP$, $CQ$, and $PQ$, respectively. Let $O$, $S$, $T$ be the circumcenters of triangles $ABC$, $KLM$, and $APQ$, respectively (see Figure 2). Note that $MK$ and $LM$ are the midlines in triangles $BPQ$ and $CPQ$, respectively, so $\overrightarrow{MK}=\frac12\overrightarrow{QB}$ and $\overrightarrow{ML}=\frac12\overrightarrow{PC}$. Denote by $\operatorname{pr}_l(\vec v)$ the projection of vector $\vec v$ onto line $l$. Then $\operatorname{pr}_{AB}(\overrightarrow{OT})=\operatorname{pr}_{AB}(\overrightarrow{OA}-\overrightarrow{TA})=\frac12\overrightarrow{BA}-\frac12\overrightarrow{QA}=\frac12\overrightarrow{BQ}=\overrightarrow{KM}$ and $\operatorname{pr}_{AB}(\overrightarrow{SM})=\operatorname{pr}_{MK}(\overrightarrow{SM})=\frac12\overrightarrow{KM}=\frac12\operatorname{pr}_{AB}(\overrightarrow{OT})$. Analogously we get $\operatorname{pr}_{CA}(\overrightarrow{SM})=\frac12\operatorname{pr}_{CA}(\overrightarrow{OT})$. Since $AB$ and $CA$ are not parallel, this implies that $\overrightarrow{SM}=\frac12\overrightarrow{OT}$.

![](WW.IMOSHL.2009.G2B.png)

Figure 2

Now, since the circle $k$ touches $PQ$ at $M$, we get $SM\perp PQ$, hence $OT\perp PQ$. Since $T$ is equidistant from $P$ and $Q$, the line $OT$ is a perpendicular bisector of segment $PQ$, and hence $O$ is equidistant from $P$ and $Q$ which finishes the proof.



# <lo-sample/> WW.IMOSHL.2009.G3

Let $ABC$ be a triangle. The incircle of $ABC$ touches the sides $AB$ and $AC$ at the points $Z$ and $Y$, respectively. Let $G$ be the point where the lines $BY$ and $CZ$ meet, and let $R$ and $S$ be points such that the two quadrilaterals $BCYR$ and $BCSZ$ are parallelograms.

Prove that $GR=GS$.

<small>

* domain:Geom
* source:Islamic Republic of Iran
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote by $k$ the incircle and by $k_a$ the excircle opposite to $A$ of triangle $ABC$. Let $k$ and $k_a$ touch the side $BC$ at the points $X$ and $T$, respectively, let $k_a$ touch the lines $AB$ and $AC$ at the points $P$ and $Q$, respectively. We use several times the fact that opposing sides of a parallelogram are of equal length, that points of contact of the excircle and incircle to a side of a triangle lie symmetric with respect to the midpoint of this side and that segments on two tangents to a circle defined by the points of contact and their point of intersection have the same length. So we conclude

$$ZP=ZB+BP=XB+BT=BX+CX=ZS \quad \text{and}$$

$$CQ=CT=BX=BZ=CS.$$

![](WW.IMOSHL.2009.G3A.png)

So for each of the points $Z$, $C$, their distances to $S$ equal the length of a tangent segment from this point to $k_a$. It is well-known, that all points with this property lie on the line $ZC$, which is the radical axis of $S$ and $k_a$. Similar arguments yield that $BY$ is the radical axis of $R$ and $k_a$. So the point of intersection of $ZC$ and $BY$, which is $G$ by definition, is the radical center of $R$, $S$ and $k_a$, from which the claim $GR=GS$ follows immediately.


## Solution-2

Denote $x=AZ=AY$, $y=BZ=BX$, $z=CX=CY$, $p=ZG$, $q=GC$. Several lengthy calculations (Menelaos’ theorem in triangle $AZC$, law of Cosines in triangles $ABC$ and $AZC$ and Stewart’s theorem in triangle $ZCS$) give four equations for $p$, $q$, $\cos\alpha$ and $GS$ in terms of $x$, $y$, and $z$ that can be resolved for $GS$. The result is symmetric in $y$ and $z$, so $GR=GS$. More in detail this means:

The line $BY$ intersects the sides of triangle $AZC$, so Menelaos’ theorem yields $\frac{p}{q}\cdot\frac{z}{x}\cdot\frac{x+y}{y}=1$, hence

$$\frac{p}{q}=\frac{xy}{yz+zx}. \tag{1}$$

Since we only want to show that the term for $GS$ is symmetric in $y$ and $z$, we abbreviate terms that are symmetric in $y$ and $z$ by capital letters, starting with $N=xy+yz+zx$. So $(1)$ implies

$$\frac{p}{p+q}=\frac{xy}{xy+yz+zx}=\frac{xy}{N}\qquad\text{and}\qquad\frac{q}{p+q}=\frac{yz+zx}{xy+yz+zx}=\frac{yz+zx}{N}. \tag{2}$$

Now the law of Cosines in triangle $ABC$ yields

$$\cos\alpha=\frac{(x+y)^2+(x+z)^2-(y+z)^2}{2(x+y)(x+z)}=\frac{2x^2+2xy+2xz-2yz}{2(x+y)(x+z)}=1-\frac{2yz}{(x+y)(x+z)}.$$

We use this result to apply the law of Cosines in triangle $AZC$:

$$\begin{aligned}
(p+q)^2&=x^2+(x+z)^2-2x(x+z)\cos\alpha\\
&=x^2+(x+z)^2-2x(x+z)\cdot\left(1-\frac{2yz}{(x+y)(x+z)}\right)\\
&=z^2+\frac{4xyz}{x+y}.
\end{aligned}\tag{3}$$

Now in triangle $ZCS$ the segment $GS$ is a cevian, so with Stewart’s theorem we have $py^2+q(y+z)^2=(p+q)(GS^2+pq)$, hence

$$GS^2=\frac{p}{p+q}\cdot y^2+\frac{q}{p+q}\cdot(y+z)^2-\frac{p}{p+q}\cdot\frac{q}{p+q}\cdot(p+q)^2.$$

Replacing the $p$’s and $q$’s herein by $(2)$ and $(3)$ yields

$$\begin{aligned}
GS^2&=\frac{xy}{N}y^2+\frac{yz+zx}{N}(y+z)^2-\frac{xy}{N}\cdot\frac{yz+zx}{N}\cdot\left(z^2+\frac{4xyz}{x+y}\right)\\
&=\frac{xy^3}{N}+\underbrace{\frac{yz(y+z)^2}{N}}_{M_1}+\frac{zx(y+z)^2}{N}-\frac{xyz^3(x+y)}{N^2}-\underbrace{\frac{4x^2y^2z^2}{N^2}}_{M_2}\\
&=\frac{xy^3+zx(y+z)^2}{N}-\frac{xyz^3(x+y)}{N^2}+M_1-M_2\\
&=\underbrace{\frac{x(y^3+y^2z+yz^2+z^3)}{N}}_{M_3}+\frac{xyz^2N}{N^2}-\frac{xyz^3(x+y)}{N^2}+M_1-M_2\\
&=\frac{x^2y^2z^2+xy^2z^3+x^2yz^3-x^2yz^3-xy^2z^3}{N^2}+M_1-M_2+M_3\\
&=\frac{x^2y^2z^2}{N^2}+M_1-M_2+M_3,
\end{aligned}$$

a term that is symmetric in $y$ and $z$, indeed.

### Comment

$G$ is known as Gergonne’s point of $\triangle ABC$.



# <lo-sample/> WW.IMOSHL.2009.G4

Given a cyclic quadrilateral $ABCD$, let the diagonals $AC$ and $BD$ meet at $E$ and the lines $AD$ and $BC$ meet at $F$. The midpoints of $AB$ and $CD$ are $G$ and $H$, respectively. Show that $EF$ is tangent at $E$ to the circle through the points $E$, $G$, and $H$.

<small>

* domain:Geom
* source:United Kingdom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It suffices to show that $\angle HEF = \angle HGE$ (see Figure 1), since in circle $EGH$ the angle over the chord $EH$ at $G$ equals the angle between the tangent at $E$ and $EH$.

First, $\angle BAD = 180^\circ - \angle DCB = \angle FCD$. Since triangles $FAB$ and $FCD$ have also a common interior angle at $F$, they are similar.

![](WW.IMOSHL.2009.G4A.png)

Figure 1

Denote by $\mathcal{T}$ the transformation consisting of a reflection at the bisector of $\angle DFC$ followed by a dilation with center $F$ and factor of $\frac{FA}{FC}$. Then $\mathcal{T}$ maps $F$ to $F$, $C$ to $A$, $D$ to $B$, and $H$ to $G$. To see this, note that $\triangle FCA \sim \triangle FDB$, so $\frac{FA}{FC} = \frac{FB}{FD}$. Moreover, as $\angle ADB = \angle ACB$, the image of the line $DE$ under $\mathcal{T}$ is parallel to $AC$ (and passes through $B$) and similarly the image of $CE$ is parallel to $DB$ and passes through $A$. Hence $E$ is mapped to the point $X$ which is the fourth vertex of the parallelogram $BEAX$. Thus, in particular $\angle HEF = \angle FXG$.

As $G$ is the midpoint of the diagonal $AB$ of the parallelogram $BEAX$, it is also the midpoint of $EX$. In particular, $E$, $G$, $X$ are collinear, and $EX = 2 \cdot EG$.

Denote by $Y$ the fourth vertex of the parallelogram $DECY$. By an analogous reasoning as before, it follows that $\mathcal{T}$ maps $Y$ to $E$, thus $E$, $H$, $Y$ are collinear with $EY = 2 \cdot EH$. Therefore, by the intercept theorem, $HG \parallel XY$.

From the construction of $\mathcal{T}$ it is clear that the lines $FX$ and $FE$ are symmetric with respect to the bisector of $\angle DFC$, as are $FY$ and $FE$. Thus, $F$, $X$, $Y$ are collinear, which together with $HG \parallel XY$ implies $\angle FXE = \angle HGE$. This completes the proof.


## Solution-2

We use the following

*Lemma (Gauß).* Let $ABCD$ be a quadrilateral. Let $AB$ and $CD$ intersect at $P$, and $BC$ and $DA$ intersect at $Q$. Then the midpoints $K$, $L$, $M$ of $AC$, $BD$, and $PQ$, respectively, are collinear.

*Proof:* Let us consider the points $Z$ that fulfill the equation

$$(ABZ)+(CDZ)=(BCZ)+(DAZ), \tag{1}$$

where $(RST)$ denotes the oriented area of the triangle $RST$ (see Figure 2).

![](WW.IMOSHL.2009.G4B.png)

Figure 2

As $(1)$ is linear in $Z$, it can either characterize a line, or be contradictory, or be trivially fulfilled for all $Z$ in the plane. If $(1)$ was fulfilled for all $Z$, then it would hold for $Z=A$, $Z=B$, which gives $(CDA)=(BCA)$, $(CDB)=(DAB)$, respectively, i.e. the diagonals of $ABCD$ would bisect each other, thus $ABCD$ would be a parallelogram. This contradicts the hypothesis that $AD$ and $BC$ intersect. Since $E,F,G$ fulfill $(1)$, it is the equation of a line which completes the proof of the lemma.

Now consider the parallelograms $EAXB$ and $ECYD$ (see Figure 1). Then $G$, $H$ are the midpoints of $EX$, $EY$, respectively. Let $M$ be the midpoint of $EF$. By applying the Lemma to the (re-entrant) quadrilateral $ADBC$, it is evident that $G$, $H$, and $M$ are collinear. A dilation by a factor of $2$ with center $E$ shows that $X$, $Y$, $F$ are collinear. Since $AX\parallel DE$ and $BX\parallel CE$, we have pairwise equal interior angles in the quadrilaterals $FDEC$ and $FBXA$. Since we have also $\angle EBA=\angle DCA=\angle CDY$, the quadrilaterals are similar. Thus, $\angle FXA=\angle CEF$.

Clearly the parallelograms $ECYD$ and $EBXA$ are similar, too, thus $\angle EXA=\angle CEY$. Consequently, $\angle FXE=\angle FXA-\angle EXA=\angle CEF-\angle CEY=\angle YEF$. By the converse of the tangent-chord angle theorem $EF$ is tangent to the circle $XEY$. A dilation by a factor of $\frac12$ completes the proof.


## Solution-3

As in Solution 2, $G$, $H$, $M$ are proven to be collinear. It suffices to show that $ME^2=MG\cdot MH$. If $\boldsymbol{p}=\overrightarrow{OP}$ denotes the vector from circumcenter $O$ to point $P$, the claim becomes

$$\left(\frac{\boldsymbol{e}-\boldsymbol{f}}{2}\right)^2=\left(\frac{\boldsymbol{e}+\boldsymbol{f}}{2}-\frac{\boldsymbol{a}+\boldsymbol{b}}{2}\right)\left(\frac{\boldsymbol{e}+\boldsymbol{f}}{2}-\frac{\boldsymbol{c}+\boldsymbol{d}}{2}\right),$$

or equivalently

$$4\boldsymbol{e}\boldsymbol{f}-(\boldsymbol{e}+\boldsymbol{f})(\boldsymbol{a}+\boldsymbol{b}+\boldsymbol{c}+\boldsymbol{d})+(\boldsymbol{a}+\boldsymbol{b})(\boldsymbol{c}+\boldsymbol{d})=0. \tag{2}$$

With $R$ as the circumradius of $ABCD$, we obtain for the powers $\mathcal{P}(E)$ and $\mathcal{P}(F)$ of $E$ and $F$, respectively, with respect to the circumcircle

$$\begin{aligned}
\mathcal{P}(E)&=(\boldsymbol{e}-\boldsymbol{a})(\boldsymbol{e}-\boldsymbol{c})=(\boldsymbol{e}-\boldsymbol{b})(\boldsymbol{e}-\boldsymbol{d})=\boldsymbol{e}^2-R^2,\\
\mathcal{P}(F)&=(\boldsymbol{f}-\boldsymbol{a})(\boldsymbol{f}-\boldsymbol{d})=(\boldsymbol{f}-\boldsymbol{b})(\boldsymbol{f}-\boldsymbol{c})=\boldsymbol{f}^2-R^2,
\end{aligned}$$

hence

$$(\boldsymbol{e}-\boldsymbol{a})(\boldsymbol{e}-\boldsymbol{c})=\boldsymbol{e}^2-R^2, \tag{3}$$

$$(\boldsymbol{e}-\boldsymbol{b})(\boldsymbol{e}-\boldsymbol{d})=\boldsymbol{e}^2-R^2, \tag{4}$$

$$(\boldsymbol{f}-\boldsymbol{a})(\boldsymbol{f}-\boldsymbol{d})=\boldsymbol{f}^2-R^2, \tag{5}$$

$$(\boldsymbol{f}-\boldsymbol{b})(\boldsymbol{f}-\boldsymbol{c})=\boldsymbol{f}^2-R^2. \tag{6}$$

Since $F$ lies on the polar to $E$ with respect to the circumcircle, we have

$$4\boldsymbol{e}\boldsymbol{f}=4R^2. \tag{7}$$

Adding up $(3)$ to $(7)$ yields $(2)$, as desired.



# <lo-sample/> WW.IMOSHL.2009.G5

Let $P$ be a polygon that is convex and symmetric to some point $O$. Prove that for some parallelogram $R$ satisfying $P \subset R$ we have

$$\frac{|R|}{|P|} \leqslant \sqrt{2}$$

where $|R|$ and $|P|$ denote the area of the sets $R$ and $P$, respectively.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We will construct two parallelograms $R_1$ and $R_3$, each of them containing $P$, and prove that at least one of the inequalities $|R_1| \leqslant \sqrt{2}\,|P|$ and $|R_3| \leqslant \sqrt{2}\,|P|$ holds (see Figure 1).

First we will construct a parallelogram $R_1 \supseteq P$ with the property that the midpoints of the sides of $R_1$ are points of the boundary of $P$.

Choose two points $A$ and $B$ of $P$ such that the triangle $OAB$ has maximal area. Let $a$ be the line through $A$ parallel to $OB$ and $b$ the line through $B$ parallel to $OA$. Let $A'$, $B'$, $a'$ and $b'$ be the points or lines, that are symmetric to $A$, $B$, $a$ and $b$, respectively, with respect to $O$. Now let $R_1$ be the parallelogram defined by $a$, $b$, $a'$ and $b'$.

![](WW.IMOSHL.2009.G5A.png)

Figure 1

Obviously, $A$ and $B$ are located on the boundary of the polygon $P$, and $A$, $B$, $A'$ and $B'$ are midpoints of the sides of $R_1$. We note that $P \subseteq R_1$. Otherwise, there would be a point $Z \in P$ but $Z \notin R_1$, i.e., one of the lines $a$, $b$, $a'$ or $b'$ were between $O$ and $Z$. If it is $a$, we have $|OZB| > |OAB|$, which is contradictory to the choice of $A$ and $B$. If it is one of the lines $b$, $a'$ or $b'$ almost identical arguments lead to a similar contradiction.

Let $R_2$ be the parallelogram $ABA'B'$. Since $A$ and $B$ are points of $P$, segment $AB \subset P$ and so $R_2 \subset R_1$. Since $A$, $B$, $A'$ and $B'$ are midpoints of the sides of $R_1$, an easy argument yields

$$|R_1| = 2 \cdot |R_2|. \tag{1}$$

Let $R_3$ be the smallest parallelogram enclosing $P$ defined by lines parallel to $AB$ and $BA'$. Obviously $R_2 \subset R_3$ and every side of $R_3$ contains at least one point of the boundary of $P$. Denote by $C$ the intersection point of $a$ and $b$, by $X$ the intersection point of $AB$ and $OC$, and by $X'$ the intersection point of $XC$ and the boundary of $R_3$. In a similar way denote by $D$ the intersection point of $b$ and $a'$, by $Y$ the intersection point of $A'B$ and $OD$, and by $Y'$ the intersection point of $YD$ and the boundary of $R_3$.

Note that $OC=2\cdot OX$ and $OD=2\cdot OY$, so there exist real numbers $x$ and $y$ with $1\leq x,y\leq 2$ and $OX'=x\cdot OX$ and $OY'=y\cdot OY$. Corresponding sides of $R_3$ and $R_2$ are parallel which yields

$$|R_3|=xy\cdot |R_2|. \tag{2}$$

The side of $R_3$ containing $X'$ contains at least one point $X^*$ of $P$; due to the convexity of $P$ we have $AX^*B\subset P$. Since this side of the parallelogram $R_3$ is parallel to $AB$ we have $|AX^*B|=|AX'B|$, so $|OAX'B|$ does not exceed the area of $P$ confined to the sector defined by the rays $OB$ and $OA$. In a similar way we conclude that $|OB'Y'A'|$ does not exceed the area of $P$ confined to the sector defined by the rays $OB$ and $OA'$. Putting things together we have $|OAX'B|=x\cdot |OAB|$, $|OBDA'|=y\cdot |OBA'|$. Since $|OAB|=|OBA'|$, we conclude that $|P|\geq 2\cdot |AX'BY'A'|=2\cdot(x\cdot |OAB|+y\cdot |OBA'|)=4\cdot\frac{x+y}{2}\cdot |OAB|=\frac{x+y}{2}\cdot R_2$; this is in short

$$\frac{x+y}{2}\cdot |R_2|\leq |P|. \tag{3}$$

Since all numbers concerned are positive, we can combine $(1)$–$(3)$. Using the arithmetic-geometric-mean inequality we obtain

$$|R_1|\cdot |R_3|=2\cdot |R_2|\cdot xy\cdot |R_2|\leq 2\cdot |R_2|^2\left(\frac{x+y}{2}\right)^2\leq 2\cdot |P|^2.$$

This implies immediately the desired result $|R_1|\leq \sqrt{2}\cdot |P|$ or $|R_3|\leq \sqrt{2}\cdot |P|$.


## Solution-2

We construct the parallelograms $R_1$, $R_2$ and $R_3$ in the same way as in Solution 1 and will show that $\frac{|R_1|}{|P|}\leq \sqrt{2}$ or $\frac{|R_3|}{|P|}\leq \sqrt{2}$.

![](WW.IMOSHL.2009.G5B.png)

Figure 2

Recall that affine one-to-one maps of the plane preserve the ratio of areas of subsets of the plane. On the other hand, every parallelogram can be transformed with an affine map onto a square. It follows that without loss of generality we may assume that $R_1$ is a square (see Figure 2).

Then $R_2$, whose vertices are the midpoints of the sides of $R_1$, is a square too, and $R_3$, whose sides are parallel to the diagonals of $R_1$, is a rectangle.

Let $a>0$, $b\geq 0$ and $c\geq 0$ be the distances introduced in Figure 2. Then $|R_1|=2a^2$ and $|R_3|=(a+2b)(a+2c)$.

Points $A,A',B$ and $B'$ are in the convex polygon $P$. Hence the square $ABA'B'$ is a subset of $P$. Moreover, each of the sides of the rectangle $R_3$ contains a point of $P$, otherwise $R_3$ would not be minimal. It follows that

$$|P|\geqslant a^2+2\cdot\frac{ab}{2}+2\cdot\frac{ac}{2}=a(a+b+c).$$

Now assume that both $\frac{|R_1|}{|P|}>\sqrt{2}$ and $\frac{|R_3|}{|P|}>\sqrt{2}$, then

$$2a^2=|R_1|>\sqrt{2}\cdot|P|\geqslant\sqrt{2}\cdot a(a+b+c)$$

and

$$(a+2b)(a+2c)=|R_3|>\sqrt{2}\cdot|P|\geqslant\sqrt{2}\cdot a(a+b+c).$$

All numbers concerned are positive, so after multiplying these inequalities we get

$$2a^2(a+2b)(a+2c)>2a^2(a+b+c)^2.$$

But the arithmetic-geometric-mean inequality implies the contradictory result

$$2a^2(a+2b)(a+2c)\leqslant 2a^2\left(\frac{(a+2b)+(a+2c)}{2}\right)^2=2a^2(a+b+c)^2.$$

Hence $\frac{|R_1|}{|P|}\leqslant\sqrt{2}$ or $\frac{|R_3|}{|P|}\leqslant\sqrt{2}$, as desired.



# <lo-sample/> WW.IMOSHL.2009.G6

Let the sides $AD$ and $BC$ of the quadrilateral $ABCD$ (such that $AB$ is not parallel to $CD$) intersect at point $P$. Points $O_1$ and $O_2$ are the circumcenters and points $H_1$ and $H_2$ are the orthocenters of triangles $ABP$ and $DCP$, respectively. Denote the midpoints of segments $O_1H_1$ and $O_2H_2$ by $E_1$ and $E_2$, respectively. Prove that the perpendicular from $E_1$ on $CD$, the perpendicular from $E_2$ on $AB$ and the line $H_1H_2$ are concurrent.

<small>

* domain:Geom
* source:Ukraine
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We keep triangle $ABP$ fixed and move the line $CD$ parallel to itself uniformly, i.e. linearly dependent on a single parameter $\lambda$ (see Figure 1). Then the points $C$ and $D$ also move uniformly. Hence, the points $O_2$, $H_2$ and $E_2$ move uniformly, too. Therefore also the perpendicular from $E_2$ on $AB$ moves uniformly. Obviously, the points $O_1$, $H_1$, $E_1$ and the perpendicular from $E_1$ on $CD$ do not move at all. Hence, the intersection point $S$ of these two perpendiculars moves uniformly. Since $H_1$ does not move, while $H_2$ and $S$ move uniformly along parallel lines (both are perpendicular to $CD$), it is sufficient to prove their collinearity for two different positions of $CD$.

![](WW.IMOSHL.2009.G6A.png)

Figure 1

Let $CD$ pass through either point $A$ or point $B$. Note that by hypothesis these two cases are different. We will consider the case $A\in CD$, i.e. $A=D$. So we have to show that the perpendiculars from $E_1$ on $AC$ and from $E_2$ on $AB$ intersect on the altitude $AH$ of triangle $ABC$ (see Figure 2).

![](WW.IMOSHL.2009.G6B.png)

Figure 2

To this end, we consider the midpoints $A_1$, $B_1$, $C_1$ of $BC$, $CA$, $AB$, respectively. As $E_1$ is the center of Feuerbach’s circle (nine-point circle) of $\triangle ABP$, we have $E_1C_1=E_1H$. Similarly, $E_2B_1=E_2H$. Note further that a point $X$ lies on the perpendicular from $E_1$ on $A_1C_1$ if and only if

$$XC_1^2-XA_1^2=E_1C_1^2-E_1A_1^2.$$

Similarly, the perpendicular from $E_2$ on $A_1B_1$ is characterized by

$$XA_1^2-XB_1^2=E_2A_1^2-E_2B_1^2.$$

The line $H_1H_2$, which is perpendicular to $B_1C_1$ and contains $A$, is given by

$$XB_1^2-XC_1^2=AB_1^2-AC_1^2.$$

The three lines are concurrent if and only if

$$\begin{aligned}
0&=XC_1^2-XA_1^2+XA_1^2-XB_1^2+XB_1^2-XC_1^2\\
&=E_1C_1^2-E_1A_1^2+E_2A_1^2-E_2B_1^2+AB_1^2-AC_1^2\\
&=-E_1A_1^2+E_2A_1^2+E_1H^2-E_2H^2+AB_1^2-AC_1^2,
\end{aligned}$$

i.e. it suffices to show that

$$E_1A_1^2-E_2A_1^2-E_1H^2+E_2H^2=\frac{AC^2-AB^2}{4}.$$

We have

$$\frac{AC^2-AB^2}{4}=\frac{HC^2-HB^2}{4}=\frac{(HC+HB)(HC-HB)}{4}=\frac{HA_1\cdot BC}{2}.$$

Let $F_1$, $F_2$ be the projections of $E_1$, $E_2$ on $BC$. Obviously, these are the midpoints of $HP_1$, $HP_2$, where $P_1$, $P_2$ are the midpoints of $PB$ and $PC$ respectively. Then

$$\begin{aligned}
&E_1A_1^2-E_2A_1^2-E_1H^2+E_2H^2\\
&=F_1A_1^2-F_1H^2-F_2A_1^2+F_2H^2\\
&=(F_1A_1-F_1H)(F_1A_1+F_1H)-(F_2A_1-F_2H)(F_2A_1+F_2H)\\
&=A_1H\cdot(A_1P_1-A_1P_2)\\
&=\frac{A_1H\cdot BC}{2}\\
&=\frac{AC^2-AB^2}{4},
\end{aligned}$$

which proves the claim.


## Solution-2

Let the perpendicular from $E_1$ on $CD$ meet $PH_1$ at $X$, and the perpendicular from $E_2$ on $AB$ meet $PH_2$ at $Y$ (see Figure 3). Let $\varphi$ be the intersection angle of $AB$ and $CD$. Denote by $M$, $N$ the midpoints of $PH_1$, $PH_2$ respectively.

![](WW.IMOSHL.2009.G6C.png)

Figure 3

We will prove now that triangles $E_1XM$ and $E_2YN$ have equal angles at $E_1$, $E_2$, and supplementary angles at $X$, $Y$.

In the following, angles are understood as oriented, and equalities of angles modulo $180^\circ$.

Let $\alpha=\angle H_2PD$, $\psi=\angle DPC$, $\beta=\angle CPH_1$. Then $\alpha+\psi+\beta=\varphi$, $\angle E_1XH_1=\angle H_2YE_2=\varphi$, thus $\angle MXE_1+\angle NYE_2=180^\circ$.

By considering the Feuerbach circle of $\triangle ABP$ whose center is $E_1$ and which goes through $M$, we have $\angle E_1MH_1=\psi+2\beta$. Analogous considerations with the Feuerbach circle of $\triangle DCP$ yield $\angle H_2NE_2=\psi+2\alpha$. Hence indeed $\angle XE_1M=\varphi-(\psi+2\beta)=(\psi+2\alpha)-\varphi=\angle YE_2N$.

It follows now that

$$\frac{XM}{ME_1}=\frac{YN}{NE_2}.$$

Furthermore, $ME_1$ is half the circumradius of $\triangle ABP$, while $PH_1$ is the distance of $P$ to the orthocenter of that triangle, which is twice the circumradius times the cosine of $\psi$. Together with analogous reasoning for $\triangle DCP$ we have

$$\frac{ME_1}{PH_1}=\frac{1}{4\cos\psi}=\frac{NE_2}{PH_2}.$$

By multiplication,

$$\frac{XM}{PH_1}=\frac{YN}{PH_2},$$

and therefore

$$\frac{PX}{XH_1}=\frac{H_2Y}{YP}.$$

Let $E_1X$, $E_2Y$ meet $H_1H_2$ in $R$, $S$ respectively.

Applying the intercept theorem to the parallels $E_1X$, $PH_2$ and center $H_1$ gives

$$\frac{H_2R}{RH_1}=\frac{PX}{XH_1},$$

while with parallels $E_2Y$, $PH_1$ and center $H_2$ we obtain

$$\frac{H_2S}{SH_1}=\frac{H_2Y}{YP}.$$

Combination of the last three equalities yields that $R$ and $S$ coincide.



# <lo-sample/> WW.IMOSHL.2009.G7

Let $ABC$ be a triangle with incenter $I$ and let $X$, $Y$ and $Z$ be the incenters of the triangles $BIC$, $CIA$ and $AIB$, respectively. Let the triangle $XYZ$ be equilateral. Prove that $ABC$ is equilateral too.

<small>

* domain:Geom
* source:Islamic Republic of Iran
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

$AZ$, $AI$ and $AY$ divide $\angle BAC$ into four equal angles; denote them by $\alpha$. In the same way we have four equal angles $\beta$ at $B$ and four equal angles $\gamma$ at $C$. Obviously $\alpha+\beta+\gamma=\frac{180^\circ}{4}=45^\circ$; and $0^\circ<\alpha,\beta,\gamma<45^\circ$.

![](WW.IMOSHL.2009.G7A.png)

Easy calculations in various triangles yield $\angle BIC=180^\circ-2\beta-2\gamma=180^\circ-(90^\circ-2\alpha)=90^\circ+2\alpha$, hence (for $X$ is the incenter of triangle $BCI$, so $IX$ bisects $\angle BIC$) we have $\angle XIC=\angle BIX=\frac12\angle BIC=45^\circ+\alpha$ and with similar arguments $\angle CIY=\angle YIA=45^\circ+\beta$ and $\angle AIZ=\angle ZIB=45^\circ+\gamma$. Furthermore, we have $\angle XIY=\angle XIC+\angle CIY=(45^\circ+\alpha)+(45^\circ+\beta)=135^\circ-\gamma$, $\angle YIZ=135^\circ-\alpha$, and $\angle ZIX=135^\circ-\beta$.

Now we calculate the lengths of $IX$, $IY$ and $IZ$ in terms of $\alpha$, $\beta$ and $\gamma$. The perpendicular from $I$ on $CX$ has length $IX\cdot\sin\angle CXI=IX\cdot\sin(90^\circ+\beta)=IX\cdot\cos\beta$. But $CI$ bisects $\angle YCX$, so the perpendicular from $I$ on $CY$ has the same length, and we conclude

$$IX\cdot\cos\beta=IY\cdot\cos\alpha.$$

To make calculations easier we choose a length unit that makes $IX=\cos\alpha$. Then $IY=\cos\beta$ and with similar arguments $IZ=\cos\gamma$.

Since $XYZ$ is equilateral we have $ZX=ZY$. The law of Cosines in triangles $XYI$, $YZI$ yields

$$\begin{aligned}
&ZX^2=ZY^2\\
\Longrightarrow\quad &IZ^2+IX^2-2\cdot IZ\cdot IX\cdot\cos\angle ZIX=IZ^2+IY^2-2\cdot IZ\cdot IY\cdot\cos\angle YIZ\\
\Longrightarrow\quad &IX^2-IY^2=2\cdot IZ\cdot(IX\cdot\cos\angle ZIX-IY\cdot\cos\angle YIZ)\\
\Longrightarrow\quad &\underbrace{\cos^2\alpha-\cos^2\beta}_{\text{L.H.S.}}=\underbrace{2\cdot\cos\gamma\cdot(\cos\alpha\cdot\cos(135^\circ-\beta)-\cos\beta\cdot\cos(135^\circ-\alpha))}_{\text{R.H.S.}}.
\end{aligned}$$

A transformation of the left-hand side (L.H.S.) yields

$$\begin{aligned}
\text{L.H.S.}&=\cos^2\alpha\cdot(\sin^2\beta+\cos^2\beta)-\cos^2\beta\cdot(\sin^2\alpha+\cos^2\alpha)\\
&=\cos^2\alpha\cdot\sin^2\beta-\cos^2\beta\cdot\sin^2\alpha
\end{aligned}$$

$$\begin{aligned}
&= (\cos\alpha\cdot\sin\beta+\cos\beta\cdot\sin\alpha)\cdot(\cos\alpha\cdot\sin\beta-\cos\beta\cdot\sin\alpha)\\
&= \sin(\beta+\alpha)\cdot\sin(\beta-\alpha)=\sin(45^\circ-\gamma)\cdot\sin(\beta-\alpha)
\end{aligned}$$

whereas a transformation of the right-hand side (R.H.S.) leads to

$$\begin{aligned}
\text{R.H.S.} &= 2\cdot\cos\gamma\cdot(\cos\alpha\cdot(-\cos(45^\circ+\beta))-\cos\beta\cdot(-\cos(45^\circ+\alpha)))\\
&= 2\cdot\frac{\sqrt{2}}{2}\cdot\cos\gamma\cdot(\cos\alpha\cdot(\sin\beta-\cos\beta)+\cos\beta\cdot(\cos\alpha-\sin\alpha))\\
&= \sqrt{2}\cdot\cos\gamma\cdot(\cos\alpha\cdot\sin\beta-\cos\beta\cdot\sin\alpha)\\
&= \sqrt{2}\cdot\cos\gamma\cdot\sin(\beta-\alpha).
\end{aligned}$$

Equating L.H.S. and R.H.S. we obtain

$$\begin{aligned}
&\sin(45^\circ-\gamma)\cdot\sin(\beta-\alpha)=\sqrt{2}\cdot\cos\gamma\cdot\sin(\beta-\alpha)\\
\Longrightarrow\quad &\sin(\beta-\alpha)\cdot\left(\sqrt{2}\cdot\cos\gamma-\sin(45^\circ-\gamma)\right)=0\\
\Longrightarrow\quad &\alpha=\beta\quad\text{or}\quad\sqrt{2}\cdot\cos\gamma=\sin(45^\circ-\gamma).
\end{aligned}$$

But $\gamma<45^\circ$; so $\sqrt{2}\cdot\cos\gamma>\cos\gamma>\cos45^\circ=\sin45^\circ>\sin(45^\circ-\gamma)$. This leaves $\alpha=\beta$. With similar reasoning we have $\alpha=\gamma$, which means triangle $ABC$ must be equilateral.



# <lo-sample/> WW.IMOSHL.2009.G8

Let $ABCD$ be a circumscribed quadrilateral. Let $g$ be a line through $A$ which meets the segment $BC$ in $M$ and the line $CD$ in $N$. Denote by $I_1$, $I_2$, and $I_3$ the incenters of $\triangle ABM$, $\triangle MNC$, and $\triangle NDA$, respectively. Show that the orthocenter of $\triangle I_1I_2I_3$ lies on $g$.

<small>

* domain:Geom
* source:Bulgaria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $k_1$, $k_2$ and $k_3$ be the incircles of triangles $ABM$, $MNC$, and $NDA$, respectively (see Figure 1). We shall show that the tangent $h$ from $C$ to $k_1$ which is different from $CB$ is also tangent to $k_3$.

![](WW.IMOSHL.2009.G8A.png)

Figure 1

To this end, let $X$ denote the point of intersection of $g$ and $h$. Then $ABCX$ and $ABCD$ are circumscribed quadrilaterals, whence

$$CD-CX=(AB+CD)-(AB+CX)=(BC+AD)-(BC+AX)=AD-AX,$$

i.e.

$$AX+CD=CX+AD$$

which in turn reveals that the quadrilateral $AXCD$ is also circumscribed. Thus $h$ touches indeed the circle $k_3$.

Moreover, we find that $\angle I_3CI_1=\angle I_3CX+\angle XCI_1=\frac12(\angle DCX+\angle XCB)=\frac12\angle DCB=\frac12(180^\circ-\angle MCN)=180^\circ-\angle MI_2N=\angle I_3I_2I_1$, from which we conclude that $C$, $I_1$, $I_2$, $I_3$ are concyclic.

Let now $L_1$ and $L_3$ be the reflection points of $C$ with respect to the lines $I_2I_3$ and $I_1I_2$ respectively. Since $I_1I_2$ is the angle bisector of $\angle NMC$, it follows that $L_3$ lies on $g$. By analogous reasoning, $L_1$ lies on $g$.

Let $H$ be the orthocenter of $\triangle I_1I_2I_3$. We have $\angle I_2L_3I_1=\angle I_1CI_2=\angle I_1I_3I_2=180^\circ-\angle I_1HI_2$, which entails that the quadrilateral $I_2HI_1L_3$ is cyclic. Analogously, $I_3HL_1I_2$ is cyclic.

Then, working with oriented angles modulo $180^\circ$, we have

$$\angle L_3HI_2=\angle L_3I_1I_2=\angle I_2I_1C=\angle I_2I_3C=\angle L_1I_3I_2=\angle L_1HI_2,$$

whence $L_1$, $L_3$, and $H$ are collinear. By $L_1\ne L_3$, the claim follows.

### Comment

The last part of the argument essentially reproves the following fact: The Simson line of a point $P$ lying on the circumcircle of a triangle $ABC$ with respect to that triangle bisects the line segment connecting $P$ with the orthocenter of $ABC$.


## Solution-2

We start by proving that $C$, $I_1$, $I_2$, and $I_3$ are concyclic.

![](WW.IMOSHL.2009.G8B.png)

Figure 2

To this end, notice first that $I_2$, $M$, $I_1$ are collinear, as are $N$, $I_2$, $I_3$ (see Figure 2). Denote by $\alpha$, $\beta$, $\gamma$, $\delta$ the internal angles of $ABCD$. By considerations in triangle $CMN$, it follows that $\angle I_3I_2I_1=\frac{\gamma}{2}$. We will show that $\angle I_3CI_1=\frac{\gamma}{2}$, too. Denote by $I$ the incenter of $ABCD$. Clearly, $I_1\in BI$, $I_3\in DI$, $\angle I_1AI_3=\frac{\alpha}{2}$.

Using the abbreviation $[X,YZ]$ for the distance from point $X$ to the line $YZ$, we have because of $\angle BAI_1=\angle IAI_3$ and $\angle I_1AI=\angle I_3AD$ that

$$\frac{[I_1,AB]}{[I_1,AI]}=\frac{[I_3,AI]}{[I_3,AD]}.$$

Furthermore, consideration of the angle sums in $AIB$, $BIC$, $CID$ and $DIA$ implies $\angle AIB+\angle CID=\angle BIC+\angle DIA=180^\circ$, from which we see

$$\frac{[I_1,AI]}{[I_3,CI]}=\frac{I_1I}{I_3I}=\frac{[I_1,CI]}{[I_3,AI]}.$$

Because of $[I_1,AB]=[I_1,BC]$, $[I_3,AD]=[I_3,CD]$, multiplication yields

$$\frac{[I_1,BC]}{[I_3,CI]}=\frac{[I_1,CI]}{[I_3,CD]}.$$

By $\angle DCI=\angle ICB=\gamma/2$ it follows that $\angle I_1CB=\angle I_3CI$ which concludes the proof of the above statement.

Let the perpendicular from $I_1$ on $I_2I_3$ intersect $g$ at $Z$. Then $\angle MI_1Z=90^\circ-\angle I_3I_2I_1=90^\circ-\gamma/2=\angle MCI_2$. Since we have also $\angle ZMI_1=\angle I_2MC$, triangles $MZI_1$ and $MI_2C$ are similar. From this one easily proves that also $MI_2Z$ and $MCI_1$ are similar. Because $C$, $I_1$, $I_2$, and $I_3$ are concyclic, $\angle MZI_2=\angle MI_1C=\angle NI_3C$, thus $NI_2Z$ and $NCI_3$ are similar, hence $NCI_2$ and $NI_3Z$ are similar. We conclude $\angle ZI_3I_2=\angle I_2CN=90^\circ-\gamma/2$, hence $I_1I_2\perp ZI_3$. This completes the proof.



# <lo-sample/> WW.IMOSHL.2009.N1

A social club has $n$ members. They have the membership numbers $1,2,\ldots,n$, respectively. From time to time members send presents to other members, including items they have already received as presents from other members. In order to avoid the embarrassing situation that a member might receive a present that he or she has sent to other members, the club adds the following rule to its statutes at one of its annual general meetings:

“A member with membership number $a$ is permitted to send a present to a member with membership number $b$ if and only if $a(b-1)$ is a multiple of $n$.”

Prove that, if each member follows this rule, none will receive a present from another member that he or she has already sent to other members.

*Alternative formulation:* Let $G$ be a directed graph with $n$ vertices $v_1,v_2,\ldots,v_n$, such that there is an edge going from $v_a$ to $v_b$ if and only if $a$ and $b$ are distinct and $a(b-1)$ is a multiple of $n$. Prove that this graph does not contain a directed cycle.

<small>

* domain:NT
* source:Australia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Suppose there is an edge from $v_i$ to $v_j$. Then $i(j-1)=ij-i=kn$ for some integer $k$, which implies $i=ij-kn$. If $\gcd(i,n)=d$ and $\gcd(j,n)=e$, then $e$ divides $ij-kn=i$ and thus $e$ also divides $d$. Hence, if there is an edge from $v_i$ to $v_j$, then $\gcd(j,n)\mid\gcd(i,n)$.

If there is a cycle in $G$, say $v_{i_1}\to v_{i_2}\to\cdots\to v_{i_r}\to v_{i_1}$, then we have

$$\gcd(i_1,n)\mid\gcd(i_r,n)\mid\gcd(i_{r-1},n)\mid\ldots\mid\gcd(i_2,n)\mid\gcd(i_1,n),$$

which implies that all these greatest common divisors must be equal, say be equal to $t$.

Now we pick any of the $i_k$, without loss of generality let it be $i_1$. Then $i_r(i_1-1)$ is a multiple of $n$ and hence also (by dividing by $t$), $i_1-1$ is a multiple of $\frac nt$. Since $i_1$ and $i_1-1$ are relatively prime, also $t$ and $\frac nt$ are relatively prime. So, by the Chinese remainder theorem, the value of $i_1$ is uniquely determined modulo $n=t\cdot\frac nt$ by the value of $t$. But, as $i_1$ was chosen arbitrarily among the $i_k$, this implies that all the $i_k$ have to be equal, a contradiction.


## Solution-2

If $a,b,c$ are integers such that $ab-a$ and $bc-b$ are multiples of $n$, then also $ac-a=a(bc-b)+(ab-a)-(ab-a)c$ is a multiple of $n$. This implies that if there is an edge from $v_a$ to $v_b$ and an edge from $v_b$ to $v_c$, then there also must be an edge from $v_a$ to $v_c$. Therefore, if there are any cycles at all, the smallest cycle must have length $2$. But suppose the vertices $v_a$ and $v_b$ form such a cycle, i.e., $ab-a$ and $ab-b$ are both multiples of $n$. Then $a-b$ is also a multiple of $n$, which can only happen if $a=b$, which is impossible.


## Solution-3

Suppose there was a cycle $v_{i_1}\to v_{i_2}\to\cdots\to v_{i_r}\to v_{i_1}$. Then $i_1(i_2-1)$ is a multiple of $n$, i.e., $i_1\equiv i_1i_2\pmod n$. Continuing in this manner, we get $i_1\equiv i_1i_2\equiv i_1i_2i_3\equiv i_1i_2i_3\ldots i_r\pmod n$. But the same holds for all $i_k$, i.e., $i_k\equiv i_1i_2i_3\ldots i_r\pmod n$. Hence $i_1\equiv i_2\equiv\cdots\equiv i_r\pmod n$, which means $i_1=i_2=\cdots=i_r$, a contradiction.


## Solution-4

Let $n=k$ be the smallest value of $n$ for which the corresponding graph has a cycle. We show that $k$ is a prime power.

If $k$ is not a prime power, it can be written as a product $k=de$ of relatively prime integers greater than $1$. Reducing all the numbers modulo $d$ yields a single vertex or a cycle in the corresponding graph on $d$ vertices, because if $a(b-1)\equiv 0\mod k$ then this equation also holds modulo $d$. But since the graph on $d$ vertices has no cycles, by the minimality of $k$, we must have that all the indices of the cycle are congruent modulo $d$. The same holds modulo $e$ and hence also modulo $k=de$. But then all the indices are equal, which is a contradiction.

Thus $k$ must be a prime power $k=p^m$. There are no edges ending at $v_k$, so $v_k$ is not contained in any cycle. All edges not starting at $v_k$ end at a vertex belonging to a non-multiple of $p$, and all edges starting at a non-multiple of $p$ must end at $v_1$. But there is no edge starting at $v_1$. Hence there is no cycle.


## Solution-5

Suppose there was a cycle $v_{i_1}\to v_{i_2}\to\cdots\to v_{i_r}\to v_{i_1}$. Let $q=p^m$ be a prime power dividing $n$. We claim that either $i_1\equiv i_2\equiv\cdots\equiv i_r\equiv 0\mod q$ or $i_1\equiv i_2\equiv\cdots\equiv i_r\equiv 1\mod q$.

Suppose that there is an $i_s$ not divisible by $q$. Then, as $i_s(i_{s+1}-1)$ is a multiple of $q$, $i_{s+1}\equiv 1\mod p$. Similarly, we conclude $i_{s+2}\equiv 1\mod p$ and so on. So none of the labels is divisible by $p$, but since $i_s(i_{s+1}-1)$ is a multiple of $q=p^m$ for all $s$, all $i_{s+1}$ are congruent to $1$ modulo $q$. This proves the claim.

Now, as all the labels are congruent modulo all the prime powers dividing $n$, they must all be equal by the Chinese remainder theorem. This is a contradiction.



# <lo-sample/> WW.IMOSHL.2009.N2

A positive integer $N$ is called *balanced*, if $N=1$ or if $N$ can be written as a product of an even number of not necessarily distinct primes. Given positive integers $a$ and $b$, consider the polynomial $P$ defined by $P(x)=(x+a)(x+b)$.

**(A)** Prove that there exist distinct positive integers $a$ and $b$ such that all the numbers $P(1), P(2), \ldots, P(50)$ are balanced.

**(B)** Prove that if $P(n)$ is balanced for all positive integers $n$, then $a=b$.

<small>

* domain:NT
* source:Peru
* questionType:A:QTY_ProveExistence
* questionType:B:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Define a function $f$ on the set of positive integers by $f(n)=0$ if $n$ is balanced and $f(n)=1$ otherwise. Clearly, $f(nm)\equiv f(n)+f(m)\pmod 2$ for all positive integers $n,m$.

**(A)** Now for each positive integer $n$ consider the binary sequence $(f(n+1),f(n+2),\ldots,f(n+50))$. As there are only $2^{50}$ different such sequences there are two different positive integers $a$ and $b$ such that

$$(f(a+1),f(a+2),\ldots,f(a+50))=(f(b+1),f(b+2),\ldots,f(b+50)).$$

But this implies that for the polynomial $P(x)=(x+a)(x+b)$ all the numbers $P(1), P(2), \ldots, P(50)$ are balanced, since for all $1\leqslant k\leqslant 50$ we have $f(P(k))\equiv f(a+k)+f(b+k)\equiv 2f(a+k)\equiv 0\pmod 2$.

**(B)** Now suppose $P(n)$ is balanced for all positive integers $n$ and $a<b$. Set $n=k(b-a)-a$ for sufficiently large $k$, such that $n$ is positive. Then $P(n)=k(k+1)(b-a)^2$, and this number can only be balanced, if $f(k)=f(k+1)$ holds. Thus, the sequence $f(k)$ must become constant for sufficiently large $k$. But this is not possible, as for every prime $p$ we have $f(p)=1$ and for every square $t^2$ we have $f(t^2)=0$.

Hence $a=b$.

### Comment

Given a positive integer $k$, a computer search for the pairs of positive integers $(a,b)$, for which $P(1),P(2),\ldots,P(k)$ are all balanced yields the following results with minimal sum $a+b$ and $a<b$:

| $k$ | $3$ | $4$ | $5$ | $10$ | $20$ |
|---|---|---|---|---|---|
| $(a,b)$ | $(2,4)$ | $(6,11)$ | $(8,14)$ | $(20,34)$ | $(1751,3121)$ |

Therefore, trying to find $a$ and $b$ in part (A) of the problem cannot be done by elementary calculations.



# <lo-sample/> WW.IMOSHL.2009.N3

Let $f$ be a non-constant function from the set of positive integers into the set of positive integers, such that $a-b$ divides $f(a)-f(b)$ for all distinct positive integers $a,b$. Prove that there exist infinitely many primes $p$ such that $p$ divides $f(c)$ for some positive integer $c$.

<small>

* domain:NT
* source:Estonia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote by $v_p(a)$ the exponent of the prime $p$ in the prime decomposition of $a$.

Assume that there are only finitely many primes $p_1,p_2,\ldots,p_m$ that divide some function value produced of $f$.

There are infinitely many positive integers $a$ such that $v_{p_i}(a)>v_{p_i}(f(1))$ for all $i=1,2,\ldots,m$, e.g. $a=(p_1p_2\ldots p_m)^\alpha$ with $\alpha$ sufficiently large. Pick any such $a$. The condition of the problem then yields $a\mid(f(a+1)-f(1))$. Assume $f(a+1)\neq f(1)$. Then we must have $v_{p_i}(f(a+1))\neq v_{p_i}(f(1))$ for at least one $i$. This yields $v_{p_i}(f(a+1)-f(1))=\min\{v_{p_i}(f(a+1)),v_{p_i}(f(1))\}\leq v_{p_1}(f(1))<v_{p_i}(a)$. But this contradicts the fact that $a\mid(f(a+1)-f(1))$.

Hence we must have $f(a+1)=f(1)$ for all such $a$.

Now, for any positive integer $b$ and all such $a$, we have $(a+1-b)\mid(f(a+1)-f(b))$, i.e., $(a+1-b)\mid(f(1)-f(b))$. Since this is true for infinitely many positive integers $a$ we must have $f(b)=f(1)$. Hence $f$ is a constant function, a contradiction. Therefore, our initial assumption was false and there are indeed infinitely many primes $p$ dividing $f(c)$ for some positive integer $c$.


## Solution-2

Assume that there are only finitely many primes $p_1,p_2,\ldots,p_m$ that divide some function value of $f$. Since $f$ is not identically $1$, we must have $m\geq 1$.

Then there exist non-negative integers $\alpha_1,\ldots,\alpha_m$ such that

$$f(1)=p_1^{\alpha_1}p_2^{\alpha_2}\ldots p_m^{\alpha_m}.$$

We can pick a positive integer $r$ such that $f(r)\neq f(1)$. Let

$$M=1+p_1^{\alpha_1+1}p_2^{\alpha_2+1}\ldots p_m^{\alpha_m+1}\cdot(f(r)+r).$$

Then for all $i\in\{1,\ldots,m\}$ we have that $p_i^{\alpha_i+1}$ divides $M-1$ and hence by the condition of the problem also $f(M)-f(1)$. This implies that $f(M)$ is divisible by $p_i^{\alpha_i}$ but not by $p_i^{\alpha_i+1}$ for all $i$ and therefore $f(M)=f(1)$.

Hence

$$\begin{aligned}
M-r &> p_1^{\alpha_1+1}p_2^{\alpha_2+1}\ldots p_m^{\alpha_m+1}\cdot(f(r)+r)-r\\
&\geq p_1^{\alpha_1+1}p_2^{\alpha_2+1}\ldots p_m^{\alpha_m+1}+(f(r)+r)-r\\
&> p_1^{\alpha_1}p_2^{\alpha_2}\ldots p_m^{\alpha_m}+f(r)\\
&\geq |f(M)-f(r)|.
\end{aligned}$$

But since $M-r$ divides $f(M)-f(r)$ this can only be true if $f(r)=f(M)=f(1)$, which contradicts the choice of $r$.

### Comment

In the case that $f$ is a polynomial with integer coefficients the result is well-known, see e.g. W. Schwarz, Einführung in die Methoden der Primzahltheorie, 1969.



# <lo-sample/> WW.IMOSHL.2009.N4

Find all positive integers $n$ such that there exists a sequence of positive integers $a_1,a_2,\ldots,a_n$ satisfying

$$a_{k+1}=\frac{a_k^2+1}{a_{k-1}+1}-1$$

for every $k$ with $2\leq k\leq n-1$.

<small>

* domain:NT
* source:PRK (Democratic People’s Republic of Korea)
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1,2,3,4$

</small>

## Solution-1

Such a sequence exists for $n=1,2,3,4$ and no other $n$. Since the existence of such a sequence for some $n$ implies the existence of such a sequence for all smaller $n$, it suffices to prove that $n=5$ is not possible and $n=4$ is possible.

Assume first that for $n=5$ there exists a sequence of positive integers $a_1,a_2,\ldots,a_5$ satisfying the conditions

$$\begin{aligned}
a_2^2+1&=(a_1+1)(a_3+1),\\
a_3^2+1&=(a_2+1)(a_4+1),\\
a_4^2+1&=(a_3+1)(a_5+1).
\end{aligned}$$

Assume $a_1$ is odd, then $a_2$ has to be odd as well and as then $a_2^2+1\equiv 2\pmod 4$, $a_3$ has to be even. But this is a contradiction, since then the even number $a_2+1$ cannot divide the odd number $a_3^2+1$.

Hence $a_1$ is even.

If $a_2$ is odd, $a_3^2+1$ is even (as a multiple of $a_2+1$) and hence $a_3$ is odd, too. Similarly we must have $a_4$ odd as well. But then $a_3^2+1$ is a product of two even numbers $(a_2+1)(a_4+1)$ and thus is divisible by $4$, which is a contradiction as for odd $a_3$ we have $a_3^2+1\equiv 2\pmod 4$.

Hence $a_2$ is even. Furthermore $a_3+1$ divides the odd number $a_2^2+1$ and so $a_3$ is even. Similarly, $a_4$ and $a_5$ are even as well.

Now set $x=a_2$ and $y=a_3$. From the given condition we get $(x+1)\mid(y^2+1)$ and $(y+1)\mid(x^2+1)$. We will prove that there is no pair of positive even numbers $(x,y)$ satisfying these two conditions, thus yielding a contradiction to the assumption.

Assume there exists a pair $(x_0,y_0)$ of positive even numbers satisfying the two conditions $(x_0+1)\mid(y_0^2+1)$ and $(y_0+1)\mid(x_0^2+1)$.

Then one has $(x_0+1)\mid(y_0^2+1+x_0^2-1)$, i.e., $(x_0+1)\mid(x_0^2+y_0^2)$, and similarly $(y_0+1)\mid(x_0^2+y_0^2)$. Any common divisor $d$ of $x_0+1$ and $y_0+1$ must hence also divide the number $(x_0^2+1)+(y_0^2+1)-(x_0^2+y_0^2)=2$. But as $x_0+1$ and $y_0+1$ are both odd, we must have $d=1$. Thus $x_0+1$ and $y_0+1$ are relatively prime and therefore there exists a positive integer $k$ such that

$$k(x+1)(y+1)=x^2+y^2$$

has the solution $(x_0,y_0)$. We will show that the latter equation has no solution $(x,y)$ in positive even numbers.

Assume there is a solution. Pick the solution $(x_1,y_1)$ with the smallest sum $x_1+y_1$ and assume $x_1\geq y_1$. Then $x_1$ is a solution to the quadratic equation

$$x^2-k(y_1+1)x+y_1^2-k(y_1+1)=0.$$

Let $x_2$ be the second solution, which by Vieta’s theorem fulfills $x_1+x_2=k(y_1+1)$ and $x_1x_2=y_1^2-k(y_1+1)$. If $x_2=0$, the second equation implies $y_1^2=k(y_1+1)$, which is impossible, as $y_1+1>1$ cannot divide the relatively prime number $y_1^2$. Therefore $x_2\neq 0$.

Also we get $(x_1+1)(x_2+1)=x_1x_2+x_1+x_2+1=y_1^2+1$ which is odd, and hence $x_2$ must be even and positive. Also we have $x_2+1=\frac{y_1^2+1}{x_1+1}\leqslant\frac{y_1^2+1}{y_1+1}\leqslant y_1\leqslant x_1$. But this means that the pair $(x',y')$ with $x'=y_1$ and $y'=x_2$ is another solution of $k(x+1)(y+1)=x^2+y^2$ in even positive numbers with $x'+y'<x_1+y_1$, a contradiction.

Therefore we must have $n\leqslant 4$.

When $n=4$, a possible example of a sequence is $a_1=4$, $a_2=33$, $a_3=217$ and $a_4=1384$.


## Solution-2

It is easy to check that for $n=4$ the sequence $a_1=4$, $a_2=33$, $a_3=217$ and $a_4=1384$ is possible.

Now assume there is a sequence with $n\geqslant 5$. Then we have in particular

$$\begin{aligned}
a_2^2+1&=(a_1+1)(a_3+1),\\
a_3^2+1&=(a_2+1)(a_4+1),\\
a_4^2+1&=(a_3+1)(a_5+1).
\end{aligned}$$

Also assume without loss of generality that among all such quintuples $(a_1,a_2,a_3,a_4,a_5)$ we have chosen one with minimal $a_1$.

One shows quickly the following fact:

If three positive integers $x,y,z$ fulfill $y^2+1=(x+1)(z+1)$ and if $y$ is even, then $x$ and $z$ are even as well and either $x<y<z$ or $z<y<x$ holds. (1)

Indeed, the first part is obvious and from $x<y$ we conclude

$$z+1=\frac{y^2+1}{x+1}\geqslant\frac{y^2+1}{y}>y,$$

and similarly in the other case.

Now, if $a_3$ was odd, then $(a_2+1)(a_4+1)=a_3^2+1\equiv 2\pmod 4$ would imply that one of $a_2$ or $a_4$ is even, this contradicts $(1)$. Thus $a_3$ and hence also $a_1,a_2,a_4$ and $a_5$ are even. According to $(1)$, one has $a_1<a_2<a_3<a_4<a_5$ or $a_1>a_2>a_3>a_4>a_5$ but due to the minimality of $a_1$ the first series of inequalities must hold.

Consider the identity

$$(a_3+1)(a_1+a_3)=a_3^2-1+(a_1+1)(a_3+1)=a_2^2+a_3^2=a_2^2-1+(a_2+1)(a_4+1)=(a_2+1)(a_2+a_4).$$

Any common divisor of the two odd numbers $a_2+1$ and $a_3+1$ must also divide $(a_2+1)(a_4+1)-(a_3+1)(a_3-1)=2$, so these numbers are relatively prime. Hence the last identity shows that $a_1+a_3$ must be a multiple of $a_2+1$, i.e. there is an integer $k$ such that

$$a_1+a_3=k(a_2+1). \tag{2}$$

Now set $a_0=k(a_1+1)-a_2$. This is an integer and we have

$$\begin{aligned}
(a_0+1)(a_2+1)&=k(a_1+1)(a_2+1)-(a_2-1)(a_2+1)\\
&=(a_1+1)(a_1+a_3)-(a_1+1)(a_3+1)+2\\
&=(a_1+1)(a_1-1)+2=a_1^2+1.
\end{aligned}$$

Thus $a_0 \geqslant 0$. If $a_0 > 0$, then by (1) we would have $a_0 < a_1 < a_2$ and then the quintuple $(a_0,a_1,a_2,a_3,a_4)$ would contradict the minimality of $a_1$.

Hence $a_0 = 0$, implying $a_2 = a_1^2$. But also $a_2 = k(a_1 + 1)$, which finally contradicts the fact that $a_1 + 1 > 1$ is relatively prime to $a_1^2$ and thus cannot be a divisor of this number.

Hence $n \geqslant 5$ is not possible.

### Comment 1

Finding the example for $n = 4$ is not trivial and requires a tedious calculation, but it can be reduced to checking a few cases. The equations $(a_1 + 1)(a_3 + 1) = a_2^2 + 1$ and $(a_2 + 1)(a_4 + 1) = a_3^2 + 1$ imply, as seen in the proof, that $a_1$ is even and $a_2,a_3,a_4$ are odd. The case $a_1 = 2$ yields $a_2^2 \equiv -1 \pmod 3$ which is impossible. Hence $a_1 = 4$ is the smallest possibility. In this case $a_2^2 \equiv -1 \pmod 5$ and $a_2$ is odd, which implies $a_2 \equiv 3$ or $a_2 \equiv 7 \pmod {10}$. Hence we have to start checking $a_2 = 7,13,17,23,27,33$ and in the last case we succeed.

### Comment 2

The choice of $a_0 = k(a_1 + 1) - a_2$ in the second solution appears more natural if one considers that by the previous calculations one has $a_1 = k(a_2+1)-a_3$ and $a_2 = k(a_3+1)-a_4$.

Alternatively, one can solve the equation (2) for $a_3$ and use $a_2^2 + 1 = (a_1 + 1)(a_3 + 1)$ to get $a_2^2 - k(a_1 + 1)a_2 + a_1^2 - k(a_1 + 1) = 0$. Now $a_0$ is the second solution to this quadratic equation in $a_2$ (Vieta jumping).



# <lo-sample/> WW.IMOSHL.2009.N5

Let $P(x)$ be a non-constant polynomial with integer coefficients. Prove that there is no function $T$ from the set of integers into the set of integers such that the number of integers $x$ with $T^n(x)=x$ is equal to $P(n)$ for every $n\geq 1$, where $T^n$ denotes the $n$-fold application of $T$.

<small>

* domain:NT
* source:Hungary
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume there is a polynomial $P$ of degree at least $1$ with the desired property for a given function $T$. Let $A(n)$ denote the set of all $x\in\mathbb Z$ such that $T^n(x)=x$ and let $B(n)$ denote the set of all $x\in\mathbb Z$ for which $T^n(x)=x$ and $T^k(x)\ne x$ for all $1\leq k<n$. Both sets are finite under the assumption made. For each $x\in A(n)$ there is a smallest $k\geq 1$ such that $T^k(x)=x$, i.e., $x\in B(k)$. Let $d=\gcd(k,n)$. There are positive integers $r,s$ such that $rk-sn=d$ and hence $x=T^{rk}(x)=T^{sn+d}(x)=T^d(T^{sn}(x))=T^d(x)$. The minimality of $k$ implies $d=k$, i.e., $k\mid n$. On the other hand one clearly has $B(k)\subset A(n)$ if $k\mid n$ and thus we have $A(n)=\bigcup_{d\mid n}B(d)$ as a disjoint union and hence

$$|A(n)|=\sum_{d\mid n}|B(d)|.$$

Furthermore, for every $x\in B(n)$ the elements $x,T^1(x),T^2(x),\ldots,T^{n-1}(x)$ are $n$ distinct elements of $B(n)$. The fact that they are in $A(n)$ is obvious. If for some $k<n$ and some $0\leq i<n$ we had $T^k(T^i(x))=T^i(x)$, i.e. $T^{k+i}(x)=T^i(x)$, that would imply $x=T^n(x)=T^{n-i}(T^i(x))=T^{n-i}(T^{k+i}(x))=T^k(T^n(x))=T^k(x)$ contradicting the minimality of $n$. Thus $T^i(x)\in B(n)$ and $T^i(x)\ne T^j(x)$ for $0\leq i<j\leq n-1$.

So indeed, $T$ permutes the elements of $B(n)$ in (disjoint) cycles of length $n$ and in particular one has $n\bigm||B(n)|$.

Now let $P(x)=\sum_{i=0}^k a_i x^i$, $a_i\in\mathbb Z$, $k\geq 1$, $a_k\ne 0$ and suppose that $|A(n)|=P(n)$ for all $n\geq 1$. Let $p$ be any prime. Then

$$p^2\bigm||B(p^2)|=|A(p^2)|-|A(p)|=a_1(p^2-p)+a_2(p^4-p^2)+\ldots$$

Hence $p\mid a_1$ and since this is true for all primes we must have $a_1=0$.

Now consider any two different primes $p$ and $q$. Since $a_1=0$ we have that

$$|A(p^2q)|-|A(pq)|=a_2(p^4q^2-p^2q^2)+a_3(p^6q^3-p^3q^3)+\ldots$$

is a multiple of $p^2q$. But we also have

$$p^2q\bigm||B(p^2q)|=|A(p^2q)|-|A(pq)|-|B(p^2)|.$$

This implies

$$p^2q\bigm||B(p^2)|=|A(p^2)|-|A(p)|=a_2(p^4-p^2)+a_3(p^6-p^3)+\cdots+a_k(p^{2k}-p^k).$$

Since this is true for every prime $q$ we must have $a_2(p^4-p^2)+a_3(p^6-p^3)+\cdots+a_k(p^{2k}-p^k)=0$ for every prime $p$. Since this expression is a polynomial in $p$ of degree $2k$ (because $a_k\ne 0$) this is a contradiction, as such a polynomial can have at most $2k$ zeros.

### Comment

The last contradiction can also be reached via

$$a_k=\lim_{p\to\infty}\frac{1}{p^{2k}}\left(a_2(p^4-p^2)+a_3(p^6-p^3)+\cdots+a_k(p^{2k}-p^k)\right)=0.$$


## Solution-2

As in the first solution define $A(n)$ and $B(n)$ and assume that a polynomial $P$ with the required property exists. This again implies that $|A(n)|$ and $|B(n)|$ is finite for all positive integers $n$ and that

$$P(n)=|A(n)|=\sum_{d\mid n}|B(d)| \qquad \text{and} \qquad n\bigm||B(n)|.$$

Now, for any two distinct primes $p$ and $q$, we have

$$P(0)\equiv P(pq)\equiv |B(1)|+|B(p)|+|B(q)|+|B(pq)|\equiv |B(1)|+|B(p)|\pmod q.$$

Thus, for any fixed $p$, the expression $P(0)-|B(1)|-|B(p)|$ is divisible by arbitrarily large primes $q$ which means that $P(0)=|B(1)|+|B(p)|=P(p)$ for any prime $p$. This implies that the polynomial $P$ is constant, a contradiction.



# <lo-sample/> WW.IMOSHL.2009.N6

Let $k$ be a positive integer. Show that if there exists a sequence $a_0,a_1,\ldots$ of integers satisfying the condition

$$a_n=\frac{a_{n-1}+n^k}{n}\quad\text{for all }n\geq 1,$$

then $k-2$ is divisible by $3$.

<small>

* domain:NT
* source:Turkey
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Part A.* For each positive integer $k$, there exists a polynomial $P_k$ of degree $k-1$ with integer coefficients, i.e., $P_k\in\mathbb Z[x]$, and an integer $q_k$ such that the polynomial identity

$$xP_k(x)=x^k+P_k(x-1)+q_k \tag{$I_k$}$$

is satisfied. To prove this, for fixed $k$ we write

$$P_k(x)=b_{k-1}x^{k-1}+\cdots+b_1x+b_0$$

and determine the coefficients $b_{k-1},b_{k-2},\ldots,b_0$ and the number $q_k$ successively. Obviously, we have $b_{k-1}=1$. For $m=k-1,k-2,\ldots,1$, comparing the coefficients of $x^m$ in the identity $(I_k)$ results in an expression of $b_{m-1}$ as an integer linear combination of $b_{k-1},\ldots,b_m$, and finally $q_k=-P_k(-1)$.

*Part B.* Let $k$ be a positive integer, and let $a_0,a_1,\ldots$ be a sequence of real numbers satisfying the recursion given in the problem. This recursion can be written as

$$a_n-P_k(n)=\frac{a_{n-1}-P_k(n-1)}{n}-\frac{q_k}{n}\quad\text{for all }n\geq 1,$$

which by induction gives

$$a_n-P_k(n)=\frac{a_0-P_k(0)}{n!}-q_k\sum_{i=0}^{n-1}\frac{i!}{n!}\quad\text{for all }n\geq 1.$$

Therefore, the numbers $a_n$ are integers for all $n\geq 1$ only if

$$a_0=P_k(0)\quad\text{and}\quad q_k=0.$$

*Part C.* Multiplying the identity $(I_k)$ by $x^2+x$ and subtracting the identities $(I_{k+1})$, $(I_{k+2})$ and $q_kx^2=q_kx^2$ therefrom, we obtain

$$xT_k(x)=T_k(x-1)+2x\bigl(P_k(x-1)+q_k\bigr)-(q_{k+2}+q_{k+1}+q_k),$$

where the polynomials $T_k\in\mathbb Z[x]$ are defined by $T_k(x)=(x^2+x)P_k(x)-P_{k+1}(x)-P_{k+2}(x)-q_kx$. Thus

$$xT_k(x)\equiv T_k(x-1)+q_{k+2}+q_{k+1}+q_k\pmod 2,\quad k=1,2,\ldots$$

Comparing the degrees, we easily see that this is only possible if $T_k$ is the zero polynomial modulo $2$, and

$$q_{k+2}\equiv q_{k+1}+q_k\pmod 2\quad\text{for }k=1,2,\ldots$$

Since $q_1=-1$ and $q_2=0$, these congruences finish the proof.


## Solution-2

*Part A and B.* Let $k$ be a positive integer, and suppose there is a sequence $a_0,a_1,\ldots$ as required. We prove: There exists a polynomial $P\in\mathbb Z[x]$, i.e., with integer coefficients, such that $a_n=P(n)$, $n=0,1,\ldots$, and $xP(x)=x^k+P(x-1)$.  
To prove this, we write $P(x)=b_{k-1}x^{k-1}+\cdots+b_1x+b_0$ and determine the coefficients $b_{k-1},b_{k-2},\ldots,b_0$ successively such that

$$xP(x)-x^k-P(x-1)=q,$$

where $q=q_k$ is an integer. Comparing the coefficients of $x^m$ results in an expression of $b_{m-1}$ as an integer linear combination of $b_{k-1},\ldots,b_m$.  
Defining $c_n=a_n-P(n)$, we get

$$\begin{aligned}
P(n)+c_n&=\frac{P(n-1)+c_{n-1}+n^k}{n},\quad\text{i.e.,}\\
q+nc_n&=c_{n-1},
\end{aligned}$$

hence

$$c_n=\frac{c_0}{n!}-q\cdot\frac{0!+1!+\cdots+(n-1)!}{n!}.$$

We conclude $\lim_{n\to\infty}c_n=0$, which, using $c_n\in\mathbb Z$, implies $c_n=0$ for sufficiently large $n$. Therefore, we get $q=0$ and $c_n=0$, $n=0,1,\ldots$.

*Part C.* Suppose that $q=q_k=0$, i.e. $xP(x)=x^k+P(x-1)$. To consider this identity for arguments $x\in\mathbb F_4$, we write $\mathbb F_4=\{0,1,\alpha,\alpha+1\}$. Then we get

$$\begin{aligned}
\alpha P_k(\alpha)&=\alpha^k+P_k(\alpha+1)\quad\text{and}\\
(\alpha+1)P_k(\alpha+1)&=(\alpha+1)^k+P_k(\alpha),
\end{aligned}$$

hence

$$\begin{aligned}
P_k(\alpha)&=1\cdot P_k(\alpha)=(\alpha+1)\alpha P_k(\alpha)\\
&=(\alpha+1)P_k(\alpha+1)+(\alpha+1)\alpha^k\\
&=P_k(\alpha)+(\alpha+1)^k+(\alpha+1)\alpha^k.
\end{aligned}$$

Now, $(\alpha+1)^{k-1}=\alpha^k$ implies $k\equiv 2\pmod 3$.

### Comment 1

For $k=2$, the sequence given by $a_n=n+1$, $n=0,1,\ldots$, satisfies the conditions of the problem.

### Comment 2

The first few polynomials $P_k$ and integers $q_k$ are

$$\begin{aligned}
P_1(x)&=1,\quad q_1=-1,\\
P_2(x)&=x+1,\quad q_2=0,\\
P_3(x)&=x^2+x-1,\quad q_3=1,\\
P_4(x)&=x^3+x^2-2x-1,\quad q_4=-1,\\
P_5(x)&=x^4+x^3-3x^2+5,\quad q_5=-2,\\
P_6(x)&=x^5+x^4-4x^3+2x^2+10x-5,\quad q_6=9,\\
q_7&=-9,\quad q_8=-50,\quad q_9=267,\quad q_{10}=-413,\quad q_{11}=-2180.
\end{aligned}$$

A lookup in the On-Line Encyclopedia of Integer Sequences (A000587) reveals that the sequence $q_1,-q_2,q_3,-q_4,q_5,\ldots$ is known as Uppuluri-Carpenter numbers. The result that $q_k=0$ implies $k\equiv 2\mod 3$ is contained in  
Murty, Summer: On the $p$-adic series $\sum_{n=0}^{\infty}n^k\cdot n!$. CRM Proc. and Lecture Notes 36, 2004. As shown by Alexander (Non-Vanishing of Uppuluri-Carpenter Numbers, Preprint 2006), Uppuluri-Carpenter numbers are zero at most twice.

### Comment 3

The numbers $q_k$ can be written in terms of the Stirling numbers of the second kind. To show this, we fix the notation such that

$$\begin{aligned}
x^k={}&S_{k-1,k-1}x(x-1)\cdots(x-k+1)\\
&+S_{k-1,k-2}x(x-1)\cdots(x-k+2)\\
&+\cdots+S_{k-1,0}x,
\end{aligned}\tag{*}$$

e.g., $S_{2,2}=1$, $S_{2,1}=3$, $S_{2,0}=1$, and we define

$$\Omega_k=S_{k-1,k-1}-S_{k-1,k-2}+-\cdots\ .$$

Replacing $x$ by $-x$ in $(*)$ results in

$$\begin{aligned}
x^k={}&S_{k-1,k-1}x(x+1)\cdots(x+k-1)\\
&-S_{k-1,k-2}x(x+1)\cdots(x+k-2)\\
&+-\cdots\pm S_{k-1,0}x.
\end{aligned}$$

Defining

$$\begin{aligned}
P(x)={}&S_{k-1,k-1}(x+1)\cdots(x+k-1)\\
&+(S_{k-1,k-1}-S_{k-1,k-2})(x+1)\cdots(x+k-2)\\
&+(S_{k-1,k-1}-S_{k-1,k-2}+S_{k-1,k-3})(x+1)\cdots(x+k-3)\\
&+\cdots+\Omega_k,
\end{aligned}$$

we obtain

$$\begin{aligned}
xP(x)-P(x-1)={}&S_{k-1,k-1}x(x+1)\cdots(x+k-1)\\
&-S_{k-1,k-2}x(x+1)\cdots(x+k-2)\\
&+-\cdots\pm S_{k-1,0}x-\Omega_k\\
={}&x^k-\Omega_k,
\end{aligned}$$

hence $q_k=-\Omega_k$.



# <lo-sample/> WW.IMOSHL.2009.N7

Let $a$ and $b$ be distinct integers greater than $1$. Prove that there exists a positive integer $n$ such that $(a^n-1)(b^n-1)$ is not a perfect square.

<small>

* domain:NT
* source:Mongolia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

At first we notice that

$$\begin{aligned}
(1-\alpha)^{\frac12}(1-\beta)^{\frac12}
&=\left(1-\tfrac12\cdot\alpha-\tfrac18\cdot\alpha^2-\cdots\right)
\left(1-\tfrac12\cdot\beta-\tfrac18\cdot\beta^2-\cdots\right)\\
&=\sum_{k,\ell\geqslant 0}c_{k,\ell}\cdot\alpha^k\beta^\ell
\quad\text{for all }\alpha,\beta\in(0,1),
\end{aligned}\tag{1}$$

where $c_{0,0}=1$ and $c_{k,\ell}$ are certain coefficients.

For an indirect proof, we suppose that $x_n=\sqrt{(a^n-1)(b^n-1)}\in\mathbb Z$ for all positive integers $n$. Replacing $a$ by $a^2$ and $b$ by $b^2$ if necessary, we may assume that $a$ and $b$ are perfect squares, hence $\sqrt{ab}$ is an integer.

At first we shall assume that $a^\mu\ne b^\nu$ for all positive integers $\mu,\nu$. We have

$$x_n=(\sqrt{ab})^n\left(1-\frac1{a^n}\right)^{\frac12}\left(1-\frac1{b^n}\right)^{\frac12}=\sum_{k,\ell\geqslant 0}c_{k,\ell}\left(\frac{\sqrt{ab}}{a^kb^\ell}\right)^n.\tag{2}$$

Choosing $k_0$ and $\ell_0$ such that $a^{k_0}>\sqrt{ab}$, $b^{\ell_0}>\sqrt{ab}$, we define the polynomial

$$P(x)=\prod_{k=0,\ell=0}^{k_0-1,\ell_0-1}(a^kb^\ell x-\sqrt{ab})=:\sum_{i=0}^{k_0\cdot\ell_0}d_ix^i$$

with integer coefficients $d_i$. By our assumption, the zeros

$$\frac{\sqrt{ab}}{a^kb^\ell},\quad k=0,\ldots,k_0-1,\quad \ell=0,\ldots,\ell_0-1,$$

of $P$ are pairwise distinct.

Furthermore, we consider the integer sequence

$$y_n=\sum_{i=0}^{k_0\cdot\ell_0}d_ix_{n+i},\quad n=1,2,\ldots\tag{3}$$

By the theory of linear recursions, we obtain

$$y_n=\sum_{\substack{k,\ell\geqslant 0\\k\geqslant k_0\ \text{or}\ \ell\geqslant\ell_0}}e_{k,\ell}\left(\frac{\sqrt{ab}}{a^kb^\ell}\right)^n,\quad n=1,2,\ldots,\tag{4}$$

with real numbers $e_{k,\ell}$. We have

$$|y_n|\leqslant\sum_{\substack{k,\ell\geqslant 0\\k\geqslant k_0\ \text{or}\ \ell\geqslant\ell_0}}|e_{k,\ell}|\left(\frac{\sqrt{ab}}{a^kb^\ell}\right)^n=:M_n.$$

Because the series in $(4)$ is obtained by a finite linear combination of the absolutely convergent series $(1)$, we conclude that in particular $M_1<\infty$. Since

$$\frac{\sqrt{ab}}{a^kb^\ell}\leqslant\lambda:=\max\left\{\frac{\sqrt{ab}}{a^{k_0}},\frac{\sqrt{ab}}{b^{\ell_0}}\right\}\quad\text{for all }k,\ell\geqslant 0\text{ such that }k\geqslant k_0\text{ or }\ell\geqslant\ell_0,$$

we get the estimates $M_{n+1}\leqslant\lambda M_n$, $n=1,2,\ldots$. Our choice of $k_0$ and $\ell_0$ ensures $\lambda<1$, which implies $M_n\to 0$ and consequently $y_n\to 0$ as $n\to\infty$. It follows that $y_n=0$ for all sufficiently large $n$.

So, equation $(3)$ reduces to $\sum_{i=0}^{k_0\cdot\ell_0}d_i x_{n+i}=0$.

Using the theory of linear recursions again, for sufficiently large $n$ we have

$$x_n=\sum_{k=0,\ell=0}^{k_0-1,\ell_0-1}f_{k,\ell}\left(\frac{\sqrt{ab}}{a^kb^\ell}\right)^n$$

for certain real numbers $f_{k,\ell}$.

Comparing with $(2)$, we see that $f_{k,\ell}=c_{k,\ell}$ for all $k,\ell\geqslant 0$ with $k<k_0$, $\ell<\ell_0$, and $c_{k,\ell}=0$ if $k\geqslant k_0$ or $\ell\geqslant\ell_0$, since we assumed that $a^\mu\neq b^\nu$ for all positive integers $\mu,\nu$.

In view of $(1)$, this means

$$(1-\alpha)^{\frac12}(1-\beta)^{\frac12}=\sum_{k=0,\ell=0}^{k_0-1,\ell_0-1}c_{k,\ell}\cdot\alpha^k\beta^\ell \tag{5}$$

for all real numbers $\alpha,\beta\in(0,1)$. We choose $k^*<k_0$ maximal such that there is some $i$ with $c_{k^*,i}\neq 0$. Squaring $(5)$ and comparing coefficients of $\alpha^{2k^*}\beta^{2i^*}$, where $i^*$ is maximal with $c_{k^*,i^*}\neq 0$, we see that $k^*=0$. This means that the right hand side of $(5)$ is independent of $\alpha$, which is clearly impossible.

We are left with the case that $a^\mu=b^\nu$ for some positive integers $\mu$ and $\nu$. We may assume that $\mu$ and $\nu$ are relatively prime. Then there is some positive integer $c$ such that $a=c^\nu$ and $b=c^\mu$. Now starting with the expansion $(2)$, i. e.,

$$x_n=\sum_{j\geqslant 0}g_j\left(\frac{\sqrt{c^{\mu+\nu}}}{c^j}\right)^n$$

for certain coefficients $g_j$, and repeating the arguments above, we see that $g_j=0$ for sufficiently large $j$, say $j>j_0$. But this means that

$$(1-x^\mu)^{\frac12}(1-x^\nu)^{\frac12}=\sum_{j=0}^{j_0}g_jx^j$$

for all real numbers $x\in(0,1)$. Squaring, we see that

$$(1-x^\mu)(1-x^\nu)$$

is the square of a polynomial in $x$. In particular, all its zeros are of order at least $2$, which implies $\mu=\nu$ by looking at roots of unity. So we obtain $\mu=\nu=1$, i. e., $a=b$, a contradiction.


## Solution-2

We set $a^2=A$, $b^2=B$, and $z_n=\sqrt{(A^n-1)(B^n-1)}$. Let us assume that $z_n$ is an integer for $n=1,2,\ldots$ Without loss of generality, we may suppose that $b<a$. We determine an integer $k\geqslant 2$ such that $b^{k-1}\leqslant a<b^k$, and define a sequence $\gamma_1,\gamma_2,\ldots$ of rational numbers such that

$$2\gamma_1=1 \qquad\text{and}\qquad 2\gamma_{n+1}=\sum_{i=1}^{n}\gamma_i\gamma_{n-i}\quad\text{for }n=1,2,\ldots$$

It could easily be shown that $\gamma_n=\frac{1\cdot 1\cdot 3\cdots(2n-3)}{2\cdot 4\cdot 6\cdots 2n}$, for instance by reading Vandermondes convolution as an equation between polynomials, but we shall have no use for this fact.

Using Landaus $O$–Notation in the usual way, we have

$$\begin{aligned}
&\left\{(ab)^n-\gamma_1\left(\frac ab\right)^n-\gamma_2\left(\frac a{b^3}\right)^n-\cdots-\gamma_k\left(\frac a{b^{2k-1}}\right)^n+O\left(\frac ba\right)^n\right\}^2\\
&=A^nB^n-2\gamma_1A^n-\sum_{i=2}^{k}\left(2\gamma_i-\sum_{j=1}^{i-1}\gamma_j\gamma_{i-j}\right)\left(\frac A{B^{i-1}}\right)^n+O\left(\frac A{B^k}\right)^n+O(B^n)\\
&=A^nB^n-A^n+O(B^n),
\end{aligned}$$

whence

$$z_n=(ab)^n-\gamma_1\left(\frac ab\right)^n-\gamma_2\left(\frac a{b^3}\right)^n-\cdots-\gamma_k\left(\frac a{b^{2k-1}}\right)^n+O\left(\frac ba\right)^n.$$

Now choose rational numbers $r_1,r_2,\ldots,r_{k+1}$ such that

$$(x-ab)\cdot\left(x-\frac ab\right)\ldots\left(x-\frac a{b^{2k-1}}\right)=x^{k+1}-r_1x^k+-\cdots\pm r_{k+1},$$

and then a natural number $M$ for which $Mr_1,Mr_2,\ldots Mr_{k+1}$ are integers. For known reasons,

$$M(z_{n+k+1}-r_1z_{n+k}+-\cdots\pm r_{k+1}z_n)=O\left(\frac ba\right)^n$$

for all $n\in\mathbb N$ and thus there is a natural number $N$ which is so large, that

$$z_{n+k+1}=r_1z_{n+k}-r_2z_{n+k-1}+-\cdots\mp r_{k+1}z_n$$

holds for all $n\geqslant N$. Now the theory of linear recursions reveals that there are some rational numbers $\delta_0,\delta_1,\delta_2,\ldots,\delta_k$ such that

$$z_n=\delta_0(ab)^n-\delta_1\left(\frac ab\right)^n-\delta_2\left(\frac a{b^3}\right)^n-\cdots-\delta_k\left(\frac a{b^{2k-1}}\right)^n$$

for sufficiently large $n$, where $\delta_0>0$ as $z_n>0$. As before, one obtains

$$\begin{aligned}
A^nB^n-A^n-B^n+1&=z_n^2\\
&=\left\{\delta_0(ab)^n-\delta_1\left(\frac ab\right)^n-\delta_2\left(\frac a{b^3}\right)^n-\cdots-\delta_k\left(\frac a{b^{2k-1}}\right)^n\right\}^2\\
&=\delta_0^2A^nB^n-2\delta_0\delta_1A^n-\sum_{i=2}^{i=k}\left(2\delta_0\delta_i-\sum_{j=1}^{j=i-1}\delta_j\delta_{i-j}\right)\left(\frac A{B^{i-1}}\right)^n+O\left(\frac A{B^k}\right)^n.
\end{aligned}$$

Easy asymptotic calculations yield $\delta_0=1$, $\delta_1=\frac12$, $\delta_i=\frac12\sum_{j=1}^{j=i-1}\delta_j\delta_{i-j}$ for $i=2,3,\ldots,k-2$, and then $a=b^{k-1}$. It follows that $k>2$ and there is some $P\in\mathbb Q[X]$ for which $(X-1)(X^{k-1}-1)=P(X)^2$. But this cannot occur, for instance as $X^{k-1}-1$ has no double zeros. Thus our assumption that $z_n$ was an integer for $n=1,2,\ldots$ turned out to be wrong, which solves the problem.

**Original formulation of the problem.** $a,b$ are positive integers such that $a\cdot b$ is not a square of an integer. Prove that there exists a (infinitely many) positive integer $n$ such that $(a^n-1)(b^n-1)$ is not a square of an integer.


## Solution-3

*Lemma.* Let $c$ be a positive integer, which is not a perfect square. Then there exists an odd prime $p$ such that $c$ is not a quadratic residue modulo $p$.

*Proof.* Denoting the square-free part of $c$ by $c'$, we have the equality $\left(\frac{c'}{p}\right)=\left(\frac{c}{p}\right)$ of the corresponding Legendre symbols. Suppose that $c'=q_1\cdots q_m$, where $q_1<\cdots<q_m$ are primes. Then we have

$$\left(\frac{c'}{p}\right)=\left(\frac{q_1}{p}\right)\cdots\left(\frac{q_m}{p}\right).$$

*Case 1.* Let $q_1$ be odd. We choose a quadratic nonresidue $r_1$ modulo $q_1$ and quadratic residues $r_i$ modulo $q_i$ for $i=2,\ldots,m$. By the Chinese remainder theorem and the Dirichlet theorem, there exists a (infinitely many) prime $p$ such that

$$\begin{aligned}
p&\equiv r_1\pmod{q_1},\\
p&\equiv r_2\pmod{q_2},\\
\vdots&\qquad\vdots\\
p&\equiv r_m\pmod{q_m},\\
p&\equiv 1\pmod 4.
\end{aligned}$$

By our choice of the residues, we obtain

$$\left(\frac{p}{q_i}\right)=\left(\frac{r_i}{q_i}\right)=
\begin{cases}
-1,&i=1,\\
1,&i=2,\ldots,m.
\end{cases}$$

The congruence $p\equiv 1\pmod 4$ implies that $\left(\frac{q_i}{p}\right)=\left(\frac{p}{q_i}\right)$, $i=1,\ldots,m$, by the law of quadratic reciprocity. Thus

$$\left(\frac{c'}{p}\right)=\left(\frac{q_1}{p}\right)\cdots\left(\frac{q_m}{p}\right)=-1.$$

*Case 2.* Suppose $q_1=2$. We choose quadratic residues $r_i$ modulo $q_i$ for $i=2,\ldots,m$. Again, by the Chinese remainder theorem and the Dirichlet theorem, there exists a prime $p$ such that

$$\begin{aligned}
p&\equiv r_2\pmod{q_2},\\
\vdots&\qquad\vdots\\
p&\equiv r_m\pmod{q_m},\\
p&\equiv 5\pmod 8.
\end{aligned}$$

By the choice of the residues, we obtain $\left(\frac{p}{q_i}\right)=\left(\frac{r_i}{q_i}\right)=1$ for $i=2,\ldots,m$. Since $p\equiv 1\pmod 4$ we have $\left(\frac{q_i}{p}\right)=\left(\frac{p}{q_i}\right)$, $i=2,\ldots,m$, by the law of quadratic reciprocity. The congruence $p\equiv 5\pmod 8$ implies that $\left(\frac{2}{p}\right)=-1$. Thus

$$\left(\frac{c'}{p}\right)=\left(\frac{2}{p}\right)\left(\frac{q_2}{p}\right)\cdots\left(\frac{q_m}{p}\right)=-1,$$

and the lemma is proved.

Applying the lemma for $c=a\cdot b$, we find an odd prime $p$ such that

$$\left(\frac{ab}{p}\right)=\left(\frac{a}{p}\right)\cdot\left(\frac{b}{p}\right)=-1.$$

This implies either

$$a^{\frac{p-1}{2}}\equiv 1\pmod p,\quad b^{\frac{p-1}{2}}\equiv -1\pmod p,\qquad\text{or}\qquad a^{\frac{p-1}{2}}\equiv -1\pmod p,\quad b^{\frac{p-1}{2}}\equiv 1\pmod p.$$

Without loss of generality, suppose that $a^{\frac{p-1}{2}}\equiv 1\pmod p$ and $b^{\frac{p-1}{2}}\equiv -1\pmod p$. The second congruence implies that $b^{\frac{p-1}{2}}-1$ is not divisible by $p$. Hence, if the exponent $\nu_p(a^{\frac{p-1}{2}}-1)$ of $p$ in the prime decomposition of $(a^{\frac{p-1}{2}}-1)$ is odd, then $(a^{\frac{p-1}{2}}-1)(b^{\frac{p-1}{2}}-1)$ is not a perfect square. If $\nu_p(a^{\frac{p-1}{2}}-1)$ is even, then $\nu_p(a^{\frac{p-1}{2}p}-1)$ is odd by the well-known power lifting property

$$\nu_p\left(a^{\frac{p-1}{2}p}-1\right)=\nu_p\left(a^{\frac{p-1}{2}}-1\right)+1.$$

In this case, $(a^{\frac{p-1}{2}p}-1)(b^{\frac{p-1}{2}p}-1)$ is not a perfect square.

### Comment 1

In $1998$, the following problem appeared in Crux Mathematicorum:

*Problem 2344.* Find all positive integers $N$ that are quadratic residues modulo all primes greater than $N$.

The published solution (Crux Mathematicorum, $25(1999)4$) is the same as the proof of the lemma given above, see also `http://www.mathlinks.ro/viewtopic.php?t=150495`.

### Comment 2

There is also an elementary proof of the lemma. We cite Theorem $3$ of Chapter $5$ and its proof from the book  
Ireland, Rosen: A Classical Introduction to Modern Number Theory, Springer $1982$.

*Theorem.* Let $a$ be a nonsquare integer. Then there are infinitely many primes $p$ for which $a$ is a quadratic nonresidue.

*Proof.* It is easily seen that we may assume that $a$ is square-free. Let $a=2^e q_1q_2\cdots q_n$, where $q_i$ are distinct odd primes and $e=0$ or $1$. The case $a=2$ has to be dealt with separately. We shall assume to begin with that $n\geq 1$, i.e., that $a$ is divisible by an odd prime.

Let $\ell_1,\ell_2,\ldots,\ell_k$ be a finite set of odd primes not including any $q_i$. Let $s$ be any quadratic nonresidue $\bmod q_n$, and find a simultaneous solution to the congruences

$$\begin{aligned}
x&\equiv 1\pmod{\ell_i},\quad i=1,\ldots,k,\\
x&\equiv 1\pmod 8,\\
x&\equiv 1\pmod{q_i},\quad i=1,\ldots,n-1,\\
x&\equiv s\pmod{q_n}.
\end{aligned}$$

Call the solution $b$. $b$ is odd. Suppose that $b=p_1p_2\cdots p_m$ is its prime decomposition. Since $b\equiv 1\pmod 8$ we have $\left(\frac{2}{b}\right)=1$ and $\left(\frac{q_i}{b}\right)=\left(\frac{b}{q_i}\right)$ by a result on Jacobi symbols. Thus

$$\left(\frac{a}{b}\right)=\left(\frac{2}{b}\right)^e\left(\frac{q_1}{b}\right)\cdots\left(\frac{q_{n-1}}{b}\right)\left(\frac{q_n}{b}\right)=\left(\frac{b}{q_1}\right)\cdots\left(\frac{b}{q_{n-1}}\right)\left(\frac{b}{q_n}\right)=\left(\frac{1}{q_1}\right)\cdots\left(\frac{1}{q_{n-1}}\right)\left(\frac{s}{q_n}\right)=-1.$$

On the other hand, by the definition of $\left(\frac{a}{b}\right)$, we have $\left(\frac{a}{b}\right)=\left(\frac{a}{p_1}\right)\left(\frac{a}{p_2}\right)\cdots\left(\frac{a}{p_m}\right)$. It follows that $\left(\frac{a}{p_i}\right)=-1$ for some $i$.

Notice that $\ell_j$ does not divide $b$. Thus $p_i\notin\{\ell_1,\ell_2,\ldots,\ell_k\}$.

To summarize, if $a$ is a nonsquare, divisible by an odd prime, we have found a prime $p$, outside of a given finite set of primes $\{2,\ell_1,\ell_2,\ldots,\ell_k\}$, such that $\left(\frac{a}{p}\right)=-1$. This proves the theorem in this case.

It remains to consider the case $a=2$. Let $\ell_1,\ell_2,\ldots,\ell_k$ be a finite set of primes, excluding $3$, for which $\left(\frac{2}{\ell_i}\right)=-1$. Let $b=8\ell_1\ell_2\cdots\ell_k+3$. $b$ is not divisible by $3$ or any $\ell_i$. Since $b\equiv 3\pmod 8$ we have $\left(\frac{2}{b}\right)=(-1)^{\frac{b^2-1}{8}}=-1$. Suppose that $b=p_1p_2\cdots p_m$ is the prime decomposition of $b$. Then, as before, we see that $\left(\frac{2}{p_i}\right)=-1$ for some $i$. $p_i\notin\{3,\ell_1,\ell_2,\ldots,\ell_k\}$. This proves the theorem for $a=2$.

This proof has also been posted to mathlinks, see http://www.mathlinks.ro/viewtopic.php?t=150495 again.
