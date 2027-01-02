# <lo-sample/> WW.IMOSHL.2019.A1

Let $\mathbb{Z}$ be the set of integers. Determine all functions $f:\mathbb{Z}\to\mathbb{Z}$ such that, for all integers $a$ and $b$,

$$f(2a)+2f(b)=f(f(a+b)). \tag{1}$$

<small>

* domain:Alg
* source:South Africa
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The solutions are $f(n)=0$ and $f(n)=2n+K$ for any constant $K\in\mathbb{Z}$.

</small>

Most solutions to this problem first prove that $f$ must be linear, before determining all linear functions satisfying $(1)$.

## Solution-1

**Answer:** The solutions are $f(n)=0$ and $f(n)=2n+K$ for any constant $K\in\mathbb{Z}$.

Substituting $a=0,b=n+1$ gives $f(f(n+1))=f(0)+2f(n+1)$. Substituting $a=1,b=n$ gives $f(f(n+1))=f(2)+2f(n)$.

In particular, $f(0)+2f(n+1)=f(2)+2f(n)$, and so $f(n+1)-f(n)=\frac12(f(2)-f(0))$. Thus $f(n+1)-f(n)$ must be constant. Since $f$ is defined only on $\mathbb{Z}$, this tells us that $f$ must be a linear function; write $f(n)=Mn+K$ for arbitrary constants $M$ and $K$, and we need only determine which choices of $M$ and $K$ work.

Now, $(1)$ becomes

$$2Ma+K+2(Mb+K)=M(M(a+b)+K)+K$$

which we may rearrange to form

$$(M-2)\bigl(M(a+b)+K\bigr)=0.$$

Thus, either $M=2$, or $M(a+b)+K=0$ for all values of $a+b$. In particular, the only possible solutions are $f(n)=0$ and $f(n)=2n+K$ for any constant $K\in\mathbb{Z}$, and these are easily seen to work.


## Solution-2

**Answer:** The solutions are $f(n)=0$ and $f(n)=2n+K$ for any constant $K\in\mathbb{Z}$.

Let $K=f(0)$.

First, put $a=0$ in $(1)$; this gives

$$f(f(b))=2f(b)+K \tag{2}$$

for all $b\in\mathbb{Z}$.

Now put $b=0$ in $(1)$; this gives

$$f(2a)+2K=f(f(a))=2f(a)+K,$$

where the second equality follows from $(2)$. Consequently,

$$f(2a)=2f(a)-K \tag{3}$$

for all $a\in\mathbb{Z}$.

Substituting $(2)$ and $(3)$ into $(1)$, we obtain

$$\begin{aligned}
f(2a)+2f(b)&=f(f(a+b))\\
2f(a)-K+2f(b)&=2f(a+b)+K\\
f(a)+f(b)&=f(a+b)+K.
\end{aligned}$$

Thus, if we set $g(n)=f(n)-K$ we see that $g$ satisfies the Cauchy equation $g(a+b)=g(a)+g(b)$. The solution to the Cauchy equation over $\mathbb{Z}$ is well-known; indeed, it may be proven by an easy induction that $g(n)=Mn$ for each $n\in\mathbb{Z}$, where $M=g(1)$ is a constant.

Therefore, $f(n)=Mn+K$, and we may proceed as in Solution 1.

### Comment 1

Instead of deriving $(3)$ by substituting $b=0$ into $(1)$, we could instead have observed that the right hand side of $(1)$ is symmetric in $a$ and $b$, and thus

$$f(2a)+2f(b)=f(2b)+2f(a).$$

Thus, $f(2a)-2f(a)=f(2b)-2f(b)$ for any $a,b\in\mathbb{Z}$, and in particular $f(2a)-2f(a)$ is constant. Setting $a=0$ shows that this constant is equal to $-K$, and so we obtain $(3)$.

### Comment 2

Some solutions initially prove that $f(f(n))$ is linear (sometimes via proving that $f(f(n))-3K$ satisfies the Cauchy equation). However, one can immediately prove that $f$ is linear by substituting something of the form $f(f(n))=M'n+K'$ into $(2)$.



# <lo-sample/> WW.IMOSHL.2019.A2

Let $u_1,u_2,\ldots,u_{2019}$ be real numbers satisfying

$$u_1+u_2+\cdots+u_{2019}=0 \quad \text{and} \quad u_1^2+u_2^2+\cdots+u_{2019}^2=1.$$

Let $a=\min(u_1,u_2,\ldots,u_{2019})$ and $b=\max(u_1,u_2,\ldots,u_{2019})$. Prove that

$$ab\leqslant-\frac{1}{2019}.$$

<small>

* domain:Alg
* source:Germany
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Notice first that $b>0$ and $a<0$. Indeed, since $\sum_{i=1}^{2019}u_i^2=1$, the variables $u_i$ cannot be all zero, and, since $\sum_{i=1}^{2019}u_i=0$, the nonzero elements cannot be all positive or all negative.

Let $P=\{i:u_i>0\}$ and $N=\{i:u_i\leqslant 0\}$ be the indices of positive and nonpositive elements in the sequence, and let $p=|P|$ and $n=|N|$ be the sizes of these sets; then $p+n=2019$. By the condition $\sum_{i=1}^{2019}u_i=0$ we have $0=\sum_{i=1}^{2019}u_i=\sum_{i\in P}u_i-\sum_{i\in N}|u_i|$, so

$$\sum_{i\in P}u_i=\sum_{i\in N}|u_i|. \tag{1}$$

After this preparation, estimate the sum of squares of the positive and nonpositive elements as follows:

$$\sum_{i\in P}u_i^2\leqslant\sum_{i\in P}bu_i=b\sum_{i\in P}u_i=b\sum_{i\in N}|u_i|\leqslant b\sum_{i\in N}|a|=-nab; \tag{2}$$

$$\sum_{i\in N}u_i^2\leqslant\sum_{i\in N}|a|\cdot|u_i|=|a|\sum_{i\in N}|u_i|=|a|\sum_{i\in P}u_i\leqslant|a|\sum_{i\in P}b=-pab. \tag{3}$$

The sum of these estimates is

$$1=\sum_{i=1}^{2019}u_i^2=\sum_{i\in P}u_i^2+\sum_{i\in N}u_i^2\leqslant-(p+n)ab=-2019ab;$$

that proves $ab\leqslant\frac{-1}{2019}$.

### Comment 1

After observing $\sum_{i\in P}u_i^2\leqslant b\sum_{i\in P}u_i$ and $\sum_{i\in N}u_i^2\leqslant|a|\sum_{i\in P}|u_i|$, instead of $(2,3)$ an alternative continuation is

$$|ab|\geqslant\frac{\sum_{i\in P}u_i^2}{\sum_{i\in P}u_i}\cdot\frac{\sum_{i\in N}u_i^2}{\sum_{i\in N}|u_i|}=\frac{\sum_{i\in P}u_i^2}{\left(\sum_{i\in P}u_i\right)^2}\sum_{i\in N}u_i^2\geqslant\frac1p\sum_{i\in N}u_i^2$$

(by the AM-QM or the Cauchy–Schwarz inequality) and similarly $|ab|\geqslant\frac1n\sum_{i\in P}u_i^2$.


## Solution-2

As in the previous solution we conclude that $a<0$ and $b>0$.

For every index $i$, the number $u_i$ is a convex combination of $a$ and $b$, so

$$u_i=x_i a+y_i b \quad \text{with some weights } 0\leqslant x_i,y_i\leqslant 1,\text{ with } x_i+y_i=1.$$

Let $X=\sum_{i=1}^{2019}x_i$ and $Y=\sum_{i=1}^{2019}y_i$. From $0=\sum_{i=1}^{2019}u_i=\sum_{i=1}^{2019}(x_i a+y_i b)=-|a|X+bY$, we get

$$|a|X=bY. \tag{4}$$

From $\sum_{i=1}^{2019}(x_i+y_i)=2019$ we have

$$X+Y=2019. \tag{5}$$

The system of linear equations $(4,5)$ has a unique solution:

$$X=\frac{2019b}{|a|+b},\quad Y=\frac{2019|a|}{|a|+b}.$$

Now apply the following estimate to every $u_i^2$ in their sum:

$$u_i^2=x_i^2a^2+2x_iy_iab+y_i^2b^2\leqslant x_i a^2+y_i b^2;$$

we obtain that

$$1=\sum_{i=1}^{2019}u_i^2\leqslant\sum_{i=1}^{2019}(x_i a^2+y_i b^2)=Xa^2+Yb^2=\frac{2019b}{|a|+b}|a|^2+\frac{2019|a|}{|a|+b}b^2=2019|a|b=-2019ab.$$

Hence, $ab\leqslant\frac{-1}{2019}$.

### Comment 2

The idea behind Solution 2 is the following thought. Suppose we fix $a<0$ and $b>0$, fix $\sum u_i=0$ and vary the $u_i$ to achieve the maximum value of $\sum u_i^2$. Considering varying any two of the $u_i$ while preserving their sum: the maximum value of $\sum u_i^2$ is achieved when those two are as far apart as possible, so all but at most one of the $u_i$ are equal to $a$ or $b$. Considering a weighted version of the problem, we see the maximum (with fractional numbers of $u_i$ having each value) is achieved when $\frac{2019b}{|a|+b}$ of them are $a$ and $\frac{2019|a|}{|a|+b}$ are $b$.

In fact, this happens in the solution: the number $u_i$ is replaced by $x_i$ copies of $a$ and $y_i$ copies of $b$.



# <lo-sample/> WW.IMOSHL.2019.A3

Let $n \geqslant 3$ be a positive integer and let $(a_1,a_2,\ldots,a_n)$ be a strictly increasing sequence of $n$ positive real numbers with sum equal to $2$. Let $X$ be a subset of $\{1,2,\ldots,n\}$ such that the value of

$$\left|1-\sum_{i\in X}a_i\right|$$

is minimised. Prove that there exists a strictly increasing sequence of $n$ positive real numbers $(b_1,b_2,\ldots,b_n)$ with sum equal to $2$ such that

$$\sum_{i\in X}b_i=1.$$

<small>

* domain:Alg
* source:New Zealand
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

The solutions below show various possible approaches to the problem. Solutions $1$ and $2$ perturb a few of the $a_i$ to form the $b_i$ (with scaling in the case of Solution $1$, without scaling in the case of Solution $2$). Solutions $3$ and $4$ look at properties of the index set $X$. Solution $3$ then perturbs many of the $a_i$ to form the $b_i$, together with scaling. Rather than using such perturbations, Solution $4$ constructs a sequence $(b_i)$ directly from the set $X$ with the required properties. Solution $4$ can be used to give a complete description of sets $X$ that are $(a_i)$-minimising for some $(a_i)$.

## Solution-1

**Common Preamble**

In all solutions, we say an index set $X$ is *$(a_i)$-minimising* if it has the property in the problem for the given sequence $(a_i)$. Write $X^c$ for the complement of $X$, and $[a,b]$ for the interval of integers $k$ such that $a\leqslant k\leqslant b$. Note that

$$\left|1-\sum_{i\in X}a_i\right|=\left|1-\sum_{i\in X^c}a_i\right|,$$

so we may exchange $X$ and $X^c$ where convenient. Let

$$\Delta=\sum_{i\in X^c}a_i-\sum_{i\in X}a_i$$

and note that $X$ is $(a_i)$-minimising if and only if it minimises $|\Delta|$, and that $\sum_{i\in X}a_i=1$ if and only if $\Delta=0$.

In some solutions, a scaling process is used. If we have a strictly increasing sequence of positive real numbers $c_i$ (typically obtained by perturbing the $a_i$ in some way) such that

$$\sum_{i\in X}c_i=\sum_{i\in X^c}c_i,$$

then we may put $b_i=2c_i/\sum_{j=1}^n c_j$. So it suffices to construct such a sequence without needing its sum to be $2$.

**Solution.** Without loss of generality, assume $\sum_{i\in X}a_i\leqslant 1$, and we may assume strict inequality as otherwise $b_i=a_i$ works. Also, $X$ clearly cannot be empty.

If $n\in X$, add $\Delta$ to $a_n$, producing a sequence of $c_i$ with $\sum_{i\in X}c_i=\sum_{i\in X^c}c_i$, and then scale as described above to make the sum equal to $2$. Otherwise, there is some $k$ with $k\in X$ and $k+1\in X^c$. Let $\delta=a_{k+1}-a_k$.

* If $\delta>\Delta$, add $\Delta$ to $a_k$ and then scale.
* If $\delta<\Delta$, then considering $X\cup\{k+1\}\setminus\{k\}$ contradicts $X$ being $(a_i)$-minimising.
* If $\delta=\Delta$, choose any $j\ne k,k+1$ (possible since $n\geqslant 3$), and any $\epsilon$ less than the least of $a_1$ and all the differences $a_{i+1}-a_i$. If $j\in X$ then add $\Delta-\epsilon$ to $a_k$ and $\epsilon$ to $a_j$, then scale; otherwise, add $\Delta$ to $a_k$ and $\epsilon/2$ to $a_{k+1}$, and subtract $\epsilon/2$ from $a_j$, then scale.


## Solution-2

**Common Preamble**

In all solutions, we say an index set $X$ is *$(a_i)$-minimising* if it has the property in the problem for the given sequence $(a_i)$. Write $X^c$ for the complement of $X$, and $[a,b]$ for the interval of integers $k$ such that $a\leqslant k\leqslant b$. Note that

$$\left|1-\sum_{i\in X}a_i\right|=\left|1-\sum_{i\in X^c}a_i\right|,$$

so we may exchange $X$ and $X^c$ where convenient. Let

$$\Delta=\sum_{i\in X^c}a_i-\sum_{i\in X}a_i$$

and note that $X$ is $(a_i)$-minimising if and only if it minimises $|\Delta|$, and that $\sum_{i\in X}a_i=1$ if and only if $\Delta=0$.

In some solutions, a scaling process is used. If we have a strictly increasing sequence of positive real numbers $c_i$ (typically obtained by perturbing the $a_i$ in some way) such that

$$\sum_{i\in X}c_i=\sum_{i\in X^c}c_i,$$

then we may put $b_i=2c_i/\sum_{j=1}^n c_j$. So it suffices to construct such a sequence without needing its sum to be $2$.

**Solution.** This is similar to Solution $1$, but without scaling. As in that solution, without loss of generality, assume $\sum_{i\in X} a_i<1$.

Suppose there exists $1\leqslant j\leqslant n-1$ such that $j\in X$ but $j+1\in X^c$. Then $a_{j+1}-a_j\geqslant\Delta$, because otherwise considering $X\cup\{j+1\}\setminus\{j\}$ contradicts $X$ being $(a_i)$-minimising.

If $a_{j+1}-a_j>\Delta$, put

$$
b_i=
\begin{cases}
a_j+\Delta/2, & \text{if }i=j;\\
a_{j+1}-\Delta/2, & \text{if }i=j+1;\\
a_i, & \text{otherwise.}
\end{cases}
$$

If $a_{j+1}-a_j=\Delta$, choose any $\epsilon$ less than the least of $\Delta/2$, $a_1$ and all the differences $a_{i+1}-a_i$. If $|X|\geqslant 2$, choose $k\in X$ with $k\ne j$, and put

$$
b_i=
\begin{cases}
a_j+\Delta/2-\epsilon, & \text{if }i=j;\\
a_{j+1}-\Delta/2, & \text{if }i=j+1;\\
a_k+\epsilon, & \text{if }i=k;\\
a_i, & \text{otherwise.}
\end{cases}
$$

Otherwise, $|X^c|\geqslant 2$, so choose $k\in X^c$ with $k\ne j+1$, and put

$$
b_i=
\begin{cases}
a_j+\Delta/2, & \text{if }i=j;\\
a_{j+1}-\Delta/2+\epsilon, & \text{if }i=j+1;\\
a_k-\epsilon, & \text{if }i=k;\\
a_i, & \text{otherwise.}
\end{cases}
$$

If there is no $1\leqslant j\leqslant n$ such that $j\in X$ but $j+1\in X^c$, there must be some $1<k\leqslant n$ such that $X=[k,n]$ (certainly $X$ cannot be empty). We must have $a_1>\Delta$, as otherwise considering $X\cup\{1\}$ contradicts $X$ being $(a_i)$-minimising. Now put

$$
b_i=
\begin{cases}
a_1-\Delta/2, & \text{if }i=1;\\
a_n+\Delta/2, & \text{if }i=n;\\
a_i, & \text{otherwise.}
\end{cases}
$$


## Solution-3

**Common Preamble**

In all solutions, we say an index set $X$ is *$(a_i)$-minimising* if it has the property in the problem for the given sequence $(a_i)$. Write $X^c$ for the complement of $X$, and $[a,b]$ for the interval of integers $k$ such that $a\leqslant k\leqslant b$. Note that

$$\left|1-\sum_{i\in X}a_i\right|=\left|1-\sum_{i\in X^c}a_i\right|,$$

so we may exchange $X$ and $X^c$ where convenient. Let

$$\Delta=\sum_{i\in X^c}a_i-\sum_{i\in X}a_i$$

and note that $X$ is $(a_i)$-minimising if and only if it minimises $|\Delta|$, and that $\sum_{i\in X}a_i=1$ if and only if $\Delta=0$.

In some solutions, a scaling process is used. If we have a strictly increasing sequence of positive real numbers $c_i$ (typically obtained by perturbing the $a_i$ in some way) such that

$$\sum_{i\in X}c_i=\sum_{i\in X^c}c_i,$$

then we may put $b_i=2c_i/\sum_{j=1}^n c_j$. So it suffices to construct such a sequence without needing its sum to be $2$.

**Solution.** Without loss of generality, assume $\sum_{i\in X}a_i\leqslant 1$, so $\Delta\geqslant 0$. If $\Delta=0$ we can take $b_i=a_i$, so now assume that $\Delta>0$.

Suppose that there is some $k\leqslant n$ such that $|X\cap[k,n]|>|X^c\cap[k,n]|$. If we choose the largest such $k$ then $|X\cap[k,n]|-|X^c\cap[k,n]|=1$. We can now find the required sequence $(b_i)$ by starting with $c_i=a_i$ for $i<k$ and $c_i=a_i+\Delta$ for $i\geqslant k$, and then scaling as described above.

If no such $k$ exists, we will derive a contradiction. For each $i\in X$ we can choose $i<j_i\leqslant n$ in such a way that $j_i\in X^c$ and all the $j_i$ are different. (For instance, note that necessarily $n\in X^c$ and now just work downwards; each time an $i\in X$ is considered, let $j_i$ be the least element of $X^c$ greater than $i$ and not yet used.) Let $Y$ be the (possibly empty) subset of $[1,n]$ consisting of those elements in $X^c$ that are also not one of the $j_i$. In any case

$$
\Delta=\sum_{i\in X}(a_{j_i}-a_i)+\sum_{j\in Y}a_j
$$

where each term in the sums is positive. Since $n\geqslant 3$ the total number of terms above is at least two. Take a least such term and its corresponding index $i$ and consider the set $Z$ which we form from $X$ by removing $i$ and adding $j_i$ (if it is a term of the first type) or just by adding $j$ if it is a term of the second type. The corresponding expression of $\Delta$ for $Z$ has the sign of its least term changed, meaning that the sum is still nonnegative but strictly less than $\Delta$, which contradicts $X$ being $(a_i)$-minimising.


## Solution-4

**Common Preamble**

In all solutions, we say an index set $X$ is *$(a_i)$-minimising* if it has the property in the problem for the given sequence $(a_i)$. Write $X^c$ for the complement of $X$, and $[a,b]$ for the interval of integers $k$ such that $a\leqslant k\leqslant b$. Note that

$$\left|1-\sum_{i\in X}a_i\right|=\left|1-\sum_{i\in X^c}a_i\right|,$$

so we may exchange $X$ and $X^c$ where convenient. Let

$$\Delta=\sum_{i\in X^c}a_i-\sum_{i\in X}a_i$$

and note that $X$ is $(a_i)$-minimising if and only if it minimises $|\Delta|$, and that $\sum_{i\in X}a_i=1$ if and only if $\Delta=0$.

In some solutions, a scaling process is used. If we have a strictly increasing sequence of positive real numbers $c_i$ (typically obtained by perturbing the $a_i$ in some way) such that

$$\sum_{i\in X}c_i=\sum_{i\in X^c}c_i,$$

then we may put $b_i=2c_i/\sum_{j=1}^n c_j$. So it suffices to construct such a sequence without needing its sum to be $2$.

**Solution.** This uses some similar ideas to Solution 3, but describes properties of the index sets $X$ that are sufficient to describe a corresponding sequence $(b_i)$ that is not derived from $(a_i)$.

Note that, for two subsets $X$, $Y$ of $[1,n]$, the following are equivalent:

* $|X\cap[i,n]|\leqslant |Y\cap[i,n]|$ for all $1\leqslant i\leqslant n$;
* $Y$ is at least as large as $X$, and for all $1\leqslant j\leqslant |Y|$, the $j^{\mathrm{th}}$ largest element of $Y$ is at least as big as the $j^{\mathrm{th}}$ largest element of $X$;
* there is an injective function $f:X\to Y$ such that $f(i)\geqslant i$ for all $i\in X$.

If these equivalent conditions are satisfied, we write $X\leq Y$. We write $X<Y$ if $X\leq Y$ and $X\neq Y$.

Note that if $X<Y$, then $\sum_{i\in X}a_i<\sum_{i\in Y}a_i$ (the second description above makes this clear).

We claim first that, if $n\geqslant 3$ and $X<X^c$, then there exists $Y$ with $X<Y<X^c$. Indeed, as $|X|\leqslant |X^c|$, we have $|X^c|\geqslant 2$. Define $Y$ to consist of the largest element of $X^c$, together with all but the largest element of $X$; it is clear both that $Y$ is distinct from $X$ and $X^c$, and that $X\leq Y\leq X^c$, which is what we need.

But, in this situation, we have

$$\sum_{i\in X}a_i<\sum_{i\in Y}a_i<\sum_{i\in X^c}a_i \qquad\text{and}\qquad 1-\sum_{i\in X}a_i=-\left(1-\sum_{i\in X^c}a_i\right),$$

so $|1-\sum_{i\in Y}a_i|<|1-\sum_{i\in X}a_i|$.

Hence if $X$ is $(a_i)$-minimising, we do not have $X<X^c$, and similarly we do not have $X^c<X$.

Considering the first description above, this immediately implies the following Claim.

*Claim.* There exist $1\leqslant k,\ell\leqslant n$ such that $|X\cap[k,n]|>\frac{n-k+1}{2}$ and $|X\cap[\ell,n]|<\frac{n-\ell+1}{2}$.

We now construct our sequence $(b_i)$ using this claim. Let $k$ and $\ell$ be the greatest values satisfying the claim, and without loss of generality suppose $k=n$ and $\ell<n$ (otherwise replace $X$ by its complement). As $\ell$ is maximal, $n-\ell$ is even and $|X\cap[\ell,n]|=\frac{n-\ell}{2}$. For sufficiently small positive $\epsilon$, we take

$$b_i=i\epsilon+\begin{cases}
0, & \text{if }i<\ell;\\
\delta, & \text{if }\ell\leqslant i\leqslant n-1;\\
\gamma, & \text{if }i=n.
\end{cases}$$

Let $M=\sum_{i\in X}i$. So we require

$$M\epsilon+\left(\frac{n-\ell}{2}-1\right)\delta+\gamma=1$$

and

$$\frac{n(n+1)}{2}\epsilon+(n-\ell)\delta+\gamma=2.$$

These give

$$\gamma=2\delta+\left(\frac{n(n+1)}{2}-2M\right)\epsilon$$

and for sufficiently small positive $\epsilon$, solving for $\gamma$ and $\delta$ gives $0<\delta<\gamma$ (since $\epsilon=0$ gives $\delta=1/(\frac{n-\ell}{2}+1)$ and $\gamma=2\delta$), so the sequence is strictly increasing and has positive values.

### Comment

This solution also shows that the claim gives a complete description of sets $X$ that are $(a_i)$-minimising for some $(a_i)$.

Another approach to proving the claim is as follows. We prove the existence of $\ell$ with the claimed property; the existence of $k$ follows by considering the complement of $X$.

Suppose, for a contradiction, that for all $1 \leqslant \ell \leqslant n$ we have $|X \cap [\ell,n]| \geqslant \left\lceil \frac{n-\ell+1}{2} \right\rceil$. If we ever have strict inequality, consider the set $Y=\{n,n-2,n-4,\ldots\}$. This set may be obtained from $X$ by possibly removing some elements and reducing the values of others. (To see this, consider the largest $k \in X \setminus Y$, if any; remove it, and replace it by the greatest $j \in X^c$ with $j<k$, if any. Such steps preserve the given inequality, and are possible until we reach the set $Y$.) So if we had strict inequality, and so $X \ne Y$, we have

$$\sum_{i\in X} a_i > \sum_{i\in Y} a_i > 1,$$

contradicting $X$ being $(a_i)$-minimising. Otherwise, we always have equality, meaning that $X=Y$. But now consider $Z=Y\cup\{n-1\}\setminus\{n\}$. Since $n\geqslant 3$, we have

$$\sum_{i\in Y} a_i > \sum_{i\in Z} a_i > \sum_{i\in Y^c} a_i = 2-\sum_{i\in Y} a_i,$$

and so $Z$ contradicts $X$ being $(a_i)$-minimising.



# <lo-sample/> WW.IMOSHL.2019.A4

Let $n\geqslant 2$ be a positive integer and $a_1,a_2,\ldots,a_n$ be real numbers such that

$$a_1+a_2+\cdots+a_n=0.$$

Define the set $A$ by

$$A=\{(i,j)\mid 1\leqslant i<j\leqslant n,\ |a_i-a_j|\geqslant 1\}.$$

Prove that, if $A$ is not empty, then

$$\sum_{(i,j)\in A}a_i a_j<0.$$

<small>

* domain:Alg
* source:China
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Define sets $B$ and $C$ by

$$\begin{aligned}
B&=\{(i,j)\mid 1\leqslant i,j\leqslant n,\ |a_i-a_j|\geqslant 1\},\\
C&=\{(i,j)\mid 1\leqslant i,j\leqslant n,\ |a_i-a_j|<1\}.
\end{aligned}$$

We have

$$\begin{aligned}
\sum_{(i,j)\in A}a_i a_j&=\frac12\sum_{(i,j)\in B}a_i a_j\\
\sum_{(i,j)\in B}a_i a_j&=\sum_{1\leqslant i,j\leqslant n}a_i a_j-\sum_{(i,j)\notin B}a_i a_j=0-\sum_{(i,j)\in C}a_i a_j.
\end{aligned}$$

So it suffices to show that if $A$ (and hence $B$) are nonempty, then

$$\sum_{(i,j)\in C}a_i a_j>0.$$

Partition the indices into sets $P$, $Q$, $R$, and $S$ such that

$$\begin{aligned}
P&=\{i\mid a_i\leqslant -1\}&R&=\{i\mid 0<a_i<1\}\\
Q&=\{i\mid -1<a_i\leqslant 0\}&S&=\{i\mid 1\leqslant a_i\}.
\end{aligned}$$

Then

$$\sum_{(i,j)\in C}a_i a_j\geqslant\sum_{i\in P\cup S}a_i^2+\sum_{i,j\in Q\cup R}a_i a_j=\sum_{i\in P\cup S}a_i^2+\left(\sum_{i\in Q\cup R}a_i\right)^2\geqslant 0.$$

The first inequality holds because all of the positive terms in the RHS are also in the LHS, and all of the negative terms in the LHS are also in the RHS. The first inequality attains equality only if both sides have the same negative terms, which implies $|a_i-a_j|<1$ whenever $i,j\in Q\cup R$; the second inequality attains equality only if $P=S=\varnothing$. But then we would have $A=\varnothing$. So $A$ nonempty implies that the inequality holds strictly, as required.


## Solution-2

Consider $P,Q,R,S$ as in Solution 1, set

$$p=\sum_{i\in P}a_i,\quad q=\sum_{i\in Q}a_i,\quad r=\sum_{i\in R}a_i,\quad s=\sum_{i\in S}a_i,$$

and let

$$t_+=\sum_{(i,j)\in A,\ a_i a_j\geqslant 0}a_i a_j,\quad t_-=\sum_{(i,j)\in A,\ a_i a_j\leqslant 0}a_i a_j.$$

We know that $p+q+r+s=0$, and we need to prove that $t_++t_-<0$.

Notice that $t_+\leqslant p^2/2+pq+rs+s^2/2$ (with equality only if $p=s=0$), and $t_-\leqslant pr+ps+qs$ (with equality only if there do not exist $i\in Q$ and $j\in R$ with $a_j-a_i>1$). Therefore,

$$t_++t_-\leqslant\frac{p^2+s^2}{2}+pq+rs+pr+ps+qs=\frac{(p+q+r+s)^2}{2}-\frac{(q+r)^2}{2}=-\frac{(q+r)^2}{2}\leqslant 0.$$

If $A$ is not empty and $p=s=0$, then there must exist $i\in Q,j\in R$ with $|a_i-a_j|>1$, and hence the earlier equality conditions cannot both occur.

### Comment

The RHS of the original inequality cannot be replaced with any constant $c<0$ (independent of $n$). Indeed, take

$$a_1=-\frac{n}{n+2},\quad a_2=\cdots=a_{n-1}=\frac{1}{n+2},\quad a_n=\frac{2}{n+2}.$$

Then $\displaystyle\sum_{(i,j)\in A}a_i a_j=-\frac{2n}{(n+2)^2}$, which converges to zero as $n\to\infty$.



# <lo-sample/> WW.IMOSHL.2019.A5

Let $x_1,x_2,\ldots,x_n$ be different real numbers. Prove that

$$\sum_{1\leqslant i\leqslant n}\prod_{j\ne i}\frac{1-x_ix_j}{x_i-x_j}=\begin{cases}0,&\text{if }n\text{ is even};\\1,&\text{if }n\text{ is odd}.\end{cases}$$

<small>

* domain:Alg
* source:Kazakhstan
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

*Solution 1 (Lagrange interpolation).*

**Common Preamble**

Let $G(x_1,x_2,\ldots,x_n)$ be the function of the $n$ variables $x_1,x_2,\ldots,x_n$ on the LHS of the required identity.

**Solution.** Since both sides of the identity are rational functions, it suffices to prove it when all $x_i\notin\{\pm1\}$. Define

$$f(t)=\prod_{i=1}^{n}(1-x_it),$$

and note that

$$f(x_i)=(1-x_i^2)\prod_{j\ne i}1-x_ix_j.$$

Using the nodes $+1,-1,x_1,\ldots,x_n$, the Lagrange interpolation formula gives us the following expression for $f$:

$$\sum_{i=1}^{n}f(x_i)\frac{(x-1)(x+1)}{(x_i-1)(x_i+1)}\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}+f(1)\frac{x+1}{1+1}\prod_{1\leqslant i\leqslant n}\frac{x-x_i}{1-x_i}+f(-1)\frac{x-1}{-1-1}\prod_{1\leqslant i\leqslant n}\frac{x-x_i}{1-x_i}.$$

The coefficient of $t^{n+1}$ in $f(t)$ is $0$, since $f$ has degree $n$. The coefficient of $t^{n+1}$ in the above expression of $f$ is

$$\begin{aligned}
0&=\sum_{1\leqslant i\leqslant n}\frac{f(x_i)}{\prod_{j\ne i}(x_i-x_j)\cdot(x_i-1)(x_i+1)}+\frac{f(1)}{\prod_{1\leqslant j\leqslant n}(1-x_j)\cdot(1+1)}+\frac{f(-1)}{\prod_{1\leqslant j\leqslant n}(-1-x_j)\cdot(-1-1)}\\
&=-G(x_1,\ldots,x_n)+\frac12+\frac{(-1)^{n+1}}2.
\end{aligned}$$

### Comment

The main difficulty is to think of including the two extra nodes $\pm1$ and evaluating the coefficient $t^{n+1}$ in $f$ when $n+1$ is higher than the degree of $f$.

It is possible to solve the problem using Lagrange interpolation on the nodes $x_1,\ldots,x_n$, but the definition of the polynomial being interpolated should depend on the parity of $n$. For $n$ even, consider the polynomial

$$P(x)=\prod_i(1-xx_i)-\prod_i(x-x_i).$$

Lagrange interpolation shows that $G$ is the coefficient of $x^{n-1}$ in the polynomial $P(x)/(1-x^2)$, i.e. $0$. For $n$ odd, consider the polynomial

$$P(x)=\prod_i(1-xx_i)-x\prod_i(x-x_i).$$

Now $G$ is the coefficient of $x^{n-1}$ in $P(x)/(1-x^2)$, which is $1$.


## Solution-2

*Solution 2 (using symmetries).*

**Common Preamble**

Let $G(x_1,x_2,\ldots,x_n)$ be the function of the $n$ variables $x_1,x_2,\ldots,x_n$ on the LHS of the required identity.

**Solution.** Observe that $G$ is symmetric in the variables $x_1,\ldots,x_n$. Define $V=\prod_{i<j}(x_j-x_i)$ and let $F=G\cdot V$, which is a polynomial in $x_1,\ldots,x_n$. Since $V$ is alternating, $F$ is also alternating (meaning that, if we exchange any two variables, then $F$ changes sign). Every alternating polynomial in $n$ variables $x_1,\ldots,x_n$ vanishes when any two variables $x_i,x_j$ ($i\ne j$) are equal, and is therefore divisible by $x_i-x_j$ for each pair $i\ne j$. Since these linear factors are pairwise coprime, $V$ divides $F$ exactly as a polynomial. Thus $G$ is in fact a symmetric polynomial in $x_1,\ldots,x_n$.

Now observe that if all $x_i$ are nonzero and we set $y_i=1/x_i$ for $i=1,\ldots,n$, then we have

$$\frac{1-y_i y_j}{y_i-y_j}=\frac{1-x_i x_j}{x_i-x_j},$$

so that

$$G\left(\frac1{x_1},\ldots,\frac1{x_n}\right)=G(x_1,\ldots,x_n).$$

By continuity this is an identity of rational functions. Since $G$ is a polynomial, it implies that $G$ is constant. (If $G$ were not constant, we could choose a point $(c_1,\ldots,c_n)$ with all $c_i\ne 0$, such that $G(c_1,\ldots,c_n)\ne G(0,\ldots,0)$; then $g(x):=G(c_1x,\ldots,c_nx)$ would be a nonconstant polynomial in the variable $x$, so $|g(x)|\to\infty$ as $x\to\infty$, hence $\left|G\left(\frac{y}{c_1},\ldots,\frac{y}{c_n}\right)\right|\to\infty$ as $y\to 0$, which is impossible since $G$ is a polynomial.)

We may identify the constant by substituting $x_i=\zeta^i$, where $\zeta$ is a primitive $n^{\text{th}}$ root of unity in $\mathbb C$. In the $i^{\text{th}}$ term in the sum in the original expression we have a factor $1-\zeta^i\zeta^{n-i}=0$, unless $i=n$ or $2i=n$. In the case where $n$ is odd, the only exceptional term is $i=n$, which gives the value $\prod_{j\ne n}\frac{1-\zeta^j}{1-\zeta^j}=1$. When $n$ is even, we also have the term $\prod_{j\ne \frac n2}\frac{1+\zeta^j}{-1-\zeta^j}=(-1)^{n-1}=-1$, so the sum is $0$.

### Comment

If we write out an explicit expression for $F$,

$$F=\sum_{1\leqslant i\leqslant n}(-1)^{n-i}\prod_{\substack{j<k\\j,k\ne i}}(x_k-x_j)\prod_{j\ne i}(1-x_i x_j)$$

then to prove directly that $F$ vanishes when $x_i=x_j$ for some $i\ne j$, but no other pair of variables coincide, we have to check carefully that the two nonzero terms in this sum cancel.

A different and slightly less convenient way to identify the constant is to substitute $x_i=1+\epsilon\zeta^i$, and throw away terms that are $O(\epsilon)$ as $\epsilon\to 0$.


## Solution-3

*Solution 3 (breaking symmetry).*

**Common Preamble**

Let $G(x_1,x_2,\ldots,x_n)$ be the function of the $n$ variables $x_1,x_2,\ldots,x_n$ on the LHS of the required identity.

**Solution.** Consider $G$ as a rational function in $x_n$ with coefficients that are rational functions in the other variables. We can write

$$G(x_1,\ldots,x_n)=\frac{P(x_n)}{\prod_{j\ne n}(x_n-x_j)}$$

where $P(x_n)$ is a polynomial in $x_n$ whose coefficients are rational functions in the other variables. We then have

$$P(x_n)=\left(\prod_{j\ne n}(1-x_nx_j)\right)+\sum_{1\leqslant i\leqslant n-1}(x_i x_n-1)\left(\prod_{j\ne i,n}(x_n-x_j)\right)\left(\prod_{j\ne i,n}\frac{1-x_i x_j}{x_i-x_j}\right).$$

For any $k\ne n$, substituting $x_n=x_k$ (which is valid when manipulating the numerator $P(x_n)$) on its own), we have (noting that $x_n-x_j$ vanishes when $j=k$)

$$\begin{aligned}
P(x_k) &= \left(\prod_{j\ne n}(1-x_kx_j)\right)+\sum_{1\leqslant i\leqslant n-1}(x_ix_k-1)\left(\prod_{j\ne i,n}(x_k-x_j)\right)\left(\prod_{j\ne i,n}\frac{1-x_ix_j}{x_i-x_j}\right)\\
&= \left(\prod_{j\ne n}(1-x_kx_j)\right)+(x_k^2-1)\left(\prod_{j\ne k,n}(x_k-x_j)\right)\left(\prod_{j\ne k,n}\frac{1-x_kx_j}{x_k-x_j}\right)\\
&= \left(\prod_{j\ne n}(1-x_kx_j)\right)+(x_k^2-1)\left(\prod_{j\ne k,n}(1-x_kx_j)\right)\\
&=0.
\end{aligned}$$

Note that $P$ is a polynomial in $x_n$ of degree $n-1$. For any choice of distinct real numbers $x_1,\ldots,x_{n-1}$, $P$ has those real numbers as its roots, and the denominator has the same degree and the same roots. This shows that $G$ is constant in $x_n$, for any fixed choice of distinct $x_1,\ldots,x_{n-1}$. Now, $G$ is symmetric in all $n$ variables, so it must be also be constant in each of the other variables. $G$ is therefore a constant that depends only on $n$. The constant may be identified as in the previous solution.

### Comment

There is also a solution in which we recognise the expression for $F$ in the comment after Solution $2$ as the final column expansion of a certain matrix obtained by modifying the final column of the Vandermonde matrix. The task is then to show that the matrix can be modified by column operations either to make the final column identically zero (in the case where $n$ even) or to recover the Vandermonde matrix (in the case where $n$ odd). The polynomial $P/(1-x^2)$ is helpful for this task, where $P$ is the parity-dependent polynomial defined in the comment after Solution $1$.



# <lo-sample/> WW.IMOSHL.2019.A6

A polynomial $P(x,y,z)$ in three variables with real coefficients satisfies the identities

$$P(x,y,z)=P(x,y,xy-z)=P(x,zx-y,z)=P(yz-x,y,z). \tag{*}$$

Prove that there exists a polynomial $F(t)$ in one variable such that

$$P(x,y,z)=F(x^2+y^2+z^2-xyz).$$

<small>

* domain:Alg
* source:Russia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

The polynomial $x^2+y^2+z^2-xyz$ satisfies the condition $(*)$, so every polynomial of the form $F(x^2+y^2+z^2-xyz)$ does satisfy $(*)$. We will use without comment the fact that two polynomials have the same coefficients if and only if they are equal as functions.

**Solution.** In the first two steps, we deal with any polynomial $P(x,y,z)$ satisfying $P(x,y,z)=P(x,y,xy-z)$. Call such a polynomial *weakly symmetric*, and call a polynomial satisfying the full conditions in the problem *symmetric*.

*Step 1.* We start with the description of weakly symmetric polynomials. We claim that they are exactly the polynomials in $x$, $y$, and $z(xy-z)$. Clearly, all such polynomials are weakly symmetric. For the converse statement, consider $P_1(x,y,z):=P(x,y,z+\frac12xy)$, which satisfies $P_1(x,y,z)=P_1(x,y,-z)$ and is therefore a polynomial in $x$, $y$, and $z^2$. This means that $P$ is a polynomial in $x$, $y$, and $(z-\frac12xy)^2=-z(xy-z)+\frac14x^2y^2$, and therefore a polynomial in $x$, $y$, and $z(xy-z)$.

*Step 2.* Suppose that $P$ is weakly symmetric. Consider the monomials in $P(x,y,z)$ of highest total degree. Our aim is to show that in each such monomial $\mu x^ay^bz^c$ we have $a,b\geqslant c$. Consider the expansion

$$P(x,y,z)=\sum_{i,j,k}\mu_{ijk}x^iy^j\bigl(z(xy-z)\bigr)^k. \tag{1.1}$$

The maximal total degree of a summand in $(1.1)$ is $m=\max_{i,j,k:\,\mu_{ijk}\ne 0}(i+j+3k)$. Now, for any $i,j,k$ satisfying $i+j+3k=m$ the summand $\mu_{i,j,k}x^iy^j\bigl(z(xy-z)\bigr)^k$ has leading term of the form $\mu x^{i+k}y^{j+k}z^k$. No other nonzero summand in $(1.1)$ may have a term of this form in its expansion, hence this term does not cancel in the whole sum. Therefore, $\deg P=m$, and the leading component of $P$ is exactly

$$\sum_{i+j+3k=m}\mu_{i,j,k}x^{i+k}y^{j+k}z^k,$$

and each summand in this sum satisfies the condition claimed above.

*Step 3.* We now prove the problem statement by induction on $m=\deg P$. For $m=0$ the claim is trivial. Consider now a symmetric polynomial $P$ with $\deg P>0$. By Step 2, each of its monomials $\mu x^ay^bz^c$ of the highest total degree satisfies $a,b\geqslant c$. Applying other weak symmetries, we obtain $a,c\geqslant b$ and $b,c\geqslant a$; therefore, $P$ has a unique leading monomial of the form $\mu(xyz)^c$. The polynomial $P_0(x,y,z)=P(x,y,z)-\mu\bigl(xyz-x^2-y^2-z^2\bigr)^c$ has smaller total degree. Since $P_0$ is symmetric, it is representable as a polynomial function of $xyz-x^2-y^2-z^2$. Then $P$ is also of this form, completing the inductive step.

### Comment

We could alternatively carry out Step 1 by an induction on $n=\deg_z P$, in a manner similar to Step 3. If $n=0$, the statement holds. Assume that $n>0$ and check the leading component of $P$ with respect to $z$:

$$P(x,y,z)=Q_n(x,y)z^n+R(x,y,z),$$

where $\deg_z R<n$. After the change $z\mapsto xy-z$, the leading component becomes $Q_n(x,y)(-z)^n$; on the other hand, it should remain the same. Hence $n$ is even. Now consider the polynomial

$$P_0(x,y,z)=P(x,y,z)-Q_n(x,y)\cdot\bigl(z(z-xy)\bigr)^{n/2}.$$

It is also weakly symmetric, and $\deg_z P_0<n$. By the inductive hypothesis, it has the form $P_0(x,y,z)=S\bigl(x,y,z(z-xy)\bigr)$. Hence the polynomial

$$P(x,y,z)=S\bigl(x,y,z(xy-z)\bigr)+Q_n(x,y)\bigl(z(z-xy)\bigr)^{n/2}$$

also has this form. This completes the inductive step.


## Solution-2

**Common Preamble**

The polynomial $x^2+y^2+z^2-xyz$ satisfies the condition $(*)$, so every polynomial of the form $F(x^2+y^2+z^2-xyz)$ does satisfy $(*)$. We will use without comment the fact that two polynomials have the same coefficients if and only if they are equal as functions.

**Solution.** We will rely on the well-known identity

$$\cos^2 u+\cos^2 v+\cos^2 w-2\cos u\cos v\cos w-1=0\quad\text{whenever }u+v+w=0. \tag{2.1}$$

*Claim 1.* The polynomial $P(x,y,z)$ is constant on the surface

$$\mathfrak{S}=\bigl\{(2\cos u,2\cos v,2\cos w):u+v+w=0\bigr\}.$$

*Proof.* Notice that for $x=2\cos u$, $y=2\cos v$, $z=2\cos w$, the Vieta jumps $x\mapsto yz-x$, $y\mapsto zx-y$, $z\mapsto xy-z$ in $(*)$ replace $(u,v,w)$ by $(v-w,-v,w)$, $(u,w-u,-w)$ and $(-u,v,u-v)$, respectively. For example, for the first type of jump we have

$$yz-x=4\cos v\cos w-2\cos u=2\cos(v+w)+2\cos(v-w)-2\cos u=2\cos(v-w).$$

Define $G(u,v,w)=P(2\cos u,2\cos v,2\cos w)$. For $u+v+w=0$, the jumps give

$$\begin{aligned}
G(u,v,w)&=G(v-w,-v,w)=G(w-v,-v,(v-w)-(-v))=G(-u-2v,-v,2v-w)\\
&=G(u+2v,v,w-2v).
\end{aligned}$$

By induction,

$$G(u,v,w)=G\bigl(u+2kv,v,w-2kv\bigr)\quad(k\in\mathbb Z). \tag{2.2}$$

Similarly,

$$G(u,v,w)=G\bigl(u,v-2\ell u,w+2\ell u\bigr)\quad(\ell\in\mathbb Z). \tag{2.3}$$

And, of course, we have

$$G(u,v,w)=G\bigl(u+2p\pi,v+2q\pi,w-2(p+q)\pi\bigr)\quad(p,q\in\mathbb Z). \tag{2.4}$$

Take two nonzero real numbers $u,v$ such that $u$, $v$ and $\pi$ are linearly independent over $\mathbb Q$. By combining $(2.2)$–$(2.4)$, we can see that $G$ is constant on a dense subset of the plane $u+v+w=0$. By continuity, $G$ is constant on the entire plane and therefore $P$ is constant on $\mathfrak{S}$.

*Claim 2.* The polynomial $T(x,y,z)=x^2+y^2+z^2-xyz-4$ divides $P(x,y,z)-P(2,2,2)$.

*Proof.* By dividing $P$ by $T$ with remainders, there exist some polynomials $R(x,y,z)$, $A(y,z)$ and $B(y,z)$ such that

$$P(x,y,z)-P(2,2,2)=T(x,y,z)\cdot R(x,y,z)+A(y,z)x+B(y,z). \tag{2.5}$$

On the surface $\mathfrak{S}$ the LHS of $(2.5)$ is zero by Claim $1$ (since $(2,2,2)\in\mathfrak{S}$) and $T=0$ by $(2.1)$. Hence, $A(y,z)x+B(y,z)$ vanishes on $\mathfrak{S}$.

Notice that for every $y=2\cos v$ and $z=2\cos w$ with $\frac{\pi}{3}<v,w<\frac{2\pi}{3}$, there are two distinct values of $x$ such that $(x,y,z)\in\mathfrak{S}$, namely $x_1=2\cos(v+w)$ (which is negative), and $x_2=2\cos(v-w)$ (which is positive). This can happen only if $A(y,z)=B(y,z)=0$. Hence, $A(y,z)=B(y,z)=0$ for $|y|<1$, $|z|<1$. The polynomials $A$ and $B$ vanish on an open set, so $A$ and $B$ are both the zero polynomial.

The quotient $(P(x,y,z)-P(2,2,2))/T(x,y,z)$ is a polynomial of lower degree than $P$ and it also satisfies $(*)$. The problem statement can now be proven by induction on the degree of $P$.

### Comment

In the proof of (2.2) and (2.3) we used two consecutive Vieta jumps; in fact from $(*)$ we used only $P(x,y,xy-z)=P(x,zx-y,z)=P(yz-x,y,z)$.


## Solution-3

*Solution 3 (using algebraic geometry, just for interest).*

**Common Preamble**

The polynomial $x^2+y^2+z^2-xyz$ satisfies the condition $(*)$, so every polynomial of the form $F(x^2+y^2+z^2-xyz)$ does satisfy $(*)$. We will use without comment the fact that two polynomials have the same coefficients if and only if they are equal as functions.

**Solution.** Let $Q=x^2+y^2+z^2-xyz$ and let $t\in\mathbb C$. Checking where $Q-t$, $\frac{\partial Q}{\partial x}$, $\frac{\partial Q}{\partial y}$ and $\frac{\partial Q}{\partial z}$ vanish simultaneously, we find that the surface $Q=t$ is smooth except for the cases $t=0$, when the only singular point is $(0,0,0)$, and $t=4$, when the four points $(\pm2,\pm2,\pm2)$ that satisfy $xyz=8$ are the only singular points. The singular points are the fixed points of the group $\Gamma$ of polynomial automorphisms of $\mathbb C^3$ generated by the three *Vieta involutions*

$$\iota_1:(x,y,z)\mapsto(x,y,xy-z),\quad \iota_2:(x,y,z)\mapsto(x,xz-y,z),\quad \iota_3:(x,y,z)\mapsto(yz-x,y,z).$$

$\Gamma$ acts on each surface $\mathcal V_t:Q-t=0$. If $Q-t$ were reducible then the surface $Q=t$ would contain a curve of singular points. Therefore $Q-t$ is irreducible in $\mathbb C[x,y,z]$. (One can also prove algebraically that $Q-t$ is irreducible, for example by checking that its discriminant as a quadratic polynomial in $x$ is not a square in $\mathbb C[y,z]$, and likewise for the other two variables.) In the following solution we will only use the algebraic surface $\mathcal V_0$.

Let $U$ be the $\Gamma$-orbit of $(3,3,3)$. Consider $\iota_3\circ\iota_2$, which leaves $z$ invariant. For each fixed value of $z$, $\iota_3\circ\iota_2$ acts linearly on $(x,y)$ by the matrix

$$M_z:=\begin{pmatrix}z^2-1&-z\\z&-1\end{pmatrix}.$$

The reverse composition $\iota_2\circ\iota_3$ acts by $M_z^{-1}=M_z^{adj}$. Note $\det M_z=1$ and $\operatorname{tr}M_z=z^2-2$. When $z$ does not lie in the real interval $[-2,2]$, the eigenvalues of $M_z$ do not have absolute value $1$, so every orbit of the group generated by $M_z$ on $\mathbb C^2\setminus\{(0,0)\}$ is unbounded. For example, fixing $z=3$ we find $(3F_{2k+1},3F_{2k-1},3)\in U$ for every $k\in\mathbb Z$, where $(F_n)_{n\in\mathbb Z}$ is the Fibonacci sequence with $F_0=0$, $F_1=1$.

Now we may start at any point $(3F_{2k+1},3F_{2k-1},3)$ and iteratively apply $\iota_1\circ\iota_2$ to generate another infinite sequence of distinct points of $U$, Zariski dense in the hyperbola cut out of $\mathcal V_0$ by the plane $x-3F_{2k+1}=0$. (The plane $x=a$ cuts out an irreducible conic when $a\notin\{-2,0,2\}$.) Thus the Zariski closure $\overline U$ of $U$ contains infinitely many distinct algebraic curves in $\mathcal V_0$. Since $\mathcal V_0$ is an irreducible surface this implies that $\overline U=\mathcal V_0$.

For any polynomial $P$ satisfying $(*)$, we have $P-P(3,3,3)=0$ at each point of $U$. Since $\overline U=\mathcal V_0$, $P-P(3,3,3)$ vanishes on $\mathcal V_0$. Then Hilbert’s Nullstellensatz and the irreducibility of $Q$ imply that $P-P(3,3,3)$ is divisible by $Q$. Now $(P-P(3,3,3))/Q$ is a polynomial also satisfying $(*)$, so we may complete the proof by an induction on the total degree, as in the other solutions.

### Comment

We remark that Solution 2 used a trigonometric parametrisation of a real component of $\mathcal V_4$; in contrast $\mathcal V_0$ is birationally equivalent to the projective space $\mathbb P^2$ under the maps

$$(x,y,z)\to(x:y:z),\quad (a:b:c)\to\left(\frac{a^2+b^2+c^2}{bc},\frac{a^2+b^2+c^2}{ac},\frac{a^2+b^2+c^2}{ab}\right).$$

The set $U$ in Solution 3 is contained in $\mathbb Z^3$ so it is nowhere dense in $\mathcal V_0$ in the classical topology.

### Comment (background to the problem)

A triple $(a,b,c)\in\mathbb Z^3$ is called a *Markov triple* if $a^2+b^2+c^2=3abc$, and an integer that occurs as a coordinate of some Markov triple is called a *Markov number*. (The spelling *Markoff* is also frequent.) Markov triples arose in A. Markov’s work in the 1870s on the reduction theory of indefinite binary quadratic forms. For every Markov triple, $(3a,3b,3c)$ lies on $Q=0$. It is well known that all nonzero Markov triples can be generated from $(1,1,1)$ by sequences of Vieta involutions, which are the substitutions described in equation $(\ast)$ in the problem statement. There has been recent work by number theorists about the properties of Markov numbers (see for example Jean Bourgain, Alex Gamburd and Peter Sarnak, *Markoff triples and strong approximation*, Comptes Rendus Math. **345**, no. 2, 131–135 (2016), arXiv:1505.06411). Each Markov number occurs in infinitely many triples, but a famous old open problem is the unicity conjecture, which asserts that each Markov number occurs in only one Markov triple (up to permutations and sign changes) as the largest coordinate in absolute value in that triple. It is a standard fact in the modern literature on Markov numbers that the Markov triples are Zariski dense in the Markov surface. Proving this is the main work of Solution 3. Algebraic geometry is definitely off-syllabus for the IMO, and one still has to work a bit to prove the Zariski density. On the other hand the approaches of Solutions 1 and 2 are elementary and only use tools expected to be known by IMO contestants. Therefore we do not think that the existence of a solution using algebraic geometry necessarily makes this problem unsuitable for the IMO.



# <lo-sample/> WW.IMOSHL.2019.A7

Let $\mathbb Z$ be the set of integers. We consider functions $f:\mathbb Z\to\mathbb Z$ satisfying

$$f(f(x+y)+y)=f(f(x)+y)$$

for all integers $x$ and $y$. For such a function, we say that an integer $v$ is *$f$-rare* if the set

$$X_v=\{x\in\mathbb Z:f(x)=v\}$$

is finite and nonempty.

**(A)** Prove that there exists such a function $f$ for which there is an $f$-rare integer.

**(B)** Prove that no such function $f$ can have more than one $f$-rare integer.

<small>

* domain:Alg
* source:Netherlands
* questionType:A:QTY_ProveExistence
* questionType:B:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**(A)** Let $f$ be the function where $f(0)=0$ and $f(x)$ is the largest power of $2$ dividing $2x$ for $x\ne 0$. The integer $0$ is evidently $f$-rare, so it remains to verify the functional equation.

Since $f(2x)=2f(x)$ for all $x$, it suffices to verify the functional equation when at least one of $x$ and $y$ is odd (the case $x=y=0$ being trivial). If $y$ is odd, then we have

$$f(f(x+y)+y)=2=f(f(x)+y)$$

since all the values attained by $f$ are even. If, on the other hand, $x$ is odd and $y$ is even, then we already have

$$f(x+y)=2=f(x)$$

from which the functional equation follows immediately.

**(B)** An easy inductive argument (substituting $x+ky$ for $x$) shows that

$$f(f(x+ky)+y)=f(f(x)+y)\tag{*}$$

for all integers $x$, $y$ and $k$. If $v$ is an $f$-rare integer and $a$ is the least element of $X_v$, then by substituting $y=a-f(x)$ in the above, we see that

$$f(x+k\cdot(a-f(x)))-f(x)+a\in X_v$$

for all integers $x$ and $k$, so that in particular

$$f(x+k\cdot(a-f(x)))\geqslant f(x)$$

for all integers $x$ and $k$, by assumption on $a$. This says that on the (possibly degenerate) arithmetic progression through $x$ with common difference $a-f(x)$, the function $f$ attains its minimal value at $x$.

Repeating the same argument with $a$ replaced by the greatest element $b$ of $X_v$ shows that

$$f(x+k\cdot(b-f(x)))\leqslant f(x)$$

for all integers $x$ and $k$. Combined with the above inequality, we therefore have

$$f(x+k\cdot(a-f(x))\cdot(b-f(x)))=f(x)\tag{†}$$

for all integers $x$ and $k$.

Thus if $f(x)\ne a,b$, then the set $X_{f(x)}$ contains a nondegenerate arithmetic progression, so is infinite. So the only possible $f$-rare integers are $a$ and $b$.

In particular, the $f$-rare integer $v$ we started with must be one of $a$ or $b$, so that $f(v)=f(a)=f(b)=v$. This means that there cannot be any other $f$-rare integers $v'$, as they would on the one hand have to be either $a$ or $b$, and on the other would have to satisfy $f(v')=v'$. Thus $v$ is the unique $f$-rare integer.

### Comment 1

If $f$ is a solution to the functional equation, then so too is any conjugate of $f$ by a translation, i.e. any function $x\mapsto f(x+n)-n$ for an integer $n$. Thus in proving part (B), one is free to consider only functions $f$ for which $0$ is $f$-rare, as in the following solution.


## Solution-2

*Solution 2, part (B) only.*

Suppose $v$ is $f$-rare, and let $a$ and $b$ be the least and greatest elements of $X_v$, respectively. Substituting $x=v$ and $y=a-v$ into the equation shows that

$$f(v)-v+a\in X_v$$

and in particular $f(v)\geqslant v$. Repeating the same argument with $x=v$ and $y=b-v$ shows that $f(v)\leqslant v$, and hence $f(v)=v$.

Suppose now that $v'$ is a second $f$-rare integer. We may assume that $v=0$ (see Comment 1). We’ve seen that $f(v')=v'$; we claim that in fact $f(kv')=v'$ for all positive integers $k$. This gives a contradiction unless $v'=v=0$.

This claim is proved by induction on $k$. Supposing it to be true for $k$, we substitute $y=kv'$ and $x=0$ into the functional equation to yield

$$f((k+1)v')=f(f(0)+kv')=f(kv')=v'$$

using that $f(0)=0$. This completes the induction, and hence the proof.

### Comment 2

There are many functions $f$ satisfying the functional equation for which there is an $f$-rare integer. For instance, one may generalise the construction in part (A) of Solution 1 by taking a sequence $1=a_0,a_1,a_2,\ldots$ of positive integers with each $a_i$ a proper divisor of $a_{i+1}$ and choosing arbitrary functions $f_i:(\mathbb{Z}/a_i\mathbb{Z})\setminus\{0\}\to a_i\mathbb{Z}\setminus\{0\}$ from the nonzero residue classes modulo $a_i$ to the nonzero multiples of $a_i$. One then defines a function $f:\mathbb{Z}\to\mathbb{Z}$ by

$$f(x):=\begin{cases}
f_{i+1}(x\bmod a_{i+1}), & \text{if }a_i\mid x\text{ but }a_{i+1}\nmid x;\\
0, & \text{if }x=0.
\end{cases}$$

If one writes $v(x)$ for the largest $i$ such that $a_i\mid x$ (with $v(0)=\infty$), then it is easy to verify the functional equation for $f$ separately in the two cases $v(y)>v(x)$ and $v(x)\geqslant v(y)$. Hence this $f$ satisfies the functional equation and $0$ is an $f$-rare integer.

### Comment 3

In fact, if $v$ is an $f$-rare integer for an $f$ satisfying the functional equation, then its fibre $X_v=\{v\}$ must be a singleton. We may assume without loss of generality that $v=0$. We’ve already seen in Solution 1 that $0$ is either the greatest or least element of $X_0$; replacing $f$ with the function $x\mapsto-f(-x)$ if necessary, we may assume that $0$ is the least element of $X_0$. We write $b$ for the largest element of $X_0$, supposing for contradiction that $b>0$, and write $N=(2b)!$.

It now follows from $(*)$ that we have

$$f(f(Nb)+b)=f(f(0)+b)=f(b)=0,$$

from which we see that $f(Nb)+b\in X_0\subseteq[0,b]$. It follows that $f(Nb)\in[-b,0)$, since by construction $Nb\notin X_v$. Now it follows that $(f(Nb)-0)\cdot(f(Nb)-b)$ is a divisor of $N$, so from $(\dagger)$ we see that $f(Nb)=f(0)=0$. This yields the desired contradiction.



# <lo-sample/> WW.IMOSHL.2019.C1

The infinite sequence $a_0, a_1, a_2, \ldots$ of (not necessarily different) integers has the following properties: $0 \leqslant a_i \leqslant i$ for all integers $i \geqslant 0$, and

$$
\binom{k}{a_0}+\binom{k}{a_1}+\cdots+\binom{k}{a_k}=2^k
$$

for all integers $k \geqslant 0$.

Prove that all integers $N \geqslant 0$ occur in the sequence (that is, for all $N \geqslant 0$, there exists $i \geqslant 0$ with $a_i=N$).

<small>

* domain:Comb
* source:Netherlands
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We prove by induction on $k$ that every initial segment of the sequence, $a_0,a_1,\ldots,a_k$, consists of the following elements (counted with multiplicity, and not necessarily in order), for some $\ell \geqslant 0$ with $2\ell \leqslant k+1$:

$$
0,1,\ldots,\ell-1,\quad 0,1,\ldots,k-\ell.
$$

For $k=0$ we have $a_0=0$, which is of this form. Now suppose that for $k=m$ the elements $a_0,a_1,\ldots,a_m$ are $0,0,1,1,2,2,\ldots,\ell-1,\ell-1,\ell,\ell+1,\ldots,m-\ell-1,m-\ell$ for some $\ell$ with $0 \leqslant 2\ell \leqslant m+1$. It is given that

$$
\binom{m+1}{a_0}+\binom{m+1}{a_1}+\cdots+\binom{m+1}{a_m}+\binom{m+1}{a_{m+1}}=2^{m+1},
$$

which becomes

$$
\begin{aligned}
&\left(\binom{m+1}{0}+\binom{m+1}{1}+\cdots+\binom{m+1}{\ell-1}\right)\\
&\qquad+\left(\binom{m+1}{0}+\binom{m+1}{1}+\cdots+\binom{m+1}{m-\ell}\right)+\binom{m+1}{a_{m+1}}=2^{m+1},
\end{aligned}
$$

or, using $\binom{m+1}{i}=\binom{m+1}{m+1-i}$, that

$$
\begin{aligned}
&\left(\binom{m+1}{0}+\binom{m+1}{1}+\cdots+\binom{m+1}{\ell-1}\right)\\
&\qquad+\left(\binom{m+1}{m+1}+\binom{m+1}{m}+\cdots+\binom{m+1}{\ell+1}\right)+\binom{m+1}{a_{m+1}}=2^{m+1}.
\end{aligned}
$$

On the other hand, it is well known that

$$
\binom{m+1}{0}+\binom{m+1}{1}+\cdots+\binom{m+1}{m+1}=2^{m+1},
$$

and so, by subtracting, we get

$$
\binom{m+1}{a_{m+1}}=\binom{m+1}{\ell}.
$$

From this, using the fact that the binomial coefficients $\binom{m+1}{i}$ are increasing for $i \leqslant \frac{m+1}{2}$ and decreasing for $i \geqslant \frac{m+1}{2}$, we conclude that either $a_{m+1}=\ell$ or $a_{m+1}=m+1-\ell$. In either case, $a_0,a_1,\ldots,a_{m+1}$ is again of the claimed form, which concludes the induction.

As a result of this description, any integer $N \geqslant 0$ appears as a term of the sequence $a_i$ for some $0 \leqslant i \leqslant 2N$.



# <lo-sample/> WW.IMOSHL.2019.C2

You are given a set of $n$ blocks, each weighing at least $1$; their total weight is $2n$. Prove that for every real number $r$ with $0 \leqslant r \leqslant 2n-2$ you can choose a subset of the blocks whose total weight is at least $r$ but at most $r+2$.

<small>

* domain:Comb
* source:Thailand
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We prove the following more general statement by induction on $n$.

*Claim.* Suppose that you have $n$ blocks, each of weight at least $1$, and of total weight $s \leqslant 2n$. Then for every $r$ with $-2 \leqslant r \leqslant s$, you can choose some of the blocks whose total weight is at least $r$ but at most $r+2$.

*Proof.* The base case $n=1$ is trivial. To prove the inductive step, let $x$ be the largest block weight. Clearly, $x \geqslant s/n$, so $s-x \leqslant \frac{n-1}{n}s \leqslant 2(n-1)$. Hence, if we exclude a block of weight $x$, we can apply the inductive hypothesis to show the claim holds (for this smaller set) for any $-2 \leqslant r \leqslant s-x$. Adding the excluded block to each of those combinations, we see that the claim also holds when $x-2 \leqslant r \leqslant s$. So if $x-2 \leqslant s-x$, then we have covered the whole interval $[-2,s]$. But each block weight is at least $1$, so we have $x-2 \leqslant (s-(n-1))-2=s-(2n-(n-1)) \leqslant s-(s-(n-1)) \leqslant s-x$, as desired.

### Comment

Instead of inducting on sets of blocks with total weight $s \leqslant 2n$, we could instead prove the result only for $s=2n$. We would then need to modify the inductive step to scale up the block weights before applying the induction hypothesis.


## Solution-2

Let $x_1,\ldots,x_n$ be the weights of the blocks in weakly increasing order. Consider the set $S$ of sums of the form $\sum_{j\in J}x_j$ for a subset $J \subseteq \{1,2,\ldots,n\}$. We want to prove that the *mesh* of $S$ – i.e. the largest distance between two adjacent elements – is at most $2$.

For $0 \leqslant k \leqslant n$, let $S_k$ denote the set of sums of the form $\sum_{i\in J}x_i$ for a subset $J \subseteq \{1,2,\ldots,k\}$. We will show by induction on $k$ that the mesh of $S_k$ is at most $2$.

The base case $k=0$ is trivial (as $S_0=\{0\}$). For $k>0$ we have

$$S_k=S_{k-1}\cup (x_k+S_{k-1})$$

(where $(x_k+S_{k-1})$ denotes $\{x_k+s:s\in S_{k-1}\}$), so it suffices to prove that $x_k \leqslant \sum_{j<k}x_j+2$. But if this were not the case, we would have $x_l>\sum_{j<k}x_j+2 \geqslant k+1$ for all $l \geqslant k$, and hence

$$2n=\sum_{j=1}^{n}x_j>(n+1-k)(k+1)+k-1.$$

This rearranges to $n>k(n+1-k)$, which is false for $1 \leqslant k \leqslant n$, giving the desired contradiction.



# <lo-sample/> WW.IMOSHL.2019.C3

Let $n$ be a positive integer. Harry has $n$ coins lined up on his desk, each showing heads or tails. He repeatedly does the following operation: if there are $k$ coins showing heads and $k>0$, then he flips the $k^{\text{th}}$ coin over; otherwise he stops the process. (For example, the process starting with $THT$ would be $THT \to HHT \to HTT \to TTT$, which takes three steps.)

Letting $C$ denote the initial configuration (a sequence of $n$ $H$’s and $T$’s), write $\ell(C)$ for the number of steps needed before all coins show $T$. Show that this number $\ell(C)$ is finite, and determine its average value over all $2^n$ possible initial configurations $C$.

<small>

* domain:Comb
* source:USA
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* answer:The average is $\frac14 n(n+1)$.

</small>

## Solution-1

**Answer:** The average is $\frac14 n(n+1)$.

**Common Preamble**

Throughout all these solutions, we let $E(n)$ denote the desired average value.

**Solution.** We represent the problem using a directed graph $G_n$ whose vertices are the length-$n$ strings of $H$’s and $T$’s. The graph features an edge from each string to its successor (except for $TT\cdots TT$, which has no successor). We will also write $\bar H=T$ and $\bar T=H$.

The graph $G_0$ consists of a single vertex: the empty string. The main claim is that $G_n$ can be described explicitly in terms of $G_{n-1}$:

* We take two copies, $X$ and $Y$, of $G_{n-1}$.

* In $X$, we take each string of $n-1$ coins and just append a $T$ to it. In symbols, we replace $s_1\cdots s_{n-1}$ with $s_1\cdots s_{n-1}T$.

* In $Y$, we take each string of $n-1$ coins, flip every coin, reverse the order, and append an $H$ to it. In symbols, we replace $s_1\cdots s_{n-1}$ with $\bar s_{n-1}\bar s_{n-2}\cdots\bar s_1H$.

* Finally, we add one new edge from $Y$ to $X$, namely $HH\cdots HHH \to HH\cdots HHT$.

We depict $G_4$ below, in a way which indicates this recursive construction:

![](WW.IMOSHL.2019.C3A.png)

We prove the claim inductively. Firstly, $X$ is correct as a subgraph of $G_n$, as the operation on coins is unchanged by an extra $T$ at the end: if $s_1\cdots s_{n-1}$ is sent to $t_1\cdots t_{n-1}$, then $s_1\cdots s_{n-1}T$ is sent to $t_1\cdots t_{n-1}T$.

Next, $Y$ is also correct as a subgraph of $G_n$, as if $s_1\cdots s_{n-1}$ has $k$ occurrences of $H$, then $\bar s_{n-1}\cdots\bar s_1H$ has $(n-1-k)+1=n-k$ occurrences of $H$, and thus (provided that $k>0$), if $s_1\cdots s_{n-1}$ is sent to $t_1\cdots t_{n-1}$, then $\bar s_{n-1}\cdots\bar s_1H$ is sent to $\bar t_{n-1}\cdots\bar t_1H$.

Finally, the one edge from $Y$ to $X$ is correct, as the operation does send $HH\cdots HHH$ to $HH\cdots HHT$.

To finish, note that the sequences in $X$ take an average of $E(n-1)$ steps to terminate, whereas the sequences in $Y$ take an average of $E(n-1)$ steps to reach $HH\cdots H$ and then an additional $n$ steps to terminate. Therefore, we have

$$E(n)=\frac12(E(n-1)+(E(n-1)+n))=E(n-1)+\frac n2.$$

We have $E(0)=0$ from our description of $G_0$. Thus, by induction, we have $E(n)=\frac12(1+\cdots+n)=\frac14n(n+1)$, which in particular is finite.


## Solution-2

**Answer:** The average is $\frac14 n(n+1)$.

**Common Preamble**

Throughout all these solutions, we let $E(n)$ denote the desired average value.

**Solution.** We consider what happens with configurations depending on the coins they start and end with.

* If a configuration starts with $H$, the last $n-1$ coins follow the given rules, as if they were all the coins, until they are all $T$, then the first coin is turned over.

* If a configuration ends with $T$, the last coin will never be turned over, and the first $n-1$ coins follow the given rules, as if they were all the coins.

* If a configuration starts with $T$ and ends with $H$, the middle $n-2$ coins follow the given rules, as if they were all the coins, until they are all $T$. After that, there are $2n-1$ more steps: first coins $1,2,\ldots,n-1$ are turned over in that order, then coins $n,n-1,\ldots,1$ are turned over in that order.

As this covers all configurations, and the number of steps is clearly finite for $0$ or $1$ coins, it follows by induction on $n$ that the number of steps is always finite.

We define $E_{AB}(n)$, where $A$ and $B$ are each one of $H$, $T$ or $*$, to be the average number of steps over configurations of length $n$ restricted to those that start with $A$, if $A$ is not $*$, and that end with $B$, if $B$ is not $*$ (so $*$ represents “either $H$ or $T$”). The above observations tell us that, for $n\geqslant 2$:

* $E_{H*}(n)=E(n-1)+1$.

* $E_{*T}(n)=E(n-1)$.

* $E_{HT}(n)=E(n-2)+1$ (by using both the observations for $H*$ and for $*T$).

* $E_{TH}(n)=E(n-2)+2n-1$.

Now $E_{H*}(n)=\frac12(E_{HH}(n)+E_{HT}(n))$, so $E_{HH}(n)=2E(n-1)-E(n-2)+1$. Similarly, $E_{TT}(n)=2E(n-1)-E(n-2)-1$. So

$$E(n)=\frac14(E_{HT}(n)+E_{HH}(n)+E_{TT}(n)+E_{TH}(n))=E(n-1)+\frac n2.$$

We have $E(0)=0$ and $E(1)=\frac12$, so by induction on $n$ we have $E(n)=\frac14n(n+1)$.


## Solution-3

**Answer:** The average is $\frac14 n(n+1)$.

**Common Preamble**

Throughout all these solutions, we let $E(n)$ denote the desired average value.

**Solution.** Let $H_i$ be the number of heads in positions $1$ to $i$ inclusive (so $H_n$ is the total number of heads), and let $I_i$ be $1$ if the $i^{\text{th}}$ coin is a head, $0$ otherwise. Consider the function

$$t(i)=I_i+2(\min\{i,H_n\}-H_i).$$

We claim that $t(i)$ is the total number of times coin $i$ is turned over (which implies that the process terminates). Certainly $t(i)=0$ when all coins are tails, and $t(i)$ is always a nonnegative integer, so it suffices to show that when the $k^{\text{th}}$ coin is turned over (where $k=H_n$), $t(k)$ goes down by $1$ and all the other $t(i)$ are unchanged. We show this by splitting into cases:

* If $i<k$, $I_i$ and $H_i$ are unchanged, and $\min\{i,H_n\}=i$ both before and after the coin flip, so $t(i)$ is unchanged.
* If $i>k$, $\min\{i,H_n\}=H_n$ both before and after the coin flip, and both $H_n$ and $H_i$ change by the same amount, so $t(i)$ is unchanged.
* If $i=k$ and the coin is heads, $I_i$ goes down by $1$, as do both $\min\{i,H_n\}=H_n$ and $H_i$; so $t(i)$ goes down by $1$.
* If $i=k$ and the coin is tails, $I_i$ goes up by $1$, $\min\{i,H_n\}=i$ is unchanged and $H_i$ goes up by $1$; so $t(i)$ goes down by $1$.

We now need to compute the average value of

$$\sum_{i=1}^{n}t(i)=\sum_{i=1}^{n}I_i+2\sum_{i=1}^{n}\min\{i,H_n\}-2\sum_{i=1}^{n}H_i.$$

The average value of the first term is $\frac12n$, and that of the third term is $-\frac12n(n+1)$. To compute the second term, we sum over choices for the total number of heads, and then over the possible values of $i$, getting

$$2^{1-n}\sum_{j=0}^{n}\binom{n}{j}\sum_{i=1}^{n}\min\{i,j\}=2^{1-n}\sum_{j=0}^{n}\binom{n}{j}\left(nj-\binom{j}{2}\right).$$

Now, in terms of trinomial coefficients,

$$\sum_{j=0}^{n}j\binom{n}{j}=\sum_{j=1}^{n}\binom{n}{n-j,j-1,1}=n\sum_{j=0}^{n-1}\binom{n-1}{j}=2^{n-1}n$$

and

$$\sum_{j=0}^{n}\binom{j}{2}\binom{n}{j}=\sum_{j=2}^{n}\binom{n}{n-j,j-2,2}=\binom{n}{2}\sum_{j=0}^{n-2}\binom{n-2}{j}=2^{n-2}\binom{n}{2}.$$

So the second term above is

$$2^{1-n}\left(2^{n-1}n^2-2^{n-2}\binom{n}{2}\right)=n^2-\frac{n(n-1)}4,$$

and the required average is

$$E(n)=\frac12n+n^2-\frac{n(n-1)}4-\frac12n(n+1)=\frac{n(n+1)}4.$$


## Solution-4

**Answer:** The average is $\frac14 n(n+1)$.

**Common Preamble**

Throughout all these solutions, we let $E(n)$ denote the desired average value.

**Solution.** Harry has built a Turing machine to flip the coins for him. The machine is initially positioned at the $k^{\text{th}}$ coin, where there are $k$ heads (and the position before the first coin is considered to be the $0^{\text{th}}$ coin). The machine then moves according to the following rules, stopping when it reaches the position before the first coin: if the coin at its current position is $H$, it flips the coin and moves to the previous coin, while if the coin at its current position is $T$, it flips the coin and moves to the next position.

Consider the maximal sequences of consecutive moves in the same direction. Suppose the machine has $a$ consecutive moves to the next coin, before a move to the previous coin. After those $a$ moves, the $a$ coins flipped in those moves are all heads, as is the coin the machine is now at, so at least the next $a+1$ moves will all be moves to the previous coin. Similarly, $a$ consecutive moves to the previous coin are followed by at least $a+1$ consecutive moves to the next coin. There cannot be more than $n$ consecutive moves in the same direction, so this proves that the process terminates (with a move from the first coin to the position before the first coin).

Thus we have a (possibly empty) sequence $a_1<\cdots<a_t\leqslant n$ giving the lengths of maximal sequences of consecutive moves in the same direction, where the final $a_t$ moves must be moves to the previous coin, ending before the first coin. We claim there is a bijection between initial configurations of the coins and such sequences. This gives

$$E(n)=\frac12(1+2+\cdots+n)=\frac{n(n+1)}4$$

as required, since each $i$ with $1\leqslant i\leqslant n$ will appear in half of the sequences, and will contribute $i$ to the number of moves when it does.

To see the bijection, consider following the sequence of moves backwards, starting with the machine just before the first coin and all coins showing tails. This certainly determines a unique configuration of coins that could possibly correspond to the given sequence. Furthermore, every coin flipped as part of the $a_j$ consecutive moves is also flipped as part of all subsequent sequences of $a_k$ consecutive moves, for all $k>j$, meaning that, as we follow the moves backwards, each coin is always in the correct state when flipped to result in a move in the required direction. (Alternatively, since there are $2^n$ possible configurations of coins and $2^n$ possible such ascending sequences, the fact that the sequence of moves determines at most one configuration of coins, and thus that there is an injection from configurations of coins to such ascending sequences, is sufficient for it to be a bijection, without needing to show that coins are in the right state as we move backwards.)


## Solution-5

**Answer:** The average is $\frac14 n(n+1)$.

**Common Preamble**

Throughout all these solutions, we let $E(n)$ denote the desired average value.

**Solution.** We explicitly describe what happens with an arbitrary sequence $C$ of $n$ coins. Suppose that $C$ contain $k$ heads at positions $1\leqslant c_1<c_2<\cdots<c_k\leqslant n$.

Let $i$ be the minimal index such that $c_i\geqslant k$. Then the first few steps will consist of turning over the $k^{\mathrm{th}}$, $(k+1)^{\mathrm{th}}$, $\ldots$, $c_i^{\mathrm{th}}$, $(c_i-1)^{\mathrm{th}}$, $(c_i-2)^{\mathrm{th}}$, $\ldots$, $k^{\mathrm{th}}$ coins in this order. After that we get a configuration with $k-1$ heads at the same positions as in the initial one, except for $c_i$. This part of the process takes $2(c_i-k)+1$ steps.

After that, the process acts similarly; by induction on the number of heads we deduce that the process ends. Moreover, if the $c_i$ disappear in order $c_{i_1},\ldots,c_{i_k}$, the whole process takes

$$\ell(C)=\sum_{j=1}^{k}\bigl(2(c_{i_j}-(k+1-j))+1\bigr)=2\sum_{j=1}^{k}c_j-2\sum_{j=1}^{k}(k+1-j)+k=2\sum_{j=1}^{k}c_j-k^2$$

steps.

Now let us find the total value $S_k$ of $\ell(C)$ over all $\binom{n}{k}$ configurations with exactly $k$ heads. To sum up the above expression over those, notice that each number $1\leqslant i\leqslant n$ appears as $c_j$ exactly $\binom{n-1}{k-1}$ times. Thus

$$\begin{aligned}
S_k&=2\binom{n-1}{k-1}\sum_{i=1}^{n}i-\binom{n}{k}k^2
=2\frac{(n-1)\cdots(n-k+1)}{(k-1)!}\cdot\frac{n(n+1)}2-\frac{n\cdots(n-k+1)}{k!}k^2\\
&=\frac{n(n-1)\cdots(n-k+1)}{(k-1)!}\bigl((n+1)-k\bigr)
=n(n-1)\binom{n-2}{k-1}+n\binom{n-1}{k-1}.
\end{aligned}$$

Therefore, the total value of $\ell(C)$ over all configurations is

$$\sum_{k=1}^{n}S_k=n(n-1)\sum_{k=1}^{n}\binom{n-2}{k-1}+n\sum_{k=1}^{n}\binom{n-1}{k-1}=n(n-1)2^{n-2}+n2^{n-1}=2^n\frac{n(n+1)}4.$$

Hence the required average is $E(n)=\frac{n(n+1)}4$.



# <lo-sample/> WW.IMOSHL.2019.C4

On a flat plane in Camelot, King Arthur builds a labyrinth $\mathcal L$ consisting of $n$ walls, each of which is an infinite straight line. No two walls are parallel, and no three walls have a common point. Merlin then paints one side of each wall entirely red and the other side entirely blue.

At the intersection of two walls there are four corners: two diagonally opposite corners where a red side and a blue side meet, one corner where two red sides meet, and one corner where two blue sides meet. At each such intersection, there is a two-way door connecting the two diagonally opposite corners at which sides of different colours meet.

After Merlin paints the walls, Morgana then places some knights in the labyrinth. The knights can walk through doors, but cannot walk through walls.

Let $k(\mathcal L)$ be the largest number $k$ such that, no matter how Merlin paints the labyrinth $\mathcal L$, Morgana can always place at least $k$ knights such that no two of them can ever meet. For each $n$, what are all possible values for $k(\mathcal L)$, where $\mathcal L$ is a labyrinth with $n$ walls?

<small>

* domain:Comb
* source:Canada
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The only possible value of $k$ is $k=n+1$, no matter what shape the labyrinth is.

</small>

## Solution-1

**Answer:** The only possible value of $k$ is $k=n+1$, no matter what shape the labyrinth is.

First we show by induction that the $n$ walls divide the plane into $\binom{n+1}{2}+1$ regions. The claim is true for $n=0$ as, when there are no walls, the plane forms a single region. When placing the $n^{\text{th}}$ wall, it intersects each of the $n-1$ other walls exactly once and hence splits each of $n$ of the regions formed by those other walls into two regions. By the induction hypothesis, this yields $\left(\binom n2+1\right)+n=\binom{n+1}{2}+1$ regions, proving the claim.

Now let $G$ be the graph with vertices given by the $\binom{n+1}{2}+1$ regions, and with two regions connected by an edge if there is a door between them.

We now show that no matter how Merlin paints the $n$ walls, Morgana can place at least $n+1$ knights. No matter how the walls are painted, there are exactly $\binom n2$ intersection points, each of which corresponds to a single edge in $G$. Consider adding the edges of $G$ sequentially and note that each edge reduces the number of connected components by at most one. Therefore the number of connected components of $G$ is at least $\binom{n+1}{2}+1-\binom n2=n+1$. If Morgana places a knight in regions corresponding to different connected components of $G$, then no two knights can ever meet.

Now we give a construction showing that, no matter what shape the labyrinth is, Merlin can colour it such that there are exactly $n+1$ connected components, allowing Morgana to place at most $n+1$ knights.

First, we choose a coordinate system on the labyrinth so that none of the walls run due north-south, or due east-west. We then have Merlin paint the west face of each wall red, and the east face of each wall blue. We label the regions according to how many walls the region is on the east side of: the labels are integers between $0$ and $n$.

We claim that, for each $i$, the regions labelled $i$ are connected by doors. First, we note that for each $i$ with $0\leqslant i\leqslant n$ there is a unique region labelled $i$ which is unbounded to the north.

Now, consider a knight placed in some region with label $i$, and ask them to walk north (moving east or west by following the walls on the northern sides of regions, as needed). This knight will never get stuck: each region is convex, and so, if it is bounded to the north, it has a single northernmost vertex with a door northwards to another region with label $i$.

Eventually it will reach a region which is unbounded to the north, which will be the unique such region with label $i$. Hence every region with label $i$ is connected to this particular region, and so all regions with label $i$ are connected to each other.

As a result, there are exactly $n+1$ connected components, and Morgana can place at most $n+1$ knights.

### Comment

Variations on this argument exist: some of them capture more information, and some of them capture less information, about the connected components according to this system of numbering.

For example, it can be shown that the unbounded regions are numbered $0,1,\ldots,n-1,n,n-1,\ldots,1$ as one cycles around them, that the regions labelled $0$ and $n$ are the only regions in their connected components, and that each other connected component forms a single chain running between the two unbounded ones. It is also possible to argue that the regions are acyclic without revealing much about their structure.


## Solution-2

**Answer:** The only possible value of $k$ is $k=n+1$, no matter what shape the labyrinth is.

We give another description of a strategy for Merlin to paint the walls so that Morgana can place no more than $n+1$ knights.

Merlin starts by building a labyrinth of $n$ walls of his own design. He places walls in turn with increasing positive gradients, placing each so far to the right that all intersection points of previously-placed lines lie to the left of it. He paints each in such a way that blue is on the left and red is on the right.

For example, here is a possible sequence of four such lines $\ell_1,\ell_2,\ell_3,\ell_4$:

![](WW.IMOSHL.2019.C4A.png)

We say that a region is “on the right” if it has $x$-coordinate unbounded above (note that if we only have one wall, then both regions are on the right). We claim inductively that, after placing $n$ lines, there are $n+1$ connected components in the resulting labyrinth, each of which contains exactly one region on the right. This is certainly true after placing $0$ lines, as then there is only one region (and hence one connected component) and it is on the right.

When placing the $n^{\text{th}}$ line, it then cuts every one of the $n-1$ previously placed lines, and since it is to the right of all intersection points, the regions it cuts are exactly the $n$ regions on the right.

![](WW.IMOSHL.2019.C4B.png)

The addition of this line leaves all previous connected components with exactly one region on the right, and creates a new connected component containing exactly one region, and that region is also on the right. As a result, by induction, this particular labyrinth will have $n+1$ connected components.

Having built this labyrinth, Merlin then moves the walls one-by-one (by a sequence of continuous translations and rotations of lines) into the proper position of the given labyrinth, in such a way that no two lines ever become parallel.

The only time the configuration is changed is when one wall is moved through an intersection point of two others:

![](WW.IMOSHL.2019.C4C.png)

![](WW.IMOSHL.2019.C4D.png)

Note that all moves really do switch between two configurations like this: all sets of three lines have this colour configuration initially, and the rules on rotations mean they are preserved (in particular, we cannot create three lines creating a triangle with three red edges inwards, or three blue edges inwards).

However, as can be seen, such a move preserves the number of connected components, so in the painting this provides for Arthur’s actual labyrinth, Morgana can still only place at most $n+1$ knights.

### Comment

While these constructions are superficially distinct, they in fact result in the same colourings for any particular labyrinth. In fact, using the methods of Solution 2, it is possible to show that these are the only colourings that result in exactly $n+1$ connected components.



# <lo-sample/> WW.IMOSHL.2019.C5

On a certain social network, there are $2019$ users, some pairs of which are friends, where friendship is a symmetric relation. Initially, there are $1010$ people with $1009$ friends each and $1009$ people with $1010$ friends each. However, the friendships are rather unstable, so events of the following kind may happen repeatedly, one at a time:

Let $A$, $B$, and $C$ be people such that $A$ is friends with both $B$ and $C$, but $B$ and $C$ are not friends; then $B$ and $C$ become friends, but $A$ is no longer friends with them.

Prove that, regardless of the initial friendships, there exists a sequence of such events after which each user is friends with at most one other user.

<small>

* domain:Comb
* source:Croatia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

The problem has an obvious rephrasing in terms of graph theory. One is given a graph $G$ with $2019$ vertices, $1010$ of which have degree $1009$ and $1009$ of which have degree $1010$. One is allowed to perform operations on $G$ of the following kind:

Suppose that vertex $A$ is adjacent to two distinct vertices $B$ and $C$ which are not adjacent to each other. Then one may remove the edges $AB$ and $AC$ from $G$ and add the edge $BC$ into $G$.

Call such an operation a *refriending*. One wants to prove that, via a sequence of such refriendings, one can reach a graph which is a disjoint union of single edges and vertices.

All of the solutions presented below will use this reformulation.

**Solution.** Note that the given graph is connected, since the total degree of any two vertices is at least $2018$ and hence they are either adjacent or have at least one neighbour in common. Hence the given graph satisfies the following condition:

$$\begin{gathered}
\text{Every connected component of }G\text{ with at least three vertices is not complete}\\
\text{and has a vertex of odd degree.}
\end{gathered}\tag{1}$$

We will show that if a graph $G$ satisfies condition $(1)$ and has a vertex of degree at least $2$, then there is a refriending on $G$ that preserves condition $(1)$. Since refriendings decrease the total number of edges of $G$, by using a sequence of such refriendings, we must reach a graph $G$ with maximal degree at most $1$, so we are done.

![](WW.IMOSHL.2019.C5A.png)

Pick a vertex $A$ of degree at least $2$ in a connected component $G'$ of $G$. Since no component of $G$ with at least three vertices is complete we may assume that not all of the neighbours of $A$ are adjacent to one another. (For example, pick a maximal complete subgraph $K$ of $G'$. Some vertex $A$ of $K$ has a neighbour outside $K$, and this neighbour is not adjacent to every vertex of $K$ by maximality.) Removing $A$ from $G$ splits $G'$ into smaller connected components $G_1,\ldots,G_k$ (possibly with $k=1$), to each of which $A$ is connected by at least one edge. We divide into several cases.

*Case 1: $k\geqslant 2$ and $A$ is connected to some $G_i$ by at least two edges.*

Choose a vertex $B$ of $G_i$ adjacent to $A$, and a vertex $C$ in another component $G_j$ adjacent to $A$. The vertices $B$ and $C$ are not adjacent, and hence removing edges $AB$ and $AC$ and adding in edge $BC$ does not disconnect $G'$. It is easy to see that this preserves the condition, since the refriending does not change the parity of the degrees of vertices.

*Case 2: $k\geqslant 2$ and $A$ is connected to each $G_i$ by exactly one edge.*

Consider the induced subgraph on any $G_i$ and the vertex $A$. The vertex $A$ has degree $1$ in this subgraph; since the number of odd-degree vertices of a graph is always even, we see that $G_i$ has a vertex of odd degree (in $G$). Thus if we let $B$ and $C$ be any distinct neighbours of $A$, then removing edges $AB$ and $AC$ and adding in edge $BC$ preserves the above condition: the refriending creates two new components, and if either of these components has at least three vertices, then it cannot be complete and must contain a vertex of odd degree (since each $G_i$ does).

*Case 3: $k=1$ and $A$ is connected to $G_1$ by at least three edges.*

By assumption, $A$ has two neighbours $B$ and $C$ which are not adjacent to one another. Removing edges $AB$ and $AC$ and adding in edge $BC$ does not disconnect $G'$. We are then done as in Case $1$.

*Case 4: $k=1$ and $A$ is connected to $G_1$ by exactly two edges.*

Let $B$ and $C$ be the two neighbours of $A$, which are not adjacent. Removing edges $AB$ and $AC$ and adding in edge $BC$ results in two new components: one consisting of a single vertex; and the other containing a vertex of odd degree. We are done unless this second component would be a complete graph on at least $3$ vertices. But in this case, $G_1$ would be a complete graph minus the single edge $BC$, and hence has at least $4$ vertices since $G'$ is not a $4$-cycle. If we let $D$ be a third vertex of $G_1$, then removing edges $BA$ and $BD$ and adding in edge $AD$ does not disconnect $G'$. We are then done as in Case $1$.

![](WW.IMOSHL.2019.C5B.png)

### Comment

In fact, condition $1$ above *precisely* characterises those graphs which can be reduced to a graph of maximal degree $\leqslant 1$ by a sequence of refriendings.


## Solution-2

**Common Preamble**

The problem has an obvious rephrasing in terms of graph theory. One is given a graph $G$ with $2019$ vertices, $1010$ of which have degree $1009$ and $1009$ of which have degree $1010$. One is allowed to perform operations on $G$ of the following kind:

Suppose that vertex $A$ is adjacent to two distinct vertices $B$ and $C$ which are not adjacent to each other. Then one may remove the edges $AB$ and $AC$ from $G$ and add the edge $BC$ into $G$.

Call such an operation a *refriending*. One wants to prove that, via a sequence of such refriendings, one can reach a graph which is a disjoint union of single edges and vertices.

All of the solutions presented below will use this reformulation.

**Solution.** As in the previous solution, note that a refriending preserves the property that a graph has a vertex of odd degree and (trivially) the property that it is not complete; note also that our initial graph is connected. We describe an algorithm to reduce our initial graph to a graph of maximal degree at most $1$, proceeding in two steps.

*Step 1: There exists a sequence of refriendings reducing the graph to a tree.*

*Proof.* Since the number of edges decreases with each refriending, it suffices to prove the following: as long as the graph contains a cycle, there exists a refriending such that the resulting graph is still connected. We will show that the graph in fact contains a cycle $Z$ and vertices $A,B,C$ such that $A$ and $B$ are adjacent in the cycle $Z$, $C$ is not in $Z$, and is adjacent to $A$ but not $B$. Removing edges $AB$ and $AC$ and adding in edge $BC$ keeps the graph connected, so we are done.

![](WW.IMOSHL.2019.C5C.png)

To find this cycle $Z$ and vertices $A,B,C$, we pursue one of two strategies. If the graph contains a triangle, we consider a largest complete subgraph $K$, which thus contains at least three vertices. Since the graph itself is not complete, there is a vertex $C$ not in $K$ connected to a vertex $A$ of $K$. By maximality of $K$, there is a vertex $B$ of $K$ not connected to $C$, and hence we are done by choosing a cycle $Z$ in $K$ through the edge $AB$.

![](WW.IMOSHL.2019.C5D.png)

If the graph is triangle-free, we consider instead a smallest cycle $Z$. This cycle cannot be Hamiltonian (i.e. it cannot pass through every vertex of the graph), since otherwise by minimality the graph would then have no other edges, and hence would have even degree at every vertex. We may thus choose a vertex $C$ not in $Z$ adjacent to a vertex $A$ of $Z$. Since the graph is triangle-free, it is not adjacent to any neighbour $B$ of $A$ in $Z$, and we are done.

*Step 2: Any tree may be reduced to a disjoint union of single edges and vertices by a sequence of refriendings.*

*Proof.* The refriending preserves the property of being acyclic. Hence, after applying a sequence of refriendings, we arrive at an acyclic graph in which it is impossible to perform any further refriendings. The maximal degree of any such graph is $1$: if it had a vertex $A$ with two neighbours $B,C$, then $B$ and $C$ would necessarily be nonadjacent since the graph is cycle-free, and so a refriending would be possible. Thus we reach a graph with maximal degree at most $1$ as desired.



# <lo-sample/> WW.IMOSHL.2019.C6

Let $n>1$ be an integer. Suppose we are given $2n$ points in a plane such that no three of them are collinear. The points are to be labelled $A_1, A_2, \ldots, A_{2n}$ in some order. We then consider the $2n$ angles $\angle A_1A_2A_3$, $\angle A_2A_3A_4$, $\ldots$, $\angle A_{2n-2}A_{2n-1}A_{2n}$, $\angle A_{2n-1}A_{2n}A_1$, $\angle A_{2n}A_1A_2$. We measure each angle in the way that gives the smallest positive value (i.e. between $0^\circ$ and $180^\circ$). Prove that there exists an ordering of the given points such that the resulting $2n$ angles can be separated into two groups with the sum of one group of angles equal to the sum of the other group.

<small>

* domain:Comb
* source:USA
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

### Comment

The first three solutions all use the same construction involving a line separating the points into groups of $n$ points each, but give different proofs that this construction works. Although Solution 1 is very short, the Problem Selection Committee does not believe any of the solutions is easy to find and thus rates this as a problem of medium difficulty.

## Solution-1

Let $\ell$ be a line separating the points into two groups ($L$ and $R$) with $n$ points in each. Label the points $A_1, A_2, \ldots, A_{2n}$ so that $L=\{A_1,A_3,\ldots,A_{2n-1}\}$. We claim that this labelling works.

Take a line $s=A_{2n}A_1$.

(a) Rotate $s$ around $A_1$ until it passes through $A_2$; the rotation is performed in a direction such that $s$ is never parallel to $\ell$.

(b) Then rotate the new $s$ around $A_2$ until it passes through $A_3$ in a similar manner.

(c) Perform $2n-2$ more such steps, after which $s$ returns to its initial position.

The total (directed) rotation angle $\Theta$ of $s$ is clearly a multiple of $180^\circ$. On the other hand, $s$ was never parallel to $\ell$, which is possible only if $\Theta=0$. Now it remains to partition all the $2n$ angles into those where $s$ is rotated anticlockwise, and the others.


## Solution-2

When tracing a cyclic path through the $A_i$ in order, with straight line segments between consecutive points, let $\theta_i$ be the exterior angle at $A_i$, with a sign convention that it is positive if the path turns left and negative if the path turns right. Then $\sum_{i=1}^{2n}\theta_i=360k^\circ$ for some integer $k$. Let $\phi_i=\angle A_{i-1}A_iA_{i+1}$ (indices mod $2n$), defined as in the problem; thus $\phi_i=180^\circ-|\theta_i|$.

Let $L$ be the set of $i$ for which the path turns left at $A_i$ and let $R$ be the set for which it turns right. Then $S=\sum_{i\in L}\phi_i-\sum_{i\in R}\phi_i=(180(|L|-|R|)-360k)^\circ$, which is a multiple of $360^\circ$ since the number of points is even. We will show that the points can be labelled such that $S=0$, in which case $L$ and $R$ satisfy the required condition of the problem.

Note that the value of $S$ is defined for a slightly larger class of configurations: it is OK for two points to coincide, as long as they are not consecutive, and OK for three points to be collinear, as long as $A_i$, $A_{i+1}$ and $A_{i+2}$ do not appear on a line *in that order*. In what follows it will be convenient, although not strictly necessary, to consider such configurations.

Consider how $S$ changes if a single one of the $A_i$ is moved along some straight-line path (not passing through any $A_j$ and not lying on any line $A_jA_k$, but possibly crossing such lines). Because $S$ is a multiple of $360^\circ$, and the angles change continuously, $S$ can only change when a point moves between $R$ and $L$. Furthermore, if $\phi_j=0$ when $A_j$ moves between $R$ and $L$, $S$ is unchanged; it only changes if $\phi_j=180^\circ$ when $A_j$ moves between those sets.

For any starting choice of points, we will now construct a new configuration, with labels such that $S=0$, that can be perturbed into the original one without any $\phi_i$ passing through $180^\circ$, so that $S=0$ for the original configuration with those labels as well.

Take some line such that there are $n$ points on each side of that line. The new configuration has $n$ copies of a single point on each side of the line, and a path that alternates between sides of the line; all angles are $0$, so this configuration has $S = 0$. Perturbing the points into their original positions, while keeping each point on its side of the line, no angle $\phi_i$ can pass through $180^\circ$, because no straight line can go from one side of the line to the other and back. So the perturbation process leaves $S = 0$.

### Comment

More complicated variants of this solution are also possible; for example, a path defined using four quadrants of the plane rather than just two half-planes.


## Solution-3

First, let $\ell$ be a line in the plane such that there are $n$ points on one side and the other $n$ points on the other side. For convenience, assume $\ell$ is horizontal (otherwise, we can rotate the plane). Then we can use the terms “above”, “below”, “left” and “right” in the usual way. We denote the $n$ points above the line in an arbitrary order as $P_1, P_2, \ldots, P_n$, and the $n$ points below the line as $Q_1, Q_2, \ldots, Q_n$.

If we connect $P_i$ and $Q_j$ with a line segment, the line segment will intersect with the line $\ell$. Denote the intersection as $I_{ij}$. If $P_i$ is connected to $Q_j$ and $Q_k$, where $j < k$, then $I_{ij}$ and $I_{ik}$ are two different points, because $P_i$, $Q_j$ and $Q_k$ are not collinear.

Now we define a “sign” for each angle $\angle Q_jP_iQ_k$. Assume $j < k$. We specify that the sign is positive for the following two cases:

* if $i$ is odd and $I_{ij}$ is to the left of $I_{ik}$,
* if $i$ is even and $I_{ij}$ is to the right of $I_{ik}$.

Otherwise the sign of the angle is negative. If $j > k$, then the sign of $\angle Q_jP_iQ_k$ is taken to be the same as for $\angle Q_kP_iQ_j$.

Similarly, we can define the sign of $\angle P_jQ_iP_k$ with $j < k$ (or equivalently $\angle P_kQ_iP_j$). For example, it is positive when $i$ is odd and $I_{ji}$ is to the left of $I_{ki}$.

Henceforth, whenever we use the notation $\angle Q_jP_iQ_k$ or $\angle P_jQ_iP_k$ for a numerical quantity, it is understood to denote either the (geometric) measure of the angle or the negative of this measure, depending on the sign as specified above.

We now have the following important fact for signed angle measures:

$$\angle Q_{i_1}P_kQ_{i_3} = \angle Q_{i_1}P_kQ_{i_2} + \angle Q_{i_2}P_kQ_{i_3} \tag{1}$$

for all points $P_k$, $Q_{i_1}$, $Q_{i_2}$ and $Q_{i_3}$ with $i_1 < i_2 < i_3$. The following figure shows a “natural” arrangement of the points. Equation $(1)$ still holds for any other arrangement, as can be easily verified.

![](WW.IMOSHL.2019.C6A.png)

Similarly, we have

$$\angle P_{i_1}Q_kP_{i_3} = \angle P_{i_1}Q_kP_{i_2} + \angle P_{i_2}Q_kP_{i_3}, \tag{2}$$

for all points $Q_k$, $P_{i_1}$, $P_{i_2}$ and $P_{i_3}$, with $i_1 < i_2 < i_3$.

We are now ready to specify the desired ordering $A_1,\ldots,A_{2n}$ of the points:

* if $i\leqslant n$ is odd, put $A_i=P_i$ and $A_{2n+1-i}=Q_i$;
* if $i\leqslant n$ is even, put $A_i=Q_i$ and $A_{2n+1-i}=P_i$.

For example, for $n=3$ this ordering is $P_1,Q_2,P_3,Q_3,P_2,Q_1$. This sequence alternates between $P$’s and $Q$’s, so the above conventions specify a sign for each of the angles $A_{i-1}A_iA_{i+1}$. We claim that the sum of these $2n$ signed angles equals $0$. If we can show this, it would complete the proof.

We prove the claim by induction. For brevity, we use the notation $\angle P_i$ to denote whichever of the $2n$ angles has its vertex at $P_i$, and $\angle Q_i$ similarly.

First let $n=2$. If the four points can be arranged to form a convex quadrilateral, then the four line segments $P_1Q_1$, $P_1Q_2$, $P_2Q_1$ and $P_2Q_2$ constitute a self-intersecting quadrilateral. We use several figures to illustrate the possible cases.

The following figure is one possible arrangement of the points.

![](WW.IMOSHL.2019.C6B.png)

Then $\angle P_1$ and $\angle Q_1$ are positive, $\angle P_2$ and $\angle Q_2$ are negative, and we have

$$|\angle P_1|+|\angle Q_1|=|\angle P_2|+|\angle Q_2|.$$

With signed measures, we have

$$\angle P_1+\angle Q_1+\angle P_2+\angle Q_2=0. \tag{3}$$

If we switch the labels of $P_1$ and $P_2$, we have the following picture:

![](WW.IMOSHL.2019.C6C.png)

Switching labels $P_1$ and $P_2$ has the effect of flipping the sign of all four angles (as well as swapping the magnitudes on the relabelled points); that is, the new values of $(\angle P_1,\angle P_2,\angle Q_1,\angle Q_2)$ equal the old values of $(-\angle P_2,-\angle P_1,-\angle Q_1,-\angle Q_2)$. Consequently, equation $(3)$ still holds. Similarly, when switching the labels of $Q_1$ and $Q_2$, or both the $P$’s and the $Q$’s, equation $(3)$ still holds.

The remaining subcase of $n=2$ is that one point lies inside the triangle formed by the other three. We have the following picture.

![](WW.IMOSHL.2019.C6D.png)

We have

$$|\angle P_1|+|\angle Q_1|+|\angle Q_2|=|\angle P_2|.$$

and equation $(3)$ holds.

Again, switching the labels for $P$’s or the $Q$’s will not affect the validity of equation $(3)$. Also, if the point lying inside the triangle of the other three is one of the $Q$’s rather than the $P$’s, the result still holds, since our sign convention is preserved when we relabel $Q$’s as $P$’s and vice-versa and reflect across $\ell$.

We have completed the proof of the claim for $n=2$.

Assume the claim holds for $n=k$, and we wish to prove it for $n=k+1$. Suppose we are given our $2(k+1)$ points. First ignore $P_{k+1}$ and $Q_{k+1}$, and form $2k$ angles from $P_1,\ldots,P_k$, $Q_1,\ldots,Q_k$ as in the $n=k$ case. By the induction hypothesis we have

$$\sum_{i=1}^{k}(\angle P_i+\angle Q_i)=0.$$

When we add in the two points $P_{k+1}$ and $Q_{k+1}$, this changes our angles as follows:

* the angle at $P_k$ changes from $\angle Q_{k-1}P_kQ_k$ to $\angle Q_{k-1}P_kQ_{k+1}$;
* the angle at $Q_k$ changes from $\angle P_{k-1}Q_kP_k$ to $\angle P_{k-1}Q_kP_{k+1}$;
* two new angles $\angle Q_kP_{k+1}Q_{k+1}$ and $\angle P_kQ_{k+1}P_{k+1}$ are added.

We need to prove the changes have no impact on the total sum. In other words, we need to prove

$$(\angle Q_{k-1}P_kQ_{k+1}-\angle Q_{k-1}P_kQ_k)+(\angle P_{k-1}Q_kP_{k+1}-\angle P_{k-1}Q_kP_k)+(\angle P_{k+1}+\angle Q_{k+1})=0. \tag{4}$$

In fact, from equations $(1)$ and $(2)$, we have

$$\angle Q_{k-1}P_kQ_{k+1}-\angle Q_{k-1}P_kQ_k=\angle Q_kP_kQ_{k+1},$$

and

$$\angle P_{k-1}Q_kP_{k+1}-\angle P_{k-1}Q_kP_k=\angle P_kQ_kP_{k+1}.$$

Therefore, the left hand side of equation $(4)$ becomes $\angle Q_kP_kQ_{k+1}+\angle P_kQ_kP_{k+1}+\angle Q_kP_{k+1}Q_{k+1}+\angle P_kQ_{k+1}P_{k+1}$, which equals $0$, simply by applying the $n=2$ case of the claim. This completes the induction.


## Solution-4

We shall think instead of the problem as asking us to assign a weight $\pm 1$ to each angle, such that the weighted sum of all the angles is zero.

Given an ordering $A_1,\ldots,A_{2n}$ of the points, we shall assign weights according to the following recipe: walk in order from point to point, and assign the left turns $+1$ and the right turns $-1$. This is the same weighting as in Solution 3, and as in that solution, the weighted sum is a multiple of $360^\circ$.

We now aim to show the following:

*Lemma.* Transposing any two consecutive points in the ordering changes the weighted sum by $\pm 360^\circ$ or $0$.

Knowing that, we can conclude quickly: if the ordering $A_1,\ \ldots,\ A_{2n}$ has weighted angle sum $360k^\circ$, then the ordering $A_{2n},\ \ldots,\ A_1$ has weighted angle sum $-360k^\circ$ (since the angles are the same, but left turns and right turns are exchanged). We can reverse the ordering of $A_1,\ \ldots,\ A_{2n}$ by a sequence of transpositions of consecutive points, and in doing so the weighted angle sum must become zero somewhere along the way.

We now prove that lemma:

*Proof.* Transposing two points amounts to taking a section $A_kA_{k+1}A_{k+2}A_{k+3}$ as depicted, reversing the central line segment $A_{k+1}A_{k+2}$, and replacing its two neighbours with the dotted lines.

![](WW.IMOSHL.2019.C6E.png)

Figure 1: Transposing two consecutive vertices: before (left) and afterwards (right)

In each triangle, we alter the sum by $\pm 180^\circ$. Indeed, using (anticlockwise) directed angles modulo $360^\circ$, we either add or subtract all three angles of each triangle.

Hence both triangles together alter the sum by $\pm 180\pm 180^\circ$, which is $\pm 360^\circ$ or $0$.



# <lo-sample/> WW.IMOSHL.2019.C7

There are $60$ empty boxes $B_1,\ldots,B_{60}$ in a row on a table and an unlimited supply of pebbles. Given a positive integer $n$, Alice and Bob play the following game.

In the first round, Alice takes $n$ pebbles and distributes them into the $60$ boxes as she wishes. Each subsequent round consists of two steps:

(a) Bob chooses an integer $k$ with $1\leqslant k\leqslant 59$ and splits the boxes into the two groups $B_1,\ldots,B_k$ and $B_{k+1},\ldots,B_{60}$.

(b) Alice picks one of these two groups, adds one pebble to each box in that group, and removes one pebble from each box in the other group.

Bob wins if, at the end of any round, some box contains no pebbles. Find the smallest $n$ such that Alice can prevent Bob from winning.

<small>

* domain:Comb
* source:Czech Republic
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

</small>

## Solution-1

*Solution 1 (Alice).*

**Answer:** $n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

**Common Preamble**

We present solutions for the general case of $N>1$ boxes, and write $M=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$ for the claimed answer. For $1\leqslant k<N$, say that Bob makes a *$k$-move* if he splits the boxes into a left group $\{B_1,\ldots,B_k\}$ and a right group $\{B_{k+1},\ldots,B_N\}$. Say that one configuration *dominates* another if it has at least as many pebbles in each box, and say that it *strictly dominates* the other configuration if it also has more pebbles in at least one box. (Thus, if Bob wins in some configuration, he also wins in every configuration that it dominates.)

It is often convenient to consider ‘V-shaped’ configurations; for $1\leqslant i\leqslant N$, let $V_i$ be the configuration where $B_j$ contains $1+|j-i|$ pebbles (i.e. where the $i^{\text{th}}$ box has a single pebble and the numbers increase by one in both directions, so the first box has $i$ pebbles and the last box has $N+1-i$ pebbles). Note that $V_i$ contains $\frac12 i(i+1)+\frac12(N+1-i)(N+2-i)-1$ pebbles. If $i=\left\lceil\frac N2\right\rceil$, this number equals $M$.

Solutions split naturally into a strategy for Alice (starting with $M$ pebbles and showing she can prevent Bob from winning) and a strategy for Bob (showing he can win for any starting configuration with at most $M-1$ pebbles). The following observation is also useful to simplify the analysis of strategies for Bob.

**Observation A.** Consider two consecutive rounds. Suppose that in the first round Bob made a $k$-move and Alice picked the left group, and then in the second round Bob makes an $\ell$-move, with $\ell>k$. We may then assume, without loss of generality, that Alice again picks the left group.

*Proof.* Suppose Alice picks the right group in the second round. Then the combined effect of the two rounds is that each of the boxes $B_{k+1},\ldots,B_\ell$ lost two pebbles (and the other boxes are unchanged). Hence this configuration is strictly dominated by that before the first round, and it suffices to consider only Alice’s other response.

**Solution.** Alice initially distributes pebbles according to $V_{\lceil N/2\rceil}$. Suppose the current configuration of pebbles dominates $V_i$. If Bob makes a $k$-move with $k\geqslant i$ then Alice picks the left group, which results in a configuration that dominates $V_{i+1}$. Likewise, if Bob makes a $k$-move with $k<i$ then Alice picks the right group, which results in a configuration that dominates $V_{i-1}$. Since none of $V_1,\ldots,V_N$ contains an empty box, Alice can prevent Bob from ever winning.


## Solution-2

*Solution 1 (Bob).*

**Answer:** $n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

**Common Preamble**

We present solutions for the general case of $N>1$ boxes, and write $M=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$ for the claimed answer. For $1\leqslant k<N$, say that Bob makes a *$k$-move* if he splits the boxes into a left group $\{B_1,\ldots,B_k\}$ and a right group $\{B_{k+1},\ldots,B_N\}$. Say that one configuration *dominates* another if it has at least as many pebbles in each box, and say that it *strictly dominates* the other configuration if it also has more pebbles in at least one box. (Thus, if Bob wins in some configuration, he also wins in every configuration that it dominates.)

It is often convenient to consider ‘V-shaped’ configurations; for $1\leqslant i\leqslant N$, let $V_i$ be the configuration where $B_j$ contains $1+|j-i|$ pebbles (i.e. where the $i^{\text{th}}$ box has a single pebble and the numbers increase by one in both directions, so the first box has $i$ pebbles and the last box has $N+1-i$ pebbles). Note that $V_i$ contains $\frac12 i(i+1)+\frac12(N+1-i)(N+2-i)-1$ pebbles. If $i=\left\lceil\frac N2\right\rceil$, this number equals $M$.

Solutions split naturally into a strategy for Alice (starting with $M$ pebbles and showing she can prevent Bob from winning) and a strategy for Bob (showing he can win for any starting configuration with at most $M-1$ pebbles). The following observation is also useful to simplify the analysis of strategies for Bob.

**Observation A.** Consider two consecutive rounds. Suppose that in the first round Bob made a $k$-move and Alice picked the left group, and then in the second round Bob makes an $\ell$-move, with $\ell>k$. We may then assume, without loss of generality, that Alice again picks the left group.

*Proof.* Suppose Alice picks the right group in the second round. Then the combined effect of the two rounds is that each of the boxes $B_{k+1},\ldots,B_\ell$ lost two pebbles (and the other boxes are unchanged). Hence this configuration is strictly dominated by that before the first round, and it suffices to consider only Alice’s other response.

**Solution.** The key idea in this solution is the following claim.

*Claim.* If there exist a positive integer $k$ such that there are at least $2k$ boxes that have at most $k$ pebbles each then Bob can force a win.

*Proof.* We ignore the other boxes. First, Bob makes a $k$-move (splits the $2k$ boxes into two groups of $k$ boxes each). Without loss of generality, Alice picks the left group. Then Bob makes a $(k+1)$-move, $\ldots$, a $(2k-1)$-move. By Observation A, we may suppose Alice always picks the left group. After Bob’s $(2k-1)$-move, the rightmost box becomes empty and Bob wins.

Now, we claim that if $n<M$ then either there already exists an empty box, or there exist a positive integer $k$ and $2k$ boxes with at most $k$ pebbles each (and thus Bob can force a win). Otherwise, assume each box contains at least $1$ pebble, and for each $1\leqslant k\leqslant\lfloor\frac N2\rfloor$, at least $N-(2k-1)=N+1-2k$ boxes contain at least $k+1$ pebbles. Summing, there are at least as many pebbles in total as in $V_{\lceil N/2\rceil}$; that is, at least $M$ pebbles, as desired.


## Solution-3

*Solution 2 (Alice).*

**Answer:** $n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

**Common Preamble**

We present solutions for the general case of $N>1$ boxes, and write $M=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$ for the claimed answer. For $1\leqslant k<N$, say that Bob makes a *$k$-move* if he splits the boxes into a left group $\{B_1,\ldots,B_k\}$ and a right group $\{B_{k+1},\ldots,B_N\}$. Say that one configuration *dominates* another if it has at least as many pebbles in each box, and say that it *strictly dominates* the other configuration if it also has more pebbles in at least one box. (Thus, if Bob wins in some configuration, he also wins in every configuration that it dominates.)

It is often convenient to consider ‘V-shaped’ configurations; for $1\leqslant i\leqslant N$, let $V_i$ be the configuration where $B_j$ contains $1+|j-i|$ pebbles (i.e. where the $i^{\text{th}}$ box has a single pebble and the numbers increase by one in both directions, so the first box has $i$ pebbles and the last box has $N+1-i$ pebbles). Note that $V_i$ contains $\frac12 i(i+1)+\frac12(N+1-i)(N+2-i)-1$ pebbles. If $i=\left\lceil\frac N2\right\rceil$, this number equals $M$.

Solutions split naturally into a strategy for Alice (starting with $M$ pebbles and showing she can prevent Bob from winning) and a strategy for Bob (showing he can win for any starting configuration with at most $M-1$ pebbles). The following observation is also useful to simplify the analysis of strategies for Bob.

**Observation A.** Consider two consecutive rounds. Suppose that in the first round Bob made a $k$-move and Alice picked the left group, and then in the second round Bob makes an $\ell$-move, with $\ell>k$. We may then assume, without loss of generality, that Alice again picks the left group.

*Proof.* Suppose Alice picks the right group in the second round. Then the combined effect of the two rounds is that each of the boxes $B_{k+1},\ldots,B_\ell$ lost two pebbles (and the other boxes are unchanged). Hence this configuration is strictly dominated by that before the first round, and it suffices to consider only Alice’s other response.

**Solution.** Let $K=\lfloor\frac N2+1\rfloor$. Alice starts with the boxes in the configuration $V_K$. For each of Bob’s $N-1$ possible choices, consider the subset of rounds in which he makes that choice. In that subset of rounds, Alice alternates between picking the left group and picking the right group; the first time Bob makes that choice, Alice picks the group containing the $K^{\text{th}}$ box. Thus, at any time during the game, the number of pebbles in each box depends only on which choices Bob has made an odd number of times. This means that the number of pebbles in a box could decrease by at most the number of choices for which Alice would have started by removing a pebble from the group containing that box. These numbers are, for each box,

$$\left\lfloor\frac N2\right\rfloor,\left\lfloor\frac N2-1\right\rfloor,\ldots,1,0,1,\ldots,\left\lceil\frac N2-1\right\rceil.$$

These are pointwise less than the numbers of pebbles the boxes started with, meaning that no box ever becomes empty with this strategy.


## Solution-4

*Solution 2 (Bob).*

**Answer:** $n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

**Common Preamble**

We present solutions for the general case of $N>1$ boxes, and write $M=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$ for the claimed answer. For $1\leqslant k<N$, say that Bob makes a *$k$-move* if he splits the boxes into a left group $\{B_1,\ldots,B_k\}$ and a right group $\{B_{k+1},\ldots,B_N\}$. Say that one configuration *dominates* another if it has at least as many pebbles in each box, and say that it *strictly dominates* the other configuration if it also has more pebbles in at least one box. (Thus, if Bob wins in some configuration, he also wins in every configuration that it dominates.)

It is often convenient to consider ‘V-shaped’ configurations; for $1\leqslant i\leqslant N$, let $V_i$ be the configuration where $B_j$ contains $1+|j-i|$ pebbles (i.e. where the $i^{\text{th}}$ box has a single pebble and the numbers increase by one in both directions, so the first box has $i$ pebbles and the last box has $N+1-i$ pebbles). Note that $V_i$ contains $\frac12 i(i+1)+\frac12(N+1-i)(N+2-i)-1$ pebbles. If $i=\left\lceil\frac N2\right\rceil$, this number equals $M$.

Solutions split naturally into a strategy for Alice (starting with $M$ pebbles and showing she can prevent Bob from winning) and a strategy for Bob (showing he can win for any starting configuration with at most $M-1$ pebbles). The following observation is also useful to simplify the analysis of strategies for Bob.

**Observation A.** Consider two consecutive rounds. Suppose that in the first round Bob made a $k$-move and Alice picked the left group, and then in the second round Bob makes an $\ell$-move, with $\ell>k$. We may then assume, without loss of generality, that Alice again picks the left group.

*Proof.* Suppose Alice picks the right group in the second round. Then the combined effect of the two rounds is that each of the boxes $B_{k+1},\ldots,B_\ell$ lost two pebbles (and the other boxes are unchanged). Hence this configuration is strictly dominated by that before the first round, and it suffices to consider only Alice’s other response.

**Solution.** Let $K=\lfloor\frac N2+1\rfloor$. For Bob’s strategy, we consider a configuration $X$ with at most $M-1$ pebbles, and we make use of Observation A. Consider two configurations with $M$ pebbles: $V_K$ and $V_{N+1-K}$ (if $n$ is odd, they are the same configuration; if $n$ is even, one is the reverse of the other). The configuration $X$ has fewer pebbles than $V_K$ in at least one box, and fewer pebbles than $V_{N+1-K}$ in at least one box.

Suppose first that, with respect to one of those configurations (without loss of generality $V_K$), $X$ has fewer pebbles in one of the boxes in the half where they have $1,2,\ldots,\lceil\frac N2\rceil$ pebbles (the right half in $V_K$ if $N$ is even; if $N$ is odd, we can take it to be the right half, without loss of generality, as the configuration is symmetric). Note that the number cannot be fewer in the box with $1$ pebble in $V_K$, because then it would have $0$ pebbles. Bob then does a $K$-move. If Alice picks the right group, the total number of pebbles goes down and we restart Bob’s strategy with a smaller number of pebbles. If Alice picks the left group, Bob follows with a $(K+1)$-move, a $(K+2)$-move, and so on; by Observation A we may assume Alice always picks the left group. But whichever box in the right half had fewer pebbles in $X$ than in $V_K$ ends up with $0$ pebbles at some point in this sequence of moves.

Otherwise, $N$ is even, and for both of those configurations, there are fewer pebbles in $X$ only on the $2,3,\ldots,\frac N2+1$ side. That is, the numbers of pebbles in $X$ are at least

$$\frac N2,\frac N2-1,\ldots,1,1,\ldots,\frac N2 \tag{C}$$

with equality occurring at least once on each side. Bob does an $\frac N2$-move. Whichever group Alice chooses, the total number of pebbles is unchanged, and the side from which pebbles are removed now has a box with fewer pebbles than in $(C)$, so the previous case of Bob’s strategy can now be applied.


## Solution-5

*Solution 3 (Bob).*

**Answer:** $n=960$. In general, if there are $N>1$ boxes, the answer is $n=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$.

**Common Preamble**

We present solutions for the general case of $N>1$ boxes, and write $M=\left\lfloor\frac N2+1\right\rfloor\left\lceil\frac N2+1\right\rceil-1$ for the claimed answer. For $1\leqslant k<N$, say that Bob makes a *$k$-move* if he splits the boxes into a left group $\{B_1,\ldots,B_k\}$ and a right group $\{B_{k+1},\ldots,B_N\}$. Say that one configuration *dominates* another if it has at least as many pebbles in each box, and say that it *strictly dominates* the other configuration if it also has more pebbles in at least one box. (Thus, if Bob wins in some configuration, he also wins in every configuration that it dominates.)

It is often convenient to consider ‘V-shaped’ configurations; for $1\leqslant i\leqslant N$, let $V_i$ be the configuration where $B_j$ contains $1+|j-i|$ pebbles (i.e. where the $i^{\text{th}}$ box has a single pebble and the numbers increase by one in both directions, so the first box has $i$ pebbles and the last box has $N+1-i$ pebbles). Note that $V_i$ contains $\frac12 i(i+1)+\frac12(N+1-i)(N+2-i)-1$ pebbles. If $i=\left\lceil\frac N2\right\rceil$, this number equals $M$.

Solutions split naturally into a strategy for Alice (starting with $M$ pebbles and showing she can prevent Bob from winning) and a strategy for Bob (showing he can win for any starting configuration with at most $M-1$ pebbles). The following observation is also useful to simplify the analysis of strategies for Bob.

**Observation A.** Consider two consecutive rounds. Suppose that in the first round Bob made a $k$-move and Alice picked the left group, and then in the second round Bob makes an $\ell$-move, with $\ell>k$. We may then assume, without loss of generality, that Alice again picks the left group.

*Proof.* Suppose Alice picks the right group in the second round. Then the combined effect of the two rounds is that each of the boxes $B_{k+1},\ldots,B_\ell$ lost two pebbles (and the other boxes are unchanged). Hence this configuration is strictly dominated by that before the first round, and it suffices to consider only Alice’s other response.

**Solution.** For any configuration $C$, define $L(C)$ to be the greatest integer such that, for all $0 \leqslant i \leqslant N-1$, the box $B_{i+1}$ contains at least $L(C)-i$ pebbles. Similarly, define $R(C)$ to be greatest integer such that, for all $0 \leqslant i \leqslant N-1$, the box $B_{N-i}$ contains at least $R(C)-i$ pebbles. (Thus, $C$ dominates the ‘left half’ of $V_{L(C)}$ and the ‘right half’ of $V_{N+1-R(C)}$.) Then $C$ dominates a ‘V-shaped’ configuration if and only if $L(C)+R(C) \geqslant N+1$. Note that if $C$ dominates a V-shaped configuration, it has at least $M$ pebbles.

Now suppose that there are fewer than $M$ pebbles, so we have $L(C)+R(C) \leqslant N$. Then Bob makes an $L(C)$-move (or more generally any move with at least $L(C)$ boxes on the left and $R(C)$ boxes on the right). Let $C'$ be the new configuration, and suppose that no box becomes empty (otherwise Bob has won). If Alice picks the left group, we have $L(C')=L(C)+1$ and $R(C')=R(C)-1$. Otherwise, we have $L(C')=L(C)-1$ and $R(C')=R(C)+1$. In either case, we have $L(C')+R(C') \leqslant N$.

Bob then repeats this strategy, until one of the boxes becomes empty. Since the condition in Observation A holds, we may assume that Alice picks a group on the same side each time. Then one of $L$ and $R$ is strictly decreasing; without loss of generality assume that $L$ strictly decreases. At some point we reach $L=1$. If $B_2$ is still nonempty, then $B_1$ must contain a single pebble. Bob makes a $1$-move, and by Observation A, Alice must (eventually) pick the right group, making this box empty.



# <lo-sample/> WW.IMOSHL.2019.C8

Alice has a map of Wonderland, a country consisting of $n \geqslant 2$ towns. For every pair of towns, there is a narrow road going from one town to the other. One day, all the roads are declared to be “one way” only. Alice has no information on the direction of the roads, but the King of Hearts has offered to help her. She is allowed to ask him a number of questions. For each question in turn, Alice chooses a pair of towns and the King of Hearts tells her the direction of the road connecting those two towns.

Alice wants to know whether there is at least one town in Wonderland with at most one outgoing road. Prove that she can always find out by asking at most $4n$ questions.

<small>

* domain:Comb
* source:Thailand
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

### Comment

This problem could be posed with an explicit statement about points being awarded for weaker bounds $cn$ for some $c > 4$, in the style of IMO 2014 Problem 6.

## Solution-1

We will show Alice needs to ask at most $4n-7$ questions. Her strategy has the following phases. In what follows, $S$ is the set of towns that Alice, so far, does not know to have more than one outgoing road (so initially $|S|=n$).

**Phase 1.** Alice chooses any two towns, say $A$ and $B$. Without loss of generality, suppose that the King of Hearts’ answer is that the road goes from $A$ to $B$.

At the end of this phase, Alice has asked $1$ question.

**Phase 2.** During this phase there is a single (variable) town $T$ that is known to have at least one incoming road but not yet known to have any outgoing roads. Initially, $T$ is $B$. Alice does the following $n-2$ times: she picks a town $X$ she has not asked about before, and asks the direction of the road between $T$ and $X$. If it is from $X$ to $T$, $T$ is unchanged; if it is from $T$ to $X$, $X$ becomes the new choice of town $T$, as the previous $T$ is now known to have an outgoing road.

At the end of this phase, Alice has asked a total of $n-1$ questions. The final town $T$ is not yet known to have any outgoing roads, while every other town has exactly one outgoing road known. The undirected graph of roads whose directions are known is a tree.

**Phase 3.** During this phase, Alice asks about the directions of all roads between $T$ and another town she has not previously asked about, stopping if she finds two outgoing roads from $T$. This phase involves at most $n-2$ questions. If she does not find two outgoing roads from $T$, she has answered her original question with at most $2n-3 \leqslant 4n-7$ questions, so in what follows we suppose that she does find two outgoing roads, asking a total of $k$ questions in this phase, where $2 \leqslant k \leqslant n-2$ (and thus $n \geqslant 4$ for what follows).

For every question where the road goes towards $T$, the town at the other end is removed from $S$ (as it already had one outgoing road known), while the last question resulted in $T$ being removed from $S$. So at the end of this phase, $|S|=n-k+1$, while a total of $n+k-1$ questions have been asked. Furthermore, the undirected graph of roads within $S$ whose directions are known contains no cycles (as $T$ is no longer a member of $S$, all questions asked in this phase involved $T$ and the graph was a tree before this phase started). Every town in $S$ has exactly one outgoing road known (not necessarily to another town in $S$).

**Phase 4.** During this phase, Alice repeatedly picks any pair of towns in $S$ for which she does not know the direction of the road between them. Because every town in $S$ has exactly one outgoing road known, this always results in the removal of one of those two towns from $S$. Because there are no cycles in the graph of roads of known direction within $S$, this can continue until there are at most $2$ towns left in $S$.

If it ends with $t$ towns left, $n-k+1-t$ questions were asked in this phase, so a total of $2n-t$ questions have been asked.

**Phase 5.** During this phase, Alice asks about all the roads from the remaining towns in $S$ that she has not previously asked about. She has definitely already asked about any road between those towns (if $t=2$). She must also have asked in one of the first two phases about at least one other road involving one of those towns (as those phases resulted in a tree with $n>2$ vertices). So she asks at most $t(n-t)-1$ questions in this phase.

At the end of this phase, Alice knows whether any town has at most one outgoing road. If $t=1$, at most $3n-3\leqslant 4n-7$ questions were needed in total, while if $t=2$, at most $4n-7$ questions were needed in total.

### Comment 1

The version of this problem originally submitted asked only for an upper bound of $5n$, which is much simpler to prove. The Problem Selection Committee preferred a version with an asymptotically optimal constant. In the following comment, we will show that the constant is optimal.

### Comment 2

We will show that Alice *cannot* always find out by asking at most $4n-3(\log_2 n)-15$ questions, if $n\geqslant 8$.

To show this, we suppose the King of Hearts is choosing the directions as he goes along, only picking the direction of a road when Alice asks about it for the first time. We provide a strategy for the King of Hearts that ensures that, after the given number of questions, the map is still consistent both with the existence of a town with at most one outgoing road, and with the nonexistence of such a town. His strategy has the following phases. When describing how the King of Hearts’ answer to a question is determined below, we always assume he is being asked about a road for the first time (otherwise, he just repeats his previous answer for that road). This strategy is described throughout in graph-theoretic terms (vertices and edges rather than towns and roads).

**Phase 1.** In this phase, we consider the undirected graph formed by edges whose directions are known. The phase terminates when there are exactly $8$ connected components whose undirected graphs are trees. The following invariant is maintained: in a component with $k$ vertices whose undirected graph is a tree, every vertex has at most $\lfloor\log_2 k\rfloor$ edges into it.

* If the King of Hearts is asked about an edge between two vertices in the same component, or about an edge between two components at least one of which is not a tree, he chooses any direction for that edge arbitrarily.

* If he is asked about an edge between a vertex in component $A$ that has $a$ vertices and is a tree and a vertex in component $B$ that has $b$ vertices and is a tree, suppose without loss of generality that $a\geqslant b$. He then chooses the edge to go from $A$ to $B$. In this case, the new number of edges into any vertex is at most $\max\{\lfloor\log_2 a\rfloor,\lfloor\log_2 b\rfloor+1\}\leqslant\lfloor\log_2(a+b)\rfloor$.

In all cases, the invariant is preserved, and the number of tree components either remains unchanged or goes down by $1$. Assuming Alice does not repeat questions, the process must eventually terminate with $8$ tree components, and at least $n-8$ questions having been asked.

Note that each tree component contains at least one vertex with no outgoing edges. Colour one such vertex in each tree component red.

**Phase 2.** Let $V_1$, $V_2$ and $V_3$ be the three of the red vertices whose components are smallest (so their components together have at most $\lfloor\frac{3}{8}n\rfloor$ vertices, with each component having at most $\lfloor\frac{3}{8}n-2\rfloor$ vertices). Let sets $C_1$, $C_2$, $\ldots$ be the connected components after removing the $V_j$. By construction, there are no edges with known direction between $C_i$ and $C_j$ for $i\ne j$, and there are at least five such components.

If at any point during this phase, the King of Hearts is asked about an edge within one of the $C_i$, he chooses an arbitrary direction. If he is asked about an edge between $C_i$ and $C_j$ for $i\ne j$, he answers so that all edges go from $C_i$ to $C_{i+1}$ and $C_{i+2}$, with indices taken modulo the number of components, and chooses arbitrarily for other pairs. This ensures that all vertices other than the $V_j$ will have more than one outgoing edge.

For edges involving one of the $V_j$ he answers as follows, so as to remain consistent for as long as possible with both possibilities for whether one of those vertices has at most one outgoing edge. Note that as they were red vertices, they have no outgoing edges at the start of this phase. For edges between two of the $V_j$, he answers that the edges go from $V_1$ to $V_2$, from $V_2$ to $V_3$ and from $V_3$ to $V_1$. For edges between $V_j$ and some other vertex, he always answers that the edge goes into $V_j$, except for the last such edge for which he is asked the question for any given $V_j$, for which he answers that the edge goes out of $V_j$. Thus, as long as at least one of the $V_j$ has not had the question answered for all the vertices that are not among the $V_j$, his answers are still compatible both with all vertices having more than one outgoing edge, and with that $V_j$ having only one outgoing edge.

At the start of this phase, each of the $V_j$ has at most $\lceil \log_2 \lfloor \frac{3}{8}n-2\rfloor\rceil < (\log_2 n)-1$ incoming edges. Thus, Alice cannot determine whether some vertex has only one outgoing edge within $3(n-3-((\log_2 n)-1))-1$ questions in this phase; that is, $4n-3(\log_2 n)-15$ questions total.

### Comment 3

We can also improve the upper bound slightly, to $4n-2(\log_2 n)+1$. (We do not know where the precise minimum number of questions lies between $4n-3(\log_2 n)+O(1)$ and $4n-2(\log_2 n)+O(1)$.) Suppose $n\geqslant 5$ (otherwise no questions are required at all).

To do this, we replace Phases $1$ and $2$ of the given solution with a different strategy that also results in a spanning tree where one vertex $V$ is not known to have any outgoing edges, and all other vertices have exactly one outgoing edge known, but where there is more control over the numbers of incoming edges. In Phases $3$ and $4$ we then take more care about the order in which pairs of towns are chosen, to ensure that each of the remaining towns has already had a question asked about at least $\log_2 n+O(1)$ edges.

Define trees $T_m$ with $2^m$ vertices, exactly one of which (the *root*) has no outgoing edges and the rest of which have exactly one outgoing edge, as follows: $T_0$ is a single vertex, while $T_m$ is constructed by joining the roots of two copies of $T_{m-1}$ with an edge in either direction. If $n=2^m$ we can readily ask $n-1$ questions, resulting in a tree $T_m$ for the edges with known direction: first ask about $2^{m-1}$ disjoint pairs of vertices, then about $2^{m-2}$ disjoint pairs of the roots of the resulting $T_1$ trees, and so on. For the general case, where $n$ is not a power of $2$, after $k$ stages of this process we have $\lfloor n/2^k\rfloor$ trees, each of which is like $T_k$ but may have some extra vertices (but, however, a unique root). If there are an even number of trees, then ask about pairs of their roots. If there are an odd number (greater than $1$) of trees, when a single $T_k$ is left over, ask about its root together with that of one of the $T_{k+1}$ trees.

Say $m=\lfloor\log_2 n\rfloor$. The result of that process is a single $T_m$ tree, possibly with some extra vertices but still a unique root $V$. That root has at least $m$ incoming edges, and we may list vertices $V_0,\ldots,V_{m-1}$ with edges to $V$, such that, for all $0\leqslant i<m$, vertex $V_i$ itself has at least $i$ incoming edges.

Now divide the vertices other than $V$ into two parts: $A$ has all vertices at an odd distance from $V$ and $B$ has all the vertices at an even distance from $B$. Both $A$ and $B$ are nonempty; $A$ contains the $V_i$, while $B$ contains a sequence of vertices with at least $0$, $1$, $\ldots$, $m-2$ incoming edges respectively, similar to the $V_i$. There are no edges with known direction within $A$ or within $B$.

In Phase $3$, then ask about edges between $V$ and other vertices: first those in $B$, in order of increasing number of incoming edges to the other vertex, then those in $A$, again in order of increasing number of incoming edges, which involves asking at most $n-1-m$ questions in this phase. If two outgoing edges are not found from $V$, at most $2n-2-m\leqslant 4n-2(\log_2 n)+1$ questions needed to be asked in total, so we suppose that two outgoing edges were found, with $k$ questions asked in this phase, where $2\leqslant k\leqslant n-1-m$. The state of $S$ is as described in the solution above, with the additional property that, since $S$ must still contain all vertices with edges to $V$, it contains the vertices $V_i$ described above.

In Phase $4$, consider the vertices left in $B$, in increasing order of number of edges incoming to a vertex. If $s$ is the least number of incoming edges to such a vertex, then, for any $s\leqslant t\leqslant m-2$, there are at least $m-t-2$ vertices with more than $t$ incoming edges. Repeatedly asking about the pair of vertices left in $B$ with the least numbers of incoming edges results in a single vertex left over (if any were in $B$ at all at the start of this phase) with at least $m-2$ incoming edges. Doing the same with $A$ (which must be nonempty) leaves a vertex with at least $m-1$ incoming edges.

Thus if only $A$ is nonempty we ask at most $n-m$ questions in Phase $5$, so in total at most $3n-m-1$ questions, while if both are nonempty we ask at most $2n-2m+1$ questions in Phase $5$, so in total at most $4n-2m-1<4n-2(\log_2 n)+1$ questions.



# <lo-sample/> WW.IMOSHL.2019.C9

For any two different real numbers $x$ and $y$, we define $D(x,y)$ to be the unique integer $d$ satisfying $2^d\leqslant |x-y|<2^{d+1}$. Given a set of reals $\mathcal F$, and an element $x\in\mathcal F$, we say that the *scales* of $x$ in $\mathcal F$ are the values of $D(x,y)$ for $y\in\mathcal F$ with $x\ne y$.

Let $k$ be a given positive integer. Suppose that each member $x$ of $\mathcal F$ has at most $k$ different scales in $\mathcal F$ (note that these scales may depend on $x$). What is the maximum possible size of $\mathcal F$?

<small>

* domain:Comb
* source:Italy
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:The maximum possible size of $\mathcal F$ is $2^k$.

</small>

## Solution-1

**Answer:** The maximum possible size of $\mathcal F$ is $2^k$.

**Common Preamble**

For convenience, we extend the use of the word *scale*: we say that the scale between two reals $x$ and $y$ is $D(x,y)$.

**Solution.** We first construct a set $\mathcal F$ with $2^k$ members, each member having at most $k$ different scales in $\mathcal F$. Take $\mathcal F=\{0,1,2,\ldots,2^k-1\}$. The scale between any two members of $\mathcal F$ is in the set $\{0,1,\ldots,k-1\}$.

We now show that $2^k$ is an upper bound on the size of $\mathcal F$. For every finite set $\mathcal S$ of real numbers, and every real $x$, let $r_{\mathcal S}(x)$ denote the number of different scales of $x$ in $\mathcal S$. That is, $r_{\mathcal S}(x)=|\{D(x,y):x\ne y\in\mathcal S\}|$. Thus, for every element $x$ of the set $\mathcal F$ in the problem statement, we have $r_{\mathcal F}(x)\leqslant k$. The condition $|\mathcal F|\leqslant 2^k$ is an immediate consequence of the following lemma.

*Lemma.* Let $\mathcal S$ be a finite set of real numbers, and define

$$w(\mathcal S)=\sum_{x\in\mathcal S}2^{-r_{\mathcal S}(x)}.$$

Then $w(\mathcal S)\leqslant 1$.

*Proof.* Induction on $n=|\mathcal S|$. If $\mathcal S=\{x\}$, then $r_{\mathcal S}(x)=0$, so $w(\mathcal S)=1$.

Assume now $n\geqslant 2$, and let $x_1<\cdots<x_n$ list the members of $\mathcal S$. Let $d$ be the minimal scale between two distinct elements of $\mathcal S$; then there exist neighbours $x_t$ and $x_{t+1}$ with $D(x_t,x_{t+1})=d$. Notice that for any two indices $i$ and $j$ with $j-i>1$ we have $D(x_i,x_j)>d$, since

$$|x_i-x_j|=|x_{i+1}-x_i|+|x_j-x_{i+1}|\geqslant 2^d+2^d=2^{d+1}.$$

Now choose the minimal $i\leqslant t$ and the maximal $j\geqslant t+1$ such that $D(x_i,x_{i+1})=D(x_{i+1},x_{i+2})=\cdots=D(x_{j-1},x_j)=d$.

Let $E$ be the set of all the $x_s$ with even indices $i\leqslant s\leqslant j$, $O$ be the set of those with odd indices $i\leqslant s\leqslant j$, and $R$ be the rest of the elements (so that $\mathcal S$ is the disjoint union of $E$, $O$ and $R$). Set $\mathcal S_O=R\cup O$ and $\mathcal S_E=R\cup E$; we have $|\mathcal S_O|<|\mathcal S|$ and $|\mathcal S_E|<|\mathcal S|$, so $w(\mathcal S_O),w(\mathcal S_E)\leqslant 1$ by the inductive hypothesis.

Clearly, $r_{\mathcal S_O}(x)\leqslant r_{\mathcal S}(x)$ and $r_{\mathcal S_E}(x)\leqslant r_{\mathcal S}(x)$ for any $x\in R$, and thus

$$\begin{aligned}
\sum_{x\in R}2^{-r_{\mathcal S}(x)}
&=\frac12\sum_{x\in R}\bigl(2^{-r_{\mathcal S}(x)}+2^{-r_{\mathcal S}(x)}\bigr)\\
&\leqslant\frac12\sum_{x\in R}\bigl(2^{-r_{\mathcal S_O}(x)}+2^{-r_{\mathcal S_E}(x)}\bigr).
\end{aligned}$$

On the other hand, for every $x\in O$, there is no $y\in\mathcal S_O$ such that $D_{\mathcal S_O}(x,y)=d$ (as all candidates from $\mathcal S$ were in $E$). Hence, we have $r_{\mathcal S_O}(x)\leqslant r_{\mathcal S}(x)-1$, and thus

$$\sum_{x\in O}2^{-r_{\mathcal S}(x)}\leqslant\frac12\sum_{x\in O}2^{-r_{\mathcal S_O}(x)}.$$

Similarly, for every $x\in E$, we have

$$\sum_{x\in E}2^{-r_S(x)}\leqslant \frac12\sum_{x\in E}2^{-r_{\mathcal S_E}(x)}.$$

We can then combine these to give

$$\begin{aligned}
w(S)&=\sum_{x\in R}2^{-r_S(x)}+\sum_{x\in O}2^{-r_S(x)}+\sum_{x\in E}2^{-r_S(x)}\\
&\leqslant \frac12\sum_{x\in R}(2^{-r_{\mathcal S_O}(x)}+2^{-r_{\mathcal S_E}(x)})+\frac12\sum_{x\in O}2^{-r_{\mathcal S_O}(x)}+\frac12\sum_{x\in E}2^{-r_{\mathcal S_E}(x)}\\
&=\frac12\left(\sum_{x\in\mathcal S_O}2^{-r_{\mathcal S_O}(x)}+\sum_{x\in\mathcal S_E}2^{-r_{\mathcal S_E}(x)}\right)\qquad\text{(since $\mathcal S_O=O\cup R$ and $\mathcal S_E=E\cup R$)}\\
&=\frac12\bigl(w(\mathcal S_O)+w(\mathcal S_E)\bigr)\qquad\text{(by definition of $w(\cdot)$)}\\
&\leqslant 1\qquad\text{(by the inductive hypothesis)}
\end{aligned}$$

which completes the induction.

### Comment 1

The sets $O$ and $E$ above are not the only ones we could have chosen. Indeed, we could instead have used the following definitions:

Let $d$ be the maximal scale between two distinct elements of $S$; that is, $d=D(x_1,x_n)$. Let $O=\{x\in S:D(x,x_n)=d\}$ (a ‘left’ part of the set) and let $E=\{x\in S:D(x_1,x)=d\}$ (a ‘right’ part of the set). Note that these two sets are disjoint, and nonempty (since they contain $x_1$ and $x_n$ respectively). The rest of the proof is then the same as in Solution $1$.

### Comment 2

Another possible set $\mathcal F$ containing $2^k$ members could arise from considering a binary tree of height $k$, allocating a real number to each leaf, and trying to make the scale between the values of two leaves dependent only on the (graph) distance between them. The following construction makes this more precise.

We build up sets $\mathcal F_k$ recursively. Let $\mathcal F_0=\{0\}$, and then let $\mathcal F_{k+1}=\mathcal F_k\cup\{x+3\cdot 4^k:x\in\mathcal F_k\}$ (i.e. each half of $\mathcal F_{k+1}$ is a copy of $F_k$). We have that $\mathcal F_k$ is contained in the interval $[0,4^{k+1})$, and so it follows by induction on $k$ that every member of $F_{k+1}$ has $k$ different scales in its own half of $F_{k+1}$ (by the inductive hypothesis), and only the single scale $2k+1$ in the other half of $F_{k+1}$.

Both of the constructions presented here have the property that every member of $\mathcal F$ has exactly $k$ different scales in $\mathcal F$. Indeed, it can be seen that this must hold (up to a slight perturbation) for any such maximal set. Suppose there were some element $x$ with only $k-1$ different scales in $\mathcal F$ (and every other element had at most $k$ different scales). Then we take some positive real $\epsilon$, and construct a new set $\mathcal F'=\{y:y\in\mathcal F,y\leqslant x\}\cup\{y+\epsilon:y\in\mathcal F,y\geqslant x\}$. We have $|\mathcal F'|=|\mathcal F|+1$, and if $\epsilon$ is sufficiently small then $\mathcal F'$ will also satisfy the property that no member has more than $k$ different scales in $\mathcal F'$.

This observation might be used to motivate the idea of weighting members of an arbitrary set $S$ of reals according to how many different scales they have in $S$.



# <lo-sample/> WW.IMOSHL.2019.G1

Let $ABC$ be a triangle. Circle $\Gamma$ passes through $A$, meets segments $AB$ and $AC$ again at points $D$ and $E$ respectively, and intersects segment $BC$ at $F$ and $G$ such that $F$ lies between $B$ and $G$. The tangent to circle $BDF$ at $F$ and the tangent to circle $CEG$ at $G$ meet at point $T$. Suppose that points $A$ and $T$ are distinct. Prove that line $AT$ is parallel to $BC$.

<small>

* domain:Geom
* source:Nigeria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Notice that $\angle TFB=\angle FDA$ because $FT$ is tangent to circle $BDF$, and moreover $\angle FDA=\angle CGA$ because quadrilateral $ADFG$ is cyclic. Similarly, $\angle TGB=\angle GEC$ because $GT$ is tangent to circle $CEG$, and $\angle GEC=\angle CFA$. Hence,

$$\angle TFB=\angle CGA \quad\text{and}\quad \angle TGB=\angle CFA. \tag{1}$$

![](WW.IMOSHL.2019.G1A.png)

Triangles $FGA$ and $GFT$ have a common side $FG$, and by $(1)$ their angles at $F,G$ are the same. So, these triangles are congruent. So, their altitudes starting from $A$ and $T$, respectively, are equal and hence $AT$ is parallel to line $BFGC$.

### Comment

Alternatively, we can prove first that $T$ lies on $\Gamma$. For example, this can be done by showing that $\angle AFT=\angle AGT$ using $(1)$. Then the statement follows as $\angle TAF=\angle TGF=\angle GFA$.



# <lo-sample/> WW.IMOSHL.2019.G2

Let $ABC$ be an acute-angled triangle and let $D$, $E$, and $F$ be the feet of altitudes from $A$, $B$, and $C$ to sides $BC$, $CA$, and $AB$, respectively. Denote by $\omega_B$ and $\omega_C$ the incircles of triangles $BDF$ and $CDE$, and let these circles be tangent to segments $DF$ and $DE$ at $M$ and $N$, respectively. Let line $MN$ meet circles $\omega_B$ and $\omega_C$ again at $P\ne M$ and $Q\ne N$, respectively. Prove that $MP=NQ$.

<small>

* domain:Geom
* source:Vietnam
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote the centres of $\omega_B$ and $\omega_C$ by $O_B$ and $O_C$, let their radii be $r_B$ and $r_C$, and let $BC$ be tangent to the two circles at $T$ and $U$, respectively.

![](WW.IMOSHL.2019.G2A.png)

From the cyclic quadrilaterals $AFDC$ and $ABDE$ we have

$$\angle MDO_B=\frac12\angle FDB=\frac12\angle BAC=\frac12\angle CDE=\angle O_CDN,$$

so the right-angled triangles $DMO_B$ and $DNO_C$ are similar. The ratio of similarity between the two triangles is

$$\frac{DN}{DM}=\frac{O_CN}{O_BM}=\frac{r_C}{r_B}.$$

Let $\varphi=\angle DMN$ and $\psi=\angle MND$. The lines $FM$ and $EN$ are tangent to $\omega_B$ and $\omega_C$, respectively, so

$$\angle MTP=\angle FMP=\angle DMN=\varphi\quad\text{and}\quad\angle QUN=\angle QNE=\angle MND=\psi.$$

(It is possible that $P$ or $Q$ coincides with $T$ or $U$, or lie inside triangles $DMT$ or $DUN$, respectively. To reduce case-sensitivity, we may use directed angles or simply ignore angles $MTP$ and $QUN$.)

In the circles $\omega_B$ and $\omega_C$ the lengths of chords $MP$ and $NQ$ are

$$MP=2r_B\cdot\sin\angle MTP=2r_B\cdot\sin\varphi\quad\text{and}\quad NQ=2r_C\cdot\sin\angle QUN=2r_C\cdot\sin\psi.$$

By applying the sine rule to triangle $DNM$ we get

$$\frac{DN}{DM}=\frac{\sin\angle DMN}{\sin\angle MND}=\frac{\sin\varphi}{\sin\psi}.$$

Finally, putting the above observations together, we get

$$\frac{MP}{NQ}=\frac{2r_B\sin\varphi}{2r_C\sin\psi}=\frac{r_B}{r_C}\cdot\frac{\sin\varphi}{\sin\psi}=\frac{DM}{DN}\cdot\frac{\sin\varphi}{\sin\psi}=\frac{\sin\psi}{\sin\varphi}\cdot\frac{\sin\varphi}{\sin\psi}=1,$$

so $MP=NQ$ as required.



# <lo-sample/> WW.IMOSHL.2019.G3

In triangle $ABC$, let $A_1$ and $B_1$ be two points on sides $BC$ and $AC$, and let $P$ and $Q$ be two points on segments $AA_1$ and $BB_1$, respectively, so that line $PQ$ is parallel to $AB$. On ray $PB_1$, beyond $B_1$, let $P_1$ be a point so that $\angle PP_1C=\angle BAC$. Similarly, on ray $QA_1$, beyond $A_1$, let $Q_1$ be a point so that $\angle CQ_1Q=\angle CBA$. Show that points $P$, $Q$, $P_1$, and $Q_1$ are concyclic.

<small>

* domain:Geom
* source:Ukraine
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Throughout the solution we use oriented angles.

Let rays $AA_1$ and $BB_1$ intersect the circumcircle of $\triangle ACB$ at $A_2$ and $B_2$, respectively. By

$$\angle QPA_2=\angle BAA_2=\angle BB_2A_2=\angle QB_2A_2,$$

points $P,Q,A_2,B_2$ are concyclic; denote the circle passing through these points by $\omega$. We shall prove that $P_1$ and $Q_1$ also lie on $\omega$.

![](WW.IMOSHL.2019.G3A.png)

By

$$\angle CA_2A_1=\angle CA_2A=\angle CBA=\angle CQ_1Q=\angle CQ_1A_1,$$

points $C,Q_1,A_2,A_1$ are also concyclic. From that we get

$$\angle QQ_1A_2=\angle A_1Q_1A_2=\angle A_1CA_2=\angle BCA_2=\angle BAA_2=\angle QPA_2,$$

so $Q_1$ lies on $\omega$.

It follows similarly that $P_1$ lies on $\omega$.


## Solution-2

First consider the case when lines $PP_1$ and $QQ_1$ intersect each other at some point $R$.

Let line $PQ$ meet the sides $AC$ and $BC$ at $E$ and $F$, respectively. Then

$$\angle PP_1C=\angle BAC=\angle PEC,$$

so points $C,E,P,P_1$ lie on a circle; denote that circle by $\omega_P$. It follows analogously that points $C,F,Q,Q_1$ lie on another circle; denote it by $\omega_Q$.

Let $AQ$ and $BP$ intersect at $T$. Applying Pappus’ theorem to the lines $AA_1P$ and $BB_1Q$ provides that points $C=AB_1\cap BA_1$, $R=A_1Q\cap B_1P$ and $T=AQ\cap BP$ are collinear.

Let line $RCT$ meet $PQ$ and $AB$ at $S$ and $U$, respectively. From $AB\parallel PQ$ we obtain

$$\frac{SP}{SQ}=\frac{UB}{UA}=\frac{SF}{SE},$$

so

$$SP\cdot SE=SQ\cdot SF.$$

![](WW.IMOSHL.2019.G3B.png)

So, point $S$ has equal powers with respect to $\omega_P$ and $\omega_Q$, hence line $RCS$ is their radical axis; then $R$ also has equal powers to the circles, so $RP\cdot RP_1=RQ\cdot RQ_1$, proving that points $P,P_1,Q,Q_1$ are indeed concyclic.

Now consider the case when $PP_1$ and $QQ_1$ are parallel. Like in the previous case, let $AQ$ and $BP$ intersect at $T$. Applying Pappus’ theorem again to the lines $AA_1P$ and $BB_1Q$, in this limit case it shows that line $CT$ is parallel to $PP_1$ and $QQ_1$.

Let line $CT$ meet $PQ$ and $AB$ at $S$ and $U$, as before. The same calculation as in the previous case shows that $SP\cdot SE=SQ\cdot SF$, so $S$ lies on the radical axis between $\omega_P$ and $\omega_Q$.

![](WW.IMOSHL.2019.G3C.png)

Line $CST$, that is the radical axis between $\omega_P$ and $\omega_Q$, is perpendicular to the line $\ell$ of centres of $\omega_P$ and $\omega_Q$. Hence, the chords $PP_1$ and $QQ_1$ are perpendicular to $\ell$. So the quadrilateral $PP_1Q_1Q$ is an isosceles trapezium with symmetry axis $\ell$, and hence is cyclic.

### Comment

There are several ways of solving the problem involving Pappus’ theorem. For example, one may consider the points $K=PB_1\cap BC$ and $L=QA_1\cap AC$. Applying Pappus’ theorem to the lines $AA_1P$ and $QB_1B$ we get that $K$, $L$, and $PQ\cap AB$ are collinear, i.e. that $KL\parallel AB$. Therefore, cyclicity of $P$, $Q$, $P_1$, and $Q_1$ is equivalent to that of $K$, $L$, $P_1$, and $Q_1$. The latter is easy after noticing that $C$ also lies on that circle. Indeed, e.g. $\angle(LK,LC)=\angle(AB,AC)=\angle(P_1K,P_1C)$ shows that $K$ lies on circle $KLC$.

This approach also has some possible degeneracy, as the points $K$ and $L$ may happen to be ideal.



# <lo-sample/> WW.IMOSHL.2019.G4

Let $P$ be a point inside triangle $ABC$. Let $AP$ meet $BC$ at $A_1$, let $BP$ meet $CA$ at $B_1$, and let $CP$ meet $AB$ at $C_1$. Let $A_2$ be the point such that $A_1$ is the midpoint of $PA_2$, let $B_2$ be the point such that $B_1$ is the midpoint of $PB_2$, and let $C_2$ be the point such that $C_1$ is the midpoint of $PC_2$. Prove that points $A_2$, $B_2$, and $C_2$ cannot all lie strictly inside the circumcircle of triangle $ABC$.

<small>

* domain:Geom
* source:Australia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

![](WW.IMOSHL.2019.G4A.png)

**Solution.** Since

$$\angle APB+\angle BPC+\angle CPA=2\pi=(\pi-\angle ACB)+(\pi-\angle BAC)+(\pi-\angle CBA),$$

at least one of the following inequalities holds:

$$\angle APB\geqslant\pi-\angle ACB,\quad \angle BPC\geqslant\pi-\angle BAC,\quad \angle CPA\geqslant\pi-\angle CBA.$$

Without loss of generality, we assume that $\angle BPC\geqslant\pi-\angle BAC$. We have $\angle BPC>\angle BAC$ because $P$ is inside $\triangle ABC$. So $\angle BPC\geqslant\max(\angle BAC,\pi-\angle BAC)$ and hence

$$\sin\angle BPC\leqslant\sin\angle BAC\,. \tag{*}$$

Let the rays $AP$, $BP$, and $CP$ cross the circumcircle $\Omega$ again at $A_3$, $B_3$, and $C_3$, respectively. We will prove that at least one of the ratios $\frac{PB_1}{B_1B_3}$ and $\frac{PC_1}{C_1C_3}$ is at least $1$, which yields that one of the points $B_2$ and $C_2$ does not lie strictly inside $\Omega$.

Because $A,B,C,B_3$ lie on a circle, the triangles $CB_1B_3$ and $BB_1A$ are similar, so

$$\frac{CB_1}{B_1B_3}=\frac{BB_1}{B_1A}.$$

Applying the sine rule we obtain

$$\frac{PB_1}{B_1B_3}=\frac{PB_1}{CB_1}\cdot\frac{CB_1}{B_1B_3}=\frac{PB_1}{CB_1}\cdot\frac{BB_1}{B_1A}=\frac{\sin\angle ACP}{\sin\angle BPC}\cdot\frac{\sin\angle BAC}{\sin\angle PBA}.$$

Similarly,

$$\frac{PC_1}{C_1C_3}=\frac{\sin\angle PBA}{\sin\angle BPC}\cdot\frac{\sin\angle BAC}{\sin\angle ACP}.$$

Multiplying these two equations we get

$$\frac{PB_1}{B_1B_3}\cdot\frac{PC_1}{C_1C_3}=\frac{\sin^2\angle BAC}{\sin^2\angle BPC}\geqslant 1$$

using $(* )$, which yields the desired conclusion.

### Comment

It also cannot happen that all three points $A_2$, $B_2$, and $C_2$ lie strictly *outside* $\Omega$. The same proof works almost literally, starting by assuming without loss of generality that $\angle BPC \leqslant \pi-\angle BAC$ and using $\angle BPC>\angle BAC$ to deduce that $\sin\angle BPC\geqslant\sin\angle BAC$. It is possible for $A_2$, $B_2$, and $C_2$ all to lie on the circumcircle; from the above solution we may derive that this happens if and only if $P$ is the orthocentre of the triangle $ABC$, (which lies strictly inside $ABC$ if and only if $ABC$ is acute).


## Solution-2

**Common Preamble**

![](WW.IMOSHL.2019.G4A.png)

**Solution.** Define points $A_3$, $B_3$, and $C_3$ as in Solution 1. Assume for the sake of contradiction that $A_2$, $B_2$, and $C_2$ all lie strictly inside circle $ABC$. It follows that $PA_1<A_1A_3$, $PB_1<B_1B_3$, and $PC_1<C_1C_3$.

Observe that $\triangle PBC_3\sim\triangle PCB_3$. Let $X$ be the point on side $PB_3$ that corresponds to point $C_1$ on side $PC_3$ under this similarity. In other words, $X$ lies on segment $PB_3$ and satisfies $PX:XB_3=PC_1:C_1C_3$. It follows that

$$\angle XCP=\angle PBC_1=\angle B_3BA=\angle B_3CB_1.$$

Hence lines $CX$ and $CB_1$ are isogonal conjugates in $\triangle PCB_3$.

![](WW.IMOSHL.2019.G4B.png)

Let $Y$ be the foot of the bisector of $\angle B_3CP$ in $\triangle PCB_3$. Since $PC_1<C_1C_3$, we have $PX<XB_3$. Also, we have $PY<YB_3$ because $PB_1<B_1B_3$ and $Y$ lies between $X$ and $B_1$. By the angle bisector theorem in $\triangle PCB_3$, we have $PY:YB_3=PC:CB_3$. So $PC<CB_3$ and it follows that $\angle PB_3C<\angle CPB_3$. Now since $\angle PB_3C=\angle BB_3C=\angle BAC$, we have

$$\angle BAC<\angle CPB_3.$$

Similarly, we have

$$\angle CBA<\angle APC_3\quad\text{and}\quad\angle ACB<\angle BPA_3=\angle B_3PA.$$

Adding these three inequalities yields $\pi<\pi$, and this contradiction concludes the proof.


## Solution-3

**Common Preamble**

![](WW.IMOSHL.2019.G4A.png)

**Solution.** Choose coordinates such that the circumcentre of $\triangle ABC$ is at the origin and the circumradius is $1$. Then we may think of $A$, $B$, and $C$ as vectors in $\mathbb{R}^2$ such that

$$|A|^2=|B|^2=|C|^2=1.$$

$P$ may be represented as a convex combination $\alpha A+\beta B+\gamma C$ where $\alpha,\beta,\gamma>0$ and $\alpha+\beta+\gamma=1$. Then

$$A_1=\frac{\beta B+\gamma C}{\beta+\gamma}=\frac{1}{1-\alpha}P-\frac{\alpha}{1-\alpha}A,$$

so

$$A_2=2A_1-P=\frac{1+\alpha}{1-\alpha}P-\frac{2\alpha}{1-\alpha}A.$$

Hence

$$|A_2|^2=\left(\frac{1+\alpha}{1-\alpha}\right)^2|P|^2+\left(\frac{2\alpha}{1-\alpha}\right)^2|A|^2-\frac{4\alpha(1+\alpha)}{(1-\alpha)^2}A\cdot P.$$

Using $|A|^2=1$ we obtain

$$\frac{(1-\alpha)^2}{2(1+\alpha)}|A_2|^2=\frac{1+\alpha}{2}|P|^2+\frac{2\alpha^2}{1+\alpha}-2\alpha A\cdot P. \tag{1}$$

Likewise

$$\frac{(1-\beta)^2}{2(1+\beta)}|B_2|^2=\frac{1+\beta}{2}|P|^2+\frac{2\beta^2}{1+\beta}-2\beta B\cdot P \tag{2}$$

and

$$\frac{(1-\gamma)^2}{2(1+\gamma)}|C_2|^2=\frac{1+\gamma}{2}|P|^2+\frac{2\gamma^2}{1+\gamma}-2\gamma C\cdot P. \tag{3}$$

Summing $(1)$, $(2)$ and $(3)$ we obtain on the LHS the positive linear combination

$$\mathrm{LHS}=\frac{(1-\alpha)^2}{2(1+\alpha)}|A_2|^2+\frac{(1-\beta)^2}{2(1+\beta)}|B_2|^2+\frac{(1-\gamma)^2}{2(1+\gamma)}|C_2|^2$$

and on the RHS the quantity

$$\left(\frac{1+\alpha}{2}+\frac{1+\beta}{2}+\frac{1+\gamma}{2}\right)|P|^2+\left(\frac{2\alpha^2}{1+\alpha}+\frac{2\beta^2}{1+\beta}+\frac{2\gamma^2}{1+\gamma}\right)-2(\alpha A\cdot P+\beta B\cdot P+\gamma C\cdot P).$$

The first term is $2|P|^2$ and the last term is $-2P\cdot P$, so

$$\begin{aligned}
\mathrm{RHS}&=\left(\frac{2\alpha^2}{1+\alpha}+\frac{2\beta^2}{1+\beta}+\frac{2\gamma^2}{1+\gamma}\right)\\
&=\frac{3\alpha-1}{2}+\frac{(1-\alpha)^2}{2(1+\alpha)}+\frac{3\beta-1}{2}+\frac{(1-\beta)^2}{2(1+\beta)}+\frac{3\gamma-1}{2}+\frac{(1-\gamma)^2}{2(1+\gamma)}\\
&=\frac{(1-\alpha)^2}{2(1+\alpha)}+\frac{(1-\beta)^2}{2(1+\beta)}+\frac{(1-\gamma)^2}{2(1+\gamma)}.
\end{aligned}$$

Here we used the fact that

$$\frac{3\alpha-1}{2}+\frac{3\beta-1}{2}+\frac{3\gamma-1}{2}=0.$$

We have shown that a linear combination of $|A_1|^2$, $|B_1|^2$, and $|C_1|^2$ with positive coefficients is equal to the sum of the coefficients. Therefore at least one of $|A_1|^2$, $|B_1|^2$, and $|C_1|^2$ must be at least $1$, as required.

### Comment

This proof also works when $P$ is any point for which $\alpha,\beta,\gamma>-1$, $\alpha+\beta+\gamma=1$, and $\alpha,\beta,\gamma\ne 1$. (In any cases where $\alpha=1$ or $\beta=1$ or $\gamma=1$, some points in the construction are not defined.)



# <lo-sample/> WW.IMOSHL.2019.G5

Let $ABCDE$ be a convex pentagon with $CD = DE$ and $\angle EDC \neq 2 \cdot \angle ADB$. Suppose that a point $P$ is located in the interior of the pentagon such that $AP = AE$ and $BP = BC$. Prove that $P$ lies on the diagonal $CE$ if and only if $\operatorname{area}(BCD) + \operatorname{area}(ADE) = \operatorname{area}(ABD) + \operatorname{area}(ABP)$.

<small>

* domain:Geom
* source:Hungary
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $P'$ be the reflection of $P$ across line $AB$, and let $M$ and $N$ be the midpoints of $P'E$ and $P'C$ respectively. Convexity ensures that $P'$ is distinct from both $E$ and $C$, and hence from both $M$ and $N$. We claim that both the area condition and the collinearity condition in the problem are equivalent to the condition that the (possibly degenerate) right-angled triangles $AP'M$ and $BP'N$ are directly similar (equivalently, $AP'E$ and $BP'C$ are directly similar).

![](WW.IMOSHL.2019.G5A.png)

For the equivalence with the collinearity condition, let $F$ denote the foot of the perpendicular from $P'$ to $AB$, so that $F$ is the midpoint of $PP'$. We have that $P$ lies on $CE$ if and only if $F$ lies on $MN$, which occurs if and only if we have the equality $\angle AFM = \angle BFN$ of signed angles modulo $\pi$. By concyclicity of $AP'FM$ and $BFP'N$, this is equivalent to $\angle AP'M = \angle BP'N$, which occurs if and only if $AP'M$ and $BP'N$ are directly similar.

![](WW.IMOSHL.2019.G5B.png)

For the other equivalence with the area condition, we have the equality of signed areas $\operatorname{area}(ABD) + \operatorname{area}(ABP) = \operatorname{area}(AP'BD) = \operatorname{area}(AP'D) + \operatorname{area}(BDP')$. Using the identity $\operatorname{area}(ADE) - \operatorname{area}(AP'D) = \operatorname{area}(ADE) + \operatorname{area}(ADP') = 2\operatorname{area}(ADM)$, and similarly for $B$, we find that the area condition is equivalent to the equality

$$\operatorname{area}(DAM) = \operatorname{area}(DBN).$$

Now note that $A$ and $B$ lie on the perpendicular bisectors of $P'E$ and $P'C$, respectively. If we write $G$ and $H$ for the feet of the perpendiculars from $D$ to these perpendicular bisectors respectively, then this area condition can be rewritten as

$$MA \cdot GD = NB \cdot HD.$$

(In this condition, we interpret all lengths as signed lengths according to suitable conventions: for instance, we orient $P'E$ from $P'$ to $E$, orient the parallel line $DH$ in the same direction, and orient the perpendicular bisector of $P'E$ at an angle $\pi/2$ clockwise from the oriented segment $P'E$ – we adopt the analogous conventions at $B$.)

![](WW.IMOSHL.2019.G5C.png)

To relate the signed lengths $GD$ and $HD$ to the triangles $AP'M$ and $BP'N$, we use the following calculation.

*Claim.* Let $\Gamma$ denote the circle centred on $D$ with both $E$ and $C$ on the circumference, and $h$ the power of $P'$ with respect to $\Gamma$. Then we have the equality

$$GD\cdot P'M=HD\cdot P'N=\frac14h\ne 0.$$

*Proof.* Firstly, we have $h\ne 0$, since otherwise $P'$ would lie on $\Gamma$, and hence the internal angle bisectors of $\angle EDP'$ and $\angle P'DC$ would pass through $A$ and $B$ respectively. This would violate the angle inequality $\angle EDC\ne 2\cdot\angle ADB$ given in the question.

Next, let $E'$ denote the second point of intersection of $P'E$ with $\Gamma$, and let $E''$ denote the point on $\Gamma$ diametrically opposite $E'$, so that $E''E$ is perpendicular to $P'E$. The point $G$ lies on the perpendicular bisectors of the sides $P'E$ and $EE''$ of the right-angled triangle $P'EE''$; it follows that $G$ is the midpoint of $P'E''$. Since $D$ is the midpoint of $E'E''$, we have that $GD=\frac12P'E'$. Since $P'M=\frac12P'E$, we have $GD\cdot P'M=\frac14P'E'\cdot P'E=\frac14h$. The other equality $HD\cdot P'N$ follows by exactly the same argument.

![](WW.IMOSHL.2019.G5D.png)

From this claim, we see that the area condition is equivalent to the equality

$$(MA:P'M)=(NB:P'N)$$

of ratios of signed lengths, which is equivalent to direct similarity of $AP'M$ and $BP'N$, as desired.


## Solution-2

Along the perpendicular bisector of $CE$, define the linear function

$$f(X)=\operatorname{area}(BCX)+\operatorname{area}(AXE)-\operatorname{area}(ABX)-\operatorname{area}(ABP),$$

where, from now on, we always use signed areas. Thus, we want to show that $C,P,E$ are collinear if and only if $f(D)=0$.

![](WW.IMOSHL.2019.G5E.png)

Let $P'$ be the reflection of $P$ across line $AB$. The point $P'$ does not lie on the line $CE$. To see this, we let $A''$ and $B''$ be the points obtained from $A$ and $B$ by dilating with scale factor $2$ about $P'$, so that $P$ is the orthogonal projection of $P'$ onto $A''B''$. Since $A$ lies on the perpendicular bisector of $P'E$, the triangle $A''EP'$ is right-angled at $E$ (and $B''CP'$ similarly). If $P'$ were to lie on $CE$, then the lines $A''E$ and $B''C$ would be perpendicular to $CE$ and $A''$ and $B''$ would lie on the opposite side of $CE$ to $D$. It follows that the line $A''B''$ does not meet triangle $CDE$, and hence point $P$ does not lie inside $CDE$. But then $P$ must lie inside $ABCE$, and it is clear that such a point cannot reflect to a point $P'$ on $CE$.

We thus let $O$ be the centre of the circle $CEP'$. The lines $AO$ and $BO$ are the perpendicular bisectors of $EP'$ and $CP'$, respectively, so

$$\begin{aligned}
\operatorname{area}(BCO)+\operatorname{area}(AOE)&=\operatorname{area}(OP'B)+\operatorname{area}(P'OA)=\operatorname{area}(P'BOA)\\
&=\operatorname{area}(ABO)+\operatorname{area}(BAP')=\operatorname{area}(ABO)+\operatorname{area}(ABP),
\end{aligned}$$

and hence $f(O)=0$.

Notice that if point $O$ coincides with $D$ then points $A,B$ lie in angle domain $CDE$ and $\angle EOC=2\cdot\angle AOB$, which is not allowed. So, $O$ and $D$ must be distinct. Since $f$ is linear and vanishes at $O$, it follows that $f(D)=0$ if and only if $f$ is constant zero – we want to show this occurs if and only if $C,P,E$ are collinear.

![](WW.IMOSHL.2019.G5F.png)

![](WW.IMOSHL.2019.G5G.png)

In the one direction, suppose firstly that $C,P,E$ are not collinear, and let $T$ be the centre of the circle $CEP$. The same calculation as above provides

$$\operatorname{area}(BCT)+\operatorname{area}(ATE)=\operatorname{area}(PBTA)=\operatorname{area}(ABT)-\operatorname{area}(ABP)$$

so

$$f(T)=-2\operatorname{area}(ABP)\neq 0.$$

Hence, the linear function $f$ is nonconstant with its zero is at $O$, so that $f(D) \neq 0$.

In the other direction, suppose that the points $C,P,E$ are collinear. We will show that $f$ is constant zero by finding a second point (other than $O$) at which it vanishes.

![](WW.IMOSHL.2019.G5H.png)

Let $Q$ be the reflection of $P$ across the midpoint of $AB$, so $PAQB$ is a parallelogram. It is easy to see that $Q$ is on the perpendicular bisector of $CE$; for instance if $A'$ and $B'$ are the points produced from $A$ and $B$ by dilating about $P$ with scale factor $2$, then the projection of $Q$ to $CE$ is the midpoint of the projections of $A'$ and $B'$, which are $E$ and $C$ respectively. The triangles $BCQ$ and $AQE$ are indirectly congruent, so

$$f(Q)=\bigl(\operatorname{area}(BCQ)+\operatorname{area}(AQE)\bigr)-\bigl(\operatorname{area}(ABQ)-\operatorname{area}(BAP)\bigr)=0-0=0.$$

The points $O$ and $Q$ are distinct. To see this, consider the circle $\omega$ centred on $Q$ with $P'$ on the circumference; since triangle $PP'Q$ is right-angled at $P'$, it follows that $P$ lies outside $\omega$. On the other hand, $P$ lies between $C$ and $E$ on the line $CPE$. It follows that $C$ and $E$ cannot both lie on $\omega$, so that $\omega$ is not the circle $CEP'$ and $Q \neq O$.

Since $O$ and $Q$ are distinct zeroes of the linear function $f$, we have $f(D)=0$ as desired.

### Comment 1

The condition $\angle EDC \neq 2\cdot\angle ADB$ cannot be omitted. If $D$ is the centre of circle $CEP'$, then the condition on triangle areas is satisfied automatically, without having $P$ on line $CE$.

### Comment 2

The “only if” part of this problem is easier than the “if” part. For example, in the second part of Solution $2$, the triangles $EAQ$ and $QBC$ are indirectly congruent, so the sum of their areas is $0$, and $DCQE$ is a kite. Now one can easily see that $\angle(AQ,DE)=\angle(CD,CB)$ and $\angle(BQ,DC)=\angle(ED,EA)$, whence $\operatorname{area}(BCD)=\operatorname{area}(AQD)+\operatorname{area}(EQA)$ and $\operatorname{area}(ADE)=\operatorname{area}(BDQ)+\operatorname{area}(BQC)$, which yields the result.

### Comment 3

The origin of the problem is the following observation. Let $ABDH$ be a tetrahedron and consider the sphere $S$ that is tangent to the four face planes, internally to planes $ADH$ and $BDH$ and externally to $ABD$ and $ABH$ (or vice versa). It is known that the sphere $S$ exists if and only if $\operatorname{area}(ADH)+\operatorname{area}(BDH)\ne\operatorname{area}(ABH)+\operatorname{area}(ABD)$; this relation comes from the usual formula for the volume of the tetrahedron.

Let $T,T_a,T_b,T_d$ be the points of tangency between the sphere and the four planes, as shown in the picture. Rotate the triangle $ABH$ inward, the triangles $BDH$ and $ADH$ outward, into the triangles $ABP$, $BDC$ and $ADE$, respectively, in the plane $ABD$. Notice that the points $T_d,T_a,T_b$ are rotated to $T$, so we have $HT_a=HT_b=HT_d=PT=CT=ET$. Therefore, the point $T$ is the centre of the circle $CEP$. Hence, if the sphere exists then $C,E,P$ cannot be collinear.

If the condition $\angle EDC\ne 2\cdot\angle ADB$ is replaced by the constraint that the angles $\angle EDA$, $\angle ADB$ and $\angle BDC$ satisfy the triangle inequality, it enables reconstructing the argument with the tetrahedron and the tangent sphere.

![](WW.IMOSHL.2019.G5I.png)



# <lo-sample/> WW.IMOSHL.2019.G6

Let $I$ be the incentre of acute-angled triangle $ABC$. Let the incircle meet $BC$, $CA$, and $AB$ at $D$, $E$, and $F$, respectively. Let line $EF$ intersect the circumcircle of the triangle at $P$ and $Q$, such that $F$ lies between $E$ and $P$. Prove that $\angle DPA+\angle AQD=\angle QIP$.

<small>

* domain:Geom
* source:Slovakia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $N$ and $M$ be the midpoints of the arcs $\widehat{BC}$ of the circumcircle, containing and opposite vertex $A$, respectively. By $\angle FAE=\angle BAC=\angle BNC$, the right-angled kites $AFIE$ and $NBMC$ are similar. Consider the spiral similarity $\varphi$ (dilation in case of $AB=AC$) that moves $AFIE$ to $NBMC$. The directed angle in which $\varphi$ changes directions is $\angle(AF,NB)$, same as $\angle(AP,NP)$ and $\angle(AQ,NQ)$; so lines $AP$ and $AQ$ are mapped to lines $NP$ and $NQ$, respectively. Line $EF$ is mapped to $BC$; we can see that the intersection points $P=EF\cap AP$ and $Q=EF\cap AQ$ are mapped to points $BC\cap NP$ and $BC\cap NQ$, respectively. Denote these points by $P'$ and $Q'$, respectively.

![](WW.IMOSHL.2019.G6A.png)

Let $L$ be the midpoint of $BC$. We claim that points $P,Q,D,L$ are concyclic (if $D=L$ then line $BC$ is tangent to circle $PQD$). Let $PQ$ and $BC$ meet at $Z$. By applying Menelaus’ theorem to triangle $ABC$ and line $EFZ$, we have

$$\frac{BD}{DC}=\frac{BF}{FA}\cdot\frac{AE}{EC}=-\frac{BZ}{ZC},$$

so the pairs $B,C$ and $D,Z$ are harmonic. It is well-known that this implies $ZB\cdot ZC=ZD\cdot ZL$. (The inversion with pole $Z$ that swaps $B$ and $C$ sends $Z$ to infinity and $D$ to the midpoint of $BC$, because the cross-ratio is preserved.) Hence, $ZD\cdot ZL=ZB\cdot ZC=ZP\cdot ZQ$ by the power of $Z$ with respect to the circumcircle; this proves our claim.

By $\angle MPP'=\angle MQQ'=\angle MLP'=\angle MLQ'=90^\circ$, the quadrilaterals $MLPP'$ and $MLQQ'$ are cyclic. Then the problem statement follows by

$$\begin{aligned}
\angle DPA+\angle AQD&=360^\circ-\angle PAQ-\angle QDP=360^\circ-\angle PNQ-\angle QLP\\
&=\angle LPN+\angle NQL=\angle P'ML+\angle LMQ'=\angle P'MQ'=\angle PIQ.
\end{aligned}$$


## Solution-2

Define the point $M$ and the same spiral similarity $\varphi$ as in the previous solution. (The point $N$ is not necessary.) It is well-known that the centre of the spiral similarity that maps $F,E$ to $B,C$ is the Miquel point of the lines $FE$, $BC$, $BF$ and $CE$; that is, the second intersection of circles $ABC$ and $AEF$. Denote that point by $S$.

By $\varphi(F)=B$ and $\varphi(E)=C$ the triangles $SBF$ and $SCE$ are similar, so we have

$$\frac{SB}{SC}=\frac{BF}{CE}=\frac{BD}{CD}.$$

By the converse of the angle bisector theorem, that indicates that line $SD$ bisects $\angle BSC$ and hence passes through $M$.

Let $K$ be the intersection point of lines $EF$ and $SI$. Notice that $\varphi$ sends points $S,F,E,I$ to $S,B,C,M$, so $\varphi(K)=\varphi(FE\cap SI)=BC\cap SM=D$. By $\varphi(I)=M$, we have $KD\parallel IM$.

![](WW.IMOSHL.2019.G6B.png)

We claim that triangles $SPI$ and $SDQ$ are similar, and so are triangles $SPD$ and $SIQ$. Let ray $SI$ meet the circumcircle again at $L$. Note that the segment $EF$ is perpendicular to the angle bisector $AM$. Then by $\angle AML=\angle ASL=\angle ASI=90^\circ$, we have $ML\parallel PQ$. Hence, $\widehat{PL}=\widehat{MQ}$ and therefore $\angle PSL=\angle MSQ=\angle DSQ$. By $\angle QPS=\angle QMS$, the triangles $SPK$ and $SMQ$ are similar. Finally,

$$\frac{SP}{SI}=\frac{SP}{SK}\cdot\frac{SK}{SI}=\frac{SM}{SQ}\cdot\frac{SD}{SM}=\frac{SD}{SQ}$$

shows that triangles $SPI$ and $SDQ$ are similar. The second part of the claim can be proved analogously.

Now the problem statement can be proved by

$$\angle DPA+\angle AQD=\angle DPS+\angle SQD=\angle QIS+\angle SIP=\angle QIP.$$


## Solution-3

Denote the circumcircle of triangle $ABC$ by $\Gamma$, and let rays $PD$ and $QD$ meet $\Gamma$ again at $V$ and $U$, respectively. We will show that $AU\perp IP$ and $AV\perp IQ$. Then the problem statement will follow as

$$\angle DPA+\angle AQD=\angle VUA+\angle AVU=180^\circ-\angle UAV=\angle QIP.$$

Let $M$ be the midpoint of arc $\widehat{BUVC}$ and let $N$ be the midpoint of arc $\widehat{CAB}$; the lines $AIM$ and $AN$ being the internal and external bisectors of angle $BAC$, respectively, are perpendicular. Let the tangents drawn to $\Gamma$ at $B$ and $C$ meet at $R$; let line $PQ$ meet $AU$, $AI$, $AV$ and $BC$ at $X$, $T$, $Y$ and $Z$, respectively.

As in Solution 1, we observe that the pairs $B,C$ and $D,Z$ are harmonic. Projecting these points from $Q$ onto the circumcircle, we can see that $B,C$ and $U,P$ are also harmonic. Analogously, the pair $V,Q$ is harmonic with $B,C$. Consider the inversion about the circle with centre $R$, passing through $B$ and $C$. Points $B$ and $C$ are fixed points, so this inversion exchanges every point of $\Gamma$ by its harmonic pair with respect to $B,C$. In particular, the inversion maps points $B,C,N,U,V$ to points $B,C,M,P,Q$, respectively.

Combine the inversion with projecting $\Gamma$ from $A$ to line $PQ$; the points $B,C,M,P,Q$ are projected to $F,E,T,P,Q$, respectively.

![](WW.IMOSHL.2019.G6C.png)

The combination of these two transformations is projective map from the lines $AB$, $AC$, $AN$, $AU$, $AV$ to $IF$, $IE$, $IT$, $IP$, $IQ$, respectively. On the other hand, we have $AB\perp IF$, $AC\perp IE$ and $AN\perp AT$, so the corresponding lines in these two pencils are perpendicular. This proves $AU\perp IP$ and $AV\perp IQ$, and hence completes the solution.



# <lo-sample/> WW.IMOSHL.2019.G7

The incircle $\omega$ of acute-angled scalene triangle $ABC$ has centre $I$ and meets sides $BC$, $CA$, and $AB$ at $D$, $E$, and $F$, respectively. The line through $D$ perpendicular to $EF$ meets $\omega$ again at $R$. Line $AR$ meets $\omega$ again at $P$. The circumcircles of triangles $PCE$ and $PBF$ meet again at $Q\ne P$. Prove that lines $DI$ and $PQ$ meet on the external bisector of angle $BAC$.

<small>

* domain:Geom
* source:India
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

Throughout the solution, $\angle(a,b)$ denotes the directed angle between lines $a$ and $b$, measured modulo $\pi$.

*Step 1.* The external bisector of $\angle BAC$ is the line through $A$ perpendicular to $IA$. Let $DI$ meet this line at $L$ and let $DI$ meet $\omega$ at $K$. Let $N$ be the midpoint of $EF$, which lies on $IA$ and is the pole of line $AL$ with respect to $\omega$. Since $AN\cdot AI=AE^2=AR\cdot AP$, the points $R$, $N$, $I$, and $P$ are concyclic. As $IR=IP$, the line $NI$ is the external bisector of $\angle PNR$, so $PN$ meets $\omega$ again at the point symmetric to $R$ with respect to $AN$ – i.e. at $K$.

Let $DN$ cross $\omega$ again at $S$. Opposite sides of any quadrilateral inscribed in the circle $\omega$ meet on the polar line of the intersection of the diagonals with respect to $\omega$. Since $L$ lies on the polar line $AL$ of $N$ with respect to $\omega$, the line $PS$ must pass through $L$. Thus it suffices to prove that the points $S$, $Q$, and $P$ are collinear.

![](WW.IMOSHL.2019.G7A.png)

![](WW.IMOSHL.2019.G7B.png)

*Step 2.* Let $\Gamma$ be the circumcircle of $\triangle BIC$. Notice that

$$\begin{aligned}
\angle(BQ,QC)&=\angle(BQ,QP)+\angle(PQ,QC)=\angle(BF,FP)+\angle(PE,EC)\\
&=\angle(EF,EP)+\angle(FP,FE)=\angle(FP,EP)=\angle(DF,DE)=\angle(BI,IC),
\end{aligned}$$

so $Q$ lies on $\Gamma$. Let $QP$ meet $\Gamma$ again at $T$. It will now suffice to prove that $S,P$, and $T$ are collinear. Notice that $\angle(BI,IT)=\angle(BQ,QT)=\angle(BF,FP)=\angle(FK,KP)$. Note $FD\perp FK$ and $FD\perp BI$ so $FK\parallel BI$ and hence $IT$ is parallel to the line $KNP$. Since $DI=IK$, the line $IT$ crosses $DN$ at its midpoint $M$.

*Step 3.* Let $F'$ and $E'$ be the midpoints of $DE$ and $DF$, respectively. Since $DE'\cdot E'F=DE'^2=BE'\cdot E'I$, the point $E'$ lies on the radical axis of $\omega$ and $\Gamma$; the same holds for $F'$. Therefore, this radical axis is $E'F'$, and it passes through $M$. Thus $IM\cdot MT=DM\cdot MS$, so $S$, $I$, $D$, and $T$ are concyclic. This shows $\angle(DS,ST)=\angle(DI,IT)=\angle(DK,KP)=\angle(DS,SP)$, whence the points $S$, $P$, and $T$ are collinear, as desired.

![](WW.IMOSHL.2019.G7C.png)

### Comment

Here is a longer alternative proof in step $1$ that $P$, $S$, and $L$ are collinear, using a circular inversion instead of the fact that opposite sides of a quadrilateral inscribed in a circle $\omega$ meet on the polar line with respect to $\omega$ of the intersection of the diagonals. Let $G$ be the foot of the altitude from $N$ to the line $DIKL$. Observe that $N,G,K,S$ are concyclic (opposite right angles) so

$$\angle DIP=2\angle DKP=\angle GKN+\angle DSP=\angle GSN+\angle NSP=\angle GSP,$$

hence $I,G,S,P$ are concyclic. We have $IG\cdot IL=IN\cdot IA=r^2$ since $\triangle IGN\sim\triangle IAL$. Inverting the circle $IGSP$ in circle $\omega$, points $P$ and $S$ are fixed and $G$ is taken to $L$ so we find that $P,S$, and $L$ are collinear.


## Solution-2

**Common Preamble**

Throughout the solution, $\angle(a,b)$ denotes the directed angle between lines $a$ and $b$, measured modulo $\pi$.

**Solution.** We start as in Solution 1. Namely, we introduce the same points $K$, $L$, $N$, and $S$, and show that the triples $(P,N,K)$ and $(P,S,L)$ are collinear. We conclude that $K$ and $R$ are symmetric in $AI$, and reduce the problem statement to showing that $P$, $Q$, and $S$ are collinear.

*Step 1.* Let $AR$ meet the circumcircle $\Omega$ of $ABC$ again at $X$. The lines $AR$ and $AK$ are isogonal in the angle $BAC$; it is well known that in this case $X$ is the tangency point of $\Omega$ with the $A$-mixtilinear circle. It is also well known that for this point $X$, the line $XI$ crosses $\Omega$ again at the midpoint $M'$ of arc $BAC$.

*Step 2.* Denote the circles $BFP$ and $CEP$ by $\Omega_B$ and $\Omega_C$, respectively. Let $\Omega_B$ cross $AR$ and $EF$ again at $U$ and $Y$, respectively. We have

$$\angle(UB,BF)=\angle(UP,PF)=\angle(RP,PF)=\angle(RF,FA),$$

so $UB\parallel RF$.

![](WW.IMOSHL.2019.G7D.png)

Next, we show that the points $B$, $I$, $U$, and $X$ are concyclic. Since

$$\angle(UB,UX)=\angle(RF,RX)=\angle(AF,AR)+\angle(FR,FA)=\angle(M'B,M'X)+\angle(DR,DF),$$

it suffices to prove $\angle(IB,IX)=\angle(M'B,M'X)+\angle(DR,DF)$, or $\angle(IB,M'B)=\angle(DR,DF)$. But both angles equal $\angle(CI,CB)$, as desired. (This is where we used the fact that $M'$ is the midpoint of arc $BAC$ of $\Omega$.)

It follows now from circles $BUIX$ and $BPUFY$ that

$$\begin{aligned}
\angle(IU,UB)&=\angle(IX,BX)=\angle(M'X,BX)=\frac{\pi-\angle A}{2}\\
&=\angle(EF,AF)=\angle(YF,BF)=\angle(YU,BU),
\end{aligned}$$

so the points $Y$, $U$, and $I$ are collinear.

Let $EF$ meet $BC$ at $W$. We have

$$\angle(IY,YW)=\angle(UY,FY)=\angle(UB,FB)=\angle(RF,AF)=\angle(CI,CW),$$

so the points $W$, $Y$, $I$, and $C$ are concyclic.

Similarly, if $V$ and $Z$ are the second meeting points of $\Omega_C$ with $AR$ and $EF$, we get that the $4$-tuples $(C,V,I,X)$ and $(B,I,Z,W)$ are both concyclic.

*Step 3.* Let $Q'=CY\cap BZ$. We will show that $Q'=Q$.

First of all, we have

$$\begin{aligned}
\angle(Q'Y,Q'B)&=\angle(CY,ZB)=\angle(CY,ZY)+\angle(ZY,BZ)\\
&=\angle(CI,IW)+\angle(IW,IB)=\angle(CI,IB)=\frac{\pi-\angle A}{2}=\angle(FY,FB),
\end{aligned}$$

so $Q'\in\Omega_B$. Similarly, $Q'\in\Omega_C$. Thus $Q'\in\Omega_B\cap\Omega_C=\{P,Q\}$ and it remains to prove that $Q'\ne P$. If we had $Q'=P$, we would have $\angle(PY,PZ)=\angle(Q'Y,Q'Z)=\angle(IC,IB)$. This would imply

$$\angle(PY,YF)+\angle(EZ,ZP)=\angle(PY,PZ)=\angle(IC,IB)=\angle(PE,PF),$$

so circles $\Omega_B$ and $\Omega_C$ would be tangent at $P$. That is excluded in the problem conditions, so $Q'=Q$.

![](WW.IMOSHL.2019.G7E.png)

*Step 4.* Now we are ready to show that $P$, $Q$, and $S$ are collinear.

Notice that $A$ and $D$ are the poles of $EW$ and $DW$ with respect to $\omega$, so $W$ is the pole of $AD$. Hence, $WI\perp AD$. Since $CI\perp DE$, this yields $\angle(IC,WI)=\angle(DE,DA)$. On the other hand, $DA$ is a symmedian in $\triangle DEF$, so $\angle(DE,DA)=\angle(DN,DF)=\angle(DS,DF)$. Therefore,

$$\begin{aligned}
\angle(PS,PF)&=\angle(DS,DF)=\angle(DE,DA)=\angle(IC,IW)\\
&=\angle(YC,YW)=\angle(YQ,YF)=\angle(PQ,PF),
\end{aligned}$$

which yields the desired collinearity.



# <lo-sample/> WW.IMOSHL.2019.G8

Let $\mathcal{L}$ be the set of all lines in the plane and let $f$ be a function that assigns to each line $\ell \in \mathcal{L}$ a point $f(\ell)$ on $\ell$. Suppose that for any point $X$, and for any three lines $\ell_1, \ell_2, \ell_3$ passing through $X$, the points $f(\ell_1), f(\ell_2), f(\ell_3)$ and $X$ lie on a circle.

Prove that there is a unique point $P$ such that $f(\ell)=P$ for any line $\ell$ passing through $P$.

<small>

* domain:Geom
* source:Australia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

The condition on $f$ is equivalent to the following: There is some function $g$ that assigns to each point $X$ a circle $g(X)$ passing through $X$ such that for any line $\ell$ passing through $X$, the point $f(\ell)$ lies on $g(X)$. (The function $g$ may not be uniquely defined for all points, if some points $X$ have at most one value of $f(\ell)$ other than $X$; for such points, an arbitrary choice is made.)

If there were two points $P$ and $Q$ with the given property, $f(PQ)$ would have to be both $P$ and $Q$, so there is at most one such point, and it will suffice to show that such a point exists.

**Solution.** We provide a complete characterisation of the functions satisfying the given condition.

Write $\angle(\ell_1,\ell_2)$ for the *directed* angle modulo $180^\circ$ between the lines $\ell_1$ and $\ell_2$. Given a point $P$ and an angle $\alpha \in (0,180^\circ)$, for each line $\ell$, let $\ell'$ be the line through $P$ satisfying $\angle(\ell',\ell)=\alpha$, and let $h_{P,\alpha}(\ell)$ be the intersection point of $\ell$ and $\ell'$. We will prove that there is some pair $(P,\alpha)$ such that $f$ and $h_{P,\alpha}$ are the same function. Then $P$ is the unique point in the problem statement.

Given an angle $\alpha$ and a point $P$, let a line $\ell$ be called *$(P,\alpha)$-good* if $f(\ell)=h_{P,\alpha}(\ell)$. Let a point $X \ne P$ be called *$(P,\alpha)$-good* if the circle $g(X)$ passes through $P$ and some point $Y \ne P,X$ on $g(X)$ satisfies $\angle(PY,YX)=\alpha$. It follows from this definition that if $X$ is $(P,\alpha)$-good then every point $Y \ne P,X$ of $g(X)$ satisfies this angle condition, so $h_{P,\alpha}(XY)=Y$ for every $Y \in g(X)$. Equivalently, $f(\ell) \in \{X,h_{P,\alpha}(\ell)\}$ for each line $\ell$ passing through $X$. This shows the following lemma.

**Lemma 1.** If $X$ is $(P,\alpha)$-good and $\ell$ is a line passing through $X$ then either $f(\ell)=X$ or $\ell$ is $(P,\alpha)$-good.

**Lemma 2.** If $X$ and $Y$ are different $(P,\alpha)$-good points, then line $XY$ is $(P,\alpha)$-good.

*Proof.* If $XY$ is not $(P,\alpha)$-good then by the previous Lemma, $f(XY)=X$ and similarly $f(XY)=Y$, but clearly this is impossible as $X \ne Y$.

**Lemma 3.** If $\ell_1$ and $\ell_2$ are different $(P,\alpha)$-good lines which intersect at $X \ne P$, then either $f(\ell_1)=X$ or $f(\ell_2)=X$ or $X$ is $(P,\alpha)$-good.

*Proof.* If $f(\ell_1),f(\ell_2) \ne X$, then $g(X)$ is the circumcircle of $X$, $f(\ell_1)$ and $f(\ell_2)$. Since $\ell_1$ and $\ell_2$ are $(P,\alpha)$-good lines, the angles

$$\angle(Pf(\ell_1),f(\ell_1)X)=\angle(Pf(\ell_2),f(\ell_2)X)=\alpha,$$

so $P$ lies on $g(X)$. Hence, $X$ is $(P,\alpha)$-good.

**Lemma 4.** If $\ell_1, \ell_2$ and $\ell_3$ are different $(P,\alpha)$-good lines which intersect at $X \ne P$, then $X$ is $(P,\alpha)$-good.

*Proof.* This follows from the previous Lemma since at most one of the three lines $\ell_i$ can satisfy $f(\ell_i)=X$ as the three lines are all $(P,\alpha)$-good.

**Lemma 5.** If $ABC$ is a triangle such that $A, B, C, f(AB), f(AC)$ and $f(BC)$ are all different points, then there is some point $P$ and some angle $\alpha$ such that $A, B$ and $C$ are $(P,\alpha)$-good points and $AB$, $BC$ and $CA$ are $(P,\alpha)$-good lines.

![](WW.IMOSHL.2019.G8A.png)

*Proof.* Let $D$, $E$, $F$ denote the points $f(BC)$, $f(AC)$, $f(AB)$, respectively. Then $g(A)$, $g(B)$ and $g(C)$ are the circumcircles of $AEF$, $BDF$ and $CDE$, respectively. Let $P \neq F$ be the second intersection of circles $g(A)$ and $g(B)$ (or, if these circles are tangent at $F$, then $P=F$). By Miquel’s theorem (or an easy angle chase), $g(C)$ also passes through $P$. Then by the cyclic quadrilaterals, the directed angles

$$\angle(PD,DC)=\angle(PF,FB)=\angle(PE,EA)=\alpha,$$

for some angle $\alpha$. Hence, lines $AB$, $BC$ and $CA$ are all $(P,\alpha)$-good, so by Lemma $3$, $A$, $B$ and $C$ are $(P,\alpha)$-good. (In the case where $P=D$, the line $PD$ in the equation above denotes the line which is tangent to $g(B)$ at $P=D$. Similar definitions are used for $PE$ and $PF$ in the cases where $P=E$ or $P=F$.)

Consider the set $\Omega$ of all points $(x,y)$ with integer coordinates $1\leqslant x,y\leqslant 1000$, and consider the set $L_\Omega$ of all horizontal, vertical and diagonal lines passing through at least one point in $\Omega$. A simple counting argument shows that there are $5998$ lines in $L_\Omega$. For each line $\ell$ in $L_\Omega$ we colour the point $f(\ell)$ red. Then there are at most $5998$ red points. Now we partition the points in $\Omega$ into $10000$ ten by ten squares. Since there are at most $5998$ red points, at least one of these squares $\Omega_{10}$ contains no red points. Let $(m,n)$ be the bottom left point in $\Omega_{10}$. Then the triangle with vertices $(m,n)$, $(m+1,n)$ and $(m,n+1)$ satisfies the condition of Lemma $5$, so these three vertices are all $(P,\alpha)$-good for some point $P$ and angle $\alpha$, as are the lines joining them. From this point on, we will simply call a point or line *good* if it is $(P,\alpha)$-good for this particular pair $(P,\alpha)$. Now by Lemma $1$, the line $x=m+1$ is good, as is the line $y=n+1$. Then Lemma $3$ implies that $(m+1,n+1)$ is good. By applying these two lemmas repeatedly, we can prove that the line $x+y=m+n+2$ is good, then the points $(m,n+2)$ and $(m+2,n)$ then the lines $x=m+2$ and $y=n+2$, then the points $(m+2,n+1)$, $(m+1,n+2)$ and $(m+2,n+2)$ and so on until we have prove that all points in $\Omega_{10}$ are good.

Now we will use this to prove that every point $S\neq P$ is good. Since $g(S)$ is a circle, it passes through at most two points of $\Omega_{10}$ on any vertical line, so at most $20$ points in total. Moreover, any line $\ell$ through $S$ intersects at most $10$ points in $\Omega_{10}$. Hence, there are at least eight lines $\ell$ through $S$ which contain a point $Q$ in $\Omega_{10}$ which is not on $g(S)$. Since $Q$ is not on $g(S)$, the point $f(\ell)\neq Q$. Hence, by Lemma $1$, the line $\ell$ is good. Hence, at least eight good lines pass through $S$, so by Lemma $4$, the point $S$ is good. Hence, every point $S\neq P$ is good, so by Lemma $2$, every line is good. In particular, every line $\ell$ passing through $P$ is good, and therefore satisfies $f(\ell)=P$, as required.


## Solution-2

**Common Preamble**

The condition on $f$ is equivalent to the following: There is some function $g$ that assigns to each point $X$ a circle $g(X)$ passing through $X$ such that for any line $\ell$ passing through $X$, the point $f(\ell)$ lies on $g(X)$. (The function $g$ may not be uniquely defined for all points, if some points $X$ have at most one value of $f(\ell)$ other than $X$; for such points, an arbitrary choice is made.)

If there were two points $P$ and $Q$ with the given property, $f(PQ)$ would have to be both $P$ and $Q$, so there is at most one such point, and it will suffice to show that such a point exists.

**Solution.** Note that for any distinct points $X,Y$, the circles $g(X)$ and $g(Y)$ meet on $XY$ at the point $f(XY)\in g(X)\cap g(Y)\cap (XY)$. We write $s(X,Y)$ for the second intersection point of circles $g(X)$ and $g(Y)$.

**Lemma 1.** Suppose that $X$, $Y$ and $Z$ are not collinear, and that $f(XY)\notin\{X,Y\}$ and similarly for $YZ$ and $ZX$. Then $s(X,Y)=s(Y,Z)=s(Z,X)$.

*Proof.* The circles $g(X)$, $g(Y)$ and $g(Z)$ through the vertices of triangle $XYZ$ meet pairwise on the corresponding edges (produced). By Miquel’s theorem, the second points of intersection of any two of the circles coincide. (See the diagram for Lemma $5$ of Solution $1$.)

Now pick any line $\ell$ and any six different points $Y_1,\ldots,Y_6$ on $\ell\setminus\{f(\ell)\}$. Pick a point $X$ not on $\ell$ or any of the circles $g(Y_i)$. Reordering the indices if necessary, we may suppose that $Y_1,\ldots,Y_4$ do not lie on $g(X)$, so that $f(XY_i)\notin\{X,Y_i\}$ for $1\leqslant i\leqslant 4$. By applying the above lemma to triangles $XY_iY_j$ for $1\leqslant i<j\leqslant 4$, we find that the points $s(Y_i,Y_j)$ and $s(X,Y_i)$ are all equal, to point $O$ say. Note that either $O$ does not lie on $\ell$, or $O=f(\ell)$, since $O\in g(Y_i)$.

Now consider an arbitrary point $X'$ not on $\ell$ or any of the circles $g(Y_i)$ for $1\leqslant i\leqslant 4$. As above, we see that there are two indices $1\leqslant i<j\leqslant 4$ such that $Y_i$ and $Y_j$ do not lie on $g(X')$. By applying the above lemma to triangle $X'Y_iY_j$ we see that $s(X',Y_i)=O$, and in particular $g(X')$ passes through $O$.

We will now show that $f(\ell')=O$ for all lines $\ell'$ through $O$. By the above note, we may assume that $\ell'\ne\ell$. Consider a variable point $X'\in\ell'\setminus\{O\}$ not on $\ell$ or any of the circles $g(Y_i)$ for $1\leqslant i\leqslant 4$. We know that $f(\ell')\in g(X')\cap\ell'=\{X',O\}$. Since $X'$ was suitably arbitrary, we have $f(\ell')=O$ as desired.


## Solution-3

**Common Preamble**

The condition on $f$ is equivalent to the following: There is some function $g$ that assigns to each point $X$ a circle $g(X)$ passing through $X$ such that for any line $\ell$ passing through $X$, the point $f(\ell)$ lies on $g(X)$. (The function $g$ may not be uniquely defined for all points, if some points $X$ have at most one value of $f(\ell)$ other than $X$; for such points, an arbitrary choice is made.)

If there were two points $P$ and $Q$ with the given property, $f(PQ)$ would have to be both $P$ and $Q$, so there is at most one such point, and it will suffice to show that such a point exists.

**Solution.** Notice that, for any two different points $X$ and $Y$, the point $f(XY)$ lies on both $g(X)$ and $g(Y)$, so any two such circles meet in at least one point. We refer to two circles as *cutting* only in the case where they cross, and so meet at exactly two points, thus excluding the cases where they are tangent or are the same circle.

*Lemma 1.* Suppose there is a point $P$ such that all circles $g(X)$ pass through $P$. Then $P$ has the given property.

*Proof.* Consider some line $\ell$ passing through $P$, and suppose that $f(\ell)\ne P$. Consider some $X\in\ell$ with $X\ne P$ and $X\ne f(\ell)$. Then $g(X)$ passes through all of $P$, $f(\ell)$ and $X$, but those three points are collinear, a contradiction.

*Lemma 2.* Suppose that, for all $\epsilon>0$, there is a point $P_\epsilon$ with $g(P_\epsilon)$ of radius at most $\epsilon$. Then there is a point $P$ with the given property.

*Proof.* Consider a sequence $\epsilon_i=2^{-i}$ and corresponding points $P_{\epsilon_i}$. Because the two circles $g(P_{\epsilon_i})$ and $g(P_{\epsilon_j})$ meet, the distance between $P_{\epsilon_i}$ and $P_{\epsilon_j}$ is at most $2^{1-i}+2^{1-j}$. As $\sum_i\epsilon_i$ converges, these points converge to some point $P$. For all $\epsilon>0$, the point $P$ has distance at most $2\epsilon$ from $P_\epsilon$, and all circles $g(X)$ pass through a point with distance at most $2\epsilon$ from $P_\epsilon$, so distance at most $4\epsilon$ from $P$. A circle that passes distance at most $4\epsilon$ from $P$ for all $\epsilon>0$ must pass through $P$, so by Lemma 1 the point $P$ has the given property.

*Lemma 3.* Suppose no two of the circles $g(X)$ cut. Then there is a point $P$ with the given property.

*Proof.* Consider a circle $g(X)$ with centre $Y$. The circle $g(Y)$ must meet $g(X)$ without cutting it, so has half the radius of $g(X)$. Repeating this argument, there are circles with arbitrarily small radius and the result follows by Lemma 2.

*Lemma 4.* Suppose there are six different points $A$, $B_1$, $B_2$, $B_3$, $B_4$, $B_5$ such that no three are collinear, no four are concyclic, and all the circles $g(B_i)$ cut pairwise at $A$. Then there is a point $P$ with the given property.

*Proof.* Consider some line $\ell$ through $A$ that does not pass through any of the $B_i$ and is not tangent to any of the $g(B_i)$. Fix some direction along that line, and let $X_\epsilon$ be the point on $\ell$ that has distance $\epsilon$ from $A$ in that direction. In what follows we consider only those $\epsilon$ for which $X_\epsilon$ does not lie on any $g(B_i)$ (this restriction excludes only finitely many possible values of $\epsilon$).

Consider the circle $g(X_\epsilon)$. Because no four of the $B_i$ are concyclic, at most three of them lie on this circle, so at least two of them do not. There must be some sequence of $\epsilon\to 0$ such that it is the same two of the $B_i$ for all $\epsilon$ in that sequence, so now restrict attention to that sequence, and suppose without loss of generality that $B_1$ and $B_2$ do not lie on $g(X_\epsilon)$ for any $\epsilon$ in that sequence.

Then $f(X_\epsilon B_1)$ is not $B_1$, so must be the other point of intersection of $X_\epsilon B_1$ with $g(B_1)$, and the same applies with $B_2$. Now consider the three points $X_\epsilon$, $f(X_\epsilon B_1)$ and $f(X_\epsilon B_2)$. As $\epsilon\to 0$, the angle at $X_\epsilon$ tends to $\angle B_1AB_2$ or $180^\circ-\angle B_1AB_2$, which is not $0$ or $180^\circ$ because no three of the points were collinear. All three distances between those points are bounded above by constant multiples of $\epsilon$ (in fact, if the triangle is scaled by a factor of $1/\epsilon$, it tends to a fixed triangle). Thus the circumradius of those three points, which is the radius of $g(X_\epsilon)$, is also bounded above by a constant multiple of $\epsilon$, and so the result follows by Lemma $2$.

*Lemma 5.* Suppose there are two points $A$ and $B$ such that $g(A)$ and $g(B)$ cut. Then there is a point $P$ with the given property.

*Proof.* Suppose that $g(A)$ and $g(B)$ cut at $C$ and $D$. One of those points, without loss of generality $C$, must be $f(AB)$, and so lie on the line $AB$. We now consider two cases, according to whether $D$ also lies on that line.

*Case 1: $D$ does not lie on that line.*

In this case, consider a sequence of $X_\epsilon$ at distance $\epsilon$ from $D$, tending to $D$ along some line that is not a tangent to either circle, but perturbed slightly (by at most $\epsilon^2$) to ensure that no three of the points $A$, $B$ and $X_\epsilon$ are collinear and no four are concyclic.

Consider the points $f(X_\epsilon A)$ and $f(X_\epsilon B)$, and the circles $g(X_\epsilon)$ on which they lie. The point $f(X_\epsilon A)$ might be either $A$ or the other intersection of $X_\epsilon A$ with the circle $g(A)$, and the same applies for $B$. If, for some sequence of $\epsilon\to 0$, both those points are the other point of intersection, the same argument as in the proof of Lemma $4$ applies to find arbitrarily small circles. Otherwise, we have either infinitely many of those circles passing through $A$, or infinitely many passing through $B$; without loss of generality, suppose infinitely many through $A$.

We now show we can find five points $B_i$ satisfying the conditions of Lemma $4$ (together with $A$). Let $B_1$ be any of the $X_\epsilon$ for which $g(X_\epsilon)$ passes through $A$. Then repeat the following four times, for $2\leqslant i\leqslant 5$.

Consider some line $\ell=X_\epsilon A$ (different from those considered for previous $i$) that is not tangent to any of the $g(B_j)$ for $j<i$, and is such that $f(\ell)=A$, so $g(Y)$ passes through $A$ for all $Y$ on that line. If there are arbitrarily small circles $g(Y)$ we are done by Lemma $2$, so the radii of such circles must be bounded below. But as $Y\to A$, along any line not tangent to $g(B_j)$, the radius of a circle through $Y$ and tangent to $g(B_j)$ at $A$ tends to $0$. So there must be some $Y$ such that $g(Y)$ cuts $g(B_j)$ at $A$ rather than being tangent to it there, for all of the previous $B_j$, and we may also pick it such that no three of the $B_i$ and $A$ are collinear and no four are concyclic. Let $B_i$ be this $Y$. Now the result follows by Lemma $4$.

*Case 2: $D$ does lie on that line.*

In this case, we follow a similar argument, but the sequence of $X_\epsilon$ needs to be slightly different. $C$ and $D$ both lie on the line $AB$, so one must be $A$ and the other must be $B$. Consider a sequence of $X_\epsilon$ tending to $B$. Rather than tending to $B$ along a straight line (with small perturbations), let the sequence be such that all the points are inside the two circles, with the angle between $X_\epsilon B$ and the tangent to $g(B)$ at $B$ tending to $0$.

Again consider the points $f(X_\epsilon A)$ and $f(X_\epsilon B)$. If, for some sequence of $\epsilon\to 0$, both those points are the other point of intersection with the respective circles, we see that the angle at $X_\epsilon$ tends to the angle between $AB$ and the tangent to $g(B)$ at $B$, which is not $0$ or $180^\circ$, while the distances tend to $0$ (although possibly slower than any multiple of $\epsilon$), so we have arbitrarily small circumradii and the result follows by Lemma $2$. Otherwise, we have either infinitely many of the circles $g(X_\epsilon)$ passing through $A$, or infinitely many passing through $B$, and the same argument as in the previous case enables us to reduce to Lemma $4$.

Lemmas $3$ and $5$ together cover all cases, and so the required result is proved.

### Comment

From the property that all circles $g(X)$ pass through the same point $P$, it is possible to deduce that the function $f$ has the form given in Solution 1. For any line $\ell$ not passing through $P$ we may define a corresponding angle $\alpha(\ell)$, which we must show is the same for all such lines. For any point $X\ne P$, with at least one line $\ell$ through $X$ and not through $P$, such that $f(\ell)\ne X$, this angle must be equal for all such lines through $X$ (by (directed) angles in the same segment of $g(X)$).

Now consider all horizontal and all vertical lines not through $P$. For any pair consisting of a horizontal line $\ell_1$ and a vertical line $\ell_2$, we have $\alpha(\ell_1)=\alpha(\ell_2)$ unless $f(\ell_1)$ or $f(\ell_2)$ is the point of intersection of those lines. Consider the bipartite graph whose vertices are those lines and where an edge joins a horizontal and a vertical line with the same value of $\alpha$. Considering a subgraph induced by $n$ horizontal and $n$ vertical lines, it must have at least $n^2-2n$ edges, so some horizontal line has edges to at least $n-2$ of the vertical lines. Thus, in the original graph, all but at most two of the vertical lines have the same value of $\alpha$, and likewise all but at most two of the horizontal lines have the same value of $\alpha$, and, restricting attention to suitable subsets of those lines, we see that this value must be the same for the vertical lines and for the horizontal lines.

But now we can extend this to *all* vertical and horizontal lines not through $P$ (and thus to lines in other directions as well, since the only requirement for ‘vertical’ and ‘horizontal’ above is that they are any two nonparallel directions). Consider any horizontal line $\ell_1$ not passing through $P$, and we wish to show that $\alpha(\ell_1)$ has the same value $\alpha$ it has for all but at most two lines not through $P$ in any direction. Indeed, we can deduce this by considering the intersection with any but at most five of the vertical lines: the only ones to exclude are the one passing through $P$, the one passing through $f(\ell_1)$, at most two such that $\alpha(\ell)\ne\alpha$, and the one passing through $h_{P,\alpha}(\ell_1)$ (defined as in Solution 1). So all lines $\ell$ not passing through $P$ have the same value of $\alpha(\ell)$.


## Solution-4

**Common Preamble**

The condition on $f$ is equivalent to the following: There is some function $g$ that assigns to each point $X$ a circle $g(X)$ passing through $X$ such that for any line $\ell$ passing through $X$, the point $f(\ell)$ lies on $g(X)$. (The function $g$ may not be uniquely defined for all points, if some points $X$ have at most one value of $f(\ell)$ other than $X$; for such points, an arbitrary choice is made.)

If there were two points $P$ and $Q$ with the given property, $f(PQ)$ would have to be both $P$ and $Q$, so there is at most one such point, and it will suffice to show that such a point exists.

**Solution.** For any point $X$, denote by $t(X)$ the line tangent to $g(X)$ at $X$; notice that $f(t(X))=X$, so $f$ is surjective.

*Step 1: We find a point $P$ for which there are at least two different lines $p_1$ and $p_2$ such that $f(p_i)=P$.*

Choose any point $X$. If $X$ does not have this property, take any $Y\in g(X)\setminus\{X\}$; then $f(XY)=Y$. If $Y$ does not have the property, $t(Y)=XY$, and the circles $g(X)$ and $g(Y)$ meet again at some point $Z$. Then $f(XZ)=Z=f(YZ)$, so $Z$ has the required property.

We will show that $P$ is the desired point. From now on, we fix two different lines $p_1$ and $p_2$ with $f(p_1)=f(p_2)=P$. Assume for contradiction that $f(\ell)=Q\ne P$ for some line $\ell$ through $P$. We fix $\ell$, and note that $Q\in g(P)$.

*Step 2: We prove that $P\in g(Q)$.*

Take an arbitrary point $X\in\ell\setminus\{P,Q\}$. Two cases are possible for the position of $t(X)$ in relation to the $p_i$; we will show that each case (and subcase) occurs for only finitely many positions of $X$, yielding a contradiction.

*Case 2.1: $t(X)$ is parallel to one of the $p_i$; say, to $p_1$.*

Let $t(X)$ cross $p_2$ at $R$. Then $g(R)$ is the circle $(PRX)$, as $f(RP)=P$ and $f(RX)=X$. Let $RQ$ cross $g(R)$ again at $S$. Then $f(RQ)\in\{R,S\}\cap g(Q)$, so $g(Q)$ contains one of the points $R$ and $S$.

If $R\in g(Q)$, then $R$ is one of finitely many points in the intersection $g(Q)\cap p_2$, and each of them corresponds to a unique position of $X$, since $RX$ is parallel to $p_1$.

If $S\in g(Q)$, then $\angle(QS,SP)=\angle(RS,SP)=\angle(RX,XP)=\angle(p_1,\ell)$, so $\angle(QS,SP)$ is constant for all such points $X$, and all points $S$ obtained in such a way lie on one circle $\gamma$ passing through $P$ and $Q$. Since $g(Q)$ does not contain $P$, it is different from $\gamma$, so there are only finitely many points $S$. Each of them uniquely determines $R$ and thus $X$.

![](WW.IMOSHL.2019.G8B.png)

So, Case 2.1 can occur for only finitely many points $X$.

*Case 2.2: $t(X)$ crosses $p_1$ and $p_2$ at $R_1$ and $R_2$, respectively.*

Clearly, $R_1\neq R_2$, as $t(X)$ is the tangent to $g(X)$ at $X$, and $g(X)$ meets $\ell$ only at $X$ and $Q$. Notice that $g(R_i)$ is the circle $(PXR_i)$. Let $R_iQ$ meet $g(R_i)$ again at $S_i$; then $S_i\neq Q$, as $g(R_i)$ meets $\ell$ only at $P$ and $X$. Then $f(R_iQ)\in\{R_i,S_i\}$, and we distinguish several subcases.

![](WW.IMOSHL.2019.G8C.png)

*Subcase 2.2.1: $f(R_1Q)=S_1$, $f(R_2Q)=S_2$; so $S_1,S_2\in g(Q)$.*

In this case we have $0=\angle(R_1X,XP)+\angle(XP,R_2X)=\angle(R_1S_1,S_1P)+\angle(S_2P,S_2R_2)=\angle(QS_1,S_1P)+\angle(S_2P,S_2Q)$, which shows $P\in g(Q)$.

*Subcase 2.2.2: $f(R_1Q)=R_1$, $f(R_2Q)=R_2$; so $R_1,R_2\in g(Q)$.*

This can happen for at most four positions of $X$ – namely, at the intersections of $\ell$ with a line of the form $K_1K_2$, where $K_i\in g(Q)\cap p_i$.

*Subcase 2.2.3: $f(R_1Q)=S_1$, $f(R_2Q)=R_2$ (the case $f(R_1Q)=R_1$, $f(R_2Q)=S_2$ is similar).*

In this case, there are at most two possible positions for $R_2$ – namely, the meeting points of $g(Q)$ with $p_2$. Consider one of them. Let $X$ vary on $\ell$. Then $R_1$ is the projection of $X$ to $p_1$ via $R_2$, $S_1$ is the projection of $R_1$ to $g(Q)$ via $Q$. Finally, $\angle(QS_1,S_1X)=\angle(R_1S_1,S_1X)=\angle(R_1P,PX)=\angle(p_1,\ell)\ne 0$, so $X$ is obtained by a fixed projective transform $g(Q)\to\ell$ from $S_1$. So, if there were three points $X$ satisfying the conditions of this subcase, the composition of the three projective transforms would be the identity. But, if we apply it to $X=Q$, we successively get some point $R_1'$, then $R_2$, and then some point different from $Q$, a contradiction.

Thus Case $2.2$ also occurs for only finitely many points $X$, as desired.

*Step 3: We show that $f(PQ)=P$, as desired.*

The argument is similar to that in Step $2$, with the roles of $Q$ and $X$ swapped. Again, we show that there are only finitely many possible positions for a point $X\in\ell\setminus\{P,Q\}$, which is absurd.

*Case 3.1: $t(Q)$ is parallel to one of the $p_i$; say, to $p_1$.*

Let $t(Q)$ cross $p_2$ at $R$; then $g(R)$ is the circle $(PRQ)$. Let $RX$ cross $g(R)$ again at $S$. Then $f(RX)\in\{R,S\}\cap g(X)$, so $g(X)$ contains one of the points $R$ and $S$.

![](WW.IMOSHL.2019.G8D.png)

*Subcase 3.1.1: $S=f(RX)\in g(X)$.*

We have $\angle(t(X),QX)=\angle(SX,SQ)=\angle(SR,SQ)=\angle(PR,PQ)=\angle(p_2,\ell)$. Hence $t(X)\parallel p_2$. Now we recall Case $2.1$: we let $t(X)$ cross $p_1$ at $R'$, so $g(R')=(PR'X)$, and let $R'Q$ meet $g(R')$ again at $S'$; notice that $S'\ne Q$. Excluding one position of $X$, we may assume that $R'\notin g(Q)$, so $R'\ne f(R'Q)$. Therefore, $S'=f(R'Q)\in g(Q)$. But then, as in Case $2.1$, we get $\angle(t(Q),PQ)=\angle(QS',S'P)=\angle(R'X,XP)=\angle(p_2,\ell)$. This means that $t(Q)$ is parallel to $p_2$, which is impossible.

*Subcase 3.1.2: $R=f(RX)\in g(X)$.*

In this case, we have $\angle(t(X),\ell)=\angle(RX,RQ)=\angle(RX,p_1)$. Again, let $R'=t(X)\cap p_1$; this point exists for all but at most one position of $X$. Then $g(R')=(R'XP)$; let $R'Q$ meet $g(R')$ again at $S'$. Due to $\angle(R'X,XR)=\angle(QX,QR)=\angle(\ell,p_1)$, $R'$ determines $X$ in at most two ways, so for all but finitely many positions of $X$ we have $R'\notin g(Q)$. Therefore, for those positions we have $S'=f(R'Q)\in g(Q)$. But then $\angle(RX,p_1)=\angle(R'X,XP)=\angle(R'S',S'P)=\angle(QS',S'P)=\angle(t(Q),QP)$ is fixed, so this case can hold only for one specific position of $X$ as well.

Thus, in Case $3.1$, there are only finitely many possible positions of $X$, yielding a contradiction.

*Case 3.2: $t(Q)$ crosses $p_1$ and $p_2$ at $R_1$ and $R_2$, respectively.*

By Step $2$, $R_1\ne R_2$. Notice that $g(R_i)$ is the circle $(PQR_i)$. Let $R_iX$ meet $g(R_i)$ at $S_i$; then $S_i\ne X$. Then $f(R_iX)\in\{R_i,S_i\}$, and we distinguish several subcases.

![](WW.IMOSHL.2019.G8E.png)

*Subcase 3.2.1: $f(R_1X)=S_1$ and $f(R_2X)=S_2$, so $S_1,S_2\in g(X)$.*

As in Subcase $2.2.1$, we have $0=\angle(R_1Q,QP)+\angle(QP,R_2Q)=\angle(XS_1,S_1P)+\angle(S_2P,S_2X)$, which shows $P\in g(X)$. But $X,Q\in g(X)$ as well, so $g(X)$ meets $\ell$ at three distinct points, which is absurd.

*Subcase 3.2.2: $f(R_1X)=R_1$, $f(R_2X)=R_2$, so $R_1,R_2\in g(X)$.*

Now three distinct collinear points $R_1$, $R_2$, and $Q$ belong to $g(X)$, which is impossible.

*Subcase 3.2.3: $f(R_1X)=S_1$, $f(R_2X)=R_2$ (the case $f(R_1X)=R_1$, $f(R_2X)=S_2$ is similar).*

We have $\angle(XR_2,R_2Q)=\angle(XS_1,S_1Q)=\angle(R_1S_1,S_1Q)=\angle(R_1P,PQ)=\angle(p_1,\ell)$, so this case can occur for a unique position of $X$.

Thus, in Case $3.2$, there is only a unique position of $X$, again yielding the required contradiction.



# <lo-sample/> WW.IMOSHL.2019.N1

Find all pairs $(m,n)$ of positive integers satisfying the equation

$$(2^n-1)(2^n-2)(2^n-4)\cdots(2^n-2^{n-1})=m! \tag{1}$$

<small>

* domain:NT
* source:El Salvador
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The only such pairs are $(1,1)$ and $(3,2)$.

</small>

## Solution-1

**Answer:** The only such pairs are $(1,1)$ and $(3,2)$.

**Common Preamble**

In all solutions, for any prime $p$ and positive integer $N$, we will denote by $v_p(N)$ the exponent of the largest power of $p$ that divides $N$. The left-hand side of $(1)$ will be denoted by $L_n$; that is, $L_n=(2^n-1)(2^n-2)(2^n-4)\cdots(2^n-2^{n-1})$.

**Solution.** We will get an upper bound on $n$ from the speed at which $v_2(L_n)$ grows.

From

$$L_n=(2^n-1)(2^n-2)\cdots(2^n-2^{n-1})=2^{1+2+\cdots+(n-1)}(2^n-1)(2^{n-1}-1)\cdots(2^1-1)$$

we read

$$v_2(L_n)=1+2+\cdots+(n-1)=\frac{n(n-1)}{2}.$$

On the other hand, $v_2(m!)$ is expressed by the Legendre formula as

$$v_2(m!)=\sum_{i=1}^{\infty}\left\lfloor\frac{m}{2^i}\right\rfloor.$$

As usual, by omitting the floor functions,

$$v_2(m!)<\sum_{i=1}^{\infty}\frac{m}{2^i}=m.$$

Thus, $L_n=m!$ implies the inequality

$$\frac{n(n-1)}{2}<m. \tag{2}$$

In order to obtain an opposite estimate, observe that

$$L_n=(2^n-1)(2^n-2)\cdots(2^n-2^{n-1})<(2^n)^n=2^{n^2}.$$

We claim that

$$2^{n^2}<\left(\frac{n(n-1)}{2}\right)!\quad\text{for }n\geqslant 6. \tag{3}$$

For $n=6$ the estimate $(3)$ is true because $2^{6^2}<6.9\cdot 10^{10}$ and $\left(\frac{n(n-1)}{2}\right)!=15!>1.3\cdot 10^{12}$.

For $n\geqslant 7$ we prove $(3)$ by the following inequalities:

$$\begin{aligned}
\left(\frac{n(n-1)}{2}\right)!&=15!\cdot 16\cdot 17\cdots\frac{n(n-1)}{2}>2^{36}\cdot 16^{\frac{n(n-1)}{2}-15}\\
&=2^{2n(n-1)-24}=2^{n^2}\cdot 2^{n(n-2)-24}>2^{n^2}.
\end{aligned}$$

Putting together $(2)$ and $(3)$, for $n \geqslant 6$ we get a contradiction, since

$$L_n < 2^{n^2} < \left(\frac{n(n-1)}{2}\right)! < m! = L_n.$$

Hence $n \geqslant 6$ is not possible.

Checking manually the cases $n \leqslant 5$ we find

$$\begin{aligned}
L_1 &= 1 = 1!, & L_2 &= 6 = 3!, & 5! < L_3 &= 168 < 6!,\\
7! < L_4 &= 20\,160 < 8! & \text{and} && 10! < L_5 &= 9\,999\,360 < 11!.
\end{aligned}$$

So, there are two solutions:

$$(m,n) \in \{(1,1),(3,2)\}.$$


## Solution-2

**Answer:** The only such pairs are $(1,1)$ and $(3,2)$.

**Common Preamble**

In all solutions, for any prime $p$ and positive integer $N$, we will denote by $v_p(N)$ the exponent of the largest power of $p$ that divides $N$. The left-hand side of $(1)$ will be denoted by $L_n$; that is, $L_n=(2^n-1)(2^n-2)(2^n-4)\cdots(2^n-2^{n-1})$.

**Solution.** Like in the previous solution, the cases $n = 1,2,3,4$ are checked manually. We will exclude $n \geqslant 5$ by considering the exponents of $3$ and $31$ in $(1)$.

For odd primes $p$ and distinct integers $a,b$, coprime to $p$, with $p \mid a-b$, the Lifting The Exponent lemma asserts that

$$v_p(a^k-b^k)=v_p(a-b)+v_p(k).$$

Notice that $3$ divides $2^k-1$ if only if $k$ is even; moreover, by the Lifting The Exponent lemma we have

$$v_3(2^{2k}-1)=v_3(4^k-1)=1+v_3(k)=v_3(3k).$$

Hence,

$$v_3(L_n)=\sum_{2k\leqslant n}v_3(4^k-1)=\sum_{k\leqslant\lfloor n/2\rfloor}v_3(3k).$$

Notice that the last expression is precisely the exponent of $3$ in the prime factorisation of $(3\lfloor\frac n2\rfloor)!$. Therefore

$$v_3(m!)=v_3(L_n)=v_3\left((3\lfloor\tfrac n2\rfloor)!\right)$$

$$3\left\lfloor\frac n2\right\rfloor\leqslant m\leqslant 3\left\lfloor\frac n2\right\rfloor+2. \tag{4}$$

Suppose that $n \geqslant 5$. Note that every fifth factor in $L_n$ is divisible by $31=2^5-1$, and hence we have $v_{31}(L_n)\geqslant\lfloor\frac n5\rfloor$. Then

$$\frac n{10}\leqslant\left\lfloor\frac n5\right\rfloor\leqslant v_{31}(L_n)=v_{31}(m!)=\sum_{k=1}^{\infty}\left\lfloor\frac m{31^k}\right\rfloor<\sum_{k=1}^{\infty}\frac m{31^k}=\frac m{30}. \tag{5}$$

By combining $(4)$ and $(5)$,

$$3n<m\leqslant\frac{3n}{2}+2$$

so $n<\frac43$ which is inconsistent with the inequality $n\geqslant 5$.

### Comment 1

There are many combinations of the ideas above; for example combining $(2)$ and $(4)$ also provides $n<5$. Obviously, considering the exponents of any two primes in $(1)$, or considering one prime and the magnitude orders lead to an upper bound on $n$ and $m$.

### Comment 2

This problem has a connection to group theory. Indeed, the left-hand side is the order of the group $GL_n(\mathbb{F}_2)$ of invertible $n$-by-$n$ matrices with entries modulo $2$, while the right-hand side is the order of the symmetric group $S_m$ on $m$ elements. The result thus shows that the only possible isomorphisms between these groups are $GL_1(\mathbb{F}_2) \cong S_1$ and $GL_2(\mathbb{F}_2) \cong S_3$, and there are in fact isomorphisms in both cases. In general, $GL_n(\mathbb{F}_2)$ is a simple group for $n \geqslant 3$, as it is isomorphic to $PSL_n(\mathbb{F}_2)$.

There is also a near-solution of interest: the left-hand side for $n = 4$ is *half* of the right-hand side when $m = 8$; this turns out to correspond to an isomorphism $GL_4(\mathbb{F}_2) \cong A_8$ with the alternating group on eight elements.

However, while this indicates that the problem is a useful one, knowing group theory is of no use in solving it!



# <lo-sample/> WW.IMOSHL.2019.N2

Find all triples $(a,b,c)$ of positive integers such that $a^3+b^3+c^3=(abc)^2$.

<small>

* domain:NT
* source:Nigeria
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The solutions are $(1,2,3)$ and its permutations.

</small>

## Solution-1

**Answer:** The solutions are $(1,2,3)$ and its permutations.

**Common Preamble**

Note that the equation is symmetric. In all solutions, we will assume without loss of generality that $a\geqslant b\geqslant c$, and prove that the only solution is $(a,b,c)=(3,2,1)$.

The first two solutions all start by proving that $c=1$.

**Solution.** We will start by proving that $c=1$. Note that

$$3a^3\geqslant a^3+b^3+c^3>a^3.$$

So $3a^3\geqslant (abc)^2>a^3$ and hence $3a\geqslant b^2c^2>a$. Now $b^3+c^3=a^2(b^2c^2-a)\geqslant a^2$, and so

$$18b^3\geqslant 9(b^3+c^3)\geqslant 9a^2\geqslant b^4c^4\geqslant b^3c^5,$$

so $18\geqslant c^5$ which yields $c=1$.

Now, note that we must have $a>b$, as otherwise we would have $2b^3+1=b^4$ which has no positive integer solutions. So

$$a^3-b^3\geqslant (b+1)^3-b^3>1$$

and

$$2a^3>1+a^3+b^3>a^3,$$

which implies $2a^3>a^2b^2>a^3$ and so $2a>b^2>a$. Therefore

$$4(1+b^3)=4a^2(b^2-a)\geqslant 4a^2>b^4,$$

so $4>b^3(b-4)$; that is, $b\leqslant 4$.

Now, for each possible value of $b$ with $2\leqslant b\leqslant 4$ we obtain a cubic equation for $a$ with constant coefficients. These are as follows:

$$\begin{aligned}
b=2:\qquad &a^3-4a^2+9=0\\
b=3:\qquad &a^3-9a^2+28=0\\
b=4:\qquad &a^3-16a^2+65=0.
\end{aligned}$$

The only case with an integer solution for $a$ with $b\leqslant a$ is $b=2$, leading to $(a,b,c)=(3,2,1)$.

### Comment 1.1

Instead of writing down each cubic equation explicitly, we could have just observed that $a^2\mid b^3+1$, and for each choice of $b$ checked each square factor of $b^3+1$ for $a^2$.

We could also have observed that, with $c=1$, the relation $18b^3\geqslant b^4c^4$ becomes $b\leqslant 18$, and we can simply check all possibilities for $b$ (instead of working to prove that $b\leqslant 4$). This check becomes easier after using the factorisation $b^3+1=(b+1)(b^2-b+1)$ and observing that no prime besides $3$ can divide both of the factors.

### Comment 1.2

Another approach to finish the problem after establishing that $c\leqslant 1$ is to set $k=b^2c^2-a$, which is clearly an integer and must be positive as it is equal to $(b^3+c^3)/a^2$. Then we divide into cases based on whether $k=1$ or $k\geqslant 2$; in the first case, we have $b^3+1=a^2=(b^2-1)^2$ whose only positive root is $b=2$, and in the second case we have $b^2\leqslant 3a$, and so

$$b^4\leqslant (3a)^2\leqslant \frac{9}{2}(ka^2)=\frac{9}{2}(b^3+1),$$

which implies that $b\leqslant 4$.


## Solution-2

**Answer:** The solutions are $(1,2,3)$ and its permutations.

**Common Preamble**

Note that the equation is symmetric. In all solutions, we will assume without loss of generality that $a\geqslant b\geqslant c$, and prove that the only solution is $(a,b,c)=(3,2,1)$.

The first two solutions all start by proving that $c=1$.

**Solution.** Again, we will start by proving that $c = 1$. Suppose otherwise that $c \geqslant 2$. We have $a^3 + b^3 + c^3 \leqslant 3a^3$, so $b^2c^2 \leqslant 3a$. Since $c \geqslant 2$, this tells us that $b \leqslant \sqrt{3a/4}$. As the right-hand side of the original equation is a multiple of $a^2$, we have $a^2 \leqslant 2b^3 \leqslant 2(3a/4)^{3/2}$. In other words, $a \leqslant \frac{27}{16} < 2$, which contradicts the assertion that $a \geqslant c \geqslant 2$. So there are no solutions in this case, and so we must have $c = 1$.

Now, the original equation becomes $a^3 + b^3 + 1 = a^2b^2$. Observe that $a \geqslant 2$, since otherwise $a = b = 1$ as $a \geqslant b$.

The right-hand side is a multiple of $a^2$, so the left-hand side must be as well. Thus, $b^3 + 1 \geqslant a^2$. Since $a \geqslant b$, we also have

$$b^2 = a + \frac{b^3 + 1}{a^2} \leqslant 2a + \frac{1}{a^2}$$

and so $b^2 \leqslant 2a$ since $b^2$ is an integer. Thus $(2a)^{3/2} + 1 \geqslant b^3 + 1 \geqslant a^2$, from which we deduce $a \leqslant 8$.

Now, for each possible value of $a$ with $2 \leqslant a \leqslant 8$ we obtain a cubic equation for $b$ with constant coefficients. These are as follows:

$$\begin{aligned}
a = 2 &: \qquad b^3 - 4b^2 + 9 = 0\\
a = 3 &: \qquad b^3 - 9b^2 + 28 = 0\\
a = 4 &: \qquad b^3 - 16b^2 + 65 = 0\\
a = 5 &: \qquad b^3 - 25b^2 + 126 = 0\\
a = 6 &: \qquad b^3 - 36b^2 + 217 = 0\\
a = 7 &: \qquad b^3 - 49b^2 + 344 = 0\\
a = 8 &: \qquad b^3 - 64b^2 + 513 = 0.
\end{aligned}$$

The only case with an integer solution for $b$ with $a \geqslant b$ is $a = 3$, leading to $(a,b,c) = (3,2,1)$.

### Comment 2.1

As in Solution 1, instead of writing down each cubic equation explicitly, we could have just observed that $b^2 \mid a^3 + 1$, and for each choice of $a$ checked each square factor of $a^3 + 1$ for $b^2$.

### Comment 2.2

This solution does not require initially proving that $c = 1$, in which case the bound would become $a \leqslant 108$. The resulting cases could, in principle, be checked by a particularly industrious student.


## Solution-3

**Answer:** The solutions are $(1,2,3)$ and its permutations.

**Common Preamble**

Note that the equation is symmetric. In all solutions, we will assume without loss of generality that $a\geqslant b\geqslant c$, and prove that the only solution is $(a,b,c)=(3,2,1)$.

The first two solutions all start by proving that $c=1$.

**Solution.** Set $k = (b^3 + c^3)/a^2 \leqslant 2a$, and rewrite the original equation as $a + k = (bc)^2$. Since $b^3$ and $c^3$ are positive integers, we have $(bc)^3 \geqslant b^3 + c^3 - 1 = ka^2 - 1$, so

$$a + k \geqslant (ka^2 - 1)^{2/3}.$$

As in Comment 1.2, $k$ is a positive integer; for each value of $k \geqslant 1$, this gives us a polynomial inequality satisfied by $a$:

$$k^2a^4 - a^3 - 5ka^2 - 3k^2a - (k^3 - 1) \leqslant 0.$$

We now prove that $a \leqslant 3$. Indeed,

$$0 \geqslant \frac{k^2a^4 - a^3 - 5ka^2 - 3k^2a - (k^3 - 1)}{k^2} \geqslant a^4 - a^3 - 5a^2 - 3a - k \geqslant a^4 - a^3 - 5a^2 - 5a,$$

which fails when $a \geqslant 4$.

This leaves ten triples with $3 \geqslant a \geqslant b \geqslant c \geqslant 1$, which may be checked manually to give $(a,b,c) = (3,2,1)$.


## Solution-4

**Answer:** The solutions are $(1,2,3)$ and its permutations.

**Common Preamble**

Note that the equation is symmetric. In all solutions, we will assume without loss of generality that $a\geqslant b\geqslant c$, and prove that the only solution is $(a,b,c)=(3,2,1)$.

The first two solutions all start by proving that $c=1$.

**Solution.** Again, observe that $b^3+c^3=a^2(b^2c^2-a)$, so $b\leqslant a\leqslant b^2c^2-1$.

We consider the function $f(x)=x^2(b^2c^2-x)$. It can be seen that that on the interval $[0,b^2c^2-1]$ the function $f$ is increasing if $x<\frac{2}{3}b^2c^2$ and decreasing if $x>\frac{2}{3}b^2c^2$. Consequently, it must be the case that

$$b^3+c^3=f(a)\geqslant\min\left(f(b),f(b^2c^2-1)\right).$$

First, suppose that $b^3+c^3\geqslant f(b^2c^2-1)$. This may be written $b^3+c^3\geqslant(b^2c^2-1)^2$, and so

$$2b^3\geqslant b^3+c^3\geqslant(b^2c^2-1)^2>b^4c^4-2b^2c^2\geqslant b^4c^4-2b^3c^4.$$

Thus, $(b-2)c^4<2$, and the only solutions to this inequality have $(b,c)=(2,2)$ or $b\leqslant 3$ and $c=1$. It is easy to verify that the only case giving a solution for $a\geqslant b$ is $(a,b,c)=(3,2,1)$.

Otherwise, suppose that $b^3+c^3=f(a)\geqslant f(b)$. Then, we have

$$2b^3\geqslant b^3+c^3=a^2(b^2c^2-a)\geqslant b^2(b^2c^2-b).$$

Consequently $bc^2\leqslant 3$, with strict inequality in the case that $b\ne c$. Hence $c=1$ and $b\leqslant 2$. Both of these cases have been considered already, so we are done.

### Comment 4.1

Instead of considering which of $f(b)$ and $f(b^2c^2-1)$ is less than $f(a)$, we may also proceed by explicitly dividing into cases based on whether $a\geqslant\frac{2}{3}b^2c^2$ or $a<\frac{2}{3}b^2c^2$. The first case may now be dealt with as follows. We have $b^3c^3+1\geqslant b^3+c^3$ as $b^3$ and $c^3$ are positive integers, so we have

$$b^3c^3+1\geqslant b^3+c^3\geqslant a^2\geqslant\frac{4}{9}b^4c^4.$$

This implies $bc\leqslant 2$, and hence $c=1$ and $b\leqslant 2$.



# <lo-sample/> WW.IMOSHL.2019.N3

We say that a set $S$ of integers is *rootiful* if, for any positive integer $n$ and any $a_0,a_1,\ldots,a_n\in S$, all integer roots of the polynomial $a_0+a_1x+\cdots+a_nx^n$ are also in $S$. Find all rootiful sets of integers that contain all numbers of the form $2^a-2^b$ for positive integers $a$ and $b$.

<small>

* domain:NT
* source:Czech Republic
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The set $\mathbb{Z}$ of all integers is the only such rootiful set.

</small>

## Solution-1

**Answer:** The set $\mathbb{Z}$ of all integers is the only such rootiful set.

The set $\mathbb{Z}$ of all integers is clearly rootiful. We shall prove that any rootiful set $S$ containing all the numbers of the form $2^a-2^b$ for $a,b\in\mathbb{Z}_{>0}$ must be all of $\mathbb{Z}$.

First, note that $0=2^1-2^1\in S$ and $2=2^2-2^1\in S$. Now, $-1\in S$, since it is a root of $2x+2$, and $1\in S$, since it is a root of $2x^2-x-1$. Also, if $n\in S$ then $-n$ is a root of $x+n$, so it suffices to prove that all positive integers must be in $S$.

Now, we claim that any positive integer $n$ has a multiple in $S$. Indeed, suppose that $n=2^\alpha\cdot t$ for $\alpha\in\mathbb{Z}_{\geqslant 0}$ and $t$ odd. Then $t\mid 2^{\phi(t)}-1$, so $n\mid 2^{\alpha+\phi(t)+1}-2^{\alpha+1}$. Moreover, $2^{\alpha+\phi(t)+1}-2^{\alpha+1}\in S$, and so $S$ contains a multiple of every positive integer $n$.

We will now prove by induction that all positive integers are in $S$. Suppose that $0,1,\ldots,n-1\in S$; furthermore, let $N$ be a multiple of $n$ in $S$. Consider the base-$n$ expansion of $N$, say $N=a_kn^k+a_{k-1}n^{k-1}+\cdots+a_1n+a_0$. Since $0\leqslant a_i<n$ for each $a_i$, we have that all the $a_i$ are in $S$. Furthermore, $a_0=0$ since $N$ is a multiple of $n$. Therefore, $a_kn^k+a_{k-1}n^{k-1}+\cdots+a_1n-N=0$, so $n$ is a root of a polynomial with coefficients in $S$. This tells us that $n\in S$, completing the induction.


## Solution-2

**Answer:** The set $\mathbb{Z}$ of all integers is the only such rootiful set.

As in the previous solution, we can prove that $0,1$ and $-1$ must all be in any rootiful set $S$ containing all numbers of the form $2^a-2^b$ for $a,b\in\mathbb{Z}_{>0}$.

We show that, in fact, every integer $k$ with $|k|>2$ can be expressed as a root of a polynomial whose coefficients are of the form $2^a-2^b$. Observe that it suffices to consider the case where $k$ is positive, as if $k$ is a root of $a_nx^n+\cdots+a_1x+a_0=0$, then $-k$ is a root of $(-1)^na_nx^n+\cdots-a_1x+a_0=0$.

Note that

$$(2^{a_n}-2^{b_n})k^n+\cdots+(2^{a_0}-2^{b_0})=0$$

is equivalent to

$$2^{a_n}k^n+\cdots+2^{a_0}=2^{b_n}k^n+\cdots+2^{b_0}.$$

Hence our aim is to show that two numbers of the form $2^{a_n}k^n+\cdots+2^{a_0}$ are equal, for a fixed value of $n$. We consider such polynomials where every term $2^{a_i}k^i$ is at most $2k^n$; in other words, where $2\leqslant 2^{a_i}\leqslant 2k^{n-i}$, or, equivalently, $1\leqslant a_i\leqslant 1+(n-i)\log_2 k$. Therefore, there must be $1+\lfloor(n-i)\log_2 k\rfloor$ possible choices for $a_i$ satisfying these constraints.

The number of possible polynomials is then

$$\prod_{i=0}^{n}(1+\lfloor(n-i)\log_2 k\rfloor)\geqslant\prod_{i=0}^{n-1}(n-i)\log_2 k=n!(\log_2 k)^n$$

where the inequality holds as $1+\lfloor x\rfloor\geqslant x$.

As there are $(n+1)$ such terms in the polynomial, each at most $2k^n$, such a polynomial must have value at most $2k^n(n+1)$. However, for large $n$, we have $n!(\log_2 k)^n>2k^n(n+1)$. Therefore there are more polynomials than possible values, so some two must be equal, as required.



# <lo-sample/> WW.IMOSHL.2019.N4

Let $\mathbb{Z}_{>0}$ be the set of positive integers. A positive integer constant $C$ is given. Find all functions $f:\mathbb{Z}_{>0}\to\mathbb{Z}_{>0}$ such that, for all positive integers $a$ and $b$ satisfying $a+b>C$,

$$a+f(b)\mid a^2+bf(a). \tag{*}$$

<small>

* domain:NT
* source:Croatia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:The functions satisfying $(*)$ are exactly the functions $f(a)=ka$ for some constant $k\in\mathbb{Z}_{>0}$ (irrespective of the value of $C$).

</small>

## Solution-1

**Answer:** The functions satisfying $(*)$ are exactly the functions $f(a)=ka$ for some constant $k\in\mathbb{Z}_{>0}$ (irrespective of the value of $C$).

**Common Preamble**

It is easy to verify that the functions $f(a)=ka$ satisfy $(*)$. Thus, in the proofs below, we will only focus on the converse implication: that condition $(*)$ implies that $f=ka$.

A common minor part of these solutions is the derivation of some relatively easy bounds on the function $f$. An upper bound is easily obtained by setting $a=1$ in $(*)$, giving the inequality

$$f(b)\leqslant b\cdot f(1)$$

for all sufficiently large $b$. The corresponding lower bound is only marginally more difficult to obtain: substituting $b=1$ in the original equation shows that

$$a+f(1)\mid (a^2+f(a))-(a-f(1))\cdot(a+f(1))=f(1)^2+f(a)$$

for all sufficiently large $a$. It follows from this that one has the lower bound

$$f(a)\geqslant a+f(1)\cdot(1-f(1)),$$

again for all sufficiently large $a$.

Each of the following proofs makes use of at least one of these bounds.

**Solution.** First, we show that $b\mid f(b)^2$ for all $b$. To do this, we choose a large positive integer $n$ so that $nb-f(b)\geqslant C$. Setting $a=nb-f(b)$ in $(*)$ then shows that

$$nb\mid (nb-f(b))^2+bf(nb-f(b))$$

so that $b\mid f(b)^2$ as claimed.

Now in particular we have that $p\mid f(p)$ for every prime $p$. If we write $f(p)=k(p)\cdot p$, then the bound $f(p)\leqslant f(1)\cdot p$ (valid for $p$ sufficiently large) shows that some value $k$ of $k(p)$ must be attained for infinitely many $p$. We will show that $f(a)=ka$ for all positive integers $a$. To do this, we substitute $b=p$ in $(*)$, where $p$ is any sufficiently large prime for which $k(p)=k$, obtaining

$$a+kp\mid (a^2+pf(a))-a(a+kp)=pf(a)-pka.$$

For suitably large $p$ we have $\gcd(a+kp,p)=1$, and hence we have

$$a+kp\mid f(a)-ka.$$

But the only way this can hold for arbitrarily large $p$ is if $f(a)-ka=0$. This concludes the proof.

### Comment

There are other ways to obtain the divisibility $p\mid f(p)$ for primes $p$, which is all that is needed in this proof. For instance, if $f(p)$ were not divisible by $p$ then the arithmetic progression $p^2+bf(p)$ would attain prime values for infinitely many $b$ by Dirichlet’s Theorem: hence, for these pairs $p,b$, we would have $p+f(b)=p^2+bf(p)$. Substituting $a\mapsto b$ and $b\mapsto p$ in $(*)$ then shows that $(f(p)^2-p^2)(p-1)$ is divisible by $b+f(p)$ and hence vanishes, which is impossible since $p\nmid f(p)$ by assumption.


## Solution-2

**Answer:** The functions satisfying $(*)$ are exactly the functions $f(a)=ka$ for some constant $k\in\mathbb{Z}_{>0}$ (irrespective of the value of $C$).

**Common Preamble**

It is easy to verify that the functions $f(a)=ka$ satisfy $(*)$. Thus, in the proofs below, we will only focus on the converse implication: that condition $(*)$ implies that $f=ka$.

A common minor part of these solutions is the derivation of some relatively easy bounds on the function $f$. An upper bound is easily obtained by setting $a=1$ in $(*)$, giving the inequality

$$f(b)\leqslant b\cdot f(1)$$

for all sufficiently large $b$. The corresponding lower bound is only marginally more difficult to obtain: substituting $b=1$ in the original equation shows that

$$a+f(1)\mid (a^2+f(a))-(a-f(1))\cdot(a+f(1))=f(1)^2+f(a)$$

for all sufficiently large $a$. It follows from this that one has the lower bound

$$f(a)\geqslant a+f(1)\cdot(1-f(1)),$$

again for all sufficiently large $a$.

Each of the following proofs makes use of at least one of these bounds.

**Solution.** First, we substitute $b=1$ in $(*)$ and rearrange to find that

$$\frac{f(a)+f(1)^2}{a+f(1)}=f(1)-a+\frac{a^2+f(a)}{a+f(1)}$$

is a positive integer for sufficiently large $a$. Since $f(a)\leqslant af(1)$, for all sufficiently large $a$, it follows that $\frac{f(a)+f(1)^2}{a+f(1)}\leqslant f(1)$ also and hence there is a positive integer $k$ such that $\frac{f(a)+f(1)^2}{a+f(1)}=k$ for infinitely many values of $a$. In other words,

$$f(a)=ka+f(1)\cdot(k-f(1))$$

for infinitely many $a$.

Fixing an arbitrary choice of $a$ in $(*)$, we have that

$$\frac{a^2+bf(a)}{a+kb+f(1)\cdot(k-f(1))}$$

is an integer for infinitely many $b$ (the same $b$ as above, maybe with finitely many exceptions). On the other hand, for $b$ taken sufficiently large, this quantity becomes arbitrarily close to $\frac{f(a)}{k}$; this is only possible if $\frac{f(a)}{k}$ is an integer and

$$\frac{a^2+bf(a)}{a+kb+f(1)\cdot(k-f(1))}=\frac{f(a)}{k}$$

for infinitely many $b$. This rearranges to

$$\frac{f(a)}{k}\cdot(a+f(1)\cdot(k-f(1)))=a^2. \tag{**}$$

Hence $a^2$ is divisible by $a+f(1)\cdot(k-f(1))$, and hence so is $f(1)^2(k-f(1))^2$. The only way this can occur for all $a$ is if $k=f(1)$, in which case $(**)$ provides that $f(a)=ka$ for all $a$, as desired.


## Solution-3

**Answer:** The functions satisfying $(*)$ are exactly the functions $f(a)=ka$ for some constant $k\in\mathbb{Z}_{>0}$ (irrespective of the value of $C$).

**Common Preamble**

It is easy to verify that the functions $f(a)=ka$ satisfy $(*)$. Thus, in the proofs below, we will only focus on the converse implication: that condition $(*)$ implies that $f=ka$.

A common minor part of these solutions is the derivation of some relatively easy bounds on the function $f$. An upper bound is easily obtained by setting $a=1$ in $(*)$, giving the inequality

$$f(b)\leqslant b\cdot f(1)$$

for all sufficiently large $b$. The corresponding lower bound is only marginally more difficult to obtain: substituting $b=1$ in the original equation shows that

$$a+f(1)\mid (a^2+f(a))-(a-f(1))\cdot(a+f(1))=f(1)^2+f(a)$$

for all sufficiently large $a$. It follows from this that one has the lower bound

$$f(a)\geqslant a+f(1)\cdot(1-f(1)),$$

again for all sufficiently large $a$.

Each of the following proofs makes use of at least one of these bounds.

**Solution.** Fix any two distinct positive integers $a$ and $b$. From $(*)$ it follows that the two integers

$$(a^2+cf(a))\cdot(b+f(c))\quad\text{and}\quad(b^2+cf(b))\cdot(a+f(c))$$

are both multiples of $(a+f(c))\cdot(b+f(c))$ for all sufficiently large $c$. Taking an appropriate linear combination to eliminate the $cf(c)$ term, we find after expanding out that the integer

$$\bigl[a^2f(b)-b^2f(a)\bigr]\cdot f(c)+\bigl[(b-a)f(a)f(b)\bigr]\cdot c+\bigl[ab(af(b)-bf(a))\bigr] \tag{†}$$

is also a multiple of $(a+f(c))\cdot(b+f(c))$.

But as $c$ varies, $(†)$ is bounded above by a positive multiple of $c$ while $(a+f(c))\cdot(b+f(c))$ is bounded below by a positive multiple of $c^2$. The only way that such a divisibility can hold is if in fact

$$\bigl[a^2f(b)-b^2f(a)\bigr]\cdot f(c)+\bigl[(b-a)f(a)f(b)\bigr]\cdot c+\bigl[ab(af(b)-bf(a))\bigr]=0 \tag{††}$$

for sufficiently large $c$. Since the coefficient of $c$ in this linear relation is nonzero, it follows that there are constants $k,\ell$ such that $f(c)=kc+\ell$ for all sufficiently large $c$; the constants $k$ and $\ell$ are necessarily integers.

The value of $\ell$ satisfies

$$\bigl[a^2f(b)-b^2f(a)\bigr]\cdot\ell+\bigl[ab(af(b)-bf(a))\bigr]=0 \tag{†††}$$

and hence $b\mid\ell a^2f(b)$ for all $a$ and $b$. Taking $b$ sufficiently large so that $f(b)=kb+\ell$, we thus have that $b\mid\ell^2a^2$ for all sufficiently large $b$; this implies that $\ell=0$. From $(†††)$ it then follows that $\frac{f(a)}{a}=\frac{f(b)}{b}$ for all $a\neq b$, so that there is a constant $k$ such that $f(a)=ka$ for all $a$ ($k$ is equal to the constant defined earlier).


## Solution-4

**Answer:** The functions satisfying $(*)$ are exactly the functions $f(a)=ka$ for some constant $k\in\mathbb{Z}_{>0}$ (irrespective of the value of $C$).

**Common Preamble**

It is easy to verify that the functions $f(a)=ka$ satisfy $(*)$. Thus, in the proofs below, we will only focus on the converse implication: that condition $(*)$ implies that $f=ka$.

A common minor part of these solutions is the derivation of some relatively easy bounds on the function $f$. An upper bound is easily obtained by setting $a=1$ in $(*)$, giving the inequality

$$f(b)\leqslant b\cdot f(1)$$

for all sufficiently large $b$. The corresponding lower bound is only marginally more difficult to obtain: substituting $b=1$ in the original equation shows that

$$a+f(1)\mid (a^2+f(a))-(a-f(1))\cdot(a+f(1))=f(1)^2+f(a)$$

for all sufficiently large $a$. It follows from this that one has the lower bound

$$f(a)\geqslant a+f(1)\cdot(1-f(1)),$$

again for all sufficiently large $a$.

Each of the following proofs makes use of at least one of these bounds.

**Solution.** Let $\Gamma$ denote the set of all points $(a,f(a))$, so that $\Gamma$ is an infinite subset of the upper-right quadrant of the plane. For a point $A=(a,f(a))$ in $\Gamma$, we define a point $A'=(-f(a),-f(a)^2/a)$ in the lower-left quadrant of the plane, and let $\Gamma'$ denote the set of all such points $A'$.

![](WW.IMOSHL.2019.N4A.png)

*Claim.* For any point $A\in\Gamma$, the set $\Gamma$ is contained in finitely many lines through the point $A'$.

*Proof.* Let $A=(a,f(a))$. The functional equation (with $a$ and $b$ interchanged) can be rewritten as $b+f(a)\mid af(b)-bf(a)$, so that all but finitely many points in $\Gamma$ are contained in one of the lines with equation

$$ay-f(a)x=m(x+f(a))$$

for $m$ an integer. Geometrically, these are the lines through $A'=(-f(a),-f(a)^2/a)$ with gradient $\frac{f(a)+m}{a}$. Since $\Gamma$ is contained, with finitely many exceptions, in the region $0\leqslant y\leqslant f(1)\cdot x$ and the point $A'$ lies strictly in the lower-left quadrant of the plane, there are only finitely many values of $m$ for which this line meets $\Gamma$. This concludes the proof of the claim.

Now consider any distinct points $A,B\in\Gamma$. It is clear that $A'$ and $B'$ are distinct. A line through $A'$ and a line through $B'$ only meet in more than one point if these two lines are equal to the line $A'B'$. It then follows from the above claim that the line $A'B'$ must contain all but finitely many points of $\Gamma$. If $C$ is another point of $\Gamma$, then the line $A'C'$ also passes through all but finitely many points of $\Gamma$, which is only possible if $A'C'=A'B'$.

We have thus seen that there is a line $\ell$ passing through all points of $\Gamma'$ and through all but finitely many points of $\Gamma$. We claim that this line passes through the origin $O$ and passes through every point of $\Gamma$. To see this, note that by construction $A,O,A'$ are collinear for every point $A\in\Gamma$. Since $\ell=AA'$ for all but finitely many points $A\in\Gamma$, it thus follows that $O\in\ell$. Thus any $A\in\Gamma$ lies on the line $\ell=A'O$.

Since $\Gamma$ is contained in a line through $O$, it follows that there is a real constant $k$ (the gradient of $\ell$) such that $f(a)=ka$ for all $a$. The number $k$ is, of course, a positive integer.

### Comment

Without the $a+b>C$ condition, this problem is approachable by much more naive methods. For instance, using the given divisibility for $a,b\in\{1,2,3\}$ one can prove by a somewhat tedious case-check that $f(2)=2f(1)$ and $f(3)=3f(1)$; this then forms the basis of an induction establishing that $f(n)=nf(1)$ for all $n$.



# <lo-sample/> WW.IMOSHL.2019.N5

Let $a$ be a positive integer. We say that a positive integer $b$ is *$a$-good* if $\binom{an}{b}-1$ is divisible by $an+1$ for all positive integers $n$ with $an\geqslant b$. Suppose $b$ is a positive integer such that $b$ is $a$-good, but $b+2$ is not $a$-good. Prove that $b+1$ is prime.

<small>

* domain:NT
* source:Netherlands
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For $p$ a prime and $n$ a nonzero integer, we write $v_p(n)$ for the *$p$-adic valuation of $n$*: the largest integer $t$ such that $p^t\mid n$.

We first show that $b$ is $a$-good if and only if $b$ is even, and $p\mid a$ for all primes $p\leqslant b$.

To start with, the condition that $an+1\mid\binom{an}{b}-1$ can be rewritten as saying that

$$\frac{an(an-1)\cdots(an-b+1)}{b!}\equiv 1\pmod{an+1}. \tag{1}$$

Suppose, on the one hand, there is a prime $p\leqslant b$ with $p\nmid a$. Take $t=v_p(b!)$. Then there exist positive integers $c$ such that $ac\equiv 1\pmod{p^{t+1}}$. If we take $c$ big enough, and then take $n=(p-1)c$, then $an=a(p-1)c\equiv p-1\pmod{p^{t+1}}$ and $an\geqslant b$. Since $p\leqslant b$, one of the terms of the numerator $an(an-1)\cdots(an-b+1)$ is $an-p+1$, which is divisible by $p^{t+1}$. Hence the $p$-adic valuation of the numerator is at least $t+1$, but that of the denominator is exactly $t$. This means that $p\mid\binom{an}{b}$, so $p\nmid\binom{an}{b}-1$. As $p\mid an+1$, we get that $an+1\nmid\binom{an}{b}$, so $b$ is not $a$-good.

On the other hand, if for all primes $p\leqslant b$ we have $p\mid a$, then every factor of $b!$ is coprime to $an+1$, and hence invertible modulo $an+1$: hence $b!$ is also invertible modulo $an+1$. Then equation $(1)$ reduces to:

$$an(an-1)\cdots(an-b+1)\equiv b!\pmod{an+1}.$$

However, we can rewrite the left-hand side as follows:

$$an(an-1)\cdots(an-b+1)\equiv(-1)(-2)\cdots(-b)\equiv(-1)^b b!\pmod{an+1}.$$

Provided that $an>1$, if $b$ is even we deduce $(-1)^b b!\equiv b!$ as needed. On the other hand, if $b$ is odd, and we take $an+1>2(b!)$, then we will not have $(-1)^b b!\equiv b!$, so $b$ is not $a$-good. This completes the claim.

To conclude from here, suppose that $b$ is $a$-good, but $b+2$ is not. Then $b$ is even, and $p\mid a$ for all primes $p\leqslant b$, but there is a prime $q\leqslant b+2$ for which $q\nmid a$: so $q=b+1$ or $q=b+2$. We cannot have $q=b+2$, as that is even too, so we have $q=b+1$: in other words, $b+1$ is prime.


## Solution-2

We show only half of the claim of the previous solution: we show that if $b$ is $a$-good, then $p\mid a$ for all primes $p\leqslant b$. We do this with Lucas’ theorem.

Suppose that we have $p\leqslant b$ with $p\nmid a$. Then consider the expansion of $b$ in base $p$; there will be some digit (not the final digit) which is nonzero, because $p\leqslant b$. Suppose it is the $p^t$ digit for $t\geqslant 1$.

Now, as $n$ varies over the integers, $an+1$ runs over all residue classes modulo $p^{t+1}$; in particular, there is a choice of $n$ (with $an>b$) such that the $p^0$ digit of $an$ is $p-1$ (so $p\mid an+1$) and the $p^t$ digit of $an$ is $0$. Consequently, $p\mid an+1$ but $p\mid\binom{an}{b}$ (by Lucas’ theorem) so $p\nmid\binom{an}{b}-1$. Thus $b$ is not $a$-good.

Now we show directly that if $b$ is $a$-good but $b+2$ fails to be so, then there must be a prime dividing $an+1$ for some $n$, which also divides $(b+1)(b+2)$. Indeed, the ratio between $\binom{an}{b+2}$ and $\binom{an}{b}$ is $(b+1)(b+2)/(an-b)(an-b-1)$. We know that there must be a choice of $an+1$ such that the former binomial coefficient is $1$ modulo $an+1$ but the latter is not, which means that the given ratio must not be $1$ mod $an+1$. If $b+1$ and $b+2$ are both coprime to $an+1$ then the ratio *is* $1$, so that must not be the case. In particular, as any prime less than $b$ divides $a$, it must be the case that either $b+1$ or $b+2$ is prime.

However, we can observe that $b$ must be even by insisting that $an+1$ is prime (which is possible by Dirichlet’s theorem) and hence $\binom{an}{b}\equiv(-1)^b=1$. Thus $b+2$ cannot be prime, so $b+1$ must be prime.



# <lo-sample/> WW.IMOSHL.2019.N6

Let $H=\{\lfloor i\sqrt{2}\rfloor:i\in\mathbb{Z}_{>0}\}=\{1,2,4,5,7,\ldots\}$, and let $n$ be a positive integer. Prove that there exists a constant $C$ such that, if $A\subset\{1,2,\ldots,n\}$ satisfies $|A|\geqslant C\sqrt{n}$, then there exist $a,b\in A$ such that $a-b\in H$. (Here $\mathbb{Z}_{>0}$ is the set of positive integers, and $\lfloor z\rfloor$ denotes the greatest integer less than or equal to $z$.)

<small>

* domain:NT
* source:Brazil
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

In all solutions, we will assume that $A$ is a set such that $\{a-b:a,b\in A\}$ is disjoint from $H$, and prove that $|A|<C\sqrt{n}$.

**Solution.** First, observe that if $n$ is a positive integer, then $n\in H$ exactly when

$$\left\{\frac{n}{\sqrt{2}}\right\}>1-\frac{1}{\sqrt{2}}. \tag{1}$$

To see why, observe that $n\in H$ if and only if $0<i\sqrt{2}-n<1$ for some $i\in\mathbb{Z}_{>0}$. In other words, $0<i-n/\sqrt{2}<1/\sqrt{2}$, which is equivalent to $(1)$.

Now, write $A=\{a_1<a_2<\cdots<a_k\}$, where $k=|A|$. Observe that the set of differences is not altered by shifting $A$, so we may assume that $A\subseteq\{0,1,\ldots,n-1\}$ with $a_1=0$.

From $(1)$, we learn that $\{a_i/\sqrt{2}\}<1-1/\sqrt{2}$ for each $i>1$ since $a_i-a_1\notin H$. Furthermore, we must have $\{a_i/\sqrt{2}\}<\{a_j/\sqrt{2}\}$ whenever $i<j$; otherwise, we would have

$$-\left(1-\frac{1}{\sqrt{2}}\right)<\left\{\frac{a_j}{\sqrt{2}}\right\}-\left\{\frac{a_i}{\sqrt{2}}\right\}<0.$$

Since $\{(a_j-a_i)/\sqrt{2}\}=\{a_j/\sqrt{2}\}-\{a_i/\sqrt{2}\}+1$, this implies that $\{(a_j-a_i)/\sqrt{2}\}>1/\sqrt{2}>1-1/\sqrt{2}$, contradicting $(1)$.

Now, we have a sequence $0=a_1<a_2<\cdots<a_k<n$, with

$$0=\left\{\frac{a_1}{\sqrt{2}}\right\}<\left\{\frac{a_2}{\sqrt{2}}\right\}<\cdots<\left\{\frac{a_k}{\sqrt{2}}\right\}<1-\frac{1}{\sqrt{2}}.$$

We use the following fact: for any $d\in\mathbb{Z}$, we have

$$\left\{\frac{d}{\sqrt{2}}\right\}>\frac{1}{2d\sqrt{2}}. \tag{2}$$

To see why this is the case, let $h=\lfloor d/\sqrt{2}\rfloor$, so $\{d/\sqrt{2}\}=d/\sqrt{2}-h$. Then

$$\left\{\frac{d}{\sqrt{2}}\right\}\left(\frac{d}{\sqrt{2}}+h\right)=\frac{d^2-2h^2}{2}\geqslant\frac{1}{2},$$

since the numerator is a positive integer. Because $d/\sqrt{2}+h<2d/\sqrt{2}$, inequality $(2)$ follows.

Let $d_i=a_{i+1}-a_i$, for $1\leqslant i<k$. Then $\{a_{i+1}/\sqrt{2}\}-\{a_i/\sqrt{2}\}=\{d_i/\sqrt{2}\}$, and we have

$$1-\frac{1}{\sqrt{2}}>\sum_i\left\{\frac{d_i}{\sqrt{2}}\right\}>\frac{1}{2\sqrt{2}}\sum_i\frac{1}{d_i}\geqslant\frac{(k-1)^2}{2\sqrt{2}}\frac{1}{\sum_i d_i}>\frac{(k-1)^2}{2\sqrt{2}}\cdot\frac{1}{n}. \tag{3}$$

Here, the first inequality holds because $\{a_k/\sqrt{2}\}<1-1/\sqrt{2}$, the second follows from $(2)$, the third follows from an easy application of the AM–HM inequality (or Cauchy–Schwarz), and the fourth follows from the fact that $\sum_i d_i=a_k<n$.

Rearranging this, we obtain

$$\sqrt{2\sqrt{2}-2}\cdot\sqrt{n}>k-1,$$

which provides the required bound on $k$.


## Solution-2

**Common Preamble**

In all solutions, we will assume that $A$ is a set such that $\{a-b:a,b\in A\}$ is disjoint from $H$, and prove that $|A|<C\sqrt{n}$.

**Solution.** Let $\alpha=2+\sqrt{2}$, so $(1/\alpha)+(1/\sqrt{2})=1$. Thus, $J=\{\lfloor i\alpha\rfloor:i\in\mathbb{Z}_{>0}\}$ is the complementary Beatty sequence to $H$ (in other words, $H$ and $J$ are disjoint with $H\cup J=\mathbb{Z}_{>0}$). Write $A=\{a_1<a_2<\cdots<a_k\}$. Suppose that $A$ has no differences in $H$, so all its differences are in $J$ and we can set $a_i-a_1=\lfloor\alpha b_i\rfloor$ for $b_i\in\mathbb{Z}_{>0}$.

For any $j>i$, we have $a_j-a_i=\lfloor\alpha b_j\rfloor-\lfloor\alpha b_i\rfloor$. Because $a_j-a_i\in J$, we also have $a_j-a_i=\lfloor\alpha t\rfloor$ for some positive integer $t$. Thus, $\lfloor\alpha t\rfloor=\lfloor\alpha b_j\rfloor-\lfloor\alpha b_i\rfloor$. The right hand side must equal either $\lfloor\alpha(b_j-b_i)\rfloor$ or $\lfloor\alpha(b_j-b_i)\rfloor-1$, the latter of which is not a member of $J$ as $\alpha>2$. Therefore, $t=b_j-b_i$ and so we have $\lfloor\alpha b_j\rfloor-\lfloor\alpha b_i\rfloor=\lfloor\alpha(b_j-b_i)\rfloor$.

For $1\leqslant i<k$ we now put $d_i=b_{i+1}-b_i$, and we have

$$\left\lfloor\alpha\sum_i d_i\right\rfloor=\lfloor\alpha b_k\rfloor=\sum_i\lfloor\alpha d_i\rfloor;$$

that is, $\sum_i\{\alpha d_i\}<1$. We also have

$$1+\left\lfloor\alpha\sum_i d_i\right\rfloor=1+a_k-a_1\leqslant a_k\leqslant n$$

so $\sum_i d_i\leqslant n/\alpha$.

With the above inequalities, an argument similar to $(3)$ (which uses the fact that $\{\alpha d\}=\{d\sqrt{2}\}>1/(2d\sqrt{2})$ for positive integers $d$) proves that $1>\bigl((k-1)^2/(2\sqrt{2})\bigr)(\alpha/n)$, which again rearranges to give

$$\sqrt{2\sqrt{2}-2}\cdot\sqrt{n}>k-1.$$

### Comment

The use of Beatty sequences in Solution $2$ is essentially a way to bypass $(1)$. Both Solutions $1$ and $2$ use the fact that $\sqrt{2}<2$; the statement in the question would still be true if $\sqrt{2}$ did not have this property (for instance, if it were replaced with $\alpha$), but any argument along the lines of Solutions $1$ or $2$ would be more complicated.


## Solution-3

**Common Preamble**

In all solutions, we will assume that $A$ is a set such that $\{a-b:a,b\in A\}$ is disjoint from $H$, and prove that $|A|<C\sqrt{n}$.

**Solution.** Again, define $J=\mathbb{Z}_{>0}\setminus H$, so all differences between elements of $A$ are in $J$. We start by making the following observation. Suppose we have a set $B\subseteq\{1,2,\ldots,n\}$ such that all of the differences between elements of $B$ are in $H$. Then $|A|\cdot|B|\leqslant 2n$.

To see why, observe that any two sums of the form $a+b$ with $a\in A,b\in B$ are different; otherwise, we would have $a_1+b_1=a_2+b_2$, and so $|a_1-a_2|=|b_2-b_1|$. However, then the left hand side is in $J$ whereas the right hand side is in $H$. Thus, $\{a+b:a\in A,b\in B\}$ is a set of size $|A|\cdot|B|$ all of whose elements are no greater than $2n$, yielding the claimed inequality.

With this in mind, it suffices to construct a set $B$, all of whose differences are in $H$ and whose size is at least $C'\sqrt{n}$ for some constant $C'>0$.

To do so, we will use well-known facts about the negative Pell equation $X^2-2Y^2=-1$; in particular, that there are infinitely many solutions and the values of $X$ are given by the recurrence $X_1=1,X_2=7$ and $X_m=6X_{m-1}-X_{m-2}$. Therefore, we may choose $X$ to be a solution with $\sqrt{n}/6<X\leqslant\sqrt{n}$.

Now, we claim that we may choose $B=\{X,2X,\ldots,\lfloor(1/3)\sqrt{n}\rfloor X\}$. Indeed, we have

$$\left(\frac{X}{\sqrt{2}}-Y\right)\left(\frac{X}{\sqrt{2}}+Y\right)=\frac{-1}{2}$$

and so

$$0>\left(\frac{X}{\sqrt{2}}-Y\right)\geqslant\frac{-3}{\sqrt{2n}},$$

from which it follows that $\{X/\sqrt{2}\}>1-(3/\sqrt{2n})$. Combined with $(1)$, this shows that all differences between elements of $B$ are in $H$.

### Comment

Some of the ideas behind Solution 3 may be used to prove that the constant $C=\sqrt{2\sqrt{2}-2}$ (from Solutions 1 and 2) is optimal, in the sense that there are arbitrarily large values of $n$ and sets $A_n\subseteq\{1,2,\ldots,n\}$ of size roughly $C\sqrt{n}$, all of whose differences are contained in $J$.

To see why, choose $X$ to come from a sufficiently large solution to the Pell equation $X^2-2Y^2=1$, so $\{X/\sqrt{2}\}\approx 1/(2X\sqrt{2})$. In particular, $\{X\},\{2X\},\ldots,\{\lfloor 2X\sqrt{2}(1-1/\sqrt{2})\rfloor X\}$ are all less than $1-1/\sqrt{2}$. Thus, by (1) any positive integer of the form $iX$ for $1\leqslant i\leqslant\lfloor 2X\sqrt{2}(1-1/\sqrt{2})\rfloor$ lies in $J$.

Set $n\approx 2X^2\sqrt{2}(1-1/\sqrt{2})$. We now have a set $A=\{iX:i\leqslant\lfloor 2X\sqrt{2}(1-1/\sqrt{2})\rfloor\}$ containing roughly $2X\sqrt{2}(1-1/\sqrt{2})$ elements less than or equal to $n$ such that all of the differences lie in $J$, and we can see that $|A|\approx C\sqrt{n}$ with $C=\sqrt{2\sqrt{2}-2}$.


## Solution-4

**Common Preamble**

In all solutions, we will assume that $A$ is a set such that $\{a-b:a,b\in A\}$ is disjoint from $H$, and prove that $|A|<C\sqrt{n}$.

**Solution.** As in Solution 3, we will provide a construction of a large set $B\subseteq\{1,2,\ldots,n\}$, all of whose differences are in $H$.

Choose $Y$ to be a solution to the Pell-like equation $X^2-2Y^2=\pm 1$; such solutions are given by the recurrence $Y_1=1$, $Y_2=2$ and $Y_m=2Y_{m-1}+Y_{m-2}$, and so we can choose $Y$ such that $n/(3\sqrt{2})<Y\leqslant n/\sqrt{2}$. Furthermore, it is known that for such a $Y$ and for $1\leqslant x<Y$,

$$\{x\sqrt{2}\}+\{(Y-x)\sqrt{2}\}=\{Y/\sqrt{2}\} \tag{4}$$

if $X^2-2Y^2=1$, and

$$\{x\sqrt{2}\}+\{(Y-x)\sqrt{2}\}=1+\{Y/\sqrt{2}\} \tag{5}$$

if $X^2-2Y^2=-1$. Indeed, this is a statement of the fact that $X/Y$ is a best rational approximation to $\sqrt{2}$, from below in the first case and from above in the second.

Now, consider the sequence $\{\sqrt{2}\},\{2\sqrt{2}\},\ldots,\{(Y-1)\sqrt{2}\}$. The Erdős–Szekeres theorem tells us that this sequence has a monotone subsequence with at least $\sqrt{Y-2}+1>\sqrt{Y}$ elements; if that subsequence is decreasing, we may reflect (using (4) or (5)) to ensure that it is increasing. Call the subsequence $\{y_1\sqrt{2}\},\{y_2\sqrt{2}\},\ldots,\{y_t\sqrt{2}\}$ for $t>\sqrt{Y}$.

Now, set $B=\{\lfloor y_i\sqrt{2}\rfloor:1\leqslant i\leqslant t\}$. We have $\lfloor y_j\sqrt{2}\rfloor-\lfloor y_i\sqrt{2}\rfloor=\lfloor(y_j-y_i)\sqrt{2}\rfloor$ for $i<j$ (because the corresponding inequality for the fractional parts holds by the ordering assumption on the $\{y_i\sqrt{2}\}$), which means that all differences between elements of $B$ are indeed in $H$. Since $|B|>\sqrt{Y}>\sqrt{n}/\sqrt{3\sqrt{2}}$, this is the required set.

### Comment

Any solution to this problem will need to use the fact that $\sqrt{2}$ cannot be approximated well by rationals, either directly or implicitly (for example, by using facts about solutions to Pell-like equations). If $\sqrt{2}$ were replaced by a value of $\theta$ with very good rational approximations (from below), then an argument along the lines of Solution 3 would give long arithmetic progressions in $\{\lfloor i\theta\rfloor:0\leqslant i<n\}$ (with initial term $0$) for certain values of $n$.



# <lo-sample/> WW.IMOSHL.2019.N7

Prove that there is a constant $c>0$ and infinitely many positive integers $n$ with the following property: there are infinitely many positive integers that cannot be expressed as the sum of fewer than $cn\log(n)$ pairwise coprime $n^{\text{th}}$ powers.

<small>

* domain:NT
* source:Canada
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Suppose, for an integer $n$, that we can find another integer $N$ satisfying the following property:

$$n\text{ is divisible by }\varphi(p^e)\text{ for every prime power }p^e\text{ exactly dividing }N. \tag{†}$$

This property ensures that all $n^{\text{th}}$ powers are congruent to $0$ or $1$ modulo each such prime power $p^e$, and hence that any sum of $m$ pairwise coprime $n^{\text{th}}$ powers is congruent to $m$ or $m-1$ modulo $p^e$, since at most one of the $n^{\text{th}}$ powers is divisible by $p$. Thus, if $k$ denotes the number of distinct prime factors of $N$, we find by the Chinese Remainder Theorem at most $2^km$ residue classes modulo $N$ which are sums of at most $m$ pairwise coprime $n^{\text{th}}$ powers. In particular, if $N>2^km$ then there are infinitely many positive integers not expressible as a sum of at most $m$ pairwise coprime $n^{\text{th}}$ powers.

It thus suffices to prove that there are arbitrarily large pairs $(n,N)$ of integers satisfying $(\dagger)$ such that

$$N>c\cdot 2^kn\log(n)$$

for some positive constant $c$.

We construct such pairs as follows. Fix a positive integer $t$ and choose (distinct) prime numbers $p\mid 2^{2^{t-1}}+1$ and $q\mid 2^{2^t}+1$; we set $N=pq$. It is well-known that $2^t\mid p-1$ and $2^{t+1}\mid q-1$, hence

$$n=\frac{(p-1)(q-1)}{2^t}$$

is an integer and the pair $(n,N)$ satisfies $(\dagger)$.

Estimating the size of $N$ and $n$ is now straightforward. We have

$$\log_2(n)\leqslant 2^{t-1}+2^t-t<2^{t+1}<2\cdot\frac{N}{n},$$

which rearranges to

$$N>\frac18\cdot 2^2n\log_2(n)$$

and so we are done if we choose $c<\frac{1}{8\log(2)}\approx 0.18$.

### Comment 1

The trick in the above solution was to find prime numbers $p$ and $q$ congruent to $1$ modulo some $d=2^t$ and which are not too large. An alternative way to do this is via Linnik’s Theorem, which says that there are absolute constants $b$ and $L>1$ such that for any coprime integers $a$ and $d$, there is a prime congruent to $a$ modulo $d$ and of size $\leqslant bd^L$. If we choose some $d$ not divisible by $3$ and choose two distinct primes $p,q\leqslant b\cdot(3d)^L$ congruent to $1$ modulo $d$ (and, say, distinct modulo $3$), then we obtain a pair $(n,N)$ satisfying $(\dagger)$ with $N=pq$ and $n=\frac{(p-1)(q-1)}{d}$. A straightforward computation shows that

$$N>Cn^{1+\frac{1}{2L-1}}$$

for some constant $C$, which is in particular larger than any $c\cdot 2^2n\log(n)$ for $p$ large. Thus, the statement of the problem is true for any constant $c$. More strongly, the statement of the problem is still true when $cn\log(n)$ is replaced by $n^{1+\delta}$ for a sufficiently small $\delta>0$.


## Solution-2

*Solution 2, obtaining better bounds.*

As in the preceding solution, we seek arbitrarily large pairs of integers $n$ and $N$ satisfying $(\dagger)$ such that $N>c2^kn\log(n)$.

This time, to construct such pairs, we fix an integer $x\geqslant 4$, set $N$ to be the lowest common multiple of $1,2,\ldots,2x$, and set $n$ to be twice the lowest common multiple of $1,2,\ldots,x$. The pair $(n,N)$ does indeed satisfy the condition, since if $p^e$ is a prime power divisor of $N$ then $\frac{\varphi(p^e)}{2}\leqslant x$ is a factor of $\frac n2=\operatorname{lcm}_{r\leqslant x}(r)$.

Now $2N/n$ is the product of all primes having a power lying in the interval $(x,2x]$, and hence $2N/n>x^{\pi(2x)-\pi(x)}$. Thus for sufficiently large $x$ we have

$$\log\left(\frac{2N}{2^{\pi(2x)}n}\right)>(\pi(2x)-\pi(x))\log(x)-\log(2)\pi(2x)\sim x,$$

using the Prime Number Theorem $\pi(t)\sim t/\log(t)$.

On the other hand, $n$ is a product of at most $\pi(x)$ prime powers less than or equal to $x$, and so we have the upper bound

$$\log(n)\leqslant\pi(x)\log(x)\sim x,$$

again by the Prime Number Theorem. Combined with the above inequality, we find that for any $\epsilon>0$, the inequality

$$\log\left(\frac{N}{2^{\pi(2x)}n}\right)>(1-\epsilon)\log(n)$$

holds for sufficiently large $x$. Rearranging this shows that

$$N>2^{\pi(2x)}n^{2-\epsilon}>2^{\pi(2x)}n\log(n)$$

for all sufficiently large $x$ and we are done.

### Comment 2

The stronger bound $N>2^{\pi(2x)}n^{2-\epsilon}$ obtained in the above proof of course shows that infinitely many positive integers cannot be written as a sum of at most $n^{2-\epsilon}$ pairwise coprime $n^{\text{th}}$ powers.

By refining the method in Solution 2, these bounds can be improved further to show that infinitely many positive integers cannot be written as a sum of at most $n^\alpha$ pairwise coprime $n^{\text{th}}$ powers for any positive $\alpha>0$. To do this, one fixes a positive integer $d$, sets $N$ equal to the product of the primes at most $dx$ which are congruent to $1$ modulo $d$, and $n=d\operatorname{lcm}_{r\leqslant x}(r)$. It follows as in Solution 2 that $(n,N)$ satisfies $(\dagger)$.

Now the Prime Number Theorem in arithmetic progressions provides the estimates $\log(N)\sim\frac{d}{\varphi(d)}x$, $\log(n)\sim x$ and $\pi(dx)\sim\frac{dx}{\log(x)}$ for any fixed $d$. Combining these provides a bound

$$N>2^{\pi(dx)}n^{d/\varphi(d)-\epsilon}$$

for any positive $\epsilon$, valid for $x$ sufficiently large. Since the ratio $\frac{d}{\varphi(d)}$ can be made arbitrarily large by a judicious choice of $d$, we obtain the $n^\alpha$ bound claimed.

### Comment 3

While big results from analytic number theory such as the Prime Number Theorem or Linnik’s Theorem certainly can be used in this problem, they do not seem to substantially simplify matters: all known solutions involve first reducing to condition $(\dagger)$, and even then analytic results do not make it clear how to proceed. For this reason, we regard this problem as suitable for the IMO.

Rather than simplifying the problem, what nonelementary results from analytic number theory allow one to achieve is a strengthening of the main bound, typically replacing the $n\log(n)$ growth with a power $n^{1+\delta}$. However, we believe that such stronger bounds are unlikely to be found by students in the exam.

The strongest bound we know how to achieve using purely elementary methods is a bound of the form $N>2^kn\log(n)^M$ for any positive integer $M$. This is achieved by a variant of the argument in Solution 1, choosing primes $p_0,\ldots,p_M$ with $p_i\mid 2^{2^{t+i-1}}+1$ and setting $N=\prod_i p_i$ and $n=2^{-tM}\prod_i(p_i-1)$.



# <lo-sample/> WW.IMOSHL.2019.N8

Let $a$ and $b$ be two positive integers. Prove that the integer

$$a^2+\left\lceil\frac{4a^2}{b}\right\rceil$$

is not a square. (Here $\lceil z\rceil$ denotes the least integer greater than or equal to $z$.)

<small>

* domain:NT
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Arguing indirectly, assume that

$$a^2+\left\lceil\frac{4a^2}{b}\right\rceil=(a+k)^2,\quad\text{or}\quad \left\lceil\frac{(2a)^2}{b}\right\rceil=(2a+k)k.$$

Clearly, $k\geqslant 1$. In other words, the equation

$$\left\lceil\frac{c^2}{b}\right\rceil=(c+k)k \tag{1}$$

has a positive integer solution $(c,k)$, with an even value of $c$.

Choose a positive integer solution of $(1)$ with minimal possible value of $k$, without regard to the parity of $c$. From

$$\frac{c^2}{b}>\left\lceil\frac{c^2}{b}\right\rceil-1=ck+k^2-1\geqslant ck$$

and

$$\frac{(c-k)(c+k)}{b}<\frac{c^2}{b}\leqslant\left\lceil\frac{c^2}{b}\right\rceil=(c+k)k$$

it can be seen that $c>bk>c-k$, so

$$c=kb+r\quad\text{with some }0<r<k.$$

By substituting this in $(1)$ we get

$$\left\lceil\frac{c^2}{b}\right\rceil=\left\lceil\frac{(bk+r)^2}{b}\right\rceil=k^2b+2kr+\left\lceil\frac{r^2}{b}\right\rceil$$

and

$$(c+k)k=(kb+r+k)k=k^2b+2kr+k(k-r),$$

so

$$\left\lceil\frac{r^2}{b}\right\rceil=k(k-r). \tag{2}$$

Notice that relation $(2)$ provides another positive integer solution of $(1)$, namely $c'=r$ and $k'=k-r$, with $c'>0$ and $0<k'<k$. That contradicts the minimality of $k$, and hence finishes the solution.


## Solution-2

Suppose that

$$a^2+\left\lceil\frac{4a^2}{b}\right\rceil=c^2$$

with some positive integer $c>a$, so

$$\begin{aligned}
c^2-1&<a^2+\frac{4a^2}{b}\leqslant c^2,\\
0&\leqslant c^2b-a^2(b+4)<b.
\end{aligned}\tag{3}$$

Let $d=c^2b-a^2(b+4)$, $x=c+a$ and $y=c-a$; then we have $c=\dfrac{x+y}{2}$ and $a=\dfrac{x-y}{2}$, and $(3)$ can be re-written as follows:

$$\begin{aligned}
\left(\frac{x+y}{2}\right)^2b-\left(\frac{x-y}{2}\right)^2(b+4)&=d,\\
x^2-(b+2)xy+y^2+d&=0;\qquad 0\leqslant d<b.
\end{aligned}\tag{4}$$

So, by the indirect assumption, the equation $(4)$ has some positive integer solution $(x,y)$.

Fix $b$ and $d$, and take a pair $(x,y)$ of positive integers, satisfying $(4)$, such that $x+y$ is minimal. By the symmetry in $(4)$ we may assume that $x\geqslant y\geqslant 1$.

Now we perform a usual “Vieta jump”. Consider $(4)$ as a quadratic equation in variable $x$, and let $z$ be its second root. By the Vieta formulas,

$$x+z=(b+2)y,\quad \text{and}\quad zx=y^2+d,$$

so

$$z=(b+2)y-x=\frac{y^2+d}{x}.$$

The first formula shows that $z$ is an integer, and by the second formula $z$ is positive. Hence $(z,y)$ is another positive integer solution of $(4)$. From

$$\begin{aligned}
(x-1)(z-1)&=xz-(x+z)+1=(y^2+d)-(b+2)y+1\\
&<(y^2+b)-(b+2)y+1=(y-1)^2-b(y-1)\leqslant(y-1)^2\leqslant(x-1)^2
\end{aligned}$$

we can see that $z<x$ and therefore $z+y<x+y$. But this contradicts the minimality of $x+y$ among the positive integer solutions of $(4)$.
