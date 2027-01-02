# <lo-sample/> WW.EGMO.2013.1

The side $BC$ of the triangle $ABC$ is extended beyond $C$ to $D$ so that $CD = BC$. The side $CA$ is extended beyond $A$ to $E$ so that $AE = 2CA$.

Prove that, if $AD = BE$, then the triangle $ABC$ is right-angled.

<small>

* domain:Geom
* source:David Monk, United Kingdom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Define $F$ so that $ABFD$ is a parallelogram. Then $E, A, C, F$ are collinear (as diagonals of a parallelogram bisect each other) and $BF = AD = BE$. Further, $A$ is the midpoint of $EF$, since $AF = 2AC$, and thus $AB$ is an altitude of the isosceles triangle $EBF$ with apex $B$. Therefore $AB \perp AC$.

![](WW.EGMO.2013.1A.png)

**A Variant.** Let $P$ be the midpoint of $[AE]$, so that $AP = AB$ because $AE = 2AB$. Let $Q$ be the midpoint of $[AB]$. Then $PQ = \frac12 BE = \frac12 AD = CQ$. Hence $PA$ is a median of the isosceles triangle $CPQ$. In other words, $PA \perp AB$, which completes the proof.

![](WW.EGMO.2013.1B.png)


## Solution-2

Notice that $A$ is the centroid of triangle $BDE$, since $C$ is the midpoint of $[BD]$ and $AE = 2CA$. Let $M$ be the midpoint of $[BE]$. Then $M$, $A$, $D$ lie on a line, and further, $AM = \frac12 AD = \frac12 BE$. This implies that $\angle EAB = 90^\circ$.

![](WW.EGMO.2013.1C.png)


## Solution-3

Let $P$ be the midpoint $[AE]$. Since $C$ is the midpoint of $[BD]$, and, moreover, $AC=EP$, we have

$$[ACD]=[ABC]=[EBP].$$

But $AD=BE$, and, as mentioned previously, $AC=EP$, so this implies that

$$\angle BEP=\angle CAD \quad\text{or}\quad \angle BEP=180^\circ-\angle CAD.$$

But $\angle BEP<\angle BAC$ and $\angle BAC+\angle CAD=\angle BAD<180^\circ$, so we must be in the first case, i.e. $\angle BEP=\angle CAD$. It follows that triangles $BEP$ and $DAC$ are congruent, and thus $\angle BPA=\angle ACB$. But $AP=AC$, so $BA$ is a median of the isosceles triangle $BCP$. Thus $AB\perp PC$, completing the proof.

![](WW.EGMO.2013.1D.png)


## Solution-4

Write $\beta=\angle ECB$, and let $x=AC$, $y=BC=CD$, $z=BE=AD$. Notice that $EC=3x$. Then, using the cosine theorem,

$$\begin{aligned}
z^2&=x^2+y^2+2xy\cos\beta &&\text{in triangle }ACD;\\
z^2&=9x^2+y^2-6xy\cos\beta &&\text{in triangle }BCE.
\end{aligned}$$

Hence $4z^2=12x^2+4y^2$ or $z^2-y^2=3x^2$. Let $H$ be the foot of the perpendicular through $B$ to $AC$, and write $h=BH$. Then

$$y^2-h^2=CH^2,\quad z^2-h^2=EH^2.$$

Hence $z^2-y^2=EH^2-CH^2$. Substituting from the above,

$$EH^2-CH^2=3x^2=EA^2-CA^2.$$

Thus $H=A$, and hence the triangle $ABC$ is right-angled at $A$.

### Remark

It is possible to conclude directly from $z^2-y^2=3x^2=(2x)^2-x^2$ using Carnot’s theorem.


## Solution-5

Writing $a=BC$, $b=CA$, $c=AB$, we have

$$\left.\begin{aligned}
a^2&=b^2+c^2-2bc\cos\angle A\\
c^2&=a^2+b^2-2ab\cos\angle C
\end{aligned}
\right\}\quad\text{in triangle }ABC;$$

$$\begin{aligned}
EB^2&=4b^2+c^2+4bc\cos\angle A&\quad&\text{in triangle }AEB;\\
AD^2&=a^2+b^2+2ab\cos\angle C&&\text{in triangle }ACD.
\end{aligned}$$

Thus

$$\begin{aligned}
6b^2+3c^2-2a^2&=4b^2+c^2+4bc\cos\angle A=EB^2=AD^2\\
&=a^2+b^2+2ab\cos\angle C=2a^2+2b^2-c^2,
\end{aligned}$$

which gives $a^2=b^2+c^2$. Therefore $\angle BAC$ is a right angle by the converse of the theorem of Pythagoras.


## Solution-6

Let $\overrightarrow{AC}=\vec{x}$ and $\overrightarrow{AB}=\vec{y}$. Now $\overrightarrow{AD}=2\vec{x}-\vec{y}$ and $\overrightarrow{EB}=2\vec{x}+\vec{y}$. Then

$$\overrightarrow{BE}\cdot\overrightarrow{BE}=\overrightarrow{AD}\cdot\overrightarrow{AD}\quad\Longleftrightarrow\quad (2\vec{x}+\vec{y})^2=(2\vec{x}-\vec{y})^2\quad\Longleftrightarrow\quad\vec{x}\cdot\vec{y}=0$$

and thus $AC\perp AB$, whence triangle $ABC$ is right-angled at $A$.

### Remark

It is perhaps more natural to introduce $\overrightarrow{CA}=\vec{a}$ and $\overrightarrow{CB}=\vec{b}$. Then we have the equality

$$\left(3\vec{a}-\vec{b}\right)^2=\left(\vec{a}+\vec{b}\right)^2\quad\Longrightarrow\quad\vec{a}\cdot\left(\vec{a}-\vec{b}\right)=0.$$


## Solution-7

Let $a$, $b$, $c$, $d$, $e$ denote the complex co-ordinates of the points $A$, $B$, $C$, $D$, $E$ and take the unit circle to be the circumcircle of $ABC$. We have

$$d=b+2(c-b)=2c-b \quad \text{and} \quad e=c+3(a-c)=3a-2c.$$

Thus $b-e=(d-a)+2(b-a)$, and hence

$$\begin{aligned}
BE=AD &\Longleftrightarrow (b-e)(\overline{b-e})=(d-a)(\overline{d-a})\\
&\Longleftrightarrow 2(d-a)(\overline{b-a})+2(\overline{d-a})(b-a)+4(b-a)(\overline{b-a})=0\\
&\Longleftrightarrow 2(d-a)(a-b)+2(\overline{d-a})(b-a)ab+4(b-a)(a-b)=0\\
&\Longleftrightarrow (d-a)-(\overline{d-a})ab+2(b-a)=0\\
&\Longleftrightarrow 2c-b-a-2\overline{c}ab+a+b+2(b-a)=0\\
&\Longleftrightarrow c^2-ab+bc-ac=0\\
&\Longleftrightarrow (b+c)(c-a)=0,
\end{aligned}$$

implying $c=-b$ and that triangle $ABC$ is right-angled at $A$.


## Solution-8

We use areal co-ordinates with reference to the triangle $ABC$. Recall that if $(x_1,y_1,z_1)$ and $(x_2,y_2,z_2)$ are points in the plane, then the square of the distance between these two points is $-a^2vw-b^2wu-c^2uv$, where $(u,v,w)=(x_1-x_2,y_1-y_2,z_1-z_2)$. In our case $A=(1,0,0)$, $B=(0,1,0)$, $C=(0,0,1)$, so $E=(3,0,2)$ and, introducing point $F$ as in the first solution, $F=(-1,0,2)$. Then

$$BE^2=AD^2 \quad\Longleftrightarrow\quad -2a^2+6b^2+3c^2=2a^2+2b^2-c^2,$$

and thus $a^2=b^2+c^2$. Therefore $\angle BAC$ is a right angle by the converse of the theorem of Pythagoras.



# <lo-sample/> WW.EGMO.2013.2

Determine all integers $m$ for which the $m \times m$ square can be dissected into five rectangles, the side lengths of which are the integers $1, 2, 3, \ldots, 10$ in some order.

<small>

* domain:Comb
* source:Matti Lehtinen, Finland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$m=11$ and $m=13$

</small>

## Solution-1

The solution naturally divides into three different parts: we first obtain some bounds on $m$. We then describe the structure of possible dissections, and finally, we deal with the few remaining cases.

In the first part of the solution, we get rid of the cases with $m \leqslant 10$ or $m \geqslant 14$. Let $\ell_1, \ldots, \ell_5$ and $w_1, \ldots, w_5$ be the lengths and widths of the five rectangles. Then the rearrangement inequality yields the lower bound

$$\begin{aligned}
&\ell_1w_1+\ell_2w_2+\ell_3w_3+\ell_4w_4+\ell_5w_5\\
&\qquad=\frac12\bigl(\ell_1w_1+\ell_2w_2+\ell_3w_3+\ell_4w_4+\ell_5w_5+w_1\ell_1+w_2\ell_2+w_3\ell_3+w_3\ell_4+w_5\ell_5\bigr)\\
&\qquad\geqslant\frac12\bigl(1\cdot10+2\cdot9+3\cdot8+\cdots+8\cdot3+9\cdot2+10\cdot1\bigr)=110,
\end{aligned}$$

and the upper bound

$$\begin{aligned}
&\ell_1w_1+\ell_2w_2+\ell_3w_3+\ell_4w_4+\ell_5w_5\\
&\qquad=\frac12\bigl(\ell_1w_1+\ell_2w_2+\ell_3w_3+\ell_4w_4+\ell_5w_5+w_1\ell_1+w_2\ell_2+w_3\ell_3+w_3\ell_4+w_5\ell_5\bigr)\\
&\qquad\leqslant\frac12\bigl(1\cdot1+2\cdot2+3\cdot3+\cdots+8\cdot8+9\cdot9+10\cdot10\bigr)=192.5,
\end{aligned}$$

As the area of the square is sandwiched between $110$ and $192.5$, the only possible candidates for $m$ are $11$, $12$, and $13$.

In the second part of the solution, we show that a dissection of the square into five rectangles must consist of a single inner rectangle and four outer rectangles that each cover one of the four corners of the square. Indeed, if one of the sides the square had three rectangles adjacent to it, removing these three rectangles would leave a polygon with eight vertices, which is clearly not the union of two rectangles. Moreover, since $m > 10$, each side of the square has at least two adjacent rectangles. Hence each side of the square has precisely two adjacent rectangles, and thus the only way of partitionning the square into five rectangles is to have a single inner rectangle and four outer rectangles each covering of the four corners of the square, as claimed.

Let us now show that a square of size $12 \times 12$ cannot be dissected in the desired way. Let $R_1$, $R_2$, $R_3$ and $R_4$ be the outer rectangles (in clockwise orientation along the boundary of the square). If an outer rectangle has a side of length $s$, then some adjacent outer rectangle must have a side of length $12-s$. Therefore, neither of $s=1$ or $s=6$ can be sidelengths of an outer rectangle, so the inner rectangle must have dimensions $1\times 6$. One of the outer rectangles (say $R_1$) must have dimensions $10\times x$, and an adjacent rectangle (say $R_2$) must thus have dimensions $2\times y$. Rectangle $R_3$ then has dimensions $(12-y)\times z$, and rectangle $R_4$ has dimensions $(12-z)\times(12-x)$. Note that exactly one of the three numbers $x,y,z$ is even (and equals $4$ or $8$), while the other two numbers are odd. Now, the total area of all five rectangles is

$$144 = 6+10x+2y+(12-y)z+(12-z)(12-x),$$

which simplifies to $(y-x)(z-2)=6$. As exactly one of the three numbers $x,y,z$ is even, the factors $y-x$ and $z-2$ are either both even or both odd, so their product cannot equal $6$, and thus there is no solution with $m=12$.

Finally, we handle the cases $m=11$ and $m=13$, which indeed are solutions. The corresponding rectangle sets are $10\times 5$, $1\times 9$, $8\times 2$, $7\times 4$ and $3\times 6$ for $m=11$, and $10\times 5$, $9\times 8$, $4\times 6$, $3\times 7$ and $1\times 2$ for $m=13$. These sets can be found by trial and error. The corresponding partitions are shown in the figure below.

![](WW.EGMO.2013.2A.png)

![](WW.EGMO.2013.2B.png)

### Remark

The configurations for $m=11$ and $m=13$ given above are not unique.

**A Variant for Obtaining Bounds.** We first exclude the cases $m\leqslant 9$ by the observation that one of the small rectangles has a side of length $10$ and must fit into the square; hence $m\geqslant 10$.

To exclude the cases $m\geqslant 14$, we work via the perimeter: as every rectangle has at most two sides on the boundary of the $m\times m$ square, the perimeter $4m$ of the square is bounded by $1+2+3+4+5+6+7+8+9+10=55$; hence $m\leqslant 13$.

We are left to deal with the case $m = 10$: clearly, the rectangle with side length $10$ must have one its sides of length $10$ along the boundary of the square. The remaining rectangle $R$ of dimensions $10 \times s$, say, would have to be divided into four rectangles with different sidelengths strictly less than $10$. If there were at least two rectangles adjacent to one of the sides of length $s$ of $R$, removing these two rectangles from $R$ would leave a polygon with at least six vertices (since the sidelengths of the rectangles partitioning $R$ are strictly less than $10$). It is clearly impossible to partition such a polygon into no more than two rectangles with different sidelengths. Hence, given a side of length $s$ of $R$, there is only one rectangle adjacent to that side, so the rectangles adjacent to the sides of length $s$ of $R$ would have to have the same length $s$, a contradiction.

### Remark

Note that the argument of the second part of the main solution cannot be directly applied to the case $m = 10$.

**A Variant for Dealing with $m = 12$.** As in the previous solution, we show that the inner rectangle must have dimensions $1 \times 6$. Since the area of the square and the area of the inner rectangle are even, the areas of the four outer rectangles must sum to an even number. Now the four sides of the square are divided into segments of lengths $2$ and $10$, $3$ and $9$, $4$ and $8$, and $5$ and $7$. Hence the sides with adjacent segments of lengths $3$ and $9$, and $5$ and $7$ must be opposite sides of the square (otherwise, exactly one of the outer rectangles would have odd area). However, the difference of two rectangle side lengths on opposite sides of the square must be $1$ or $6$ (in order to accomodate the inner rectangle). This is not the case, so there is no solution with $m = 12$.

### Remark

In the case $m = 12$, having shown that the inner rectangle must have dimensions $1 \times 6$, this case can also be dealt with by listing the remaining configurations one by one.



# <lo-sample/> WW.EGMO.2013.3

Let $n$ be a positive integer.

**(A)** Prove that there exists a set $S$ of $6n$ pairwise different positive integers, such that the least common multiple of any two elements of $S$ is no larger than $32n^2$.

**(B)** Prove that every set $T$ of $6n$ pairwise different positive integers contains two elements the least common multiple of which is larger than $9n^2$.

<small>

* domain:NT
* source:Dan Schwarz, Romania
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**(A)** Let the set $A$ consist of the $4n$ integers $1,2,\ldots,4n$ and let the set $B$ consist of the $2n$ even integers $4n+2,4n+4,\ldots,8n$. We claim that the $6n$-element set $S=A\cup B$ has the desired property.

Indeed, the least common multiple of two (even) elements of $B$ is no larger than $8n\cdot(8n/2)=32n^2$, and the least common multiple of some element of $A$ and some element of $A\cup B$ is at most their product, which is at most $4n\cdot 8n=32n^2$.

**(B)** We prove the following lemma: *“If a set $U$ contains $m+1$ integers, where $m\geqslant 2$, that are all not less than $m$, then some two of its elements have least common multiple strictly larger than $m^2$.”*

Let the elements of $U$ be $u_1>u_2>\cdots>u_{m+1}\geqslant m$. Note that $1/u_1\leqslant 1/u_i\leqslant 1/m$ for $1\leqslant i\leqslant m+1$. We partition the interval $[1/u_1;1/m]$ into $m$ subintervals of equal length. By the pigeonhole principle, there exist indices $i,j$ with $1\leqslant i<j\leqslant m+1$ such that $1/u_i$ and $1/u_j$ belong to the same subinterval. Hence

$$0<\frac{1}{u_j}-\frac{1}{u_i}\leqslant\frac{1}{m}\left(\frac{1}{m}-\frac{1}{u_1}\right)<\frac{1}{m^2}.$$

Now $1/u_j-1/u_i$ is a positive fraction with denominator $\operatorname{lcm}(u_i,u_j)$. The above thus yields the lower bound $\operatorname{lcm}(u_i,u_j)>m^2$, completing the proof of the lemma.

Applying the lemma with $m=3n$ to the $3n+1$ largest elements of $T$, which are all not less than $3n$, we arrive at the desired statement.

**A Variant.** Alternatively, for part (B), we prove the following lemma: *“If a set $U$ contains $m\geqslant 2$ integers that all are greater than $m$, then some two of its elements have least common multiple strictly larger than $m^2$.”*

Let $u_1>u_2>\cdots>u_m$ be the elements of $U$. Since $u_m>m=m^2/m$, there exists a smallest index $k$ such that $u_k>m^2/k$. If $k=1$, then $u_1>m^2$, and the least common multiple of $u_1$ and $u_2$ is strictly larger than $m^2$. So let us suppose $k>1$ from now on, so that we have $u_k>m^2/k$ and $u_{k-1}\leqslant m^2/(k-1)$. The greatest common divisor $d$ of $u_{k-1}$ and $u_k$ satisfies

$$d\leqslant u_{k-1}-u_k<\frac{m^2}{k-1}-\frac{m^2}{k}=\frac{m^2}{(k-1)k}.$$

This implies $m^2/(dk)>k-1$ and $u_k/d>k-1$, and hence $u_k/d\geqslant k$. But then the least common multiple of $u_{k-1}$ and $u_k$ equals

$$\frac{u_{k-1}u_k}{d}\geqslant u_k\cdot\frac{u_k}{d}>\frac{m^2}{k}\cdot k=m^2,$$

and the proof of the lemma is complete.

If we remove the $3n$ smallest elements from set $T$ and apply the lemma with $m=3n$ to the remaining elements, we arrive at the desired statement.



# <lo-sample/> WW.EGMO.2013.4

Find all positive integers $a$ and $b$ for which there are three consecutive integers at which the polynomial

$$P(n)=\frac{n^5+a}{b}$$

takes integer values.

<small>

* domain:NT
* source:Vesna Iršič, Slovenia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All pairs $(a,b)$ with $b=1$ and arbitrary $a$, or $b=11$ and $a\equiv\pm1\pmod{11}$.

</small>

## Solution-1

Denote the three consecutive integers by $x-1$, $x$, and $x+1$, so that

$$(x-1)^5+a\equiv 0\pmod b,\qquad x^5+a\equiv 0\pmod b,\qquad (x+1)^5+a\equiv 0\pmod b. \tag{1}$$

By computing the differences of the equations in $(1)$ we get

$$A\ :=\ (x+1)^5-(x-1)^5\ =\ 10x^4+20x^2+2\ \equiv\ 0\pmod b, \tag{2}$$

$$B\ :=\ (x+1)^5-x^5\ =\ 5x^4+10x^3+10x^2+5x+1\ \equiv\ 0\pmod b. \tag{3}$$

Adding the first and third equation in $(1)$ and subtracting twice the second equation yields

$$C\ :=\ (x+1)^5+(x-1)^5-2x^5\ =\ 20x^3+10x\ \equiv\ 0\pmod b. \tag{4}$$

Next, $(2)$ and $(4)$ together yield

$$D\ :=\ 4xA-(2x^2+3)C\ =\ -22x\ \equiv\ 0\pmod b. \tag{5}$$

Finally we combine $(3)$ and $(5)$ to derive

$$22B+(5x^3+10x^2+10x+5)D\ =\ 22\ \equiv\ 0\pmod b.$$

As the positive integer $b$ divides $22$, we are left with the four cases $b=1$, $b=2$, $b=11$ and $b=22$.

If $b$ is even (i.e. $b=2$ or $b=22$), then we get a contradiction from $(3)$, because the integer $B=2(5x^3+5x^2)+5(x^4+x)+1$ is odd, and hence not divisible by any even integer.

For $b=1$, it is trivial to see that a polynomial of the form $P(n)=n^5+a$, with $a$ any positive integer, has the desired property.

For $b=11$, we note that

$$\begin{aligned}
n&\equiv 0,1,2,3,4,5,6,7,8,9,10\pmod{11}\\
&\Longrightarrow\quad n^5\equiv 0,1,-1,1,1,1,-1,-1,-1,1,-1\pmod{11}.
\end{aligned}$$

Hence a polynomial of the form $P(n)=(n^5+a)/11$ has the desired property if and only if $a\equiv\pm1\pmod{11}$. This completes the proof.

**A Variant.** We start by following the first solution up to equation $(4)$. We note that $b=1$ is a trivial solution, and assume from now on that $b\geqslant 2$. As $(x-1)^5+a$ and $x^5+a$ have different parity, $b$ must be odd. As $B$ in $(3)$ is a multiple of $b$, we conclude that (i) $b$ is not divisible by $5$ and that (ii) $b$ and $x$ are relatively prime. As $C=10x(2x^2+1)$ in $(4)$ is divisible by $b$, we altogether derive

$$E\ :=\ 2x^2+1\ \equiv\ 0\pmod b.$$

Together with $(2)$ this implies that

$$5E^2+10E-2A\ =\ 11\ \equiv\ 0\pmod b.$$

Hence $b=11$ is the only remaining candidate, and it is handled as in the first solution.


## Solution-2

Let $p$ be a prime such that $p$ divides $b$. For some integer $x$, we have

$$(x-1)^5\equiv x^5\equiv(x+1)^5\pmod p.$$

Now, there is a primitive root $g$ modulo $p$, so there exist $u,v,w$ such that

$$x-1\equiv g^u\pmod p,\quad x\equiv g^v\pmod p,\quad x+1\equiv g^w\pmod p. \tag{6}$$

The condition of the problem is thus

$$g^{5u}\equiv g^{5v}\equiv g^{5w}\pmod p\quad\Longrightarrow\quad 5u\equiv 5v\equiv 5w\pmod{p-1}.$$

If $p\not\equiv 1\pmod 5$, then $5$ is invertible modulo $p-1$ and thus $u\equiv v\equiv w\pmod{p-1}$, i.e. $x-1\equiv x\equiv x+1\pmod p$. This is a contradiction. Hence $p\equiv 1\pmod 5$ and thus $u\equiv v\equiv w\pmod{\frac{p-1}{5}}$. Thus, from $(6)$, there exist integers $k,\ell$ such that

$$\left.\begin{aligned}
x-1&\equiv g^{v+k\frac{p-1}{5}}\equiv xt^k\pmod p\\
x+1&\equiv g^{v+\ell\frac{p-1}{5}}\equiv xt^\ell\pmod p
\end{aligned}\right\}\quad\text{where }t=g^{\frac{p-1}{5}}.$$

Let $r=t^k$ and $s=t^\ell$. In particular, the above yields $r,s\not\equiv 1\pmod p$, and thus

$$x\equiv -(r-1)^{-1}\equiv(s-1)^{-1}\pmod p.$$

It follows that

$$(r-1)^{-1}+(s-1)^{-1}\equiv 0\pmod p\quad\Longrightarrow\quad r+s\equiv 2\pmod p.$$

Now $t^5\equiv 1\pmod p$, so $r$ and $s$ must be congruent, modulo $p$, to some of the non-trivial fifth roots of unity $t,t^2,t^3,t^4$. Observe that, for any pair of these non-trivial roots of unity, either one is the other’s inverse, or one is the other’s square. In the first case, we have $r+r^{-1}\equiv 2\pmod p$, implying $r\equiv 1\pmod p$, a contradiction. Hence

$$r+r^2\equiv 2\pmod p\quad\Longrightarrow\quad (r-1)(r+2)\equiv 0\pmod p,$$

or

$$s^2+s\equiv 2\pmod p\quad\Longrightarrow\quad (s-1)(s+2)\equiv 0\pmod p.$$

Thus, since $r,s\not\equiv 1\pmod p$, we have $r\equiv -2\pmod p$ or $s\equiv -2\pmod p$, and thus $1\equiv r^5\equiv -32\pmod p$ or an analogous equation obtained from $s$. Hence $p\mid 33$. Since $p\equiv 1\pmod 5$, it follows that $p=11$, i.e. $b$ is a power of $11$.

Examining the fifth powers modulo $11$, we see that $b=11$ is indeed a solution with $a\equiv\pm 1\pmod{11}$ and, correspondingly, $x\equiv\pm 4\pmod{11}$. Now suppose, for the sake of contradiction, that $11^2$ divides $b$. Then, for some integer $m$, we must have

$$\bigl(x-1,x,x+1\bigr)\equiv\pm\bigl(3+11m,4+11m,5+11m\bigr)\pmod{121},$$

and thus, substituting into the condition of the problem,

$$\begin{aligned}
3^5+55\cdot 3^4m&\equiv 4^5+55\cdot 4^4m\equiv 5^5+55\cdot 5^4m\pmod{121}\\
&\Longrightarrow\quad 1-22m\equiv 56+44m\equiv -21+11m\pmod{121}.
\end{aligned}$$

Hence $33m\equiv 22\pmod{121}$ and $33m\equiv 44\pmod{121}$, so $22\equiv 0\pmod{121}$, a contradiction. It follows that $b\mid 11$.

Finally, we conclude that the positive integers satisfying the original condition are $b=11$, with $a\equiv\pm 1\pmod{11}$, and $b=1$, for any positive integer $a$.


## Solution-3

Denote the three consecutive integers by $x-1$, $x$, and $x+1$ as in Solution 1. By computing the differences in $(1)$, we find

$$\begin{aligned}
F&:=(x+1)^5-x^5=5x^4+10x^3+10x^2+5x+1\equiv 0\pmod b,\\
G&:=x^5-(x-1)^5=5x^4-10x^3+10x^2-5x+1\equiv 0\pmod b.
\end{aligned}$$

By determining the polynomial greatest divisor of $F(x)$ and $G(x)$ using the Euclidean algorithm, we find that

$$p(x)F(x)+q(x)G(x)=22, \tag{7}$$

where

$$\begin{aligned}
p(x)&=-15x^3+30x^2-28x+11,\\
q(x)&=15x^3+30x^2+28x+11.
\end{aligned}$$

Since $b\mid F(x)$ and $b\mid G(x)$, it follows from $(7)$ that $b\mid 22$. We now finish off the problem as in Solution 1.



# <lo-sample/> WW.EGMO.2013.5

Let $\Omega$ be the circumcircle of the triangle $ABC$. The circle $\omega$ is tangent to the sides $AC$ and $BC$, and it is internally tangent to the circle $\Omega$ at the point $P$. A line parallel to $AB$ and intersecting the interior of triangle $ABC$ is tangent to $\omega$ at $Q$.

Prove that $\angle ACP=\angle QCB$.

<small>

* domain:Geom
* source:Waldemar Pompe, Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume that $\omega$ is tangent to $AC$ and $BC$ at $E$ and $F$, respectively and let $PE$, $PF$, $PQ$ meet $\Omega$ at $K$, $L$, $M$, respectively. Let $I$ and $O$ denote the respective centres of $\omega$ and $\Omega$, and consider the homothety $\mathcal{H}$ that maps $\omega$ onto $\Omega$. Now $K$ is the image of $E$ under $\mathcal{H}$, and $EI \perp AC$. Hence $OK \perp AC$, and thus $K$ is the midpoint of the arc $CA$. Similarly, $L$ is the midpoint of the arc $BC$ and $M$ is the midpoint of the arc $BA$. It follows that arcs $LM$ and $CK$ are equal, because

$$
\begin{aligned}
\widehat{BM}=\widehat{MA}
&\implies \widehat{BL}+\widehat{LM}=\widehat{MK}+\widehat{KA}
\implies \widehat{LC}+\widehat{LM}=\widehat{MK}+\widehat{CK}\\
&\implies 2\widehat{LM}+\widehat{MC}=\widehat{MC}+2\widehat{CK}
\implies \widehat{LM}=\widehat{CK}.
\end{aligned}
$$

Thus arcs $FQ$ and $DE$ of $\omega$ are equal, too, where $D$ is the intersection of $CP$ with $\omega$. Since $CE$ and $CF$ are tangents to $\omega$, this implies that $\angle DEC = \angle CFQ$. Further, $CE = CF$, and thus triangles $CED$ and $CFQ$ are congruent. In particular, $\angle ECD = \angle QCF$, as required.

![](WW.EGMO.2013.5A.png)

**A Variant.** As above, we show that arcs $FQ$ and $DE$ of $\omega$ are equal, which implies that $DEFQ$ is an isosceles trapezoid, and so we have $\angle FED = \angle QFE$. Together with $|FQ| = |DE|$, this implies that, since $E$ and $F$ are images of each other under reflection in the angle bisector $CI$ of $\angle C$, so are the segments $[EQ]$ and $[FD]$, and, in particular, $D$ and $Q$. In turn, this yields $\angle ECD = \angle QCF$, as required.

### Remark

Let $J$ denote the incentre of $ABC$. By Sawayama’s theorem, $J$ is the midpoint of $[EF]$, i.e. $PJ$ is a median of $PFE$. Since $C$ is the intersection of the tangents $AC$ and $BC$ to the circumcircle of $PFE$ at $E$ and $F$, respectively, $PC$ is a symmedian of $PFE$. Thus $\angle CPE = \angle FPJ$. But, since the arcs $FQ$ and $DE$ of $\omega$ are equal, $\angle CPE = \angle FPQ$. This shows that $J$ lies on the line $PQ$.

**Another Variant.** We show that arcs $QE$ and $FD$ are equal, and then finish as in the main solution. Let $BP$ meet $\omega$ again at $Z$. Consider the homothety $\mathcal{H}$ that maps $\omega$ onto $\Omega$. Under $\mathcal{H}$, $D \mapsto C$ and $Z \mapsto B$, so $DZ \parallel CB$. (*This also follows by considering the common tangent to $\omega$ and $\Omega$, and tangential angles.*) Now, by power of a point,

$$BF^2 = BZ \cdot BP,\quad CF^2 = CD \cdot CP.$$

Now $DZ \parallel CB$ implies $BZ/BP = CD/CP$, and so, dividing the two previous equations by each other, and taking square roots, $BF/CF = BP/CP$. Hence $PF$ bisects angle $\angle BPC$. Now let $\angle BPF = \angle FPC = \beta$. By tangential angles, it follows that $\angle CFD = \beta$. Further, $\angle BAC = \angle BPC = 2\beta$. Let the tangent to $\omega$ through $Q$ and parallel to $AB$ meet $AC$ at $X$. Then $\angle QXC = 2\beta$, so, since $XQ = XE$ by tangency, $\angle QEX = \beta$. By tangential angles, it follows that arcs $FD$ and $QE$ are equal, as claimed.

![](WW.EGMO.2013.5B.png)


## Solution-2

Let $I$ and $O$ denote the respective centres of $\omega$ and $\Omega$. Observe that $CI$ is the angle bisector of angle $\angle C$, because $\omega$ is tangent to $AC$ and $BC$. Consider the homothety $\mathcal{H}$ that maps $\omega$ onto $\Omega$. Let $M$ be the image of $Q$ under $\mathcal{H}$. By construction, $IQ\perp AB$, so $OM\perp AB$. Thus the diameter $OM$ of $\Omega$ passes through the midpoint of the arc $AB$ of $\Omega$, which also lies on the angle bisector $CI$. This implies that $\angle ICM=90^\circ$. We next show that $P,I,Q,C$ lie on a circle. Notice that

$$\begin{aligned}
\angle PQI &= 90^\circ-\tfrac12\angle QIP=90^\circ-\tfrac12\angle MOP=90^\circ-\left(180^\circ-\angle PCM\right)\\
&=\left(\angle PCI+\angle ICM\right)-90^\circ=\angle PCI.
\end{aligned}$$

Hence $P,I,Q,C$ lie on a circle. But $PI=IQ$, so $CI$ is the angle bisector of $\angle PCQ$. Since $CI$ is also the angle bisector of angle $\angle C$, it follows that $\angle ACP=\angle QCB$, as required.

![](WW.EGMO.2013.5C.png)

**A Variant.** We show that $PIQC$ is cyclic by chasing angles. Define $\alpha=\angle BAC$, $\beta=\angle CBA$ and $\gamma=\angle ACP$. For convenience, we consider the configuration where $A$ and $P$ lie on the same side of the angle bisector $CI$ of $\angle C$. In this configuration,

$$\angle PCI=\tfrac12\angle ACB-\angle ACP=90^\circ-\tfrac12\alpha-\tfrac12\beta-\gamma.$$

Now notice that $\angle PBA=\angle ACP=\gamma$, and therefore $\angle CAP=180^\circ-\beta-\gamma$, whence $\angle PAB=180^\circ-\alpha-\beta-\gamma$. Further, $PO$ is a diameter of $\Omega$, and therefore $\angle APO=90^\circ-\gamma$. Let $AB$ and $PO$ intersect at $T$. Then

$$\angle BTO=180^\circ-\angle PAB-\angle APO=\alpha+\beta+2\gamma-90^\circ.$$

But $QI \perp AB$ by construction, and thus

$$\begin{aligned}
\angle OIQ &= 90^\circ-\angle BTO=180^\circ-\alpha-\beta-2\gamma\\
\Longrightarrow\quad \angle QIP &= 180^\circ-\angle OIQ=\alpha+\beta+2\gamma\\
\Longrightarrow\quad \angle PQI &= 90^\circ-\tfrac12\alpha-\tfrac12\beta-\gamma.
\end{aligned}$$

Hence $\angle ICQ=\angle PQI$, and thus $PIQC$ is cyclic. Since $PI=QI$, it follows that $CI$ is the angle bisector of $\angle PCQ$, which completes the proof.


## Solution-3

Let $I$ and $O$ denote the respective centres of $\omega$ and $\Omega$. Let $D$ be the second point of intersection of $CP$ with $\omega$, and let $\ell$ denote the tangent to $\omega$ at $D$, which meets $AC$ at $S$. Hence $ID\perp\ell$. By construction, $P$, $I$, $O$ lie one a line, and hence the isosceles triangles $PID$ and $POC$ are similar. In particular, it follows that $OC\perp\ell$, so $C$ is the midpoint of the arc of $\Omega$ defined by the points of intersection of $\ell$ with $\Omega$. It is easy to see that this implies that

$$\angle DSC=\angle ABC.$$

Under reflection in the angle bisector $CI$ of $\angle C$, $\ell$ is thus mapped to a tangent to $\omega$ parallel to $AB$ and intersecting the interior of $ABC$, since $\omega$ is mapped to itself under this reflection. In particular, $D$ is mapped to $Q$, and thus $\angle QCB=\angle ACD$, as required.

![](WW.EGMO.2013.5D.png)

### Remark

Conceptually, this solution is similar to Solution $1$, but here, we proceed more directly via the reflectional symmetry. Therefore, this solution links Solution $1$ to Solution $4$, in which we use an inversion.


## Solution-4

Let the tangent to $\omega$ at $Q$ meet $AC$ and $BC$ at $X$ and $Y$, respectively. Then $AC/XC=BC/YC$, and thus there is a radius $r$ such that $r^2=AC\cdot YC=BC\cdot XC$. Let $\Gamma$ denote the circle with centre $C$ and radius $r$, and consider the inversion $\mathcal I$ in the circle $\Gamma$. Under $\mathcal I$,

$$
\begin{aligned}
A&\longmapsto A',\ \text{the point on the ray }CA\text{ satisfying }CA'=CY;\\
B&\longmapsto B',\ \text{the point on the ray }CB\text{ satisfying }CB'=CX;\\
\Omega&\longmapsto \text{the line }A'B';\\
\omega&\longmapsto \omega',\ \text{the excircle of }CA'B'\text{ opposite }C;\\
P&\longmapsto P',\ \text{the point where }\omega'\text{ touches }A'B';
\end{aligned}
$$

In particular, $\omega'$, the image of $\omega$, is a circle tangent to $AC$, $BC$ and $A'B'$, so it is either the excircle of $CA'B'$ opposite $C$, or the incircle of $CA'B'$. Let $\omega$ be tangent to $BC$ at $F$, and let $F'$ be the image of $F$ under $\mathcal I$. Then $CF\cdot CF'=BC\cdot XC$. Now $CF<BC$, so $CF'>CX=CB'$. Hence $\omega'$ cannot be the incircle, so $\omega'$ is indeed the excircle of $CA'B'$ opposite $C$.

Now note that $\omega$ is the excircle of $CXY$ opposite $C$. The reflection about the angle bisector of $\angle C$ maps $X$ to $B'$, $Y$ to $A'$. It thus maps the triangle $CXY$ to $CB'A'$, $\omega$ to $\omega'$ and, finally, $Q$ to $P'$. It follows that $\angle ACP=\angle ACP'=\angle QCB$, as required.

![](WW.EGMO.2013.5E.png)


## Solution-5

Let $r$ be the radius such that $r^2=AC\cdot BC$. Let $\mathcal J$ denote the composition of the inversion $\mathcal I$ in the circle of centre $C$ and radius $r$, followed by the reflection in the angle bisector of $\angle C$. Under $\mathcal I$,

$$\begin{aligned}
A&\longmapsto B,\ B\mapsto A;\\
\Omega&\longmapsto \text{the line }AB;\\
\omega&\longmapsto \omega',\ \text{the excircle of }ABC\text{ opposite the vertex }C;\\
P&\longmapsto Q',\ \text{the point where }\omega'\text{ touches }AB;
\end{aligned}$$

In particular, note that the image $\omega'$ of $\omega$ under $\mathcal I$ is a circle tangent to $AC$, $BC$ and $AB$, so it is either the incircle of $ABC$, or the excircle opposite vertex $C$. Observe that $r\geqslant\min\{AC,BC\}$, so the image of the points of tangency of $\omega$ must lie outside $ABC$, and thus $\omega'$ cannot be the incircle. Thus $\omega'$ is the excircle opposite vertex $C$ as claimed. Further, the point of tangency $P$ is mapped to $Q'$.

Now, since the line $CP$ is mapped to itself under the inversion $\mathcal I$, and mapped onto $CQ'$ under $\mathcal I$, $CP$ and $CQ'$ are images of each other under reflection in the angle bisector of $\angle C$. But $C$, $Q$, $Q'$ lie on a line for there is a homothety with centre $C$ that maps $\omega$ onto the excircle $\omega'$. This completes the proof.

![](WW.EGMO.2013.5F.png)


## Solution-6

Assume that $\omega$ is tangent to $AC$ and $BC$ at $E$ and $F$, respectively. Assume that $CP$ meets $\omega$ at $D$. Let $I$ and $O$ denote the respective centres of $\omega$ and $\Omega$. To set up a solution in the complex plane, we take the circle $\omega$ as the unit circle centered at the origin of the complex plane, and let $PO$ be the real axis with $o>0$, where we use the convention that lowercase letters denote complex coordinates of corresponding points in the plane denoted by uppercase letters.

Now, a point $Z$ on the circle $\Omega$ satisfies

$$|z-o|^2=(o+1)^2 \iff zz^*-o(z+z^*)-2o-1=0.$$

The triangle $ABC$ is defined by the points $E$ and $F$ on $\omega$, the intersection $C$ of the corresponding tangents lying on $\Omega$. Thus $c=2ef/(e+f)$, and further

$$|c-o|^2=(o+1)^2 \iff cc^*-o(c+c^*)-2o-1=0, \tag{1}$$

and this is the equality defining $o$. The points $A$ and $B$ are the second intersection points of $\Omega$ with the tangents to $\omega$ at $E$ and $F$ respectively. A point $Z$ on the tangent through $E$ is given by $z=2e-e^2z^*$, and thus $A$ and $C$ satisfy

$$\begin{aligned}
(2e-e^2z^*)z^*-o(2e-e^2z^*+z^*)-2o-1&=0\\
\iff\quad -e^2z^{*2}+(2e+oe^2-o)z^*-(2eo+2o+1)&=0\\
\iff\quad z^{*2}-(2e^*+o-oe^{*2})z^*+(2e^*o+2oe^{*2}+e^{*2})&=0,
\end{aligned}$$

since $|e|=1$. Thus

$$a^*+c^*=2e^*+o-oe^{*2}\quad\Longrightarrow\quad a^*=\frac{2e^*f}{e+f}+o(1-e^{*2}),$$

and similarly

$$b^*=\frac{2f^*e}{f+e}+o(1-f^{*2}).$$

Then

$$\begin{aligned}
b^*-a^*&=\frac{2(ef^*-e^*f)}{e+f}+o(e^{*2}-f^{*2})\\
&=\frac{2ef(f^{*2}-e^{*2})}{e+f}+o(e^{*2}-f^{*2})\\
&=(f^{*2}-e^{*2})\left(\frac{2ef}{e+f}-o\right)=(f^{*2}-e^{*2})(c-o).
\end{aligned}$$

Now let $Z$ be a point on the tangent to $\omega$ parallel to $AB$ passing through $Q$. Then

$$z=2q-q^2z^* \iff z-q=q-q^2z^*=-q^2(z^*-q^*),$$

for $|q|=1$, and thus

$$\frac{b-a}{b^*-a^*}=\frac{z-q}{z^*-q^*}=\frac{-q^2(z^*-q^*)}{z^*-q^*}=-q^2.$$

It follows that

$$\begin{aligned}
q^2&=-\frac{b-a}{b^*-a^*}=-\frac{(f^2-e^2)(c^*-o)}{(f^{*2}-e^{*2})(c-o)}=e^2f^2\frac{c^*-o}{c-o}\\
&=e^2f^2\frac{(c^*-o)^2}{|c-o|^2}=e^2f^2\frac{(c^*-o)^2}{(1+o)^2},
\end{aligned}$$

where we have used $(1)$. In particular,

$$q=ef\frac{c^*-o}{1+o},$$

where the choice of sign is to be justified *a posteriori*. Further, the point $D$ satisfies

$$-dp=\frac{d-p}{d^*-p^*}=\frac{c-p}{c^*-p^*}\quad\Longrightarrow\quad d=-\frac{c-p}{c^*p-1}=\frac{c+1}{c^*+1},$$

using $p=-1$ to obtain the final equality.

Now, it suffices to show that (i) $DQ\parallel EF\perp CI$ and (ii) the midpoint of $[DQ]$ is on $CI$. The desired equality then follows by symmetry with respect to the angle bisector of the angle $\angle ACB$. Notice that (i) is equivalent with

$$\frac{d-q}{d^*-q^*}=\frac{e-f}{e^*-f^*}\quad\Longleftrightarrow\quad dq=ef.$$

for $[DQ]$ and $[EF]$ are chords of $\omega$. But

$$\begin{aligned}
dq=ef&\quad\Longleftrightarrow\quad \frac{c+1}{c^*+1}ef\frac{c^*-o}{1+o}=ef\quad\Longleftrightarrow\quad (c+1)(c^*-o)=(c^*+1)(1+o)\\
&\quad\Longleftrightarrow\quad cc^*-o(c+c^*)-2o-1=0.
\end{aligned}$$

The last equality is precisely the defining relation for $o$, $(1)$. This proves (i). Further, the midpoint of $[DQ]$ is $\frac12(d+q)$, so it remains to check that

$$dq=\frac{d+q}{d^*+q^*}=\frac{c}{c^*}=ef,$$

where the first equality expresses that $[DQ]$ is a chord of $\omega$ (obviously) containing its midpoint, the second equality expresses the alignment of the midpoint of $[DQ]$, $C$ and $I$, and the third equality follows from the expression for $c$. But we have just shown that $dq=ef$. This proves (ii), justifies the choice of sign for $q$ *a posteriori*, and thus completes the solution of the problem.



# <lo-sample/> WW.EGMO.2013.6

Snow White and the Seven Dwarves are living in their house in the forest. On each of $16$ consecutive days, some of the dwarves worked in the diamond mine while the remaining dwarves collected berries in the forest. No dwarf performed both types of work on the same day. On any two different (not necessarily consecutive) days, at least three dwarves each performed both types of work. Further, on the first day, all seven dwarves worked in the diamond mine.

Prove that, on one of these $16$ days, all seven dwarves were collecting berries.

<small>

* domain:Comb
* source:Emil Kolev, Bulgaria
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We define $V$ as the set of all $128$ vectors of length $7$ with entries in $\{0,1\}$. Every such vector encodes the work schedule of a single day: if the $i$-th entry is $0$ then the $i$-th dwarf works in the mine, and if this entry is $1$ then the $i$-th dwarf collects berries. The $16$ working days correspond to $16$ vectors $d_1,\ldots,d_{16}$ in $V$, which we will call *day-vectors*. The condition imposed on any pair of distinct days means that any two distinct day-vectors $d_i$ and $d_j$ differ in at least three positions.

We say that a vector $x\in V$ *covers* some vector $y\in V$, if $x$ and $y$ differ in at most one position; note that every vector in $V$ covers exactly eight vectors. For each of the $16$ day-vectors $d_i$ we define $B_i\subset V$ as the set of the eight vectors that are covered by $d_i$. As, for $i\ne j$, the day-vectors $d_i$ and $d_j$ differ in at least three positions, their corresponding sets $B_i$ and $B_j$ are disjoint. As the sets $B_1,\ldots,B_{16}$ together contain $16\cdot 8=128=|V|$ distinct elements, they form a partition of $V$; in other words, every vector in $V$ is covered by precisely one day-vector.

The *weight* of a vector $v\in V$ is defined as the number of $1$-entries in $v$. For $k=0,1,\ldots,7$, the set $V$ contains $\binom{7}{k}$ vectors of weight $k$. Let us analyse the $16$ day-vectors $d_1,\ldots,d_{16}$ by their weights, and let us discuss how the vectors in $V$ are covered by them.

1. As all seven dwarves work in the diamond mine on the first day, the first day-vector is $d_1=(0000000)$. This day-vector covers all vectors in $V$ with weight $0$ or $1$.

2. No day-vector can have weight $2$, as otherwise it would differ from $d_1$ in at most two positions. Hence each of the $\binom{7}{2}=21$ vectors of weight $2$ must be covered by some day-vector of weight $3$. As every vector of weight $3$ covers three vectors of weight $2$, exactly $21/3=7$ day-vectors have weight $3$.

3. How are the $\binom{7}{3}=35$ vectors of weight $3$ covered by the day-vectors? Seven of them are day-vectors, and the remaining $28$ ones must be covered by day-vectors of weight $4$. As every vector of weight $4$ covers four vectors of weight $3$, exactly $28/4=7$ day-vectors have weight $4$.

To summarize, one day-vector has weight $0$, seven have weight $3$, and seven have weight $4$. None of these $15$ day-vectors covers any vector of weight $6$ or $7$, so that the eight heavy-weight vectors in $V$ must be covered by the only remaining day-vector; and this remaining vector must be $(1111111)$. On the day corresponding to $(1111111)$ all seven dwarves are collecting berries, and that is what we wanted to show.


## Solution-2

If a dwarf $X$ performs the same type of work on three days $D_1$, $D_2$, $D_3$, then we say that this triple of days is *monotonous* for $X$. We claim that the following configuration cannot occur: There are three dwarves $X_1$, $X_2$, $X_3$ and three days $D_1$, $D_2$, $D_3$, such that the triple $(D_1,D_2,D_3)$ is monotonous for each of the dwarves $X_1$, $X_2$, $X_3$.

(Proof: Suppose that such a configuration occurs. Then among the remaining dwarves there exist three dwarves $Y_1,Y_2,Y_3$ that performed both types of work on day $D_1$ and on day $D_2$; without loss of generality these three dwarves worked in the mine on day $D_1$ and collected berries on day $D_2$. On day $D_3$, two of $Y_1,Y_2,Y_3$ performed the same type of work, and without loss of generality $Y_1$ and $Y_2$ worked in the mine. But then on days $D_1$ and $D_3$, each of the five dwarves $X_1,X_2,X_3,Y_1,Y_2$ performed only one type of work; this is in contradiction with the problem statement.)

Next we consider some fixed triple $X_1,X_2,X_3$ of dwarves. There are eight possible working schedules for $X_1,X_2,X_3$ (like mine-mine-mine, mine-mine-berries, mine-berries-mine, etc). As the above forbidden configuration does not occur, each of these eight working schedules must occur on exactly two of the sixteen days. In particular this implies that every dwarf worked exactly eight times in the mine and exactly eight times in the forest.

For $0\leqslant k\leqslant 7$ we denote by $d(k)$ the number of days on which exactly $k$ dwarves were collecting berries. Since on the first day all seven dwarves were in the mine, on each of the remaining days at least three dwarves collected berries. This yields $d(0)=1$ and $d(1)=d(2)=0$. We assume, for the sake of contradiction, that $d(7)=0$ and hence

$$d(3)+d(4)+d(5)+d(6)=15. \tag{1}$$

As every dwarf collected berries exactly eight times, we get that, further,

$$3d(3)+4d(4)+5d(5)+6d(6)=7\cdot 8=56. \tag{2}$$

Next, let us count the number $q$ of quadruples $(X_1,X_2,X_3,D)$ for which $X_1,X_2,X_3$ are three pairwise distinct dwarves that all collected berries on day $D$. As there are $7\cdot 6\cdot 5=210$ triples of pairwise distinct dwarves, and as every working schedule for three fixed dwarves occurs on exactly two days, we get $q=420$. As every day on which $k$ dwarves collect berries contributes $k(k-1)(k-2)$ such quadruples, we also have

$$3\cdot 2\cdot 1\cdot d(3)+4\cdot 3\cdot 2\cdot d(4)+5\cdot 4\cdot 3\cdot d(5)+6\cdot 5\cdot 4\cdot d(6)=q=420,$$

which simplifies to

$$d(3)+4d(4)+10d(5)+20d(6)=70. \tag{3}$$

Finally, we count the number $r$ of quadruples $(X_1,X_2,X_3,D)$ for which $X_1,X_2,X_3$ are three pairwise distinct dwarves that all worked in the mine on day $D$. Similarly as above we see that $r=420$ and that

$$7\cdot 6\cdot 5\cdot d(0)+4\cdot 3\cdot 2\cdot d(3)+3\cdot 2\cdot 1\cdot d(4)=r=420,$$

which simplifies to

$$4d(3)+d(4)=35. \tag{4}$$

Multiplying $(1)$ by $-40$, multiplying $(2)$ by $10$, multiplying $(3)$ by $-1$, multiplying $(4)$ by $4$, and then adding up the four resulting equations yields $5d(3)=30$ and hence $d(3)=6$. Then $(4)$ yields $d(4)=11$. As $d(3)+d(4)=17$, the total number of days cannot be $16$. We have reached the desired contradiction.

**A Variant.** We follow the second solution up to equation $(3)$. Multiplying $(1)$ by $8$, multiplying $(2)$ by $-3$, and adding the two resulting equations to $(3)$ yields

$$3d(5)+10d(6)=22. \tag{5}$$

As $d(5)$ and $d(6)$ are positive integers, $(5)$ implies $0\leqslant d(6)\leqslant 2$. Only the case $d(6)=1$ yields an integral value $d(5)=4$. The equations $(1)$ and $(2)$ then yield $d(3)=10$ and $d(4)=0$.

Now let us look at the $d(3)=10$ special days on which exactly three dwarves were collecting berries. One of the dwarves collected berries on at least five special days (if every dwarf collected berries on at most four special days, this would allow at most $7\cdot 4/3<10$ special days); we call this dwarf $X$. On at least two out of these five special days, some dwarf $Y$ must have collected berries together with $X$. Then these two days contradict the problem statement. We have reached the desired contradiction.

### Comment

Up to permutations of the dwarves, there exists a unique set of day-vectors (as introduced in the first solution) that satisfies the conditions of the problem statement:

$$\begin{array}{|c|c|c|c|c|c|c|c|}
\hline
0000000 & 1110000 & 1001100 & 1000011 & 0101010 & 0100101 & 0010110 & 0011001 \\
1111111 & 0001111 & 0110011 & 0111100 & 1010101 & 1011010 & 1101001 & 1100110 \\
\hline
\end{array}$$
