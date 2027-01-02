# <lo-sample/> WW.BW.2012.A1

Let $a$, $b$, $c$ be positive numbers such that $abc = 1$. Prove the inequality

$$\frac{1}{5ab + 5a + bc + c} + \frac{1}{5bc + 5b + ca + a} + \frac{1}{5ca + 5c + ab + b} \leq \frac{1}{4}.$$

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $abc=1$, then $ab+c\geq 2$, $a+bc\geq 2$, etc. Therefore

$$\begin{aligned}
&\frac{1}{5ab+5a+bc+c}+\frac{1}{5bc+5b+ca+a}+\frac{1}{5ca+5c+ab+b}\\
&\qquad\leq\frac{1}{4ab+4a+4}+\frac{1}{4bc+4b+4}+\frac{1}{4ca+4c+4}.
\end{aligned}$$

Applying the equality $abc=1$ we will check that the last sum equals $\frac{1}{4}$:

$$\begin{aligned}
\frac{1}{4ab+4a+4}&\text{ — leave as it is,}\\
\frac{1}{4bc+4b+4}&=\frac{a}{4abc+4ab+4a}=\frac{a}{4ab+4a+4},\\
\frac{1}{4ca+4c+4}&=\frac{ab}{4abca+4abc+4ab}=\frac{ab}{4ab+4a+4}.
\end{aligned}$$

It remains to sum up these three fractions.

### Remark

This is not an easy problem. It is tempting to factor $\frac{1}{5ab+5a+bc+c}=\frac{1}{(5a+c)(b+1)}$. However, the estimations $5a+c\geq 2\sqrt{5}\sqrt{ac}$ and $b+1\geq 2\sqrt{b}$ yield altogether that the LHS is not greater than $\frac{3}{4\sqrt{5}}$, which is too large.



# <lo-sample/> WW.BW.2012.A2

A book contains $360$ pages. The book is torn into $9$ parts (in such a way that every sheet belongs to exactly one part) and the parts are arranged in the cells of $3 \times 3$ square. Is it possible that sums of page numbers of these parts form a $3 \times 3$ magic square?

<small>

* domain:Alg
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes

</small>

## Solution-1

**Answer:** Yes.

If the numbers $a_1$, $a_2$, $\ldots$, $a_9$ form a $3\times 3$ magic square, then the numbers $a_1+d$, $a_2+d$, $\ldots$, $a_9+d$ form a $3\times 3$ magic square, too. Hence it is sufficient to tear the book into parts with equal numbers of pages: i.e. from $40k+1$ to $40(k+1)$, $k=0,1,\ldots,8$. Then we need to arrange the first page numbers of these parts (i.e. the numbers $1,41,81,\ldots,321$) in the form of a magic square (we omit here an example, it is similar to the magic square with numbers $1,2,\ldots,9$). After that all other page numbers $1+s,41+s,\ldots,321+s$ will also form a magic square ($s=1,\ldots,39$), and so do the whole sums.



# <lo-sample/> WW.BW.2012.A3

A pocket calculator’s trigonometric mode is set as radians. The number $2$ is input and the keys $\sin$ and $\cos$ are pressed in an arbitrary order altogether $2012$ times. Determine the sequence of keypresses that yield the smallest possible number on the display.

<small>

* domain:Alg
* questionType:QTY_ConstructExample
* responseFormat:RSP_SolutionFull
* answer:First $\cos$, then $2011$ times $\sin$

</small>

## Solution-1

Since $\sin x > 0$ and $\cos x > 0$ for $0 < x < \frac{\pi}{2}$, the only possibility to reach a negative number on the display is to press $\cos$ at the first turn. As $\cos x = \cos |x|$, $\cos x > 0$ for any $x$, $-1 \leq x \leq 1$. So to get the minimal display after $2012$ presses, one has to press $\sin$ $2011$ times. Set $a = \cos 2$ and $b_1 = a$, $b_{n+1} = \sin b_n$ for $n \geq 1$. The number on the display is $b_{2011}$ ($\approx -0.03843$).



# <lo-sample/> WW.BW.2012.A4

Prove that

$$3\bigl(ab + bc + ca + \max\{|a-b|, |b-c|, |c-a|\} - 1\bigr) \leq (a+b+c)^2.$$

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We may assume $a \leq b \leq c$, whence $\max\{|a-b|,|b-c|,|c-a|\}=c-a$. By the well-known inequality $xy+yz+zx \leq x^2+y^2+z^2$ (it can be shown by $2xy \leq x^2+y^2$, etc., and adding all three such inequalities) we have

$$\begin{aligned}
ab+bc+ca-a+c-1 &= (a+1)b+b(c-1)+(a+1)(c-1) \leq (a+1)^2+b^2+(c-1)^2\\
&= a^2+b^2+c^2+2(a-c+1)=(a+b+c)^2-2(ab+bc+ca+c-a-1)
\end{aligned}$$

or

$$3(ab+bc+ca+c-a-1)\leq (a+b+c)^2.$$


## Solution-2

As in the previous solution, assume $a \leq b \leq c$ and take $a=b-k$, $c=b+k$, where $k,l \geq 0$. The inequality $3(ab+bc+ca+c-a-1)\leq (a+b+c)^2$ then reduces to

$$k^2+l^2+kl-3l-3k+3\geq 0.$$

This is equivalent to

$$(k-1)^2+(l-1)^2+(k-1)(l-1)\geq 0,$$

which holds, since $x^2+y^2+xy \geq 0$ for all real numbers $x,y$.


## Solution-3

Assume $a \leq b \leq c$. Expand the inequality $3(ab+bc+ca+c-a-1)\leq (a+b+c)^2$ fully to obtain $a^2+b^2+c^2-ab-ac-bc+3a-3c+3 \geq 0$. Now fix $\alpha \in \mathbb{R}$ and consider the set

$$\gamma=\{(a,b,c):a^2+b^2+c^2-ab-ac-bc+3a-3c+3+\alpha=0\}.$$

Note that $\gamma$ is a quadric. Its invariants are

$$\delta=\begin{vmatrix}
1&-\frac12&-\frac12\\
-\frac12&1&-\frac12\\
-\frac12&-\frac12&1
\end{vmatrix}=0,\quad
\Delta=\begin{vmatrix}
1&-\frac12&-\frac12&\frac32\\
-\frac12&1&-\frac12&0\\
-\frac12&-\frac12&1&-\frac32\\
\frac32&0&-\frac32&3+\alpha
\end{vmatrix}=0,\quad
S=3\begin{vmatrix}
1&-\frac12\\
-\frac12&1
\end{vmatrix}=\frac94$$

and

$$K=\begin{vmatrix}1&-\frac12&\frac32\\-\frac12&1&0\\\frac32&0&3+\alpha\end{vmatrix}+\begin{vmatrix}1&-\frac12&\frac32\\-\frac12&1&-\frac32\\\frac32&-\frac32&3+\alpha\end{vmatrix}+\begin{vmatrix}1&-\frac12&0\\-\frac12&1&-\frac32\\0&-\frac32&3+\alpha\end{vmatrix}=\frac{9\alpha}{4}.$$

In the case $\alpha>0$, it is known from the theory of quadrics that the surface $\gamma$ is an imaginary elliptic cylinder ($\delta=\Delta=0$, $S>0$, and $K>0$) and therefore contains no real points. Hence the condition $a^2+b^2+c^2-ab-ac-bc+3a-3c+3+\alpha=0$ implies that $\alpha\leq 0$, therefore

$$a^2+b^2+c^2-ab-ac-bc+3a-3c+3=-\alpha\geq 0,$$

as desired.


## Solution-4

We start as in Solution $3$: construct the quadric

$$\gamma=\{(a,b,c):a^2+b^2+c^2-ab-ac-bc+3a-3c+3+\alpha=0\}.$$

Now note that the substitution

$$\begin{cases}
a=2x-y+2z,\\
b=2y+2z,\\
z=-2x-y+2z
\end{cases}$$

gives

$$\gamma=\{(x,y,z):12x^2+9y^2+12x+3+\alpha=0\}.$$

(The columns of the coefficient matrix $C=\begin{pmatrix}2&-1&1\\0&2&2\\-2&-1&2\end{pmatrix}$ of the substitution are in fact the orthogonalized eigenvectors of $\begin{pmatrix}1&-\frac12&-\frac12\\-\frac12&1&-\frac12\\-\frac12&-\frac12&1\end{pmatrix}$.) Since

$$12x^2+9y^2+12x+3+\alpha=3(2x+1)^2+9y^2+\alpha,$$

it is clear that in the case $\alpha>0$, the set $\gamma$ is void.

### Remark

Solutions $3$ and $4$ are presented here for instructive purposes only.



# <lo-sample/> WW.BW.2012.A5

**(A)** Show that the equation

$$\lfloor x\rfloor(x^2+1)=x^3, \tag{1}$$

where $\lfloor x\rfloor$ denotes the largest integer not larger than $x$, has exactly one solution in each interval between consecutive positive integers.

**(B)** Show that none of the solutions of $(1)$ are rational.

<small>

* domain:Alg
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**(A)** Let $k=\lfloor x\rfloor$ and $y=x-k$. Then the equation becomes

$$k((k+y)^2+1)=(k+y)^3,$$

which reduces to

$$y(k+y)^2=k.$$

The function $f(y)=y(k+y)^2$ is increasing in $[0,1]$ and continuous in the same interval. As $f(0)=0<k$ and $f(1)=(k+1)^2>k$, there exists exactly one $y_0\in(0,1)$ such that $f(y_0)=k$.

**(B)** The equation (1) has no integral solutions. Assume that $x=k+y$ is rational and let $x=n/d$, where $n$ and $d$ are relatively prime positive integers. The given equation then becomes

$$\frac{k(n^2+d^2)}{d^2}=\frac{n^3}{d^3},$$

or

$$dk(n^2+d^2)=n^3.$$

Since $x$ is not an integer, $d$ has at least one prime divisor. It follows from the last equation that this prime divisor also divides $n$, a contradiction.



# <lo-sample/> WW.BW.2012.A6

Let $a_0, a_1, a_2, \ldots$ be a sequence of real numbers such that $a_{i-1}-2a_i+a_{i+1}<2$ for all $i \geq 1$, and $a_0=-1$. Show that $a_i<i^2-1+ia_1$ for all $i>1$.

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider the new sequence $b_0,b_1,\ldots$, defined by $b_i=a_i-i^2+1$. By the inequality we then have for $i\geq 1$ that

$$0>a_{i-1}-2a_i+a_{i+1}-2=((i-1)^2-1+b_{i-1})-2(i^2-1+b_i)+((i+1)^2-1+b_{i+1})-2,$$

that is

$$0>b_{i-1}-2b_i+b_{i+1}. \tag{3}$$

Also, $b_0=0$, $b_1=a_1$. It is now enough to show that $\frac{b_i}{i}<b_1$ for all $i>1$.

For $i=1$, the inequality (3) simply yields $\frac{b_2}{2}<b_1$.

For $i>1$, the inequality (3) can be rewritten as

$$(i-1)\left(\frac{b_i}{i}-\frac{b_{i-1}}{i-1}\right)>(i+1)\left(\frac{b_{i+1}}{i+1}-\frac{b_i}{i}\right).$$

Consequently

$$\left(\frac{b_{i+1}}{i+1}-\frac{b_i}{i}\right)<\frac{2(i-1)!}{(i+1)!}\left(\frac{b_2}{2}-b_1\right)<0,$$

that is, the sequence $\frac{b_i}{i}$ is strictly monotone decreasing for $i\geq 2$, and we are done.


## Solution-2

The inequalities of the problem are

$$\begin{aligned}
a_2&<3+2a_1,\\
a_3&<2+2a_2-a_1,\\
a_4&<2+2a_3-a_2,\\
&\phantom{<}\ldots\ldots\ldots\ldots\ldots\ldots\\
a_{i+1}&<2+2a_i-a_{i-1}.
\end{aligned}$$

Adding all these $i$ inequalities, we obtain

$$a_2+a_3+a_4+\ldots+a_{i+1}<2i+1+(a_1+a_2+a_3+\ldots+a-i-1)+2a_i$$

which is equivalent to

$$a_{i+1}<2i+1+a_1+a_i.$$

Now we proceed by induction. For $i=2$, we have $a_i<3+2a_1$, as required. Say $a_i<i^2-1+ia_1$ for some $i$. Then

$$a_{i+1}<2i+1+a_1+a_i<2i+1+a_1+i^2-1+ia_1=(i+1)^2-1+(i+1)a_1,$$

as required.


## Solution-3

For any $k$ and $i$ such that $k-i\geq 0$, we have

$$\begin{aligned}
a_{k+1}&<2+2a_k-a_{k-1}\\
&<2+2(2+2a_{k-1}-a_{k-2})-a_{k-1}=6+3a_{k-1}-2a_{k-2}\\
&<6+3(2+2a_{k-2}-a_{k-3})-2a_{k-2}=12+4a_{k-2}-3a_{k-3}<\ldots\\
&<i(i+1)+(i+1)a_{k-i+1}-ia_{k-i}.
\end{aligned}$$

(This can rigorously be argumented by induction on $i=1,2,\ldots,k$.) Now take $k=i$, then

$$a_{k+1}<k(k+1)+(k+1)a_1+k=(k+1)^2-1+(k+1)a_1,$$

as required.



# <lo-sample/> WW.BW.2012.A7

Prove that for infinitely many pairs $(a,b)$ of integers the following property is satisfied: in the set of solutions of the equation

$$x^{2012}=ax+b$$

there exist two distinct real numbers whose product is equal to $1$.

<small>

* domain:Alg
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Observe first that for any integer $m>2$ the quadratic polynomial $x^2-mx+1$ has two distinct positive roots whose product equals $1$.

Moreover, for any integer $m>2$ there exists a pair of integers $(a_m,b_m)$ such that the polynomial $x^{2012}-a_mx-b_m$ is divisible by the polynomial $x^2-mx+1$. Indeed, dividing the monomial $x^{2012}$ by the monic polynomial $x^2-mx+1$ we get a remainder $R_m(x)$ which is a polynomial with integer coefficients and degree at most $1$. Thus $R_m(x)=a_mx+b_m$ for some integers $a_m$ and $b_m$, which clearly meet our demand.

Now, for a fixed $m>2$, any root of the polynomial $x^2-mx+1$ is also a root of the polynomial $x^{2012}-a_mx-b_m$. Therefore the set of solutions of the equation $x^{2012}=a_mx+b_m$ contains the two distinct roots of the polynomial $x^2-mx+1$, whose product is equal to $1$. This means that the pair $(a,b)=(a_m,b_m)$ has the required property.

It remains to show that when $m$ ranges over all integers greater than $2$, we get infinitely many distinct pairs $(a_m,b_m)$. To this end, note that for $m_1 \ne m_2$ the roots of the polynomial $x^2-m_1x+1$ are distinct from the roots of the polynomial $x^2-m_2x+1$, since a common root of them would be a root of their difference $(m_2-m_1)x$, and so it would be equal to zero, which is not a root of any $x^2-mx+1$. As the polynomial $x^{2012}-ax-b$ has at most $2012$ distinct roots, it is divisible by $x^2-mx+1$ for at most $1006$ values of $m$. Hence the same pair $(a_m,b_m)$ can be obtained for at most $1006$ values of $m$, which concludes the proof.



# <lo-sample/> WW.BW.2012.A8

Let $a$, $b$, $c$ be positive real numbers satisfying the condition $a+b+c=3$. Prove that

$$\sqrt{a}+\sqrt{b}+\sqrt{c}\geq ab+bc+ca.$$

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Squaring the equality $a+b+c=3$, we obtain

$$a^2+b^2+c^2+2(ab+bc+ca)=9$$

or

$$ab+bc+ca=\frac{9}{2}-\frac{a^2+b^2+c^2}{2}.$$

Therefore the desired inequality can be rewritten in an equivalent form

$$\sqrt{a}+\sqrt{b}+\sqrt{c}\geq \frac{9}{2}-\frac{a^2+b^2+c^2}{2}$$

or

$$a^2+2\sqrt{a}+b^2+2\sqrt{b}+c^2+2\sqrt{c}\geq 9. \tag{4}$$

It remains to prove the relation $(4)$. For this purpose, note that for any positive real number $t$ we have $t^4+2t\geq 3t^2$. This can be seen either by direct factorization: $t^4+2t-3t^2=t(t^3-3t+2)=t(t-1)^2(t+2)\geq 0$, or by an application of the arithmetic mean-geometric mean inequality to the three numbers $t^4$, $t$, $t$. The inequality $t^4+2t\geq 3t^2$ for $t=\sqrt{a}$, $t=\sqrt{b}$, $t=\sqrt{c}$ implies that

$$a^2+2\sqrt{a}\geq 3a,\qquad b^2+2\sqrt{b}\geq 3b,\qquad c^2+2\sqrt{c}\geq 3c.$$

Adding together these three inequalities and using the condition $a+b+c=3$ we obtain $(4)$, which finishes the proof.

### Remark

The inequality $(4)$ is trickier than it seems. In particular, inequalities of the type $a^2+2\sqrt{a}\geq 3$ do not hold in $(0,3)$: they are similar to $(\sqrt{a}-1)(a\sqrt{a}+a+\sqrt{a}+3)\geq 0$, which fail for $a\in(0,1)$.



# <lo-sample/> WW.BW.2012.A9

Positive real numbers $x_0,\ldots,x_5$ satisfy

$$x_{n+1}=\frac{2x_n}{1-x_n^2}$$

for all $0\leq n\leq 4$. Prove that $x_0<0.05$.

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote $x_i = \tan y_i$, $0 < y_i < \frac{\pi}{2}$. Then from the given equation

$$\tan(y_{n+1}) = \frac{2\tan(y_n)}{1-\tan^2(y_n)} = \tan 2y_n$$

and as all $y_i$ are angles of the first quadrant, it follows that $y_{n+1} = 2y_n$. By an easy induction one can get that $y_5 = 32y_0$ and as $y_5 < \frac{\pi}{2}$, it follows $y_0 < \frac{\pi}{64}$.

To finish the proof, we estimate $\sin(y_0) < y_0 = \frac{\pi}{64}$, $\cos(y_0) = \sqrt{1-\sin^2(y_0)} > 1-\sin^2(y_0) > 1-\left(\frac{\pi}{64}\right)^2$, and

$$x_0 = \tan(y_0) = \frac{\sin(y_0)}{\cos(y_0)} < \frac{\frac{\pi}{64}}{1-\frac{\pi^2}{64^2}} = \frac{\pi}{64-\frac{\pi^2}{64}} < \frac{3.15}{63} = 0.05$$

### Remark

A rough estimation $x_4 < 1$ and $x_i < 0.5x_{i+1}$ gives $x_0 < \frac{1}{16} = 0.0625$ and does not solve the problem.



# <lo-sample/> WW.BW.2012.A10

Find all triples of natural numbers $(a,b,c)$ that satisfy the equation

$$\frac{1}{a}+\frac{1}{b}+\frac{1}{a^c+b^c}=\frac{1}{2}.$$

<small>

* domain:Alg
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(a,b,c)=(5,5,1)$

</small>

## Solution-1

**Answer:** the only triple that satisfies the equation is $(5,5,1)$.

First assume $a=b$, then $\frac{2}{a}+\frac{1}{2a^c}=\frac{1}{2}$ and therefore $a \geq 5$. If $a \geq 6$, then $\frac{2}{a}+\frac{1}{2a^c} \leq \frac{1}{3}+\frac{1}{12}<\frac{1}{2}$, therefore $a=5$ and $c=1$. This gives the solution $(5,5,1)$.

Further we show that there are no other solutions. Without loss of generality assume that $a>b$. We have

$$\frac{1}{a^c+b^c}=\frac{1}{2}-\frac{1}{a}-\frac{1}{b}=\frac{ab-2(a+b)}{2ab}.$$

From this we conclude that $ab-2(a+b)\geq 1$ and from the expansion

$$(a^c+b^c)(ab-2(a+b))=2ab \tag{5}$$

we get that $a^c+b^c \leq 2ab$. From the AM-GM inequality it now follows

$$(ab)^{\frac{c}{2}}=\sqrt{a^cb^c}\leq\frac{a^c+b^c}{2}\leq ab,$$

therefore $\frac{c}{2}\leq 1$, and $\frac{c}{2}=1$ only if $a=b$. As this case was already considered before, we conclude that $\frac{c}{2}<1$, giving $c=1$.

This transforms the equation $(5)$ to $(a+b)(ab-2(a+b))=2ab$, or

$$(a+b)ab-2(a+b)^2=2ab$$

Denote $p^k\parallel x$ if $p^k\mid x$ but $p^{k+1}\nmid x$. As $a>b$, there exists a prime $p$ such that $p^k\parallel a$, $p^l\parallel b$ and $k>l$.

* If $p>2$, then $p^{2l+k}\parallel(a+b)ab$, $p^{2l}\parallel 2(a+b)^2$ and $p^{l+k}\parallel 2ab$. As $2l<l+k\leq 2l+k$, this is a contradiction ($2(a+b)^2$ is not divisible by $p^{2l+1}$ but all the other terms are).

* If $p=2$, then $2^{2l+k}\parallel(a+b)ab$, $2^{2l+1}\parallel 2(a+b)^2$ and $2^{l+k+1}\parallel 2ab$. If $k>1$, then $2l+1<l+k+1$ and $2l+1<2l+k$ – this is again a contradiction ($2(a+b)^2$ is not divisible by $2^{2l+2}$ but all the other terms are). Hence $k=1$ and $l=0$. This implies $a=2b$. Indeed, by the previous item, for any odd prime $q$ its highest power $q^u$ dividing $a$ must not exceed its highest power $q^v$ dividing $b$. On the other hand, the inequality $a>b$ yields that $u<v$ is impossible. Now the original equation is of the form

  $$\frac{1}{2b}+\frac{1}{b}+\frac{1}{2b+b}=\frac{1}{2},$$

  whose only solution $b=\frac{11}{3}$ is not an integer.


## Solution-2

**Answer:** the only triple that satisfies the equation is $(5,5,1)$.

We proceed the same way as in the previous solution up to the point, where

$$(a+b)ab-2(a+b)^2=2ab,$$

having $a>b$.

We have $b\leq 5$. Indeed, the assumption $a>b>5$ gives that in the initial equation $\frac{1}{a}+\frac{1}{b}+\frac{1}{a+b}<\frac{1}{2}$.

We also have $a+b\geq 10$ due to $(a+b)ab-2ab=2(a+b)^2\geq 8ab$. (By the way, this also yields that $ab\geq 2(a+b)\geq 20$.)

The case $b=5$ is impossible: then $a\geq 6$, hence the LHS of the initial equation is at most $\frac{1}{6}+\frac{1}{5}+\frac{1}{11}=\frac{151}{330}<\frac{1}{2}$.

If $b=4$, then $a\geq 6$ (due to $a+b\geq 10$). The case $a=6$ gives the LHS $\frac{31}{60}$, the case $a\geq 7$ again yields strictly less than $\frac{1}{2}$ in the LHS.

In the case $b=3$ we have $a\geq 7$. By solving the equation

$$\frac{1}{a}+\frac{1}{3}+\frac{1}{a+3}-\frac{1}{2}=0,$$

we obtain the quadratic $a^2-9a-18=0$ whose discriminant $D=153$ is not a perfect square. (Another option would be to consider the cases $a=7,8,9,10$, and $a\geq 11$ as in the previous case.)

The cases $b=2$ and $b=1$ are impossible, since then the LHS of the initial equation is greater than $\frac{1}{2}$.



# <lo-sample/> WW.BW.2012.A11

Find all functions $f:\mathbb{Z}^2\to\mathbb{R}\setminus\{0\}$ such that $f(x,y)=f(x+1,-xy)$ and $f(x,y)=\frac{1}{f(y,x)}$ for all integers $x$ and $y$.

<small>

* domain:Alg
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x,y)=1$ and $f(x,y)=-1$

</small>

## Solution-1

**Answer:** $f(x,y)\equiv 1$ and $f(x,y)\equiv -1$.

From the second equality, we get $f(0,0)=\frac{1}{f(0,0)}$, whence $f(0,0)=c$, where $c=1$ or $c=-1$. Taking $y=0$ in the first equality gives $f(x,0)=f(x+1,0)$, leading to $f(x,0)=f(0,0)=c$ for all integers $x$ by induction. Hence also $f(0,y)=\frac{1}{f(y,0)}=c$ for all integers $y$.

If $x\leqslant 0$ and $y$ is arbitrary, then using the first equality repeatedly gives $f(x,y)=f(0,y')=c$, where $y'$ is some integer. Hence if $x$ is arbitrary and $y\leqslant 0$, then $f(x,y)=\frac{1}{f(y,x)}=c$ again. Finally, if $x>0$ and $y>0$, then $f(x,y)=f(x+1,-xy)=c$, as $-xy<0$.

One can check that both $f(x,y)\equiv 1$ and $f(x,y)\equiv -1$ satisfy the conditions.



# <lo-sample/> WW.BW.2012.A12

Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that, for all real numbers $x$, $y$,

$$f(x+y)=f(x-y)+f(f(1-xy)).$$

<small>

* domain:Alg
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=0$

</small>

## Solution-1

**Answer:** $f(x)\equiv 0$.

Substituting $y=0$ gives $f(x)=f(x)+f(f(1))$, hence $f(f(1))=0$. Using this after substituting $x=0$ into the original equation gives $f(y)=f(-y)$ for all $y$, i.e., $f$ is even.

Substituting $x=1$ into the original equation gives $f(1+y)=f(1-y)+f(f(1-y))$. By $f$ being even, also $f(-1-y)=f(1-y)+f(f(1-y))$. Hence $f(f(1-y))=f(1-y-2)-f(1-y)$. As $1-y$ covers all real values, one can conclude that

$$f(f(z))=f(z-2)-f(z) \tag{6}$$

for all real numbers $z$.

Substituting $-z$ for $z$ into $(6)$ and simplifying the terms by using that $f$ is even, one obtains $f(f(z))=f(z+2)-f(z)$. Together with $(6)$, this implies

$$f(z+2)=f(z-2) \tag{7}$$

for all real numbers $z$.

Now taking $y=2$ in the original equation followed by applying $(7)$ leads to $f(f(1-2x))=0$ for all real $x$. As $1-2x$ covers all real values, one can conclude that

$$f(f(z))=0 \tag{8}$$

for all real numbers $z$. Thus the original equation reduces to

$$f(x+y)=f(x-y).$$

Taking $x=y$ here gives $f(2x)=f(0)$, i.e., $f$ is constant, as $2x$ covers all real numbers. As $0$ must be among the values of $f$ by $(8)$, $f(x)\equiv 0$ is the only possibility.



# <lo-sample/> WW.BW.2012.A13

Let $f$ be a function mapping the set of real numbers into the set of non-negative real numbers such that for any two reals $x$ and $y$ we have $f(xy)=f(x)f(y)$ and $f(x+y)\leq 2[f(x)+f(y)]$. Let $a$, $b$, and $\rho$ denote three real numbers satisfying $f(a)=\rho$ and $f(b)=4\rho$. Prove $f(a+b)\leq 9\rho$.

<small>

* domain:Alg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $f(1)=0$, then $f(x)=f(1)f(x)=0$ for all $x$, and the claim is clear. So let us suppose $f(1)\ne 0$ from now on. Since $f(1)^2=f(1\cdot 1)=f(1)$, it follows that $f(1)=1$. Similarly, if $f(0)=1$, then $f$ is the constant function whose value is always $1$, and the assumption about the existence of $a$, $b$ and $\rho$ cannot hold. Thus $f(0)^2=f(0)$ implies $f(0)=0$.

A straightforward induction on the nonnegative integer $n$ reveals that for any reals $a_1,a_2,\ldots,a_{2^n}$ we have

$$f\left(\sum_{i=1}^{2^n}a_i\right)\leq 2^n\cdot\sum_{i=1}^{2^n}f(a_i).$$

Given any positive integer $m$, one may determine a nonnegative integer $n$ such that $2^{n-1}<m\leq 2^n$ and apply the foregoing observation to deduce

$$f(m)\leq 2^n(mf(1)+(2^n-m)f(0))=2^n\cdot m<2m^2.$$

Now let $n$ be a large integer and put $N=2^n-1$. Then

$$\begin{aligned}
f(a+b)^N &= f\left(\sum_{i=1}^N\binom{N}{i}a^{N-i}b^i\right)\leq N\cdot\sum_{i=1}^N f\left(\binom{N}{i}\right)f(a)^{N-i}f(b)^i\\
&\leq 2N\rho^N\sum_{i=1}^N\binom{N}{i}^2 4^i\leq 2N\rho^N\left(\sum_{i=1}^N\binom{N}{i}2^i\right)^2
\end{aligned}$$

In view of

$$\sum_{i=1}^N\binom{N}{i}2^i=(1+2)^N=3^N,$$

this yields

$$f(a+b)^N\leq 2N\cdot(9\rho)^N,$$

i.e.

$$f(a+b)\leq 2^{\frac{n+1}{2^n-1}}\cdot 9\rho.$$

Now let $n$ tend to infinity.

### Remark

Maybe the argument does not look very sharp. Yet one cannot replace $9$ by any smaller constant; think of squaring.



# <lo-sample/> WW.BW.2012.C1

There are $2012$ lamps arranged on a table. Some of them may be switched on. Two persons play the following game. In each move the player can flip the switch of one lamp, but he should never get back an arrangement of the lit lamps that has already been on the table. The player who cannot move loses. Which player has a winning strategy?

<small>

* domain:Comb
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:The first player has a winning strategy

</small>

## Solution-1

**Answer:** the first player has a winning strategy.

The first player can pick one lamp and keep switching it on and off during the whole game. The second player cannot switch this particular lamp, he always has to switch some other lamp so that the arrangement of the other lamps becomes different from any that has already been on the table. So the first player always has a move, and the second player eventually runs out of the possible moves.



# <lo-sample/> WW.BW.2012.C2

Consider all elements of the Pascal triangle modulo $3$. Prove that the first $3^k$ rows of the triangle contain $\frac{1}{2}(6^k+4^k)$ $1$’s and $\frac{1}{2}(6^k-4^k)$ $2$’s.

<small>

* domain:Comb
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider the first $3+1$ rows of the triangle. We see that the last row consists of zeroes except the leftmost and the rightmost elements.

We can prove by induction that the first $3^k$ rows of the $3$-Pascal triangle have the structure

where $A$ is the first $3^{k-1}$ rows of the $3$-Pascal triangle, $0$ means a triangle consisting only of zeroes and $A'$ is $A$ with numbers $1$ and $2$ interchanged, and the row number $3^k+1$ has all zeroes, except the first and the last elements are ones. If it is true for some $k$, starting from the row $3^k+1$, we start building two copies of the previous $3^k$ rows separated by zeroes. When we reach the row $2\cdot 3^k+1$, we get $1$ as the first and the last element, $2$ in the middle position and all other elements are zeroes. Then we again start building two copies of the first $3^k$ rows in the edges; in the centre we start form $2$, therefore all elements are twice the first $3^k$ rows modulo $3$, i.e. $1$ and $2$ are interchanged. Since the last row of $A$ had $1$ and $2$ alternating (otherwise we could not get zeroes in the row $3^k+1$) we get that the row $3^{k+1}$ also has $1$ and $2$ alternating and hence the row $3^{k+1}+1$ has all zeroes, except the first and the last element.

Now denote the number of $1$’s in the first $3^k$ rows by $a_k$, and the number of $2$’s by $b_k$. Since the triangle of the size $3^{k+1}$ contains $5$ copies of the triangle of size $3^k$ and one copy of the triangle of size $3^k$ in which the $1$’s and $2$’s are interchanged, we get

$$a_{k+1}=5a_k+b_k,\qquad b_{k+1}=5b_k+a_k.$$

Now the statement of the problem follows by induction.

### Remark

This problem was classified as number theory by the proposer.



# <lo-sample/> WW.BW.2012.C3

$212$ cells are marked on the top-right to bottom-left diagonal of a $2012\times 2012$ board. None of the marked cells is in the corner. Integers are written in each cell of this board in the following way. All the numbers in the cells along the upper and the left sides of the board are $1$’s. All the numbers in the marked cells are $0$’s. Each of the other cells contains a number that is equal to the sum of its upper neighbour and its left neighbour. Prove that the number in the bottom right corner is not divisible by $2011$.

<small>

* domain:Comb
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let a peg go on the board, stepping from a cell to the neighbor cell right or below. Then the number in the bottom right corner of the board is equal to the number of paths of the peg from the top left corner to the bottom right corner, which do not visit the marked cells.

The total number of paths (including those that pass through the marked cells) equals $\binom{4022}{2011}$; this number is not divisible by $2011$, because $2011$ is a prime number. The number of paths that pass through the $k$-th cell of the diagonal equals $\binom{2011}{k}^2$, because in order to visit this cell starting from the corner the peg should make $2011$ steps, $k$ of which are horizontal, and others are vertical; and after the visit it also should make $2011$ steps, $k$ of which is vertical. Since $k \ne 0, 2011$ (because the marked cells are not in the corner) this number is divisible by $2011$.

So the number in the low right corner equals the difference of the number that is not divisible by $2011$ and several numbers that are divisible by $2011$.


## Solution-2

Turning the board $45^\circ$ so that the upper left corner is on the top we notice that the numbers written on the board constitute the Pascal’s triangle. If there were no marked cells on the board, then the number on the bottom cell would be $\binom{4022}{2011}$, which is not divisible by $2011$. All the cells on the diagonal that is now horizontal, would be of the form $\binom{2011}{k}$; all of them, except the numbers in the corners, would be divisible by $2011$. If we now mark one of the cells on the diagonal and write $0$ in it, all the numbers that change, change by a multiple of the number that was originally written in the cell. Hence the divisibility by $2011$ does not change in any of the cells, in particular in the bottom cell.

### Remark

The number $212$ in the problem is completely arbitrary. An alternative way to pose the problem would be to say that some cells are marked on the diagonal. This may however simplify the problem, because it implies that the solution does not depend on the number of the marked cells.



# <lo-sample/> WW.BW.2012.C4

A directed graph does not contain directed cycles. The number of edges in any directed path in it does not exceed $99$. Prove that it is possible to colour the edges of the graph in $2$ colours so that the length of any single-coloured directed path in the graph will not exceed $9$.

<small>

* domain:Comb
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Label each vertex by the number from $0$ to $99$, that is equal to the length of the longest directed path that ends in this vertex. Then every edge goes from a vertex with a smaller label to a vertex with a larger label. Now colour this edge in red if the digit of tens in the larger label is greater than the digit of tens in the smaller label. Otherwise colour this edge in blue. Since the number of tens is the same in all vertices on a blue path, the length of the path cannot exceed $9$. Since the number of tens is different in all vertices on a red path, the length of the path also cannot exceed $9$.

### Remark

The solution of the problem (in a more general form) has appeared in *J. Comb. Th. B 102 (2012), pp. 743–745*. Namely, Lemma $3.6$ in the paper states: *Let $Z$ be an acyclic graph in which a longest directed path has $t$ edges. There is a $q$-colouring of $E(Z)$ with no monochromatic path longer than $\lceil\sqrt[q]{t+1}\rceil$.* The proof is practically the same as the solution of the problem, except that it uses numbers in base $s$ with $q$ digits (in our case $s=10$, $q=2$). Also, the statement of the Lemma in the paper is inexact: it actually follows from the proof that there is no monochromatic path longer than $\lfloor\sqrt[q]{t}\rfloor$.



# <lo-sample/> WW.BW.2012.C5

There are $15120$ participants in a meeting of the World Federation of Young Radio Amateurs. Each participant has had this hobby no more than $6$ years; however, any two participants have communicated to each other at least once during this period. Prove that there are three participants such that the first communications between any two of them fell within the same year (i.e., $2006$, $2007$, $\ldots$, $2011$, or $2012$).

<small>

* domain:Comb
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We observe that $15120=3\cdot 7!$. We prove by induction that in a complete graph of $3n!$ vertices where the edges have been painted with $n$ colours there always is a monochromatic triangle. This is certainly true if $n=1$. Assume it is true for $n$. Take any vertex $A$ in a complete graph with $3(n+1)!$ vertices where the edges have been painted by $n+1$ colours. Of the $3(n+1)!-1$ edges incident to $A$ at least $3n!$ edges have to be painted in one colour $C$. If among the $3n!$ vertices connected to $A$ with edges of colour $C$ at least two are connected to each other with an edge of colour $C$, we are done. If not, then all the edges connecting these $3n!$ nodes are coloured with $n$ colours, which remain when $C$ is removed, and we can apply the induction hypothesis to obtain the monochromatic triangle.



# <lo-sample/> WW.BW.2012.C6

George plays the following game: at the beginning the number $0$ is assigned to each point $(x,y)$ of integer coordinates in the plane, where $-2\leq x\leq 2$, $-2\leq y\leq 2$. In each turn George chooses one of these $25$ points, and increases the numbers assigned to this point and all the points at distance $1$ to this point by $1$. Is it possible that after finitely many turns George can get the number $2012$ assigned to each of the $25$ points simultaneously?

<small>

* domain:Comb
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No

</small>

## Solution-1

**Answer:** No.

Let $a_{(x,y)}$ be the number assigned to the point $(x,y)$. To prove that it is not possible to get $2012$ assigned to each point, we choose a factor $c_{(x,y)}$ for each point, such that

$$S=\sum_{-2\leq x,y\leq 2}c_{(x,y)}\cdot a_{(x,y)}$$

increases by the same number each time a point is chosen. If we choose $c_{(\pm 2,\pm 2)}=8$, $c_{(\pm 1,\pm 2)}=c_{(\pm 2,\pm 1)}=7$, $c_{(0,\pm 2)}=c_{(\pm 2,0)}=5$, $c_{(\pm 1,\pm 1)}=2$, $c_{(0,\pm 1)}=c_{(\pm 1,0)}=3$ and $c_{(0,0)}=10$ (Figure 1 – missing in the source file), then $S$ increases by $22$ each time a point is chosen. Hence $S$ is divisible by $22$ at all times. The sum of all the $c_{(x,y)}$ is $138$, hence if $2012$ is assigned to each point, then

$$S=138\cdot 2012=2^3\cdot 3\cdot 23\cdot 503,$$

which cannot be reached, since it is not divisible by $22$.


## Solution-2

**Answer:** No.

Divide all points into six disjoint sets as follows: $A=\{(\pm 2,\pm 2)\}$, $B=\{(\pm 2,\pm 1),(\pm 1,\pm 2)\}$, $C=\{(\pm 1,\pm 1)\}$, $D=\{(\pm 2,0),(0,\pm 2)\}$, $E=\{(\pm 1,0),(0,\pm 1)\}$, and $F=\{(0,0)\}$. Let George choose $a$ times a point from the set $A$, $b$ times from the set $B$ etc. Suppose that after a number of steps he gets the number $s$ assigned to each point. Since only the points from the sets $A$ and $B$ contribute to the numbers assigned to the points of the set $A$ and each choice from these sets contributes exactly $1$ to the sum of the numbers assigned to points of the set $A$, we have $a+b=4s$. Similarly, considering the sum of the numbers assigned to the points of the set $B$, we see that choosing a point from the set $A$ contributes $2$ to the sum, choosing a point from the set $B$ contributes $1$, a point from $C$ contributes $2$ and a point from $D$ contributes $2$, hence $2a+b+2c+2d=8s$. Continuing, we get $b+c+2e=4s$, $b+d+e=4s$, $2c+d+e+4f=4s$, and $e+f=s$. Eliminating $a$, $b$, $d$, $e$, and $f$ from these equations we get $11c=4s$. This is only possible if $s$ is divisible by $11$. Since $2012$ is not divisible by $11$, it is not possible to get $2012$ assigned to each point.

### Remark

For every positive $s$ divisible by $11$ it is possible to get $s$ assigned to each point. For $s=11$ Figure 2 – missing in the source file shows how many times one has to choose each point. If $s$ is larger than $11$, we can simply repeat these steps as many times as needed. The same figure can also be used for choosing weights as in Solution 1.



# <lo-sample/> WW.BW.2012.C7

Two players $A$ and $B$ play the following game. Before the game starts, $A$ chooses $1000$ not necessarily different primes, and then $B$ chooses half of them and writes them on a blackboard. In each turn a player chooses $n$ primes $p_1, p_2, \ldots, p_n$, $n \geq 1$, on the blackboard, erases them and writes all the prime factors of $p_1p_2\ldots p_n-2$ instead (if a prime occurs several times in the prime factorization of $p_1p_2\ldots p_n-2$, it is written as many times as it occurs). Player $A$ starts, and the player who leaves $3$ as the only prime on the blackboard wins the game. Prove that one of the two players has a winning strategy and determine who.

<small>

* domain:Comb
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:Player $A$ has a winning strategy

</small>

## Solution-1

Player $A$ has a winning strategy.

Let player $A$ choose $1000$ primes all congruent to $1$ modulo $4$. Then there are $500$ primes congruent to $1$ modulo $4$ when the game begins. Let $P$ denote the parity of the number of primes congruent to $3$ modulo $4$ on the blackboard. When the game starts, $P$ is even. Remember that the number of primes congruent to $3$ modulo $4$ in the prime factorization of a number is even if the number is congruent to $1$ modulo $4$, and odd if the number is congruent to $3$ modulo $4$. In each turn the parity of $P$ changes, because the number of primes congruent to $3$ modulo $4$ among $p_1, p_2, \ldots, p_n$ and in the prime factorization of $p_1p_2\ldots p_n-2$ is of different parity. Hence $P$ is odd after each of $A$’s turns and even after each of $B$’s turns. Since $P$ is odd when the winner has taken the final turn, $B$ cannot win.

Now we prove that $A$ will eventually win. The product of all the primes on the blackboard decreases each turn. In one move it can decrease at most $3$ times, because, if we denote by $k$ the product of the primes chosen on this move and by $l$ the product of the rest of the primes (if there are no primes left then $l=1$), then

$$\frac{(k-2)l}{kl}=\frac{k-2}{k}\geq\frac{1}{3}.$$

Since the primes on the blackboard are all odd at any time because of the choice of primes at the beginning, the product of the primes on the blackboard can only get below $3$ after a situation where $3$ has occurred as the only prime on the blackboard, but in this situation the game stops. Hence after finitely many turns the winning situation occurs, and we know that $A$ will be the winner. This proves that $A$ has a winning strategy.

### Remark 1

The first move of $B$ is inserted for the sake of symmetry: this way both of the players contribute to the choice of the initial set of the primes. It may be simpler to start the game by $A$ choosing $1000$ primes and then $B$ starting the usual moves. Then in the solution in the beginning $A$ has to choose primes of which odd number of primes are congruent to $3$ modulo $4$ and the rest of them congruent to $1$ modulo $4$.

### Remark 2

It is also not necessary to start the game with primes, $A$ can choose any odd numbers greater that $1$.



# <lo-sample/> WW.BW.2012.C8

For a positive integer $n$ consider an equilateral triangle divided into $n^2$ congruent equilateral triangles, which will be called *cells*. Two cells are *neighbors* if they share a common side. An integer is written in every cell. The following operation is allowed: choose a cell $C$, decrease the number written in $C$ by the number of neighbors of $C$, and increase the numbers in all neighbors of $C$ by $1$. For each $n \geq 2$ determine if, starting from any initial collection of $n^2$ numbers adding up to zero, it is always possible to perform a finite sequence of operations so that finally the numbers in all cells are zeroes.

<small>

* domain:Comb
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:Only for $n=2$

</small>

## Solution-1

**Answer:** this is always possible only for $n=2$.

It is clear that the answer is affirmative for $n=2$: then there are $3$ corner cells, all of which are neighbors of the middle cell. One can first choose the middle cell as many times as needed to make all $3$ numbers in corner cells non-negative, then separately choose each corner cell as many times as needed to make the number written in it equal to zero. The middle cell will then automatically become zero as well.

Now suppose that $n\geq 3$. Then, for any side $s$ of the initial big triangle, there are $n-2$ cells which have a side contained in the side $s$, but do not contain a vertex of the triangle. Call all such $3n-6$ cells *special cells*. (In Figure 3 – missing in the source file all special cells are shaded.) Any special cell has exactly $2$ sides in the interior of the big triangle, so it has exactly $2$ neighbors. Observe now that a neighbor of a special cell is actually a neighbor of exactly $2$ distinct special cells. (Neighbors of special cells have a dot in the middle in Figure 3.)

It follows that whenever a special cell is chosen for an operation, the sum of the numbers written in all special cells decreases by $2$. On the other hand, if the cell chosen for an operation is not special, then it is not a neighbor of any special cell or it is a neighbor of exactly $2$ special cells. Consequently the sum of the numbers written in all special cells remains unchanged or increases by $2$. Thus, the parity of the sum of all numbers written in special cells is invariant. This means that, for example, if one writes $-1$ in a corner cell, $1$ in a special cell, and fill all other $n^2-2$ cells with zeroes, then one will never obtain an even sum of the $3n-6$ numbers in special cells. In particular, one can never obtain zeroes in all cells.



# <lo-sample/> WW.BW.2012.C9

In a club there are $n$ members and $k$ committees. Each committee consists of at least $l$ members, and any two different committees have at most one common member. Prove that

$$k \leq \frac{n(n-1)}{l(l-1)}.$$

<small>

* domain:Comb
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Label the members of the club with the numbers $1,2,\ldots,n$. For each $i\in\{1,2,\ldots,n\}$ let $k_i$ be the number of committees containing the member with number $i$. Any two of such committees have no common member except for $i$. Therefore if we temporarily remove the member $i$ from the club, then each of these $k_i$ committees will consist of at least $l-1$ members, and no two of them will share a common member. This shows that $k_i(l-1)\leq n-1$, or

$$k_i\leq \frac{n-1}{l-1}\qquad\text{for }i=1,2,\ldots,n.$$

On the other hand, the sum $k_1+k_2+\ldots+k_n$ counts the number of pairs $(i,c)$, where $i\in\{1,2,\ldots,n\}$ and $c$ is a committee containing the member with number $i$.

For a fixed committee $c$ there are at least $l$ values of $i$ such that $(i,c)$ is a pair with this property. Therefore the number of all such pairs is at least $kl$. Hence

$$k_1+k_2+\ldots+k_n\geq kl.$$

Consequently, we have

$$kl\leq k_1+k_2+\ldots+k_n\leq n\cdot\frac{n-1}{l-1},$$

and the inequality $k\leq\frac{n(n-1)}{l(l-1)}$ follows.

### Remark

A similar problem is publicly available at http://www2.math.ou.edu/~jalbert/putnam/reidbarton1.pdf, problem $6$, and it was used in Estonian IMO team training session in $2011$. The problem there is as follows.

Twenty-five people form several committees. Each committee has five members, and any two committees have at most one common member. Determine, with justification, the maximum number of committees.

For the solution one has to double count the pairs (member, committee) similarly to this solution, getting the same upper bound for $k$ in the special case $n=25$, $l=5$, namely $k\leq 30$. One also had to show that $k=30$ can be achieved.



# <lo-sample/> WW.BW.2012.C10

Let $n \geq 2$ be an integer and consider an $n \times n$ board. A *configuration* is an arrangement of $n$ tokens on the board with precisely one token in each row and column. Starting from a configuration $C$, create a $2n \times 2n$ board with $4n$ tokens as follows:

* the upper right-hand corner is $C$;
* the upper left-hand corner is $C$, rotated $90^\circ$ anti-clockwise;
* the lower left-hand corner is $C$, rotated $180^\circ$ anti-clockwise;
* the lower right-hand corner is $C$, rotated $270^\circ$ anti-clockwise.

Consider rectangles on this larger board whose vertices are tokens and whose edges are parallel to those of the board. Let $\gamma(C)$ denote the number of rectangles which are *centered* on the board (the midpoint coincides with the midpoint of the board). Show that among all configurations $C$ the average value of $\gamma(C)$ is $2$.

<small>

* domain:Comb
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $P$ denote rotation by $90^\circ$. Consider a centered rectangle $R$ and its rotated image $P(R)$, which, by the construction of the board, is also a centered rectangle whose vertices are tokens.

**Case 1:** $P(R)=R$. This entails that $R$ must be a square, whose corners, because of central symmetry, belong to the diagonals of the board. There are $n$ such squares, and each square arises from precisely $(n-1)!$ of the configurations (the remaining $n-1$ tokens may be distributed arbitrarily).

**Case 2:** $P(R)\neq R$. If $(p,q)$, $p\neq q$, is the vertex of $R$ in the upper right-hand square, the vertex of $P(R)$ in this same square is $(q,p)$. Both of these cells contain tokens. There are $n(n-1)/2$ choices for $p$ and $q$, and each such pair of rectangles arises from precisely $(n-2)!$ of the configurations, so altogether there are $n!$ such rectangles.

Consequently, among all $n!$ configurations there are $n!$ centered rectangles with $P(R)=R$ and $n!$ rectangles with $P(R)\ne R$. The average is then $2$, as claimed.



# <lo-sample/> WW.BW.2012.C11

For which positive integers $n \geq 3$ is it possible to colour $n$ points of a plane in such a way that, starting from one coloured point and moving on each step to the coloured point which is the second closest to the current point, one can walk through all the coloured points and return to the initial one? For each point, the second closest point must be uniquely determined.

<small>

* domain:Comb
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:For all $n\geq 4$

</small>

## Solution-1

**Answer:** for all $n\geq 4$.

To find a construction for any $n\geq 4$, choose $\varepsilon<2\pi/n^3$. Place the points $A_1,A_2,\ldots,A_{n-1}$ (Figure 4 – missing in the source file) on a circle in such a way that the angle between the radii drawn from the centre of the circle to the points $A_i$ and $A_{i+1}$ for $i=1,\ldots,n-2$ is equal to

$$\alpha_i=\frac{2\pi}{n-2}-(n-2-i)\varepsilon.$$

The angle between the radii drawn from the centre of the circle to the points $A_{n-1}$ and $A_1$ is then equal to $\alpha_{n-1}=\frac{(n-2)(n-3)}{2}\varepsilon$. Place the point $A_n$ outside of the circle on the extension of the radius containing $A_{n-1}$ at the same distance $d$ from $A_{n-1}$ as the distance between points $A_1$ and $A_2$. (In Figure 4, $n=6$.) It is straightforward to verify that the points $A_1,\ldots,A_n$ satisfy the condition of the problem.

On the other hand, suppose that there exists a construction for $n=3$. Let the cyclic walk be $A_1\to A_2\to A_3\to A_1$. Then $d(A_1,A_2)>d(A_1,A_3)$, $d(A_2,A_3)>d(A_2,A_1)$ and $d(A_3,A_1)>d(A_3,A_2)$, where $d(X,Y)$ denotes the distance between $X$ and $Y$. But these three inequalities cannot hold simultaneously.



# <lo-sample/> WW.BW.2012.C12

Call an $n$-tuple $(a_1,\ldots,a_n)$ *occasionally periodic* if there exist positive integers $i$, $p$ with $i+2p \leq n$ such that for every positive integer $j$ with $j \leq p$, $a_{i+j}=a_{i+p+j}$. Let $k$ be a positive integer. Find the least positive integer $n$ for which there exists an $n$-tuple $(a_1,\ldots,a_n)$ of non-negative integers less than $k$, which is not occasionally periodic but whose arbitrary extension $(a_1,\ldots,a_n,a_{n+1})$, where $a_{n+1}$ is a non-negative integer less than $k$, is occasionally periodic.

<small>

* domain:Comb
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$2^k-1$

</small>

## Solution-1

**Answer:** $2^k-1$.

We first prove that each tuple with the required properties contains at least $2^k-1$ terms. Let $(a_1,\ldots,a_n)$ be such a tuple with all terms less than $k$.

In an arbitrary extension $(a_1,\ldots,a_n,a_{n+1})$ with $a_{n+1}<k$, the end of the second instance of any repeating interval in it obviously coincides with the end of the whole $n+1$-tuple. For every $i<k$, denote by $p_i$ the length of a repeating interval in $(a_1,\ldots,a_n,i)$.

Consider arbitrary two different numbers $i_1$, $i_2$, both less than $k$. Clearly $p_{i_1}\ne p_{i_2}$, as otherwise $i_1=a_{n+1-p_{i_1}}=a_{n+1-p_{i_2}}=i_2$. W.l.o.g., $p_{i_1}<p_{i_2}$. Suppose that $p_{i_2}<2p_{i_1}$. Then, for each positive integer $j\leq p_{i_2}-p_{i_1}$,

$$\begin{aligned}
a_{n+1-2p_{i_1}+j}&=a_{n+1-p_{i_1}+j}=a_{n+1-p_{i_2}+(p_{i_2}-p_{i_1})+j}\\
&=a_{n+1-2p_{i_2}+(p_{i_2}-p_{i_1})+j}=a_{n+1-2p_{i_1}-(p_{i_2}-p_{i_1})+j},
\end{aligned}$$

because $j\leq p_{i_2}-p_{i_1}<2p_{i_1}-p_{i_1}=p_{i_1}$, also implying $p_{i_2}-p_{i_1}+j<p_{i_2}$. Therefore the tuple $(a_1,\ldots,a_n)$ is occasionally periodic, leading to a contradiction. Hence $p_{i_2}\geq 2p_{i_1}$.

As there are $k$ lengths $p_i$ and each two of them differ from each other at least $2$ times, the length of the longest repeating interval in a tuple $(a_1,\ldots,a_n,a_{n+1})$ is at least $2^{k-1}$. Consequently, $n+1\geq 2\cdot 2^{k-1}=2^k$, whence $n\geq 2^k-1$.

It remains to construct a tuple of length $2^k-1$ with the required properties. For $k=1$, we can take $L_1=(0)$, since the only way to extend it would be with number $0$ that leads to the occasionally periodic tuple $(0,0)$. Whenever $L_k$ is a tuple of length $2^k-1$ with the required properties, we form a new tuple $L_{k+1}$ that consists of all terms of $L_k$, followed by $k$, followed by all terms of $L_k$ again. The result contains $2^{k+1}-1$ terms that are all non-negative integers less than $k+1$. By the choice of $L_k$ and the construction of $L_{k+1}$, it is impossible to extend $L_{k+1}$ with numbers less than $k$ without making it occasionally periodic. But it cannot be extended with $k$ either, as the extension would consist of two consecutive equal blocks.

### Remark

It is natural to ask how long a sequence containing only $k$ different objects can be if it is not occasionally periodic. It is easy to see that, in the case $k=1$, such a sequence can contain only $1$ element and, in the case $k=2$, it can contain up to $3$ elements (consecutive terms must be different and the tuple $(0,1,0)$ cannot be extended). Axel Thue, a Norwegian mathematician, proved more than a hundred years ago that, in the case $k>2$, it is possible to construct an infinite sequence that does not contain consecutive equal blocks. This does not contradict the statement of the problem (although there exists a tuple of length $2^k-1$ that cannot be extended without introducing occasional periodicity, extension of many other tuples of that and greater length is possible). For example, in the case $k=3$, the beginning of a suitable sequence is $01202102012021012102012021020121012021012102012101202102012\ldots$.



# <lo-sample/> WW.BW.2012.G1

Let $ABC$ be a triangle with $\angle A = 60^\circ$. Point $T$ lies inside the triangle in such a way that $\angle ATB = \angle BTC = \angle CTA = 120^\circ$. Let $M$ be the midpoint of $BC$. Prove that $TA + TB + TC = 2AM$.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Rotate the triangle $ABC$ by $60^\circ$ around the point $A$ (Figure 5 – missing in the source file). Let $T'$ and $C'$ be the images of $T$ and $C$, respectively. Then the triangle $ATT'$ is equilateral and $\angle AT'C'=120^\circ$, meaning that $B$, $T$, $T'$, $C'$ are collinear and $TA+TB+TC=BC'$. Let $A'$ be a point such that $ABA'C$ is a parallelogram. Then $2AM=AA'$. It remains to observe that the triangles $BAC'$ and $ABA'$ are equal, since $BA$ is common, $\angle BAC'=120^\circ=\angle A'BC$, and $AC'=BA'$.

### Remark

The rotation used here is the same as that used in finding a point $P$ in the triangle such that the total distance from the three vertices of the triangle to $P$ is the minimum possible (Fermat point); this is exactly the point $T$ in the problem.



# <lo-sample/> WW.BW.2012.G2

Let $ABCD$ be a quadrilateral inscribed in the circle with the centre $O$. The midpoints of the sides $AB$, $BC$, $CD$, $DA$ are $K$, $L$, $N$, $M$, respectively. Tangents to the circumcircle of the triangle $KOM$ in the points $K$ and $M$ intersect in the point $X$. Tangents to the circumcircle of the triangle $LON$ in the points $L$ and $N$ intersect in the point $Y$. Prove that the line $XY$ passes through the point $O$.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Consider the inversion with respect to the circumcircle $c$ of $ABCD$ (Figures 6 and 7 – missing in the source file). Let $I_K$, $I_L$ etc. be the images of the points $K$, $L$ etc. Then $I_K$ is the intersection point of the tangent lines to $c$ in points $A$ and $B$. The points $I_L$, $I_M$, $I_N$ can be described analogously, the quadrilateral $I_KI_LI_MI_N$ is circumscribed and $c$ is its incircle. The image of the circle $KOM$ is the line $I_KI_M$, the image of the circle $LON$ is the line $I_LI_N$. Then $I_X$ is the intersection point of the circles that pass through $O$ and touch the line $I_KI_M$ in points $I_K$ and $I_M$. Hence the line $I_XO$ is the radical axis of these circles and passes through the midpoint of the segment $I_KI_M$. Analogously the line $I_YO$ passes through the midpoint of the segment $I_LI_N$. But for circumscribed quadrilateral midpoints of its diagonals and the centre $O$ of its incircle are collinear. Therefore the line $XY$ passes through $O$.



# <lo-sample/> WW.BW.2012.G3

Two circles $c_1$ and $c_2$ touch externally at point $C$. They also touch internally a third circle $c$ at points $A_1$ and $A_2$, respectively. Let a tangent to $c_1$ and $c_2$ touch the circles at $B_1$ and $B_2$, respectively ($B_1 \ne B_2$). Show that $A_1B_1$ and $A_2B_2$ meet at a point on $c$.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $D$ be the point of intersection of $c$ and the common tangent of $c_1$ and $c_2$ at $C$, such that $D$ and $C$ lie on different sides from $B_1B_2$. Now let $A_1D$ intersect $c_1$ also at $E_1$ and $A_2D$ intersect $c_2$ also at $E_2$ (Figure 8 – missing in the source file).

Let $F$ be the second intersection point of $CD$ with $c$ and $G_1$ be the second intersection point of $A_1F$ with $c_1$. Since $DF$ is the radical axis of $c_1$ and $c_2$, the triangles $DE_1E_2$ and $DA_2A_1$ are similar. Note that $\angle A_1E_1G_1=\alpha=\angle A_1DF$, where $\alpha$ is the angle between line $A_1F$ and the common tangent to $c_1$ and $c$ at $A_1$. Hence $E_1G_1\parallel DF$. So

$$\angle DE_1E_2=\angle DA_2A_1=\angle DFA_1=\angle E_1G_1A_1$$

implying that $E_1E_2$ is tangent to $c_1$ at $E_1$. By symmetry, $E_1E_2$ is also tangent to $c_2$ at $E_2$.

Thus $E_1=B_1$ and $E_2=B_2$, leading to the desired result.


## Solution-2

Define $D$, $E_1$, $E_2$ like in Solution 1, and note the similarity of triangles $DE_1E_2$ and $DA_2A_1$ like there. We prove in another way that $E_1E_2$ touches both $c_1$ and $c_2$. Let $O$, $O_1$, $O_2$ be the centres of circles $c$, $c_1$, $c_2$, respectively. A homothety with centre $A_1$ taking $O_1$ to $O$ shows that triangle $DOA_1$ is similar to triangle $E_1O_1A_1$. Now consider three cases.

* If points $O$ and $A_2$ lie on the same side from $A_1D$ (Figure 9 – missing in the source file) then $\angle DE_1E_2=\angle DA_2A_1=\frac12\angle DOA_1=\frac12\angle E_1O_1A_1$. As $O_1E_1A_1$ is isosceles, $\angle A_1E_1O_1=90^\circ-\frac12\angle E_1O_1A_1$. So $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2-\angle A_1E_1O_1=180^\circ-90^\circ=90^\circ$.

* If points $O$ and $A_2$ lie on different sides from $A_1D$ (Figure 10 – missing in the source file) then $\angle DE_1E_2=\angle DA_2A_1=180^\circ-\frac12\angle DOA_1=180^\circ-\frac12\angle E_1O_1A_1$ and $\angle A_1E_1O_1=90^\circ-\frac12\angle E_1O_1A_1$. So $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2+\angle A_1E_1O_1=90^\circ$.

* If point $O$ lies on $A_1D$ (Figure 11 – missing in the source file) then $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2=180^\circ-\angle DA_2A_1=180^\circ-90^\circ=90^\circ$ because $A_1D$ is a diameter.

Consequently, $E_1E_2$ is tangent to $c_1$ in all cases. Similarly, $E_1E_2$ is also tangent to $c_2$.

### Remark 1

The problem can be given in the following alternative version. Two circles $c_1$ and $c_2$ touch externally at $C$. They also touch internally a third circle $c$ with centre $O$ at points $A_1$ and $A_2$, respectively. The tangent to $c_1$ and $c_2$ at $C$ intersects $c$ at $D$ and $F$. Prove that the other common tangents of $c_1$ and $c_2$ are perpendicular to $OD$ and $OF$, respectively.

Since $DO\parallel E_1O_1$, the above proof applies to the second version as well.

### Remark 2

Compare also with problem G13.



# <lo-sample/> WW.BW.2012.G4

Let $P_0$, $P_1$, $\ldots$, $P_8 = P_0$ be successive points on a circle such that the segments $P_iP_{i+4}$, $i = 1$, $\ldots$, $4$, have a common point $Q$ and all the angles $\angle P_{i-1}QP_i$, $i = 1$, $\ldots$, $8$, are equal to $45^\circ$. Prove that the sum

$$\sum_{i=1}^{8} P_{i-1}P_i^2$$

is minimal if and only if $Q$ is the centre of the circle.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By the cosine law we have (Figure 12 – missing in the source file)

$$P_{i-1}P_i^2=QP_{i-1}^2+QP_i^2-\sqrt{2}\cdot QP_{i-1}\cdot QP_i.$$

Hence, using the AM-GM inequality,

$$\sum_{i=1}^{8} P_{i-1}P_i^2=\sum_{i=1}^{8}(2\cdot QP_i^2-\sqrt{2}\cdot QP_{i-1}\cdot QP_i)\geq (2-\sqrt{2})\sum_{i=1}^{8} QP_i^2.$$

The equality holds if and only if all distances $QP_i$ are equally large, i.e. $Q$ is the centre of the circle. So it remains to show that the sum in the last expression is independent of $Q$. Indeed, by the Pythagorean theorem,

$$\sum_{i=1}^{8} QP_i^2=(P_0P_2^2+P_4P_6^2)+(P_1P_3^2+P_5P_7^2)=2d^2,$$

where $d$ is the diameter of the circle. The last equality follows form the fact that $P_0P_2P_4P_6$ is a cyclic quadrilateral with perpendicular diagonals, so $P_0P_2^2+P_4P_6^2=d^2$.

### Remark

The sum $\sum_{i=1}^{8} QP_i^2=\sum_{i=1}^{4} QP_{2i-1}^2+\sum_{i=1}^{4} QP_{2i}^2$ can also be computed easily using coordinates, e.g. expressing each term by the coordinates of $Q$.



# <lo-sample/> WW.BW.2012.G5

In triangle $ABC$ let $D$, $E$ and $F$ be points on the sides $BC$, $CA$ and $AB$, respectively, such that $AD$, $BE$ and $CF$ are concurrent. Let $P$ and $Q$ be points on the side $BC$ such that $EP$ and $FQ$ meet at $X$, and $EQ$ and $FP$ meet at $Y$. Show that $X$ lies on the line $AD$ if and only if $Y$ lies on the line $AD$.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $L$ be the point of intersection of $AD$, $BE$ and $CF$, and assume that $EP$ and $FQ$ meet in a point $X$ on $AD$ (Figure 13 – missing in the source file). Applying Menelaos’ theorem to the triangles $BDA$ and $CDL$ and the line $FQ$ and to the triangles $CDA$ and $BDL$ and the line $EP$ we get

$$\frac{BQ\cdot DX\cdot AF}{DQ\cdot AX\cdot BF}=1\,, \tag{9}$$

$$\frac{CQ\cdot DX\cdot LF}{DQ\cdot LX\cdot CF}=1\,, \tag{10}$$

$$\frac{CP\cdot DX\cdot AE}{DP\cdot AX\cdot CE}=1\,, \tag{11}$$

$$\frac{BP\cdot DX\cdot LE}{DP\cdot LX\cdot BE}=1\,. \tag{12}$$

Applying Ceva’s theorem to triangle $BCA$ and the point $L$ and to triangle $BCL$ and the point $A$ gives

$$\frac{BD\cdot CE\cdot AF}{CD\cdot AE\cdot BF}=1\,, \tag{13}$$

$$\frac{BD\cdot CF\cdot LE}{CD\cdot LF\cdot BE}=1\,. \tag{14}$$

Multiplying $(9)$ and $(12)$ and dividing by $(10)$, $(11)$, $(13)$ and $(14)$ we obtain

$$\frac{BP\cdot BQ\cdot CD^2}{CP\cdot CQ\cdot BD^2}=1\,, \tag{15}$$

Since for a given $P$ just one $Q$ on the side $BC$ satisfies this equation it is also a sufficient condition for $EP$ and $FQ$ meeting on the line $AD$, and since it is symmetric in $P$ and $Q$ the assertion follows.

### Remark

In terms of cross ratios $(15)$ reads $(B,C;P,D)(B,C;Q,D)=1$, and students familiar with cross ratios may derive this relation by projecting $BC$ onto itself from $E$ and $F$ via $AD$.


## Solution-2

The figure can be transformed projectively so that triangle $ABC$ is isosceles with top point $A$ and $L$ lies on the height from $A$. Then $E$ and $F$ are symmetric with respect to $AD$, and $EP$ and $FQ$ meet on $AD$ if and only if $P$ and $Q$ are symmetric with respect to $D$. So do $EQ$ and $FP$.



# <lo-sample/> WW.BW.2012.G6

Let $ABC$ be an acute-angled triangle, and let $H$ be its orthocentre. Denote by $H_A$, $H_B$ and $H_C$ the second intersection of the circumcircle with the altitudes from $A$, $B$ and $C$ respectively. Show that

$$S_{H_AH_BH_C} \leq S_{ABC}.$$

(Here, $S_{XYZ}$ denotes the area of the triangle $XYZ$.)

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We know that the points $H_A$, $H_B$ and $H_C$ are in fact the reflection of $H$ on the sides (Figure 14 – missing in the source file). Since $ABC$ is acute (i.e. $H$ lies in the interior of $ABC$), we have $S_{AH_CBH_ACH_B}=2S_{ABC}$. We thus have to show that $2S_{H_AH_BH_C}\leq S_{AH_CBH_ACH_B}$, which is equivalent to

$$S_{H_AH_BH_C}\leq S_{H_ACH_B}+S_{H_BAH_C}+S_{H_CBH_A}.$$

Notice that the triangles on the RHS are isosceles (e.g. $H_AC=HC=H_BC$). If now for example $\angle H_AH_BH_C\geq 90^\circ$, then obviously already $S_{H_AH_BH_C}\leq S_{H_ABH_C}$. It may therefore be supposed that $H_AH_BH_C$ is acute-angled. Denote by $M$ its orthocentre, which then lies inside the triangle. Denote by $M_A$, $M_B$ and $M_C$ the reflections of the orthocentre on the sides $H_BH_C$, $H_CH_A$ and $H_AH_B$, respectively. These lie on the circumcircle, and therefore we have $S_{H_BM_AH_C}\leq S_{H_BAH_C}$, $S_{H_CM_BH_A}\leq S_{H_CBH_A}$ and $S_{H_AM_CH_B}\leq S_{H_ACH_B}$. Since

$$S_{H_AH_BH_C}=S_{H_BM_AH_C}+S_{H_CM_BH_A}+S_{H_AM_CH_B},$$

we arrive to the required result.


## Solution-2

Let the angles of $ABC$ be denoted by $\alpha$, $\beta$ and $\gamma$, the radius of the circumcircle by $R$. Then

$$S_{ABC}=2R^2\sin\alpha\sin\beta\sin\gamma.$$

By peripheric angles we get

$$\angle H_AH_BH_C=\angle H_AH_BB+\angle BH_BH_C=\angle H_AAB+\angle BCH_C=180^\circ-2\beta,$$

and correspondingly $\angle H_BH_CH_A=180^\circ-2\gamma$ and $\angle H_CH_AH_B=180^\circ-2\alpha$. Thus

$$\begin{aligned}
S_{H_AH_BH_C}&=2R^2\sin(180^\circ-2\beta)\sin(180^\circ-2\gamma)\sin(180^\circ-2\alpha)\\
&=2R^2\sin(2\beta)\sin(2\gamma)\sin(2\alpha)=8S_{ABC}\cos\alpha\cos\beta\cos\gamma\\
&\leq 8S_{ABC}\left(\frac{\cos\alpha+\cos\beta+\cos\gamma}{3}\right)^3\leq S_{ABC},
\end{aligned}$$

where the last inequality follows from Jensen’s inequality for the cosine function.

### Remark

There are also other solutions that combine the ideas appearing in Solutions 1 and 2 in different way.



# <lo-sample/> WW.BW.2012.G7

Given an acute-angled triangle $ABC$, let $D$ be the foot of the altitude dropped from the vertex $C$. Let $E$ be a point on the segment $CD$ such that

$$\frac{DE}{EC}=\frac{AD}{DB}$$

and let $F$ be the projection of $D$ onto the line $AE$. Prove that the angle $BFC$ is a right angle.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Complete the right triangle $CDB$ to a rectangle $CDBG$ (Figure 15 – missing in the source file). Then it follows from the assumed equality that

$$\frac{DE}{BG}=\frac{DE}{DC}=\frac{DE}{DE+EC}=\frac{AD}{AD+DB}=\frac{AD}{AB}$$

and therefore the points $A$, $E$, $G$ are collinear. Hence $\angle DFG=\angle DFE=90^\circ=\angle DCG$, which implies that the circumcircle of rectangle $CDBG$ passes through $F$. Consequently, $\angle BFC=\angle BDC=90^\circ$ as desired.



# <lo-sample/> WW.BW.2012.G8

Given a triangle $ABC$, let its incircle touch the sides $BC$, $CA$, $AB$ at $D$, $E$, $F$, respectively. Let $G$ be the midpoint of the segment $DE$. Prove that

$$\angle EFC=\angle GFD.$$

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $\omega$ be the circumcircle of the triangle $CEF$ and let $H$ be the second point of intersection of the circle $\omega$ with the line $CG$ (Figure 16 – missing in the source file). Assume also, without loss of generality, that $AC<BC$. (If $AC=BC$, the whole problem becomes trivial due to symmetry.) Then the points $G$, $H$, $B$ lie on the same side of the line $CF$ and the vertex $A$ lies on the opposite side. The points $E$, $F$, $H$, $C$ lie on the circle $\omega$ while the points $E$ and $D$ are symmetric with respect to the line $CH$. Hence

$$\angle EFC=\angle EHC=\angle CHD. \tag{*}$$

The line $AC$ is tangent to the incircle of $ABC$ at $E$, so we have $\angle GDF=\angle EDF=\angle AEF=180^\circ-\angle CEF$. Now, using the circle $\omega$, we see that $\angle CEF=180^\circ-\angle CHF=180^\circ-\angle GHF$. Combining the above relations we conclude that $\angle GDF=\angle GHF$, so that the points $G$, $F$, $H$, $D$ lie on a circle. Therefore $\angle CHD=\angle GHD=\angle GFD$, which together with $(*)$ proves the assertion of the problem.

### Remark

This problem is trivial for those who rely on the following known result: *a symmedian through one of the vertices of a triangle passes through the point of intersection of the tangents to the circumcircle at the other two vertices* (http://www.cut-the-knot.org/Curriculum/Geometry/Symmedian.shtml#explanation). Applying this result to triangle $DEF$ and the symmedian through $F$ gives that the symmedian coincides with $FC$. Now use the definition of symmedian.



# <lo-sample/> WW.BW.2012.G9

Let $PA_1A_2\ldots A_{n-1}$ and $PB_1B_2\ldots B_{n-1}$ be two regular $n$-gons in the plane that do not coincide (vertices are given clockwise). Prove that lines $A_1B_1$, $A_2B_2$, $\ldots$, $A_{n-1}B_{n-1}$ meet in one point.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Take arbitrary vertex $A\ne P$ of the first polygon and the corresponding vertex $B$ of the other polygon. Then the central angle of chord $PA$ in the circumcircle of the first polygon and that of chord $PB$ in the circumcircle of the other one are equal. Hence the corresponding inscribed angles are also equal. If $P$ is the only common point of the circumcircles of the two polygons then the inscribed angles are equal to the angle between these chords and the common tangent to the circumcircles at $P$ (Figure 17 – missing in the source file). Hence $P$, $A$, $B$ are collinear, which means that all $A_iB_i$ pass through $P$.

Otherwise, let $Q$ be the other common point of the two circumcircles. By the equality of corresponding inscribed angles, either $\angle PQA=\angle PQB$ or $\angle PQA=180^\circ-\angle PQB$. Letting points $A$ and $B$ move along the circles, one can notice that $Q$ lies on the same side from chords $PA$ and $PB$ if and only if $A$ and $B$ lie on the same side from line $PQ$ (Figures 18–20 – missing in the source file). Hence $Q$, $A$, $B$ are collinear, which means that all $A_iB_i$ pass through $Q$.


## Solution-2

It follows from the similarity of $n$-gons that $\angle A_iPB_i=\angle A_jPB_j$ (the angle between lines $PA_i$ and $PA_j$ is the same as between lines $PB_i$ and $PB_j$) and $A_iP:B_iP=A_jP:B_jP$.

If some $A_iB_i$ passes through $P$ (Figure 21 – missing in the source file), then $\angle A_iPB_i=\angle A_jPB_j$ implies that all $A_iB_i$ pass through $P$. Hence $P$ is the point looked for.

If none of $A_iB_i$ passes through $P$ (Figure 22 – missing in the source file), then the triangles $A_iPB_i$ and $A_jPB_j$ are similar, implying that lines $A_iB_i$ and $A_jB_j$ are not parallel (otherwise $P$, $A_i$ and $A_j$ would be collinear). Denote by $Q_{i,j}$ the meeting point of lines $A_iB_i$ and $A_jB_j$; by assumption, $Q_{i,j}\ne P$. From the equality $\angle PA_iB_i=\angle PA_jB_j$, a case study shows that either $\angle Q_{i,j}A_iP=\angle Q_{i,j}A_jP$ and $A_i$, $A_j$ lie on the same side from $PQ_{i,j}$, or $\angle Q_{i,j}A_iP=180^\circ-\angle Q_{i,j}A_jP$ and $A_i$, $A_j$ lie on different sides from $PQ_{i,j}$. Therefore points $P$, $A_i$, $A_j$ and $Q_{i,j}$ are concyclic, whence $Q_{i,j}$ belongs to the circumcircle of $PA_1A_2\ldots A_{n-1}$. By symmetry, $Q_{i,j}$ also belongs to the circumcircle of $PB_1B_2\ldots B_{n-1}$. But there is only one point other than $P$ common to both these circles. Hence all points $Q_{i,j}$ coincide and all lines $A_iB_i$ meet in this point.



# <lo-sample/> WW.BW.2012.G10

The circumcentre $O$ of a given cyclic quadrilateral $ABCD$ lies outside the diagonal $AC$ but inside the quadrilateral. The diagonals of the quadrilateral intersect at $I$. The circumcircle of the triangle $AOI$ meets the sides $AD$ and $AB$ at points $P$ and $Q$, respectively; the circumcircle of the triangle $COI$ meets the sides $CB$ and $CD$ at points $R$ and $S$, respectively. Prove that $PQRS$ is a parallelogram.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume w.l.o.g. that angle $ABC$ is obtuse (otherwise switch $B$ and $D$, Figure 23 – missing in the source file). As $A$, $I$, $O$ and $P$ are concyclic, we get $\angle QAI=\angle QOI$; similarly $\angle RCI=\angle ROI$. Hence

$$\begin{aligned}
\angle QOR&=\angle QOI+\angle ROI=\angle QAI+\angle RCI=\angle BAC+\angle BCA\\
&=180^\circ-\angle ABC=180^\circ-\angle QBR.
\end{aligned}$$

It follows that points $Q$, $O$, $R$ and $B$ are concyclic.

Furthermore, $\angle PAI=180^\circ-\angle POI$ and $\angle SCI=180^\circ-\angle SOI$ imply

$$\begin{aligned}
\angle POS&=360^\circ-\angle POI-\angle SOI=\angle PAI+\angle SCI=\angle DAC+\angle DCA\\
&=180^\circ-\angle ADC=180^\circ-\angle PDS.
\end{aligned}$$

Hence also points $P$, $O$, $S$ and $D$ are concyclic.

As $O$ is the circumcentre of $ABCD$, we have $AO=OB$ and $\angle BAO=\angle OBA$. These are inscribed angles in circumcircles of $APQ$ and $BQR$, respectively, and both of them are based on the same chord $OQ$. Therefore the radii of these two circumcircles are equal. Similarly, the radii of circumcircles of $BQR$, $CRS$ and $DSP$ are also equal.

As $\angle QAP=\angle BAD=180^\circ-\angle BCD=180^\circ-\angle RCS$ and radii of the circumcircles of $AQOP$ and $ORCS$ are equal, the chords $QP$ and $RS$ have equal lengths; similarly also $QR$ and $PS$ have equal lengths. Thus $PQRS$ is a parallelogram.

### Remark

In the case of $O$ lying in the diagonal $AC$, the necessary triangles $AOI$ and $COI$ are degenerate and have no circumcircle. The statement of the problem still holds if the circumcentre of $ABCD$ does not lie inside the quadrilateral (Figure 24 – missing in the source file) and even if the circumcircles of $AOI$ and $COI$ meet prolongations of sides.



# <lo-sample/> WW.BW.2012.G11

Let the incircle of triangle $ABC$ be $c$. For each vertex $X$ of the triangle, circle $c_X$ is tangent to $c$ as well as to the two sides adjacent to $X$. Let $S$, $S_A$, $S_B$, $S_C$ denote the areas of circles $c$, $c_A$, $c_B$, $c_C$, respectively. Show that

$$S_A+S_B+S_C\geq\frac{1}{3}S.$$

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $O$ be the incentre of $ABC$. Let $r$, $r_A$, $r_B$, $r_C$ be the radii of $c$, $c_A$, $c_B$, $c_C$, respectively. Let $A'B'C'$ be the triangle obtained by reflecting $ABC$ from the point $O$; then $c$ is also the incircle of $A'B'C'$. Let $A''$, $B''$, $C''$ be the intersection point of $AB$ and $A'C'$, the intersection point of $BC$ and $B'A'$, and the intersection point of $CA$ and $C'B'$, respectively, and let $A'''$, $B'''$, $C'''$ be the corresponding reflections from $O$ (Figure 25 – missing in the source file).

Let $q_A$, $q_B$, $q_C$ be the radii of the incircles of triangles $AB'''C''$, $A''BC'''$, $A'''B''C$, respectively. Obviously $q_A\leqslant r_A$, $q_B\leqslant r_B$, $q_C\leqslant r_C$. Triangles $AB'''C''$, $A''BC'''$, $A'''B''C$ are similar to triangle $ABC$ by corresponding sides being parallel; let the similarity ratios be $k_A$, $k_B$, $k_C$, respectively. As $AB'''+A''B+A'''B''=AB'''+A''B+A''B'''=AB$, we have $k_A+k_B+k_C=1$. Therefore $q_A+q_B+q_C=r$. By AM-QM,

$$\sqrt{\frac{r_A^2+r_B^2+r_C^2}{3}}\geqslant \frac{r_A+r_B+r_C}{3}\geqslant \frac{q_A+q_B+q_C}{3}=\frac{r}{3},$$

implying $r_A^2+r_B^2+r_C^2\geqslant \frac{r^2}{3}$. Consequently, $\frac{S_A+S_B+S_C}{S}=\frac{r_A^2+r_B^2+r_C^2}{r^2}\geqslant \frac{1}{3}$ and we are done.


## Solution-2

Let the radii of $c$, $c_A$, $c_B$, $c_C$ be $r$, $r_A$, $r_B$, $r_C$, respectively, and the centres be $O$, $O_A$, $O_B$, $O_C$, respectively. Let the points of tangency of $c_A$ and $c$ on the side $AB$ be $X$ and $Y$, respectively (Figure 26 – missing in the source file). Denote the semi-angles of $ABC$ by $\alpha$, $\beta$, $\gamma$. From similar triangles $AXO_A$ and $AYO$, we get

$$\frac{\frac{R}{\sin\alpha}-R-r_A}{r_A}=\frac{O_AA}{O_AX}=\frac{OA}{OY}=\frac{\frac{R}{\sin\alpha}}{R},$$

simplifying to

$$\frac{r_A}{R}=\frac{1-\sin\alpha}{1+\sin\alpha}=\frac{1-\cos(90^\circ-\alpha)}{1+\cos(90^\circ-\alpha)}=\frac{\sin^2\frac{90^\circ-\alpha}{2}}{\cos^2\frac{90^\circ-\alpha}{2}}=\tan^2\frac{90^\circ-\alpha}{2}.$$

Defining $f(x)=\tan^4\frac{90^\circ-x}{2}$, we thus have $\left(\frac{r_A}{r}\right)^2=f(\alpha)$ and, analogously, $\left(\frac{r_B}{r}\right)^2=f(\beta)$ and $\left(\frac{r_C}{r}\right)^2=f(\gamma)$. The derivative

$$f'(x)=-2\tan^3\frac{90^\circ-x}{2}\left(1+\tan^2\frac{90^\circ-x}{2}\right)$$

is clearly increasing on the interval $0^\circ\leqslant x<90^\circ$. The function $f$ is thus convex, and an application of Jensen’s inequality produces

$$\begin{aligned}
\frac{S_A+S_B+S_C}{S}&=\frac{r_A^2+r_B^2+r_C^2}{r^2}=\left(\frac{r_A}{r}\right)^2+\left(\frac{r_B}{r}\right)^2+\left(\frac{r_C}{r}\right)^2=f(\alpha)+f(\beta)+f(\gamma)\\
&\geqslant 3f\left(\frac{\alpha+\beta+\gamma}{3}\right)=3f(30^\circ)=3\tan^4 30^\circ=\frac13,
\end{aligned}$$

as desired.



# <lo-sample/> WW.BW.2012.G12

A pentagon is inscribed in a circle of radius $2$. The circumcentre lies inside the pentagon. The length of one of the sides of the pentagon is $2$. Find all possible values of the area of the pentagon.

<small>

* domain:Geom
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All values in $\left(2\sqrt3,\,2(\sqrt2+\sqrt6)+\sqrt3\right]$

</small>

## Solution-1

**Answer:** all real values in the interval $\left(2\sqrt3,2(\sqrt2+\sqrt6)+\sqrt3\right]$.

Let the pentagon be $ABCDE$, with $AE=2$. Whenever $X$ and $Y$ are fixed on the circle and $Z$ is moving along one arc between them, the area of triangle $XYZ$ is maximized if $XZ=YZ$ (since the chord $XY$ is a fixed base of the triangle and the corresponding altitude is maximized if $XZ=YZ$). Consequently, if $B$, $C$, $D$ are not equally spaced between $A$ and $E$, one can enlarge the area of the pentagon by moving one point towards the midpoint of the arc between its two neighbours. Thus the pentagon attains its maximum area when points $B$, $C$, $D$ are equally spaced between $A$ and $E$ (Figure 27 – missing in the source file). We then have

$$S_{\triangle OEA}=2\sin60^\circ=\sqrt3,$$

$$S_{\triangle OAB}=S_{\triangle OBC}=S_{\triangle OCD}=S_{\triangle ODE}=2\sin75^\circ=\frac{\sqrt2+\sqrt6}{2},$$

yielding the area $2(\sqrt2+\sqrt6)+\sqrt3$.

The minimum area is achieved in the process opposite to that explored in the maximum case. Take an arbitrary pentagon satisfying the conditions of the problem, where $AE=2$. Denote the points on the circle diametrically opposite to $A$ and $E$ by $A'$ and $E'$, respectively. If the chosen pentagon has at least one vertex between $A'$ and $E'$, we can decrease its area by moving the other two unfixed vertices infinitely close to their neighbours. Finally, we can move the vertex between $A'$ and $E'$ infinitely close to either $A'$ or $E'$, maintaining $O$ inside the polygon. The area is going infinitely close to $2\cdot 2\sin 60^\circ=2\sqrt{3}$ (Figure 28 – missing in the source file), implying that it was greater than this value initially. If there is no vertex between $A'$ and $E'$, then we can first move one vertex, w.l.o.g. let it be $D$, arbitrarily close to its neighbour as previously. Then move one of the remaining two unfixed points $B$ and $C$ as much as possible so that the area of the polygon decreases and the circumcentre remains inside the polygon. If the moving point goes arbitrarily close to either $A'$ or $E'$ then we can proceed as in the first case. Otherwise, the moving point ends up arbitrarily close to the point diametrically opposite to the other unfixed point (Figure 29 – missing in the source file). As the sum of the central angles corresponding to chords $AB$ and $CE$ becomes arbitrarily close to $120^\circ$, one of them will lie between $60^\circ$ and $120^\circ$. Hence the area is greater than $2\cdot 2\sin 60^\circ=2\sqrt{3}$ again.


## Solution-2

**Answer:** all real values in the interval $\left(2\sqrt3,2(\sqrt2+\sqrt6)+\sqrt3\right]$.

Let the pentagon be $ABCDE$ with $AE=2$. Let the circumcentre be $O$ denote the central angles $\alpha_1=\angle AOB$, $\alpha_2=\angle BOC$, $\alpha_3=\angle COD$, $\alpha_4=\angle DOE$, so that $\alpha_1+\alpha_2+\alpha_3+\alpha_4=360^\circ-60^\circ=300^\circ$ (Figure 30 – missing in the source file). The area of the pentagon is $S=\sqrt{3}+2(\sin\alpha_1+\sin\alpha_2+\sin\alpha_3+\sin\alpha_4)$. As $O$ must remain inside the pentagon, all $\alpha_i$ are less than $180^\circ$, whence all $\sin\alpha_i$ are positive.

As sine is convex between $0^\circ$ and $180^\circ$, Jensen’s inequality implies

$$\begin{aligned}
\frac{\sin\alpha_1+\sin\alpha_2+\sin\alpha_3+\sin\alpha_4}{4}
&\leq \sin\left(\frac{\alpha_1+\alpha_2+\alpha_3+\alpha_4}{4}\right)\\
&=\sin\frac{300^\circ}{4}=\sin 75^\circ=\frac{\sqrt{6}+\sqrt{2}}{4},
\end{aligned}$$

giving $\sin\alpha_1+\sin\alpha_2+\sin\alpha_3+\sin\alpha_4\leq\sqrt{6}+\sqrt{2}$. Hence $S\leq\sqrt{3}+2(\sqrt{6}+\sqrt{2})$.

For establishing the lower bound, consider three cases.

* If at least one $\alpha_i$ lies in the interval from $60^\circ$ to $120^\circ$ then $\sin\alpha_i\geq\frac{\sqrt{3}}{2}$.

* If two of the central angles, say $\alpha_1$ and $\alpha_2$, are greater than $120^\circ$, then $\alpha_1+\alpha_2$ lies between $240^\circ$ and $300^\circ$ and $\alpha_1-\alpha_2$ lies between $-60^\circ$ and $60^\circ$. Hence

  $$\begin{aligned}
  \sin\alpha_1+\sin\alpha_2&=2\sin\frac{\alpha_1+\alpha_2}{2}\cos\frac{\alpha_1-\alpha_2}{2}\\
  &>2\sin 150^\circ\cos(\pm 30^\circ)=2\cdot\frac{1}{2}\cdot\frac{\sqrt{3}}{2}=\frac{\sqrt{3}}{2}.
  \end{aligned}$$

* If exactly one central angle, say $\alpha_1$, is greater than $120^\circ$, then at least one of the other three, say $\alpha_2$, is greater than $\frac{300^\circ-180^\circ}{3}=40^\circ$. We can assume that $\alpha_2<60^\circ$, as otherwise the first case applies. Now at least one of the remaining two angles, say $\alpha_3$, is greater than $\frac{300^\circ-180^\circ-60^\circ}{2}=30^\circ$. Thus

$$\sin\alpha_2+\sin\alpha_3>\sin40^\circ+\sin30^\circ>2\sin30^\circ=1>\frac{\sqrt3}{2}.$$

As all $\sin\alpha_i$ are positive, we have $\sin\alpha_1+\sin\alpha_2+\sin\alpha_3+\sin\alpha_4>\frac{\sqrt3}{2}$ in all cases. Consequently, $S>\sqrt3+2\cdot\frac{\sqrt3}{2}=2\sqrt3$.

The construction for $S=\sqrt3+2(\sqrt6+\sqrt2)$, as well as the process with $S\to2\sqrt3$, can be given as in Solution 1.

### Remark

The construction for minimum, using infinitary approximations, is probably out of scope of any olympiad mathematics for pupils. Reasonable alternatives would be to confine to the maximum case only or to let to prove that the area lies in $(2\sqrt3;\sqrt3+2(\sqrt6+\sqrt2)]$, without requiring any constructions for the bounds.



# <lo-sample/> WW.BW.2012.G13

Circles $c_1$, $c_2$ with centres $O_1$, $O_2$, respectively, intersect in two points and touch internally circle $c$ at points $A_1$ and $A_2$, respectively. The line passing through the intersection points of $c_1$ and $c_2$ intersects circle $c$ at points $D$ and $F$. Let $E_1$, $E_2$, $G_2$, $G_1$ be the second intersection point of line $A_1D$ with $c_1$, the second intersection point of line $DA_2$ with $c_2$, the second intersection point of line $A_2F$ with $c_2$ and the second intersection point of line $FA_1$ with $c_1$, respectively. Prove that $E_1$, $E_2$, $G_2$, $G_1$ are equidistant from the midpoint of line segment $O_1O_2$.

<small>

* domain:Geom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

First note that $\angle A_1G_1E_1=\alpha=\angle A_1FD$ where $\alpha$ is the angle between line $A_1D$ and the common tangent to $c_1$ and $c$ at $A_1$ (Figure 31 – missing in the source file). Analogously, $\angle A_2G_2E_2=\angle A_2FD$. Hence $E_1G_1\parallel DF\parallel E_2G_2$.

As $DF$ is the radical axis of $c_1$ and $c_2$, triangles $DE_1E_2$ and $DA_2A_1$ are similar. Thus $\angle DE_1E_2=\angle DA_2A_1=\angle DFA_1=\angle E_1G_1A_1$, implying that $E_1E_2$ is tangent to $c_1$ at $E_1$. By symmetry, $E_1E_2$ is tangent to $c_2$ at $E_2$, $G_1G_2$ is tangent to $c_2$ at $G_2$ and $G_1G_2$ is tangent to $c_1$ at $G_1$.

Thus $O_1E_1\perp E_1E_2$ and $O_2E_2\perp E_1E_2$, whence the midpoint of $O_1O_2$ lies on the perpendicular bisector of $E_1E_2$. Similarly, the midpoint of $O_1O_2$ lies on the perpendicular bisector of $G_1G_2$. Furthermore, $O_1O_2\perp DF$ implies $O_1O_2\perp E_1G_1$ and $O_1O_2\perp E_2G_2$. Thus $O_1O_2$ entirely lies on the common perpendicular bisector of $E_1G_1$ and $E_2G_2$. Hence the claim follows.


## Solution-2

Note the similarity of triangles $DE_1E_2$ and $DA_2A_1$ like in Solution 1. We prove in another way that $E_1E_2$ touches both $c_1$ and $c_2$. Let $O$ be the centre of circle $c$. A homothety with centre $A_1$ taking $O_1$ to $O$ shows that triangle $DOA_1$ is similar to triangle $E_1O_1A_1$. Now consider three cases.

* If points $O$ and $A_2$ lie on the same side from $A_1D$ (Figure 32 – missing in the source file) then $\angle DE_1E_2=\angle DA_2A_1=\frac12\angle DOA_1=\frac12\angle E_1O_1A_1$. As $O_1D_1A_1$ is isosceles, $\angle A_1E_1O_1=90^\circ-\frac12\angle E_1O_1A_1$. So $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2-\angle A_1E_1O_1=180^\circ-90^\circ=90^\circ$.
* If points $O$ and $A_2$ lie on different sides from $A_1D$ (Figure 33 – missing in the source file) then $\angle DE_1E_2=\angle DA_2A_1=180^\circ-\frac12\angle DOA_1=180^\circ-\frac12\angle E_1O_1A_1$ and $\angle A_1E_1O_1=90^\circ-\frac12\angle E_1O_1A_1$. So $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2+\angle A_1E_1O_1=90^\circ$.
* If point $O$ lies on $A_1D$ (Figure 34 – missing in the source file) then $\angle E_2E_1O_1=180^\circ-\angle DE_1E_2=180^\circ-\angle DA_2A_1=180^\circ-90^\circ=90^\circ$ because $A_1D$ is a diameter.

Consequently, $E_1E_2$ is tangent to $c_1$ in all cases. The rest is like in Solution 1.

### Remark

This can be treated as one more version of the problem G3.



# <lo-sample/> WW.BW.2012.N1

The sum $s$ of all integers from $1$ to $n$ contains at least $100$ digits. The number formed by the last $100$ digits of $s$ (possibly with leading zeroes) is equal to $n$. Prove that there exists a unique integer $n$ that satisfies this property.

<small>

* domain:NT
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We need to solve the congruence $\frac12 n(n+1)\equiv n\pmod{10^{100}}$ or, equivalently,

$$\frac12 n(n-1)\equiv 0\pmod{10^{100}},$$

where $n<10^{100}$.

Since $n$ and $n-1$ are coprime, we have $3$ possible cases:

1) $n$ or $n-1$ is divisible by $2\cdot 10^{100}$. This makes $n$ too big (or, in cases $n=0$ and $n=1$, too small).

2) $n$ is divisible by $5^{100}$ *and* $n-1$ is divisible by $2^{101}$.

3) $n-1$ is divisible by $5^{100}$ *and* $n$ is divisible by $2^{101}$.

By the Chinese reminder theorem, there is exactly one solution $n$ ($1\leq n\leq 2\cdot 10^{100}$) in each of the cases 2) and 3).

Now observe that $n=N$ is the solution of case 2) if and only if $n=2\cdot 10^{100}+1-N$ is the solution of case 3). Clearly also $N\notin\{10^{100},10^{100}+1\}$. Therefore, exactly one of these solutions satisfies the inequality $n<10^{100}$.

It remains to confirm that $s$ contains at least $100$ digits. Indeed, $s>n$, because in cases 2) and 3) clearly $n>1$. Now $s\equiv n\pmod{10^{100}}$ implies $s\geq n+10^{100}\geq 10^{99}$.



# <lo-sample/> WW.BW.2012.N2

Show that if $n$ is an integer and $(n-1)n(n+1)=m^k$ for some integers $m$ and $k$, then $m=0$ or $k=1$.

<small>

* domain:NT
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $n\in\{-1,0,1\}$, the product is zero, so $m=0$.

Assume that $n\geq 2$. Since $(n-1)n(n+1)\geq 6$, the cases $k<0$ (which would only be possible for $|m|=1$) and $k=0$ are eliminated. Since $\gcd(n,(n-1)(n+1))=1$, if $(n-1)n(n+1)$ is a $k$-th power for $k\geq 1$, then $n$ and $(n-1)(n+1)=n^2-1$ must be $k$-th powers as well. But then $n=m_1^k$ and $n^2-1=m_2^k=(m_1^2)^k-1$. But the difference of two $k$-th powers can never be $1$, if $k>1$. So $k=1$.

When $n\leq -2$, taking $n=-N$, the equality $(n-1)n(n+1)=m^k$ is equivalent to $(N-1)N(N+1)=-m^k$. As the left side is positive, $m$ must be negative and $k$ odd, so $-m^k=(-m)^k$. The previous case now applies, so $k=1$.

### Remark

Restricting $n$, $m$ and $k$ to just positive or non-negative integers could be considered. Also, the problem could be proposed as a search problem (e.g, for which $n$ do such $m$ and $k\geq 2$ exist).



# <lo-sample/> WW.BW.2012.N3

Find all functions $f:\mathbb{Z}_+\to\mathbb{Z}_+$ satisfying $f(1)=1$ and

$$f(n+m)\mid f(n)f(m)+1,\quad \forall n,m\in\mathbb{Z}_+.$$

<small>

* domain:NT
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(n)=1$ for all $n$; $f(m)=2$ for some $m>1$ and $f(n)=1$ for all $n\neq m$; $f(2)=2$, $f(3)=3$ and $f(n)=1$ for all other $n$

</small>

## Solution-1

First we observe that $\gcd(f(a),f(b))=1$ for $a>b$, because if $q$ divides $f(a)$ and $f(b)$ then $q\mid f((a-b)+b)\mid f(a-b)f(b)+1$, and hence $q=1$. Taking $n=m=1$ gives $f(2)\mid f(1)^2+1$ or $f(2)\mid 2$. Hence $f(2)\in\{1,2\}$.

**Case 1:** $f(2)=1$. Obviously $f(n)=1$ for all $n$ is a solution. Otherwise, let $n_0$ be the smallest integer such that $f(n_0)>1$. Then we know that

$$f(n_0)=f((n_0-1)+1)\mid f(1)f(n_0-1)+1=2.$$

But since $f(n_0)>1$, we must have $f(n_0)=2$.

We will now prove by induction that $f(n)=1$ when $n>n_0$. For $n=n_0+1$ we have $f(n_0+1)\mid f(n_0-1)f(2)+1=2$, which means $f(n_0+1)\in\{1,2\}$. But we have already proven that all the function values are pairwise co-prime. Hence $f(n_0+1)=1$. Now assume that $f(n)=1,n>n_0$. We can now conclude that

$$f(n+1)\mid f(n)f(1)+1=2.$$

But $f(n+1)=2$ is impossible and hence $f(n+1)=1$, and the induction is complete.

From this we see that if $f(2)=1$, then $f$ is either the constant function $1$, or for some constant $m>2$, $f(n)=1$, $n\in\mathbb{Z}_+\setminus\{m\}$, and $f(m)=2$.

**Case 2:** $f(2)=2$. For $n=1$ and $m=2$ we get $f(3)\mid f(2)f(1)+1=3$. If $f(3)=3$, we get $f(4)\mid f(3)f(1)+1=4$ but since $f(4)$ is co-prime with $f(2)=2$, we get $f(4)=1$. And with an induction similar to the one above, we get $f(n)=1$ for all $n>3$.

If $f(3)=1$, again, a similar induction gives $f(n)=1$ for $n>2$.

To conclude, all the solutions are

$$f(n)=1,\ \text{for all }n\in\mathbb{Z}_+;$$

$$f(n)=\begin{cases}
1,&\text{for all }n\in\mathbb{Z}_+\setminus\{m\}\text{ for some }m>1,\\
2,&\text{for }n=m,
\end{cases}$$

$$f(n)=\begin{cases}
1,&\text{for all }n\in\mathbb{Z}_+\setminus\{2,3\},\\
2,&\text{for }n=2,\\
3,&\text{for }n=3.
\end{cases}$$



# <lo-sample/> WW.BW.2012.N4

Let $d(n)$ denote the number of positive divisors of $n$. Find all triples $(n,k,p)$, where $n$ and $k$ are positive integers and $p$ is a prime number, such that

$$n^{d(n)}-1=p^k.$$

<small>

* domain:NT
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$(n,k,p)=(2,1,3)$ and $(3,3,2)$

</small>

## Solution-1

Note first that $n^{d(n)}$ is always a square: if $d(n)$ is an even number this is clear; but $d(n)$ is odd exactly if $n$ is a square, and then its power $n^{d(n)}$ is also a square.

Let $n^{d(n)}=m^2$, $m>0$. Then

$$(m+1)(m-1)=m^2-1=n^{d(n)}-1=p^k.$$

There is no solution for $m=1$. If $m=2$, we get $(n,k,p)=(2,1,3)$. If $m>2$, we have $m-1,m+1>1$ and because both factors divide $p^k$, they are both powers of $p$. The only possibility is $m-1=2$, $m+1=4$. Hence $m=3$ and $n^{d(n)}=m^2=9$. This leads to the solution $(n,k,p)=(3,3,2)$. So the only solutions are $(n,k,p)=(2,1,3)$ and $(n,k,p)=(3,3,2)$.



# <lo-sample/> WW.BW.2012.N5

Let $f:\mathbb{Z}_+\to\mathbb{Z}_+$ be given, and assume that $f^n(n)=n$ for all $n\in\mathbb{Z}_+$. Let $n,m\in\mathbb{Z}_+$ be such that $\gcd(n,f^m(n))\mid m$. Prove that $n\mid m$.

### Remark

$f^x(y)=f(f(\ldots(f(y))\ldots))$, where $f$ is applied $x$ times.

<small>

* domain:NT
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

### Remark

$f^x(y)=f(f(\ldots(f(y))\ldots))$, where $f$ is applied $x$ times.

## Solution-1

For a given $n$, let $k$ be the least positive integer such that $f^k(n)=n$. Then $f^i(n)=n$ iff $k\mid i$, and hence $k\mid n$. Looking at the “cycle” $n$, $f(n)$, $\ldots$, $f^{k-1}(n)$, $f^k(n)=n$, $\ldots$, it is easy to see that we get the same $k$ if any $f^i(n)$ is substituted for $n$; therefore also $k\mid f^i(n)$ for all $i$.

Suppose now $m$ is such that $\gcd(n,f^m(n))\mid m$. From $k\mid n$ and $k\mid f^m(n)$ follows that $k\mid\gcd(n,f^m(n))$ and thus $k\mid m$. But this implies $f^m(n)=n$, so $n=\gcd(n,f^m(n))\mid m$.

### Remark

It is not hard to see that a function $f$ satisfies the condition iff it is obtained by combining a finite or infinite number of non-overlapping “cycles” of the form

$$f(c_0k)=c_1k,\quad f(c_1k)=c_2k,\quad \ldots,\quad f(c_{k-1}k)=c_0k$$

and having $f(n)=n$ for all other values (those can also be seen as cycles of length $1$). Indeed, the preceding solution essentially verified that every positive integer $n$ belongs to such a cycle of length $k$; all that remains is a simple observation that $f^n(n)=n$ always holds for such functions.

The problem could also be considered for the combinatorics section.



# <lo-sample/> WW.BW.2012.N6

Find all triples $(a,b,c)$ of integers for which $a^2+b^2+c^2=2012$.

<small>

* domain:NT
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no such triples

</small>

## Solution-1

First consider the equation modulo $4$. Since a square can only be congruent to $0$ or $1$ modulo $4$, and $2012$ is divisible by $4$, we can conclude that all of $a$, $b$ and $c$ have to be even. Substituting $a=2a_1$, $b=2b_1$, $c=2c_1$ the equation turns into $a_1^2+b_1^2+c_1^2=503$.

If we now consider the remaining equation modulo $8$, we can see that the right side is congruent to $7$, whilst the only quadratic residues modulo $8$ are $0$, $1$ and $4$, and hence the left hand side can never be congruent to $7$.

We therefore conclude that the original equation has no integer solutions.



# <lo-sample/> WW.BW.2012.N7

Show that there exist infinitely many positive integers $n$ such that the number $n^n+(n+1)^{n+1}$ is composite.

<small>

* domain:NT
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We will show that for any positive integer $n\equiv 4\pmod 6$ the number $n^n+(n+1)^{n+1}$ is divisible by $3$ and hence composite. Indeed, for any such $n$ we have $n\equiv 1\pmod 3$ and hence $n^n+(n+1)^{n+1}\equiv 1^n+2^{n+1}=1+2^{n+1}\pmod 3$. Moreover, the exponent $n+1$ is odd, which implies that $2^{n+1}\equiv 2\pmod 3$. It follows that $n^n+(n+1)^{n+1}\equiv 1+2\equiv 0\pmod 3$, as claimed.



# <lo-sample/> WW.BW.2012.N8

Let $n$ be a positive integer divisible by $24$. Prove that the sum of all positive divisors of $n-1$ is divisible by $24$.

<small>

* domain:NT
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $s(a)$ denote the sum of all positive divisors of a positive number $a$. It is well known that $s(ab)=s(a)s(b)$ whenever $\gcd(a,b)=1$. Denote $m=n-1$ and let $m=\prod_i p_i^{k_i}$ be its prime factorisation. We show that $s(m)$ is divisible by $3$ and $8$.

First, consider remainders modulo $3$. Since $m\equiv -1$, we have

$$-1\equiv\prod_i p_i^{k_i}\equiv\prod_{p_i\equiv -1}(-1)^{k_i},$$

so there must exist $i$ such that $p_i\equiv -1$ and $k_i$ is odd. Hence, $s(p_i^{k_i})\equiv\sum_{t=0}^{k_i}(-1)^t\equiv 0$ and $3\mid s(p_i^{k_i})\mid s(m)$.

Next, consider remainders modulo $8$. Again, we have $m\equiv -1$ and hence

$$-1\equiv\prod_{p_i\equiv -1}(-1)^{k_i}\prod_{p_i\equiv 3}3^{k_i}\prod_{p_i\equiv -3}(-3)^{k_i}$$

(note that $2\nmid m$). If there exists $i$ such that $p_i\equiv -1$ and $k_i$ is odd, then $s(p_i^{k_i})\equiv 0$ and $8\mid s(m)$. If not, since $3^2\equiv(-3)^2\equiv 1$, there must be $i$ and $j$ such that $p_i\equiv 3$, $p_j\equiv -3$, and both $k_i$ and $k_j$ are odd. But then $p_i\equiv -1\pmod 4$ and $p_j\equiv -1\pmod 2$, so that $4\mid s(p_i^{k_i})$ and $2\mid s(p_j^{k_j})$. Hence $8\mid s(p_i^{k_i})s(p_j^{k_j})\mid s(m)$.


## Solution-2

The number $n-1$ is not a perfect square since the divisibility $24\mid n$ implies that $n-1\equiv 2\pmod 3$. Thus, all positive divisors of $n-1$ can be grouped into pairs $(d,\frac{n-1}{d})$, where $d$ ranges over all positive divisors of $n-1$ smaller than $\sqrt{n-1}$.

We claim that the sum of divisors in every such pair is divisible by $24$, from which the statement follows. For this purpose, note that

$$d+\frac{n-1}{d}=\frac{d^2-1+n}{d}.$$

To prove that the fraction on the right-hand side is divisible by $24$ it suffices to show that the numerator is divisible by $24$ and the denominator is relatively prime to $24$. Since $24\mid n$, the number $n-1$ is relatively prime to $24$ and so is its divisor $d$. We turn now to the numerator. We have to show that the number $d^2-1$ is divisible by $24$. But, as $d$ is relatively prime to $24$, it is odd and not divisible by $3$. Therefore in the equality $d^2-1=(d-1)(d+1)$ both factors are even, one of them is divisible by $4$ and one of them is divisible by $3$. Consequently, $d^2-1$ is divisible by $2\cdot 4\cdot 3=24$, as desired.



# <lo-sample/> WW.BW.2012.N9

Find all integer solutions of the equation $2x^6+y^7=11$.

<small>

* domain:NT
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are no integer solutions

</small>

## Solution-1

There are no solutions. The hardest part of the problem is to determine a modulus $m$ that would yield a contradiction. There should be few sixth and seventh powers modulo $m$, hence, a natural choice is $6\cdot 7+1=43$. Luckily, it is a prime.

Now, just write out sixth powers $(0,1,4,11,16,21,35,41)$ and seventh powers $(0,1,6,7,36,37,42)$ modulo $43$, and see that they can’t be combined to give $11$. Indeed,

$$\begin{aligned}
2x^6\bmod 43&\in\{0,2,8,22,27,32,39,42\},\\
11-y^7\bmod 43&\in\{4,5,10,11,12,17,18\},
\end{aligned}$$

and these sets do not intersect.

### Remark

To find the sixth and seventh powers modulo $43$, we can note that $3$ is a primitive root modulo $43$. So the nonzero sixth powers are exactly the powers of $3^6\equiv 41\equiv -2$ and the nonzero seventh powers are the powers of $3^7\equiv 37\equiv -6\pmod{43}$.



# <lo-sample/> WW.BW.2012.N10

Find all primes $p$ and positive integers $n$, $k$ such that $n^p+1\mid(n+1)^k$.

<small>

* domain:NT
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n=1$ with any $p$ and $k$; $p=3$, $n=2$ with any $k\geq 2$

</small>

## Solution-1

First note that $n=1$ yields a solution for any $p$ and $k$. We may thus assume $n>1$, which entails $k>1$.

Assume $p$ is even. Consider any prime divisor $q\mid n^2+1\mid(n+1)^k$. Then $n\equiv -1\pmod q$, and so $0\equiv n^2+1\equiv(-1)^2+1=2$, forcing $q=2$. Consequently, $n^2+1=2^j$ is a power of $2$. The solution $n=1$, $k$ arbitrary, is found for $j=1$. On the other hand, if $j\geq 2$, then $4\mid n^2+1$, but squares are always congruent to $0$ or $1$ modulo $4$.

We now assume $p$ is odd. Define $S$ by

$$(n+1)S=(n+1)(n^{p-1}-n^{p-2}+\ldots-n+1)=n^p+1\mid(n+1)^k$$

and consider a prime divisor $q\mid S\mid(n+1)^{k-1}$. Since $k>1$, $q\mid n+1$. Then $n\equiv -1\pmod q$, and so $0\equiv S\equiv(-1)^{p-1}-(-1)^{p-2}+\ldots-(-1)+1=p\pmod q$, implying $q=p$. Therefore $S=p^j$, and also $n\equiv -1\pmod p$, from which $n=bp-1$ for some $b$. Using the binomial theorem, we get

$$\begin{aligned}
p^j=S&=(bp-1)^{p-1}-(bp-1)^{p-2}+\ldots-(bp-1)+1\\
&\equiv\bigl(-(p-1)bp+1\bigr)-\bigl((p-2)bp-1\bigr)+\ldots-(bp-1)+1\\
&=p-bp\cdot\frac{p(p-1)}{2}\equiv p\pmod{p^2},
\end{aligned}$$

which shows that $j=1$, so $S=p$. For $p\geq 4$, $n\geq 2$ or $p=3$, $n\geq 3$ we get a contradiction:

$$(n+1)p=(n+1)S=n^p+1>n^2n^{p-2}\geq(n+1)p.$$

Hence the only case left is $p=3$, $n=2$, which gives a solution for any $k\geq 2$.

In summary, the solutions are $(p,1,k)$ for any $p$ and $k$, and $(3,2,k)$ for $k\geq 2$.



# <lo-sample/> WW.BW.2012.N11

Prove that, for every prime number $p$ and positive integer $a$, there exists a natural number $n$ such that $p^n$ contains $a$ consecutive equal digits.

<small>

* domain:NT
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

There are a finite number of different remainders modulo $10^k$ for each $k$. By pigeonhole principle, there are powers $p^s$ and $p^{s+t}$ with $t>0$ such that $p^s\equiv p^{s+t}\pmod{10^k}$.

If $p\ne 2$ and $p\ne 5$ then dividing this congruence by $p^s$ gives $1\equiv p^t\pmod{10^k}$. As $p^t>p^t-1\geq 10^k$, the number $p^t$ ends with $k-1$ zeros and a one. It suffices to take $k>a$ and $n=t$.

Let now $p=2$ or $p=5$, and define $q=\frac{10}{p}$. Then $s<k$ would imply $p^{s+1}\mid 10^k$, $p^{s+1}\mid p^{s+t}$, but $p^{s+1}\nmid p^s$, leading to a contradiction with $p^s\equiv p^{s+t}\pmod{10^k}$. Hence $s\geq k$. Dividing the above-mentioned congruence and its modulus by $p^k$ gives $p^{s-k}\equiv p^{s+t-k}\pmod{q^k}$, which leads to $1\equiv p^t\pmod{q^k}$ and $p^k\equiv p^{k+t}\pmod{10^k}$ by further division and multiplication. As $p^{k+t}>p^{k+t}-p^k\geq 10^k$, the last $k$ digits of $p^{k+t}$ are the same as in $p^k$. Take $k$ such that $q^k>10^a$; then $10^k>10^ap^k$, i.e., $p^k<10^{k-a}$, so that one may define $n=k+t$.

### Remark

The case $p\ne 2$, $p\ne 5$ can be handled more straightforwardly by Euler’s theorem.
