# <lo-sample/> WW.EGMO.2012.1

Let $ABC$ be a triangle with circumcentre $O$. The points $D$, $E$ and $F$ lie in the interiors of the sides $BC$, $CA$ and $AB$ respectively, such that $DE$ is perpendicular to $CO$ and $DF$ is perpendicular to $BO$. (By *interior* we mean, for example, that the point $D$ lies on the line $BC$ and $D$ is between $B$ and $C$ on that line.)

Let $K$ be the circumcentre of triangle $AFE$. Prove that the lines $DK$ and $BC$ are perpendicular.

<small>

* domain:Geom
* source:Merlijn Staps, Netherlands
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Solution 1 (submitter).*

**Common Preamble**

![](WW.EGMO.2012.1A.png)

**Solution.** Let $\ell_C$ be the tangent at $C$ to the circumcircle of $\triangle ABC$. As $CO\perp\ell_C$, the lines $DE$ and $\ell_C$ are parallel. Now we find that

$$\angle CDE=\angle(BC,\ell_C)=\angle BAC,$$

hence the quadrilateral $BDEA$ is cyclic. Analogously, we find that the quadrilateral $CDFA$ is cyclic. As we now have $\angle CDE=\angle A=\angle FDB$, we conclude that the line $BC$ is the external angle bisector of $\angle EDF$. Furthermore, $\angle EDF=180^\circ-2\angle A$. Since $K$ is the circumcentre of $\triangle AEF$, $\angle FKE=2\angle FAE=2\angle A$. So $\angle FKE+\angle EDF=180^\circ$, hence $K$ lies on the circumcircle of $\triangle DEF$. As $|KE|=|KF|$, we have that $K$ is the midpoint of the arc $EF$ of this circumcircle. It is well known that this point lies on the internal angle bisector of $\angle EDF$. We conclude that $DK$ is the internal angle bisector of $\angle EDF$. Together with the fact that $BC$ is the external angle bisector of $\angle EDF$, this yields that $DK\perp BC$, as desired.


## Solution-2

*Solution 2 (submitter).*

**Common Preamble**

![](WW.EGMO.2012.1A.png)

**Solution.** As in the previous solution, we show that the quadrilaterals $BDEA$ and $CDFA$ are both cyclic. Denote by $M$ and $L$ respectively the circumcentres of these quadrilaterals. We will show that the quadrilateral $KLOM$ is a parallelogram. The lines $KL$ and $MO$ are the perpendicular bisectors of the line segments $AF$ and $AB$, respectively. Hence both $KL$ and $MO$ are perpendicular to $AB$, which yields $KL\parallel MO$. In the same way we can show that the lines $KM$ and $LO$ are both perpendicular to $AC$ and hence parallel as well. We conclude that $KLOM$ is indeed a parallelogram. Now, let $K'$, $L'$, $O'$ and $M'$ be the respective projections of $K$, $L$, $O$ and $M$ to $BC$. We have to show that $K'=D$. As $L$ lies on the perpendicular bisector of $CD$, we have that $L'$ is the midpoint of $CD$. Similarly, $M'$ is the midpoint of $BD$ and $O'$ is the midpoint of $BC$. Now we are going to use directed lengths. Since $KLOM$ is a parallelogram, $M'K'=O'L'$. As

$$O'L'=O'C-L'C=\tfrac12\cdot(BC-DC)=\tfrac12\cdot BD=M'D,$$

we find that $M'K'=M'D$, hence $K'=D$, as desired.


## Solution-3

*Solution 3 (submitter).*

**Common Preamble**

![](WW.EGMO.2012.1A.png)

**Solution.** Denote by $\ell_A$, $\ell_B$ and $\ell_C$ the tangents at $A$, $B$ and $C$ to the circumcircle of $\triangle ABC$. Let $A'$ be the point of intersection of $\ell_B$ and $\ell_C$ and define $B'$ and $C'$ analogously. As in the first solution, we find that $DE \parallel \ell_C$ and $DF \parallel \ell_B$. Now, let $Q$ be the point of intersection of $DE$ and $\ell_A$ and let $R$ be the point of intersection of $DF$ and $\ell_A$. We easily find $\triangle AQE \sim \triangle AB'C$. As $|B'A| = |B'C|$, we must have $|QA| = |QE|$, hence $\triangle AQE$ is isosceles. Therefore the perpendicular bisector of $AE$ is the internal angle bisector of $\angle EQA = \angle DQR$. Analogously, the perpendicular bisector of $AF$ is the internal angle bisector of $\angle DRQ$. We conclude that $K$ is the incentre of $\triangle DQR$, thus $DK$ is the angle bisector of $\angle QDR$. Because the sides of the triangles $\triangle QDR$ and $\triangle B'A'C'$ are pairwise parallel, the angle bisector $DK$ of $\angle QDR$ is parallel to the angle bisector of $\angle B'A'C'$. Finally, as the angle bisector of $\angle B'A'C'$ is easily seen to be perpendicular to $BC$ (as it is the perpendicular bisector of this segment), we find that $DK \perp BC$, as desired.

### Remark (submitter)

The fact that the quadrilateral $BDEA$ is cyclic (which is an essential part of the first two solutions) can be proven in various ways. Another possibility is as follows. Let $P$ be the midpoint of $BC$. Then, as $\angle CPO = 90^\circ$, we have $\angle POC = 90^\circ - \angle OCP$. Let $X$ be the point of intersection of $DE$ and $CO$, then we have that $\angle CDE = \angle CDX = 90^\circ - \angle XCD = 90^\circ - \angle OCP$. Hence $\angle CDE = \angle POC = \frac12 \angle BOC = \angle BAC$. From this we can conclude that $BDEA$ is cyclic.


## Solution-4

*Solution 4 (PSC).*

**Common Preamble**

![](WW.EGMO.2012.1A.png)

**Solution.** This is a simplified variant of Solution 1. $\angle COB = 2\angle A$ (angle at centre of circle $ABC$) and $OB = OC$ so $\angle OBC = \angle BCO = 90^\circ - \angle A$. Likewise $\angle EKF = 2\angle A$ and $\angle KFE = \angle FEK = 90^\circ - \angle A$. Now because $DE \perp CO$, $\angle EDC = 90^\circ - \angle DCO = 90^\circ - \angle BCO = \angle A$ and similarly $\angle BDF = \angle A$, so $\angle FDE = 180^\circ - 2\angle A$. So quadrilateral $KFDE$ is cyclic (opposite angles), so (same segment) $\angle KDE = \angle KFE = 90^\circ - \angle A$, so $\angle KDC = 90^\circ$ and $DK$ is perpendicular to $BC$.



# <lo-sample/> WW.EGMO.2012.2

Let $n$ be a positive integer. Find the greatest possible integer $m$, in terms of $n$, with the following property: a table with $m$ rows and $n$ columns can be filled with real numbers in such a manner that for any two different rows $[a_1,a_2,\ldots,a_n]$ and $[b_1,b_2,\ldots,b_n]$ the following holds:

$$\max(|a_1-b_1|,|a_2-b_2|,\ldots,|a_n-b_n|)=1.$$

<small>

* domain:Comb
* source:Tomasz Kobos, Poland
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$2^n$

</small>

## Solution-1

*Solution 1 (submitter).*

The largest possible $m$ is equal to $2^n$.

In order to see that the value $2^n$ can be indeed achieved, consider all binary vectors of length $n$ as rows of the table. We now proceed with proving that this is the maximum value.

Let $[a_k^i]$ be a feasible table, where $i=1,\ldots,m$ and $k=1,\ldots,n$. Let us define undirected graphs $G_1,G_2,\ldots,G_n$, each with vertex set $\{1,2,\ldots,m\}$, where $ij\in E(G_k)$ if and only if $|a_k^i-a_k^j|=1$ (by $E(G_k)$ we denote the edge set of the graph $G_k$). Observe the following two properties.

(1) Each graph $G_k$ is bipartite. Indeed, if it contained a cycle of odd length, then the sum of $\pm 1$ along this cycle would need to be equal to $0$, which contradicts the length of the cycle being odd.

(2) For every $i\ne j$, $ij\in E(G_k)$ for some $k$. This follows directly from the problem statement.

For every graph $G_k$ fix some bipartition $(A_k,B_k)$ of $\{1,2,\ldots,m\}$, i.e., a partition of $\{1,2,\ldots,m\}$ into two disjoint sets $A_k$, $B_k$ such that the edges of $G_k$ traverse only between $A_k$ and $B_k$. If $m>2^n$, then there are two distinct indices $i$, $j$ such that they belong to exactly the same parts $A_k$, $B_k$, that is, $i\in A_k$ if and only if $j\in A_k$ for all $k=1,2,\ldots,n$. However, this means that the edge $ij$ cannot be present in any of the graphs $G_1,G_2,\ldots,G_n$, which contradicts (2). Therefore, $m\leq 2^n$.


## Solution-2

*Solution 2 (PSC).*

In any table with the given property, the least and greatest values in a column cannot differ by more than $1$. Thus, if each value that is neither least nor greatest in its column is changed to be equal to either the least or the greatest value in its column (arbitrarily), this does not affect any $|a_i-b_i|=1$, nor does it increase any difference above $1$, so the table still has that given property. But after such a change, for any choice of what the least and greatest values in each column are, there are only two possible choices for each entry in the table (either the least or the greatest value in its column); that is, only $2^n$ possible distinct rows, and the given property implies that all rows must be distinct. As in the previous solution, we see that this number can be achieved.


## Solution-3

*Solution 3 (Coordinators).*

We prove by induction on $n$ that $m \leq 2^n$.

First suppose $n = 1$. If real numbers $x$ and $y$ have $|x-y| = 1$ then $\lfloor x\rfloor$ and $\lfloor y\rfloor$ have opposite parities and hence it is impossible to find three real numbers with all differences $1$. Thus $m \leq 2$.

Suppose instead $n > 1$. Let $a$ be the smallest number appearing in the first column of the table; then every entry in the first column of the table lies in the interval $[a,a+1]$. Let $A$ be the collection of rows with first entry $a$ and $B$ be the collection of rows with first entry in $(a,a+1]$. No two rows in $A$ differ by $1$ in their first entries, so if we list the rows in $A$ and delete their first entries we obtain a table satisfying the conditions of the problem with $n$ replaced by $n-1$; thus, by the induction hypothesis, there are at most $2^{n-1}$ rows in $A$. Similarly, there are at most $2^{n-1}$ rows in $B$. Hence $m \leq 2^{n-1}+2^{n-1}=2^n$. As before, this number can be achieved.


## Solution-4

*Solution 4 (Coordinators).*

Consider the rows of the table as points of $\mathbb{R}^n$. As the values in each column differ by at most $1$, these points must lie in some $n$-dimensional unit cube $C$. Consider the unit cubes centred on each of the $m$ points. The conditions of the problem imply that the interiors of these unit cubes are pairwise disjoint. But now $C$ has volume $1$, and each of these cubes intersects $C$ in volume at least $2^{-n}$: indeed, if the unit cube centred on a point of $C$ is divided into $2^n$ cubes of equal size then one of these cubes must lie entirely within $C$. Hence $m \leq 2^n$. As before, this number can be achieved.


## Solution-5

*Solution 5 (Coordinators).*

Again consider the rows of the table as points of $\mathbb{R}^n$. The conditions of the problem imply that these points must all lie in some $n$-dimensional unit cube $C$, but no two of the points lie in any smaller cube. Thus if $C$ is divided into $2^n$ equally-sized subcubes, each of these subcubes contains at most one row of the table, giving $m \leq 2^n$. As before, this number can be achieved.



# <lo-sample/> WW.EGMO.2012.3

Find all functions $f:\mathbb{R}\to\mathbb{R}$ such that

$$f\bigl(yf(x+y)+f(x)\bigr)=4x+2yf(x+y)$$

for all $x,y\in\mathbb{R}$.

<small>

* domain:Alg
* source:Birgit van Dalen, Netherlands
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=2x$

</small>

## Solution-1

*Solution 1 (submitter).*

Setting $y=0$ yields

$$f(f(x))=4x, \tag{1}$$

from which we derive that $f$ is a bijective function. Also, we find that

$$f(0)=f(4\cdot 0)=f(f(f(0)))=4f(0),$$

hence $f(0)=0$. Now set $x=0$ and $y=1$ in the given equation and use $(1)$ again:

$$4=f(f(1))=2f(1),$$

so $f(1)=2$ and therefore also $f(2)=f(f(1))=4$. Finally substitute $y=1-x$ in the equation:

$$f(2(1-x)+f(x))=4x+4(1-x)=4=f(2)\quad\text{for all }x\in\mathbb{R}.$$

As $f$ is injective, from this it follows that $f(x)=2-2(1-x)=2x$. It is easy to see that this function satisfies the original equation. Hence the only solution is the function defined by $f(x)=2x$ for all $x\in\mathbb{R}$.


## Solution-2

*Solution 2 (Coordinators).*

Setting $y=0$ in the equation we see

$$f(f(x))=4x$$

so $f$ is a bijection. Let $\kappa=f^{-1}(2)$ and set $x+y=\kappa$ in the original equation to see

$$f(2\kappa-2x+f(x))=4\kappa.$$

As the right hand side is independent of $x$ and $f$ is injective, $2\kappa-2x+f(x)$ is constant, i.e. $f(x)=2x+\alpha$.

Substituting this into the original equation, we see that $2x+\alpha$ is a solution to the original equation if and only if $4(y^2+xy+x)+(3+2y)\alpha=4(y^2+xy+x)+2y\alpha$ for all $x$, $y$, i.e. if and only if $\alpha=0$. Thus the unique solution to the equation is $f(x)=2x$.



# <lo-sample/> WW.EGMO.2012.4

A set $A$ of integers is called *sum-full* if $A\subseteq A+A$, i.e. each element $a\in A$ is the sum of some pair of (not necessarily different) elements $b,c\in A$. A set $A$ of integers is said to be *zero-sum-free* if $0$ is the only integer that cannot be expressed as the sum of the elements of a finite nonempty subset of $A$.

Does there exist a sum-full zero-sum-free set of integers?

<small>

* domain:NT
* source:Dan Schwarz, Romania
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:Yes.

</small>

### Remark

The original formulation of this problem had a weaker definition of *zero-sum-free* that did not require all nonzero integers to be sums of finite nonempty subsets of $A$.

## Solution-1

*Solution (submitter, adapted).*

The set $A=\{F_{2n}:n=1,2,\ldots\}\cup\{-F_{2n+1}:n=1,2,\ldots\}$, where $F_k$ is the $k^{\text{th}}$ Fibonacci number ($F_1=1$, $F_2=1$, $F_{k+2}=F_{k+1}+F_k$ for $k\geq 1$) qualifies for an example. We then have $F_{2n}=F_{2n+2}+(-F_{2n+1})$ and $-F_{2n+1}=(-F_{2n+3})+F_{2n+2}$ for all $n\geq 1$, so $A$ is sum-full (and even with unique representations). On the other hand, we can never have

$$0=\sum_{i=1}^{s}F_{2n_i}-\sum_{j=1}^{t}F_{2n_j+1},$$

owing to the fact that Zeckendorf representations are known to be unique.

It remains to be shown that all nonzero values can be represented as sums of distinct numbers $1$, $-2$, $3$, $-5$, $8$, $-13$, $21$, $\ldots$. This may be done using a greedy algorithm: when representing $n$, the number largest in magnitude that is used is the element $m=\pm F_k$ of $A$ that is closest to $0$ subject to having the same sign as $n$ and $|m|\geq |n|$. That this algorithm terminates without using any member of $A$ twice is a straightforward induction on $k$; the base case is $k=2$ ($m=1$) and the induction hypothesis is that for all $n$ for which the above algorithm starts with $\pm F_\ell$ with $\ell\leq k$, it terminates without having used any member of $A$ twice and without having used any $\pm F_j$ with $j>\ell$.

### Remark (James Aaronson and Adam P Goucher)

Let $n$ be a positive integer, and write $u=2^n$; we claim that the set

$$\{1,2,4,\ldots,2^{n-1},-u,u+1,-(2u+1),3u+2,-(5u+3),8u+5,\ldots\}$$

is a sum-full zero-sum-free set. The proof is similar to that used for the standard examples.



# <lo-sample/> WW.EGMO.2012.5

The numbers $p$ and $q$ are prime and satisfy

$$\frac{p}{p+1}+\frac{q+1}{q}=\frac{2n}{n+2}$$

for some positive integer $n$. Find all possible values of $q-p$.

<small>

* domain:NT
* source:Pierre Haas, Luxembourg
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$2$, $3$ and $5$

</small>

## Solution-1

*Solution 1 (submitter).*

Rearranging the equation, $2qn(p+1)=(n+2)(2pq+p+q+1)$. The left hand side is even, so either $n+2$ or $p+q+1$ is even, so either $p=2$ or $q=2$ since $p$ and $q$ are prime, or $n$ is even.

If $p=2$, $6qn=(n+2)(5q+3)$, so $(q-3)(n-10)=36$. Considering the divisors of $36$ for which $q$ is prime, we find the possible solutions $(p,q,n)$ in this case are $(2,5,28)$ and $(2,7,19)$ (both of which satisfy the equation).

If $q=2$, $4n(p+1)=(n+2)(5p+3)$, so $n=pn+10p+6$, a contradiction since $n<pn$, so there is no solution with $q=2$.

Finally, suppose that $n=2k$ is even. We may suppose also that $p$ and $q$ are odd primes. The equation becomes $2kq(p+1)=(k+1)(2pq+p+q+1)$. The left hand side is even and $2pq+p+q+1$ is odd, so $k+1$ is even, so $k=2\ell+1$ is odd. We now have

$$q(p+1)(2\ell+1)=(\ell+1)(2pq+p+q+1)$$

or equivalently

$$\ell q(p+1)=(\ell+1)(pq+p+1).$$

Note that $q\mid pq+p+1$ if and only if $q\mid p+1$. Furthermore, because $(p,p+1)=1$ and $q$ is prime, $(p+1,pq+p+1)=(p+1,pq)=(p+1,q)>1$ if and only if $q\mid p+1$.

Since $(\ell,\ell+1)$, we see that, if $q\nmid p+1$, then $\ell=pq+p+1$ and $\ell+1=q(p+1)$, so $q=p+2$ (and $(p,p+2,2(2p^2+6p+3))$ satisfies the original equation). In the contrary case, suppose $p+1=rq$, so $\ell(p+1)=(\ell+1)(p+r)$, a contradiction since $\ell<\ell+1$ and $p+1\leq p+r$.

Thus the possible values of $q-p$ are $2$, $3$ and $5$.


## Solution-2

*Solution 2 (PSC).*

Subtracting $2$ and multiplying by $-1$, the condition is equivalent to

$$\frac{1}{p+1}-\frac{1}{q}=\frac{4}{n+2}.$$

Thus $q>p+1$. Rearranging,

$$q-p-1=\frac{4(p+1)q}{n+2}.$$

The expression on the right is a positive integer, and $q$ must cancel into $n+2$ else $q$ would divide $p+1<q$. Let $(n+2)/q=u$ a positive integer.

Now

$$q-p-1=\frac{4(p+1)}{u}$$

so

$$uq-u(p+1)=4(p+1)$$

so $p+1$ divides $uq$. However, $q$ is prime and $p+1<q$, therefore $p+1$ divides $u$. Let $v$ be the integer $u/(p+1)$. Now

$$q-p=1+\frac{4}{v}\in\{2,3,5\}.$$

All three cases can occur, where $(p,q,n)$ is $(3,5,78)$, $(2,5,28)$ or $(2,7,19)$. Note that all pairs of twin primes $q=p+2$ yield solutions $(p,p+2,2(2p^2+6p+3))$.


## Solution-3

*Solution 3 (Coordinators).*

Subtract $2$ from both sides to get

$$\frac{1}{p+1}-\frac{1}{q}=\frac{4}{n+2}.$$

From this, since $n$ is positive, we have that $q>p+1$. Therefore $q$ and $p+1$ are coprime, since $q$ is prime.

Group the terms on the LHS to get

$$\frac{q-p-1}{q(p+1)}=\frac{4}{n+2}.$$

Now $(q,q-p-1)=(q,p+1)=1$ and $(p+1,q-p-1)=(p+1,q)=1$ so the fraction on the left is in lowest terms. Therefore the numerator must divide the numerator on the right, which is $4$. Since $q-p-1$ is positive, it must be $1$, $2$ or $4$, so that $q-p$ must be $2$, $3$ or $5$. All of these can be attained, by $(p,q,n)=(3,5,78)$, $(2,5,28)$ and $(2,7,19)$ respectively.



# <lo-sample/> WW.EGMO.2012.6

There are infinitely many people registered on the social network *Mugbook*. Some pairs of (different) users are registered as *friends*, but each person has only finitely many friends. Every user has at least one friend. (*Friendship is symmetric; that is, if $A$ is a friend of $B$, then $B$ is a friend of $A$.*)

Each person is required to designate one of their friends as their *best friend*. If $A$ designates $B$ as her best friend, then (unfortunately) it does not follow that $B$ necessarily designates $A$ as her best friend. Someone designated as a best friend is called a $1$-*best friend*. More generally, if $n>1$ is a positive integer, then a user is an $n$-*best friend* provided that they have been designated the best friend of someone who is an $(n-1)$-*best friend*. Someone who is a $k$-*best friend* for every positive integer $k$ is called *popular*.

**(A)** Prove that every popular person is the best friend of a popular person.

**(B)** Show that if people can have infinitely many friends, then it is possible that a popular person is not the best friend of a popular person.

<small>

* domain:Comb
* source:Dan Schwarz, Romania
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_ProveExistence
* responseFormat:RSP_SolutionFull

</small>

### Remark

The original formulation of this problem was:

Given a function $f:X\to X$, let us use the notations $f^0(X):=X$, $f^{n+1}(X):=f(f^n(X))$ for $n\geq 0$, and also $f^\omega(X):=\bigcap_{n\geq 0}f^n(X)$. Let us now impose on $f$ that all its fibres $f^{-1}(y):=\{x\in X\mid f(x)=y\}$, for $y\in f(X)$, are **finite**. Prove that $f(f^\omega(X))=f^\omega(X)$.

## Solution-1

*Solution 1 (submitter, adapted).*

For any person $A$, let $f^0(x)=x$, let $f(A)$ be $A$’s best friend, and define $f^{k+1}(A)=f(f^k(A))$, so any person who is a $k$-best friend is $f^k(A)$ for some person $A$; clearly a $k$-best friend is also an $\ell$-best friend for all $\ell<k$. Let $X$ be a popular person. For each positive integer $k$, let $x_k$ be a person with $f^k(x_k)=X$. Because $X$ only has finitely many friends, infinitely many of the $f^{k-1}(x_k)$ (all of whom designated $X$ as best friend) must be the same person, who must be popular.

If people can have infinitely many friends, consider people $X_i$ for positive integers $i$ and $P_{i,j}$ for $i<j$ positive integers. $X_i$ designates $X_{i+1}$ as her best friend; $P_{i,i}$ designates $X_1$ as her best friend; $P_{i,j}$ designates $P_{i+1,j}$ as her best friend if $i<j$. Then all $X_i$ are popular, but $X_1$ is not the best friend of a popular person.


## Solution-2

*Solution 2 (submitter, adapted).*

For any set $S$ of people, let $f^{-1}(S)$ be the set of people who designated someone in $S$ as their best friend. Since each person has only finitely many friends, if $S$ is finite then $f^{-1}(S)$ is finite.

Let $X$ be a popular person and put $V_0=\{X\}$ and $V_k=f^{-1}(V_{k-1})$. All $V_i$ are finite and (since $X$ is popular) nonempty.

If any two sets $V_i$, $V_j$, with $0\leq i<j$ are not disjoint, define $f^i(x)$ for positive integers $i$ as in Solution $1$. It follows $\emptyset\ne f^i(V_i\cap V_j)\subseteq f^i(V_i)\cap f^i(V_j)\subseteq V_0\cap V_{j-i}$, thus $X\in V_{j-i}$. But this means that $f^{j-i}(X)=X$, therefore $f^{n(j-i)}(X)=X$. Furthermore, if $Y=f^{j-i-1}(X)$, then $f(Y)=X$ and $f^{n(j-i)}(Y)=Y$, so $X$ is the best friend of $Y$, who is popular.

If all sets $V_n$ are disjoint, by König’s infinity lemma there exists an infinite sequence of (distinct) $x_i$, $i\geq 0$, with $x_i\in V_i$ and $x_i=f(x_{i+1})$ for all $i$. Now $x_1$ is popular and her best friend is $x_0=X$.

If people can have infinitely many friends, proceed as in Solution $1$.



# <lo-sample/> WW.EGMO.2012.7

Let $ABC$ be an acute-angled triangle with circumcircle $\Gamma$ and orthocentre $H$. Let $K$ be a point of $\Gamma$ on the other side of $BC$ from $A$. Let $L$ be the reflection of $K$ in the line $AB$, and let $M$ be the reflection of $K$ in the line $BC$. Let $E$ be the second point of intersection of $\Gamma$ with the circumcircle of triangle $BLM$. Show that the lines $KH$, $EM$ and $BC$ are concurrent. (*The orthocentre of a triangle is the point on all three of its altitudes.*)

<small>

* domain:Geom
* source:Pierre Haas, Luxembourg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Solution 1 (submitter).*

Since the quadrilateral $BMEL$ is cyclic, we have $\angle BEM=\angle BLM$. By construction, $|BK|=|BL|=|BM|$, and so (using directed angles)

$$\begin{aligned}
\angle BLM &= 90^\circ-\tfrac12\angle MBL=90^\circ-(180^\circ-\tfrac12\angle LBK-\tfrac12\angle KBM)\\
&=(\tfrac12\angle LBK+\tfrac12\angle KBM)-90^\circ=(180^\circ-\angle B)-90^\circ=90^\circ-B.
\end{aligned}$$

We see also that $\angle BEM=\angle BAH$, and so the point $N$ of intersection of $EM$ and $AH$ lies on $\Gamma$.

Let $X$ be the point of intersection of $KH$ and $BC$, and let $N'$ be the point of intersection of $MX$ and $AH$. Since $BC$ bisects the segment $KM$ by construction, the triangle $KXM$ is isosceles; as $AH\parallel MK$, $HXN'$ is isosceles. Since $AH\perp BC$, $N'$ is the reflection of $H$ in the line $BC$. It is well known that this reflection lies on $\Gamma$, and so $N'=N$. Thus $E$, $M$, $N$ and $M$, $X$, $N'$ all lie on the same line $MN$; that is, $EM$ passes through $X$.

![](WW.EGMO.2012.7A.png)

### Remark (submitter)

The condition that $K$ lies on the circumcircle of $ABC$ is not necessary; indeed, the solution above does not use it. However, together with the fact that the triangle $ABC$ is acute-angled, this condition implies that $M$ is in the interior of $\Gamma$, which is necessary to avoid dealing with different configurations including coincident points or the point of concurrence being at infinity.


## Solution-2

*Solution 2 (PSC).*

We work with directed angles. Let $HK$ meet $BC$ at $X$. Let $MX$ meet $AH$ at $H_A$ on $\Gamma$ (where $H_A$ is the reflection of $H$ in $BC$). Define $E'$ to be where $H_AM$ meets $\Gamma$ (again). Our task is to show that $\angle ME'B=\angle MLB$.

Observe that

$$\begin{aligned}
\angle ME'B &= \angle H_AAB &&\text{(angles in same segment)}\\
&=B^c
\end{aligned}$$

Now

$$\begin{aligned}
\angle MLB &= \angle HLB &&\text{(Simson line, doubled)}\\
&= \angle BKH_C &&\text{(reflecting in the line }AB\text{)}\\
&= \angle BCH_C &&\text{(angles in the same segment)}\\
&= B^c.
\end{aligned}$$



# <lo-sample/> WW.EGMO.2012.8

A *word* is a finite sequence of letters from some alphabet. A word is *repetitive* if it is a concatenation of at least two identical subwords (for example, *ababab* and *abcabc* are repetitive, but *ababa* and *aabb* are not). Prove that if a word has the property that swapping any two adjacent letters makes the word repetitive, then all its letters are identical. (Note that one may swap two adjacent identical letters, leaving a word unchanged.)

<small>

* domain:Comb
* source:Dan Schwarz, Romania
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Solution 1 (submitter).*

In this and the subsequent solutions we refer to a word with all letters identical as *constant*.

Let us consider a nonconstant word $W$, of length $|W|=w$, and reach a contradiction. Since the word $W$ must contain two distinct adjacent letters, be it $W=AabB$ with $a\ne b$, we may assume $B=cC$ to be non-empty, and so $W=AabcC$. By the proper transpositions we get the repetitive words $W'=AbacC=P^{w/p}$, of a period $P$ of length $p\mid w$, $1<p<w$, and $W''=AacbC=Q^{w/q}$, of a period $Q$ of length $q\mid w$, $1<q<w$. However, if a word $UV$ is repetitive, then the word $VU$ is also repetitive, of a same period length; therefore we can work in the sequel with the repetitive words $W'_0=CAbac$, of a period $P'$ of length $p$, and $W''_0=CAacb$, of a period $Q'$ of length $q$. **The main idea now is that the common prefix of two repetitive words cannot be too long.**

Now, if a word $a_1a_2\ldots a_w=T^{w/t}$ is repetitive, of a period $T$ of length $t\mid w$, $1\leq t<w$, then the word (and any subword of it) is $t$-periodic, i.e. $a_k=a_{k+t}$, for all $1\leq k\leq w-t$. Therefore the word $CA$ is both $p$-periodic and $q$-periodic.

We now use the following classical result:

**Wilf-Fine Theorem.** *Let $p,q$ be positive integers, and let $N$ be a word of length $n$, which is both $p$-periodic and $q$-periodic. If $n\geq p+q-\gcd(p,q)$ then the word $N$ is $\gcd(p,q)$-periodic (but this need not be the case if instead $n\leq p+q-\gcd(p,q)-1$).*

By this we need $|CA|\leq p+q-\gcd(p,q)-1\leq p+q-2$, hence $w\leq p+q+1$, otherwise $W'_0$ and $W''_0$ would be identical, absurd. Since $p\mid w$ and $1<p<w$, we have $2p\leq w\leq p+q+1$, and so $p\leq q+1$; similarly we have $q\leq p+1$.

If $p=q$, then $|CA|\leq p+p-\gcd(p,p)-1=p-1$, so $2p\leq w\leq p+2$, implying $p\leq 2$. But the three-letter suffix $acb$ is not periodic (not even for $c=a$ or $c=b$), thus must be contained in $Q'$, forcing $q\geq 3$, contradiction.

If $p\ne q$, then $\max(p,q)=\min(p,q)+1$, so $3\min(p,q)\leq w\leq 2\min(p,q)+2$, hence $\min(p,q)\leq 2$, forcing $\min(p,q)=2$ and $\max(p,q)=3$; by an above observation, we may even say $q=3$ and $p=2$, leading to $c=b$. It follows $6=3\min(p,q)\leq w\leq 2\min(p,q)+2=6$, forcing $w=6$. This leads to $CA=aba=abb$, contradiction.


## Solution-2

*Solution 2 (submitter).*

We will take over from the solution above, just before invoking the Wilf-Fine Theorem, by replacing it with a weaker lemma, also built upon a seminal result of combinatorics on words.

**Lemma.** *Let $p,q$ be positive integers, and let $N$ be a word of length $n$, which is both $p$-periodic and $q$-periodic. If $n\geq p+q$ then the word $N$ is $\gcd(p,q)$-periodic.*

**Proof.** Let us first prove that two not-null words $U$, $V$ commute, i.e. $UV=VU$, if and only if there exists a word $W$ with $|W|=\gcd(|U|,|V|)$, such that $U=W^{|U|/|W|}$, $V=W^{|V|/|W|}$. The “if” part being trivial, we will prove the “only if” part, by strong induction on $|U|+|V|$. Indeed, for the base step $|U|+|V|=2$ we have $|U|=|V|=1$, and so clearly we can take $W=U=V$. Now, for $|U|+|V|>2$, if $|U|=|V|$ it follows $U=V$, and so we can again take $W=U=V$. If not, assume without loss of generality $|U|<|V|$; then $V=UV'$, so $UUV'=UV'U$, whence $UV'=V'U$. Since $|V'|<|V|$, it follows $2\leq |U|+|V'|<|U|+|V|$, so by the induction hypothesis there exists a suitable word $W$ such that $U=W^{|U|/|W|}$, $V'=W^{|V'|/|W|}$, so $V=UV'=W^{|U|/|W|}W^{|V'|/|W|}=W^{(|U|+|V'|)/|W|}=W^{|V|/|W|}$.

Now, assuming without loss of generality $p\leq q$, $q=kp+r$, we have $N=QPS$, with $|Q|=q$, $|P|=p$. If $r=0$ all is clear; otherwise it follows we can write $P=UV$, $Q=V(UV)^k$, with $|V|=r$, whence $UV=VU$, implying $PQ=QP$, and so by the above result there will exist a word $W$ of length $\gcd(p,q)$ such that $P=W^{p/\gcd(p,q)}$, $Q=W^{q/\gcd(p,q)}$, therefore $N$ is $\gcd(p,q)$-periodic.

By this we need $|CA|\leq p+q-1$, hence $w\leq p+q+2$, otherwise by the previous lemma $W'_0$ and $W''_0$ would be identical, absurd. Since $p\mid w$ and $1<p<w$, we have $2p\leq w\leq p+q+2$, and so $p\leq q+2$; similarly we have $q\leq p+2$. That implies $\max(p,q)\leq \min(p,q)+2$. Now, from $k\max(p,q)=w\leq p+q+2\leq 2\max(p,q)+2$ we will have $(k-2)\max(p,q)\leq 2$; but $\max(p,q)\leq 2$ is impossible, since the three-letter suffix $acb$ is not periodic (not even for $c=a$ or $c=b$), thus must be contained in $Q'$, forcing $q\geq 3$. Therefore $k=2$, and so $w=2\max(p,q)$.

If $\max(p,q)=\min(p,q)$, then $w=2p=2q$, for a quick contradiction.

If $\max(p,q)=\min(p,q)+1$, it follows $3\min(p,q)\leq w=2\max(p,q)=2\min(p,q)+2$, hence $\min(p,q)\leq 2$, forcing $\min(p,q)=2$ and $\max(p,q)=3$; by an above observation, we may even say $q=3$ and $p=2$, leading to $c=b$. It follows $w=2\max(p,q)=6$, leading to $CA=aba=abb$, contradiction.

If $\max(p,q)=\min(p,q)+2$, it follows $3\min(p,q)\leq w=2\max(p,q)=2\min(p,q)+4$, hence $\min(p,q)\leq 4$. From $\min(p,q)\mid w=2\max(p,q)$ then follows either $\min(p,q)=2$ and $\max(p,q)=4$, thus $w=8$, clearly contradictory, or else $\min(p,q)=4$ and $\max(p,q)=6$, thus $w=12$, which also leads to contradiction, by just a little deeper analysis.


## Solution-3

*Solution 3 (PSC).*

We define the *distance* between two words of the same length to be the number of positions in which those two words have different letters. Any two words related by a transposition have distance $0$ or $2$; any two words related by a sequence of two transpositions have distance $0$, $2$, $3$ or $4$.

Say the *period* of a repetitive word is the least $k$ such that the word is the concatenation of two or more identical subwords of length $k$. We use the following lemma on distances between repetitive words.

**Lemma.** *Consider a pair of distinct, nonconstant repetitive words with periods $ga$ and $gb$, where $(a,b)=1$ and $a$, $b>1$, the first word is made up of $kb$ repetitions of the subword of length $ga$ and the second word is made up of $ka$ repetitions of the subword of length $gb$. These two words have distance at least $\max(ka,kb)$.*

**Proof.** We may assume $k=1$, since the distance between the words is $k$ times the distance between their initial subwords of length $gab$. Without loss of generality suppose $b>a$.

For each positive integer $m$, look at the subsequence in each word of letters in positions congruent to $m$ $(\bmod\ g)$. Those subsequences (of length $ab$) have periods dividing $a$ and $b$ respectively. If they are equal, then they are constant (since each letter is equal to those $a$ and $b$ before and after it, mod $ab$, and $(a,b)=1$). Because $a>1$, there is some $m$ for which the first subsequence is not constant, and so is unequal to the second subsequence. Restrict attention to those subsequences.

We now have two distinct repetitive words, one (nonconstant) made up of $b$ repetitions of a subword of length $a$ and one made up of $a$ repetitions of a subword of length $b$. Looking at the first of those words, for any $1\leq t\leq b$ consider the letters in positions $t$, $t+b$, $\ldots$, $t+(a-1)b$. These letters cover every position $(\bmod\ a)$; since the first word is not constant, the letters are not all equal, but the letters in the corresponding positions in the second word are all equal. At least one of these letters in the first word must change to make them all equal to those in the corresponding positions in the second word; repeating for each $t$, at least $b$ letters must change, so the words have distance at least $b$.

In the original problem, consider all the words (which we suppose to be repetitive) obtained by a transposition of two adjacent letters from the original nonconstant word; say that word has length $n$. Suppose those words include two distinct words with periods $n/a$ and $n/b$; those words have distance at most $4$. If $a>4$ or $b>4$, we have a contradiction unless $a\mid b$ or $b\mid a$. If $a>4$ is the greatest number of repetitions in any of the words ($n/a$ is the smallest period), then unless all the numbers of repetitions divide each other there must be words with $2$ or $4$ repetitions, words with $3$ repetitions and all larger numbers of repetitions must divide each other and be divisible by $6$.

We now divide into three cases: all the numbers of repetitions may divide either other; or there may be words with (multiples of) $2$, $3$ and $6$ repetitions; or all words may have at most $4$ repetitions, with at least one word having $3$ repetitions and at least one having $2$ or $4$ repetitions.

**Case 1.** Suppose all the numbers of repetitions divide each other. Let $k$ be the least number of repetitions. Consider the word as being divided into $k$ blocks, each of $\ell$ letters; any transposition of two adjacent letters leaves those blocks identical. If any two adjacent letters within a block are the same, then this means all the blocks are already identical; since the word is not constant, the letters in the first block are not all identical, so there are two distinct adjacent letters in the first block, and transposing them leaves it distinct from the other blocks, a contradiction. Otherwise, all pairs of adjacent letters within each block are distinct; transposing any adjacent pair within the first block leaves it identical to the second block. If the first block has more than two letters, this is impossible since transposing the first two letters has a different result from transposing the second two. So the blocks all have length $2$; similarly, there are just two blocks, the arrangement is $abba$ but transposing the adjacent letters $bb$ does not leave the word repetitive.

**Case 2.** Suppose some word resulting from a transposition is made of (a multiple of) $6$ repetitions, some of $3$ repetitions and some of $2$ repetitions (or $4$ repetitions, counted as $2$). Consider it as a sequence of $6$ blocks, each of length $\ell$. If the six blocks are already identical, then as the word is not constant, there are some two distinct adjacent letters within the first block; transposing them leaves a result where the blocks form a pattern $BAAAAA$, which cannot have two, three or six repetitions. So the six blocks are not already identical. If a transposition within a block results in them being identical, the blocks form a pattern (without loss of generality) $BAAAAA$, $ABAAAA$ or $AABAAA$. In any of these cases, apply the same transposition (that converts between $A$ and $B$) to an $A$ block adjacent to the $B$ block, and the result cannot have two, three or six repetitions. Finally, consider the case where some transposition between two adjacent blocks results in all six blocks being identical. The patterns are $BCAAAA$, $ABCAAA$ and $AABCAA$ (and considering the letters at the start and end of each block shows $B \ne C$). In all cases, transposing two adjacent distinct letters within an $A$ block produces a result that cannot have two, three or six repetitions.

**Case 3.** In the remaining case, all words have at most $4$ repetitions, at least one has $3$ repetitions and at least one has $2$ or $4$ repetitions. For the purposes of this case we will think of $4$-repetition words as being $2$-repetition words. The number of each letter is a multiple of $6$, so $n \geq 12$; consider the word as made of six blocks of length $\ell$.

If the word is already repetitive with $2$ repetitions, pattern $ABCABC$, any transposition between two distinct letters leaves it no longer repetitive with two repetitions, so it must instead have three repetitions after the transposition. If $AB$ is not all one letter, transposing two adjacent letters within $AB$ implies that $CA = BC$, so $A = B = C$, the word has pattern $AAAAAA$ but transposing within the initial $AA$ means it no longer has $3$ repetitions. This implies that $AB$ is all one letter, but similarly $BC$ must also be all one letter and so the word is constant, a contradiction.

If the word is already repetitive with $3$ repetitions, it has pattern $ABABAB$ and any transposition leaves it no longer having $3$ repetitions, so having $2$ repetitions instead. $ABA$ is not made all of one letter (since the word is not constant) and any transposition between two adjacent distinct letters therein turns it into $BAB$; such a transposition affects at most two of the blocks, so $A = B$, the word has pattern $AAAAAA$ and transposing two adjacent distinct letters within the first half cannot leave it with two repetitions.

So the word is not already repetitive, and so no two adjacent letters are the same; all transpositions give distinct strings. Consider transpositions of adjacent letters within the first four letters; three different words result, of which at most one is periodic with two repetitions (it must be made of two copies of the second half of the word) and at most one is periodic with three repetitions, a contradiction.
