# <lo-sample/> WW.BW.2011.A1

The real numbers $x_1,\ldots,x_{2011}$ satisfy

$$x_1+x_2=2x'_1,\quad x_2+x_3=2x'_2,\quad \ldots,\quad x_{2011}+x_1=2x'_{2011}$$

where $x'_1,x'_2,\ldots,x'_{2011}$ is a permutation of $x_1,x_2,\ldots,x_{2011}$. Prove $x_1=x_2=\cdots=x_{2011}$.

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For convenience we call $x_{2011}$ also $x_0$. Let $k$ be the largest of the numbers $x_1,\ldots,x_{2011}$, and consider an equation $x_{n-1}+x_n=2k$, where $1\leq n\leq 2011$. Hence we get $2\max(x_{n-1},x_n)\geq x_{n-1}+x_n=2k$, so either $x_{n-1}$ or $x_n$, say $x_{n-1}$, satisfies $x_{n-1}\geq k$. Since also $x_{n-1}\leq k$, we then have $x_{n-1}=k$, and then also $x_n=2k-x_{n-1}=2k-k=k$. That is, in such an equation both variables on the left equal $k$. Now let $\mathcal E$ be the set of such equations and let $\mathcal S$ be the set of subscripts on the left of these equations. From $x_n=k\ \forall n\in\mathcal S$ we get $|\mathcal S|\leq|\mathcal E|$. On the other hand, since the total number of appearances of these subscripts is $2|\mathcal E|$ and each subscript appears on the left in no more than two equations, we have $2|\mathcal E|\leq 2|\mathcal S|$. Thus $2|\mathcal E|=2|\mathcal S|$, so for each $n\in\mathcal S$ the set $\mathcal E$ contains both equations with the subscript $n$ on the left. Now assume $1\in\mathcal S$ without loss of generality. Then the equation $x_1+x_2=2k$ belongs to $\mathcal E$, so $2\in\mathcal S$. Continuing in this way we find that all subscripts belong to $\mathcal S$, so $x_1=x_2=\cdots=x_{2011}=k$.


## Solution-2

Again we call $x_{2011}$ also $x_0$. Taking the square on both sides of all the equations and adding the results, we get

$$\sum_{n=1}^{2011}(x_{n-1}+x_n)^2=4\sum_{n=1}^{2011}x_n'^2=4\sum_{n=1}^{2011}x_n^2,$$

which can be transformed with some algebra into

$$\sum_{n=1}^{2011}(x_{n-1}-x_n)^2=0.$$

Hence the assertion follows.



# <lo-sample/> WW.BW.2011.A2

Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that

$$f(x+f(y))-f(x)=(x+f(y))^3-x^3$$

for all $x,y\in\mathbb{R}$.

<small>

* domain:Alg
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$ and $f(x)=x^3+c$, where $c$ is any real number

</small>

## Solution-1

The function $f$ is either $f(x)=0$ or $f(x)=x^3+c$ with an arbitrary $c\in\mathbb{R}$.

*Proof:* Obviously $f(x)=0$ is a solution, so let us assume that a real number $a\ne 0$ belongs to the range of $f$. Let us first assume $a>0$. Taking $x=-f(y)$ in the given equation we get

$$f(-f(y))=f(0)-f(y)^3=(-f(y))^3+c,\quad c=f(0). \tag{1}$$

The function

$$g(x)=f(x+a)-f(x)=(x+a)^3-x^3=3a\left(x+\frac{a}{2}\right)^2+\frac{a^3}{4}$$

takes every value $z\geq a^3/4$. For every such $z=g(x)$, equation $(1)$ then gives

$$\begin{aligned}
f(z)&=f(g(x))=f(-f(x)+f(x+a))\\
&=f(-f(x))+(-f(x)+f(x+a))^3-(-f(x))^3\\
&=g(x)^3+c=z^3+c.
\end{aligned}\tag{2}$$

Thus $f$ takes every value not less than $(a^3/4)^3+c$, which implies that $f$ is unlimited from above. For every $x$ we can then choose a $y$ such that $x+f(y)\geq a^3/4$ so that from $(2)$ we get

$$f(x)=f(x+f(y))-(x+f(y))^3+x^3=x^3+c.$$

This function evidently satisfies the given equation for an arbitrary $c\in\mathbb{R}$.

If $a<0$, we can set $f(x)=-h(-x)$. It is easily verified that if $f$ satisfies the given equation, so does $h$. Furthermore $h$ takes the value $-a>0$, so $h$ is given by $h(x)=x^3+c$ for some $c\in\mathbb{R}$. Hence we get $f(x)=x^3-c$. Since these functions form the same class as those which were found above, this completes the proof.



# <lo-sample/> WW.BW.2011.A3

Let $p\ne 3$ be a prime number. Show that there is a non-constant arithmetic sequence of positive integers $x_1,x_2,\ldots,x_p$ such that the product of the terms of the sequence is a cube.

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $a_1,a_2,\ldots,a_p$ be any arithmetic sequence of positive integers and let $P$ be the product of the terms of this sequence. For any $n$, the sequence $P^na_1,P^na_2,\ldots,P^na_p$ is also arithmetic, and the product of terms is $P^{np+1}$. Now either $p\equiv 1\pmod 3$ or $p\equiv -1\pmod 3$. In the former case, $2p+1=3q$ for some $q$ and in the latter case, $1p+1=3q$ for some $q$. So we can choose either $x_i=P^2a_i$ or $x_i=Pa_i$ to obtain the sequence we are looking for.



# <lo-sample/> WW.BW.2011.A4

Let $P$ be a polynomial of degree $2011$. Show that there exists an arithmetic sequence $x_1,x_2,\ldots,x_{2011}$ such that

$$\sum_{k=1}^{2011}P(x_k)=2011.$$

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $P_1(x)=P(x)-1$ and if for any $2011$ numbers $x_k$ $\sum P_1(x_k)=0$, then for the same numbers $\sum P(x_k)=2011$. So it is sufficient to show that for any polynomial $P(x)$ of degree $2011$ there is a arithmetic sequence $(x_k)$ of $2011$ terms such that $\sum P(x_k)=0$. Now, being a polynomial of odd degree, $P$ has a zero, say $a$, such that $P$ changes sign at $a$. As the number of zeroes of $P$ is finite, there is a $b>0$ such that $P$ has constant and opposite signs on intervals $[a-b,a)$ and $(a,a+b]$. There is no loss of generality in assuming $P(a+b)>0$. Set $d=\frac{1}{2010}b$ and

$$Q(x)=\sum_{k=0}^{2010} P(x+kd).$$

Now $Q$ is continuous, $Q(a-b)<0$ and $Q(a)>0$. So there is a $c$ between $a-b$ and $a$ such that $Q(c)=0$. The arithmetic sequence $c,c+d,\ldots,c+2010d$ is a solution to the problem.



# <lo-sample/> WW.BW.2011.A5

Let $a,b$ and $c$ be positive real numbers. Prove that

$$\frac{a^2}{(b+c)^2}+\frac{b^2}{(a+c)^2}+\frac{c^2}{(a+b)^2}\geq\frac{3}{4}.$$

<small>

* domain:Alg
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By rearrangement inequality/Chebysev inequality, we have

$$\frac{a^2}{(b+c)^2}+\frac{b^2}{(a+c)^2}+\frac{c^2}{(a+b)^2}\geq \frac{1}{3}\left(\frac{a}{b+c}+\frac{b}{a+c}+\frac{c}{a+b}\right)^2.$$

By the Nesbitt inequality

$$\frac{a}{b+c}+\frac{b}{a+c}+\frac{c}{a+b}\geq \frac{3}{2},$$

which proves the claim.



# <lo-sample/> WW.BW.2011.A6

Let $\mathbb{R}$ denote the set of real numbers. Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that

$$xf(f(y))+yf(y-x)=f(f(x+y)-x)f(y)$$

for all $x,y\in\mathbb{R}$.

<small>

* domain:Alg
* source:Lithuania
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$ and $f(x)=x$

</small>

## Solution-1

Let us denote $f(0)=c$. Assume that $c\neq 0$. Taking $x=y=0$ in the initial equation we get $cf(c)=0$. Hence, $f(c)=0$. Taking $y=c$ and $c-x$ instead of $x$ in the initial equation and dividing it by $c$ gives us the equality $f(x)=x-c$. Direct verification shows that no such function satisfies the given equality. Hence, $c=f(0)=0$.

Assume that $f(y_0)=0$ for some $y_0\neq 0$. Initial equation with $y=y_0$ becomes $y_0f(y_0-x)=0$. Thus, $f(x)=0$ for any real $x$, and this function satisfies the condition of the problem.

Now assume that $f(y_0)=0$ only for $y_0=0$. For any $y\in\mathbb{R}$ the equality $f(f(y))=y$ holds. Indeed, it holds for $y=0$, and taking $x=0$ in the initial equation gives us $yf(y)=f(f(y))f(y)$, which proves that $f(f(y))=y$ for $y\neq 0$.

The initial equation can now be rewritten as follows:

$$y(x+f(y-x))=f(f(x+y)-x)f(y). \tag{1}$$

We will prove that for any $x\in\mathbb{R}$ the following equality holds:

$$f(x)-f(-x)=2x. \tag{2}$$

Assume that it does not hold for some $x=x_0$. Taking $x=x_0$, $y=f(x_0)-x_0$ in $(1)$ gives us the equality

$$(f(x_0)-x_0)(x_0+f(f(x_0)-2x_0))=0.$$

If $f(x_0)\neq x_0$ then $f(f(x_0)-2x_0)=-x_0\implies f(x_0)-2x_0=f(f(f(x_0)-2x_0))=f(-x_0)\implies f(x_0)-f(-x_0)=2x_0$ which is contrary to our assumption. Thus, $f(x_0)=x_0$. Similarly, taking $x=-x_0$ $y=f(-x_0)+x_0$ in $(1)$ one can prove that $f(-x_0)=-x_0$. However, this implies $f(x_0)-f(-x_0)=x_0-(-x_0)=2x_0$ again, and we obtain a contradiction.

Now we take $x=-y$ in $(1)$:

$$yf(2y)=y^2+f^2(y). \tag{3}$$

Similarly,

$$-yf(-2y)=y^2+f^2(-y). \tag{4}$$

We add $(3)$ and $(4)$ and use $(2)$ twice:

$$4y^2=y(f(2y)-f(-2y))=2y^2+f^2(y)+f^2(-y)=2y^2+f^2(y)+(f(y)-2y)^2\implies(f(y)-y)^2=0$$

Hence, we have proved that $f(y)=y$ for all $y\in\mathbb{R}$. This function satisfies the condition of the problem.

**Answer:** $f(x)\equiv 0$ and $f(x)\equiv x$.



# <lo-sample/> WW.BW.2011.A7

The non-negative real numbers $a,b,c$ satisfy $a+b+c=1$. What is the largest possible value of

$$a^2b+ab^2+b^2c+bc^2+a^2c+ac^2\ ?$$

<small>

* domain:Alg
* source:Latvia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\frac14$

</small>

## Solution-1

The largest possible value is $\frac14$, it is obtained (for example) when $a=b=\frac12$ and $c=0$.

First rewrite the expression:

$$\begin{aligned}
a^2b+ab^2+b^2c+bc^2+a^2c+ac^2&=ab(1-c)+bc(1-a)+ac(1-b)\\
&=ab+bc+ac-3abc\\
&=ab(1-3c)+c(1-c).
\end{aligned}$$

Assume that $a\geq b\geq c$, then $c\leq\frac13$ and therefore $(1-3c)\geq 0$. If $c$ is fixed then $a+b$ also is fixed and as the value of the expression is maximal when $ab$ is maximal then $a=b=\frac{1-c}{2}$.

Then the expression can be rewritten as:

$$\begin{aligned}
ab(1-3c)+c(1-c)&=\left(\frac{1-c}{2}\right)^2(1-3c)+c(1-c)\\
&=\frac{1-c}{4}(1+3c^2)\\
&=\frac14\left(1-3c\left(\left(c-\frac12\right)^2+\frac1{12}\right)\right)\\
&\leq\frac14.
\end{aligned}$$



# <lo-sample/> WW.BW.2011.A8

For any real number $a$ we define a sequence $x_0,x_1,\ldots$ such that $x_0=a$ and $x_{i+1}=3x_i-x_i^3$ for all $i\geq 0$. Determine the number of reals $a$ for which $x_{2011}=x_0$.

<small>

* domain:Alg
* source:Latvia
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$3^{2011}$

</small>

## Solution-1

If $|x_i|>2$ then $|x_{i+1}|=|x_i|\cdot|3-x_i^2|>|x_i|$ it follows that the sequence $(|x_i|)$ is strictly increasing therefore the sequence $(|x_i|)$ cannot be periodic. It is thus enough to consider the case when $|a|\leq 2$.

Denote $x_i=2\sin\alpha$, where $-\frac{\pi}{2}\leq\alpha\leq\frac{\pi}{2}$. Then

$$
\begin{aligned}
x_{i+1} &= 6\sin\alpha-8\sin^3\alpha\\
&=2\sin\alpha(3-4\sin^2\alpha)\\
&=2\sin\alpha(3\cos^2\alpha-\sin^2\alpha)\\
&=4\sin\alpha\cos^2\alpha+2\sin\alpha(\cos^2\alpha-\sin^2\alpha)\\
&=2\sin(2\alpha)\cos\alpha+2\sin\alpha\cos(2\alpha)\\
&=2\sin(3\alpha).
\end{aligned}
$$

By an easy induction it follows that if $x_0=2\sin\alpha$ then $x_n=2\sin(3^n\alpha)$. The equation $x_0=x_{2011}$ now transforms to $\sin\alpha=\sin(3^{2011}\alpha)$, this equation has two sets of solutions:

$$
\{\alpha\mid 3^{2011}\alpha=\alpha+2\pi n,\quad n\in\mathbb{Z}\}
$$

and

$$
\{\alpha\mid 3^{2011}\alpha=\pi-\alpha+2\pi m,\quad m\in\mathbb{Z}\}.
$$

This can be transformed to

$$
\left\{\alpha\mid\alpha=\frac{2\pi n}{3^{2011}-1},\quad n\in\mathbb{Z}\right\}
$$

and

$$
\left\{\alpha\mid\alpha=\frac{\pi+2\pi m}{3^{2011}+1},\quad m\in\mathbb{Z}\right\}.
$$

These sets of solutions do not intersect. Assume that for some $n$ and $m$

$$
\frac{2\pi n}{3^{2011}-1}=\frac{\pi+2\pi m}{3^{2011}+1}
$$

then $2n(3^{2011}+1)=(1+2m)(3^{2011}-1)$ which is impossible because the left side is divisible by $4$ while the right side of the equation is not ($3^{2011}-1\equiv 2\pmod 4$).

It remains to count the number of $n$ and $m$ for which the corresponding $\alpha$ is in the interval $[-\pi/2,\pi/2]$. This leads to inequalities

$$
-\frac{\pi}{2}\leq\frac{2\pi n}{3^{2011}-1}\leq\frac{\pi}{2},\quad n\in\mathbb{Z}
$$

and

$$-\frac{\pi}{2}\leqslant\frac{\pi+2\pi m}{3^{2011}+1}\leqslant\frac{\pi}{2},\quad m\in\mathbb{Z}$$

which can be rewritten as

$$-\frac{3^{2011}-1}{4}\leqslant n\leqslant\frac{3^{2011}-1}{4},\quad n\in\mathbb{Z}$$

and

$$-\frac{3^{2011}+3}{4}\leqslant m\leqslant\frac{3^{2011}-1}{4},\quad m\in\mathbb{Z}.$$

The first inequality has $2\left\lfloor\frac{3^{2011}-1}{4}\right\rfloor+1=2\frac{3^{2011}-3}{4}+1$ solutions while the second one has $\left\lfloor\frac{3^{2011}+3}{4}\right\rfloor+\left\lfloor\frac{3^{2011}-1}{4}\right\rfloor+1=\frac{3^{2011}+1}{4}+\frac{3^{2011}-3}{4}+1$. The total number of solutions is

$$2\frac{3^{2011}-3}{4}+1+\frac{3^{2011}+1}{4}+\frac{3^{2011}-3}{4}+1=3^{2011}.$$

### Note

The upper bound (besides estimation that there are no solutions outside interval $[-2,2]$) can also be obtained by observation that $x_{2011}$ can be expressed as polynomial of degree exactly $3^{2011}$ of $x_0$ therefore $x_{2011}=x_0$ has no more than $3^{2011}$ solutions.



# <lo-sample/> WW.BW.2011.A9

Let $f:\mathbb{Z}\to\mathbb{Z}$ be a function such that, for all integers $x$ and $y$, the following holds:

$$f(f(x)-y)=f(y)-f(f(x)).$$

Show that $f$ is bounded, ie. that there is a $C$ such that

$$-C<f(x)<C$$

for all $x$.

<small>

* domain:Alg
* source:Norway
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

First, setting $y=f(x)$ one obtains $f(0)=0$. Secondly $y=0$ yields $f(f(x))=0$ for all $x$, thus

$$f(f(x)-y)=f(y).$$

Setting $x=0$ yields $f(-y)=f(y)$, and finally $y:=-z$ yields

$$f(f(x)+z)=f(-z)=f(z).$$

If $f(x)=0$ for all $x$, then $f$ is obviously bounded. If on the other hand there exists an $x_0$ such that $f(x_0)\ne 0$, then, with $x=x_0$, the last equality gives that $f$ is periodic with period $|f(x_0)|$ and thus $f$ must be bounded.



# <lo-sample/> WW.BW.2011.A10

A sequence $a_1,a_2,a_3,\ldots$ of positive integers is such that $a_{n+1}$ is the last digit of $a_n^n+a_{n-1}$ for all $n>2$. Is it always true that for some $n_0$ the sequence $a_{n_0},a_{n_0+1},a_{n_0+2},\ldots$ is periodic?

<small>

* domain:Alg
* source:Norway
* questionType:QTY_DecideUniversal
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

Since for $n>2$, we actually consider the sequence mod $10$, and $\varphi(10)=4$, we have that the recursive formula itself has a period of $4$. Furthermore, the subsequent terms of the sequence are uniquely determined by two consecutive terms. Therefore if there exist integers $n_0>2$ and $k>0$ such that $a_{n_0}=a_{n_0+4k}$ and $a_{n_0+1}=a_{n_0+4k+1}$, then the sequence is periodic from $a_{n_0}$ on with period $4k$. Consider the pairs $(a_{2+4j},a_{3+4j})$ for $0\leq j\leq 100$. Since there are at most $100$ possible different amongst these, there have to exist $0\leq j_1<j_2\leq 100$ such that $a_{2+4j_1}=a_{2+4j_2}$ and $a_{3+4j_1}=a_{3+4j_2}$. Choosing $n_0:=2+4j_1$ we are done.

### Remark

Note, that if $a_1,a_2$ both are between $0$ and $9$, then the recursion is invertible and the sequence can be extended to the left. By invertibility it then follows that the original sequence is actually periodic with the choice $n_0=1$. Similar arguments show, that in general, $n_0$ can be chosen to be $3$.



# <lo-sample/> WW.BW.2011.A11

Let $x$, $y$, $z$, $t$ be positive real numbers such that $xyzt=1$ and

$$\frac{x}{y}+\frac{y}{z}+\frac{z}{t}+\frac{t}{x}\leq x+y+z+t.$$

Prove that

$$\frac{y}{x}+\frac{z}{y}+\frac{t}{z}+\frac{x}{t}\geq x+y+z+t.$$

<small>

* domain:Alg
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By the arithmetic mean-geometric mean inequality we have

$$x=\sqrt[4]{x^4}=\sqrt[4]{\frac{x^4}{xyzt}}=\sqrt[4]{\frac{x^3}{yzt}}=\sqrt[4]{\frac{x}{y}\cdot\frac{x}{t}\cdot\frac{t}{z}\cdot\frac{x}{t}}\leq\frac14\left(\frac{x}{y}+\frac{x}{t}+\frac{t}{z}+\frac{x}{t}\right)=\frac14\left(\frac{x}{y}+2\cdot\frac{x}{t}+\frac{t}{z}\right).$$

Similarly we show that

$$y\leq\frac14\left(\frac{y}{z}+2\cdot\frac{y}{x}+\frac{x}{t}\right),\qquad z\leq\frac14\left(\frac{z}{t}+2\cdot\frac{z}{y}+\frac{y}{x}\right),\qquad t\leq\frac14\left(\frac{t}{x}+2\cdot\frac{t}{z}+\frac{z}{y}\right).$$

Adding together the four inequalities and applying the assumed inequality we obtain

$$x+y+z+t\leq\frac14\left(\frac{x}{y}+\frac{y}{z}+\frac{z}{t}+\frac{t}{x}\right)+\frac34\left(\frac{y}{x}+\frac{z}{y}+\frac{t}{z}+\frac{x}{t}\right)\leq\frac14(x+y+z+t)+\frac34\left(\frac{y}{x}+\frac{z}{y}+\frac{t}{z}+\frac{x}{t}\right).$$

The assertion of the problem follows immediately.



# <lo-sample/> WW.BW.2011.A12

Let $a$, $b$, $c$, $d$ be nonnegative reals such that $a+b+c+d=4$. Prove the inequality

$$\frac{a}{a^3+8}+\frac{b}{b^3+8}+\frac{c}{c^3+8}+\frac{d}{d^3+8}\leq\frac{4}{9}.$$

<small>

* domain:Alg
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By the means inequality we have $a^3+2=a^3+1+1\geq 3\sqrt[3]{a^3\cdot 1\cdot 1}=3a$. Therefore it is sufficient to prove the inequality

$$\frac{a}{3a+6}+\frac{b}{3b+6}+\frac{c}{3c+6}+\frac{d}{3d+6}\leq \frac{4}{9}.$$

We can write the last inequality in the form

$$\frac{1}{a+2}+\frac{1}{b+2}+\frac{1}{c+2}+\frac{1}{d+2}\geq \frac{4}{3}.$$

Now it follows by the harmonic and arithmetic means inequality:

$$\frac{1}{4}\left(\frac{1}{a+2}+\frac{1}{b+2}+\frac{1}{c+2}+\frac{1}{d+2}\right)\geq \frac{4}{(a+2)+(b+2)+(c+2)+(d+2)}=\frac{4}{4+2+2+2+2}=\frac{1}{3}.$$



# <lo-sample/> WW.BW.2011.A13

Let $f$ be a real-valued function of a real variable such that

$$f(f(x))=x^2-x+1$$

for all real numbers $x$. Determine $f(0)$.

<small>

* domain:Alg
* source:South Africa
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$f(0)=1$

</small>

## Solution-1

Let $f(0)=a$ and $f(1)=b$.
Then $f(f(0))=f(a)$.
But $f(f(0))=0^2-0+1=1$. So $f(a)=1$. $(1)$
Also $f(f(1))=f(b)$.
But $f(f(1))=1^2-1+1=1$. So $f(b)=1$. $(2)$
From $(1)$, $f(f(a))=f(1)$.
But $f(f(a))=a^2-a+1$. So $a^2-a+1=b$. $(3)$
From $(2)$, $f(f(b))=f(1)$, giving $b^2-b+1=b$. So $b=1$.
Putting $b=1$ in $(3)$ gives $a=0$ or $1$.
But $a=0\Rightarrow f(0)=0\Rightarrow f(f(0))=0$, contradicting $(1)$.
So $a=1$, i.e. $f(0)=1$.



# <lo-sample/> WW.BW.2011.A14

Compute the sum

$$\sum_{n=1}^{\infty}\frac{F_n}{10^{n+1}}$$

where $F_n$ is the $n$th Fibonacci number given by $F_1=F_2=1$ and $F_{n+1}=F_n+F_{n-1}$ for all $n\geq 2$.

<small>

* domain:Alg
* source:South Africa
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$\frac{1}{89}$

</small>

## Solution-1

Let

$$X=\sum_{n=1}^{\infty}\frac{F_n}{10^{n+1}}.$$

Then $X=\frac{1}{10^2}+\frac{1}{10^3}+\frac{2}{10^4}+\frac{3}{10^5}+\frac{5}{10^6}+\frac{8}{10^7}+\frac{13}{10^8}+\cdots$.

So $10X=\frac{1}{10}+\frac{1}{10^2}+\frac{2}{10^3}+\frac{3}{10^4}+\frac{5}{10^5}+\frac{8}{10^6}+\frac{13}{10^7}+\cdots$

and $100X=1+\frac{1}{10}+\frac{2}{10^2}+\frac{3}{10^3}+\frac{5}{10^4}+\frac{8}{10^5}+\frac{13}{10^6}+\cdots$.

Then $100X-10X-X=1$ (using the basic property of the Fibonacci numbers).

So $X=\frac{1}{89}$.



# <lo-sample/> WW.BW.2011.C1

In an urn there are $100$ balls each coloured either blue, reed or green. If you draw (without repetitions) two balls randomly from the urn, the probability of getting two balls of different colour is $58\%$, and the probability of getting a blue and a green ball is $8\%$. How many red balls are there among the $100$ balls?

<small>

* domain:Comb
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$55$

</small>

## Solution-1

Let $b$, $r$ and $g$ be the number of blue, red and green balls, respectively. We know that $b+r+g=100$. If you draw two balls randomly from the urn, the probability of getting two balls of different colour is $58\%$, and the probability of getting a blue and a green ball is $8\%$, and hence the probability of getting a red ball and a ball of a different colour is $50\%$. Hence $\frac{r(100-r)+(100-r)r}{100\cdot99}=\frac12$. From this we get the quadratic equation $-r^2+100r-2475=0$, and $r=45$ or $r=55$. Suppose $r=45$. Then $b+g=55$, and since the probability of having a blue and a green ball is $8\%$, then $\frac{g(55-g)+(55-g)g}{100\cdot99}=\frac8{100}$. This leads to the quadratic equation $-g^2+55g-396=0$ with no integer roots, and hence a contradiction. The only possibility is therefore $r=55$. (In this case we get $b=33$ and $g=12$ or the other way around.)


## Solution-2

Let $b$, $r$ and $g$ be the number of blue, red and green balls, respectively. From the probabilities stated we get $\frac{2bg}{100\cdot99}=\frac8{100}$ and $\frac{2(rg+rb+gb)}{99\cdot100}=\frac{58}{100}$, and hence

$$2bg=8\cdot99 \qquad \text{and} \qquad 2(rg+rb+gb)=58\cdot99.$$

From the first equation we see $11$ divides exactly one of $b$ and $g$, and hence from the second $11$ must also divide $r$. Assume w.l.o.g. that $11$ divides $g$ and let $g=11g'$. Since $r+b+g=100$ we have $b\equiv1\pmod{11}$. The first equation is now $bg'=36$, and hence $b=1$ or $b=12$. If $b=1$ we get $g=11\cdot36>100$ which is impossible. The only solution is therefore $b=12$, $g=33$ (or the other way around) and $r=55$.



# <lo-sample/> WW.BW.2011.C2

Call an $n$-tuple $(a_1,\ldots,a_n)$ of real numbers *stable* if the sums $a_1+a_2+\cdots+a_k$ where $0<k\leq n$, as well as the sums $a_n+a_{n-1}+\cdots+a_{n-k}$ where $0\leq k<n$, are either all negative or all non-negative.

Let $k$ be any natural number. Consider all stable $(2k+1)$-tuples consisting of real numbers that are alternately negative and non-negative. Find the least possible number of stable subtuples with more than one element that can be contained in such a tuple.

(A subtuple of $(a_1,\ldots,a_n)$ is any tuple $(a_i,\ldots,a_j)$, $1\leq i\leq j\leq n$, of elements consecutive in the original tuple.)

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k$

</small>

## Solution-1

**Answer:** $k$.

Call stable tuples, whose elements are alternately negative and non-negative, *interesting*. We first show that each interesting tuple contains at least one stable subtuple of $3$ elements.

For that, consider elements whose absolute value is minimal in the tuple. If there exists a negative such element, denote it $a_i$, then the sum of $a_i$ and its any neighbour is non-negative. Thus $a_i$ is neither the first nor the last in the tuple because of stability of the tuple. But then both $a_{i-1}+a_i$ and $a_i+a_{i+1}$ are non-negative, as well as $a_{i-1}+a_i+a_{i+1}$, hence $(a_{i-1},a_i,a_{i+1})$ is a stable subtuple. On the other hand, if all elements with minimal absolute value are non-negative then let $a_i$ be any of them. Analogously to the previous case, both $a_{i-1}+a_i$ and $a_i+a_{i+1}$ are negative, as well as $a_{i-1}+a_i+a_{i+1}$, whence $(a_{i-1},a_i,a_{i+1})$ is a stable tuple.

Next we can see that replacing an element in a stable tuple with a stable subtuple whose sum of elements equals to the element removed always leads to a stable tuple. For that, let the original tuple be $(a_1,\ldots,a_n)$ and let $a_i$ be replaced with $b_1,\ldots,b_m$. If $n=1$ then the claim is trivial, hence assume that $n>1$. Consider an arbitrary subtuple starting from the beginning of the whole tuple. If either no substituted elements are included or all substituted elements are included then the sum falls to the right side of zero by assumptions. If the subtuple ends with some $b_j$ then the sum of its elements is $a_1+\cdots+a_{i-1}+b_1+\cdots+b_j$. By stability of $(b_1,\ldots,b_m)$, the sum $b_1+\cdots+b_j$ falls to the same side from zero as $a_i$ and $b_{j+1}+\cdots+b_m$. Hence $b_1+\cdots+b_j$ falls between $0$ and $a_i$. As $a_1+\cdots+a_{i-1}$ and $a_1+\cdots+a_{i-1}+a_i$ fall to the same side from zero, also $a_1+\cdots+a_{i-1}+b_1+\cdots+b_j$ falls to the same side. Similarly, we can show the desired property for subtuples taken from the end of the tuple.

Lastly, we show by induction on $k$ that any interesting $(2k+1)$-tuple contains at least $k$ stable subtuples containing more than one element. If $k=0$ then the claim holds trivially. Suppose that $k>0$ and the claim holds for $k-1$. Find a stable subtuple of $3$ elements in the given $(2k+1)$-tuple. After replacing these three elements with their sum, we get a $(2(k-1)+1)$-tuple that is clearly stable. By stability of the $3$-tuple replaced, the sum of its elements falls to the same side from zero as its first and third element, hence the alternation of signs is also maintained. By the induction hypothesis, the new tuple contains at least $k-1$ stable subtuples of more than one element. After substituting the removed elements back, each of these $k-1$ stable subtuples remains stable. Moreover, the $3$-tuple itself will be the desired $k$th stable subtuple.

It remains to show that there are interesting $(2k+1)$-tuples that contain no more than $k$ stable subtuples. For example, let $a_i=\left(-\frac12\right)^i$ for $i=1,\ldots,2k$ and $a_{2k+1}=-\frac13$. The sum of the first $2j$ elements is $-\frac{1-\frac1{4^j}}3$ that is negative. Thus also the sum of $2j+1$ elements is always negative. As $a_2+\cdots+a_{2k}=-\frac{1-\frac1{4^k}}3+\frac12<\frac13$, also all sums of consecutive elements taken from the end are negative. Thus the tuple is stable.

Consider any subtuple $(a_u,\ldots,a_v)$ where $u<v\leq 2k$. If $u$ and $v$ have different parity then the subtuple is not stable (every interesting tuple must have an odd number of elements). If $u$ and $v$ are both odd then $a_u+a_{u+1}<0$ while $a_{v-1}+a_v>0$. The case with $u$ and $v$ both even is analogous. Thus the subtuple under consideration is not stable.

Hence only those of the subtuples with more than one element that contain $a_{2k+1}$ can be stable. But there are only $k$ such subtuples of odd length. This completes the solution.



# <lo-sample/> WW.BW.2011.C3

A $2011\times 2011$ square grid is divided into triangles by the diagonals of the squares. What is the total number of isosceles triangles in the figure?

<small>

* domain:Comb
* source:Finland
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$35268108572$

</small>

## Solution-1

[The natural setting of the problem and its solution is of course an $n \times n$ grid. There is a numerical challenge in doing just the $n = 2011$ case, but the task is not overwhelming; doing the computations by hand might be an educating task for the electronics oriented generation.]

There are two kinds of isosceles triangles in the figure: those with the hypotenuse on a line consisting of the diagonals of the squares and those with the hypotenuse on a line consisting of the sides of the squares. The triangles of the first type can be divided into four categories according to the position. We count first the triangles with the right angle at the upper left corner. Each subsquare of size $k \times k$ contains exactly one triangle with leg $k$ of this kind. So we count the number of $k \times k$ subsquares. The number of $2011 \times 2011$ subsquares is $1$, there are $4$ $2010 \times 2010$ subsquares and $(k+1)^2$ $(2011-k) \times (2011-k)$ subsquares (since there are $(k+1)^2$ possible places for the upper left corner. So the number of $k \times k$ subsquares for $k=1$ to $k=2011$ equals

$$\sum_{k=0}^{2010}(k+1)^2=1^2+2^2+\cdots+2011^2=\frac{1}{6}(2011\cdot 2012\cdot 4023)$$

and the number of triangles of the first type is $4$ times the previous number or

$$2\cdot 2011\cdot 2012\cdot 1341=10851726024$$

.

The triangles of the second kind can similarly be divided into four categories according to the direction of the hypotenuse and the orientation of the right angle. We count those triangles for which the hypotenuse is vertical and the right angle is on the left. Consider a triangle with hypotenuse of length $k$. Its altitude from the vertex with the right angle is $\frac{k}{2}$. If $k$ is even, $k=2j$, the vertex with a right angle can be on any of the $2012-j$ leftmost vertical lines while on any such line the hypotenuse has $2012-k$ possible positions. So the number of such triangles is

$$\begin{aligned}
\sum_{j=1}^{1005}(2012-j)(2012-2j)&=2\sum_{j=1}^{1005}(2012-j)(1006-j)=2\sum_{j=1}^{1005}j(1006+j)\\
&=1006^2\cdot 1005+\frac{1}{3}(1005\cdot 1006\cdot 2011)=1006\cdot(1005\cdot 1006+335\cdot 2011)=1694823290.
\end{aligned}$$

If, on the other hand, $k=2j+1$, there are $2011-j$ vertical lines on which the hypotenuse can be, while on any such line the hypotenuse has $2012-k=2011-2j$ possible positions. The number of possible triangles is then

$$\begin{aligned}
&\sum_{j=0}^{1005}(2011-j)(2011-2j)\\
&=1006\cdot 2011^2-6033\cdot\frac{1005\cdot 1006}{2}+2\cdot\frac{1005\cdot 1006\cdot 2011}{6}=1696340841.
\end{aligned}$$

So the total number of triangles of the second type is $4\cdot(1694823290+1696340841)=24416382548$.



# <lo-sample/> WW.BW.2011.C4

Aino and Väinö start to play the game $\operatorname{GCD}(m,n)$ where $m$ and $n$ are positive integers. In the beginning there are two piles of stones on the table, one with $m$ stones, another with $n$ stones. The one whose turn it is, takes away a number of stones from one of the piles. This number is a multiple of the number of stones in the other pile. Aino starts, and the players take turns until one of the piles is empty. The one who manages to empty a pile, wins. Prove that there is an $\alpha>1$ such that if $m$ and $n$ are positive integers with $m>\alpha n$, then Aino has a winning strategy in the game $\operatorname{GCD}(m,n)$, whereas if $\alpha n>m>n$ Väinö has.

<small>

* domain:Comb
* source:Finland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Choose $\alpha=(1+\sqrt{5})/2$, so that $\alpha^2=\alpha+1$ holds. We prove by induction on the sum $m+n$ that if $m>\alpha n$, then Aino has a winning strategy in $\operatorname{GCD}(m,n)$, otherwise if $\alpha n\geq m>n$, then Väinö has.

1) If $n\mid m$, then Aino can remove all of the stones from the pile with $m$ stones, thus winning. This includes the initial step of the induction.

2) Assume $n<m\leq\alpha n$. Note that $\alpha$ is irrational, so $n<m<\alpha n$. The rules of the game actually force Aino to remove stones from the larger pile. As $m<2n$, there is no choice: she has to take exactly $n$ stones. The play continues with $n$ and $m-n$ stones in the piles, Väinö having the turn. We have $0<m-n<n$ and

$$\frac{n}{m-n}>\frac{n}{\alpha n-n}=\frac{1}{\alpha-1}=\frac{\alpha^2-\alpha}{\alpha-1}=\alpha.$$

By induction, Aino has a winning strategy in the game $\operatorname{GCD}(n,m-n)$, but now the turns have switched. Hence, Väinö has a winning strategy that mimicks this winning strategy of Aino’s.

3) Finally assume $m>\alpha n$, but $n\nmid m$. Write $\beta=m/n-\lfloor m/n\rfloor$ and $k=\lfloor m/n\rfloor$. Then $m=kn+\beta n$ with $0<\beta<1$, as $n\nmid m$. If $1+\beta<\alpha$ (note that $\beta\in\mathbb{Q}$ and $\alpha\notin\mathbb{Q}$), then $k\geq 2$, as $m>\alpha n$. Therefore, Aino may take $(k-1)n$ stones out of the pile of $m$ stones, leaving there $m-(k-1)n=(1+\beta)n$ stones. By induction hypothesis, Väinö has a winning strategy in the game $\operatorname{GCD}((1+\beta)n,n)$, which will now be copied by Aino in order to win the game. Otherwise, if $1+\beta>\alpha$, then Aino may take $kn$ stones, leaving $\beta n$ stones in the heap. Again, Väinö’s winning strategy in the game $\operatorname{GCD}(n,\beta n)$ is copied by Aino. It suffices to check that

$$\frac{1}{\beta}<\frac{1}{\alpha-1}=\alpha.$$

### Remark

This problem is a (strong) generalization of the problem $17$ of Baltic Way 1990.



# <lo-sample/> WW.BW.2011.C5

Prove that the number of lines which go through the origo, and precisely one other point with integer coordinates $(x,y)$, $0\leq x,y\leq n$ is at least $2n$, when $n$ is sufficiently large.

<small>

* domain:Comb
* source:Finland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Notice first that the number of lines going through a point $(k,\ell)$ with $k=m$ or $\ell=m$ for some $m$ such that the line does not go through any point $(k',\ell')$ with $0 \leq k',\ell' < m$ is $2\varphi(m)$. Now, the number of lines in the problem is

$$2\sum_{n/2<k\leq n}\varphi(k).$$

According to Bertrand’s postulate, there is a prime, which we denote by $p_1$, on the interval $(n/2,n)$, and also on the intervals $(n/4,n/2)$, $(n/6,n/3)$ and $(n/8,n/4)$. We denote these by $p_2$, $p_3$, $p_4$, respectively. Hence, we may estimate

$$\begin{aligned}
\sum_{n/2<k\leq n}\varphi(k) &\geq \varphi(p_1)+\varphi(2p_2)+\varphi(3p_3)+\varphi(4p_4) \geq p_1-1+p_2-1+2(p_3-1)+2(p_4-1)\\
&\geq \frac{n}{2}-1+\frac{n}{4}-1+2\left(\frac{n}{6}-1\right)+2\left(\frac{n}{8}-1\right)=\frac{4}{3}n-6>n,
\end{aligned}$$

when $n$ is sufficiently large, and therefore, the number of lines is greater than $2n$ when $n$ is large enough.



# <lo-sample/> WW.BW.2011.C6

Let $T$ denote the $15$-element set $T=\{10a+b:1\leq a<b\leq 6\}$. Let $S\subseteq T$ be a subset of $T$ in which all $6$ digits appear and in which no $3$ members exist which contain together all $6$ digits $1,2,\ldots,6$. Determine the largest possible size $n$ of $S$.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$n=9$

</small>

## Solution-1

Consider the numbers of $T$, which contain $1$ or $2$. Certainly, no $3$ of them can contain all $6$ digits and all $6$ digits appear. Hence $n\geq 9$.

Consider the partitions:

$$\begin{aligned}
12,36,45,\\
13,24,56,\\
14,26,35,\\
15,23,46,\\
16,25,34.
\end{aligned}$$

Since every row is a partition of $\{1,2,\ldots,6\}$, it contains all $6$ digits, $S$ can contain at most two numbers of each of the $5$ rows, i.e. $n\leq 10$.

Now we will prove that $n=9$ is the correct number. Therefore we assume that $n=10$ and will exclude this case by contradiction. Certainly, there is a digit, say $1$, which does not appear at least twice (otherwise at most $3$ numbers are missing in $S$) and at most $4$ times (otherwise this digit does not appear in the members of $S$ at all). Obviously, every row of the above set of partitions contains exactly $2$ members of $S$. W.l.o.g. assume that $12,13\notin S$ and $16\in S$. Then consider the following partitions, where bold-faced numbers are members of $S$ and numbers in italics are not:

$$\begin{aligned}
\mathit{12},\mathbf{36},\mathbf{45},\\
\mathit{13},\mathbf{24},\mathbf{56},\\
14,26,35,\\
15,23,46,\\
\mathbf{16},25,34.
\end{aligned}$$

By $16,45\in S$ it follows $23\notin S$ and by $24,36\in S$ it follows $15\notin S$. Now $S$ is missing at least $2$ members $(15,23)$ of the partition $15,23,46$, which is a contradiction.



# <lo-sample/> WW.BW.2011.C7

In Greifswald, there are three schools called $A$, $B$, and $C$, each of which is attended by at least one student. Among any three students $a$ from $A$, $b$ from $B$, and $c$ from $C$ there are two knowing each other and two others not knowing each other. Prove that either some student from $A$ knows all students from $B$, or some student from $B$ knows all students from $C$, or some student from $C$ knows all students from $A$.

<small>

* domain:Comb
* source:Germany
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume the contrary and let $a$ be a student from $A$ knowing as many students from $B$ as possible. As $a$ does not know all students from $B$, there is a student $b$ from $B$ not known to $a$. Similarly, we may pick a student $c$ from $C$ not known to $b$ and then a student $a'$ from $A$ not known to $c$. Applying the assumption to the sets of students $\{a,b,c\}$ and $\{a',b,c\}$, we learn that $a$ and $c$ know each other other, and so do $a'$ and $b$. As $b$ knows $a'$ but not $a$, we have $a\ne a'$. Moreover, the maximality condition imposed on $a$ tells us that some student $b'$ from $B$ is known to $a$ but not to $a'$. Now if $b'$ and $c$ knew each other, then any two students from $\{a,b',c\}$ would know one another, which is not possible. Thus $b'$ and $c$ do not know each other, but this means that no two students from $\{a',b',c\}$ know one another, which is likewise impossible. Thereby the problem is solved.



# <lo-sample/> WW.BW.2011.C8

Given a rectangular grid, split into $m\times n$ squares, a colouring of the squares in two colours (black and white) is called *valid* if it satisfies the following conditions:

* all squares touching the border of the grid should be coloured black.
* No four squares forming a $2\times 2$-square should be coloured in the same colour.
* No four squares forming a $2\times 2$-square should be coloured in such a way that only the diagonally touching squares have the same colour.

For which grid sizes $m\times n$ (with $m,n\geq 3$) does there exist a valid colouring?

<small>

* domain:Comb
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:If and only if at least one of $m$, $n$ is odd

</small>

## Solution-1

There exist a valid colouring iff $n$ or $m$ is odd.

*Proof.* If, without loss of generality, the number of rows is odd, colour every second row black, as well as the boundary, and all other squares white. It is easy to check that this coloring is valid.

If both $n$ and $m$ are even, there is no valid coloring. To prove this, consider the following graph $G$: The vertices are the squares, and edges are drawn between two diagonally adjacent squares $A$ and $B$ iff the two other squares touching both $A$ and $B$ at a side have the same color.

This graph of a valid coloring has the following properties:

* The corner squares have degree $1$.
* Squares at a side of the grid have degree $0$ or $2$.
* Squares in the middle have degree $0$, $2$ or $4$.
* The “forbidden patterns” are equivalent to the statement that no two edges of the graph are intersecting.
* If you put a checkboard pattern on the grid, no edge connects squares of different colours.
* Hence, if $m$ and $n$ are even, the corner squares sharing a side of the grid are in different connected components of the graph.
* Since the sum of degrees in each connected component is even, the opposing corner-squares have to be in the same connected component.
* Hence, there is a path from each corner to the opposing one.

But those two paths can not exist without intersecting, thus some forbidden pattern exists always, i.e. there is no valid colouring.



# <lo-sample/> WW.BW.2011.C9

Math competition is held in $8$ different levels of difficulty. The organizing committee has to prepare $5$ problems for each level. The same problem can be used for more than one level, but each two levels can have at most one common problem. What is the least number of problems that is sufficient for the organizers?

<small>

* domain:Comb
* source:Latvia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$18$

</small>

## Solution-1

$18$ problems are enough. The following table shows how to arrange problems for $8$ levels:

| Level $1$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| Level $2$ | $1$ | $6$ | $7$ | $8$ | $9$ |
| Level $3$ | $2$ | $6$ | $10$ | $11$ | $12$ |
| Level $4$ | $3$ | $7$ | $10$ | $13$ | $14$ |
| Level $5$ | $4$ | $8$ | $11$ | $13$ | $15$ |
| Level $6$ | $5$ | $9$ | $12$ | $14$ | $15$ |
| Level $7$ | $1$ | $10$ | $15$ | $16$ | $17$ |
| Level $8$ | $2$ | $8$ | $14$ | $16$ | $18$ |

Further we show that $18$ is indeed the smallest possible number of problems that is sufficient. Denote by $a_i$ the number of problems that are common for $i$ levels. As there are in total $40$ problems then

$$a_1+2a_2+3a_3+4a_4+5a_5+6a_6+7a_7+8a_8=40 \tag{1}$$

If we consider all the pairs of these $40$ problems then at most $\frac{8\cdot7}{2}=28$ of them can be equal. Each problem that is common for $i$ levels defines $\binom{i}{2}$ such pairs, therefore

$$\binom{2}{2}a_2+\binom{3}{2}a_3+\binom{4}{2}a_4+\binom{5}{2}a_5+\binom{6}{2}a_6+\binom{7}{2}a_7+\binom{8}{2}a_8\leq 28 \tag{2}$$

We must prove that $a_1+a_2+\cdots+a_8\geq 18$ which given $(1)$ is equivalent to

$$a_2+2a_3+3a_4+4a_5+5a_6+6a_7+7a_8\leq 22 \tag{3}$$

From $(1)$ we can also get that

$$2a_2+3a_3+4a_4+5a_5+6a_6+7a_7+8a_8\leq 40 \tag{4}$$

By adding $(4)$ and $(2)$ and dividing the result by $3$ we obtain

$$a_2+2a_3+\frac{10}{3}a_4+5a_5+7a_6+\frac{28}{3}a_7+12a_8\leq 22\frac{2}{3} \tag{5}$$

$(3)$ then is a trivial consequence of $(5)$ (coefficients for $a_i$ in $(5)$ are greater or equal than those in $(3)$ and the result for the expression in $(3)$ has to be an integer).



# <lo-sample/> WW.BW.2011.C10

In a group of $n$ people everyone has at least $k$ friends. Each day every member of the group shares with all his friends all the news that he received in the previous days. Suppose that if some information is revealed to any member of the group, then after some number of days all the members will eventually know the news. Prove that actually all the members know the news after at most $3n/k$ days.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By a path between members $A$ and $B$ we mean a sequence $A=A_0,A_1,A_2,\ldots,A_d=B$, where $A_i,A_{i+1}$ are friends for $i=0,1,2\ldots,d-1$. The smallest possible number $d$ in such a sequence will be called the distance between $A$ and $B$. By assumption, for any two members there exists a path between them. We need to show that the distance between any two members is at most $3n/k$.

Take any two members $A,B$ and let $A=A_0,A_1,A_2,\ldots,A_t=B$ be the shortest path between them. Then for all $0\leq i<j\leq t$ the distance between $A_i$ and $A_j$ is equal to $j-i$. This in turn implies that the distance between a friend of $A_i$ and a friend of $A_j$ is at least $j-i-2$.

Now for $i=0,1,2,\ldots,t$ let $F_i$ be the set of all friends of $A_i$. Then, by the observation from the previous paragraph, the $[t/3]+1$ sets $F_0,F_3,F_6,\ldots$ are pairwise disjoint. But each of these sets consists of at least $k$ people. It follows that $([t/3]+1)k\leq n$ and $t/3\cdot k\leq n$. Hence $t\leq 3n/k$, and the solution is complete.



# <lo-sample/> WW.BW.2011.C11

There are $2011$ people in a city. For some period of time every day a group of at least $4$ people went to a restaurant to have dinner. No group of $3$ people went together to more than one dinner. Prove that there exists a group of $24$ people such that at every dinner there was a person not belonging to this group.

<small>

* domain:Comb
* source:Poland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We can assume that at every dinner there were *exactly* $4$ people (just remove the surplus people from every dinner, which does not affect the condition that no group of $3$ people went together to two different dinners, and can only make the task of finding a suitable $24$-people group harder).

Consider a group $A$ with the greatest possible cardinality such that at every dinner there was a person not from $A$. Assume there are $m$ people in $A$. It is sufficient to show that $m \geq 24$.

By the definition of $A$, for every person $p \notin A$ there exists a group $G_p \subset A \cup \{p\}$ of $4$ people which went to the restaurant together one day. But $G_p \not\subset A$, so there are exactly $3$ elements in $A \cap G_p$. In other words, every $G_p$ consists of $3$ people from $A$ and the person $p$. Also, for different people $p_1,p_2 \notin A$ we obtain distinct intersections $A \cap G_{p_1}, A \cap G_{p_2}$ — otherwise the groups $G_{p_1},G_{p_2}$ would have $3$ people in common, which by our assumptions would mean that $G_{p_1}=G_{p_2}$, but this is not possible, since $p_1 \in G_{p_1}$ and $p_1 \notin G_{p_2}$.

Thus the number of people not in $A$ (equal to $2011-m$) does not exceed the number of $3$-element subsets of $A$:

$$2011 \leq m+\binom{m}{3}=\frac{1}{6}(6m+m(m-1)(m-2))=\frac{1}{6}m(m^2-3m+8).$$

The right hand side is increasing for $m \geq 1$ and is equal to $1794$ for $m=23$. Therefore $m \geq 24$, as desired.



# <lo-sample/> WW.BW.2011.C12

Two persons play the following game with positive integers. The initial number is $2011^{2011}$. Each move consists of subtraction by an integer between $1$ and $2010$ inclusive, or division by $2011$, rounding down when necessary. The player who obtains a non-positive integer wins. Who will win this game: the first player or the second?

<small>

* domain:Comb
* source:Russia
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:The second player wins

</small>

## Solution-1

**Answer:** the second player wins.

Though the problem is taken from the recent article (*A. Guo.* Winning strategies for aperiodic subtraction games // arXiv: 1108.1239v2), it could be known for the smaller numbers, say, for $2$ instead of $2011$.

The initial numbers $N$ for which the second player has a winning strategy are those ones that have odd numbers of trailing $0$’s in base $2011$ (i.e. if the biggest power of $2011$ that divides $N$ is odd). The main difficulty of the problem is to invent this answer. The proof is trivial: each move of the first player makes this biggest power to be even, and after that the second player can make this power odd by a suitable move.



# <lo-sample/> WW.BW.2011.C13

A deck consists of $3n$ cards, $n$ each colored red, green and blue in denominations $1$ through $n$. We choose a subset $S$ of the denominations and deal all cards of the chosen denominations into three equal size hands to players designated red, green and blue in such a way that no player receives a card of her own color. Prove that the number of deals for which the denominations appearing in the red player’s hand are $1, 2, \ldots, k$ equals $\binom{n}{k}\binom{2k}{k}$. (So it doesn’t depend of the size of $S$.)

<small>

* domain:Comb
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The source: *D. Callan.* A Combinatorial Interpretation for an Identity of Barrucand // Journal of Integer Sequences, Vol. 11 (2008), Article 08.3.

Partition the set of denominations $D=\{1,2,\ldots,k\}$ occurring in red’s hand into three blocks: $A$, those appearing on both blue and green cards (in red’s hand); $B$, those appearing on blue cards only; $C$, those appearing on green cards only. Set $|A|=a$, $|B|=b$, $|C|=c$. Thus $a+b+c=k$ and $2a+b+c$ is the size of each hand. This implies that the number of denominations not in $\{1,2,\ldots,k\}$ but involved in the deal is $a$; call this set $E$. The green cards with denominations in $B\cup E$ must occur in blue’s hand. This accounts for $|B\cup E|=a+b$ cards in blue’s hand and so the rest of her hand must consist of $a+c$ red cards. Thus the deal is determined by a choice of the sets $A$ and $B$ ($C$ is then determined), the set $E$, and a choice of $a+c$ red cards (from the $k+a$ available) for blue’s hand. These choices are counted by the sum over nonnegative $a$ and $b$ of the product

$$\binom{k}{a}_{\text{[choose }A\text{]}}\times\binom{k-a}{b}_{\text{[choose }B\text{]}}\times\binom{n-k}{a}_{\text{[choose }E\text{]}}\times\binom{k+a}{a+c}_{\text{[choose red cards for blue’s hand ]}}.$$

This sum can be written

$$\sum_{a\geq 0}\binom{k}{a}\binom{n-k}{n-k-a}\sum_{b\geq 0}\binom{k-a}{b}\binom{k+a}{k-b}.$$

The inner sum equals $\binom{2k}{k}$, independent of $a$ (we have $k-a$ candies and $k+a$ toffees and want to choose $k$ sweeties), and then the first sum equals $\binom{n}{n-k}$.



# <lo-sample/> WW.BW.2011.C14

Let $N$ be a positive integer. Assume the integers $w_i$, for $1 \leq i \leq N^3$, and $x_j, y_j, z_j$, for $1 \leq j \leq 2N^2$, satisfy $1 \leq w_i \leq 2$ and $1 \leq x_j, y_j, z_j \leq N$. Prove that there exist integers, $g(v) \leq h(v)$, for $v \in \{w,x,y,z\}$, such that

$$\sum_{j=g(w)}^{h(w)} w_j = \sum_{j=g(x)}^{h(x)} x_j = \sum_{j=g(y)}^{h(y)} y_j = \sum_{j=g(z)}^{h(z)} z_j.$$

<small>

* domain:Comb
* source:Sweden
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We restore symmetry to the problem by supposing the existence of positive integers $a,b,c,d$ such that

$$\begin{aligned}
1 &\leq x_1,\ldots,x_{bcd} \leq a, & 1 &\leq y_1\ldots,y_{acd} \leq b,\\
1 &\leq z_1,\ldots,z_{abd} \leq c, & 1 &\leq w_1,\ldots,w_{abc} \leq d.
\end{aligned}$$

The original problem follows if we take $a=b=c=N$ and $d=2$.

There will now be no loss of generality in assuming $\sum w_j$ to be the smallest of the four sums. For every integer $1 \leq m \leq abc$, there will thus exist a number $p(m)$ such that

$$0 \leq \sum_{j=1}^{p(m)} x_j-\sum_{i=1}^{m} w_i \leq a-1.$$

Consider the numbers

$$\sum_{j=1}^{p(m)} x_j-\sum_{i=1}^{m} w_i;\quad 0 \leq m \leq abc.$$

Because these $abc+1$ numbers take one of $a$ possible values, the Pigeonhole Principle asserts that at least $bc+1$ of them are equal. Denote the set of these $m$ by $S_1$.

Now proceed similarly for the numbers $y_j$. For every integer $m \in S_1$, there will exist a number $q(m)$ such that

$$0 \leq \sum_{j=1}^{q(m)} y_j-\sum_{i=1}^{m} w_i \leq b-1.$$

These numbers, $bc+1$ or more, thus take on one of $b$ possible values, so at least $c+1$ of them are equal. Denote the set of these $m$ by $S_2$.

Finally, with the aid of the $z$-variables, construct a set $S_3$, consisting of at least two elements $l$ and $m$, $l<m$, for which the sums

$$0 \leq \sum_{j=1}^{r(m)} z_j-\sum_{i=1}^{m} w_i \leq c-1$$

are equal.

Now, $l$ and $m$ belong to $S_1$, so that

$$\sum_{j=1}^{p(l)} x_j-\sum_{i=1}^{l} w_i=\sum_{j=1}^{p(m)} x_j-\sum_{i=1}^{m} w_i,$$

which is equivalent to

$$\sum_{i=l+1}^{m} w_i=\sum_{j=p(l)+1}^{p(m)} x_j.$$

Similarly, we show

$$\sum_{i=l+1}^{m} w_i=\sum_{j=p(l)+1}^{p(m)} x_j=\sum_{j=q(l)+1}^{q(m)} y_j=\sum_{j=r(l)+1}^{r(m)} z_j.$$



# <lo-sample/> WW.BW.2011.G1

Let $E$ be an interior point in the convex quadrilateral $ABCD$. Let $F,G$, $H$, and $I$ be points opposite the quadrilateral with respect to the lines $AB$, $BC$, $CD$, and $DA$, respectively such that $\triangle ABF\sim\triangle DCE$, $\triangle BCG\sim\triangle ADE$, $\triangle CDH\sim\triangle BAE$, and $\triangle DAI\sim\triangle CBE$. Let $P$, $Q$, $R$, and $S$ be the projections of $E$ on the lines $AB$, $BC$, $CD$, and $DA$, respectively. Prove that if the quadrilateral $PQRS$ is cyclic, then

$$EF\cdot CD=EG\cdot DA=EH\cdot AB=EI\cdot BC.$$

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We consider oriented angles modulo $180^\circ$. From the cyclic quadrilaterals $APES$, $BQEP$, $PQRS$, $CREQ$, $DSER$ and $\triangle DCE\sim\triangle ABF$ we get

$$\begin{aligned}
\angle AEB&=\angle EAB+\angle ABE=\angle ESP+\angle PQE\\
&=\angle ESR+\angle RSP+\angle PQR+\angle RQE\\
&=\angle ESR+\angle RQE=\angle EDC+\angle DCE\\
&=\angle DEC=\angle AFB,
\end{aligned}$$

so the quadrilateral $AEBF$ is cyclic. By Ptolemy we then have

$$EF\cdot AB=AE\cdot BF+BE\cdot AF.$$

This transforms by $AB:BF:AF=DC:CE:DE$ into

$$EF\cdot CD=AE\cdot CE+BE\cdot DE.$$

![](WW.BW.2011.G1A.png)

Since the expression on the right of this equation is invariant under cyclic permutation of the vertices of the quadrilateral $ABCD$, the asserted equation follows immediately.



# <lo-sample/> WW.BW.2011.G2

Let $P$ be a point inside a square $ABCD$ such that $PA:PB:PC$ is $1:2:3$. Determine the angle $\angle BPA$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$135^\circ$

</small>

## Solution-1

*First Solution.*

Rotate the triangle $ABP$ by $90^\circ$ around $B$ such that $A$ goes to $C$ and $P$ is mapped to a new point $Q$. Then $\angle PBQ=\angle PBC+\angle CBQ=\angle PBC+\angle ABP=90^\circ$. Hence the triangle $PBQ$ is an isosceles right-angled triangle, and $\angle BQP=45^\circ$. By Pythagoras $PQ^2=2PB^2=8AP^2$. Since $CQ^2+PQ^2=AP^2+8AP^2=9AP^2=PC^2$, by the converse Pythagoras $PQC$ is a right-angled triangle, and hence

$$\angle BPA=\angle BQC=\angle BQP+\angle PQC=45^\circ+90^\circ=135^\circ.$$

![](WW.BW.2011.G2A.png)


## Solution-2

*Second Solution.*

Let $X$ and $Y$ be the feet of the perpendiculars drawn from $A$ and $C$ to $PB$. Put $x=AX$ and $y=XP$. Suppose without loss of generality that $PA=1$, $PB=2$, and $PC=3$. Since the right angled triangles $ABX$ and $BCY$ are congruent, we have $BY=x$ and $CY=2+y$. Applying Pythagoras’ Theorem to the triangles $APX$ and $PYC$, we get

$$x^2+y^2=1 \qquad\text{and}\qquad (2-x)^2+(2+y)^2=9.$$

Substituting the former equation into the latter, we infer $x=y$, which in turn discloses $\angle BPA=135^\circ$.

![](WW.BW.2011.G2B.png)



# <lo-sample/> WW.BW.2011.G3

Let $ABC$ be an acute triangle and $D$ an interior point of its side $AC$. We call a side of the triangle $ABD$ *friendly* if the excircle of $ABD$ tangent to that side has its centre on the circumcircle of $ABC$. Prove that there are exactly two friendly sides of $ABD$ if and only if $BD=CD$.

<small>

* domain:Geom
* source:Estonia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $E$, $F$, and $G$ be the centres of excircles touching $BD$, $AD$, and $AB$ respectively, and let $\Gamma$ be the circumcircle of $ABC$. For proving the assertion of the problem, we will show that $F$ and $G$ cannot both lie on $\Gamma$ and that

$$BD=CD \iff E\in\Gamma \iff F\in\Gamma.$$

![](WW.BW.2011.G3A.png)

1.) As $AF$ and $AG$ are bisectors of the two complementary angles of $BAD$, the point $A$ lies on the segment $FG$. Thus, only one of the two rays $AF$ and $AG$ can cut the circle $\Gamma$ again, and therefore only one of $F$ and $G$ can lie on $\Gamma$.

2.) To show that $BD=CD$ iff $E\in\Gamma$, we note that $E$ lies on $\Gamma$ iff $\angle EAC=\angle EBC$. Since

$$\begin{aligned}
\angle EAC &= \tfrac12\angle BAD=\tfrac12(180^\circ-\angle ADB-\angle DBA)=\\
&= \tfrac12(180^\circ-(180^\circ-2\angle BDE)-(180^\circ-2\angle EBD))=\\
&= \angle BDE+\angle EBD-90^\circ=90^\circ-\angle DEB,
\end{aligned}$$

we see that $E\in\Gamma$ is equivalent to $\angle EBC=90^\circ-\angle DEB$, i.e. $BC$ and $DE$ being perpendicular. Since $DE$ is the bisector of $BDC$, this occurs iff $BD=CD$.

3.) It remains to show that $BD = CD$ iff $F \in \Gamma$. The point $F$ lies on $\Gamma$ iff $\angle AFB = \angle DCB$. Using the fact that

$$\angle BAF = \angle BAD + \frac{1}{2}(180^\circ - \angle BAD) = \frac{1}{2}(180^\circ + \angle BAD),$$

we compute

$$\begin{aligned}
\angle AFB &= 180^\circ - \angle FBA - \angle BAF =\\
&= \frac{1}{2}(180^\circ - \angle DBA - \angle BAD) = \frac{1}{2}\angle ADB = \frac{1}{2}(\angle DCB + \angle CBD).
\end{aligned}$$

Thus $\angle AFB = \angle DCB$ is equivalent to $\angle DCB = \angle CBD$, or $BD = CD$.

### Remark

The claim holds in the case of right or obtuse triangles, too. The problem with the above proof is that if $\angle ABC > 90^\circ$, then the point $E$ may fall inside triangle $ABC$, whence the equality $\angle CAE = \angle CBE$ is no longer equivalent to $E \in \Gamma$. Nevertheless, one can show that if $BD = CD$, then $E$ must lie outside triangle $ABC$, extending the validity of the claim to the obtuse case, too.



# <lo-sample/> WW.BW.2011.G4

Let $AB$ and $CD$ be two diameters of the circle $\mathcal C$. For an arbitrary point $P$ on $\mathcal C$, let $R$ and $S$ be the feet of the perpendiculars from $P$ to $AB$ and $CD$, respectively. Show that the length of $RS$ is independent from the choice of $P$.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $O$ be the centre of $\mathcal{C}$. Then $P$, $R$, $S$, and $O$ are points on a circle $\mathcal{C}'$ with diameter $OP$, equal to the radius of $\mathcal{C}$. The segment $RS$ is a chord in this circle subtending the angle $AOC$ or its supplementary angle. Since the angle as well as radius of $\mathcal{C}'$ are independent of $P$, so is $RS$.

![](WW.BW.2011.G4A.png)



# <lo-sample/> WW.BW.2011.G5

Let $\mathcal A$ and $\mathcal B$ be two circles, external to each other. Let $\ell$ be a line not meeting the circles. For any point $X$ on $\ell$, let $E$ be a point of contact of a tangent to $\mathcal A$ through $X$, and $F$ a point of contact of a tangent to $\mathcal B$ through $X$. Find the position of $X$ on $\ell$ such that $EX+FX$ is minimized.

<small>

* domain:Geom
* source:Finland
* questionType:QTY_ConstructExample
* responseFormat:RSP_SolutionFull
* answer:$X$ is the intersection of $\ell$ and $MN$, where $C$, $D$ are the projections of the centres $A$, $B$ of the circles onto $\ell$; $M$ on $CA$ and $N$ on $DB$ lie on different sides of $\ell$; $CM$ and $DN$ equal the tangent lengths from $C$ to $\mathcal A$ and from $D$ to $\mathcal B$

</small>

## Solution-1

Denote the centres of $\mathcal{A}$ and $\mathcal{B}$ by $A$ and $B$, respectively. Let $C$ and $D$ be the feet of the perpendiculars from $A$ and $B$ to $\ell$. Let $G$ be a point of contact of $\mathcal{A}$ and a tangent to $\mathcal{A}$ from $C$. Define $H$ similarly on $\mathcal{B}$.

![](WW.BW.2011.G5A.png)

Now, by Pythagoras,

$$XE^2=AX^2-AE^2=XC^2+CA^2-AE^2=XC^2+AG^2+GC^2-AE^2=XC^2+CG^2.$$

Now choose a point $M$ on $CA$ such that $CM=CG$. ($M$ is a point of intersection of $CA$ and the circle with center $C$ through $G$). Then $XE=XM$. Similarly, if $N$ is the point on $DB$ such that $DN=DH$ and $M$, $N$ lie on different sides of $\ell$, then $XF=XN$. So minimizing $EX+FX$ is equivalent to minimizing $MX+XN$. Clearly, if $P$ is the point of intersection of the lines $\ell$ and $MN$, then $P$ solves the problem.



# <lo-sample/> WW.BW.2011.G6

A *circulator* is an instrument which draws the circumcircle of three given points in the plane (if the points happen to be collinear, it draws the line through them). Is it possible to construct, only with the help of a circulator, the centre of a given circle?

<small>

* domain:Geom
* source:Germany
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

No, it is not: for suppose you have an algorithm that constructs the centre of the given circle $\gamma$ such that each step of the algorithm consists in choosing three points and constructing their circumcircle. Consider some arbitrary circle $\Omega$ different from $\gamma$. Invert $\gamma$ in $\Omega$ to get a new circle $\gamma'$. If we apply our algorithm to $\gamma'$, then on one the hand we construct the centre of $\gamma'$, and on the other hand we construct the image of the centre of $\gamma$ under the inversion, since every step of the algorithm commutes with the inversion. Thus the centre of $\gamma$ is mapped to the centre of $\gamma'$ by the inversion, yielding a contradiction since $\Omega$ was arbitrary and inversion does not in general map the centre of a circle to the centre of its image.



# <lo-sample/> WW.BW.2011.G7

Let $a$, $b$, and $c$ be the lengths of the sides of a triangle, $R$ the radius of its circumcircle, and $r$ the radius of its incircle. Prove that

$$\frac{Rr}{(a+b+c)^2}\leq\frac{1}{54}.$$

<small>

* domain:Geom
* source:Latvia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We use the identities $2S=(a+b+c)r$ and $\frac{abc}{4S}=R$, where $S$ denotes the area of the triangle. Multiplying them we obtain

$$\frac{abc}{2}=Rr(a+b+c)=\frac{Rr}{(a+b+c)^2}\cdot(a+b+c)^3.$$

It remains to show that $(a+b+c)^3\geq 27abc$. This follows directly from AM-GM inequality.



# <lo-sample/> WW.BW.2011.G8

The incircle of a triangle $ABC$ touches the sides $BC$, $CA$, $AB$ at $D$, $E$, $F$, respectively. Let $G$ be a point on the incircle such that $FG$ is a diameter. The lines $EG$ and $FD$ intersect at $H$. Prove that $CH\parallel AB$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We work in the opposite direction. Suppose that $H'$ is the point where $DF$ intersect the line through $C$ parallel to $AB$. We need to show that $H'=H$. For this purpose it suffices to prove that $E$, $G$, $H'$ are collinear, which reduces to showing that if $G'\ne E$ is the common point of $EH'$ and the incircle, then $G'=G$.

![](WW.BW.2011.G8A.png)

Note that $H'$ and $B$ lie on the same side of $AC$. Hence $CH'\parallel AB$ gives $\angle ACH'=180^\circ-\angle BAC$. Also, some homothety with center $D$ maps the segment $BF$ to the segment $CH'$. Thus the equality $BD=BF$ implies that $CH'=CD=CE$, i.e. the triangle $ECH'$ is isosceles and

$$\angle H'EC=\frac12(180^\circ-\angle ECH')=\frac12\angle BAC.$$

But $G'$ and $H'$ lie on the same side of $AC$, so $\angle G'EC=\angle H'EC$ and consequently

$$\angle G'FE=\angle G'EC=\angle H'EC=\frac12\angle BAC$$

so that

$$\angle G'FA=\angle G'FE+\angle EFA=\frac12\angle BAC+\frac12(180^\circ-\angle FAE)=90^\circ.$$

Hence $FG'$ is a diameter of the incircle and the desired equality $G'=G$ follows.

### Remark

A similar proof also works in the forward direction: one may compute $\angle EHD=\frac12\angle ACB$. Hence $H$ lies on the circle centred at $C$ that passes through $D$ and $E$. Consequently the triangle $EHC$ is isosceles, wherefore

$$\angle ECH=180^\circ-2\angle GEC=180^\circ-\angle BAC.$$

Thus the lines $AB$ and $CH$ are indeed parallel.



# <lo-sample/> WW.BW.2011.G9

Let $ABCD$ be a convex quadrilateral such that $\angle ADB=\angle BDC$. Suppose that a point $E$ on the side $AD$ satisfies the equality

$$AE\cdot ED+BE^2=CD\cdot AE.$$

Show that $\angle EBA=\angle DCB$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $F$ be the point symmetric to $E$ with respect to the line $DB$. Then the equality $\angle ADB=\angle BDC$ shows that $F$ lies on the line $DC$, on the same side of $D$ as $C$. Moreover, we have $AE\cdot ED<CD\cdot AE$, or $FD=ED<CD$, so in fact $F$ lies on the segment $DC$.

![](WW.BW.2011.G9A.png)

Note now that triangles $DEB$ and $DFB$ are congruent (symmetric with respect to the line $DB$), so $\angle AEB=\angle BFC$. Also, we have

$$BE^2=CD\cdot AE-AE\cdot ED=AE\cdot(CD-ED)=AE\cdot(CD-FD)=AE\cdot CF.$$

Therefore

$$\frac{BE}{AE}=\frac{CF}{BE}=\frac{CF}{BF}.$$

This shows that the triangles $BEA$ and $CFB$ are similar, which gives $\angle EBA=\angle FCB=\angle DCB$, as desired.



# <lo-sample/> WW.BW.2011.G10

Let $\Gamma$ be a circle, and $A$ a point outside $\Gamma$. For a point $B$ on $\Gamma$, let $C$ be the third vertex of the equilateral triangle $ABC$ (with vertices $A$, $B$ and $C$ going clockwise). Find the path traced out by $C$ as $B$ moves around $\Gamma$.

<small>

* domain:Geom
* source:South Africa
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The circle equal to $\Gamma$ with centre $O'$, where $O$ is the centre of $\Gamma$ and $AOO'$ is the equilateral triangle (clockwise)

</small>

## Solution-1

Let $\Gamma$ have centre $O$ and radius $r$. Let $O'$ be the third vertex of the equilateral triangle $AOO'$ (clockwise). Then the locus of $C$ is a circle with centre $O'$ and radius $r$: for consider the triangles $AOB$ and $AO'C$. Then $AO=AO'$ and $BA=CA$ (by construction: equilateral triangles) and $\angle BAO=60^\circ-\angle O'AB=\angle CAO'$. So the two triangles are congruent (two sides and an included angle) and hence $BO=CO'$. Thus $C$ lies on a circle with centre $O'$ and radius $r$.

### Remarks

If $B$ happens to lie on the line $OA$, this solution involves the consideration of degenerate triangles, but in an unproblematic way.

Changing “clockwise” to “anticlockwise” simply reflects the locus across $OA$.

The same argument applies, with only minor changes, if $A$ lies inside or even on the circle.

The result may also be easily established using complex numbers: we may assume that $\Gamma$ has its centre at the origin and unit radius, and that $A$ is given by the complex number $a$. If $B$ is given by $z$ (on the circle) and $C$ by $z'$, then $z'-z=(a-z)e^{i\pi/3}$. It follows that $|z'-ae^{i\pi/3}|=|z|\cdot|1-e^{i\pi/3}|=1$, showing that $z'$ moves round a circle of radius $1$ with centre at $ae^{i\pi/3}$.



# <lo-sample/> WW.BW.2011.G11

Suppose that the quadrilateral $ABCD$ satisfies $\angle ABD=30^\circ$, $\angle CDB=20^\circ$ and $\angle BCA=\angle ACD=40^\circ$. Determine $\angle DAC$.

<small>

* domain:Geom
* source:South Africa
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$100^\circ$

</small>

## Solution-1

Let $E$ be the intersection point of the diagonals $AC$ and $BD$. Let $EF$ be the bisector of $\angle DEC$, with $F$ on $DC$.

![](WW.BW.2011.G11A.png)

Then the triangles $BEC$ and $CFE$ are congruent ($EFCB$ is a kite). So $EF = EB = EA$, and $ADFE$ is a kite. It follows that $\angle DAC = 100^\circ$.



# <lo-sample/> WW.BW.2011.G12

The side of a triangle is subdivided by the bisector of its opposite angle into two segments of lengths $1$ and $3$. Determine all possible values of the area of that triangle.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All values in $(0,3]$

</small>

## Solution-1

Call the triangle $ABC$ and let $AP$ a the angle bisector, with $P$ on $BC$, $BP=3$ and $CP=1$. By the Angle Bisector Theorem, we get $\frac{AB}{AC}=3$. Fixing the points $B$ and $C$, the locus of all points $A$ satisfying this is an Apollonius circle, whose centre lies on the line $BC$. This circle passes through $P$ itself and a point on $BC$, that lies $2$ units beyond $C$. Consequently that circle has radius $\frac{3}{2}$.

![](WW.BW.2011.G12A.png)

It is clear that the maximal height of the triangle, as measured from the base line $BC$ of length $4$, is $\frac{3}{2}$, but that there is no minimal height. The area of the triangle may therefore take any positive value that is at most $3$.



# <lo-sample/> WW.BW.2011.G13

Two disks are placed inside a square. What is the maximal proportion of the square that can be covered by the disks, if they are not permitted to overlap? Is it possible to cover more if overlap is allowed?

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\pi\left(\frac92-3\sqrt2\right)$; yes, it is possible to cover more with an overlap

</small>

## Solution-1

Suppose the square has side length $1$ and centre $C$. Denote the radii of the two disks by $x$ and $y$ and the distance between their centres by $d$. The centres of the circles are then restricted within two squares centred at $C$ of sides $1-2x$ and $1-2y$, respectively. The farthest they can be from each other is then the length of the diagonal of a square of side length $1-x-y$. Since of course their minimal distance is $x+y$, we get the inequality

$$x+y\leq d\leq \sqrt{2}(1-x-y),$$

which leads to

$$0\leq x+y\leq \frac{\sqrt{2}}{1+\sqrt{2}}=2-\sqrt{2}.$$

At the same time, we obviously have $0\leq x,y\leq \frac12$. Interpreting these constraints geometrically, it is clear that the area covered by the disks is maximized by $x=\frac12$, $y=\frac32-\sqrt{2}$ (or vice versa):

$$\pi(x^2+y^2)\leq \pi\left(\left(\tfrac12\right)^2+\left(\tfrac32-\sqrt{2}\right)^2\right)=\pi\left(\tfrac92-3\sqrt{2}\right).$$

This maximum is attained when the larger circle is inscribed in the square, and the smaller one fits in one of the four small gaps left over.

In order to cover a larger portion of the square, let, as before, the larger circle remain where it is, but exlarge the smaller circle slightly, so that it still touches the square on two sides, until its centre lies on the larger circle. Its radius will then be $\frac12-\frac14\sqrt{2}$. More than half of its interior lies outside the larger circle (because this is convex), so we have now covered, in addition to the larger circle, a portion of the square that has area at least

$$\frac{\pi}{2}\left(\tfrac12-\tfrac14\sqrt{2}\right)^2=\pi\left(\tfrac{\sqrt{2}}4-\tfrac14\right)^2>\pi\left(\tfrac32-\sqrt{2}\right)^2,$$

which is the area that was covered before by the smaller circle. We conclude that it is possible.



# <lo-sample/> WW.BW.2011.G14

Consider a right angled triangle $ABC$ with sides of length $3$, $4$, and $5$. Determine the greatest possible radius of a circle that is tangent to two among the lines $BC$, $CA$, and $CA$ and that in addition passes through at least one of the points $A$, $B$, and $C$.

<small>

* domain:Geom
* source:Sweden
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$15$

</small>

## Solution-1

Consider a general triangle $ABC$. Suppose we have a circle that touches the lines $AB$ and $AC$. Since it cannot also pass through the point $A$, we may suppose it passes through the point $C$. The centre of the circle will then lie either on the internal, or the external, bisector of the angle at $A$.

Assume the centre of the circle lies on the internal bisector. Then its radius is

$$r=b\tan\frac{A}{2}=2R\sin B\tan\frac{A}{2},$$

where $R$ denotes the circumradius. The maximal radius is obtained when $A\geq B\geq C$ (the expression $\frac{\sin x}{\tan\frac{x}{2}}=2\cos^2\frac{x}{2}$ is strictly decreasing for $0\leq x\leq 180^\circ$).

Assume now the centre of the circle lies on the external bisector. Then its radius is

$$s=b\tan\frac{B+C}{2}=\frac{2R\sin B}{\tan\frac{A}{2}}.$$

The maximal radius is obtained when $B\geq C\geq A$.

For the triangle at hand, $r$ is maximized by $b=4$ and $A=90^\circ$, which gives $r=4$, and $s$ by $b=5$ and $A$ the angle opposite the side of length $3$. Then $\tan A=\frac{3}{4}$, $\tan\frac{A}{2}=\frac{1}{3}$, which produces the greatest radius $s=15$, which is thus the answer.



# <lo-sample/> WW.BW.2011.N1

Let $\{x_n\}$ be a sequence of integers such that $x_0=a$, $x_1=3$ and

$$x_n=2x_{n-1}-4x_{n-2}+3 \text{ for all } n>1.$$

Determine the largest integer $k$ for which there exists a prime $p$ such that $p^k$ divides $x_{2011}-1$.

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=2011$

</small>

## Solution-1

Let $y_n=x_n-1$. Hence

$$y_n=x_n-1=2(y_{n-1}+1)-4(y_{n-2}+1)+3-1=2y_{n-1}-4y_{n-2}=2(2y_{n-2}-4y_{n-3})-4y_{n-2}=-8y_{n-3}$$

for all $n>2$. Hence

$$x_{2011}-1=y_{2011}=-8y_{2008}=\cdots=(-8)^{670}y_1=2^{2011}.$$

Hence $k=2011$.



# <lo-sample/> WW.BW.2011.N2

Determine all positive integers $d$ such that whenever $d$ divides an integer $n$, $d$ will also divide any integer $m$ having the same digits as $n$.

<small>

* domain:NT
* source:Denmark
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$d=1$, $d=3$, $d=9$

</small>

## Solution-1

**Answer:** $d=1$, $d=3$ or $d=9$.

It is known that $1$, $3$ and $9$ have the given property. Assume that $d$ is a $k$ digit number such that whenever $d$ divides an integer $n$, $d$ will also divide any integer $m$ having the same digits as $n$. Then there exists a $k+2$ digit number $10a_1a_2\ldots a_k$ which is divisible by $d$. Hence $a_1a_2\cdots a_k10$ and $a_1a_2\cdots a_k01$ are also divisible by $d$. Since $a_1a_2\cdots a_k10-a_1a_2\cdots a_k01=9$, $d$ divides $9$, and hence $d=1$, $d=3$ or $d=9$ as stated.



# <lo-sample/> WW.BW.2011.N3

Find all functions $f$ from the set of all positive integers to the same set such that, for all positive integers $a_1,\ldots,a_k$ with $k>0$, the sum $a_1+\cdots+a_k$ divides the sum $f(a_1)+\cdots+f(a_k)$.

<small>

* domain:NT
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(n)=an$, where $a$ is any positive integer

</small>

## Solution-1

**Answer:** All functions given by $f(n)=an$, $a\in\mathbb{N}$.

Suppose that $f$ is a function that satisfies the conditions of the problem. We claim that $f(n)=f(n-1)+f(1)$ for all integers $n>1$. Indeed, for any integer $m>n$, we have $m\mid f(n)+f(m-n)$ and $m\mid f(n-1)+f(1)+f(m-n)$ by conditions of the problem. Hence the difference $f(n)-(f(n-1)+f(1))$ is also divisible by $m$. As $m$ was arbitrary, this implies that $f(n)-(f(n-1)+f(1))$ is divisible by an infinite number of different integers, i.e., is equal to $0$. This completes the proof of the claim.

Easy induction now gives that necessarily $f(n)=nf(1)$. It remains to verify that all functions of the form $f(n)=an$ satisfy the conditions of the problem, which is straightforward.



# <lo-sample/> WW.BW.2011.N4

For any natural number $n$, denote by $N(n)$ the number of digits of $n$ and by $S(n)$ the sum of digits of $n$. (Assume that numbers do not start with zero.)

Which digits can occur in a natural number $n$ if $\frac{n}{S(n)}<\frac{m}{S(m)}$ for all other $m$ such that $N(m)=N(n)$?

<small>

* domain:NT
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$0$, $1$, $9$

</small>

## Solution-1

Let $n$ be fixed. Consider the number that is obtained by increasing or decreasing one of its digits by $i$, i.e., the number $n\pm bi$ where $b=10^k$ for some $k$. Then

$$
\begin{aligned}
\frac{n\pm bi}{S(n\pm bi)}>\frac{n}{S(n)}
&\iff \frac{n\pm bi}{S(n)\pm i}>\frac{n}{S(n)}\\
&\iff \frac{n\pm bi}{n}>\frac{S(n)\pm i}{S(n)}\\
&\iff 1\pm\frac{bi}{n}>1\pm\frac{i}{S(n)}\\
&\iff \pm\frac{bi}{n}>\pm\frac{i}{S(n)}\\
&\iff \pm b>\pm\frac{n}{S(n)}.
\end{aligned}
$$

The last inequality is equivalent to $\frac{n}{S(n)}<b$ in the case of plus and to $\frac{n}{S(n)}>b$ in the case of minus.

This shows that no number $n$ with the property described in the problem can contain digits $2$ through $8$. Otherwise, this digit could be both increased and decreased leading to contradictory conclusions since the ratio of the number and its sum of digits increases in both cases.

It remains to show that the numbers with the desired property can contain digits $0$, $1$, $9$. For that, we prove that $1099$ has the desired property. Let $n=\overline{d_3d_2d_1d_0}$ be an arbitrary $4$-digit number. For arbitrary positive integer $x$, denote $R(x)=\frac{x}{S(x)}$.

If $d_0<9$ then the last digit can be increased. As $d_3>0$ implies

$$
R(\overline{d_3d_2d_19})=\frac{1000d_3+100d_2+10d_1+9}{d_3+d_2+d_1+9}>1,
$$

we obtain $R(\overline{d_3d_2d_19})<R(n)$.

If $d_1<9$ then the tens digit can be increased. As

$$
R(\overline{d_3d_299})=\frac{1000d_3+100d_2+99}{d_3+d_2+9+9}>\frac{1000}{9+9+9+9}>\frac{1000}{100}=10,
$$

we obtain $R(\overline{d_3d_299})<R(\overline{d_3d_2d_19})$.

If $d_3>1$ then the thousands digit can be decreased. As

$$R(\overline{1d_299})=\frac{1000+100d_2+99}{1+d_2+9+9}<\frac{9000}{9}=1000,$$

we obtain $R(\overline{1d_299})<R(\overline{d_3d_299})$.

Finally if $d_2>0$ then the hundreds digit can be decreased. As

$$R(1099)=\frac{1099}{19}<100,$$

we obtain $R(1099)<R(1d_299)$. Consequently,

$$R(1099)\leq R(\overline{1d_299})\leq R(\overline{d_3d_299})\leq R(\overline{d_3d_2d_19})\leq R(n),$$

whereby all equalities hold simultaneously only if $n=1099$. This completes the proof.



# <lo-sample/> WW.BW.2011.N5

Find all triples $(a,b,c)$ of positive integers such that

$$a^{bc}+b^{ca}+c^{ab}=3abc.$$

<small>

* domain:NT
* source:Estonia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(1,1,1)$ and all permutations of $(1,2,3)$

</small>

## Solution-1

**Answer:** $(1,1,1)$, $(1,2,3)$, $(1,3,2)$, $(2,1,3)$, $(3,1,2)$, $(2,3,1)$, $(3,2,1)$.

Firstly, assume $a\geq 2$, $b\geq 2$, $c\geq 2$. W.l.o.g., let $c$ be the greatest among the three numbers. Then

$$a^{bc}+b^{ca}+c^{ab}\geq a^4+b^4+c^4>b^4+c^4\geq 2b^2c^2=2b\cdot c\cdot bc>3\cdot a\cdot bc.$$

Thus there are no solutions in this case.

It remains to study triples that contain $1$. W.l.o.g., let $a=1$. The equation reduces to

$$1+b^c+c^b=3bc.$$

Assume $b\geq 3$, $c\geq 3$. W.l.o.g., $c\geq b$, leading to

$$1+b^c+c^b\geq 1+b^3+c^3>c^3\geq 3\cdot b\cdot c.$$

Thus there are no solutions in this case either.

Now assume $b\geq 2$, $c\geq 2$ and one of the numbers is $2$. W.l.o.g. let $b=2$. The equation reduces to $1+2^c+c^2=6c$ which can be interpreted as a quadratic equation w.r.t. $c$ that leads to

$$c=3\pm\sqrt{9-(2^c+1)}.$$

Hence $8-2^c$ is a perfect square. The only candidates for this are $4$ and $0$ that give $c=2$ and $c=3$, respectively, but $c=2$ leads to contradiction (the above formula would give $c=1$ or $c=5$). The case $c=3$ gives the solution $(1,2,3)$ of the original equation. By symmetry, also $(1,3,2)$, $(2,1,3)$, $(2,3,1)$, $(3,1,2)$, $(3,2,1)$ are solutions.

If one of the numbers $b$ and $c$ is $1$ then, w.l.o.g., $b=1$. The equation reduces to $1+1+c=3c$ whence $c=1$. This gives the trivial solution $(1,1,1)$.



# <lo-sample/> WW.BW.2011.N6

Decide, whether there exists a set $M$ consisting of five integers such that for any integer $k$ not divisible by $5$ there exist $a,b\in M$ such that $a-b+k$ is divisible by $25$.

<small>

* domain:NT
* source:Germany
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** There does not exist such a set.

*Proof.* Assume that $M=\{a,b,c,d,e\}$ were such a set. As there are $20$ differences of distinct members from $M$ and $20$ residue classes modulo $25$ whose members are not divisible by $5$, the two lines

$$1,2,3,4,6,7,8,9,11,12,13,14,16,17,18,19,21,22,23,24$$

and

$$a-b,a-c,a-d,a-e,b-a,b-c,b-d,b-e,\ldots,e-d$$

contain the same numbers when considered modulo $25$. Taking products, we get

$$-1\equiv\prod_{x,y\in M,x\ne y}(x-y)\pmod{25}.$$

Note that this implies that no two members of $M$ are congruent modulo $5$. Setting

$$\Omega(x_1,x_2,x_3,x_4,x_5)=\prod_{1\leqslant i,j\leqslant 5,i\ne j}(x_i-x_j)$$

for all integers $x_1,\ldots,x_5$ the above congruence may be rewritten as

$$\Omega(a,b,c,d,e)\equiv-1\pmod{25}.$$

**Claim.** If $x_1,\ldots,x_5$ are integers no two of which are congruent modulo $5$, then

$$\Omega(x_1+5,x_2,x_3,x_4,x_5)-\Omega(x_1,x_2,x_3,x_4,x_5)$$

is a multiple of $25$.

To see this, we note that this difference is $\prod_{2\leqslant i<j\leqslant 5}(x_i-x_j)$ times

$$(x_1-x_2+5)^2\cdot\ldots\cdot(x_1-x_5+5)^2-(x_1-x_2)^2\cdot\ldots\cdot(x_1-x_5)^2.$$

The second factor is

$$\begin{aligned}
&\equiv\bigl((x_1-x_2)^2+10(x_1-x_2)\bigr)\cdot\ldots\cdot\bigl((x_1-x_2)^2+10(x_1-x_2)\bigr)-(x_1-x_2)^2\cdot\ldots\cdot(x_1-x_5)^2\\
&\equiv 10(x_1-x_2)\cdot\ldots\cdot(x_1-x_5)\cdot\Psi\pmod{25},
\end{aligned}$$

where $\Psi$ denotes the sum of all four product involving three of the numbers $x_1-x_2,\ldots,x_1-x_4$. So it suffices to show that $\Psi$ is divisible by $5$, and as the four differences $x_1-x_2,\ldots,x_1-x_4$ coincide modulo $5$ with the numbers $1,2,3,4$ we do indeed have

$$\Psi\equiv 1\cdot 2\cdot 3+1\cdot 2\cdot 4+1\cdot 3\cdot 4+2\cdot 3\cdot 4\equiv 50\equiv 0\pmod 5.$$

This concludes the proof of our claim. Note that as the function $\Omega$ is symmetric in its variables, a similar statement holds when $5$ is added not to $x_1$ but to any other of these variables. Applying this fact iteratedly and using symmetry again, we get

$$\Omega(a,b,c,d,e)\equiv\Omega(0,1,2,3,4)\equiv 82944\equiv 19\pmod{25},$$

whereby we have reached a contradiction. This solves our problem.

### Comment

Virtually the same proof also works if one replaces $5$ by any odd prime, but then the computations involved get quite a bit more difficult. It seems possible to solve this version of the problem by some lengthy case analysis as well, but we did not seriously try to do so.



# <lo-sample/> WW.BW.2011.N7

Determine all pairs $(p,q)$ of primes for which both $p^2+q^3$ and $q^2+p^3$ are perfect squares.

<small>

* domain:NT
* source:Germany
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(p,q)=(3,3)$

</small>

## Solution-1

**Answer:** There is only one such pair, namely $(p,q)=(3,3)$.

*Proof.* Let the pair $(p,q)$ be as described in the statement of the problem.

1.) First we show that $p\ne 2$. Otherwise, there would exist a prime $q$ for which $q^2+8$ and $q^3+4$ are perfect squares. Because of $q^2<q^2+8$, the second condition gives $(q+1)^2\leqslant q^2+8$ and hence $q\leqslant 3$. But for $q=2$ or $q=3$ the expression $q^3+4$ fails to be a perfect square. Hence indeed $p\ne 2$ and due to symmetry we also have $q\ne 2$.

2.) Next we consider the special case $p=q$. Then $p^2(p+1)$ is a perfect square, for which reason there exists an integer $n$ satisfying $p=n^2-1=(n+1)(n-1)$. Since $p$ is prime, this factorization yields $n=2$ and thus $p=3$. This completes the discussion of the case $p=q$.

3.) So from now on we may suppose that $p$ and $q$ are distinct odd prime. Let $a$ be a positive integer such that $p^2+q^3=a^2$, i.e. $q^3=(a+p)(a-p)$. If both factors $a+p$ and $a-p$ were divisible by $q$, then so were their difference $2p$, which is absurd. So by uniqueness of prime factorization we have $a+p=q^3$ and $a-p=1$. Subtracting these equations we learn $q^3=2p+1$. Due to symmetry we also have $p^3=2q+1$. Now if $p<q$, then $q^3=2p+1<2q+1=p^3$, which gives a contradiction, and the case $q<p$ is excluded similarly.

Thereby the problem is solved.



# <lo-sample/> WW.BW.2011.N8

Prove that there exist infinitely many natural numbers $n$ such that all prime factors of $n^2+1$ are less than $n$.

<small>

* domain:NT
* source:Latvia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It is true for all numbers $n=2a^2$ where $a>1$ and $a\equiv 1\pmod 5$.

If $n=2a^2$ then $n^2+1=4a^4+1=(2a^2+2a+1)(2a^2-2a+1)$. As $2a^2-2a+1<2a^2$ it remains to ensure that all prime factors of $2a^2+2a+1$ are less than $2a^2$. If $a\equiv 1\pmod 5$ then $2a^2+2a+1\equiv 0\pmod 5$ and therefore $2a^2+2a+1=5\cdot\frac{2a^2+2a+1}{5}$, both these factors are less than $2a^2$.



# <lo-sample/> WW.BW.2011.N9

An integer $n\geq 1$ is called balanced if it has an even number of prime divisors. Prove that there exist infinitely many positive integers $n$ such that among the numbers $n$, $n+1$, $n+2$ and $n+3$ there are exactly two balanced ones.

<small>

* domain:NT
* source:Poland
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We argue by contradiction. Choose $N$ so large that no $n \geq N$ obeys this property. Now we partition all integers $\geq N$ into maximal blocks of consecutive numbers which are either all balanced or not. We delete the first block from the following considerations, now starting from $N' > N$. Clearly, by assumption, there cannot meet two blocks with length $\geq 2$. It is also impossible that there meet two blocks of length $1$ (remember that we deleted the first block). Thus all balanced or all unbalanced blocks have length $1$. All other blocks have length $3$, at least.

**Case 1:** All unbalanced blocks have length $1$.

We take an unbalanced number $u > 2N' + 3$ with $u \equiv 1 \pmod 4$ (for instance $u = p^2$ for an odd prime $p$). Since all balanced blocks have length $\geq 3$, $u-3$, $u-1$, and $u+1$ must be balanced. This implies that $(u-3)/2$ is unbalanced, $(u-1)/2$ is balanced, and $(u+1)/2$ is again unbalanced. Thus $\{(u-1)/2\}$ is an balanced block of length $1$ — contradiction.

**Case 2:** All balanced blocks have length $1$.

Now we take a balanced number $b > 2N' + 3$ with $b \equiv 1 \pmod 4$ (for instance $b = p^2q^2$ for distinct odd primes $p,q$). By similar arguments, $(b-3)/2$ is balanced, $(b-1)/2$ is unbalanced, and $(b+1)/2$ is again balanced. Now the balanced block $\{(b-1)/2\}$ gives the desired contradiction.



# <lo-sample/> WW.BW.2011.N10

Find the smallest value of $k$ with the following property: Among any $k$ consecutive positive integers there exists a number $n$ such that the sum of all positive divisors of $n$ is even.

<small>

* domain:NT
* source:Poland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$k=3$

</small>

## Solution-1

We claim that $k=3$. Obviously $k=2$ is not enough: the numbers $1,2$ or $8,9$ have odd divisor sums.

Now suppose that the sum $\sigma(n)$ of all positive divisors of $n$ is odd. Consider a decomposition $n=2^r\cdot m$, where $r\geq 0$ and $m$ is an odd positive integer. Then the set of odd divisors of $n$ coincides with the set of odd divisors of $m$. Hence $\sigma(n)$ has the same parity as $\sigma(m)$. Also, $\sigma(m)$ has the same parity as the number of divisors of $m$, since all of them are odd. But the divisors of $m$ can be grouped into pairs $(d,m/d)$, where $d\leq \sqrt{m}$, except for the divisor $\sqrt{m}$ if it is an integer. It follows that the number of divisors of $m$ is odd if and only if $m$ is a perfect square. Hence the $\sigma(n)$ is odd if and only if $n$ is a perfect square or a perfect square multiplied by $2$.

Therefore, if three consecutive positive integers all have odd divisor sums, then each of them is either a perfect square or a perfect square multiplied by $2$. Thus at least two of these numbers are perfect squares or at least two are perfect squares multiplied by $2$. In both cases we obtain two distinct positive perfect squares with difference at most $2$, which is not possible. This proves that $k=3$ has the required property.



# <lo-sample/> WW.BW.2011.N11

All ten-digit numbers composed of digits $1$ and $2$ are divided by $1024$ (with the remainder). How many different reminders are obtained by these calculations?

<small>

* domain:NT
* source:Russia
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$1024$

</small>

## Solution-1

**Answer:** $1024$.

All the reminders are pairwise distinct, because it is not difficult to see that the difference between any two numbers have an odd digit and several zeroes at the end of its decimal representation. Therefore it is divisible by $10^k$, $0 \leq k \leq 9$, and the quotient is odd. Therefore the difference is divisible by $2^k$ and not by $2^{k+1}$, so it is not equal to $0$ modulo $1024$.



# <lo-sample/> WW.BW.2011.N12

Nonnegative integers $a$ and $b$ have the following property: $d(na)\geq d(nb)$ for each positive integer $n$ (where $d(k)$ is the number of divisors of $k$). Prove that $a$ is divisible by $b$.

<small>

* domain:NT
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $a=p_1^{\alpha_1}\ldots p_m^{\alpha_m}$, $b=p_1^{\beta_1}\ldots p_m^{\beta_m}$ be the prime decompositions of these numbers (we assume that some $\alpha_k$, $\beta_k$ can be equal to $0$). Let us check that for each $k$ $\alpha_k \geq \beta_k$. Indeed, if the inequality does not hold for some $k$, say, $\alpha_1<\beta_1$, then for $n=p_2^s\ldots p_m^s$ we have

$$1\leq \frac{d(na)}{d(nb)}=\frac{\alpha_1(s+\alpha_2)\ldots(s+\alpha_m)}{\beta_1(s+\beta_2)\ldots(s+\beta_m)}$$

For big $s$ this fraction is closed to $\frac{\alpha_1}{\beta_1}<1$. A contradiction.



# <lo-sample/> WW.BW.2011.N13

A number $N$, written in decimal notation, consists of $2011$ digits. All the digits are $1$, except the middle digit. If $N$ is divisible by $13$, find the middle digit.

<small>

* domain:NT
* source:South Africa
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:$2$

</small>

## Solution-1

Suppose the middle digit is $X$.
Since $1001$ is divisible by $13$, so is $111 \times 1001 = 111111$. Noting that $2011 = 6 \times 334 + 7$, by taking off blocks of $111111$ from $N$ we deduce that $111X111$ is divisible by $13$.

Now reduce the number further by subtracting multiples of $1001$, obtaining multiples of $13$ at every step:

$111X111 \to 11(X-1)111 \to 1(X-1)011 \to (X-1)001 \to (X-2)00$ is divisible by $13$. So $X=2$.



# <lo-sample/> WW.BW.2011.N14

Find all integer solutions to the equation

$$2x^3-y^2=3.$$

<small>

* domain:NT
* source:Sweden
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no integer solutions

</small>

## Solution-1

Consider the equation modulo $8$. Then $y^2\equiv 0,1,4\pmod 8$. This means $2x^3\equiv 3,4,7\pmod 8$ all of which are impossible. The equation lacks a solution.
