# <lo-sample/> WW.EGMO.2024.1

Two different integers $u$ and $v$ are written on a board. We perform a sequence of steps. At each step we do one of the following two operations:

(i) If $a$ and $b$ are different integers on the board, then we can write $a+b$ on the board, if it is not already there.

(ii) If $a$, $b$ and $c$ are three different integers on the board, and if an integer $x$ satisfies $ax^2+bx+c=0$, then we can write $x$ on the board, if it is not already there.

Determine all pairs of starting numbers $(u,v)$ from which any integer can eventually be written on the board after a finite sequence of steps.

<small>

* domain:NT
* source:Slovakia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All pairs $(u,v)$ of different integers such that $u\neq 0$, $v\neq 0$, $\{u,v\}\neq\{-1,1\}$ and at least one of $u$, $v$ is positive.

</small>

## Solution-1

We will show that the answer are the integer pairs $(u,v)$ such that $u\neq 0$, $v\neq 0$, $\{u,v\}\neq\{-1,1\}$ and $u>0$ or $v>0$.

If $u=0$ or $v=0$, then (i) will never yield a new number and we cannot use (ii) with only two numbers. Hence, if $u=0$ or $v=0$, we cannot reach every possible $y$. From now on, assume $u\neq 0$ and $v\neq 0$.

If both numbers $u,v$ were negative, we will show that there can only be negative numbers on the board. With negative numbers $a,b$, operation (i) will only yield a negative number. The same holds for operation (ii), because for a non-negative $x$ and negative $a,b,c$, we have $ax^2+bx+c<0$. Hence, if both $u<0$ and $v<0$, then we cannot reach every possible $y$. From now on, assume that at least one of $u,v$ is positive. Without loss of generality take $u<v$, and so $v>0$.

After one step, we can have the numbers $u,v,u+v$, which are mutually distinct due to $u,v$ being nonzero. Notice that the equation $ux^2+(u+v)x+v=0$ has a root $-1$, and so we can have $-1$ on the board.

We now check two cases: case $v=1$, and case $v>1$.

If $v=1$, then $u<0$. Further split the case of $v=1$ based on whether $u=-1$ or $u<-1$.

If $v=1$ and $u=-1$, we can only additionally write number $0$ on the board using operation (i); and no additional numbers using (ii) because setting $\{a,b,c\}$ to $\{-1,0,1\}$ in any order only has solutions for $x$ in $\{-1,0,1\}$. Hence, if $\{u,v\}=\{-1,1\}$, then we cannot reach every possible $y$.

If $v=1$ and $u<-1$, we can use operation (i) on numbers $u,-1$ (and then repeat choosing the obtained result and $-1$) to get any negative number smaller than $u$, and operation (i) on numbers $(u,1)$ (and then repeat choosing the obtained result and $1$) to get any negative number larger than $u$, as well as $0$. Then, we set $(a,b,c)=(0,1,-2)$ and apply operation (ii) to additionally get number $2$. Applying (i) on $(2,1)$ (and then repeat choosing the obtained result and $1$), we can get all the remaining integers too.

From now on, assume $v>1$. Recall that we can make $u+v$ and $-1$.

We will now apply operation (i). First, $(v,-1)$ gives $v-1$. Next, $(v,v-1)$ gives $2v-1$. Since $v>1$, we know $v\neq 2v-1$, so we can apply operation (i) on $(v,2v-1)$ to get $3v-1$, and then continue adding $(v,kv-1)$ to get $(k+1)v-1$ for any positive $k$. Since $v>1$, we can get an arbitrarily large integer by repeating this.

If $a$ is any positive number on the board, applying (i) to $(a,-1)$ gives $a-1$. By repeating this, we have that we can get all numbers smaller than $a$ and larger than or equal to $-1$. Together with previously having found a way to get an arbitrarily large integer, we have that we can get any integer $l\geq -1$ on the board.

Now, we set $(a,b,c)=(0,1,2)$ and apply operation (ii) to additionally get number $-2$. Then we can repeat operation (i) on $(-1,-2)$ (and afterwards on $-1$ and the obtained result) to get any negative number.

Therefore, if $u\neq 0$, $v\neq 0$, $\{u,v\}\neq \{-1,1\}$ and $u>0$ or $v>0$, we can write every integer on the board.

### Remark

There are of course many other ways to create all integers in case of $(u,v)$ that satisfies all the requirements. Basically you will always use (i) to create arbitrarily large numbers and then (ii) to create a number in a range that you didn’t have before.


## Solution-2

If $u=0$ or $v=0$ then we can only get $\{u,v\}$.

*Proof.* If $u=0$ or $v=0$, then (i) will never yield a new number and we cannot use (ii) with only two numbers.

If $\max(u,v)<0$, we cannot get non-negative numbers.

*Proof.* For $a,b,c<0$:

(i) cannot generate a non-negative number as $a+b<0$.

(ii) cannot generate a non-negative number as for $x\geq 0$: $ax^2+bx+c\leq c<0$.

If $u+v\neq 0$, $u,v\neq 0$ and $max(u,v)>0$, we can get every number.

*Proof.* $u\neq v\rightarrow u+v$ can be written. $u\neq 0$, so $u+v\neq v\rightarrow u+2v$ can be written. $v\neq 0$, so $u+2v\neq u$, meaning that $2u+2v$ can be written. If for $n>1$, $n(u+v)$ can be written then $(n+1)(u+v)=n(u+v)+(u+v)$ can also be written, because $u+v\neq 0$, so $n(u+v)\neq (u+v)$. Therefore, by induction for all $n>0$ the number $n(u+v)$ can be written.

Taking $n=2,3,\ldots$ and $(u+v)(x+1)(x+n)=(u+v)x^2+(u+v)(n+1)x+(u+v)n=0$ gives $x=-1$ and $x=-n\rightarrow$ for all $n>0$ we can get $-n$ (we can get all the negative numbers). Additionally, we can get $u+(-u)=0$.

For $n\geq 1$ we can take $0\cdot x^2+ux+(-un)=0$ as $u\neq 0\rightarrow u,-nu,0$ are all distinct, therefore we can get $n$. Thus, we can get all the numbers.

If $u+v=0$ and $\max(u,v)>1$ we can get all the numbers.

*Proof.* We can get $0=u+v$ as $u\neq v$. Take $0\cdot x^2+ux-u=0$ so we can get $1$ written on the board. Take $(u',v')=(1,\max(u,v))$ and then use the result from claim $3$. As $0<u'=1<\max(u,v)=v'$ and $u'+v'>0$ we can get all the numbers.

**Remaining case:** If $v=1$ and $u=-1$, we can only additionally write number $0$ on the board using operation (i); and no additional numbers using (ii) because setting $\{a,b,c\}$ to $\{-1,0,1\}$ in any order only has solutions for $x$ in $\{-1,0,1\}$. Hence, if $\{u,v\}=\{-1,1\}$, then we cannot reach every possible $y$.


## Solution-3

We show none of the initial number can be $0$, as in Solution 1. Then, we split into three cases: initial numbers having different signs, both being positive, and both being negative.

**Case 1.** Suppose we have two numbers $u,v$ with different signs such that $\gcd(u,v)=k$ for some $k\in\mathbb{Z}^+$. Without loss of generality assume that $u>0$ and $v<0$.

**Case 1.1.** $v<-k$:

We can generate all numbers $y$ such that $k\mid y$ and $y\leq u$.

*Proof.* Define $u'=\frac{u}{k}$, $v'=\frac{v}{k}$. Note that by definition, $\gcd(u',v')=1$. If starting with numbers $u',v'$, we can make a sequence of applications of only the (i) rule to write a number $y=p\cdot u'+q\cdot v'$ on the board, then we can apply the same sequence of moves to $u,v$ to write $k\cdot y=p\cdot u+q\cdot v$ on the board.

Therefore, we will prove instead that if $v' < -1$, we can write all numbers $y < u'$ on the board, which is equivalent to the lemma.

We attempt to write numbers $u' + q \cdot v'$ for $q \in \mathbb{Z}^{+}$ on the board by repeatedly adding $v'$ to $u'$. This process can only ever halt if we reach a point where $u' + q \cdot v' = v'$. That cannot occur, as it would imply $u' = (1-q) \cdot v'$. Taking into account that $u',v' \neq 0$, that implies $\gcd(u',v') = |v'|$. That is a contradiction, as $|v'| > 1$.

Therefore, we can write all numbers of the form $u' + q \cdot v'$ on the board for $q \in \mathbb{Z}^{+}$. We will use these numbers to construct an arbitrary integer $y$.

If we want to write a number $y < u'$ on the board, and we already have a number $n < y$ on the board such that $y \equiv n \pmod{u'}$, then we can construct $y$ by repeatedly adding $u'$ to $n$ until we reach $y$, skipping all numbers that are already on the board. As $y < u'$, none of the numbers we attempt to add $u'$ to will be equal to $u'$.

Suppose we fix any number $y < u'$. As $\gcd(u',v') = 1$, $q \cdot v'$ takes all residues modulo $u'$ as $q$ runs through the positive integers. Therefore, we will always be able to find a number $n$ of the form $u' + q \cdot v'$ such that $y \equiv n \pmod{u'}$. We can generate an arbitrarily small $n'$ by taking $n' = n + l \cdot u' \cdot v' = u' + (q + l \cdot u') \cdot v'$ for large enough $l$, making both $n' < y$ and $n' \equiv y \pmod{u'}$ true.

Therefore, we can write all numbers $y < u'$ on the board. Thus, starting from $u$ and $v$, we can get all numbers $y \leq u$ s.t. $k \mid y$.

The numbers $k$, $0$ and all negative multiples of $k$ are a subset of the integers $y \leq u$ s.t. $k \mid y$. Therefore, we have all of those numbers on the board.

We can now get an arbitrary nonzero number by applying (ii) to the polynomial $k \cdot (x-n)(x+n) = k \cdot x^2 + 0 \cdot x - n^2 \cdot k$. The coefficients of this polynomial are distinct for all integers $n \neq 0$, and they are from the set $\{k,0\} \cup \{q \cdot k \mid q < 0\}$, which we have on the board. Therefore the rule application is valid.

As this works for all integers $n \in \mathbb{Z} \setminus \{0\}$, and $0$ is already on the board, we have proven that we can write all integers on the board.

**Case 1.2.:** $v = -k$:

**Case 1.2.1.:** $k \neq 1$.

If $k \neq 1$, we can generate $-1$ from the polynomial $u \cdot x^2 + (u+v)x + v$. We can now repeatedly add $-1$ to $v = -k$ until we reach $-2k$ on the board. Now, we can appeal to Case 1.1.

**Case 1.2.2.** $k = 1$.

To restate the conditions of this sub-case, $v = -k = -1$, and $u$ is an arbitrary positive number.

**Case 1.2.2.1.** $u=1$.

If $u=1$, we are only ever able to construct the numbers $-1,0,1$, no matter how we apply the rules.

**Case 1.2.2.2.** $u\neq 1$.

We can subtract $1$ from $u$ until we reach $0$. This procedure also generates $1$. We now add $1$ to $u$ until we get all positive numbers.

Now, we find an arbitrary polynomial with different positive coefficients that have a negative root smaller than $-1$. An example is $(x+3)^2$.

We will now keep adding $-1$ to $-3$ to get all the negative numbers $y\leq -3$. To get $-2$, we can add $-3$ to $1$, generating all integers.

**Case 2** Suppose that both of $u,v$ are positive.

We can now use any method from the previous solutions to generate a negative number, and then appeal to Case $1$.

**Case 3** Suppose $u<0,v<0$.

Then there can only be negative numbers on the board. With negative numbers $a,b$, operation (i) will only yield a negative number. The same holds for operation (ii), because for a non-negative $x$ and negative $a,b,c$, we have $ax^2+bx+c<0$. Hence, if both $u<0$ and $v<0$, then we cannot reach every possible $y$.



# <lo-sample/> WW.EGMO.2024.2

Let $ABC$ be a triangle with $AC>AB$, and denote its circumcircle by $\Omega$ and incentre by $I$. Let its incircle meet sides $BC, CA, AB$ at $D, E, F$ respectively. Let $X$ and $Y$ be two points on minor arcs $\widehat{DF}$ and $\widehat{DE}$ of the incircle, respectively, such that $\angle BXD=\angle DYC$. Let line $XY$ meet line $BC$ at $K$. Let $T$ be the point on $\Omega$ such that $KT$ is tangent to $\Omega$ and $T$ is on the same side of line $BC$ as $A$. Prove that lines $TD$ and $AI$ meet on $\Omega$.

<small>

* domain:Geom
* source:United Kingdom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By the alternate segment theorem we have that:

$$180^\circ=\angle DCY+\angle CYD+\angle YDC=\angle DCY+\angle DXB+\angle YXD=\angle DCY+\angle YXB.$$

Therefore opposite angle of $BXYC$ are supplementary and so $CYXB$ cyclic.

One can apply power of a point at $K$:

$$KT^2=KB\cdot KC=KX\cdot KY=KD^2\Longrightarrow KT=KD.$$

![](WW.EGMO.2024.2A.png)

Figure 1: The proposer’s solution using a new point $Q$

(Alternatively you can sidestep power of a point by observing that $K$ is the radical centre of the incircle $DEF$, the circumcircle $\Gamma$ and the circle $CYXB$ and so $KT^2 = KD^2$.)

Now let $AI$ meet $\Omega$ at $M$, the midpoint of $\widehat{BC}$ not containing $A$. Let the tangent at $M$ meet $KT$ at $Q$. Observe that $QM \parallel KD$ so $\angle TKD = \angle TQM$ and also $KT = KD$, $QT = QM$ hence $\triangle TKD \sim \triangle TQM$. As $T, K, Q$ are collinear, this means that $T, D, M$ are collinear so $TD$ and $AI$ meet at $M$ which lies on $\Omega$.


## Solution-2

The role of $X$ and $Y$ in this problem is secondary. Draw any circle through $B$ and $C$ which meets the incircle at $X$ and $Y$ and you determine the same point $K$. This is because $K$ is the radical centre of the three circles in play. Therefore $K$ is the intersection of $BC$ with the radical axis of the circumcircle $\Omega$ and the incircle $DEF$, and so is independent of the choice of circle through $B$ and $C$ which gives rise to $X$ and $Y$. In the problem as posed, this is disguised, with angle properties of $X$ and $Y$ giving rise the the circle $BXYC$.

You can now work with the simplified diagram shown in Figure 2.

Somehow we must use a characterization of $M$ in order to finish. In the proposer’s solution, we used the tangent to the circumcircle $\Omega$ at $M$ being parallel to $BC$. In this alternative, we use the fact that the internal angle bisector of angle $\angle CTB$ meets $\Omega$ again at $M$.

Triangle $TKD$ is isosceles with apex $K$ so

$$\angle KDT = \angle DTK = \angle DTB + \angle BTK.$$

![](WW.EGMO.2024.2B.png)

Figure 2: Illustration of an angle chase

By the alternate segment theorem, $\angle BTK=\angle BCT=\angle DCT$. Now angle $\angle KDT$ is an exterior angle of triangle $DCT$ so $\angle CTD=\angle DTB$.

Therefore the line $TD$ is the internal angle bisector of angle $\angle CTB$ and so must pass through $M$, the midpoint of the arc $\widehat{BC}$ of $\Omega$ which does not contain $T$.

### Observation

This affords a construction of the radical axis of the incircle and circumcircle of triangle $ABC$: $M$ and $D$ determine $T$ and the tangent at $T$ meets $BC$ at a point on the required radical axis. See Figure 3. Now do a cyclic change of letters of $ABC$ and find a point on $CA$ which is also on the radical axis (the dashed magenta line).


## Solution-3

The centre of direct enlargement from the incircle to the circumcircle gives another way to finish the proof. This enlargement carries $D$ to $M$ since the tangent lines to their associated circles are parallel. The centre of enlargement therefore lies on the line $MD$. Let $MD$ meet the incircle again at $U$ and the circumcircle again at $V$. Draw the tangent to the incircle at $U$ to meet $BC$ at $W$ so triangle $WDU$ is isosceles with apex $W$ and has equal base angles $\angle WDU$ and $\angle DUW$. The enlargement carries the line $WU$ to the tangent line to the circumcircle at $V$ which meets $BC$ at $S$. Enlargements carry lines to parallel lines, so $\angle DVK'=\angle DUW=\angle WDU=\angle K'DV$. Therefore triangle $K'DV$ is isosceles with apex $K'$.

![](WW.EGMO.2024.2C.png)

Figure 3: The three points $K$ on the radical axis.

![](WW.EGMO.2024.2D.png)

Figure 4: The enlargement of $W$ gives $K'$.

This identifies $S$ as the intersection of the radical axis of the two circles with $BC$, so $K'=K$ and $V=T$ and the proof is complete.


## Solution-4

Let $\phi$ be the inversion with center $K$ and radius $KD$. Note that this inversion maps incircle of $ABC$ to itself and $K$, $X$, $Y$ are collinear, hence $\phi(X)=Y$. Also $\phi(D)=D$, so $\phi$ maps circle $XBD$ to circle $YDB'$, where $B':=\phi(B)$ is the point on $BC$ different from $B$ such that $\angle BXD=\angle DYB'$, hence $\phi(B)=C$. From $\phi(B)=C$ we get that $KD=KT$ as $KD^2=KB\cdot KC=KT^2$ since $KD$ is the radius of inversion.

The rest of the solutions is the same as in the other solutions.



# <lo-sample/> WW.EGMO.2024.3

We call a positive integer $n$ *peculiar* if, for any positive divisor $d$ of $n$, the integer $d(d+1)$ divides $n(n+1)$. Prove that for any four different peculiar positive integers $A$, $B$, $C$ and $D$, the following holds:

$$\gcd(A,B,C,D)=1.$$

*Here $\gcd(A,B,C,D)$ is the largest positive integer that divides all of $A,B,C$ and $D$.*

<small>

* domain:NT
* source:Netherlands
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**First part of the solution.**

Observe that $n=1$ is peculiar and that every prime is peculiar. Consider $\frac{n}{d}$, where $d>1$ is a divisor of $n$. Then $\frac{n}{d}\left(\frac{n}{d}+1\right)$ divides $n(n+1)$, equivalent to $n+d$ dividing $d^2(n+1)$. Since $n\equiv -d\pmod{n+d}$, we obtain that $n+d$ divides $d^3-d^2$, hence $n+d\leq d^3-d^2$ and in particular $n<d^3$. Now taking $d$ to be the smallest prime divisor of $n$, we deduce that $n$ cannot have more than two prime factors, counting multiplicities. Hence from now on we work with $n=pq$, where $p$ and $q$ are primes. In fact, $p\neq q$, as otherwise $p+1\mid p^2-p$, i.e. $p+1\mid 2$, contradiction.

**Second part of the solution.**

The only relations of concern are $p(p+1)\mid n(n+1)$ and $q(q+1)\mid n(n+1)$. The former yields $p(p+1)\mid pq(pq+1)$, i.e. $p+1\mid q(pq+1)$, that is, $p+1\mid q(q-1)$; analogously $q+1\mid p(p-1)$. Without loss of generality assume $p>q$. If $q$ does not divide $p+1$, then since $p+1$ and $q$ are relatively prime, we obtain from $p+1\mid q(q-1)$ that $p+1$ divides $q-1$ and hence $p<p+1\leq q-1<q$, contradiction. Hence $q$ divides $p+1$. Also, $p$ does not divide $q+1$ due to $p>q$ (unless $p=q+1$, i.e. $p=3$, $q=2$, but then $p+1\nmid q(q-1)$) and now from $q+1\mid p(p-1)$ we deduce that $q+1$ divides $p-1$.

Write $p+1=mq$ for some positive integer $m$. Then $q+1$ divides $p-1=mq-2=m(q+1)-m-2$, so $q+1$ divides $m+2$. On the other hand, $p+1\mid q(q-1)$ implies that $m$ divides $q-1$. If the ratio of the latter is greater than $1$, then $m\leq \frac{q-1}{2}$, but $q+1$ dividing $m+2$ from above insists on $q\leq m+1$, so $m\leq \frac{q-1}{2}\leq \frac{m}{2}$, contradiction. Hence $m=q-1$ and we have proven the following: if $n>1$ is composite and peculiar, then $n=pq$, where $p>q$ are primes and $p=q^2-q-1$.

**End of the solution.**

In conclusion, a prime $p$ can only divide the peculiar numbers $p$, $p(p^2-p-1)$ (if $p^2-p-1$ is prime) and $pq$ where $p=q^2-q-1$ (if $q$ is prime). In particular, the greatest common divisor of more than three peculiar numbers must be $1$. (Note that three peculiar numbers may indeed have a common divisor, e.g. $5$, $15=3\cdot 5$ and $95=5\cdot 19$ are all peculiar.)


## Solution-2

**First part of the solution.**

Let us first prove that $n$ is square-free. Assume that $n=p^kh$, where $\gcd(p,h)=1$. Now $p^{k-1}h(p^{k-1}h+1)\mid p^kh(k^kh+1)$, which is equivalent to $(p^{k-1}h+1)\mid p(p^kh+1)$. Since $\gcd(p,p^{k-1}h+1)=1$, we must have

$$(p^{k-1}h+1)\mid(p^kh+1)=p^kh+p-p+1,$$

so $(p^{k-1}h+1)\mid(p-1)$. If $k\geq 2$, this is a contradiction. Hence, $n$ is square-free.

Let us now show that $n$ has at most $2$ different prime factors. Write $n=p_1p_2\cdots p_k$. Now we must have

$$p_2\cdots p_k(p_2\cdots p_k+1)\mid p_1\cdots p_k(p_1\cdots p_k+1),$$

which is equivalent to

$$(p_2\cdots p_k+1)\mid p_1(p_1\cdots p_k+1).$$

Now

$$p_1(p_1\cdots p_k+1)-p_1^2(p_2\cdots p_k+1)=p_1-p_1^2.$$

Hence,

$$(p_2\cdots p_k+1)\mid p_1^2-p_1.$$

Pick $p_1$ to be the smallest prime factor of $n$. Then $p_2\cdots p_k>p_1^2$ if $k>2$, which is a contradiction.

**Second part of the solution.**

Hence from now on we work with $n=ab$, with $a<b$ primes. The only relations of concern are $a(a+1)\mid n(n+1)$ and $b(b+1)\mid n(n+1)$. The former yields $a(a+1)\mid ab(ab+1)$, i.e. $a+1\mid b(ab+1)$, that is, $a+1\mid b(b-1)$; analogously $b+1\mid a(a-1)$. If $a$ does not divide $b+1$, then since $b+1$ and $a$ are relatively prime, we obtain from $b+1\mid a(a-1)$ that $b+1$ divides $a-1$ and hence $b<b+1\leqslant a-1<a$, contradiction. Hence $a$ divides $b+1$. Writing $b+1=ac$, from $b+1\mid a(a-1)$ we have that $c$ divides $a-1$.

Now from $b+1=ac$ with $c\mid a-1$ and $a+1\mid b(b-1)$ we derive that $b=a^2-a-1$ in a different (and longer) manner, without using the primality of $b$ until the final step. Note that since $b=ac-1\equiv-c-2\pmod{a+1}$, we have $a+1\mid(c+1)(c+2)$. Since $c\mid a-1$, we may write $a-1=cd$, and note that $cd\equiv-2\pmod{a+1}$. We then have

$$0\equiv-d(c+1)(c+2)=-c^2d-3cd-2d\equiv 2(c-d)+6\pmod{a+1}\tag{1}$$

Since $1\leqslant c,d\leqslant a-1$, we have $|2(c-d)+6|\leqslant 2(a-2)+6=2a+2$. Furthermore, we have $c\geqslant 2$ (otherwise $b=ac-1<a$, contradiction), and so $d\leqslant\frac{a-1}{2}$, thus $2(c-d)+6\geqslant 11-a>-(a+1)$. From these inequalities and equivalence $(1)$, we obtain $2(c-d)+6\in\{0,a+1,2(a+1)\}$. It is immediate to verify that these three possible values correspond to the following three cases, respectively:

(i) $d=c+3$ and $a=c^2+3c+1$;

(ii) $d=2$, $c=\frac{a-1}{2}$, $a=2c+1$; and

(iii) $d=1$, $c=a-1$.

Substituting these values in $b=ac-1$, we obtain in case $(i)$, $b=c^3+3c^2+c-1=(c+1)(c^2+2c-1)$, and in case $(ii)$, $b=2c^2+c-1=(c+1)(2c-1)$. In both cases these decompositions contradict the primality of $b$, as $c\geqslant 2$. Thus we are left only with case $(iii)$, where $b=a^2-a-1$, as claimed.

**End of the solution.**

In conclusion, a prime $p$ can only divide the peculiar numbers $p$, $p(p^2-p-1)$ (if $p^2-p-1$ is prime) and $pq$ where $p=q^2-q-1$ (if $q$ is prime). In particular, the greatest common divisor of more than three peculiar numbers must be $1$. (Note that three peculiar numbers may indeed have a common divisor, e.g. $5$, $15=3\cdot 5$ and $95=5\cdot 19$ are all peculiar.)



# <lo-sample/> WW.EGMO.2024.4

For a sequence $a_1 < a_2 < \cdots < a_n$ of integers, a pair $(a_i,a_j)$ with $1 \leq i < j \leq n$ is called *interesting* if there exists a pair $(a_k,a_\ell)$ of integers with $1 \leq k < \ell \leq n$ such that

$$\frac{a_\ell-a_k}{a_j-a_i}=2.$$

For each $n \geq 3$, find the largest possible number of interesting pairs in a sequence of length $n$.

<small>

* domain:Comb
* source:Ukraine
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\frac{1}{2}(n-1)(n-2)+1$

</small>

## Solution-1

**Answer:** $\frac{1}{2}(n-1)(n-2)+1$.

Consider the numbers $a_i=2^i$ for $2\leq i\leq n$ and $a_1=0$, and choose any pair $(i,j)$ with $1\leq i<j\leq n$.

If $i=1$, the pair $(1,j)$ is interesting for all $2\leq j\leq n-1$, as $\frac{a_{j+1}-a_1}{a_j-a_1}=\frac{2^{j+1}}{2^j}=2$.

If $i\geq 2$, the pair $(i,j)$ is also interesting for all $j$ such that $i+1\leq j\leq n-1$, since $\frac{a_{j+1}-a_{i+1}}{a_j-a_i}=\frac{2^{j+1}-2^{i+1}}{2^j-2^i}=2$.

In addition, the pair $(n-1,n)$ is interesting, as $\frac{a_n-a_0}{a_n-a_{n-1}}=2$.

Hence, all pairs in which $j\leq n-1$, and additionally the pair $(n-1,n)$, are interesting, giving $\frac{1}{2}(n-1)(n-2)+1$ pairs in total.

Now, let’s show that there can’t be more interesting pairs. To this end we show that at least $\frac{1}{2}n(n-1)-\left(\frac{1}{2}(n-1)(n-2)+1\right)=n-2$ pairs are not interesting. Clearly, the pair $(1,n)$ is not interesting.

Let’s make the following observation: if a pair $(i,j)$ is interesting and it’s not $(1,n)$, then $a_j-a_i$ can’t exceed $\frac{1}{2}(a_n-a_1)$. (Since, if $(i,j)$ is interesting then $a_l-a_k=2(a_j-a_i)$ for some pair $(k,l)$. If then $2(a_j-a_i)>a_n-a_1$ we would have $a_l-a_k>a_n-a_1$, which is not possible.)

Finally, for any $2\leq i\leq n-1$ consider pairs $(1,i)$ and $(i,n)$. If both of them are interesting, then, following the observation above, the only possibility is $a_i-a_1=a_n-a_i=\frac{a_n-a_1}{2}$. Clearly, this is possible for at most one $i$, so for all other $n-3$ values of $i$, at least one of pairs $(1,i)$ and $(i,n)$ is not interesting. Combining with the pair $(1,n)$, we get at least $n-2$ not interesting pairs in total, as desired.

### Comment

The originally proposed formulation considered a sequence $a_1<a_2<\cdots<a_n$ of $n$ real numbers, rather than integers. The conclusion is however the same and the solution is identical.



# <lo-sample/> WW.EGMO.2024.5

Let $\mathbb{N}$ denote the set of positive integers. Find all functions $f:\mathbb{N}\to\mathbb{N}$ such that the following conditions are true for every pair of positive integers $(x,y)$:

(i) $x$ and $f(x)$ have the same number of positive divisors.

(ii) If $x$ does not divide $y$ and $y$ does not divide $x$, then

$$\gcd(f(x),f(y))>f(\gcd(x,y)).$$

*Here $\gcd(m,n)$ is the largest positive integer that divides both $m$ and $n$.*

<small>

* domain:NT
* source:Croatia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(n)=q^{d(n)-1}$, where $q$ is any prime number and $d(n)$ is the number of positive divisors of $n$.

</small>

## Solution-1

Throughout this proof, when we write divisors we mean positive divisors.

Let $f$ be a function satisfying these properties. From the first one, it follows that $f(1)=1$ and for each prime number $p$, $f(p)=q_p$ for some prime number $q_p$. Assume $p\neq 2$, the pair $(2,p)$ in property $2$ gives

$$\gcd(q_2,q_p)=\gcd(f(2),f(p))>f(\gcd(2,p))=f(1)=1,$$

so $q_p=q_2$ for all $p$. Set $q=q_2$.

Denote by $d(n)$ the number of divisors of a positive integer $n$.

We will prove the following claim by induction on $k\geq 0$, the number of distinct prime divisors of $n$: For a positive integer $n$, $f(n)$ is a power of $q$.

The claim, together with the first property, imply that $f(n)=q^{d(n)-1}$.

For $k=0$ the claim is already proved.

For $k=1$, we need to prove that $f(p^m)$ is a power of $q$ for all positive $m$. The case $m=1$ was already proved. Assume now the result being proved for all positive integers $\leq m$. As $d(p^t)=t+1$, we then know $f(p^t)=q^t$ for all $t\leq m$. Now we consider $t=m+1$.

Let $r\neq p$ be a prime. Plug the pair $(p^{m-1}r,p^m)$ into the second property:

$$\gcd(f(p^{m-1}r),q^m)=\gcd(f(p^{m-1}r),f(p^m))>f(p^{m-1})=q^{m-1}.$$

This implies $q^m$ divides $f(p^{m-1}r)$. Since $f(p^{m-1}r)$ has $2m$ divisors, and $v_q(f(p^{m-1}r))\geq m$, it follows that $f(p^{m-1}r)$ does not have prime divisors other than $q$, since it would then have at least $2\cdot(v_q(f(p^{m-1}r))+1)>2m$ divisors. Thus, $f(p^{m-1}r)$ is a power of $q$. And since it has $2m$ divisors, we must have $f(p^{m-1}r)=q^{2m-1}$.

Now, plug the pair $(p^{m+1},p^{m-1}r)$ into the second property. We have

$$\gcd(f(p^{m+1}),q^{2m-1})=\gcd(f(p^{m+1}),f(p^{m-1}r))>f(p^{m-1})=q^{m-1}.$$

Then $f(p^{m+1})$ is divisible by $q^m$. If $f(p^{m+1})$ had a prime factor other than $q$, it would have at least $2(m+1)$ divisors, but it has $m+2$ divisors and $2(m+1)>m+2$ since $m\geq 1$. Hence, $f(p^{m+1})$ must also be a power of $q$. By induction, the proof is finished for $k=1$.

Suppose the claim is true for all integers $n$ with at most $k$ distinct prime factors, for some $k\geq 1$. In order to prove the claim for integers with $k+1$ distinct prime factors, it suffices to show that for every positive integer $N$ with $k$ distinct prime factors, every positive integer $m$ and every prime $p$ which does not divide $N$, the number $f(Np^m)$ is a power of $q$. We will prove this by induction on $m$. The case $m=0$ follows from the previous induction hypothesis. Now suppose it has already been proved for a certain $m\geqslant 0$.

Let $s$ be a prime divisor of $N$. Consider the numbers $(Np^{m+1},Nsp^m)$. By the second property,

$$\gcd(f(Np^{m+1}),q^{d(Nsp^m)-1})=\gcd(f(Np^{m+1}),f(Nsp^m))>f(Np^m)=q^{d(Np^m)-1}.$$

Then $q^{d(Np^m)}$ divides $f(Np^{m+1})$. If $f(Np^{m+1})$ has a prime factor other than $q$, it would have at least $2(d(Np^m)+1)=2((m+1)d(N)+1)=(2m+2)d(N)+2$ divisors, but it has only $(m+2)d(N)$ divisors. Hence, $f(Np^{m+1})$ must also be a power of $q$.

Finally, let us check that the function $f(n)=q^{d(n)-1}$ does satisfy the properties of the problem for any prime number $q$. The first property obviously holds. To check the second one, note that

$$\gcd(f(x),f(y))=q^{\min(d(x),d(y))}>q^{d(\gcd(x,y))}=f(\gcd(x,y))$$

whenever $x\nmid y$ and $y\nmid x$.


## Solution-2

Firstly, one can prove that for any prime $p$ and any $m\geqslant 0$, $f(p^m)=q^m$, in the same way as in the first solution.

We will prove the claim this time by induction on $k=d(n)$. We notice again that the claim implies that $f(n)=q^{d(n)-1}$.

The cases $k=1,2,3$ are then already proved. Now suppose that for some $k\geqslant 3$ we have proved the claim for all positive integers $n$ with at most $k$ divisors.

Consider a positive integer $n$ with $k+1$ divisors. If $n$ is a power of a prime, then it is already proved that $f(n)$ is a power of $q$. Suppose $n$ is not a power of a prime. Consider distinct prime numbers $p_1$ and $p_2$ which divide $n$, such that $v_{p_1}(n)\leqslant v_{p_2}(n)$. Consider the number $\frac{np_2}{p_1}$: its number of divisors is $\frac{v_{p_1}(n)(v_{p_2}(n)+2)}{(v_{p_1}(n)+1)(v_{p_2}(n)+1)}d(n)$, which is strictly less than the number of divisors of $n$. Thus, by induction hypothesis, $f(\frac{np_2}{p_1})$ is a power of $q$.

By applying the second property to the pair $(n,\frac{np_2}{p_1})$, we have

$$\gcd(f(n),q^{d\left(\frac{np_2}{p_1}\right)-1})=\gcd\left(f(n),f\left(\frac{np_2}{p_1}\right)\right)>f\left(\frac{n}{p_1}\right)=q^{d\left(\frac{n}{p_1}\right)-1}.$$

This implies that $q^{d\left(\frac{n}{p_1}\right)}$ divides $f(n)$. Again, if other primes than $q$ divided $f(n)$, it would have at least $2(d(\frac{n}{p_1})+1)$ divisors. But $2(d(\frac{n}{p_1})+1)=2(\frac{v_{p_1}(n)}{v_{p_1}(n)+1}d(n)+1)>d(n)$. So $f(n)$ is a power of $q$ and the Claim is proved.

We finally check as in the first solution that $f(n)=q^{d(n)-1}$ satisfies the $2$ properties for all prime $q$.



# <lo-sample/> WW.EGMO.2024.6

Find all positive integers $d$ for which there exists a degree $d$ polynomial $P$ with real coefficients such that there are at most $d$ different values among $P(0),P(1),P(2),\ldots,P(d^2-d)$.

<small>

* domain:Alg
* source:Luxembourg, Belgium
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$d=1$, $d=2$ and $d=3$

</small>

### Remark 1

You can add a constant to a polynomial satisfying the conditions and obtain another polynomial satisfying the conditions.

## Solution-1

**Common Preamble**

This problem is equivalent to: <u>Find all positive integers $d$ for which there exists a polynomial $P$ of degree $d$ that takes at most $d$ different values at members of an arithmetic progression with $d^2-d+1$ (different) terms.</u>

The answer to this EGMO problem implies a solution to this more general problem by scaling and translating, and the general result solves the EGMO problem as a special case. This means that instead of working with $0,1,\ldots,d^2-d$ we have the option of working with a region that is symmetric about the origin. Irrespective of the parity of $d$ we can use the $d^2-d+1$ integers which run from $-(d^2-d)/2$ to $(d^2-d)/2$ inclusive.

The advantage of using an arithmetic progression which is symmetric about the $0$ is that $P(X)$ is a polynomial which works for the problem if, and only if, $P(-X)$ is a polynomial which works for the problem. This means that working at one end of the run of integers is the reflection of the activity at the other end. Remarks dismissing the cases at the other end of the run as similar now become obviously correct rather than having to be studied separately.

**Solution.** We claim that such polynomials exist if and only if $d\leq 3$. The following examples show that such polynomials do exist for $d\leq 3$:

$$\begin{aligned}
d=1:\quad &d^2-d=0,\quad P_1(x)=x, &&P(0)=0;\\
d=2:\quad &d^2-d=2,\quad P_2(x)=x(x-1), &&\begin{cases}P(0)=P(1)=0,\\ P(2)=2;\end{cases}\\
d=3:\quad &d^2-d=6,\quad P_3(x)=x(x-4)(x-5), &&\begin{cases}P(0)=P(4)=P(5)=0,\\ P(1)=P(2)=P(6)=12,\\ P(3)=6.\end{cases}
\end{aligned}$$

We can make more examples by adding constants.

Now we will show that there are no examples of degree greater than $3$.

**From now on we assume (without loss of generality) that the leading coefficient of our polynomial $P$ is positive and that all values $P(i)$ are positive (by adding a constant if necessary) for integers $i$ in the range $0\leq i\leq d^2-d+1$.**

Assume (for contradiction) that $P$ is a polynomial of degree $d\geq 4$ that satisfies the conditions of the problem and let $P(0),\ldots,P(d^2-d)$ take values among $p_1<\cdots<p_d$. For $i=1,\ldots,d$, let $n_i\geq 0$ be the number of appearances of $p_i$ among $P(0),\ldots,P(d^2-d)$.

By definition $n_1+\cdots+n_d=d^2-d+1$. Since $P$ has degree $d$, $n_i\leqslant d$. The key observation is now the following.

**Claim 1** Make the convention that $n_0=n_{d+1}=0$. If $n_i=d$ for some $i$ in the range $1\leqslant i\leqslant d$, then $n_{i\pm1}\leqslant d-2$.

*Proof.* Up to scaling and hence without loss of generality, $P$ has leading coefficient $+1$. Since $n_i=d$, there exist non-negative integers $a_{1,i}<\cdots<a_{d,i}\leqslant d^2-d$ such that

$$P(X)=(X-a_{1,i})\cdots(X-a_{d,i})+p_i.$$

By construction, each of the $d-1$ intervals $I_j=[a_{j,i},a_{j+1,i}]$ contains at least one local extremum of $P$, so contains exactly one such extremum because $P$, having degree $d$, has at most $d-1$ such extrema. Suppose that $i\leqslant d-1$ and that $P(m)=p_{i+1}>p_i$ for some $m\in\{0,\ldots,d^2-d\}$. Since $P$ has positive leading coefficient,

$$m\in(a_{d,i},\infty)\cup(a_{d-2,i},a_{d-1,i})\cup\cdots\cup(a_{i,1},a_{2,i})$$

if $d$ is odd or

$$m\in(a_{d,i},\infty)\cup(a_{d-2,i},a_{d-1,i})\cup\cdots\cup(-\infty,a_{1,i})$$

if $d$ is even.

Suppose that $a_{j,i}<m<a_{j+1,i}$, for some $j\in\{1,\ldots,d-1\}$. If $a_{j,i}+1<m<a_{j+1,i}-1$, then, because $I_j$ contains exactly one local extremum (which is a maximum),

Either $p_{i+1}=P(m)>P(a_{j,i}+1)$ or $p_{i+1}=P(m)>P(a_{j+1,i}-1)$. Since $P(a_{j,i}+1)>P(a_{j,i})=p_i$ and $P(a_{j,i}-1)>P(a_{j+1,i})=p_i$, this contradicts the requirement that $P(a_{j,i}+1),P(a_{j+1,i}-1)\in\{p_1,\ldots,p_d\}$. Hence $m=a_{j,i}+1$ or $m=a_{j,i}-1$. Similarly, if $m>a_{d,i}$, then $m=a_{d,i}+1$, but if $m<a_{i,1}$ (which may arise when $d$ is even), then $m=a_{i,1}-1$. This shows that $m$ belongs to this list:

$$a_{d,i}+1,a_{d-1,i}-1,\ldots,a_{2,i}+(-1)^d,a_{1,i}-(-1)^d.$$

This list contains at most $d$ different integers. It follows in particular that, if $n_{i+1}>d-2$, then either

$$P(a_{d,i}+1)=p_{i+1}=P(a_{d-1,i}-1)$$

or

$$P(a_{2,i}+(-1)^d)=p_{i+1}=P(a_{1,i}-(-1)^d)$$

with, additionally, $a_{2,i}+(-1)^d\ne a_{1,i}-(-1)^d$.

We have

$$|P(a_{1,i}\pm1)-p_i|=1\cdot|a_{1,i}\pm1-a_{2,i}|\cdot\prod_{j=3}^{d}|a_{1,i}\pm1-a_{j,i}|$$

and

$$|P(a_{2,i}\mp1)-p_i|=|a_{2,i}\mp1-a_{1,i}|\cdot1\cdot\prod_{j=3}^{d}|a_{2,i}\mp1-a_{j,i}|.$$

As $a_{1,i}<a_{2,i}<a_{3,i}<\ldots<a_{d,i}$ we have $|a_{1,i}\pm 1-a_{j,i}|\geq |a_{2,i}\mp 1-a_{j,i}|$ with equality possible only if $a_{1,i}+1=a_{2,i}-1$. We also have $|a_{1,i}\pm 1-a_{2,i}|=|a_{2,i}\mp 1-a_{1,i}|$, which can be zero only if $a_{1,i}+1=a_{2,i}-1$. We conclude that $|P(a_{1,i}\pm 1)-p_i|>|P(a_{2,i}\mp 1)-p_i|$ or $a_{1,i}+1=a_{2,i}-1$.

Looking at the other end of the list of $(a_{j,i})$ as $j$ varies, we have

$$|P(a_{d-1,i}-1)-p_i|=1\cdot |a_{d-1,i}-1-a_{d,i}|\cdot \prod_{j=1}^{d-2}|a_{d-1,i}-1-a_{j,i}|$$

and

$$|P(a_{d,i}+1)-p_i|=|a_{d,i}+1-a_{d-1,i}|\cdot 1\cdot \prod_{j=1}^{d-2}|a_{d,i}+1-a_{j,i}|.$$

In these two formulas the shared factor outside the product is at least $2$ and so is not $0$. Now look at the factors behind the product symbols. As $a_{1,i}<a_{2,i}<a_{3,i}<\ldots<a_{d,i}$, for $j\leq d-2$ we have $|a_{d,i}+1-a_{j,i}|>|a_{d-1,i}-1-a_{j,i}|$. We conclude that $|P(a_{d,i}+1)-p_i|>|P(a_{d-1,i}-1)-p_i|$. Claim $1$ is proved.

For each $i\in\{1,\ldots,d-1\}$, there are three possibilities:

* $n_i,n_{i+1}\leq d-1$
* $n_i=d$ and $n_{i+1}\leq d-2$
* $n_{i+1}=d$ and $n_i\leq d-2$.

In all three cases, $n_i+n_{i+1}\leq 2(d-1)$. If $n$ is even, this leads to the contradiction

$$d^2-d+1=(n_1+n_2)+\cdots+(n_{d-1}+n_d)\leq (d/2)[2(d-1)]=d^2-d.$$

This is an important staging point in the argument because we have eliminated the possibility of a polynomial of even degree $d$ satisfying the conditions of the problem if $d\geq 4$.

From now on we assume that $d\geq 5$ is odd, and

$$d^2-d+1=(n_1+n_2)+\cdots+(n_{d-2}+n_{d-1})+n_d\leq [(d-1)/2][2(d-1)]+d=d^2-d+1.$$

Equality must therefore hold throughout. Since the sum can also be grouped as

$$n_1+(n_2+n_3)+\cdots+(n_{d-1}+n_d),$$

this requires $n_1=n_d=d$, $n_i+n_{i+1}=2(d-1)$ for $i=1,2,\ldots,d-1$ i.e. $n_i=d$ for odd $i$ and $n_i=d-2$ for even $i$.

We are interested in the degree of $P$ being $d\geq 5$ and odd, and showing that no polynomial $P$ satisfying the conditions of the problem can exist. There are $d-1\geq 4$ extremal points points which alternate between local maxima and minima (in that order) as you read from left to right (we normalize so that $P$ is monic). For any $p_i$ with $i$ odd, the line $y=p_i$ (with $i$ odd) crosses the graph of $P$ in $d$ places with $x$-coordinates in the real closed interval $[0,d^2-d]$ at points $(z,p_i)$ so each $z$ must be an integer. Suppose that $J$ is a real interval on the $x$-axis ending at adjacent local extrema. The function defined by $P$ is monotonic on each $J$. The line $y=p_i$ ($i$ odd) meets the graph at most once on $J$. Therefore it meets the graph of $P$ exactly once in the interior of each $J$ (there are $d-2$ such intervals) and at the only two possible places outside the union of these intervals.

Now consider $p_j$ when $j$ is even (so $n_j=d-2$). These $d-2$ intervals $J$ afford $d-2$ real values at which $P$ will take $p_j$ as a value where $j$ is fixed and even. The question is, are the corresponding arguments integers? The proof of Claim $1$ tells us that in the middle of the run $\{0,1,\ldots,d^2-d+1\}$ all is well: the polynomial is assuming the value $p_j$ at an integer where the polynomial assumes the values $p_{j-1}$ and $p_{j+1}$ at adjacent integers in some order. The problem is at the ends of the run where $|P(a_{1,i}+1)-p_i|>|P(a_{2,i}-1)-p_i|$ and $|P(a_{d,i}+1)-p_i|>|P(a_{d-1,i}-1)-p_i|$. When $j$ is even, two of the roots of $P(x)-p_j$ are not integers, and we now know approximately where this trouble is happening (at the ends).

At this point we could finish if $d\geq 7$, because the run of regular behaviour in the middle is sufficiently long that we could obtain a contradiction. However we have to work a little harder to include the case $d=5$. We now show that the run of regular behaviour is slightly longer than we have currently established. We do this using Claim $2$.

**Claim 2.** If $d$ is odd, and $n_i=d$, $n_{i\pm1}=d-2$ for some $i$, then $P$ attains $p_{i\pm1}$ precisely at the $d-2$ integers

$$a_{2,i}-1,a_{3,i}+1,\cdots,a_{d-2,i}-1,a_{d-1,i}+1.$$

*Proof.* Suppose (for contradiction) $a_{1,i}+1\ne a_{2,i}-1$ and $P(a_{1,i}+1)=p_{i+1}$. Now $a_{1,i}<a_{2,i}$ so either $a_{1,i}+1<a_{2,i}-1$ or $a_{1,i}=a_{2,i}-1$. In the latter case, $P(a_{1,i}+1)=P(a_{2,i})=p_i$, a contradiction. In the former case, the proof of Claim $1$ shows that

$$|P(a_{2,i}-1)-p_i|<|P(a_{1,i}+1)-p_i|=|p_{i+1}-p_i|=p_{i+1}-p_i$$

so $P(a_{2,i}-1)<p_{i+1}$. The polynomial is decreasing on the interval $(a_{2,d},a_{2,1})$ so $p_i<P(a_{2,i}-1)<p_{i+1}$ which is absurd because $P(a_{2,i}-1)=p_j$ for some $j$. Therefore $P(a_{2,i}-1)=p_{i+1}$ for all odd $i$. A similar argument shows that $P(a_{d-1,i}+1)=p_{i+1}$ so Claim $2$ is established.

Now we have n sequence of alternating falling then rising then falling etc. full runs starting at $(a_{2,d},p_d)$ and ending at $(a_{d-1,1},p_1)$ so the initial run of $3d+1$ terms of this run of values is

$$p_d,p_{d-1},\cdots p_1,p_1,p_2,\ldots,p_d,p_d,p_{d-1},\cdots p_1,p_1 \tag{*}$$

which starts at $(a_{2,d},p_d)$ and ends at $(a_{4,1}+1,p_1)$ which is fine because $4\leq d-1$.

There are now various ways we can finish.

(a) Consider the run of length $2d$ consecutive values

$$p_d,p_{d-1},\cdots p_1,p_1,p_2,\ldots,p_d.$$

The first $d+1$ points determine $P(x)$. The last $d+1$ values also determine $P$ but the values are in the reverse order, so $P(X)=P(c-X)$ for some constant $c$. However, the coefficients of $X^d$ are have opposite signs ($d$ is odd) so this is absurd.

(b) The idea in (a) can be expressed in terms of Lagrange interpolation to obtain essentially the same contradiction. Construct $P$ in two ways using Lagrange interpolation on both the first $d+1$ and the last $d+1$ points. The symmetry in the data forces the graph of $P$ to have a vertical axis of symmetry. This is absurd because the degree of $P$ is odd.

(c) The initial fragment length $3d+1$ mentioned above at $(*)$ includes two identical runs of values of $P$ (in the same order) of length $d+1$. The polynomial $P$ is determined by each of them and so $P(X)=P(X+c)$ for some constant $c$ and so the polynomial defines a bounded function which is absurd.
