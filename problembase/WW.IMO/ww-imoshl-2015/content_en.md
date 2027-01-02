# <lo-sample/> WW.IMOSHL.2015.A1

Suppose that a sequence $a_1,a_2,\ldots$ of positive real numbers satisfies

$$a_{k+1}\geqslant\frac{ka_k}{a_k^2+(k-1)} \tag{1}$$

for every positive integer $k$. Prove that $a_1+a_2+\cdots+a_n\geqslant n$ for every $n\geqslant 2$.

<small>

* domain:Alg
* source:Serbia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

From the constraint (1), it can be seen that

$$\frac{k}{a_{k+1}}\leqslant\frac{a_k^2+(k-1)}{a_k}=a_k+\frac{k-1}{a_k},$$

and so

$$a_k\geqslant\frac{k}{a_{k+1}}-\frac{k-1}{a_k}.$$

Summing up the above inequality for $k=1,\ldots,m$, we obtain

$$a_1+a_2+\cdots+a_m\geqslant\left(\frac{1}{a_2}-\frac{0}{a_1}\right)+\left(\frac{2}{a_3}-\frac{1}{a_2}\right)+\cdots+\left(\frac{m}{a_{m+1}}-\frac{m-1}{a_m}\right)=\frac{m}{a_{m+1}}. \tag{2}$$

Now we prove the problem statement by induction on $n$. The case $n=2$ can be done by applying (1) to $k=1$:

$$a_1+a_2\geqslant a_1+\frac{1}{a_1}\geqslant 2.$$

For the induction step, assume that the statement is true for some $n\geqslant 2$. If $a_{n+1}\geqslant 1$, then the induction hypothesis yields

$$(a_1+\cdots+a_n)+a_{n+1}\geqslant n+1. \tag{3}$$

Otherwise, if $a_{n+1}<1$ then apply (2) as

$$(a_1+\cdots+a_n)+a_{n+1}\geqslant\frac{n}{a_{n+1}}+a_{n+1}=\frac{n-1}{a_{n+1}}+\left(\frac{1}{a_{n+1}}+a_{n+1}\right)>(n-1)+2.$$

That completes the solution.

### Comment 1

It can be seen easily that having equality in the statement requires $a_1=a_2=1$ in the base case $n=2$, and $a_{n+1}=1$ in (3). So the equality $a_1+\cdots+a_n=n$ is possible only in the trivial case $a_1=\cdots=a_n=1$.

### Comment 2

After obtaining (2), there are many ways to complete the solution. We outline three such possibilities.

* With defining $s_n=a_1+\cdots+a_n$, the induction step can be replaced by

  $$s_{n+1}=s_n+a_{n+1}\geqslant s_n+\frac{n}{s_n}\geqslant n+1,$$

  because the function $x\mapsto x+\frac{n}{x}$ increases on $[n,\infty)$.

* By applying the AM–GM inequality to the numbers $a_1+\cdots+a_k$ and $ka_{k+1}$, we can conclude

  $$a_1+\cdots+a_k+ka_{k+1}\geqslant 2k$$

  and sum it up for $k=1,\ldots,n-1$.

* We can derive the symmetric estimate

  $$\sum_{1\leqslant i<j\leqslant n}a_i a_j=\sum_{j=2}^{n}(a_1+\cdots+a_{j-1})a_j\geqslant\sum_{j=2}^{n}(j-1)=\frac{n(n-1)}{2}$$

  and combine it with the AM–QM inequality.



# <lo-sample/> WW.IMOSHL.2015.A2

Determine all functions $f:\mathbb Z\to\mathbb Z$ with the property that

$$f\bigl(x-f(y)\bigr)=f\bigl(f(x)\bigr)-f(y)-1 \tag{1}$$

holds for all $x,y\in\mathbb Z$.

<small>

* domain:Alg
* source:Croatia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are two such functions, namely the constant function $x\mapsto-1$ and the successor function $x\mapsto x+1$.

</small>

## Solution-1

**Answer:** There are two such functions, namely the constant function $x\mapsto-1$ and the successor function $x\mapsto x+1$.

It is immediately checked that both functions mentioned in the answer are as desired.

Now let $f$ denote any function satisfying (1) for all $x,y\in\mathbb Z$. Substituting $x=0$ and $y=f(0)$ into (1) we learn that the number $z=-f\bigl(f(0)\bigr)$ satisfies $f(z)=-1$. So by plugging $y=z$ into (1) we deduce that

$$f(x+1)=f\bigl(f(x)\bigr) \tag{2}$$

holds for all $x\in\mathbb Z$. Thereby (1) simplifies to

$$f\bigl(x-f(y)\bigr)=f(x+1)-f(y)-1. \tag{3}$$

We now work towards showing that $f$ is linear by contemplating the difference $f(x+1)-f(x)$ for any $x\in\mathbb Z$. By applying (3) with $y=x$ and (2) in this order, we obtain

$$f(x+1)-f(x)=f\bigl(x-f(x)\bigr)+1=f\bigl(f(x-1-f(x))\bigr)+1.$$

Since (3) shows $f\bigl(x-1-f(x)\bigr)=f(x)-f(x)-1=-1$, this simplifies to

$$f(x+1)=f(x)+A,$$

where $A=f(-1)+1$ is some absolute constant.

Now a standard induction in both directions reveals that $f$ is indeed linear and that in fact we have $f(x)=Ax+B$ for all $x\in\mathbb Z$, where $B=f(0)$. Substituting this into (2) we obtain that

$$Ax+(A+B)=A^2x+(AB+B)$$

holds for all $x\in\mathbb Z$; applying this to $x=0$ and $x=1$ we infer $A+B=AB+B$ and $A^2=A$. The second equation leads to $A=0$ or $A=1$. In case $A=1$, the first equation gives $B=1$, meaning that $f$ has to be the successor function. If $A=0$, then $f$ is constant and (1) shows that its constant value has to be $-1$. Thereby the solution is complete.

### Comment

After (2) and (3) have been obtained, there are several other ways to combine them so as to obtain linearity properties of $f$. For instance, using (2) thrice in a row and then (3) with $x=f(y)$ one may deduce that

$$f(y+2)=f\bigl(f(y+1)\bigr)=f\bigl(f(f(y))\bigr)=f\bigl(f(y)+1\bigr)=f(y)+f(0)+1$$

holds for all $y\in\mathbb Z$. It follows that $f$ behaves linearly on the even numbers and on the odd numbers separately, and moreover that the slopes of these two linear functions coincide. From this point, one may complete the solution with some straightforward case analysis.

A different approach using the equations (2) and (3) will be presented in Solution 2. To show that it is also possible to start in a completely different way, we will also present a third solution that avoids these equations entirely.


## Solution-2

**Answer:** There are two such functions, namely the constant function $x\mapsto-1$ and the successor function $x\mapsto x+1$.

We commence by deriving $(2)$ and $(3)$ as in the first solution. Now provided that $f$ is injective, $(2)$ tells us that $f$ is the successor function. Thus we may assume from now on that $f$ is not injective, i.e., that there are two integers $a>b$ with $f(a)=f(b)$. A straightforward induction using $(2)$ in the induction step reveals that we have $f(a+n)=f(b+n)$ for all nonnegative integers $n$. Consequently, the sequence $\gamma_n=f(b+n)$ is periodic and thus in particular bounded, which means that the numbers

$$\varphi=\min_{n\geqslant 0}\gamma_n \quad\text{and}\quad \psi=\max_{n\geqslant 0}\gamma_n$$

exist.

Let us pick any integer $y$ with $f(y)=\varphi$ and then an integer $x\geqslant a$ with $f\bigl(x-f(y)\bigr)=\varphi$. Due to the definition of $\varphi$ and $(3)$ we have

$$\varphi\leqslant f(x+1)=f\bigl(x-f(y)\bigr)+f(y)+1=2\varphi+1\,,$$

whence $\varphi\geqslant -1$. The same reasoning applied to $\psi$ yields $\psi\leqslant -1$. Since $\varphi\leqslant\psi$ holds trivially, it follows that $\varphi=\psi=-1$, or in other words that we have $f(t)=-1$ for all integers $t\geqslant a$.

Finally, if any integer $y$ is given, we may find an integer $x$ which is so large that $x+1\geqslant a$ and $x-f(y)\geqslant a$ hold. Due to $(3)$ and the result from the previous paragraph we get

$$f(y)=f(x+1)-f\bigl(x-f(y)\bigr)-1=(-1)-(-1)-1=-1\,.$$

Thereby the problem is solved.


## Solution-3

**Answer:** There are two such functions, namely the constant function $x\mapsto-1$ and the successor function $x\mapsto x+1$.

Set $d=f(0)$. By plugging $x=f(y)$ into $(1)$ we obtain

$$f^3(y)=f(y)+d+1 \tag{4}$$

for all $y\in\mathbb Z$, where the left-hand side abbreviates $f\bigl(f(f(y))\bigr)$. When we replace $x$ in $(1)$ by $f(x)$ we obtain $f\bigl(f(x)-f(y)\bigr)=f^3(x)-f(y)-1$ and as a consequence of $(4)$ this simplifies to

$$f\bigl(f(x)-f(y)\bigr)=f(x)-f(y)+d\,. \tag{5}$$

Now we consider the set

$$E=\{f(x)-d\mid x\in\mathbb Z\}\,.$$

Given two integers $a$ and $b$ from $E$, we may pick some integers $x$ and $y$ with $f(x)=a+d$ and $f(y)=b+d$; now $(5)$ tells us that $f(a-b)=(a-b)+d$, which means that $a-b$ itself exemplifies $a-b\in E$. Thus,

$$E\text{ is closed under taking differences.} \tag{6}$$

Also, the definitions of $d$ and $E$ yield $0\in E$. If $E=\{0\}$, then $f$ is a constant function and $(1)$ implies that the only value attained by $f$ is indeed $-1$.

So let us henceforth suppose that $E$ contains some number besides zero. It is known that in this case $(6)$ entails $E$ to be the set of all integer multiples of some positive integer $k$. Indeed, this holds for

$$k=\min\{|x|\mid x\in E\text{ and }x\ne 0\}\,,$$

as one may verify by an argument based on division with remainder.

Thus we have

$$\{f(x)\mid x\in\mathbb Z\}=\{k\cdot t+d\mid t\in\mathbb Z\}\,. \tag{7}$$

Due to $(5)$ and $(7)$ we get

$$f(k\cdot t)=k\cdot t+d$$

for all $t\in\mathbb{Z}$, whence in particular $f(k)=k+d$. So by comparing the results of substituting $y=0$ and $y=k$ into $(1)$ we learn that

$$f(z+k)=f(z)+k \tag{8}$$

holds for all integers $z$. In plain English, this means that on any residue class modulo $k$ the function $f$ is linear with slope $1$.

Now by $(7)$ the set of all values attained by $f$ is such a residue class. Hence, there exists an absolute constant $c$ such that $f(f(x))=f(x)+c$ holds for all $x\in\mathbb{Z}$. Thereby $(1)$ simplifies to

$$f(x-f(y))=f(x)-f(y)+c-1. \tag{9}$$

On the other hand, considering $(1)$ modulo $k$ we obtain $d\equiv -1\pmod{k}$ because of $(7)$. So by $(7)$ again, $f$ attains the value $-1$.

Thus we may apply $(9)$ to some integer $y$ with $f(y)=-1$, which gives $f(x+1)=f(x)+c$. So $f$ is a linear function with slope $c$. Hence, $(8)$ leads to $c=1$, wherefore there is an absolute constant $d'$ with $f(x)=x+d'$ for all $x\in\mathbb{Z}$. Using this for $x=0$ we obtain $d'=d$ and finally $(4)$ discloses $d=1$, meaning that $f$ is indeed the successor function.



# <lo-sample/> WW.IMOSHL.2015.A3

Let $n$ be a fixed positive integer. Find the maximum possible value of

$$\sum_{1\leqslant r<s\leqslant 2n}(s-r-n)x_rx_s,$$

where $-1\leqslant x_i\leqslant 1$ for all $i=1,2,\ldots,2n$.

<small>

* domain:Alg
* source:Austria
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$n(n-1)$.

</small>

## Solution-1

**Answer:** $n(n-1)$.

Let $Z$ be the expression to be maximized. Since this expression is linear in every variable $x_i$ and $-1\leqslant x_i\leqslant 1$, the maximum of $Z$ will be achieved when $x_i=-1$ or $1$. Therefore, it suffices to consider only the case when $x_i\in\{-1,1\}$ for all $i=1,2,\ldots,2n$.

For $i=1,2,\ldots,2n$, we introduce auxiliary variables

$$y_i=\sum_{r=1}^{i}x_r-\sum_{r=i+1}^{2n}x_r.$$

Taking squares of both sides, we have

$$\begin{aligned}
y_i^2&=\sum_{r=1}^{2n}x_r^2+\sum_{r<s\leqslant i}2x_rx_s+\sum_{i<r<s}2x_rx_s-\sum_{r\leqslant i<s}2x_rx_s\\
&=2n+\sum_{r<s\leqslant i}2x_rx_s+\sum_{i<r<s}2x_rx_s-\sum_{r\leqslant i<s}2x_rx_s,
\end{aligned}\tag{1}$$

where the last equality follows from the fact that $x_r\in\{-1,1\}$. Notice that for every $r<s$, the coefficient of $x_rx_s$ in $(1)$ is $2$ for each $i=1,\ldots,r-1,s,\ldots,2n$, and this coefficient is $-2$ for each $i=r,\ldots,s-1$. This implies that the coefficient of $x_rx_s$ in $\sum_{i=1}^{2n}y_i^2$ is $2(2n-s+r)-2(s-r)=4(n-s+r)$. Therefore, summing $(1)$ for $i=1,2,\ldots,2n$ yields

$$\sum_{i=1}^{2n}y_i^2=4n^2+\sum_{1\leqslant r<s\leqslant 2n}4(n-s+r)x_rx_s=4n^2-4Z.\tag{2}$$

Hence, it suffices to find the minimum of the left-hand side.

Since $x_r\in\{-1,1\}$, we see that $y_i$ is an even integer. In addition, $y_i-y_{i-1}=2x_i=\pm2$, and so $y_{i-1}$ and $y_i$ are consecutive even integers for every $i=2,3,\ldots,2n$. It follows that $y_{i-1}^2+y_i^2\geqslant 4$, which implies

$$\sum_{i=1}^{2n}y_i^2=\sum_{j=1}^{n}\left(y_{2j-1}^2+y_{2j}^2\right)\geqslant 4n.\tag{3}$$

Combining $(2)$ and $(3)$, we get

$$4n\leqslant\sum_{i=1}^{2n}y_i^2=4n^2-4Z.\tag{4}$$

Hence, $Z\leqslant n(n-1)$.

If we set $x_i=1$ for odd indices $i$ and $x_i=-1$ for even indices $i$, then we obtain equality in $(3)$ (and thus in $(4)$). Therefore, the maximum possible value of $Z$ is $n(n-1)$, as desired.

### Comment 1

$Z=n(n-1)$ can be achieved by several other examples. In particular, $x_i$ needs not be $\pm1$. For instance, setting $x_i=(-1)^i$ for all $2\leqslant i\leqslant 2n$, we find that the coefficient of $x_1$ in $Z$ is $0$. Therefore, $x_1$ can be chosen arbitrarily in the interval $[-1,1]$.

Nevertheless, if $x_i\in\{-1,1\}$ for all $i=1,2,\ldots,2n$, then the equality $Z=n(n-1)$ holds only when $(y_1,y_2,\ldots,y_{2n})=(0,\pm2,0,\pm2,\ldots,0,\pm2)$ or $(\pm2,0,\pm2,0,\ldots,\pm2,0)$. In each case, we can reconstruct $x_i$ accordingly. The sum $\sum_{i=1}^{2n}x_i$ in the optimal cases needs not be $0$, but it must equal $0$ or $\pm2$.

### Comment 2

Several variations in setting up the auxiliary variables are possible. For instance, one may let $x_{2n+i}=-x_i$ and $y'_i=x_i+x_{i+1}+\cdots+x_{i+n-1}$ for any $1\leqslant i\leqslant 2n$. Similarly to Solution 1, we obtain $Y:=y_1'^2+y_2'^2+\cdots+y_{2n}'^2=2n^2-2Z$. Then, it suffices to show that $Y\geqslant 2n$. If $n$ is odd, then each $y'_i$ is odd, and so $y_i'^2\geqslant 1$. If $n$ is even, then each $y'_i$ is even. We can check that at least one of $y'_i$, $y'_{i+1}$, $y'_{n+i}$, and $y'_{n+i+1}$ is nonzero, so that $y_i'^2+y_{i+1}'^2+y_{n+i}'^2+y_{n+i+1}'^2\geqslant 4$; summing these up for $i=1,3,\ldots,n-1$ yields $Y\geqslant 2n$.


## Solution-2

**Answer:** $n(n-1)$.

We present a different method of obtaining the bound $Z\leqslant n(n-1)$. As in the previous solution, we reduce the problem to the case $x_i\in\{-1,1\}$. For brevity, we use the notation $[2n]=\{1,2,\ldots,2n\}$.

Consider any $x_1,x_2,\ldots,x_{2n}\in\{-1,1\}$. Let

$$A=\{i\in[2n]:\ x_i=1\}\quad\text{and}\quad B=\{i\in[2n]:\ x_i=-1\}.$$

For any subsets $X$ and $Y$ of $[2n]$ we define

$$e(X,Y)=\sum_{r<s,\ r\in X,\ s\in Y}(s-r-n).$$

One may observe that

$$e(A,A)+e(A,B)+e(B,A)+e(B,B)=e([2n],[2n])=\sum_{1\leqslant r<s\leqslant 2n}(s-r-n)=-\frac{(n-1)n(2n-1)}{3}.$$

Therefore, we have

$$Z=e(A,A)-e(A,B)-e(B,A)+e(B,B)=2\bigl(e(A,A)+e(B,B)\bigr)+\frac{(n-1)n(2n-1)}{3}.\tag{5}$$

Thus, we need to maximize $e(A,A)+e(B,B)$, where $A$ and $B$ form a partition of $[2n]$.

Due to the symmetry, we may assume that $|A|=n-p$ and $|B|=n+p$, where $0\leqslant p\leqslant n$. From now on, we fix the value of $p$ and find an upper bound for $Z$ in terms of $n$ and $p$.

Let $a_1<a_2<\cdots<a_{n-p}$ and $b_1<b_2<\cdots<b_{n+p}$ list all elements of $A$ and $B$, respectively. Then

$$e(A,A)=\sum_{1\leqslant i<j\leqslant n-p}(a_j-a_i-n)=\sum_{i=1}^{n-p}(2i-1-n+p)a_i-\binom{n-p}{2}\cdot n\tag{6}$$

and similarly

$$e(B,B)=\sum_{i=1}^{n+p}(2i-1-n-p)b_i-\binom{n+p}{2}\cdot n.\tag{7}$$

Thus, now it suffices to maximize the value of

$$M=\sum_{i=1}^{n-p}(2i-1-n+p)a_i+\sum_{i=1}^{n+p}(2i-1-n-p)b_i.\tag{8}$$

In order to get an upper bound, we will apply the rearrangement inequality to the sequence $a_1,a_2,\ldots,a_{n-p},b_1,b_2,\ldots,b_{n+p}$ (which is a permutation of $1,2,\ldots,2n$), together with the sequence of coefficients of these numbers in $(8)$. The coefficients of $a_i$ form the sequence

$$n-p-1,n-p-3,\ldots,1-n+p,$$

and those of $b_i$ form the sequence

$$n+p-1,n+p-3,\ldots,1-n-p.$$

Altogether, these coefficients are, in descending order:

* $n+p+1-2i$, for $i=1,2,\ldots,p$;
* $n-p+1-2i$, counted twice, for $i=1,2,\ldots,n-p$; and
* $-(n+p+1-2i)$, for $i=p,p-1,\ldots,1$.

Thus, the rearrangement inequality yields

$$\begin{aligned}
M \leqslant{}& \sum_{i=1}^{p}(n+p+1-2i)(2n+1-i)\\
&+\sum_{i=1}^{n-p}(n-p+1-2i)\bigl((2n+2-p-2i)+(2n+1-p-2i)\bigr)\\
&-\sum_{i=1}^{p}(n+p+1-2i)i\,.
\end{aligned}\tag{9}$$

Finally, combining the information from $(5)$, $(6)$, $(7)$, and $(9)$, we obtain

$$\begin{aligned}
Z \leqslant{}& \frac{(n-1)n(2n-1)}{3}-2n\left(\binom{n-p}{2}+\binom{n+p}{2}\right)\\
&+2\sum_{i=1}^{p}(n+p+1-2i)(2n+1-2i)+2\sum_{i=1}^{n-p}(n-p+1-2i)(4n-2p+3-4i)\,,
\end{aligned}$$

which can be simplified to

$$Z\leqslant n(n-1)-\frac{2}{3}p(p-1)(p+1)\,.$$

Since $p$ is a nonnegative integer, this yields $Z\leqslant n(n-1)$.



# <lo-sample/> WW.IMOSHL.2015.A4

Find all functions $f:\mathbb R\to\mathbb R$ satisfying the equation

$$f\bigl(x+f(x+y)\bigr)+f(xy)=x+f(x+y)+yf(x) \tag{1}$$

for all real numbers $x$ and $y$.

<small>

* domain:Alg
* source:Albania
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are two such functions, namely the identity function and $x\mapsto 2-x$.

</small>

## Solution-1

**Answer:** There are two such functions, namely the identity function and $x\mapsto 2-x$.

Clearly, each of the functions $x\mapsto x$ and $x\mapsto 2-x$ satisfies (1). It suffices now to show that they are the only solutions to the problem.

Suppose that $f$ is any function satisfying (1). Then setting $y=1$ in (1), we obtain

$$f\bigl(x+f(x+1)\bigr)=x+f(x+1); \tag{2}$$

in other words, $x+f(x+1)$ is a fixed point of $f$ for every $x\in\mathbb R$.

We distinguish two cases regarding the value of $f(0)$.

*Case 1.* $f(0)\ne 0$.

By letting $x=0$ in (1), we have

$$f\bigl(f(y)\bigr)+f(0)=f(y)+yf(0).$$

So, if $y_0$ is a fixed point of $f$, then substituting $y=y_0$ in the above equation we get $y_0=1$. Thus, it follows from (2) that $x+f(x+1)=1$ for all $x\in\mathbb R$. That is, $f(x)=2-x$ for all $x\in\mathbb R$.

*Case 2.* $f(0)=0$.

By letting $y=0$ and replacing $x$ by $x+1$ in (1), we obtain

$$f\bigl(x+f(x+1)+1\bigr)=x+f(x+1)+1. \tag{3}$$

From (1), the substitution $x=1$ yields

$$f\bigl(1+f(y+1)\bigr)+f(y)=1+f(y+1)+yf(1). \tag{4}$$

By plugging $x=-1$ into (2), we see that $f(-1)=-1$. We then plug $y=-1$ into (4) and deduce that $f(1)=1$. Hence, (4) reduces to

$$f\bigl(1+f(y+1)\bigr)+f(y)=1+f(y+1)+y. \tag{5}$$

Accordingly, if both $y_0$ and $y_0+1$ are fixed points of $f$, then so is $y_0+2$. Thus, it follows from (2) and (3) that $x+f(x+1)+2$ is a fixed point of $f$ for every $x\in\mathbb R$; i.e.,

$$f\bigl(x+f(x+1)+2\bigr)=x+f(x+1)+2.$$

Replacing $x$ by $x-2$ simplifies the above equation to

$$f\bigl(x+f(x-1)\bigr)=x+f(x-1).$$

On the other hand, we set $y=-1$ in (1) and get

$$f\bigl(x+f(x-1)\bigr)=x+f(x-1)-f(x)-f(-x).$$

Therefore, $f(-x)=-f(x)$ for all $x\in\mathbb R$.

Finally, we substitute $(x,y)$ by $(-1,-y)$ in (1) and use the fact that $f(-1)=-1$ to get

$$f\bigl(-1+f(-y-1)\bigr)+f(y)=-1+f(-y-1)+y.$$

Since $f$ is an odd function, the above equation becomes

$$-f\bigl(1+f(y+1)\bigr)+f(y)=-1-f(y+1)+y.$$

By adding this equation to (5), we conclude that $f(y)=y$ for all $y\in\mathbb R$.



# <lo-sample/> WW.IMOSHL.2015.A5

Let $2\mathbb{Z}+1$ denote the set of odd integers. Find all functions $f:\mathbb{Z}\to 2\mathbb{Z}+1$ satisfying

$$f\bigl(x+f(x)+y\bigr)+f\bigl(x-f(x)-y\bigr)=f(x+y)+f(x-y) \tag{1}$$

for every $x,y\in\mathbb{Z}$.

<small>

* domain:Alg
* source:U.S.A.
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(md+i)=2kmd+\ell_i d$ for $m\in\mathbb{Z}$ and $i=0,1,\ldots,d-1$, where $d$ is an odd positive integer, $k$ is an integer and $\ell_0,\ell_1,\ldots,\ell_{d-1}$ are odd integers.

</small>

## Solution-1

**Answer:** Fix an odd positive integer $d$, an integer $k$, and odd integers $\ell_0,\ell_1,\ldots,\ell_{d-1}$. Then the function defined as

$$f(md+i)=2kmd+\ell_i d \qquad (m\in\mathbb{Z},\quad i=0,1,\ldots,d-1)$$

satisfies the problem requirements, and these are all such functions.

Throughout the solution, all functions are assumed to map integers to integers.

For any function $g$ and any nonzero integer $t$, define

$$\Delta_t g(x)=g(x+t)-g(x).$$

For any nonzero integers $a$ and $b$, notice that $\Delta_a\Delta_b g=\Delta_b\Delta_a g$. Moreover, if $\Delta_a g=0$ and $\Delta_b g=0$, then $\Delta_{a+b}g=0$ and $\Delta_{at}g=0$ for all nonzero integers $t$. We say that $g$ is *$t$-quasi-periodic* if $\Delta_t g$ is a constant function (in other words, if $\Delta_1\Delta_t g=0$, or $\Delta_1 g$ is $t$-periodic). In this case, we call $t$ a *quasi-period* of $g$. We say that $g$ is *quasi-periodic* if it is $t$-quasi-periodic for some nonzero integer $t$.

Notice that a quasi-period of $g$ is a period of $\Delta_1 g$. So if $g$ is quasi-periodic, then its minimal positive quasi-period $t$ divides all its quasi-periods.

We now assume that $f$ satisfies $(1)$. First, by setting $a=x+y$, the problem condition can be rewritten as

$$\Delta_{f(x)}f(a)=\Delta_{f(x)}f\bigl(2x-a-f(x)\bigr)\qquad\text{for all }x,a\in\mathbb{Z}. \tag{2}$$

Let $b$ be an arbitrary integer and let $k$ be an arbitrary positive integer. Applying $(2)$ when $a$ is substituted by $b,b+f(x),\ldots,b+(k-1)f(x)$ and summing up all these equations, we get

$$\Delta_{kf(x)}f(b)=\Delta_{kf(x)}f\bigl(2x-b-kf(x)\bigr).$$

Notice that a similar argument works when $k$ is negative, so that

$$\Delta_M f(b)=\Delta_M f(2x-b-M)\qquad\text{for any nonzero integer }M\text{ such that }f(x)\mid M. \tag{3}$$

We now prove two lemmas.

*Lemma 1.* For any distinct integers $x$ and $y$, the function $\Delta_{\operatorname{lcm}(f(x),f(y))}f$ is $2(y-x)$-periodic.

*Proof.* Denote $L=\operatorname{lcm}\bigl(f(x),f(y)\bigr)$. Applying $(3)$ twice, we obtain

$$\Delta_L f(b)=\Delta_L f(2x-b-L)=\Delta_L f\bigl(2y-(b+2(y-x))-L\bigr)=\Delta_L f\bigl(b+2(y-x)\bigr).$$

Thus, the function $\Delta_L f$ is $2(y-x)$-periodic, as required.

*Lemma 2.* Let $g$ be a function. If $t$ and $s$ are nonzero integers such that $\Delta_{ts}g=0$ and $\Delta_t\Delta_t g=0$, then $\Delta_t g=0$.

*Proof.* Assume, without loss of generality, that $s$ is positive. Let $a$ be an arbitrary integer. Since $\Delta_t\Delta_t g=0$, we have

$$\Delta_t g(a)=\Delta_t g(a+t)=\cdots=\Delta_t g\bigl(a+(s-1)t\bigr).$$

The sum of these $s$ equal numbers is $\Delta_{ts}g(a)=0$, so each of them is zero, as required.

We now return to the solution.

*Step 1. We prove that $f$ is quasi-periodic.*

Let $Q=\operatorname{lcm}\bigl(f(0),f(1)\bigr)$. Applying Lemma $1$, we get that the function $g=\Delta_Q f$ is $2$-periodic. In other words, the values of $g$ are constant on even numbers and on odd numbers separately. Moreover, setting $M=Q$ and $x=b=0$ in $(3)$, we get $g(0)=g(-Q)$. Since $0$ and $-Q$ have different parities, the value of $g$ at even numbers is the same as that at odd numbers. Thus, $g$ is constant, which means that $Q$ is a quasi-period of $f$.

*Step 2. Denote the minimal positive quasi-period of $f$ by $T$. We prove that $T\mid f(x)$ for all integers $x$.*

Since an odd number $Q$ is a quasi-period of $f$, the number $T$ is also odd. Now suppose, to the contrary, that there exist an odd prime $p$, a positive integer $\alpha$, and an integer $u$ such that $p^\alpha\mid T$ but $p^\alpha\nmid f(u)$. Setting $x=u$ and $y=0$ in $(1)$, we have $2f(u)=f\bigl(u+f(u)\bigr)+f\bigl(u-f(u)\bigr)$, so $p^\alpha$ does not divide the value of $f$ at one of the points $u+f(u)$ or $u-f(u)$. Denote this point by $v$.

Let $L=\operatorname{lcm}\bigl(f(u),f(v)\bigr)$. Since $|u-v|=f(u)$, from Lemma $1$ we get $\Delta_{2f(u)}\Delta_L f=0$. Hence the function $\Delta_L f$ is $2f(u)$-periodic as well as $T$-periodic, so it is $\gcd\bigl(T,2f(u)\bigr)$-periodic, or $\Delta_{\gcd(T,2f(u))}\Delta_L f=0$. Similarly, observe that the function $\Delta_{\gcd(T,2f(u))}f$ is $L$-periodic as well as $T$-periodic, so we may conclude that $\Delta_{\gcd(T,L)}\Delta_{\gcd(T,2f(u))}f=0$. Since $p^\alpha\nmid L$, both $\gcd\bigl(T,2f(u)\bigr)$ and $\gcd(T,L)$ divide $T/p$. We thus obtain $\Delta_{T/p}\Delta_{T/p}f=0$, which yields

$$\Delta_{T/p}\Delta_{T/p}\Delta_1 f=0.$$

Since $\Delta_T\Delta_1 f=0$, we can apply Lemma $2$ to the function $\Delta_1 f$, obtaining $\Delta_{T/p}\Delta_1 f=0$. However, this means that $f$ is $(T/p)$-quasi-periodic, contradicting the minimality of $T$. Our claim is proved.

*Step 3. We describe all functions $f$.*

Let $d$ be the greatest common divisor of all values of $f$. Then $d$ is odd. By Step $2$, $d$ is a quasi-period of $f$, so that $\Delta_d f$ is constant. Since the value of $\Delta_d f$ is even and divisible by $d$, we may denote this constant by $2dk$, where $k$ is an integer. Next, for all $i=0,1,\ldots,d-1$, define $\ell_i=f(i)/d$; notice that $\ell_i$ is odd. Then

$$f(md+i)=\Delta_{md}f(i)+f(i)=2kmd+\ell_i d\qquad\text{for all }m\in\mathbb Z\quad\text{and }i=0,1,\ldots,d-1.$$

This shows that all functions satisfying $(1)$ are listed in the answer.

It remains to check that all such functions indeed satisfy $(1)$. This is equivalent to checking $(2)$, which is true because for every integer $x$, the value of $f(x)$ is divisible by $d$, so that $\Delta_{f(x)}f$ is constant.

### Comment

After obtaining Lemmas $1$ and $2$, it is possible to complete the steps in a different order. Here we sketch an alternative approach.

For any function $g$ and any nonzero integer $t$, we say that $g$ is *$t$-pseudo-periodic* if $\Delta_t\Delta_tg=0$. In this case, we call $t$ a *pseudo-period* of $g$, and we say that $g$ is *pseudo-periodic*.

Let us first prove a basic property: if a function $g$ is pseudo-periodic, then its minimal positive pseudo-period divides all its pseudo-periods. To establish this, it suffices to show that if $t$ and $s$ are pseudo-periods of $g$ with $t\ne s$, then so is $t-s$. Indeed, suppose that $\Delta_t\Delta_tg=\Delta_s\Delta_sg=0$. Then $\Delta_t\Delta_t\Delta_sg=\Delta_{ts}\Delta_sg=0$, so that $\Delta_t\Delta_sg=0$ by Lemma $2$. Taking differences, we obtain $\Delta_t\Delta_{t-s}g=\Delta_s\Delta_{t-s}g=0$, and thus $\Delta_{t-s}\Delta_{t-s}g=0$.

Now let $f$ satisfy the problem condition. We will show that $f$ is pseudo-periodic. When this is done, we will let $T'$ be the minimal pseudo-period of $f$, and show that $T'$ divides $2f(x)$ for every integer $x$, using arguments similar to Step $2$ of the solution. Then we will come back to Step $1$ by showing that $T'$ is also a quasi-period of $f$.

First, Lemma $1$ yields that $\Delta_{2(y-x)}\Delta_{\operatorname{lcm}(f(x),f(y))}f=0$ for every distinct integers $x$ and $y$. Hence $f$ is pseudo-periodic with pseudo-period $L_{x,y}=\operatorname{lcm}\bigl(2(y-x),f(x),f(y)\bigr)$.

We now show that $T'\mid 2f(x)$ for every integer $x$. Suppose, to the contrary, that there exists an integer $u$, a prime $p$, and a positive integer $\alpha$ such that $p^\alpha\mid T'$ and $p^\alpha\nmid 2f(u)$. Choose $v$ as in Step $2$ and employ Lemma $1$ to obtain $\Delta_{2f(u)}\Delta_{\operatorname{lcm}(f(u),f(v))}f=0$. However, this implies that $\Delta_{T'/p}\Delta_{T'/p}f=0$, a contradiction with the minimality of $T'$.

We now claim that $\Delta_{T'}\Delta_2f=0$. Indeed, Lemma $1$ implies that there exists an integer $s$ such that $\Delta_s\Delta_2f=0$. Hence $\Delta_{T's}\Delta_2f=\Delta_{T'}\Delta_{T'}\Delta_2f=0$, which allows us to conclude that $\Delta_{T'}\Delta_2f=0$ by Lemma $2$. (The last two paragraphs are similar to Step $2$ of the solution.)

Now, it is not difficult to finish the solution, though more work is needed to eliminate the factors of $2$ from the subscripts of $\Delta_{T'}\Delta_2f=0$. Once this is done, we will obtain an odd quasi-period of $f$ that divides $f(x)$ for all integers $x$. Then we can complete the solution as in Step $3$.



# <lo-sample/> WW.IMOSHL.2015.A6

Let $n$ be a fixed integer with $n \geqslant 2$. We say that two polynomials $P$ and $Q$ with real coefficients are *block-similar* if for each $i \in \{1,2,\ldots,n\}$ the sequences

$$\begin{aligned}
P(2015i), P(2015i-1), \ldots, P(2015i-2014) &\quad \text{and}\\
Q(2015i), Q(2015i-1), \ldots, Q(2015i-2014)
\end{aligned}$$

are permutations of each other.

**(A)** Prove that there exist distinct block-similar polynomials of degree $n+1$.

**(B)** Prove that there do not exist distinct block-similar polynomials of degree $n$.

<small>

* domain:Alg
* source:Canada
* questionType:A:QTY_ProveExistence
* questionType:B:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For convenience, we set $k=2015=2\ell+1$.

**(A)** Consider the following polynomials of degree $n+1$:

$$P(x)=\prod_{i=0}^{n}(x-ik) \qquad \text{and} \qquad Q(x)=\prod_{i=0}^{n}(x-ik-1).$$

Since $Q(x)=P(x-1)$ and $P(0)=P(k)=P(2k)=\cdots=P(nk)$, these polynomials are block-similar (and distinct).

**(B)** For every polynomial $F(x)$ and every nonnegative integer $m$, define $\Sigma_F(m)=\sum_{i=1}^{m}F(i)$; in particular, $\Sigma_F(0)=0$. It is well-known that for every nonnegative integer $d$ the sum $\sum_{i=1}^{m}i^d$ is a polynomial in $m$ of degree $d+1$. Thus $\Sigma_F$ may also be regarded as a real polynomial of degree $\deg F+1$ (with the exception that if $F=0$, then $\Sigma_F=0$ as well). This allows us to consider the values of $\Sigma_F$ at all real points (where the initial definition does not apply).

Assume for the sake of contradiction that there exist two distinct block-similar polynomials $P(x)$ and $Q(x)$ of degree $n$. Then both polynomials $\Sigma_{P-Q}(x)$ and $\Sigma_{P^2-Q^2}(x)$ have roots at the points $0,k,2k,\ldots,nk$. This motivates the following lemma, where we use the special polynomial

$$T(x)=\prod_{i=0}^{n}(x-ik).$$

**Lemma.** Assume that $F(x)$ is a nonzero polynomial such that $0,k,2k,\ldots,nk$ are among the roots of the polynomial $\Sigma_F(x)$. Then $\deg F \geqslant n$, and there exists a polynomial $G(x)$ such that $\deg G=\deg F-n$ and $F(x)=T(x)G(x)-T(x-1)G(x-1)$.

*Proof.* If $\deg F<n$, then $\Sigma_F(x)$ has at least $n+1$ roots, while its degree is less than $n+1$. Therefore, $\Sigma_F(x)=0$ and hence $F(x)=0$, which is impossible. Thus $\deg F \geqslant n$.

The lemma condition yields that $\Sigma_F(x)=T(x)G(x)$ for some polynomial $G(x)$ such that $\deg G=\deg \Sigma_F-(n+1)=\deg F-n$.

Now, let us define $F_1(x)=T(x)G(x)-T(x-1)G(x-1)$. Then for every positive integer $n$ we have

$$\Sigma_{F_1}(n)=\sum_{i=1}^{n}\bigl(T(x)G(x)-T(x-1)G(x-1)\bigr)=T(n)G(n)-T(0)G(0)=T(n)G(n)=\Sigma_F(n),$$

so the polynomial $\Sigma_{F-F_1}(x)=\Sigma_F(x)-\Sigma_{F_1}(x)$ has infinitely many roots. This means that this polynomial is zero, which in turn yields $F(x)=F_1(x)$, as required.

First, we apply the lemma to the nonzero polynomial $R_1(x)=P(x)-Q(x)$. Since the degree of $R_1(x)$ is at most $n$, we conclude that it is exactly $n$. Moreover, $R_1(x)=\alpha\cdot\bigl(T(x)-T(x-1)\bigr)$ for some nonzero constant $\alpha$.

Our next aim is to prove that the polynomial $S(x)=P(x)+Q(x)$ is constant. Assume the contrary. Then, notice that the polynomial $R_2(x)=P(x)^2-Q(x)^2=R_1(x)S(x)$ is also nonzero and satisfies the lemma condition. Since $n<\deg R_1+\deg S=\deg R_2\leqslant 2n$, the lemma yields

$$R_2(x)=T(x)G(x)-T(x-1)G(x-1)$$

with some polynomial $G(x)$ with $0<\deg G\leqslant n$.

Since the polynomial $R_1(x)=\alpha\bigl(T(x)-T(x-1)\bigr)$ divides the polynomial

$$R_2(x)=T(x)\bigl(G(x)-G(x-1)\bigr)+G(x-1)\bigl(T(x)-T(x-1)\bigr),$$

we get $R_1(x)\mid T(x)\bigl(G(x)-G(x-1)\bigr)$. On the other hand,

$$\gcd\bigl(T(x),R_1(x)\bigr)=\gcd\bigl(T(x),T(x)-T(x-1)\bigr)=\gcd\bigl(T(x),T(x-1)\bigr)=1,$$

since both $T(x)$ and $T(x-1)$ are the products of linear polynomials, and their roots are distinct. Thus $R_1(x)\mid G(x)-G(x-1)$. However, this is impossible since $G(x)-G(x-1)$ is a nonzero polynomial of degree less than $n=\deg R_1$.

Thus, our assumption is wrong, and $S(x)$ is a constant polynomial, say $S(x)=\beta$. Notice that the polynomials $(2P(x)-\beta)/\alpha$ and $(2Q(x)-\beta)/\alpha$ are also block-similar and distinct. So we may replace the initial polynomials by these ones, thus obtaining two block-similar polynomials $P(x)$ and $Q(x)$ with $P(x)=-Q(x)=T(x)-T(x-1)$. It remains to show that this is impossible.

For every $i=1,2,\ldots,n$, the values $T(ik-k+1)$ and $T(ik-1)$ have the same sign. This means that the values $P(ik-k+1)=T(ik-k+1)$ and $P(ik)=-T(ik-1)$ have opposite signs, so $P(x)$ has a root in each of the $n$ segments $[ik-k+1,ik]$. Since $\deg P=n$, it must have exactly one root in each of them.

Thus, the sequence $P(1),P(2),\ldots,P(k)$ should change sign exactly once. On the other hand, since $P(x)$ and $-P(x)$ are block-similar, this sequence must have as many positive terms as negative ones. Since $k=2\ell+1$ is odd, this shows that the middle term of the sequence above must be zero, so $P(\ell+1)=0$, or $T(\ell+1)=T(\ell)$. However, this is not true since

$$|T(\ell+1)|=|\ell+1|\cdot|\ell|\cdot\prod_{i=2}^{n}|\ell+1-ik|<|\ell|\cdot|\ell+1|\cdot\prod_{i=2}^{n}|\ell-ik|=|T(\ell)|,$$

where the strict inequality holds because $n\geqslant 2$. We come to the final contradiction.

### Comment 1

In the solution above, we used the fact that $k>1$ is odd. One can modify the arguments of the last part in order to work for every (not necessarily odd) sufficiently large value of $k$; namely, when $k$ is even, one may show that the sequence $P(1),P(2),\ldots,P(k)$ has different numbers of positive and negative terms.

On the other hand, the problem statement with $k$ replaced by $2$ is false, since the polynomials $P(x)=T(x)-T(x-1)$ and $Q(x)=T(x-1)-T(x)$ *are* block-similar in this case, due to the fact that $P(2i-1)=-P(2i)=Q(2i)=-Q(2i-1)=T(2i-1)$ for all $i=1,2,\ldots,n$. Thus, every complete solution should use the relation $k>2$.

One may easily see that the condition $n\geqslant 2$ is also substantial, since the polynomials $x$ and $k+1-x$ become block-similar if we set $n=1$.

It is easily seen from the solution that the result still holds if we assume that the polynomials have degree *at most* $n$.


## Solution-2

We provide an alternative argument for part $(b)$.

Assume again that there exist two distinct block-similar polynomials $P(x)$ and $Q(x)$ of degree $n$. Let $R(x)=P(x)-Q(x)$ and $S(x)=P(x)+Q(x)$. For brevity, we also denote the segment $[(i-1)k+1,ik]$ by $I_i$, and the set $\{(i-1)k+1,(i-1)k+2,\ldots,ik\}$ of all integer points in $I_i$ by $Z_i$.

*Step 1. We prove that $R(x)$ has exactly one root in each segment $I_i$, $i=1,2,\ldots,n$, and all these roots are simple.*

Indeed, take any $i\in\{1,2,\ldots,n\}$ and choose some points $p^-,p^+\in Z_i$ so that

$$P(p^-)=\min_{x\in Z_i}P(x)\quad\text{and}\quad P(p^+)=\max_{x\in Z_i}P(x).$$

Since the sequences of values of $P$ and $Q$ in $Z_i$ are permutations of each other, we have $R(p^-)=P(p^-)-Q(p^-)\leqslant 0$ and $R(p^+)=P(p^+)-Q(p^+)\geqslant 0$. Since $R(x)$ is continuous, there exists at least one root of $R(x)$ between $p^-$ and $p^+$ — thus in $I_i$.

So, $R(x)$ has at least one root in each of the $n$ disjoint segments $I_i$ with $i=1,2,\ldots,n$. Since $R(x)$ is nonzero and its degree does not exceed $n$, it should have exactly one root in each of these segments, and all these roots are simple, as required.

*Step 2. We prove that $S(x)$ is constant.*

We start with the following claim.

*Claim.* For every $i=1,2,\ldots,n$, the sequence of values $S((i-1)k+1)$, $S((i-1)k+2)$, $\ldots$, $S(ik)$ cannot be strictly increasing.

*Proof.* Fix any $i\in\{1,2,\ldots,n\}$. Due to the symmetry, we may assume that $P(ik)\leqslant Q(ik)$. Choose now $p^-$ and $p^+$ as in Step $1$. If we had $P(p^+)=P(p^-)$, then $P$ would be constant on $Z_i$, so all the elements of $Z_i$ would be the roots of $R(x)$, which is not the case. In particular, we have $p^+\ne p^-$. If $p^->p^+$, then $S(p^-)=P(p^-)+Q(p^-)\leqslant Q(p^+)+P(p^+)=S(p^+)$, so our claim holds.

We now show that the remaining case $p^-<p^+$ is impossible. Assume first that $P(p^+)>Q(p^+)$. Then, like in Step $1$, we have $R(p^-)\leqslant 0$, $R(p^+)>0$, and $R(ik)\leqslant 0$, so $R(x)$ has a root in each of the intervals $[p^-,p^+)$ and $(p^+,ik]$. This contradicts the result of Step $1$.

We are left only with the case $p^-<p^+$ and $P(p^+)=Q(p^+)$ (thus $p^+$ is the unique root of $R(x)$ in $I_i$). If $p^+=ik$, then the values of $R(x)$ on $Z_i\setminus\{ik\}$ are all of the same sign, which is absurd since their sum is zero. Finally, if $p^-<p^+<ik$, then $R(p^-)$ and $R(ik)$ are both negative. This means that $R(x)$ should have an even number of roots in $[p^-,ik]$, counted with multiplicity. This also contradicts the result of Step $1$.

In a similar way, one may prove that for every $i=1,2,\ldots,n$, the sequence $S((i-1)k+1)$, $S((i-1)k+2)$, $\ldots$, $S(ik)$ cannot be strictly decreasing. This means that the polynomial $\Delta S(x)=S(x)-S(x-1)$ attains at least one nonnegative value, as well as at least one non-positive value, on the set $Z_i$ (and even on $Z_i\setminus\{(i-1)k+1\}$); so $\Delta S$ has a root in $I_i$.

Thus $\Delta S$ has at least $n$ roots; however, its degree is less than $n$, so $\Delta S$ should be identically zero. This shows that $S(x)$ is a constant, say $S(x)\equiv\beta$.

*Step 3.* Notice that the polynomials $P(x)-\beta/2$ and $Q(x)-\beta/2$ are also block-similar and distinct. So we may replace the initial polynomials by these ones, thus reaching $P(x)=-Q(x)$.

Then $R(x)=2P(x)$, so $P(x)$ has exactly one root in each of the segments $I_i$, $i=1,2,\ldots,n$. On the other hand, $P(x)$ and $-P(x)$ should attain the same number of positive values on $Z_i$. Since $k$ is odd, this means that $Z_i$ contains exactly one root of $P(x)$; moreover, this root should be at the center of $Z_i$, because $P(x)$ has the same number of positive and negative values on $Z_i$.

Thus we have found all $n$ roots of $P(x)$, so

$$P(x)=c\prod_{i=1}^{n}(x-ik+\ell)\qquad\text{for some }c\in\mathbb{R}\setminus\{0\},$$

where $\ell=(k-1)/2$. It remains to notice that for every $t\in Z_1\setminus\{1\}$ we have

$$|P(t)|=|c|\cdot|t-\ell-1|\cdot\prod_{i=2}^{n}|t-ik+\ell|<|c|\cdot\ell\cdot\prod_{i=2}^{n}|1-ik+\ell|=|P(1)|,$$

so $P(1)\neq -P(t)$ for all $t\in Z_1$. This shows that $P(x)$ is not block-similar to $-P(x)$. The final contradiction.

### Comment 2

One may merge Steps $1$ and $2$ in the following manner. As above, we set $R(x)=P(x)-Q(x)$ and $S(x)=P(x)+Q(x)$.

We aim to prove that the polynomial $S(x)=2P(x)-R(x)=2Q(x)+R(x)$ is constant. Since the degrees of $R(x)$ and $S(x)$ do not exceed $n$, it suffices to show that the total number of roots of $R(x)$ and $\Delta S(x)=S(x)-S(x-1)$ is at least $2n$. For this purpose, we prove the following claim.

*Claim.* For every $i=1,2,\ldots,n$, either each of $R$ and $\Delta S$ has a root in $I_i$, or $R$ has at least two roots in $I_i$.

*Proof.* Fix any $i\in\{1,2,\ldots,n\}$. Let $r\in Z_i$ be a point such that $|R(r)|=\max_{x\in Z_i}|R(x)|$; we may assume that $R(r)>0$. Next, let $p^-,q^+\in I_i$ be some points such that $P(p^-)=\min_{x\in Z_i}P(x)$ and $Q(q^+)=\max_{x\in Z_i}Q(x)$. Notice that $P(p^-)\leqslant Q(r)<P(r)$ and $Q(q^+)\geqslant P(r)>Q(r)$, so $r$ is different from $p^-$ and $q^+$.

Without loss of generality, we may assume that $p^-<r$. Then we have $R(p^-)=P(p^-)-Q(p^-)\leqslant 0<R(r)$, so $R(x)$ has a root in $[p^-,r)$. If $q^+>r$, then, similarly, $R(q^+)\leqslant 0<R(r)$, and $R(x)$ also has a root in $(r,q^+]$; so $R(x)$ has two roots in $I_i$, as required.

In the remaining case we have $q^+<r$; it suffices now to show that in this case $\Delta S$ has a root in $I_i$. Since $P(p^-)\leqslant Q(r)$ and $|R(p^-)|\leqslant R(r)$, we have $S(p^-)=2P(p^-)-R(p^-)\leqslant 2Q(r)+R(r)=S(r)$. Similarly, we get $S(q^+)=2Q(q^+)+R(q^+)\geqslant 2P(r)-R(r)=S(r)$. Therefore, the sequence of values of $S$ on $Z_i$ is neither strictly increasing nor strictly decreasing, which shows that $\Delta S$ has a root in $I_i$.

### Comment 3

After finding the relation $P(x)-Q(x)=\alpha(T(x)-T(x-1))$ from Solution $1$, one may also follow the approach presented in Solution $2$. Knowledge of the difference of polynomials may simplify some steps; e.g., it is clear now that $P(x)-Q(x)$ has exactly one root in each of the segments $I_i$.



# <lo-sample/> WW.IMOSHL.2015.C1

In Lineland there are $n \geqslant 1$ towns, arranged along a road running from left to right. Each town has a *left bulldozer* (put to the left of the town and facing left) and a *right bulldozer* (put to the right of the town and facing right). The sizes of the $2n$ bulldozers are distinct. Every time when a right and a left bulldozer confront each other, the larger bulldozer pushes the smaller one off the road. On the other hand, the bulldozers are quite unprotected at their rears; so, if a bulldozer reaches the rear-end of another one, the first one pushes the second one off the road, regardless of their sizes.

Let $A$ and $B$ be two towns, with $B$ being to the right of $A$. We say that town $A$ can *sweep* town $B$ *away* if the right bulldozer of $A$ can move over to $B$ pushing off all bulldozers it meets. Similarly, $B$ can sweep $A$ away if the left bulldozer of $B$ can move to $A$ pushing off all bulldozers of all towns on its way.

Prove that there is exactly one town which cannot be swept away by any other one.

<small>

* domain:Comb
* source:Estonia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $T_1,T_2,\ldots,T_n$ be the towns enumerated from left to right. Observe first that, if town $T_i$ can sweep away town $T_j$, then $T_i$ also can sweep away every town located between $T_i$ and $T_j$.

We prove the problem statement by strong induction on $n$. The base case $n=1$ is trivial.

For the induction step, we first observe that the left bulldozer in $T_1$ and the right bulldozer in $T_n$ are completely useless, so we may forget them forever. Among the other $2n-2$ bulldozers, we choose the largest one. Without loss of generality, it is the right bulldozer of some town $T_k$ with $k<n$.

Surely, with this large bulldozer $T_k$ can sweep away all the towns to the right of it. Moreover, none of these towns can sweep $T_k$ away; so they also cannot sweep away any town to the left of $T_k$. Thus, if we remove the towns $T_{k+1},T_{k+2},\ldots,T_n$, none of the remaining towns would change its status of being (un)sweepable away by the others.

Applying the induction hypothesis to the remaining towns, we find a unique town among $T_1,T_2,\ldots,T_k$ which cannot be swept away. By the above reasons, it is also the unique such town in the initial situation. Thus the induction step is established.


## Solution-2

We start with the same enumeration and the same observation as in Solution 1. We also denote by $\ell_i$ and $r_i$ the sizes of the left and the right bulldozers belonging to $T_i$, respectively. One may easily see that no two towns $T_i$ and $T_j$ with $i<j$ can sweep each other away, for this would yield $r_i>\ell_j>r_i$.

Clearly, there is no town which can sweep $T_n$ away from the right. Then we may choose the leftmost town $T_k$ which cannot be swept away from the right. One can observe now that no town $T_i$ with $i>k$ may sweep away some town $T_j$ with $j<k$, for otherwise $T_i$ would be able to sweep $T_k$ away as well.

Now we prove two claims, showing together that $T_k$ is the unique town which cannot be swept away, and thus establishing the problem statement.

*Claim 1.* $T_k$ also cannot be swept away from the left.

*Proof.* Let $T_m$ be some town to the left of $T_k$. By the choice of $T_k$, town $T_m$ can be swept away from the right by some town $T_p$ with $p>m$. As we have already observed, $p$ cannot be greater than $k$. On the other hand, $T_m$ cannot sweep $T_p$ away, so *a fortiori* it cannot sweep $T_k$ away.

*Claim 2.* Any town $T_m$ with $m\ne k$ can be swept away by some other town.

*Proof.* If $m<k$, then $T_m$ can be swept away from the right due to the choice of $T_k$. In the remaining case we have $m>k$.

Let $T_p$ be a town among $T_k,T_{k+1},\ldots,T_{m-1}$ having the largest right bulldozer. We claim that $T_p$ can sweep $T_m$ away. If this is not the case, then $r_p<\ell_q$ for some $q$ with $p<q\leqslant m$. But this means that $\ell_q$ is greater than all the numbers $r_i$ with $k\leqslant i\leqslant m-1$, so $T_q$ can sweep $T_k$ away. This contradicts the choice of $T_k$.

### Comment 1

One may employ the same ideas within the inductive approach. Here we sketch such a solution.

Assume that the problem statement holds for the collection of towns $T_1,T_2,\ldots,T_{n-1}$, so that there is a unique town $T_i$ among them which cannot be swept away by any other of them. Thus we need to prove that in the full collection $T_1,T_2,\ldots,T_n$, exactly one of the towns $T_i$ and $T_n$ cannot be swept away.

If $T_n$ cannot sweep $T_i$ away, then it remains to prove that $T_n$ can be swept away by some other town. This can be established as in the second paragraph of the proof of Claim $2$.

If $T_n$ can sweep $T_i$ away, then it remains to show that $T_n$ cannot be swept away by any other town. Since $T_n$ can sweep $T_i$ away, it also can sweep all the towns $T_i,T_{i+1},\ldots,T_{n-1}$ away, so $T_n$ cannot be swept away by any of those. On the other hand, none of the remaining towns $T_1,T_2,\ldots,T_{i-1}$ can sweep $T_i$ away, so that they cannot sweep $T_n$ away as well.

### Comment 2

Here we sketch yet another inductive approach. Assume that $n>1$. Firstly, we find a town which can be swept away by each of its neighbors (each town has two neighbors, except for the bordering ones each of which has one); we call such town a *loser*. Such a town exists, because there are $n-1$ pairs of neighboring towns, and in each of them there is only one which can sweep the other away; so there exists a town which is a winner in none of these pairs.

Notice that a loser can be swept away, but it cannot sweep any other town away (due to its neighbors’ protection). Now we remove a loser, and *suggest* its left bulldozer to its *right* neighbor (if it exists), and its right bulldozer to a *left* one (if it exists). Surely, a town accepts a suggestion if a suggested bulldozer is larger than the town’s one of the same orientation.

Notice that suggested bulldozers are useless in attack (by the definition of a loser), but may serve for defensive purposes. Moreover, each suggested bulldozer’s protection works for the same pairs of remaining towns as before the removal.

By the induction hypothesis, the new configuration contains exactly one town which cannot be swept away. The arguments above show that the initial one also satisfies this property.


## Solution-3

We separately prove that $(i)$ there exists a town which cannot be swept away, and that $(ii)$ there is at most one such town. We also make use of the two observations from the previous solutions.

To prove $(i)$, assume contrariwise that every town can be swept away. Let $t_1$ be the leftmost town; next, for every $k=1,2,\ldots$ we inductively choose $t_{k+1}$ to be some town which can sweep $t_k$ away. Now we claim that for every $k=1,2,\ldots$, the town $t_{k+1}$ is to the right of $t_k$; this leads to the contradiction, since the number of towns is finite.

Induction on $k$. The base case $k=1$ is clear due to the choice of $t_1$. Assume now that for all $j$ with $1\leqslant j<k$, the town $t_{j+1}$ is to the right of $t_j$. Suppose that $t_{k+1}$ is situated to the left of $t_k$; then it lies between $t_j$ and $t_{j+1}$ (possibly coinciding with $t_j$) for some $j<k$. Therefore, $t_{k+1}$ can be swept away by $t_{j+1}$, which shows that it cannot sweep $t_{j+1}$ away — so $t_{k+1}$ also cannot sweep $t_k$ away. This contradiction proves the induction step.

To prove $(ii)$, we also argue indirectly and choose two towns $A$ and $B$ neither of which can be swept away, with $A$ being to the left of $B$. Consider the largest bulldozer $b$ between them (taking into consideration the right bulldozer of $A$ and the left bulldozer of $B$). Without loss of generality, $b$ is a left bulldozer; then it is situated in some town to the right of $A$, and this town may sweep $A$ away since nothing prevents it from doing that. A contradiction.

### Comment 3

The Problem Selection Committee decided to reformulate this problem. The original formulation was as follows.

*Let $n$ be a positive integer. There are $n$ cards in a deck, enumerated from bottom to top with numbers $1,2,\ldots,n$. For each $i=1,2,\ldots,n$, an even number $a_i$ is printed on the lower side and an odd number $b_i$ is printed on the upper side of the $i^{\text{th}}$ card. We say that the $i^{\text{th}}$ card opens the $j^{\text{th}}$ card, if $i<j$ and $b_i<a_k$ for every $k=i+1,i+2,\ldots,j$. Similarly, we say that the $i^{\text{th}}$ card closes the $j^{\text{th}}$ card, if $i>j$ and $a_i<b_k$ for every $k=i-1,i-2,\ldots,j$. Prove that the deck contains exactly one card which is neither opened nor closed by any other card.*



# <lo-sample/> WW.IMOSHL.2015.C2

Let $\mathcal V$ be a finite set of points in the plane. We say that $\mathcal V$ is *balanced* if for any two distinct points $A,B\in\mathcal V$, there exists a point $C\in\mathcal V$ such that $AC=BC$. We say that $\mathcal V$ is *center-free* if for any distinct points $A,B,C\in\mathcal V$, there does not exist a point $P\in\mathcal V$ such that $PA=PB=PC$.

**(A)** Show that for all $n\geqslant 3$, there exists a balanced set consisting of $n$ points.

**(B)** For which $n\geqslant 3$ does there exist a balanced, center-free set consisting of $n$ points?

<small>

* domain:Comb
* source:Netherlands
* questionType:A:QTY_ProveUniversal
* questionType:B:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:**(B)** All odd integers $n\geqslant 3$.

</small>

## Solution-1

**Answer for part (B).** All odd integers $n\geqslant 3$.

**(A)** Assume that $n$ is odd. Consider a regular $n$-gon. Label the vertices of the $n$-gon as $A_1,A_2,\ldots,A_n$ in counter-clockwise order, and set $\mathcal V=\{A_1,\ldots,A_n\}$. We check that $\mathcal V$ is balanced. For any two distinct vertices $A_i$ and $A_j$, let $k\in\{1,2,\ldots,n\}$ be the solution of $2k\equiv i+j\pmod n$. Then, since $k-i\equiv j-k\pmod n$, we have $A_iA_k=A_jA_k$, as required.

Now assume that $n$ is even. Consider a regular $(3n-6)$-gon, and let $O$ be its circumcenter. Again, label its vertices as $A_1,\ldots,A_{3n-6}$ in counter-clockwise order, and choose $\mathcal V=\{O,A_1,A_2,\ldots,A_{n-1}\}$. We check that $\mathcal V$ is balanced. For any two distinct vertices $A_i$ and $A_j$, we always have $OA_i=OA_j$. We now consider the vertices $O$ and $A_i$. First note that the triangle $OA_iA_{n/2-1+i}$ is equilateral for all $i\leqslant\frac n2$. Hence, if $i\leqslant\frac n2$, then we have $OA_{n/2-1+i}=A_iA_{n/2-1+i}$; otherwise, if $i>\frac n2$, then we have $OA_{i-n/2+1}=A_iA_{i-n/2+1}$. This completes the proof.

An example of such a construction when $n=10$ is shown in Figure $1$.

![](WW.IMOSHL.2015.C2A.png)

Figure 1

![](WW.IMOSHL.2015.C2B.png)

Figure 2

### Comment (A)

There are many ways to construct an example by placing equilateral triangles in a circle. Here we present one general method.

Let $O$ be the center of a circle and let $A_1,B_1,\ldots,A_k,B_k$ be distinct points on the circle such that the triangle $OA_iB_i$ is equilateral for each $i$. Then $\mathcal V=\{O,A_1,B_1,\ldots,A_k,B_k\}$ is balanced. To construct a set of even cardinality, put extra points $C,D,E$ on the circle such that triangles $OCD$ and $ODE$ are equilateral (see Figure $2$). Then $\mathcal V=\{O,A_1,B_1,\ldots,A_k,B_k,C,D,E\}$ is balanced.

**(B)** We now show that there exists a balanced, center-free set containing $n$ points for all odd $n\geqslant 3$, and that one does not exist for any even $n\geqslant 3$.

If $n$ is odd, then let $\mathcal V$ be the set of vertices of a regular $n$-gon. We have shown in part $(a)$ that $\mathcal V$ is balanced. We claim that $\mathcal V$ is also center-free. Indeed, if $P$ is a point such that $PA=PB=PC$ for some three distinct vertices $A,B$ and $C$, then $P$ is the circumcenter of the $n$-gon, which is not contained in $\mathcal V$.

Now suppose that $\mathcal V$ is a balanced, center-free set of even cardinality $n$. We will derive a contradiction. For a pair of distinct points $A,B\in\mathcal V$, we say that a point $C\in\mathcal V$ is *associated* with the pair $\{A,B\}$ if $AC=BC$. Since there are $\frac{n(n-1)}{2}$ pairs of points, there exists a point $P\in\mathcal V$ which is associated with at least $\left\lceil\frac{n(n-1)}{2}/n\right\rceil=\frac n2$ pairs. Note that none of these $\frac n2$ pairs can contain $P$, so that the union of these $\frac n2$ pairs consists of at most $n-1$ points. Hence there exist two such pairs that share a point. Let these two pairs be $\{A,B\}$ and $\{A,C\}$. Then $PA=PB=PC$, which is a contradiction.

### Comment (B)

We can rephrase the argument in graph theoretic terms as follows. Let $\mathcal V$ be a balanced, center-free set consisting of $n$ points. For any pair of distinct vertices $A,B\in\mathcal V$ and for any $C\in\mathcal V$ such that $AC=BC$, draw directed edges $A\to C$ and $B\to C$. Then all pairs of vertices generate altogether at least $n(n-1)$ directed edges; since the set is center-free, these edges are distinct. So we must obtain a graph in which any two vertices are connected in both directions. Now, each vertex has exactly $n-1$ incoming edges, which means that $n-1$ is even. Hence $n$ is odd.



# <lo-sample/> WW.IMOSHL.2015.C3

For a finite set $A$ of positive integers, we call a partition of $A$ into two disjoint nonempty subsets $A_1$ and $A_2$ *good* if the least common multiple of the elements in $A_1$ is equal to the greatest common divisor of the elements of $A_2$. Determine the minimum value of $n$ such that there exists a set of $n$ positive integers with exactly $2015$ good partitions.

<small>

* domain:Comb
* source:Ukraine
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$3024$.

</small>

## Solution-1

**Answer:** $3024$.

Let $A=\{a_1,a_2,\ldots,a_n\}$, where $a_1<a_2<\cdots<a_n$. For a finite nonempty set $B$ of positive integers, denote by $\operatorname{lcm}B$ and $\gcd B$ the least common multiple and the greatest common divisor of the elements in $B$, respectively.

Consider any good partition $(A_1,A_2)$ of $A$. By definition, $\operatorname{lcm}A_1=d=\gcd A_2$ for some positive integer $d$. For any $a_i\in A_1$ and $a_j\in A_2$, we have $a_i\leqslant d\leqslant a_j$. Therefore, we have $A_1=\{a_1,a_2,\ldots,a_k\}$ and $A_2=\{a_{k+1},a_{k+2},\ldots,a_n\}$ for some $k$ with $1\leqslant k<n$. Hence, each good partition is determined by an element $a_k$, where $1\leqslant k<n$. We call such $a_k$ *partitioning*.

It is convenient now to define $\ell_k=\operatorname{lcm}(a_1,a_2,\ldots,a_k)$ and $g_k=\gcd(a_{k+1},a_{k+2},\ldots,a_n)$ for $1\leqslant k\leqslant n-1$. So $a_k$ is partitioning exactly when $\ell_k=g_k$.

We proceed by proving some properties of partitioning elements, using the following claim.

*Claim.* If $a_{k-1}$ and $a_k$ are partitioning where $2\leqslant k\leqslant n-1$, then $g_{k-1}=g_k=a_k$.

*Proof.* Assume that $a_{k-1}$ and $a_k$ are partitioning. Since $\ell_{k-1}=g_{k-1}$, we have $\ell_{k-1}\mid a_k$. Therefore, $g_k=\ell_k=\operatorname{lcm}(\ell_{k-1},a_k)=a_k$, and $g_{k-1}=\gcd(a_k,g_k)=a_k$, as desired.

*Property 1.* For every $k=2,3,\ldots,n-2$, at least one of $a_{k-1},a_k$, and $a_{k+1}$ is not partitioning.

*Proof.* Suppose, to the contrary, that all three numbers $a_{k-1}$, $a_k$, and $a_{k+1}$ are partitioning. The claim yields that $a_{k+1}=g_k=a_k$, a contradiction.

*Property 2.* The elements $a_1$ and $a_2$ cannot be simultaneously partitioning. Also, $a_{n-2}$ and $a_{n-1}$ cannot be simultaneously partitioning

*Proof.* Assume that $a_1$ and $a_2$ are partitioning. By the claim, it follows that $a_2=g_1=\ell_1=\operatorname{lcm}(a_1)=a_1$, a contradiction.

Similarly, assume that $a_{n-2}$ and $a_{n-1}$ are partitioning. The claim yields that $a_{n-1}=g_{n-1}=\gcd(a_n)=a_n$, a contradiction.

Now let $A$ be an $n$-element set with exactly $2015$ good partitions. Clearly, we have $n\geqslant 5$. Using Property 2, we find that there is at most one partitioning element in each of $\{a_1,a_2\}$ and $\{a_{n-2},a_{n-1}\}$. By Property 1, there are at least $\left\lfloor\frac{n-5}{3}\right\rfloor$ non-partitioning elements in $\{a_3,a_4,\ldots,a_{n-3}\}$. Therefore, there are at most $(n-1)-2-\left\lfloor\frac{n-5}{3}\right\rfloor=\left\lceil\frac{2(n-2)}{3}\right\rceil$ partitioning elements in $A$. Thus, $\left\lceil\frac{2(n-2)}{3}\right\rceil\geqslant 2015$, which implies that $n\geqslant 3024$.

Finally, we show that there exists a set of $3024$ positive integers with exactly $2015$ partitioning elements. Indeed, in the set $A=\{2\cdot 6^i,3\cdot 6^i,6^{i+1}\mid 0\leqslant i\leqslant 1007\}$, each element of the form $3\cdot 6^i$ or $6^i$, except $6^{1008}$, is partitioning.

Therefore, the minimum possible value of $n$ is $3024$.

### Comment

Here we will work out the general case when $2015$ is replaced by an arbitrary positive integer $m$. Note that the bound $\left\lceil\frac{2(n-2)}{3}\right\rceil\geqslant m$ obtained in the solution is, in fact, true for any positive integers $m$ and $n$. Using this bound, one can find that $n\geqslant\left\lceil\frac{3m}{2}\right\rceil+1$.

To show that the bound is sharp, one constructs a set of $\left\lceil\frac{3m}{2}\right\rceil+1$ elements with exactly $m$ good partitions. Indeed, the minimum is attained on the set $\{6^i,2\cdot 6^i,3\cdot 6^i\mid 0\leqslant i\leqslant t-1\}\cup\{6^t\}$ for every even $m=2t$, and $\{2\cdot 6^i,3\cdot 6^i,6^{i+1}\mid 0\leqslant i\leqslant t-1\}$ for every odd $m=2t-1$.



# <lo-sample/> WW.IMOSHL.2015.C4

Let $n$ be a positive integer. Two players $A$ and $B$ play a game in which they take turns choosing positive integers $k \leqslant n$. The rules of the game are:

(i) A player cannot choose a number that has been chosen by either player on any previous turn.

(ii) A player cannot choose a number consecutive to any of those the player has already chosen on any previous turn.

(iii) The game is a draw if all numbers have been chosen; otherwise the player who cannot choose a number anymore loses the game.

The player $A$ takes the first turn. Determine the outcome of the game, assuming that both players use optimal strategies.

<small>

* domain:Comb
* source:Finland
* questionType:QTY_DecideWinner
* responseFormat:RSP_SolutionFull
* answer:The game ends in a draw when $n=1,2,4,6$; otherwise $B$ wins.

</small>

## Solution-1

**Answer:** The game ends in a draw when $n=1,2,4,6$; otherwise $B$ wins.

For brevity, we denote by $[n]$ the set $\{1,2,\ldots,n\}$.

Firstly, we show that $B$ wins whenever $n\ne 1,2,4,6$. For this purpose, we provide a strategy which guarantees that $B$ can always make a move after $A$’s move, and also guarantees that the game does not end in a draw.

We begin with an important observation.

*Lemma.* Suppose that $B$’s first pick is $n$ and that $A$ has made the $k^{\text{th}}$ move where $k\geqslant 2$. Then $B$ can also make the $k^{\text{th}}$ move.

*Proof.* Let $S$ be the set of the first $k$ numbers chosen by $A$. Since $S$ does not contain consecutive integers, we see that the set $[n]\setminus S$ consists of $k$ “contiguous components” if $1\in S$, and $k+1$ components otherwise. Since $B$ has chosen only $k-1$ numbers, there is at least one component of $[n]\setminus S$ consisting of numbers not yet picked by $B$. Hence, $B$ can choose a number from this component.

We will now describe a winning strategy for $B$, when $n\ne 1,2,4,6$. By symmetry, we may assume that $A$’s first choice is a number not exceeding $\frac{n+1}{2}$. So $B$ can pick the number $n$ in $B$’s first turn. We now consider two cases.

*Case 1. $n$ is odd and $n\geqslant 3$.* The only way the game ends in a draw is that $A$ eventually picks all the odd numbers from the set $[n]$. However, $B$ has already chosen $n$, so this cannot happen. Thus $B$ can continue to apply the lemma until $A$ cannot make a move.

*Case 2. $n$ is even and $n\geqslant 8$.* Since $B$ has picked $n$, the game is a draw only if $A$ can eventually choose all the odd numbers from the set $[n-1]$. So $B$ picks a number from the set $\{1,3,5,\ldots,n-3\}$ not already chosen by $A$, on $B$’s second move. This is possible since the set consists of $\frac{n-2}{2}\geqslant 3$ numbers and $A$ has chosen only $2$ numbers. Hereafter $B$ can apply the lemma until $A$ cannot make a move.

Hence, in both cases $A$ loses.

We are left with the cases $n=1,2,4,6$. The game is trivially a draw when $n=1,2$. When $n=4$, $A$ has to first pick $1$ to avoid losing. Similarly, $B$ has to choose $4$ as well. It then follows that the game ends in a draw.

When $n=6$, $B$ gets at least a draw by the lemma or by using a mirror strategy. On the other hand, $A$ may also get at least a draw in the following way. In the first turn, $A$ chooses $1$. After $B$’s response by a number $b$, $A$ finds a neighbor $c$ of $b$ which differs from $1$ and $2$, and reserves $c$ for $A$’s third move. Now, clearly $A$ can make the second move by choosing a number different from $1,2,c-1,c,c+1$. Therefore $A$ will not lose.

### Comment 1

We present some explicit winning strategies for $B$.

We start with the case $n$ is odd and $n \geqslant 3$. $B$ starts by picking $n$ in the first turn. On the $k^{\text{th}}$ move for $k \geqslant 2$, $B$ chooses the number exactly $1$ less than $A$’s $k^{\text{th}}$ pick. The only special case is when $A$’s $k^{\text{th}}$ choice is $1$. In this situation, $A$’s first pick was a number $a > 1$ and $B$ can respond by choosing $a-1$ on the $k^{\text{th}}$ move instead.

We now give an alternative winning strategy in the case $n$ is even and $n \geqslant 8$. We first present a winning strategy for the case when $A$’s first pick is $1$. We consider two cases depending on $A$’s second move.

*Case 1. $A$’s second pick is $3$.* Then $B$ chooses $n-3$ on the second move. On the $k^{\text{th}}$ move, $B$ chooses the number exactly $1$ less than $A$’s $k^{\text{th}}$ pick except that $B$ chooses $2$ if $A$’s $k^{\text{th}}$ pick is $n-2$ or $n-1$.

*Case 2. $A$’s second pick is $a > 3$.* Then $B$ chooses $a-2$ on the second move. Afterwards on the $k^{\text{th}}$ move, $B$ picks the number exactly $1$ less than $A$’s $k^{\text{th}}$ pick.

One may easily see that this strategy guarantees $B$’s victory, when $A$’s first pick is $1$.

The following claim shows how to extend the strategy to the general case.

*Claim.* Assume that $B$ has an explicit strategy leading to a victory after $A$ picks $1$ on the first move. Then $B$ also has an explicit strategy leading to a victory after any first moves of $A$.

*Proof.* Let $S$ be an optimal strategy of $B$ after $A$ picks $1$ on the first move. Assume that $A$ picks some number $a > 1$ on this move; we show how $B$ can make use of $S$ in order to win in this case.

In parallel to the real play, $B$ starts an *imaginary* play. The positions in these plays differ by flipping the segment $[1,a]$; so, if a player chooses some number $x$ in the real play, then the same player chooses a number $x$ or $a+1-x$ in the imaginary play, depending on whether $x > a$ or $x \leqslant a$. Thus $A$’s first pick in the imaginary play is $1$.

Clearly, a number is chosen in the real play exactly if the corresponding number is chosen in the imaginary one. Next, if an unchosen number is neighboring to one chosen by $A$ in the imaginary play, then the corresponding number also has this property in the real play, so $A$ also cannot choose it. One can easily see that a similar statement with real and imaginary plays interchanged holds for $B$ instead of $A$.

Thus, when $A$ makes some move in the real play, $B$ may imagine the corresponding legal move in the imaginary one. Then $B$ chooses the response according to $S$ in the imaginary game and makes the corresponding legal move in the real one. Acting so, $B$ wins the imaginary game, thus $B$ will also win the real one.

Hence, $B$ has a winning strategy for all even $n$ greater or equal to $8$.

Notice that the claim can also be used to simplify the argument when $n$ is odd.

### Comment 2

One may also employ symmetry when $n$ is odd. In particular, $B$ could use a mirror strategy. However, additional ideas are required to modify the strategy after $A$ picks $\frac{n+1}{2}$.



# <lo-sample/> WW.IMOSHL.2015.C5

Consider an infinite sequence $a_1,a_2,\ldots$ of positive integers with $a_i\leqslant 2015$ for all $i\geqslant 1$. Suppose that for any two distinct indices $i$ and $j$ we have $i+a_i\ne j+a_j$.

Prove that there exist two positive integers $b$ and $N$ such that

$$\left|\sum_{i=m+1}^{n}(a_i-b)\right|\leqslant 1007^2$$

whenever $n>m\geqslant N$.

<small>

* domain:Comb
* source:Australia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We visualize the set of positive integers as a sequence of points. For each $n$ we draw an arrow emerging from $n$ that points to $n+a_n$; so the *length* of this arrow is $a_n$. Due to the condition that $m+a_m\ne n+a_n$ for $m\ne n$, each positive integer receives at most one arrow. There are some positive integers, such as $1$, that receive no arrows; these will be referred to as *starting points* in the sequel. When one starts at any of the starting points and keeps following the arrows, one is led to an infinite path, called its *ray*, that visits a strictly increasing sequence of positive integers. Since the length of any arrow is at most $2015$, such a ray, say with starting point $s$, meets every interval of the form $[n,n+2014]$ with $n\geqslant s$ at least once.

Suppose for the sake of contradiction that there would be at least $2016$ starting points. Then we could take an integer $n$ that is larger than the first $2016$ starting points. But now the interval $[n,n+2014]$ must be met by at least $2016$ rays in distinct points, which is absurd. We have thereby shown that the number $b$ of starting points satisfies $1\leqslant b\leqslant 2015$. Let $N$ denote any integer that is larger than all starting points. We contend that $b$ and $N$ are as required.

To see this, let any two integers $m$ and $n$ with $n>m\geqslant N$ be given. The sum $\sum_{i=m+1}^{n}a_i$ gives the total length of the arrows emerging from $m+1,\ldots,n$. Taken together, these arrows form $b$ subpaths of our rays, some of which may be empty. Now on each ray we look at the first number that is larger than $m$; let $x_1,\ldots,x_b$ denote these numbers, and let $y_1,\ldots,y_b$ enumerate in corresponding order the numbers defined similarly with respect to $n$. Then the list of differences $y_1-x_1,\ldots,y_b-x_b$ consists of the lengths of these paths and possibly some zeros corresponding to empty paths. Consequently, we obtain

$$\sum_{i=m+1}^{n}a_i=\sum_{j=1}^{b}(y_j-x_j),$$

whence

$$\sum_{i=m+1}^{n}(a_i-b)=\sum_{j=1}^{b}(y_j-n)-\sum_{j=1}^{b}(x_j-m).$$

Now each of the $b$ rays meets the interval $[m+1,m+2015]$ at some point and thus $x_1-m,\ldots,x_b-m$ are $b$ distinct members of the set $\{1,2,\ldots,2015\}$. Moreover, since $m+1$ is not a starting point, it must belong to some ray; so $1$ has to appear among these numbers, wherefore

$$1+\sum_{j=1}^{b-1}(j+1)\leqslant\sum_{j=1}^{b}(x_j-m)\leqslant 1+\sum_{j=1}^{b-1}(2016-b+j).$$

The same argument applied to $n$ and $y_1,\ldots,y_b$ yields

$$1+\sum_{j=1}^{b-1}(j+1)\leqslant\sum_{j=1}^{b}(y_j-n)\leqslant 1+\sum_{j=1}^{b-1}(2016-b+j).$$

So altogether we get

$$\begin{aligned}
\left|\sum_{i=m+1}^{n}(a_i-b)\right| &\leqslant \sum_{j=1}^{b-1}\bigl((2016-b+j)-(j+1)\bigr)=(b-1)(2015-b)\\
&\leqslant \left(\frac{(b-1)+(2015-b)}{2}\right)^2=1007^2,
\end{aligned}$$

as desired.


## Solution-2

Set $s_n=n+a_n$ for all positive integers $n$. By our assumptions, we have

$$n+1\leqslant s_n\leqslant n+2015$$

for all $n\in\mathbb Z_{>0}$. The members of the sequence $s_1,s_2,\ldots$ are distinct. We shall investigate the set

$$M=\mathbb Z_{>0}\setminus\{s_1,s_2,\ldots\}.$$

*Claim.* At most $2015$ numbers belong to $M$.

*Proof.* Otherwise let $m_1<m_2<\cdots<m_{2016}$ be any $2016$ distinct elements from $M$. For $n=m_{2016}$ we have

$$\{s_1,\ldots,s_n\}\cup\{m_1,\ldots,m_{2016}\}\subseteq\{1,2,\ldots,n+2015\},$$

where on the left-hand side we have a disjoint union containing altogether $n+2016$ elements. But the set on the right-hand side has only $n+2015$ elements. This contradiction proves our claim.

Now we work towards proving that the positive integers $b=|M|$ and $N=\max(M)$ are as required. Recall that we have just shown $b\leqslant 2015$.

Let us consider any integer $r\geqslant N$. As in the proof of the above claim, we see that

$$B_r=M\cup\{s_1,\ldots,s_r\}\tag{1}$$

is a subset of $[1,r+2015]\cap\mathbb Z$ with precisely $b+r$ elements. Due to the definitions of $M$ and $N$, we also know $[1,r+1]\cap\mathbb Z\subseteq B_r$. It follows that there is a set $C_r\subseteq\{1,2,\ldots,2014\}$ with $|C_r|=b-1$ and

$$B_r=\bigl([1,r+1]\cap\mathbb Z\bigr)\cup\{r+1+x\mid x\in C_r\}.\tag{2}$$

For any finite set of integers $J$ we denote the sum of its elements by $\sum J$. Now the equations $(1)$ and $(2)$ give rise to two ways of computing $\sum B_r$ and the comparison of both methods leads to

$$\sum M+\sum_{i=1}^{r}s_i=\sum_{i=1}^{r}i+b(r+1)+\sum C_r,$$

or in other words to

$$\sum M+\sum_{i=1}^{r}(a_i-b)=b+\sum C_r.\tag{3}$$

After this preparation, we consider any two integers $m$ and $n$ with $n>m\geqslant N$. Plugging $r=n$ and $r=m$ into $(3)$ and subtracting the estimates that result, we deduce

$$\sum_{i=m+1}^{n}(a_i-b)=\sum C_n-\sum C_m.$$

Since $C_n$ and $C_m$ are subsets of $\{1,2,\ldots,2014\}$ with $|C_n|=|C_m|=b-1$, it is clear that the absolute value of the right-hand side of the above inequality attains its largest possible value if either $C_m=\{1,2,\ldots,b-1\}$ and $C_n=\{2016-b,\ldots,2014\}$, or the other way around. In these two cases we have

$$\left|\sum C_n-\sum C_m\right|=(b-1)(2015-b),$$

so in the general case we find

$$\left|\sum_{i=m+1}^{n}(a_i-b)\right|\leqslant(b-1)(2015-b)\leqslant\left(\frac{(b-1)+(2015-b)}{2}\right)^2=1007^2,$$

as desired.

### Comment

The sets $C_n$ may be visualized by means of the following process: Start with an empty blackboard. For $n\geqslant 1$, the following happens during the $n^{\text{th}}$ step. The number $a_n$ gets written on the blackboard, then all numbers currently on the blackboard are decreased by $1$, and finally all zeros that have arisen get swept away.

It is not hard to see that the numbers present on the blackboard after $n$ steps are distinct and form the set $C_n$. Moreover, it is possible to complete a solution based on this idea.



# <lo-sample/> WW.IMOSHL.2015.C6

Let $S$ be a nonempty set of positive integers. We say that a positive integer $n$ is *clean* if it has a unique representation as a sum of an odd number of distinct elements from $S$. Prove that there exist infinitely many positive integers that are not clean.

<small>

* domain:Comb
* source:U.S.A.
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Define an *odd* (respectively, *even*) *representation* of $n$ to be a representation of $n$ as a sum of an odd (respectively, even) number of distinct elements of $S$. Let $\mathbb Z_{>0}$ denote the set of all positive integers.

Suppose, to the contrary, that there exist only finitely many positive integers that are not clean. Therefore, there exists a positive integer $N$ such that every integer $n>N$ has exactly one odd representation.

Clearly, $S$ is infinite. We now claim the following properties of odd and even representations.

**Property 1.** Any positive integer $n$ has at most one odd and at most one even representation.

*Proof.* We first show that every integer $n$ has at most one even representation. Since $S$ is infinite, there exists $x\in S$ such that $x>\max\{n,N\}$. Then, the number $n+x$ must be clean, and $x$ does not appear in any even representation of $n$. If $n$ has more than one even representation, then we obtain two distinct odd representations of $n+x$ by adding $x$ to the even representations of $n$, which is impossible. Therefore, $n$ can have at most one even representation.

Similarly, there exist two distinct elements $y,z\in S$ such that $y,z>\max\{n,N\}$. If $n$ has more than one odd representation, then we obtain two distinct odd representations of $n+y+z$ by adding $y$ and $z$ to the odd representations of $n$. This is again a contradiction.

**Property 2.** Fix $s\in S$. Suppose that a number $n>N$ has no even representation. Then $n+2as$ has an even representation containing $s$ for all integers $a\geqslant 1$.

*Proof.* It is sufficient to prove the following statement: If $n$ has no even representation without $s$, then $n+2s$ has an even representation containing $s$ (and hence no even representation without $s$ by Property $1$).

Notice that the odd representation of $n+s$ does not contain $s$; otherwise, we have an even representation of $n$ without $s$. Then, adding $s$ to this odd representation of $n+s$, we get that $n+2s$ has an even representation containing $s$, as desired.

**Property 3.** Every sufficiently large integer has an even representation.

*Proof.* Fix any $s\in S$, and let $r$ be an arbitrary element in $\{1,2,\ldots,2s\}$. Then, Property $2$ implies that the set $Z_r=\{r+2as:a\geqslant 0\}$ contains at most one number exceeding $N$ with no even representation. Therefore, $Z_r$ contains finitely many positive integers with no even representation, and so does $\mathbb Z_{>0}=\bigcup_{r=1}^{2s}Z_r$.

In view of Properties $1$ and $3$, we may assume that $N$ is chosen such that every $n>N$ has exactly one odd and exactly one even representation. In particular, each element $s>N$ of $S$ has an even representation.

**Property 4.** For any $s,t\in S$ with $N<s<t$, the even representation of $t$ contains $s$.

*Proof.* Suppose the contrary. Then, $s+t$ has at least two odd representations: one obtained by adding $s$ to the even representation of $t$ and one obtained by adding $t$ to the even representation of $s$. Since the latter does not contain $s$, these two odd representations of $s+t$ are distinct, a contradiction.

Let $s_1<s_2<\cdots$ be all the elements of $S$, and set $\sigma_n=\sum_{i=1}^n s_i$ for each nonnegative integer $n$. Fix an integer $k$ such that $s_k>N$. Then, Property $4$ implies that for every $i>k$ the even representation of $s_i$ contains all the numbers $s_k,s_{k+1},\ldots,s_{i-1}$. Therefore,

$$s_i=s_k+s_{k+1}+\cdots+s_{i-1}+R_i=\sigma_{i-1}-\sigma_{k-1}+R_i,\tag{1}$$

where $R_i$ is a sum of some of $s_1,\ldots,s_{k-1}$. In particular, $0\leqslant R_i\leqslant s_1+\cdots+s_{k-1}=\sigma_{k-1}$.

Let $j_0$ be an integer satisfying $j_0>k$ and $\sigma_{j_0}>2\sigma_{k-1}$. Then (1) shows that, for every $j>j_0$,

$$s_{j+1}\geqslant \sigma_j-\sigma_{k-1}>\sigma_j/2. \tag{2}$$

Next, let $p>j_0$ be an index such that $R_p=\min_{i>j_0}R_i$. Then,

$$s_{p+1}=s_k+s_{k+1}+\cdots+s_p+R_{p+1}=(s_p-R_p)+s_p+R_{p+1}\geqslant 2s_p.$$

Therefore, there is no element of $S$ larger than $s_p$ but smaller than $2s_p$. It follows that the even representation $\tau$ of $2s_p$ does not contain any element larger than $s_p$. On the other hand, inequality (2) yields $2s_p>s_1+\cdots+s_{p-1}$, so $\tau$ must contain a term larger than $s_{p-1}$. Thus, it must contain $s_p$. After removing $s_p$ from $\tau$, we have that $s_p$ has an odd representation not containing $s_p$, which contradicts Property 1 since $s_p$ itself also forms an odd representation of $s_p$.


## Solution-2

We will also use Property 1 from Solution 1.

We first define some terminology and notations used in this solution. Let $\mathbb Z_{\geqslant 0}$ denote the set of all nonnegative integers. All sums mentioned are regarded as sums of distinct elements of $S$. Moreover, a sum is called *even* or *odd* depending on the parity of the number of terms in it. All closed or open intervals refer to sets of all integers inside them, e.g., $[a,b]=\{x\in\mathbb Z:a\leqslant x\leqslant b\}$.

Again, let $s_1<s_2<\cdots$ be all elements of $S$, and denote $\sigma_n=\sum_{i=1}^n s_i$ for each positive integer $n$. Let $O_n$ (respectively, $E_n$) be the set of numbers representable as an odd (respectively, even) sum of elements of $\{s_1,\ldots,s_n\}$. Set $E=\bigcup_{n=1}^{\infty}E_n$ and $O=\bigcup_{n=1}^{\infty}O_n$. We assume that $0\in E_n$ since $0$ is representable as a sum of $0$ terms.

We now proceed to our proof. Assume, to the contrary, that there exist only finitely many positive integers that are not clean and denote the number of non-clean positive integers by $m-1$. Clearly, $S$ is infinite. By Property 1 from Solution 1, every positive integer $n$ has at most one odd and at most one even representation.

*Step 1.* We estimate $s_{n+1}$ and $\sigma_{n+1}$.

*Upper bounds:* Property 1 yields $|O_n|=|E_n|=2^{n-1}$, so $\left|[1,2^{n-1}+m]\setminus O_n\right|\geqslant m$. Hence, there exists a clean integer $x_n\in[1,2^{n-1}+m]\setminus O_n$. The definition of $O_n$ then yields that the odd representation of $x_n$ contains a term larger than $s_n$. Therefore, $s_{n+1}\leqslant x_n\leqslant 2^{n-1}+m$ for every positive integer $n$. Moreover, since $s_1$ is the smallest clean number, we get $\sigma_1=s_1\leqslant m$. Then,

$$\sigma_{n+1}=\sum_{i=2}^{n+1}s_i+s_1\leqslant\sum_{i=2}^{n+1}(2^{i-2}+m)+m=2^n-1+(n+1)m$$

for every positive integer $n$. Notice that this estimate also holds for $n=0$.

*Lower bounds:* Since $O_{n+1}\subseteq[1,\sigma_{n+1}]$, we have $\sigma_{n+1}\geqslant|O_{n+1}|=2^n$ for all positive integers $n$. Then,

$$s_{n+1}=\sigma_{n+1}-\sigma_n\geqslant 2^n-(2^{n-1}-1+nm)=2^{n-1}+1-nm$$

for every positive integer $n$.

Combining the above inequalities, we have

$$2^{n-1}+1-nm\leqslant s_{n+1}\leqslant 2^{n-1}+m\qquad\text{and}\qquad 2^n\leqslant\sigma_{n+1}\leqslant 2^n-1+(n+1)m, \tag{3}$$

for every positive integer $n$.

*Step 2.* We prove Property 3 from Solution 1.

For every integer $x$ and set of integers $Y$, define $x\pm Y=\{x\pm y:y\in Y\}$.

In view of Property 1, we get

$$E_{n+1}=E_n\sqcup(s_{n+1}+O_n)\qquad\text{and}\qquad O_{n+1}=O_n\sqcup(s_{n+1}+E_n),$$

where $\sqcup$ denotes the disjoint union operator. Notice also that $s_{n+2}\geqslant 2^n+1-(n+1)m>2^{n-1}-1+nm\geqslant\sigma_n$ for every sufficiently large $n$. We now claim the following.

**Claim 1.** $(\sigma_n-s_{n+1},s_{n+2}-s_{n+1})\subseteq E_n$ for every sufficiently large $n$.

*Proof.* For sufficiently large $n$, all elements of $(\sigma_n,s_{n+2})$ are clean. Clearly, the elements of $(\sigma_n,s_{n+2})$ can be in neither $O_n$ nor $O\setminus O_{n+1}$. So, $(\sigma_n,s_{n+2})\subseteq O_{n+1}\setminus O_n=s_{n+1}+E_n$, which yields the claim.

Now, Claim $1$ together with inequalities $(3)$ implies that, for all sufficiently large $n$,

$$E\supseteq E_n\supseteq(\sigma_n-s_{n+1},s_{n+2}-s_{n+1})\supseteq(2nm,2^{n-1}-(n+2)m).$$

This easily yields that $\mathbb Z_{\geqslant 0}\setminus E$ is also finite. Since $\mathbb Z_{\geqslant 0}\setminus O$ is also finite, by Property $1$, there exists a positive integer $N$ such that every integer $n>N$ has exactly one even and one odd representation.

**Step 3.** We investigate the structures of $E_n$ and $O_n$.

Suppose that $z\in E_{2n}$. Since $z$ can be represented as an even sum using $\{s_1,s_2,\ldots,s_{2n}\}$, so can its complement $\sigma_{2n}-z$. Thus, we get $E_{2n}=\sigma_{2n}-E_{2n}$. Similarly, we have

$$E_{2n}=\sigma_{2n}-E_{2n},\quad O_{2n}=\sigma_{2n}-O_{2n},\qquad E_{2n+1}=\sigma_{2n+1}-O_{2n+1},\quad O_{2n+1}=\sigma_{2n+1}-E_{2n+1}. \tag{4}$$

**Claim 2.** For every sufficiently large $n$, we have

$$[0,\sigma_n]\supseteq O_n\supseteq(N,\sigma_n-N)\qquad\text{and}\qquad[0,\sigma_n]\supseteq E_n\supseteq(N,\sigma_n-N).$$

*Proof.* Clearly $O_n,E_n\subseteq[0,\sigma_n]$ for every positive integer $n$. We now prove $O_n,E_n\supseteq(N,\sigma_n-N)$. Taking $n$ sufficiently large, we may assume that $s_{n+1}\geqslant 2^{n-1}+1-nm>\frac12(2^{n-1}-1+nm)\geqslant\sigma_n/2$. Therefore, the odd representation of every element of $(N,\sigma_n/2]$ cannot contain a term larger than $s_n$. Thus, $(N,\sigma_n/2]\subseteq O_n$. Similarly, since $s_{n+1}+s_1>\sigma_n/2$, we also have $(N,\sigma_n/2]\subseteq E_n$. Equations $(4)$ then yield that, for sufficiently large $n$, the interval $(N,\sigma_n-N)$ is a subset of both $O_n$ and $E_n$, as desired.

**Step 4.** We obtain a final contradiction.

Notice that $0\in\mathbb Z_{\geqslant 0}\setminus O$ and $1\in\mathbb Z_{\geqslant 0}\setminus E$. Therefore, the sets $\mathbb Z_{\geqslant 0}\setminus O$ and $\mathbb Z_{\geqslant 0}\setminus E$ are nonempty. Denote $o=\max(\mathbb Z_{\geqslant 0}\setminus O)$ and $e=\max(\mathbb Z_{\geqslant 0}\setminus E)$. Observe also that $e,o\leqslant N$.

Taking $k$ sufficiently large, we may assume that $\sigma_{2k}>2N$ and that Claim $2$ holds for all $n\geqslant 2k$. Due to $(4)$ and Claim $2$, we have that $\sigma_{2k}-e$ is the minimal number greater than $N$ which is not in $E_{2k}$, i.e., $\sigma_{2k}-e=s_{2k+1}+s_1$. Similarly,

$$\sigma_{2k}-o=s_{2k+1},\qquad \sigma_{2k+1}-e=s_{2k+2},\qquad\text{and}\qquad \sigma_{2k+1}-o=s_{2k+2}+s_1.$$

Therefore, we have

$$\begin{aligned}
s_1&=(s_{2k+1}+s_1)-s_{2k+1}=(\sigma_{2k}-e)-(\sigma_{2k}-o)=o-e\\
&=(\sigma_{2k+1}-e)-(\sigma_{2k+1}-o)=s_{2k+2}-(s_{2k+2}+s_1)=-s_1,
\end{aligned}$$

which is impossible since $s_1>0$.



# <lo-sample/> WW.IMOSHL.2015.C7

In a company of people some pairs are enemies. A group of people is called *unsociable* if the number of members in the group is odd and at least $3$, and it is possible to arrange all its members around a round table so that every two neighbors are enemies. Given that there are at most $2015$ unsociable groups, prove that it is possible to partition the company into $11$ parts so that no two enemies are in the same part.

<small>

* domain:Comb
* source:Russia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $G=(V,E)$ be a graph where $V$ is the set of people in the company and $E$ is the set of the enemy pairs — the edges of the graph. In this language, partitioning into $11$ disjoint enemy-free subsets means properly coloring the vertices of this graph with $11$ colors.

We will prove the following more general statement.

*Claim.* Let $G$ be a graph with chromatic number $k \geqslant 3$. Then $G$ contains at least $2^{k-1}-k$ unsociable groups.

Recall that the chromatic number of $G$ is the least $k$ such that a proper coloring

$$V=V_1\sqcup\cdots\sqcup V_k \tag{1}$$

exists. In view of $2^{11}-12>2015$, the claim implies the problem statement.

Let $G$ be a graph with chromatic number $k$. We say that a proper coloring $(1)$ of $G$ is *leximinimal*, if the $k$-tuple $(|V_1|,|V_2|,\ldots,|V_k|)$ is lexicographically minimal; in other words, the following conditions are satisfied: the number $n_1=|V_1|$ is minimal; the number $n_2=|V_2|$ is minimal, subject to the previously chosen value of $n_1$; $\ldots$; the number $n_{k-1}=|V_{k-1}|$ is minimal, subject to the previously chosen values of $n_1,\ldots,n_{k-2}$.

The following lemma is the core of the proof.

*Lemma 1.* Suppose that $G=(V,E)$ is a graph with odd chromatic number $k\geqslant 3$, and let $(1)$ be one of its leximinimal colorings. Then $G$ contains an odd cycle which visits all color classes $V_1,V_2,\ldots,V_k$.

*Proof of Lemma 1.* Let us call a cycle *colorful* if it visits all color classes.

Due to the definition of the chromatic number, $V_1$ is nonempty. Choose an arbitrary vertex $v\in V_1$. We construct a colorful odd cycle that has only one vertex in $V_1$, and this vertex is $v$.

We draw a subgraph of $G$ as follows. Place $v$ in the center, and arrange the sets $V_2,V_3,\ldots,V_k$ in counterclockwise circular order around it. For convenience, let $V_{k+1}=V_2$. We will draw arrows to add direction to some edges of $G$, and mark the vertices these arrows point to. First we draw arrows from $v$ to all its neighbors in $V_2$, and mark all those neighbors. If some vertex $u\in V_i$ with $i\in\{2,3,\ldots,k\}$ is already marked, we draw arrows from $u$ to all its neighbors in $V_{i+1}$ which are not marked yet, and we mark all of them. We proceed doing this as long as it is possible. The process of marking is exemplified in Figure 1.

Notice that by the rules of our process, in the final state, marked vertices in $V_i$ cannot have unmarked neighbors in $V_{i+1}$. Moreover, $v$ is connected to all marked vertices by directed paths.

Now move each marked vertex to the next color class in circular order (see an example in Figure 3). In view of the arguments above, the obtained coloring $V_1\sqcup W_2\sqcup\cdots\sqcup W_k$ is proper. Notice that $v$ has a neighbor $w\in W_2$, because otherwise

$$\bigl(V_1\setminus\{v\}\bigr)\sqcup\bigl(W_2\cup\{v\}\bigr)\sqcup W_3\sqcup\cdots\sqcup W_k$$

would be a proper coloring lexicographically smaller than $(1)$. If $w$ was unmarked, i.e., $w$ was an element of $V_2$, then it would be marked at the beginning of the process and thus moved to $V_3$, which did not happen. Therefore, $w$ is marked and $w\in V_k$.

![](WW.IMOSHL.2015.C7A.png)

Figure 1

Figure 2

Since $w$ is marked, there exists a directed path from $v$ to $w$. This path moves through the sets $V_2,\ldots,V_k$ in circular order, so the number of edges in it is divisible by $k-1$ and thus even. Closing this path by the edge $w\to v$, we get a colorful odd cycle, as required.

*Proof of the claim.* Let us choose a leximinimal coloring $(1)$ of $G$. For every set $C\subseteq\{1,2,\ldots,k\}$ such that $|C|$ is odd and greater than $1$, we will provide an odd cycle visiting exactly those color classes whose indices are listed in the set $C$. This property ensures that we have different cycles for different choices of $C$, and it proves the claim because there are $2^{k-1}-k$ choices for the set $C$.

Let $V_C=\bigcup_{c\in C}V_c$, and let $G_C$ be the induced subgraph of $G$ on the vertex set $V_C$. We also have the induced coloring of $V_C$ with $|C|$ colors; this coloring is of course proper. Notice further that the induced coloring is leximinimal: if we had a lexicographically smaller coloring $(W_c)_{c\in C}$ of $G_C$, then these classes, together the original color classes $V_i$ for $i\notin C$, would provide a proper coloring which is lexicographically smaller than $(1)$. Hence Lemma $1$, applied to the subgraph $G_C$ and its leximinimal coloring $(V_c)_{c\in C}$, provides an odd cycle that visits exactly those color classes that are listed in the set $C$.


## Solution-2

We provide a different proof of the claim from the previous solution.

We say that a graph is *critical* if deleting any vertex from the graph decreases the graph’s chromatic number. Obviously every graph contains a critical induced subgraph with the same chromatic number.

*Lemma 2.* Suppose that $G=(V,E)$ is a critical graph with chromatic number $k\geqslant 3$. Then every vertex $v$ of $G$ is contained in at least $2^{k-2}-1$ unsociable groups.

*Proof.* For every set $X\subseteq V$, denote by $n(X)$ the number of neighbors of $v$ in the set $X$.

Since $G$ is critical, there exists a proper coloring of $G\setminus\{v\}$ with $k-1$ colors, so there exists a proper coloring $V=V_1\sqcup V_2\sqcup\cdots\sqcup V_k$ of $G$ such that $V_1=\{v\}$. Among such colorings, take one for which the sequence $(n(V_2),n(V_3),\ldots,n(V_k))$ is lexicographically minimal. Clearly, $n(V_i)>0$ for every $i=2,3,\ldots,k$; otherwise $V_2\sqcup\ldots\sqcup V_{i-1}\sqcup(V_i\cup V_1)\sqcup V_{i+1}\sqcup\ldots V_k$ would be a proper coloring of $G$ with $k-1$ colors.

We claim that for every $C\subseteq\{2,3,\ldots,k\}$ with $|C|\geqslant 2$ being even, $G$ contains an unsociable group so that the set of its members’ colors is precisely $C\cup\{1\}$. Since the number of such sets $C$ is $2^{k-2}-1$, this proves the lemma. Denote the elements of $C$ by $c_1,\ldots,c_{2\ell}$ in increasing order. For brevity, let $U_i=V_{c_i}$. Denote by $N_i$ the set of neighbors of $v$ in $U_i$.

We show that for every $i=1,\ldots,2\ell-1$ and $x\in N_i$, the subgraph induced by $U_i\cup U_{i+1}$ contains a path that connects $x$ with another point in $N_{i+1}$. For the sake of contradiction, suppose that no such path exists. Let $S$ be the set of vertices that lie in the connected component of $x$ in the subgraph induced by $U_i\cup U_{i+1}$, and let $P=U_i\cap S$, and $Q=U_{i+1}\cap S$ (see Figure 3). Since $x$ is separated from $N_{i+1}$, the sets $Q$ and $N_{i+1}$ are disjoint. So, if we re-color $G$ by replacing $U_i$ and $U_{i+1}$ by $(U_i\cup Q)\setminus P$ and $(U_{i+1}\cup P)\setminus Q$, respectively, we obtain a proper coloring such that $n(U_i)=n(V_{c_i})$ is decreased and only $n(U_{i+1})=n(V_{c_{i+1}})$ is increased. That contradicts the lexicographical minimality of $\bigl(n(V_2),n(V_3),\ldots,n(V_k)\bigr)$.

![](WW.IMOSHL.2015.C7B.png)

Figure 3

Next, we build a path through $U_1,U_2,\ldots,U_{2\ell}$ as follows. Let the starting point of the path be an arbitrary vertex $v_1$ in the set $N_1$. For $i\leqslant 2\ell-1$, if the vertex $v_i\in N_i$ is already defined, connect $v_i$ to some vertex in $N_{i+1}$ in the subgraph induced by $U_i\cup U_{i+1}$, and add these edges to the path. Denote the new endpoint of the path by $v_{i+1}$; by the construction we have $v_{i+1}\in N_{i+1}$ again, so the process can be continued. At the end we have a path that starts at $v_1\in N_1$ and ends at some $v_{2\ell}\in N_{2\ell}$. Moreover, all edges in this path connect vertices in neighboring classes: if a vertex of the path lies in $U_i$, then the next vertex lies in $U_{i+1}$ or $U_{i-1}$. Notice that the path is not necessary simple, so take a minimal subpath of it. The minimal subpath is simple and connects the same endpoints $v_1$ and $v_{2\ell}$. The property that every edge steps to a neighboring color class (i.e., from $U_i$ to $U_{i+1}$ or $U_{i-1}$) is preserved. So the resulting path also visits all of $U_1,\ldots,U_{2\ell}$, and its length must be odd. Closing the path with the edges $vv_1$ and $v_{2\ell}v$ we obtain the desired odd cycle (see Figure 4).

![](WW.IMOSHL.2015.C7C.png)

Figure 4

Now we prove the claim by induction on $k\geqslant 3$. The base case $k=3$ holds by applying Lemma 2 to a critical subgraph. For the induction step, let $G_0$ be a critical $k$-chromatic subgraph of $G$, and let $v$ be an arbitrary vertex of $G_0$. By Lemma 2, $G_0$ has at least $2^{k-2}-1$ unsociable groups containing $v$. On the other hand, the graph $G_0\setminus\{v\}$ has chromatic number $k-1$, so it contains at least $2^{k-2}-(k-1)$ unsociable groups by the induction hypothesis. Altogether, this gives $2^{k-2}-1+2^{k-2}-(k-1)=2^{k-1}-k$ distinct unsociable groups in $G_0$ (and thus in $G$).

### Comment 1

The claim we proved is sharp. The complete graph with $k$ vertices has chromatic number $k$ and contains exactly $2^{k-1}-k$ unsociable groups.

### Comment 2

The proof of Lemma $2$ works for odd values of $|C|\geqslant 3$ as well. Hence, the second solution shows the analogous statement that the number of even sized unsociable groups is at least $2^k-1-\binom{k}{2}$.



# <lo-sample/> WW.IMOSHL.2015.G1

Let $ABC$ be an acute triangle with orthocenter $H$. Let $G$ be the point such that the quadrilateral $ABGH$ is a parallelogram. Let $I$ be the point on the line $GH$ such that $AC$ bisects $HI$. Suppose that the line $AC$ intersects the circumcircle of the triangle $GCI$ at $C$ and $J$. Prove that $IJ=AH$.

<small>

* domain:Geom
* source:Australia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since $HG\parallel AB$ and $BG\parallel AH$, we have $BG\perp BC$ and $CH\perp GH$. Therefore, the quadrilateral $BGCH$ is cyclic. Since $H$ is the orthocenter of the triangle $ABC$, we have $\angle HAC=90^\circ-\angle ACB=\angle CBH$. Using that $BGCH$ and $CGJI$ are cyclic quadrilaterals, we get

$$\angle CJI=\angle CGH=\angle CBH=\angle HAC.$$

Let $M$ be the intersection of $AC$ and $GH$, and let $D\ne A$ be the point on the line $AC$ such that $AH=HD$. Then $\angle MJI=\angle HAC=\angle MDH$.

Since $\angle MJI=\angle MDH$, $\angle IMJ=\angle HMD$, and $IM=MH$, the triangles $IMJ$ and $HMD$ are congruent, and thus $IJ=HD=AH$.

![](WW.IMOSHL.2015.G1A.png)

### Comment

Instead of introducing the point $D$, one can complete the solution by using the law of sines in the triangles $IJM$ and $AMH$, yielding

$$\frac{IJ}{IM}=\frac{\sin\angle IMJ}{\sin\angle MJI}=\frac{\sin\angle AMH}{\sin\angle HAM}=\frac{AH}{MH}=\frac{AH}{IM}.$$


## Solution-2

Obtain $\angle CGH=\angle HAC$ as in the previous solution. In the parallelogram $ABGH$ we have $\angle BAH=\angle HGB$. It follows that

$$\angle HMC=\angle BAC=\angle BAH+\angle HAC=\angle HGB+\angle CGH=\angle CGB.$$

So the right triangles $CMH$ and $CGB$ are similar. Also, in the circumcircle of triangle $GCI$ we have similar triangles $MIJ$ and $MCG$. Therefore,

$$\frac{IJ}{CG}=\frac{MI}{MC}=\frac{MH}{MC}=\frac{GB}{GC}=\frac{AH}{CG}.$$

Hence $IJ=AH$.



# <lo-sample/> WW.IMOSHL.2015.G2

Let $ABC$ be a triangle inscribed into a circle $\Omega$ with center $O$. A circle $\Gamma$ with center $A$ meets the side $BC$ at points $D$ and $E$ such that $D$ lies between $B$ and $E$. Moreover, let $F$ and $G$ be the common points of $\Gamma$ and $\Omega$. We assume that $F$ lies on the arc $AB$ of $\Omega$ not containing $C$, and $G$ lies on the arc $AC$ of $\Omega$ not containing $B$. The circumcircles of the triangles $BDF$ and $CEG$ meet the sides $AB$ and $AC$ again at $K$ and $L$, respectively. Suppose that the lines $FK$ and $GL$ are distinct and intersect at $X$. Prove that the points $A$, $X$, and $O$ are collinear.

<small>

* domain:Geom
* source:Greece
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

It suffices to prove that the lines $FK$ and $GL$ are symmetric about $AO$. Now the segments $AF$ and $AG$, being chords of $\Omega$ with the same length, are clearly symmetric with respect to $AO$. Hence it is enough to show

$$\angle KFA=\angle AGL. \tag{1}$$

Let us denote the circumcircles of $BDF$ and $CEG$ by $\omega_B$ and $\omega_C$, respectively. To prove $(1)$, we start from

$$\angle KFA=\angle DFG+\angle GFA-\angle DFK.$$

In view of the circles $\omega_B$, $\Gamma$, and $\Omega$, this may be rewritten as

$$\angle KFA=\angle CEG+\angle GBA-\angle DBK=\angle CEG-\angle CBG.$$

Due to the circles $\omega_C$ and $\Omega$, we obtain $\angle KFA=\angle CLG-\angle CAG=\angle AGL$. Thereby the problem is solved.

![](WW.IMOSHL.2015.G2A.png)

Figure 1


## Solution-2

Again, we denote the circumcircle of $BDKF$ by $\omega_B$. In addition, we set $\alpha=\angle BAC$, $\varphi=\angle ABF$, and $\psi=\angle EDA=\angle AED$ (see Figure $2$). Notice that $AF=AG$ entails $\varphi=\angle GCA$, so all three of $\alpha$, $\varphi$, and $\psi$ respect the “symmetry” between $B$ and $C$ of our configuration. Again, we reduce our task to proving $(1)$.

This time, we start from

$$2\angle KFA=2(\angle DFA-\angle DFK).$$

Since the triangle $AFD$ is isosceles, we have

$$\angle DFA=\angle ADF=\angle EDF-\psi=\angle BFD+\angle EBF-\psi.$$

Moreover, because of the circle $\omega_B$ we have $\angle DFK = \angle CBA$. Altogether, this yields

$$2\angle KFA = \angle DFA + (\angle BFD + \angle EBF - \psi) - 2\angle CBA,$$

which simplifies to

$$2\angle KFA = \angle BFA + \varphi - \psi - \angle CBA.$$

Now the quadrilateral $AFBC$ is cyclic, so this entails $2\angle KFA = \alpha + \varphi - \psi$.

Due to the “symmetry” between $B$ and $C$ alluded to above, this argument also shows that $2\angle AGL = \alpha + \varphi - \psi$. This concludes the proof of (1).

![](WW.IMOSHL.2015.G2B.png)

Figure 2

### Comment 1

As the first solution shows, the assumption that $A$ be the center of $\Gamma$ may be weakened to the following one: The center of $\Gamma$ lies on the line $OA$. The second solution may be modified to yield the same result.

### Comment 2

It might be interesting to remark that $\angle GDK = 90^\circ$. To prove this, let $G'$ denote the point on $\Gamma$ diametrically opposite to $G$. Because of $\angle KDF = \angle KBF = \angle AGF = \angle G'DF$, the points $D$, $K$, and $G'$ are collinear, which leads to the desired result. Notice that due to symmetry we also have $\angle LEF = 90^\circ$.

Moreover, a standard argument shows that the triangles $AGL$ and $BGE$ are similar. By symmetry again, also the triangles $AFK$ and $CDF$ are similar.

There are several ways to derive a solution from these facts. For instance, one may argue that

$$\begin{aligned}
\angle KFA &= \angle BFA - \angle BFK = \angle BFA - \angle EDG' = (180^\circ - \angle AGB) - (180^\circ - \angle G'GE)\\
&= \angle AGE - \angle AGB = \angle BGE = \angle AGL.
\end{aligned}$$

### Comment 3

The original proposal did not contain the point $X$ in the assumption and asked instead to prove that the lines $FK$, $GL$, and $AO$ are concurrent. This differs from the version given above only insofar as it also requires to show that these lines cannot be parallel. The Problem Selection Committee removed this part from the problem intending to make it thus more suitable for the Olympiad.

For the sake of completeness, we would still like to sketch one possibility for proving $FK \nparallel AO$ here. As the points $K$ and $O$ lie in the angular region $\angle FAG$, it suffices to check $\angle KFA + \angle FAO < 180^\circ$. Multiplying by $2$ and making use of the formulae from the second solution, we see that this is equivalent to $(\alpha + \varphi - \psi) + (180^\circ - 2\varphi) < 360^\circ$, which in turn is an easy consequence of $\alpha < 180^\circ$.



# <lo-sample/> WW.IMOSHL.2015.G3

Let $ABC$ be a triangle with $\angle C=90^\circ$, and let $H$ be the foot of the altitude from $C$. A point $D$ is chosen inside the triangle $CBH$ so that $CH$ bisects $AD$. Let $P$ be the intersection point of the lines $BD$ and $CH$. Let $\omega$ be the semicircle with diameter $BD$ that meets the segment $CB$ at an interior point. A line through $P$ is tangent to $\omega$ at $Q$. Prove that the lines $CQ$ and $AD$ meet on $\omega$.

<small>

* domain:Geom
* source:Georgia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $K$ be the projection of $D$ onto $AB$; then $AH=HK$ (see Figure 1). Since $PH\parallel DK$, we have

$$\frac{PD}{PB}=\frac{HK}{HB}=\frac{AH}{HB}. \tag{1}$$

Let $L$ be the projection of $Q$ onto $DB$. Since $PQ$ is tangent to $\omega$ and $\angle DQB=\angle BLQ=90^\circ$, we have $\angle PQD=\angle QBP=\angle DQL$. Therefore, $QD$ and $QB$ are respectively the internal and the external bisectors of $\angle PQL$. By the angle bisector theorem, we obtain

$$\frac{PD}{DL}=\frac{PQ}{QL}=\frac{PB}{BL}. \tag{2}$$

The relations $(1)$ and $(2)$ yield $\dfrac{AH}{HB}=\dfrac{PD}{PB}=\dfrac{DL}{LB}$. So, the spiral similarity $\tau$ centered at $B$ and sending $A$ to $D$ maps $H$ to $L$. Moreover, $\tau$ sends the semicircle with diameter $AB$ passing through $C$ to $\omega$. Due to $CH\perp AB$ and $QL\perp DB$, it follows that $\tau(C)=Q$.

Hence, the triangles $ABD$ and $CBQ$ are similar, so $\angle ADB=\angle CQB$. This means that the lines $AD$ and $CQ$ meet at some point $T$, and this point satisfies $\angle BDT=\angle BQT$. Therefore, $T$ lies on $\omega$, as needed.

![](WW.IMOSHL.2015.G3A.png)

Figure 1

![](WW.IMOSHL.2015.G3B.png)

Figure 2

### Comment 1

Since $\angle BAD=\angle BCQ$, the point $T$ lies also on the circumcircle of the triangle $ABC$.


## Solution-2

Let $\Gamma$ be the circumcircle of $ABC$, and let $AD$ meet $\omega$ at $T$. Then $\angle ATB=\angle ACB=90^\circ$, so $T$ lies on $\Gamma$ as well. As in the previous solution, let $K$ be the projection of $D$ onto $AB$; then $AH=HK$ (see Figure 2).

Our goal now is to prove that the points $C$, $Q$, and $T$ are collinear. Let $CT$ meet $\omega$ again at $Q'$. Then, it suffices to show that $PQ'$ is tangent to $\omega$, or that $\angle PQ'D=\angle Q'BD$.

Since the quadrilateral $BDQ'T$ is cyclic and the triangles $AHC$ and $KHC$ are congruent, we have $\angle Q'BD=\angle Q'TD=\angle CTA=\angle CBA=\angle ACH=\angle HCK$. Hence, the right triangles $CHK$ and $BQ'D$ are similar. This implies that $\dfrac{HK}{CK}=\dfrac{Q'D}{BD}$, and thus $HK\cdot BD=CK\cdot Q'D$.

Notice that $PH\parallel DK$; therefore, we have $\dfrac{PD}{BD}=\dfrac{HK}{BK}$, and so $PD\cdot BK=HK\cdot BD$.

Consequently, $PD\cdot BK=HK\cdot BD=CK\cdot Q'D$, which yields $\dfrac{PD}{Q'D}=\dfrac{CK}{BK}$.

Since $\angle CKA=\angle KAC=\angle BDQ'$, the triangles $CKB$ and $PDQ'$ are similar, so $\angle PQ'D=\angle CBA=\angle Q'BD$, as required.

### Comment 2

There exist several other ways to prove that $PQ'$ is tangent to $\omega$. For instance, one may compute $\dfrac{PD}{PB}$ and $\dfrac{PQ'}{PB}$ in terms of $AH$ and $HB$ to verify that $PQ'^2=PD\cdot PB$, concluding that $PQ'$ is tangent to $\omega$.

Another possible approach is the following. As in Solution 2, we introduce the points $T$ and $Q'$ and mention that the triangles $ABC$ and $DBQ'$ are similar (see Figure 3).

Let $M$ be the midpoint of $AD$, and let $L$ be the projection of $Q'$ onto $AB$. Construct $E$ on the line $AB$ so that $EP$ is parallel to $AD$. Projecting from $P$, we get $(A,B;H,E)=(A,D;M,\infty)=-1$.

Since $\dfrac{EA}{AB}=\dfrac{PD}{DB}$, the point $P$ is the image of $E$ under the similarity transform mapping $ABC$ to $DBQ'$. Therefore, we have $(D,B;L,P)=(A,B;H,E)=-1$, which means that $Q'D$ and $Q'B$ are respectively the internal and the external bisectors of $\angle PQ'L$. This implies that $PQ'$ is tangent to $\omega$, as required.

![](WW.IMOSHL.2015.G3C.png)

Figure 3


## Solution-3

Introduce the points $T$ and $Q'$ as in the previous solution. Note that $T$ lies on the circumcircle of $ABC$. Here we present yet another proof that $PQ'$ is tangent to $\omega$.

Let $\Omega$ be the circle completing the semicircle $\omega$. Construct a point $F$ symmetric to $C$ with respect to $AB$. Let $S\ne T$ be the second intersection point of $FT$ and $\Omega$ (see Figure 4).

![](WW.IMOSHL.2015.G3D.png)

Figure 4

Since $AC=AF$, we have $\angle DKC=\angle HCK=\angle CBA=\angle CTA=\angle DTS=180^\circ-\angle SKD$. Thus, the points $C,K$, and $S$ are collinear. Notice also that $\angle Q'KD=\angle Q'TD=\angle HCK=\angle KFH=180^\circ-\angle DKF$. This implies that the points $F,K$, and $Q'$ are collinear.

Applying Pascal’s theorem to the degenerate hexagon $KQ'Q'TSS$, we get that the tangents to $\Omega$ passing through $Q'$ and $S$ intersect on $CF$. The relation $\angle Q'TD=\angle DTS$ yields that $Q'$ and $S$ are symmetric with respect to $BD$. Therefore, the two tangents also intersect on $BD$. Thus, the two tangents pass through $P$. Hence, $PQ'$ is tangent to $\omega$, as needed.



# <lo-sample/> WW.IMOSHL.2015.G4

Let $ABC$ be an acute triangle, and let $M$ be the midpoint of $AC$. A circle $\omega$ passing through $B$ and $M$ meets the sides $AB$ and $BC$ again at $P$ and $Q$, respectively. Let $T$ be the point such that the quadrilateral $BPTQ$ is a parallelogram. Suppose that $T$ lies on the circumcircle of the triangle $ABC$. Determine all possible values of $BT/BM$.

<small>

* domain:Geom
* source:Russia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$\sqrt{2}$.

</small>

## Solution-1

**Answer:** $\sqrt{2}$.

Let $S$ be the center of the parallelogram $BPTQ$, and let $B'\ne B$ be the point on the ray $BM$ such that $BM=MB'$ (see Figure 1). It follows that $ABCB'$ is a parallelogram. Then, $\angle ABB'=\angle PQM$ and $\angle BB'A=\angle B'BC=\angle MPQ$, and so the triangles $ABB'$ and $MQP$ are similar. It follows that $AM$ and $MS$ are corresponding medians in these triangles. Hence,

$$\angle SMP=\angle B'AM=\angle BCA=\angle BTA. \tag{1}$$

Since $\angle ACT=\angle PBT$ and $\angle TAC=\angle TBC=\angle BTP$, the triangles $TCA$ and $PBT$ are similar. Again, as $TM$ and $PS$ are corresponding medians in these triangles, we have

$$\angle MTA=\angle TPS=\angle BQP=\angle BMP. \tag{2}$$

Now we deal separately with two cases.

*Case 1. $S$ does not lie on $BM$.* Since the configuration is symmetric between $A$ and $C$, we may assume that $S$ and $A$ lie on the same side with respect to the line $BM$.

Applying $(1)$ and $(2)$, we get

$$\angle BMS=\angle BMP-\angle SMP=\angle MTA-\angle BTA=\angle MTB,$$

and so the triangles $BSM$ and $BMT$ are similar. We now have $BM^2=BS\cdot BT=BT^2/2$, so $BT=\sqrt{2}BM$.

*Case 2. $S$ lies on $BM$.* It follows from $(2)$ that $\angle BCA=\angle MTA=\angle BQP=\angle BMP$ (see Figure 2). Thus, $PQ\parallel AC$ and $PM\parallel AT$. Hence, $BS/BM=BP/BA=BM/BT$, so $BT^2=2BM^2$ and $BT=\sqrt{2}BM$.

![](WW.IMOSHL.2015.G4A.png)

Figure 1

![](WW.IMOSHL.2015.G4B.png)

Figure 2

### Comment 1

Here is another way to show that the triangles $BSM$ and $BMT$ are similar. Denote by $\Omega$ the circumcircle of the triangle $ABC$. Let $R$ be the second point of intersection of $\omega$ and $\Omega$, and let $\tau$ be the spiral similarity centered at $R$ mapping $\omega$ to $\Omega$. Then, one may show that $\tau$ maps each point $X$ on $\omega$ to a point $Y$ on $\Omega$ such that $B$, $X$, and $Y$ are collinear (see Figure 3). If we let $K$ and $L$ be the second points of intersection of $BM$ with $\Omega$ and of $BT$ with $\omega$, respectively, then it follows that the triangle $MKT$ is the image of $SML$ under $\tau$. We now obtain $\angle BSM=\angle TMB$, which implies the desired result.

![](WW.IMOSHL.2015.G4C.png)

Figure 3

![](WW.IMOSHL.2015.G4D.png)

Figure 4


## Solution-2

**Answer:** $\sqrt{2}$.

Again, we denote by $\Omega$ the circumcircle of the triangle $ABC$.

Choose the points $X$ and $Y$ on the rays $BA$ and $BC$ respectively, so that $\angle MXB=\angle MBC$ and $\angle BYM=\angle ABM$ (see Figure 4). Then the triangles $BMX$ and $YMB$ are similar. Since $\angle XPM=\angle BQM$, the points $P$ and $Q$ correspond to each other in these triangles. So, if $\overrightarrow{BP}=\mu\cdot\overrightarrow{BX}$, then $\overrightarrow{BQ}=(1-\mu)\cdot\overrightarrow{BY}$. Thus

$$\overrightarrow{BT}=\overrightarrow{BP}+\overrightarrow{BQ}=\overrightarrow{BY}+\mu\cdot(\overrightarrow{BX}-\overrightarrow{BY})=\overrightarrow{BY}+\mu\cdot\overrightarrow{YX},$$

which means that $T$ lies on the line $XY$.

Let $B'\ne B$ be the point on the ray $BM$ such that $BM=MB'$. Then $\angle MB'A=\angle MBC=\angle MXB$ and $\angle CB'M=\angle ABM=\angle BYM$. This means that the triangles $BMX$, $BAB'$, $YMB$, and $B'CB$ are all similar; hence $BA\cdot BX=BM\cdot BB'=BC\cdot BY$. Thus there exists an inversion centered at $B$ which swaps $A$ with $X$, $M$ with $B'$, and $C$ with $Y$. This inversion then swaps $\Omega$ with the line $XY$, and hence it preserves $T$. Therefore, we have $BT^2=BM\cdot BB'=2BM^2$, and $BT=\sqrt{2}BM$.


## Solution-3

**Answer:** $\sqrt{2}$.

We begin with the following lemma.

*Lemma.* Let $ABCT$ be a cyclic quadrilateral. Let $P$ and $Q$ be points on the sides $BA$ and $BC$ respectively, such that $BPTQ$ is a parallelogram. Then $BP\cdot BA+BQ\cdot BC=BT^2$.

*Proof.* Let the circumcircle of the triangle $QTC$ meet the line $BT$ again at $J$ (see Figure 5). The power of $B$ with respect to this circle yields

$$BQ\cdot BC=BJ\cdot BT. \tag{3}$$

We also have $\angle TJQ = 180^\circ-\angle QCT = \angle TAB$ and $\angle QTJ = \angle ABT$, and so the triangles $TJQ$ and $BAT$ are similar. We now have $TJ/TQ = BA/BT$. Therefore,

$$TJ\cdot BT = TQ\cdot BA = BP\cdot BA. \tag{4}$$

Combining $(3)$ and $(4)$ now yields the desired result.

Let $X$ and $Y$ be the midpoints of $BA$ and $BC$ respectively (see Figure $6$). Applying the lemma to the cyclic quadrilaterals $PBQM$ and $ABCT$, we obtain

$$BX\cdot BP + BY\cdot BQ = BM^2$$

and

$$BP\cdot BA + BQ\cdot BC = BT^2.$$

Since $BA=2BX$ and $BC=2BY$, we have $BT^2=2BM^2$, and so $BT=\sqrt{2}BM$.

![](WW.IMOSHL.2015.G4E.png)

Figure 5

![](WW.IMOSHL.2015.G4F.png)

Figure 6

### Comment 2

Here we give another proof of the lemma using Ptolemy’s theorem. We readily have

$$TC\cdot BA + TA\cdot BC = AC\cdot BT.$$

The lemma now follows from

$$\frac{BP}{TC}=\frac{BQ}{TA}=\frac{BT}{AC}=\frac{\sin\angle BCT}{\sin\angle ABC}.$$



# <lo-sample/> WW.IMOSHL.2015.G5

Let $ABC$ be a triangle with $CA\ne CB$. Let $D$, $F$, and $G$ be the midpoints of the sides $AB$, $AC$, and $BC$, respectively. A circle $\Gamma$ passing through $C$ and tangent to $AB$ at $D$ meets the segments $AF$ and $BG$ at $H$ and $I$, respectively. The points $H'$ and $I'$ are symmetric to $H$ and $I$ about $F$ and $G$, respectively. The line $H'I'$ meets $CD$ and $FG$ at $Q$ and $M$, respectively. The line $CM$ meets $\Gamma$ again at $P$. Prove that $CQ=QP$.

<small>

* domain:Geom
* source:El Salvador
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We may assume that $CA>CB$. Observe that $H'$ and $I'$ lie inside the segments $CF$ and $CG$, respectively. Therefore, $M$ lies outside $\triangle ABC$ (see Figure 1).

Due to the powers of points $A$ and $B$ with respect to the circle $\Gamma$, we have

$$CH'\cdot CA=AH\cdot AC=AD^2=BD^2=BI\cdot BC=CI'\cdot CB.$$

Therefore, $CH'\cdot CF=CI'\cdot CG$. Hence, the quadrilateral $H'I'GF$ is cyclic, and so $\angle I'H'C=\angle CGF$.

Let $DF$ and $DG$ meet $\Gamma$ again at $R$ and $S$, respectively. We claim that the points $R$ and $S$ lie on the line $H'I'$.

Observe that $FH'\cdot FA=FH\cdot FC=FR\cdot FD$. Thus, the quadrilateral $ADH'R$ is cyclic, and hence $\angle RH'F=\angle FDA=\angle CGF=\angle I'H'C$. Therefore, the points $R,H'$, and $I'$ are collinear. Similarly, the points $S,H'$, and $I'$ are also collinear, and so all the points $R,H',Q,I',S$, and $M$ are all collinear.

![](WW.IMOSHL.2015.G5A.png)

Figure 1

![](WW.IMOSHL.2015.G5B.png)

Figure 2

Then, $\angle RSD=\angle RDA=\angle DFG$. Hence, the quadrilateral $RSGF$ is cyclic (see Figure 2). Therefore, $MH'\cdot MI'=MF\cdot MG=MR\cdot MS=MP\cdot MC$. Thus, the quadrilateral $CPI'H'$ is also cyclic. Let $\omega$ be its circumcircle.

Notice that $\angle H'CQ=\angle SDC=\angle SRC$ and $\angle QCI'=\angle CDR=\angle CSR$. Hence, $\triangle CH'Q\sim\triangle RCQ$ and $\triangle CI'Q\sim\triangle SCQ$, and therefore $QH'\cdot QR=QC^2=QI'\cdot QS$.

We apply the inversion with center $Q$ and radius $QC$. Observe that the points $R,C$, and $S$ are mapped to $H',C$, and $I'$, respectively. Therefore, the circumcircle $\Gamma$ of $\triangle RCS$ is mapped to the circumcircle $\omega$ of $\triangle H'CI'$. Since $P$ and $C$ belong to both circles and the point $C$ is preserved by the inversion, we have that $P$ is also mapped to itself. We then get $QP^2=QC^2$. Hence, $QP=QC$.

### Comment 1

The problem statement still holds when $\Gamma$ intersects the sides $CA$ and $CB$ outside segments $AF$ and $BG$, respectively.


## Solution-2

Let $X = HI \cap AB$, and let the tangent to $\Gamma$ at $C$ meet $AB$ at $Y$. Let $XC$ meet $\Gamma$ again at $X'$ (see Figure $3$). Projecting from $C$, $X$, and $C$ again, we have $(X,A;D,B)=(X',H;D,I)=(C,I;D,H)=(Y,B;D,A)$. Since $A$ and $B$ are symmetric about $D$, it follows that $X$ and $Y$ are also symmetric about $D$.

Now, Menelaus’ theorem applied to $\triangle ABC$ with the line $HIX$ yields

$$1=\frac{CH}{HA}\cdot\frac{BI}{IC}\cdot\frac{AX}{XB}=\frac{AH'}{H'C}\cdot\frac{CI'}{I'B}\cdot\frac{BY}{YA}.$$

By the converse of Menelaus’ theorem applied to $\triangle ABC$ with points $H',I',Y$, we get that the points $H',I',Y$ are collinear.

![](WW.IMOSHL.2015.G5C.png)

Figure 3

Let $T$ be the midpoint of $CD$, and let $O$ be the center of $\Gamma$. Let $CM$ meet $TY$ at $N$. To avoid confusion, we clean some superfluous details out of the picture (see Figure $4$).

Let $V=MT\cap CY$. Since $MT\parallel YD$ and $DT=TC$, we get $CV=VY$. Then Ceva’s theorem applied to $\triangle CTY$ with the point $M$ yields

$$1=\frac{TQ}{QC}\cdot\frac{CV}{VY}\cdot\frac{YN}{NT}=\frac{TQ}{QC}\cdot\frac{YN}{NT}.$$

Therefore, $\frac{TQ}{QC}=\frac{TN}{NY}$. So, $NQ\parallel CY$, and thus $NQ\perp OC$.

Note that the points $O,N,T$, and $Y$ are collinear. Therefore, $CQ\perp ON$. So, $Q$ is the orthocenter of $\triangle OCN$, and hence $OQ\perp CP$. Thus, $Q$ lies on the perpendicular bisector of $CP$, and therefore $CQ=QP$, as required.

![](WW.IMOSHL.2015.G5D.png)

Figure 4

### Comment 2

The second part of Solution 2 provides a proof of the following more general statement, which does not involve a specific choice of $Q$ on $CD$.

*Let $YC$ and $YD$ be two tangents to a circle $\Gamma$ with center $O$ (see Figure 4). Let $\ell$ be the midline of $\triangle YCD$ parallel to $YD$. Let $Q$ and $M$ be two points on $CD$ and $\ell$, respectively, such that the line $QM$ passes through $Y$. Then $OQ\perp CM$.*



# <lo-sample/> WW.IMOSHL.2015.G6

Let $ABC$ be an acute triangle with $AB>AC$, and let $\Gamma$ be its circumcircle. Let $H$, $M$, and $F$ be the orthocenter of the triangle, the midpoint of $BC$, and the foot of the altitude from $A$, respectively. Let $Q$ and $K$ be the two points on $\Gamma$ that satisfy $\angle AQH=90^\circ$ and $\angle QKH=90^\circ$. Prove that the circumcircles of the triangles $KQH$ and $KFM$ are tangent to each other.

<small>

* domain:Geom
* source:Ukraine
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $A'$ be the point diametrically opposite to $A$ on $\Gamma$. Since $\angle AQA'=90^\circ$ and $\angle AQH=90^\circ$, the points $Q$, $H$, and $A'$ are collinear. Similarly, if $Q'$ denotes the point on $\Gamma$ diametrically opposite to $Q$, then $K$, $H$, and $Q'$ are collinear. Let the line $AHF$ intersect $\Gamma$ again at $E$; it is known that $M$ is the midpoint of the segment $HA'$ and that $F$ is the midpoint of $HE$. Let $J$ be the midpoint of $HQ'$.

Consider any point $T$ such that $TK$ is tangent to the circle $KQH$ at $K$ with $Q$ and $T$ lying on different sides of $KH$ (see Figure 1). Then $\angle HKT=\angle HQK$ and we are to prove that $\angle MKT=\angle CFK$. Thus it remains to show that $\angle HQK=\angle CFK+\angle HKM$. Due to $\angle HQK=90^\circ-\angle Q'HA'$ and $\angle CFK=90^\circ-\angle KFA$, this means the same as $\angle Q'HA'=\angle KFA-\angle HKM$. Now, since the triangles $KHE$ and $AHQ'$ are similar with $F$ and $J$ being the midpoints of corresponding sides, we have $\angle KFA=\angle HJA$, and analogously one may obtain $\angle HKM=\angle JQH$. Thereby our task is reduced to verifying

$$\angle Q'HA'=\angle HJA-\angle JQH.$$

![](WW.IMOSHL.2015.G6A.png)

Figure 1

![](WW.IMOSHL.2015.G6B.png)

Figure 2

To avoid confusion, let us draw a new picture at this moment (see Figure 2). Owing to $\angle Q'HA'=\angle JQH+\angle HJQ$ and $\angle HJA=\angle QJA+\angle HJQ$, we just have to show that $2\angle JQH=\angle QJA$. To this end, it suffices to remark that $AQA'Q'$ is a rectangle and that $J$, being defined to be the midpoint of $HQ'$, has to lie on the mid parallel of $QA'$ and $Q'A$.


## Solution-2

We define the points $A'$ and $E$ and prove that the ray $MH$ passes through $Q$ in the same way as in the first solution. Notice that the points $A'$ and $E$ can play analogous roles to the points $Q$ and $K$, respectively: point $A'$ is the second intersection of the line $MH$ with $\Gamma$, and $E$ is the point on $\Gamma$ with the property $\angle HEA'=90^\circ$ (see Figure 3).

In the circles $KQH$ and $EA'H$, the line segments $HQ$ and $HA'$ are diameters, respectively; so, these circles have a common tangent $t$ at $H$, perpendicular to $MH$. Let $R$ be the radical center of the circles $ABC$, $KQH$ and $EA'H$. Their pairwise radical axes are the lines $QK$, $A'E$ and the line $t$; they all pass through $R$. Let $S$ be the midpoint of $HR$; by $\angle QKH=$

![](WW.IMOSHL.2015.G6C.png)

Figure 3

$\angle HEA' = 90^\circ$, the quadrilateral $HERK$ is cyclic and its circumcenter is $S$; hence we have $SK = SE = SH$. The line $BC$, being the perpendicular bisector of $HE$, passes through $S$.

The circle $HMF$ also is tangent to $t$ at $H$; from the power of $S$ with respect to the circle $HMF$ we have

$$SM \cdot SF = SH^2 = SK^2.$$

So, the power of $S$ with respect to the circles $KQH$ and $KFM$ is $SK^2$. Therefore, the line segment $SK$ is tangent to both circles at $K$.



# <lo-sample/> WW.IMOSHL.2015.G7

Let $ABCD$ be a convex quadrilateral, and let $P$, $Q$, $R$, and $S$ be points on the sides $AB$, $BC$, $CD$, and $DA$, respectively. Let the line segments $PR$ and $QS$ meet at $O$. Suppose that each of the quadrilaterals $APOS$, $BQOP$, $CROQ$, and $DSOR$ has an incircle. Prove that the lines $AC$, $PQ$, and $RS$ are either concurrent or parallel to each other.

<small>

* domain:Geom
* source:Bulgaria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Denote by $\gamma_A$, $\gamma_B$, $\gamma_C$, and $\gamma_D$ the incircles of the quadrilaterals $APOS$, $BQOP$, $CROQ$, and $DSOR$, respectively.

We start with proving that the quadrilateral $ABCD$ also has an incircle which will be referred to as $\Omega$. Denote the points of tangency as in Figure 1. It is well-known that $QQ_1=OO_1$ (if $BC\parallel PR$, this is obvious; otherwise, one may regard the two circles involved as the incircle and an excircle of the triangle formed by the lines $OQ$, $PR$, and $BC$). Similarly, $OO_1=PP_1$. Hence we have $QQ_1=PP_1$. The other equalities of segment lengths marked in Figure 1 can be proved analogously. These equalities, together with $AP_1=AS_1$ and similar ones, yield $AB+CD=AD+BC$, as required.

![](WW.IMOSHL.2015.G7A.png)

Figure 1

Next, let us draw the lines parallel to $QS$ through $P$ and $R$, and also draw the lines parallel to $PR$ through $Q$ and $S$. These lines form a parallelogram; denote its vertices by $A'$, $B'$, $C'$, and $D'$ as shown in Figure 2.

Since the quadrilateral $APOS$ has an incircle, we have $AP-AS=OP-OS=A'S-A'P$. It is well-known that in this case there also exists a circle $\omega_A$ tangent to the four rays $AP$, $AS$, $A'P$, and $A'S$. It is worth mentioning here that in case when, say, the lines $AB$ and $A'B'$ coincide, the circle $\omega_A$ is just tangent to $AB$ at $P$. We introduce the circles $\omega_B$, $\omega_C$, and $\omega_D$ in a similar manner.

Assume that the radii of the circles $\omega_A$ and $\omega_C$ are different. Let $X$ be the center of the homothety having a positive scale factor and mapping $\omega_A$ to $\omega_C$.

Now, Monge’s theorem applied to the circles $\omega_A$, $\Omega$, and $\omega_C$ shows that the points $A$, $C$, and $X$ are collinear. Applying the same theorem to the circles $\omega_A$, $\omega_B$, and $\omega_C$, we see that the points $P$, $Q$, and $X$ are also collinear. Similarly, the points $R$, $S$, and $X$ are collinear, as required.

If the radii of $\omega_A$ and $\omega_C$ are equal but these circles do not coincide, then the degenerate version of the same theorem yields that the three lines $AC$, $PQ$, and $RS$ are parallel to the line of centers of $\omega_A$ and $\omega_C$.

Finally, we need to say a few words about the case when $\omega_A$ and $\omega_C$ coincide (and thus they also coincide with $\Omega$, $\omega_B$, and $\omega_D$). It may be regarded as the limit case in the following manner.

![](WW.IMOSHL.2015.G7B.png)

Figure 2

Let us fix the positions of $A$, $P$, $O$, and $S$ (thus we also fix the circles $\omega_A$, $\gamma_A$, $\gamma_B$, and $\gamma_D$). Now we vary the circle $\gamma_C$ inscribed into $\angle QOR$; for each of its positions, one may reconstruct the lines $BC$ and $CD$ as the external common tangents to $\gamma_B$, $\gamma_C$ and $\gamma_C$, $\gamma_D$ different from $PR$ and $QS$, respectively. After such variation, the circle $\Omega$ changes, so the result obtained above may be applied.


## Solution-2

Applying Menelaus’ theorem to $\triangle ABC$ with the line $PQ$ and to $\triangle ACD$ with the line $RS$, we see that the line $AC$ meets $PQ$ and $RS$ at the same point (possibly at infinity) if and only if

$$\frac{AP}{PB}\cdot\frac{BQ}{QC}\cdot\frac{CR}{RD}\cdot\frac{DS}{SA}=1. \tag{1}$$

So, it suffices to prove $(1)$.

We start with the following result.

**Lemma 1.** Let $EFGH$ be a circumscribed quadrilateral, and let $M$ be its incenter. Then

$$\frac{EF\cdot FG}{GH\cdot HE}=\frac{FM^2}{HM^2}.$$

*Proof.* Notice that $\angle EMH+\angle GMF=\angle FME+\angle HMG=180^\circ$, $\angle FGM=\angle MGH$, and $\angle HEM=\angle MEF$ (see Figure 3). By the law of sines, we get

$$\frac{EF}{FM}\cdot\frac{FG}{FM}=\frac{\sin\angle FME\cdot\sin\angle GMF}{\sin\angle MEF\cdot\sin\angle FGM}=\frac{\sin\angle HMG\cdot\sin\angle EMH}{\sin\angle MGH\cdot\sin\angle HEM}=\frac{GH}{HM}\cdot\frac{HE}{HM}.$$

![](WW.IMOSHL.2015.G7C.png)

Figure 3

![](WW.IMOSHL.2015.G7D.png)

Figure 4

We denote by $I$, $J$, $K$, and $L$ the incenters of the quadrilaterals $APOS$, $BQOP$, $CROQ$, and $DSOR$, respectively. Applying Lemma 1 to these four quadrilaterals we get

$$\frac{AP\cdot PO}{OS\cdot SA}\cdot\frac{BQ\cdot QO}{OP\cdot PB}\cdot\frac{CR\cdot RO}{OQ\cdot QC}\cdot\frac{DS\cdot SO}{OR\cdot RD}=\frac{PI^2}{SI^2}\cdot\frac{QJ^2}{PJ^2}\cdot\frac{RK^2}{QK^2}\cdot\frac{SL^2}{RL^2},$$

which reduces to

$$\frac{AP}{PB}\cdot\frac{BQ}{QC}\cdot\frac{CR}{RD}\cdot\frac{DS}{SA}=\frac{PI^2}{PJ^2}\cdot\frac{QJ^2}{QK^2}\cdot\frac{RK^2}{RL^2}\cdot\frac{SL^2}{SI^2}.\tag{2}$$

Next, we have $\angle IPJ=\angle JOI=90^\circ$, and the line $OP$ separates $I$ and $J$ (see Figure 4). This means that the quadrilateral $IPJO$ is cyclic. Similarly, we get that the quadrilateral $JQKO$ is cyclic with $\angle JQK=90^\circ$. Thus, $\angle QKJ=\angle QOJ=\angle JOP=\angle JIP$. Hence, the right triangles $IPJ$ and $KQJ$ are similar. Therefore, $\dfrac{PI}{PJ}=\dfrac{QK}{QJ}$. Likewise, we obtain $\dfrac{RK}{RL}=\dfrac{SI}{SL}$. These two equations together with $(2)$ yield $(1)$.

### Comment

Instead of using the sine law, one may prove Lemma 1 by the following approach.

![](WW.IMOSHL.2015.G7E.png)

Figure 5

Let $N$ be the point such that $\triangle NHG\sim\triangle MEF$ and such that $N$ and $M$ lie on different sides of the line $GH$, as shown in Figure 5. Then $\angle GNH+\angle HMG=\angle FME+\angle HMG=180^\circ$. So, the quadrilateral $GNHM$ is cyclic. Thus, $\angle MNH = \angle MGH = \angle FGM$ and $\angle HMN = \angle HGN = \angle EFM = \angle MFG$. Hence, $\triangle HMN \sim \triangle MFG$. Therefore, $\frac{HM}{HG} = \frac{HM}{HN} \cdot \frac{HN}{HG} = \frac{MF}{MG} \cdot \frac{EM}{EF}$. Similarly, we obtain $\frac{HM}{HE} = \frac{MF}{ME} \cdot \frac{GM}{GF}$. By multiplying these two equations, we complete the proof.


## Solution-3

We present another approach for showing $(1)$ from Solution 2.

*Lemma 2.* Let $EFGH$ and $E'F'G'H'$ be circumscribed quadrilaterals such that $\angle E + \angle E' = \angle F + \angle F' = \angle G + \angle G' = \angle H + \angle H' = 180^\circ$. Then

$$\frac{EF \cdot GH}{FG \cdot HE} = \frac{E'F' \cdot G'H'}{F'G' \cdot H'E'}.$$

*Proof.* Let $M$ and $M'$ be the incenters of $EFGH$ and $E'F'G'H'$, respectively. We use the notation $[XYZ]$ for the area of a triangle $XYZ$.

Taking into account the relation $\angle FME + \angle F'M'E' = 180^\circ$ together with the analogous ones, we get

$$\begin{aligned}
\frac{EF \cdot GH}{FG \cdot HE}
&= \frac{[MEF] \cdot [MGH]}{[MFG] \cdot [MHE]}
= \frac{ME \cdot MF \cdot \sin \angle FME \cdot MG \cdot MH \cdot \sin \angle HMG}{MF \cdot MG \cdot \sin \angle GMF \cdot MH \cdot ME \cdot \sin \angle EMH}\\
&= \frac{M'E' \cdot M'F' \cdot \sin \angle F'M'E' \cdot M'G' \cdot M'H' \cdot \sin \angle H'M'G'}{M'F' \cdot M'G' \cdot \sin \angle G'M'F' \cdot M'H' \cdot M'E' \cdot \sin \angle E'M'H'}
= \frac{E'F' \cdot G'H'}{F'G' \cdot H'E'}.
\end{aligned}$$

![](WW.IMOSHL.2015.G7F.png)

Figure 6

Denote by $h$ the homothety centered at $O$ that maps the incircle of $CROQ$ to the incircle of $APOS$. Let $Q' = h(Q)$, $C' = h(C)$, $R' = h(R)$, $O' = O$, $S' = S$, $A' = A$, and $P' = P$. Furthermore, define $B' = A'P' \cap C'Q'$ and $D' = A'S' \cap C'R'$ as shown in Figure 6. Then

$$\frac{AP \cdot OS}{PO \cdot SA} = \frac{A'P' \cdot O'S'}{P'O' \cdot S'A'}$$

holds trivially. We also have

$$\frac{CR \cdot OQ}{RO \cdot QC} = \frac{C'R' \cdot O'Q'}{R'O' \cdot Q'C'}$$

by the similarity of the quadrilaterals $CROQ$ and $C'R'O'Q'$.

Next, consider the circumscribed quadrilaterals $BQOP$ and $B'Q'O'P'$ whose incenters lie on different sides of the quadrilaterals’ shared side line $OP=O'P'$. Observe that $BQ\parallel B'Q'$ and that $B'$ and $Q'$ lie on the lines $BP$ and $QO$, respectively. It is now easy to see that the two quadrilaterals satisfy the hypotheses of Lemma $2$. Thus, we deduce

$$\frac{BQ\cdot OP}{QO\cdot PB}=\frac{B'Q'\cdot O'P'}{Q'O'\cdot P'B'}.$$

Similarly, we get

$$\frac{DS\cdot OR}{SO\cdot RD}=\frac{D'S'\cdot O'R'}{S'O'\cdot R'D'}.$$

Multiplying these four equations, we obtain

$$\frac{AP}{PB}\cdot\frac{BQ}{QC}\cdot\frac{CR}{RD}\cdot\frac{DS}{SA}=\frac{A'P'}{P'B'}\cdot\frac{B'Q'}{Q'C'}\cdot\frac{C'R'}{R'D'}\cdot\frac{D'S'}{S'A'}.\tag{3}$$

Finally, we apply Brianchon’s theorem to the circumscribed hexagon $A'P'R'C'Q'S'$ and deduce that the lines $A'C'$, $P'Q'$, and $R'S'$ are either concurrent or parallel to each other. So, by Menelaus’ theorem, we obtain

$$\frac{A'P'}{P'B'}\cdot\frac{B'Q'}{Q'C'}\cdot\frac{C'R'}{R'D'}\cdot\frac{D'S'}{S'A'}=1.$$

This equation together with $(3)$ yield $(1)$.



# <lo-sample/> WW.IMOSHL.2015.G8

A *triangulation* of a convex polygon $\Pi$ is a partitioning of $\Pi$ into triangles by diagonals having no common points other than the vertices of the polygon. We say that a triangulation is a *Thaiangulation* if all triangles in it have the same area.

Prove that any two different Thaiangulations of a convex polygon $\Pi$ differ by exactly two triangles. (In other words, prove that it is possible to replace one pair of triangles in the first Thaiangulation with a different pair of triangles so as to obtain the second Thaiangulation.)

<small>

* domain:Geom
* source:Bulgaria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We denote by $[S]$ the area of a polygon $S$.

Recall that each triangulation of a convex $n$-gon has exactly $n-2$ triangles. This means that all triangles in any two Thaiangulations of a convex polygon $\Pi$ have the same area.

Let $\mathcal{T}$ be a triangulation of a convex polygon $\Pi$. If four vertices $A$, $B$, $C$, and $D$ of $\Pi$ form a parallelogram, and $\mathcal{T}$ contains two triangles whose union is this parallelogram, then we say that $\mathcal{T}$ *contains* parallelogram $ABCD$. Notice here that if two Thaiangulations $\mathcal{T}_1$ and $\mathcal{T}_2$ of $\Pi$ differ by two triangles, then the union of these triangles is a quadrilateral each of whose diagonals bisects its area, i.e., a parallelogram.

We start with proving two properties of triangulations.

*Lemma 1.* A triangulation of a convex polygon $\Pi$ cannot contain two parallelograms.

*Proof.* Arguing indirectly, assume that $P_1$ and $P_2$ are two parallelograms contained in some triangulation $\mathcal{T}$. If they have a common triangle in $\mathcal{T}$, then we may assume that $P_1$ consists of triangles $ABC$ and $ADC$ of $\mathcal{T}$, while $P_2$ consists of triangles $ADC$ and $CDE$ (see Figure 1). But then $BC\parallel AD\parallel CE$, so the three vertices $B$, $C$, and $E$ of $\Pi$ are collinear, which is absurd.

Assume now that $P_1$ and $P_2$ contain no common triangle. Let $P_1=ABCD$. The sides $AB$, $BC$, $CD$, and $DA$ partition $\Pi$ into several parts, and $P_2$ is contained in one of them; we may assume that this part is cut off from $P_1$ by $AD$. Then one may label the vertices of $P_2$ by $X$, $Y$, $Z$, and $T$ so that the polygon $ABCDXYZT$ is convex (see Figure 2; it may happen that $D=X$ and/or $T=A$, but still this polygon has at least six vertices). But the sum of the external angles of this polygon at $B$, $C$, $Y$, and $Z$ is already $360^\circ$, which is impossible. A final contradiction.

![](WW.IMOSHL.2015.G8A.png)

Figure 1

![](WW.IMOSHL.2015.G8B.png)

Figure 2

![](WW.IMOSHL.2015.G8C.png)

Figure 3

*Lemma 2.* Every triangle in a Thaiangulation $\mathcal{T}$ of $\Pi$ contains a side of $\Pi$.

*Proof.* Let $ABC$ be a triangle in $\mathcal{T}$. Apply an affine transform such that $ABC$ maps to an equilateral triangle; let $A'B'C'$ be the image of this triangle, and $\Pi'$ be the image of $\Pi$. Clearly, $\mathcal{T}$ maps into a Thaiangulation $\mathcal{T}'$ of $\Pi'$.

Assume that none of the sides of $\triangle A'B'C'$ is a side of $\Pi'$. Then $\mathcal{T}'$ contains some other triangles with these sides, say, $A'B'Z$, $C'A'Y$, and $B'C'X$; notice that $A'ZB'XC'Y$ is a convex hexagon (see Figure 3). The sum of its external angles at $X$, $Y$, and $Z$ is less than $360^\circ$. So one of these angles (say, at $Z$) is less than $120^\circ$, hence $\angle A'ZB'>60^\circ$. Then $Z$ lies on a circular arc subtended by $A'B'$ and having angular measure less than $240^\circ$; consequently, the altitude $ZH$ of $\triangle A'B'Z$ is less than $\sqrt{3}\,A'B'/2$. Thus $[A'B'Z]<[A'B'C']$, and $\mathcal{T}'$ is not a Thaiangulation. A contradiction.

Now we pass to the solution. We say that a triangle in a triangulation of $\Pi$ is an *ear* if it contains two sides of $\Pi$. Note that each triangulation of a polygon contains some ear.

Arguing indirectly, we choose a convex polygon $\Pi$ with the least possible number of sides such that some two Thaiangulations $\mathcal{T}_1$ and $\mathcal{T}_2$ of $\Pi$ violate the problem statement (thus $\Pi$ has at least five sides). Consider now any ear $ABC$ in $\mathcal{T}_1$, with $AC$ being a diagonal of $\Pi$. If $\mathcal{T}_2$ also contains $\triangle ABC$, then one may cut $\triangle ABC$ off from $\Pi$, getting a polygon with a smaller number of sides which also violates the problem statement. This is impossible; thus $\mathcal{T}_2$ does not contain $\triangle ABC$.

Next, $\mathcal{T}_1$ contains also another triangle with side $AC$, say $\triangle ACD$. By Lemma $2$, this triangle contains a side of $\Pi$, so $D$ is adjacent to either $A$ or $C$ on the boundary of $\Pi$. We may assume that $D$ is adjacent to $C$.

Assume that $\mathcal{T}_2$ does not contain the triangle $BCD$. Then it contains two different triangles $BCX$ and $CDY$ (possibly, with $X=Y$); since these triangles have no common interior points, the polygon $ABCDYX$ is convex (see Figure $4$). But, since $[ABC]=[BCX]=[ACD]=[CDY]$, we get $AX\parallel BC$ and $AY\parallel CD$ which is impossible. Thus $\mathcal{T}_2$ contains $\triangle BCD$.

Therefore, $[ABD]=[ABC]+[ACD]-[BCD]=[ABC]$, and $ABCD$ is a parallelogram contained in $\mathcal{T}_1$. Let $\mathcal{T}'$ be the Thaiangulation of $\Pi$ obtained from $\mathcal{T}_1$ by replacing the diagonal $AC$ with $BD$; then $\mathcal{T}'$ is distinct from $\mathcal{T}_2$ (otherwise $\mathcal{T}_1$ and $\mathcal{T}_2$ would differ by two triangles). Moreover, $\mathcal{T}'$ shares a common ear $BCD$ with $\mathcal{T}_2$. As above, cutting this ear away we obtain that $\mathcal{T}_2$ and $\mathcal{T}'$ differ by two triangles forming a parallelogram different from $ABCD$. Thus $\mathcal{T}'$ contains two parallelograms, which contradicts Lemma $1$.

![](WW.IMOSHL.2015.G8D.png)

Figure 4

![](WW.IMOSHL.2015.G8E.png)

Figure 5

### Comment 1

Lemma $2$ is equivalent to the well-known Erdős–Debrunner inequality stating that for any triangle $PQR$ and any points $A$, $B$, $C$ lying on the sides $QR$, $RP$, and $PQ$, respectively, we have

$$[ABC]\geqslant \min\{[ABR],[BCP],[CAQ]\}. \tag{1}$$

To derive this inequality from Lemma $2$, one may assume that $(1)$ does not hold, and choose some points $X$, $Y$, and $Z$ inside the triangles $BCP$, $CAQ$, and $ABR$, respectively, so that $[ABC]=[ABZ]=[BCX]=[CAY]$. Then a convex hexagon $AZBXCY$ has a Thaiangulation containing $\triangle ABC$, which contradicts Lemma $2$.

Conversely, assume that a Thaiangulation $\mathcal{T}$ of $\Pi$ contains a triangle $ABC$ none of whose sides is a side of $\Pi$, and let $ABZ$, $AYC$, and $XBC$ be other triangles in $\mathcal{T}$ containing the corresponding sides. Then $AZBXCY$ is a convex hexagon.

Consider the lines through $A$, $B$, and $C$ parallel to $YZ$, $ZX$, and $XY$, respectively. They form a triangle $X'Y'Z'$ similar to $\triangle XYZ$ (see Figure $5$). By $(1)$ we have

$$[ABC]\geqslant \min\{[ABZ'],[BCX'],[CAY']\}>\min\{[ABZ],[BCX],[CAY]\},$$

so $\mathcal{T}$ is not a Thaiangulation.


## Solution-2

We will make use of the preliminary observations from Solution 1, together with Lemma 1.

Arguing indirectly, we choose a convex polygon $\Pi$ with the least possible number of sides such that some two Thaiangulations $\mathcal T_1$ and $\mathcal T_2$ of $\Pi$ violate the statement (thus $\Pi$ has at least five sides). Assume that $\mathcal T_1$ and $\mathcal T_2$ share a diagonal $d$ splitting $\Pi$ into two smaller polygons $\Pi_1$ and $\Pi_2$. Since the problem statement holds for any of them, the induced Thaiangulations of each of $\Pi_i$ differ by two triangles forming a parallelogram (the Thaiangulations induced on $\Pi_i$ by $\mathcal T_1$ and $\mathcal T_2$ may not coincide, otherwise $\mathcal T_1$ and $\mathcal T_2$ would differ by at most two triangles). But both these parallelograms are contained in $\mathcal T_1$; this contradicts Lemma 1. Therefore, $\mathcal T_1$ and $\mathcal T_2$ share no diagonal. Hence they also share no triangle.

We consider two cases.

*Case 1.* Assume that some vertex $B$ of $\Pi$ is an endpoint of some diagonal in $\mathcal T_1$, as well as an endpoint of some diagonal in $\mathcal T_2$.

Let $A$ and $C$ be the vertices of $\Pi$ adjacent to $B$. Then $\mathcal T_1$ contains some triangles $ABX$ and $BCY$, while $\mathcal T_2$ contains some triangles $ABX'$ and $BCY'$. Here, some of the points $X$, $X'$, $Y$, and $Y'$ may coincide; however, in view of our assumption together with the fact that $\mathcal T_1$ and $\mathcal T_2$ share no triangle, all four triangles $ABX$, $BCY$, $ABX'$, and $BCY'$ are distinct.

Since $[ABX]=[BCY]=[ABX']=[BCY']$, we have $XX'\parallel AB$ and $YY'\parallel BC$. Now, if $X=Y$, then $X'$ and $Y'$ lie on different lines passing through $X$ and are distinct from that point, so that $X'\ne Y'$. In this case, we may switch the two Thaiangulations. So, hereafter we assume that $X\ne Y$.

In the convex pentagon $ABCYX$ we have either $\angle BAX+\angle AXY>180^\circ$ or $\angle XYC+\angle YCB>180^\circ$ (or both); due to the symmetry, we may assume that the first inequality holds. Let $r$ be the ray emerging from $X$ and co-directed with $\overrightarrow{AB}$; our inequality shows that $r$ points to the interior of the pentagon (and thus to the interior of $\Pi$). Therefore, the ray opposite to $r$ points outside $\Pi$, so $X'$ lies on $r$; moreover, $X'$ lies on the “arc” $CY$ of $\Pi$ not containing $X$. So the segments $XX'$ and $YB$ intersect (see Figure 6).

Let $O$ be the intersection point of the rays $r$ and $BC$. Since the triangles $ABX'$ and $BCY'$ have no common interior points, $Y'$ must lie on the “arc” $CX'$ which is situated inside the triangle $XBO$. Therefore, the line $YY'$ meets two sides of $\triangle XBO$, none of which may be $XB$ (otherwise the diagonals $XB$ and $YY'$ would share a common point). Thus $YY'$ intersects $BO$, which contradicts $YY'\parallel BC$.

![](WW.IMOSHL.2015.G8F.png)

Figure 6

*Case 2.* In the remaining case, each vertex of $\Pi$ is an endpoint of a diagonal in at most one of $\mathcal T_1$ and $\mathcal T_2$. On the other hand, a triangulation cannot contain two consecutive vertices with no diagonals from each. Therefore, the vertices of $\Pi$ alternatingly emerge diagonals in $\mathcal T_1$ and in $\mathcal T_2$. In particular, $\Pi$ has an even number of sides.

Next, we may choose five consecutive vertices $A$, $B$, $C$, $D$, and $E$ of $\Pi$ in such a way that

$$\angle ABC+\angle BCD>180^\circ \quad \text{and} \quad \angle BCD+\angle CDE>180^\circ. \tag{2}$$

In order to do this, it suffices to choose three consecutive vertices $B$, $C$, and $D$ of $\Pi$ such that the sum of their external angles is at most $180^\circ$. This is possible, since $\Pi$ has at least six sides.

![](WW.IMOSHL.2015.G8G.png)

Figure 7

We may assume that $\mathcal{T}_1$ has no diagonals from $B$ and $D$ (and thus contains the triangles $ABC$ and $CDE$), while $\mathcal{T}_2$ has no diagonals from $A$, $C$, and $E$ (and thus contains the triangle $BCD$). Now, since $[ABC]=[BCD]=[CDE]$, we have $AD\parallel BC$ and $BE\parallel CD$ (see Figure 7). By (2) this yields that $AD>BC$ and $BE>CD$. Let $X=AC\cap BD$ and $Y=CE\cap BD$; then the inequalities above imply that $AX>CX$ and $EY>CY$.

Finally, $\mathcal{T}_2$ must also contain some triangle $BDZ$ with $Z\neq C$; then the ray $CZ$ lies in the angle $ACE$. Since $[BCD]=[BDZ]$, the diagonal $BD$ bisects $CZ$. Together with the inequalities above, this yields that $Z$ lies inside the triangle $ACE$ (but $Z$ is distinct from $A$ and $E$), which is impossible. The final contradiction.

### Comment 2

Case 2 may also be accomplished with the use of Lemma 2. Indeed, since each triangulation of an $n$-gon contains $n-2$ triangles neither of which may contain three sides of $\Pi$, Lemma 2 yields that each Thaiangulation contains exactly two ears. But each vertex of $\Pi$ is a vertex of an ear either in $\mathcal{T}_1$ or in $\mathcal{T}_2$, so $\Pi$ cannot have more than four vertices.



# <lo-sample/> WW.IMOSHL.2015.N1

Determine all positive integers $M$ for which the sequence $a_0,a_1,a_2,\ldots$, defined by $a_0=\frac{2M+1}{2}$ and $a_{k+1}=a_k\lfloor a_k\rfloor$ for $k=0,1,2,\ldots$, contains at least one integer term.

<small>

* domain:NT
* source:Luxembourg
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All integers $M\geqslant 2$.

</small>

## Solution-1

**Answer:** All integers $M\geqslant 2$.

Define $b_k=2a_k$ for all $k\geqslant 0$. Then

$$b_{k+1}=2a_{k+1}=2a_k\lfloor a_k\rfloor=b_k\left\lfloor\frac{b_k}{2}\right\rfloor.$$

Since $b_0$ is an integer, it follows that $b_k$ is an integer for all $k\geqslant 0$.

Suppose that the sequence $a_0,a_1,a_2,\ldots$ does not contain any integer term. Then $b_k$ must be an odd integer for all $k\geqslant 0$, so that

$$b_{k+1}=b_k\left\lfloor\frac{b_k}{2}\right\rfloor=\frac{b_k(b_k-1)}{2}.\tag{1}$$

Hence

$$b_{k+1}-3=\frac{b_k(b_k-1)}{2}-3=\frac{(b_k-3)(b_k+2)}{2}\tag{2}$$

for all $k\geqslant 0$.

Suppose that $b_0-3>0$. Then equation $(2)$ yields $b_k-3>0$ for all $k\geqslant 0$. For each $k\geqslant 0$, define $c_k$ to be the highest power of $2$ that divides $b_k-3$. Since $b_k-3$ is even for all $k\geqslant 0$, the number $c_k$ is positive for every $k\geqslant 0$.

Note that $b_k+2$ is an odd integer. Therefore, from equation $(2)$, we have that $c_{k+1}=c_k-1$. Thus, the sequence $c_0,c_1,c_2,\ldots$ of positive integers is strictly decreasing, a contradiction. So, $b_0-3\leqslant 0$, which implies $M=1$.

For $M=1$, we can check that the sequence is constant with $a_k=\frac{3}{2}$ for all $k\geqslant 0$. Therefore, the answer is $M\geqslant 2$.


## Solution-2

**Answer:** All integers $M\geqslant 2$.

We provide an alternative way to show $M=1$ once equation $(1)$ has been reached. We claim that $b_k\equiv 3\pmod{2^m}$ for all $k\geqslant 0$ and $m\geqslant 1$. If this is true, then we would have $b_k=3$ for all $k\geqslant 0$ and hence $M=1$.

To establish our claim, we proceed by induction on $m$. The base case $b_k\equiv 3\pmod{2}$ is true for all $k\geqslant 0$ since $b_k$ is odd. Now suppose that $b_k\equiv 3\pmod{2^m}$ for all $k\geqslant 0$. Hence $b_k=2^m d_k+3$ for some integer $d_k$. We have

$$3\equiv b_{k+1}\equiv (2^m d_k+3)(2^{m-1}d_k+1)\equiv 3\cdot 2^{m-1}d_k+3\pmod{2^m},$$

so that $d_k$ must be even. This implies that $b_k\equiv 3\pmod{2^{m+1}}$, as required.

### Comment

The reason the number $3$ which appears in both solutions is important, is that it is a nontrivial fixed point of the recurrence relation for $b_k$.



# <lo-sample/> WW.IMOSHL.2015.N2

Let $a$ and $b$ be positive integers such that $a!b!$ is a multiple of $a!+b!$. Prove that $3a\geqslant 2b+2$.

<small>

* domain:NT
* source:United Kingdom
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

If $a>b$, we immediately get $3a\geqslant 2b+2$. In the case $a=b$, the required inequality is equivalent to $a\geqslant 2$, which can be checked easily since $(a,b)=(1,1)$ does not satisfy $a!+b!\mid a!b!$. We now assume $a<b$ and denote $c=b-a$. The required inequality becomes $a\geqslant 2c+2$.

Suppose, to the contrary, that $a\leqslant 2c+1$. Define $M=\frac{b!}{a!}=(a+1)(a+2)\cdots(a+c)$. Since $a!+b!\mid a!b!$ implies $1+M\mid a!M$, we obtain $1+M\mid a!$. Note that we must have $c<a$; otherwise $1+M>a!$, which is impossible. We observe that $c!\mid M$ since $M$ is a product of $c$ consecutive integers. Thus $\gcd(1+M,c!)=1$, which implies

$$1+M\mid \frac{a!}{c!}=(c+1)(c+2)\cdots a. \tag{1}$$

If $a\leqslant 2c$, then $\frac{a!}{c!}$ is a product of $a-c\leqslant c$ integers not exceeding $a$ whereas $M$ is a product of $c$ integers exceeding $a$. Therefore, $1+M>\frac{a!}{c!}$, which is a contradiction.

It remains to exclude the case $a=2c+1$. Since $a+1=2(c+1)$, we have $c+1\mid M$. Hence, we can deduce from $(1)$ that $1+M\mid (c+2)(c+3)\cdots a$. Now $(c+2)(c+3)\cdots a$ is a product of $a-c-1=c$ integers not exceeding $a$; thus it is smaller than $1+M$. Again, we arrive at a contradiction.

### Comment 1

One may derive a weaker version of $(1)$ and finish the problem as follows. After assuming $a\leqslant 2c+1$, we have $\lfloor\frac{a}{2}\rfloor\leqslant c$, so $\lfloor\frac{a}{2}\rfloor!\mid M$. Therefore,

$$1+M\mid \left(\left\lfloor\frac{a}{2}\right\rfloor+1\right)\left(\left\lfloor\frac{a}{2}\right\rfloor+2\right)\cdots a.$$

Observe that $(\lfloor\frac{a}{2}\rfloor+1)(\lfloor\frac{a}{2}\rfloor+2)\cdots a$ is a product of $\lceil\frac{a}{2}\rceil$ integers not exceeding $a$. This leads to a contradiction when $a$ is even since $\lceil\frac{a}{2}\rceil=\frac{a}{2}\leqslant c$ and $M$ is a product of $c$ integers exceeding $a$.

When $a$ is odd, we can further deduce that $1+M\mid (\frac{a+3}{2})(\frac{a+5}{2})\cdots a$ since $\lfloor\frac{a}{2}\rfloor+1=\frac{a+1}{2}\mid a+1$. Now $(\frac{a+3}{2})(\frac{a+5}{2})\cdots a$ is a product of $\frac{a-1}{2}\leqslant c$ numbers not exceeding $a$, and we get a contradiction.


## Solution-2

As in Solution 1, we may assume that $a<b$ and let $c=b-a$. Suppose, to the contrary, that $a\leqslant 2c+1$. From $a!+b!\mid a!b!$, we have

$$N=1+(a+1)(a+2)\cdots(a+c)\mid (a+c)!,$$

which implies that all prime factors of $N$ are at most $a+c$.

Let $p$ be a prime factor of $N$. If $p\leqslant c$ or $p\geqslant a+1$, then $p$ divides one of $a+1,\ldots,a+c$ which is impossible. Hence $a\geqslant p\geqslant c+1$. Furthermore, we must have $2p>a+c$; otherwise, $a+1\leqslant 2c+2\leqslant 2p\leqslant a+c$ so $p\mid N-1$, again impossible. Thus, we have $p\in(\frac{a+c}{2},a]$, and $p^2\nmid(a+c)!$ since $2p>a+c$. Therefore, $p^2\nmid N$ as well.

If $a\leqslant c+2$, then the interval $(\frac{a+c}{2},a]$ contains at most one integer and hence at most one prime number, which has to be $a$. Since $p^2\nmid N$, we must have $N=p=a$ or $N=1$, which is absurd since $N>a\geqslant 1$. Thus, we have $a\geqslant c+3$, and so $\frac{a+c+1}{2}\geqslant c+2$. It follows that $p$ lies in the interval $[c+2,a]$.

Thus, every prime appearing in the prime factorization of $N$ lies in the interval $[c+2,a]$, and its exponent is exactly $1$. So we must have $N\mid (c+2)(c+3)\cdots a$. However, $(c+2)(c+3)\cdots a$ is a product of $a-c-1\leqslant c$ numbers not exceeding $a$, so it is less than $N$. This is a contradiction.

### Comment 2

The original problem statement also asks to determine when the equality $3a=2b+2$ holds. It can be checked that the answer is $(a,b)=(2,2),(4,5)$.



# <lo-sample/> WW.IMOSHL.2015.N3

Let $m$ and $n$ be positive integers such that $m>n$. Define $x_k=(m+k)/(n+k)$ for $k=1,2,\ldots,n+1$. Prove that if all the numbers $x_1,x_2,\ldots,x_{n+1}$ are integers, then $x_1x_2\cdots x_{n+1}-1$ is divisible by an odd prime.

<small>

* domain:NT
* source:Austria
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Assume that $x_1,x_2,\ldots,x_{n+1}$ are integers. Define the integers

$$a_k=x_k-1=\frac{m+k}{n+k}-1=\frac{m-n}{n+k}>0$$

for $k=1,2,\ldots,n+1$.

Let $P=x_1x_2\cdots x_{n+1}-1$. We need to prove that $P$ is divisible by an odd prime, or in other words, that $P$ is not a power of $2$. To this end, we investigate the powers of $2$ dividing the numbers $a_k$.

Let $2^d$ be the largest power of $2$ dividing $m-n$, and let $2^c$ be the largest power of $2$ not exceeding $2n+1$. Then $2n+1\leqslant 2^{c+1}-1$, and so $n+1\leqslant 2^c$. We conclude that $2^c$ is one of the numbers $n+1,n+2,\ldots,2n+1$, and that it is the only multiple of $2^c$ appearing among these numbers. Let $\ell$ be such that $n+\ell=2^c$. Since $\frac{m-n}{n+\ell}$ is an integer, we have $d\geqslant c$. Therefore, $2^{d-c+1}\nmid a_\ell=\frac{m-n}{n+\ell}$, while $2^{d-c+1}\mid a_k$ for all $k\in\{1,\ldots,n+1\}\setminus\{\ell\}$.

Computing modulo $2^{d-c+1}$, we get

$$P=(a_1+1)(a_2+1)\cdots(a_{n+1}+1)-1\equiv(a_\ell+1)\cdot 1^n-1\equiv a_\ell\not\equiv 0\pmod{2^{d-c+1}}.$$

Therefore, $2^{d-c+1}\nmid P$.

On the other hand, for any $k\in\{1,\ldots,n+1\}\setminus\{\ell\}$, we have $2^{d-c+1}\mid a_k$. So $P\geqslant a_k\geqslant 2^{d-c+1}$, and it follows that $P$ is not a power of $2$.

### Comment

Instead of attempting to show that $P$ is not a power of $2$, one may try to find an odd factor of $P$ (greater than $1$) as follows:

From $a_k=\frac{m-n}{n+k}\in\mathbb Z_{>0}$, we get that $m-n$ is divisible by $n+1,n+2,\ldots,2n+1$, and thus it is also divisible by their least common multiple $L$. So $m-n=qL$ for some positive integer $q$; hence $x_k=q\cdot\frac{L}{n+k}+1$.

Then, since $n+1\leqslant 2^c=n+\ell\leqslant 2n+1\leqslant 2^{c+1}-1$, we have $2^c\mid L$, but $2^{c+1}\nmid L$. So $\frac{L}{n+\ell}$ is odd, while $\frac{L}{n+k}$ is even for $k\ne\ell$. Computing modulo $2q$ yields

$$x_1x_2\cdots x_{n+1}-1\equiv(q+1)\cdot 1^n-1\equiv q\pmod{2q}.$$

Thus, $x_1x_2\cdots x_{n+1}-1=2qr+q=q(2r+1)$ for some integer $r$.

Since $x_1x_2\cdots x_{n+1}-1\geqslant x_1x_2-1\geqslant(q+1)^2-1>q$, we have $r\geqslant 1$. This implies that $x_1x_2\cdots x_{n+1}-1$ is divisible by an odd prime.



# <lo-sample/> WW.IMOSHL.2015.N4

Suppose that $a_0,a_1,\ldots$ and $b_0,b_1,\ldots$ are two sequences of positive integers satisfying $a_0,b_0\geqslant 2$ and

$$a_{n+1}=\gcd(a_n,b_n)+1,\qquad b_{n+1}=\operatorname{lcm}(a_n,b_n)-1$$

for all $n\geqslant 0$. Prove that the sequence $(a_n)$ is eventually periodic; in other words, there exist integers $N\geqslant 0$ and $t>0$ such that $a_{n+t}=a_n$ for all $n\geqslant N$.

<small>

* domain:NT
* source:France
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $s_n=a_n+b_n$. Notice that if $a_n\mid b_n$, then $a_{n+1}=a_n+1$, $b_{n+1}=b_n-1$ and $s_{n+1}=s_n$. So, $a_n$ increases by $1$ and $s_n$ does not change until the first index is reached with $a_n\nmid s_n$. Define

$$W_n=\{m\in\mathbb Z_{>0}:m\geqslant a_n\text{ and }m\nmid s_n\}\quad\text{and}\quad w_n=\min W_n.$$

*Claim 1.* The sequence $(w_n)$ is non-increasing.

*Proof.* If $a_n\mid b_n$ then $a_{n+1}=a_n+1$. Due to $a_n\mid s_n$, we have $a_n\notin W_n$. Moreover $s_{n+1}=s_n$; therefore, $W_{n+1}=W_n$ and $w_{n+1}=w_n$.

Otherwise, if $a_n\nmid b_n$, then $a_n\nmid s_n$, so $a_n\in W_n$ and thus $w_n=a_n$. We show that $a_n\in W_{n+1}$; this implies $w_{n+1}\leqslant a_n=w_n$. By the definition of $W_{n+1}$, we need that $a_n\geqslant a_{n+1}$ and $a_n\nmid s_{n+1}$. The first relation holds because of $\gcd(a_n,b_n)<a_n$. For the second relation, observe that in $s_{n+1}=\gcd(a_n,b_n)+\operatorname{lcm}(a_n,b_n)$, the second term is divisible by $a_n$, but the first term is not. So $a_n\nmid s_{n+1}$; that completes the proof of the claim.

Let $w=\min_n w_n$ and let $N$ be an index with $w=w_N$. Due to Claim 1, we have $w_n=w$ for all $n\geqslant N$.

Let $g_n=\gcd(w,s_n)$. As we have seen, starting from an arbitrary index $n\geqslant N$, the sequence $a_n,a_{n+1},\ldots$ increases by $1$ until it reaches $w$, which is the first value not dividing $s_n$; then it drops to $\gcd(w,s_n)+1=g_n+1$.

*Claim 2.* The sequence $(g_n)$ is constant for $n\geqslant N$.

*Proof.* If $a_n\mid b_n$, then $s_{n+1}=s_n$ and hence $g_{n+1}=g_n$. Otherwise we have $a_n=w$,

$$\gcd(a_n,b_n)=\gcd(a_n,s_n)=\gcd(w,s_n)=g_n,$$

$$s_{n+1}=\gcd(a_n,b_n)+\operatorname{lcm}(a_n,b_n)=g_n+\frac{a_nb_n}{g_n}=g_n+\frac{w(s_n-w)}{g_n}, \tag{1}$$

and

$$g_{n+1}=\gcd(w,s_{n+1})=\gcd\left(w,\ g_n+\frac{s_n-w}{g_n}w\right)=\gcd(w,g_n)=g_n.$$

Let $g=g_N$. We have proved that the sequence $(a_n)$ eventually repeats the following cycle:

$$g+1\mapsto g+2\mapsto\ldots\mapsto w\mapsto g+1.$$


## Solution-2

By Claim 1 in the first solution, we have $a_n\leqslant w_n\leqslant w_0$, so the sequence $(a_n)$ is bounded, and hence it has only finitely many values.

Let $M=\operatorname{lcm}(a_1,a_2,\ldots)$, and consider the sequence $b_n$ modulo $M$. Let $r_n$ be the remainder of $b_n$, divided by $M$. For every index $n$, since $a_n\mid M\mid b_n-r_n$, we have $\gcd(a_n,b_n)=\gcd(a_n,r_n)$, and therefore

$$a_{n+1}=\gcd(a_n,r_n)+1.$$

Moreover,

$$\begin{aligned}
r_{n+1}&\equiv b_{n+1}=\operatorname{lcm}(a_n,b_n)-1=\frac{a_n}{\gcd(a_n,b_n)}b_n-1\\
&=\frac{a_n}{\gcd(a_n,r_n)}b_n-1\equiv\frac{a_n}{\gcd(a_n,r_n)}r_n-1\pmod M.
\end{aligned}$$

Hence, the pair $(a_n,r_n)$ uniquely determines the pair $(a_{n+1},r_{n+1})$. Since there are finitely many possible pairs, the sequence of pairs $(a_n,r_n)$ is eventually periodic; in particular, the sequence $(a_n)$ is eventually periodic.

### Comment

We show that there are only four possibilities for $g$ and $w$ (as defined in Solution 1), namely

$$(w,g)\in\bigl\{(2,1),(3,1),(4,2),(5,1)\bigr\}. \tag{2}$$

This means that the sequence $(a_n)$ eventually repeats one of the following cycles:

$$(2),\quad (2,3),\quad (3,4),\quad \text{or}\quad (2,3,4,5). \tag{3}$$

Using the notation of Solution 1, for $n\geqslant N$ the sequence $(a_n)$ has a cycle $(g+1,g+2,\ldots,w)$ such that $g=\gcd(w,s_n)$. By the observations in the proof of Claim 2, the numbers $g+1,\ldots,w-1$ all divide $s_n$; so the number $L=\operatorname{lcm}(g+1,g+2,\ldots,w-1)$ also divides $s_n$. Moreover, $g$ also divides $w$.

Now choose any $n\geqslant N$ such that $a_n=w$. By (1), we have

$$s_{n+1}=g+\frac{w(s_n-w)}{g}=s_n\cdot\frac{w}{g}-\frac{w^2-g^2}{g}.$$

Since $L$ divides both $s_n$ and $s_{n+1}$, it also divides the number $T=\frac{w^2-g^2}{g}$.

Suppose first that $w\geqslant 6$, which yields $g+1\leqslant\frac{w}{2}+1\leqslant w-2$. Then $(w-2)(w-1)\mid L\mid T$, so we have either $w^2-g^2\geqslant 2(w-1)(w-2)$, or $g=1$ and $w^2-g^2=(w-1)(w-2)$. In the former case we get $(w-1)(w-5)+(g^2-1)\leqslant 0$ which is false by our assumption. The latter equation rewrites as $3w=3$, so $w=1$, which is also impossible.

Now we are left with the cases when $w\leqslant 5$ and $g\mid w$. The case $(w,g)=(4,1)$ violates the condition $L\mid\frac{w^2-g^2}{g}$; all other such pairs are listed in (2).

In the table below, for each pair $(w,g)$, we provide possible sequences $(a_n)$ and $(b_n)$. That shows that the cycles shown in (3) are indeed possible.

$$\begin{array}{llll}
w=2 & g=1 & a_n=2 & b_n=2\cdot 2^n+1 \\
w=3 & g=1 & (a_{2k},a_{2k+1})=(2,3) & (b_{2k},b_{2k+1})=(6\cdot 3^k+2,6\cdot 3^k+1) \\
w=4 & g=2 & (a_{2k},a_{2k+1})=(3,4) & (b_{2k},b_{2k+1})=(12\cdot 2^k+3,12\cdot 2^k+2) \\
w=5 & g=1 & (a_{4k},\ldots,a_{4k+3})=(2,3,4,5) & (b_{4k},\ldots,b_{4k+3})=(6\cdot 5^k+4,\ldots,6\cdot 5^k+1)
\end{array}$$



# <lo-sample/> WW.IMOSHL.2015.N5

Determine all triples $(a,b,c)$ of positive integers for which $ab-c$, $bc-a$, and $ca-b$ are powers of $2$.

*Explanation: A power of $2$ is an integer of the form $2^n$, where $n$ denotes some nonnegative integer.*

<small>

* domain:NT
* source:Serbia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:There are sixteen such triples, namely $(2,2,2)$, the three permutations of $(2,2,3)$, and the six permutations of each of $(2,6,11)$ and $(3,5,7)$.

</small>

## Solution-1

**Answer:** There are sixteen such triples, namely $(2,2,2)$, the three permutations of $(2,2,3)$, and the six permutations of each of $(2,6,11)$ and $(3,5,7)$.

It can easily be verified that these sixteen triples are as required. Now let $(a,b,c)$ be any triple with the desired property. If we would have $a=1$, then both $b-c$ and $c-b$ were powers of $2$, which is impossible since their sum is zero; because of symmetry, this argument shows $a,b,c\geqslant 2$.

*Case 1. Among $a$, $b$, and $c$ there are at least two equal numbers.*

Without loss of generality we may suppose that $a=b$. Then $a^2-c$ and $a(c-1)$ are powers of $2$. The latter tells us that actually $a$ and $c-1$ are powers of $2$. So there are nonnegative integers $\alpha$ and $\gamma$ with $a=2^\alpha$ and $c=2^\gamma+1$. Since $a^2-c=2^{2\alpha}-2^\gamma-1$ is a power of $2$ and thus incongruent to $-1$ modulo $4$, we must have $\gamma\leqslant 1$. Moreover, each of the terms $2^{2\alpha}-2$ and $2^{2\alpha}-3$ can only be a power of $2$ if $\alpha=1$. It follows that the triple $(a,b,c)$ is either $(2,2,2)$ or $(2,2,3)$.

*Case 2. The numbers $a$, $b$, and $c$ are distinct.*

Due to symmetry we may suppose that

$$2\leqslant a<b<c. \tag{1}$$

We are to prove that the triple $(a,b,c)$ is either $(2,6,11)$ or $(3,5,7)$. By our hypothesis, there exist three nonnegative integers $\alpha$, $\beta$, and $\gamma$ such that

$$bc-a=2^\alpha, \tag{2}$$

$$ac-b=2^\beta, \tag{3}$$

$$\text{and}\quad ab-c=2^\gamma. \tag{4}$$

Evidently we have

$$\alpha>\beta>\gamma. \tag{5}$$

Depending on how large $a$ is, we divide the argument into two further cases.

*Case 2.1. $a=2$.*

We first prove that $\gamma=0$. Assume for the sake of contradiction that $\gamma>0$. Then $c$ is even by $(4)$ and, similarly, $b$ is even by $(5)$ and $(3)$. So the left-hand side of $(2)$ is congruent to $2$ modulo $4$, which is only possible if $bc=4$. As this contradicts $(1)$, we have thereby shown that $\gamma=0$, i.e., that $c=2b-1$.

Now $(3)$ yields $3b-2=2^\beta$. Due to $b>2$ this is only possible if $\beta\geqslant 4$. If $\beta=4$, then we get $b=6$ and $c=2\cdot 6-1=11$, which is a solution. It remains to deal with the case $\beta\geqslant 5$. Now $(2)$ implies

$$9\cdot 2^\alpha=9b(2b-1)-18=(3b-2)(6b+1)-16=2^\beta(2^{\beta+1}+5)-16,$$

and by $\beta\geqslant 5$ the right-hand side is not divisible by $32$. Thus $\alpha\leqslant 4$ and we get a contradiction to $(5)$.

*Case 2.2. $a \geqslant 3$.*

Pick an integer $\vartheta \in \{-1,+1\}$ such that $c-\vartheta$ is not divisible by $4$. Now

$$2^\alpha+\vartheta\cdot 2^\beta=(bc-a\vartheta^2)+\vartheta(ca-b)=(b+a\vartheta)(c-\vartheta)$$

is divisible by $2^\beta$ and, consequently, $b+a\vartheta$ is divisible by $2^{\beta-1}$. On the other hand, $2^\beta=ac-b>(a-1)c\geqslant 2c$ implies in view of $(1)$ that $a$ and $b$ are smaller than $2^{\beta-1}$. All this is only possible if $\vartheta=1$ and $a+b=2^{\beta-1}$. Now $(3)$ yields

$$ac-b=2(a+b), \tag{6}$$

whence $4b>a+3b=a(c-1)\geqslant ab$, which in turn yields $a=3$.

So $(6)$ simplifies to $c=b+2$ and $(2)$ tells us that $b(b+2)-3=(b-1)(b+3)$ is a power of $2$. Consequently, the factors $b-1$ and $b+3$ are powers of $2$ themselves. Since their difference is $4$, this is only possible if $b=5$ and thus $c=7$. Thereby the solution is complete.


## Solution-2

**Answer:** There are sixteen such triples, namely $(2,2,2)$, the three permutations of $(2,2,3)$, and the six permutations of each of $(2,6,11)$ and $(3,5,7)$.

As in the beginning of the first solution, we observe that $a,b,c\geqslant 2$. Depending on the parities of $a$, $b$, and $c$ we distinguish three cases.

*Case 1. The numbers $a$, $b$, and $c$ are even.*

Let $2^A$, $2^B$, and $2^C$ be the largest powers of $2$ dividing $a$, $b$, and $c$ respectively. We may assume without loss of generality that $1\leqslant A\leqslant B\leqslant C$. Now $2^B$ is the highest power of $2$ dividing $ac-b$, whence $ac-b=2^B\leqslant b$. Similarly, we deduce $bc-a=2^A\leqslant a$. Adding both estimates we get $(a+b)c\leqslant 2(a+b)$, whence $c\leqslant 2$. So $c=2$ and thus $A=B=C=1$; moreover, we must have had equality throughout, i.e., $a=2^A=2$ and $b=2^B=2$. We have thereby found the solution $(a,b,c)=(2,2,2)$.

*Case 2. The numbers $a$, $b$, and $c$ are odd.*

If any two of these numbers are equal, say $a=b$, then $ac-b=a(c-1)$ has a nontrivial odd divisor and cannot be a power of $2$. Hence $a$, $b$, and $c$ are distinct. So we may assume without loss of generality that $a<b<c$.

Let $\alpha$ and $\beta$ denote the nonnegative integers for which $bc-a=2^\alpha$ and $ac-b=2^\beta$ hold. Clearly, we have $\alpha>\beta$, and thus $2^\beta$ divides

$$a\cdot 2^\alpha-b\cdot 2^\beta=a(bc-a)-b(ac-b)=b^2-a^2=(b+a)(b-a).$$

Since $a$ is odd, it is not possible that both factors $b+a$ and $b-a$ are divisible by $4$. Consequently, one of them has to be a multiple of $2^{\beta-1}$. Hence one of the numbers $2(b+a)$ and $2(b-a)$ is divisible by $2^\beta$ and in either case we have

$$ac-b=2^\beta\leqslant 2(a+b). \tag{7}$$

This in turn yields $(a-1)b<ac-b<4b$ and thus $a=3$ (recall that $a$ is odd and larger than $1$). Substituting this back into $(7)$ we learn $c\leqslant b+2$. But due to the parity $b<c$ entails that $b+2\leqslant c$ holds as well. So we get $c=b+2$ and from $bc-a=(b-1)(b+3)$ being a power of $2$ it follows that $b=5$ and $c=7$.

*Case 3. Among $a$, $b$, and $c$ both parities occur.*

Without loss of generality, we suppose that $c$ is odd and that $a\leqslant b$. We are to show that $(a,b,c)$ is either $(2,2,3)$ or $(2,6,11)$. As at least one of $a$ and $b$ is even, the expression $ab-c$ is odd; since it is also a power of $2$, we obtain

$$ab-c=1. \tag{8}$$

If $a=b$, then $c=a^2-1$, and from $ac-b=a(a^2-2)$ being a power of $2$ it follows that both $a$ and $a^2-2$ are powers of $2$, whence $a=2$. This gives rise to the solution $(2,2,3)$.

We may suppose $a < b$ from now on. As usual, we let $\alpha > \beta$ denote the integers satisfying

$$2^\alpha = bc-a \quad\text{and}\quad 2^\beta = ac-b. \tag{9}$$

If $\beta = 0$ it would follow that $ac-b = ab-c = 1$ and hence that $b = c = 1$, which is absurd. So $\beta$ and $\alpha$ are positive and consequently $a$ and $b$ are even. Substituting $c = ab-1$ into $(9)$ we obtain

$$2^\alpha = ab^2-(a+b), \tag{10}$$

$$\text{and}\quad 2^\beta = a^2b-(a+b). \tag{11}$$

The addition of both equation yields $2^\alpha+2^\beta = (ab-2)(a+b)$. Now $ab-2$ is even but not divisible by $4$, so the highest power of $2$ dividing $a+b$ is $2^{\beta-1}$. For this reason, the equations $(10)$ and $(11)$ show that the highest powers of $2$ dividing either of the numbers $ab^2$ and $a^2b$ is likewise $2^{\beta-1}$. Thus there is an integer $\tau \geqslant 1$ together with odd integers $A$, $B$, and $C$ such that $a = 2^\tau A$, $b = 2^\tau B$, $a+b = 2^{3\tau}C$, and $\beta = 1+3\tau$.

Notice that $A+B = 2^{2\tau}C \geqslant 4C$. Moreover, $(11)$ entails $A^2B-C = 2$. Thus $8 = 4A^2B-4C \geqslant 4A^2B-A-B \geqslant A^2(3B-1)$. Since $A$ and $B$ are odd with $A < B$, this is only possible if $A = 1$ and $B = 3$. Finally, one may conclude $C = 1$, $\tau = 1$, $a = 2$, $b = 6$, and $c = 11$. We have thereby found the triple $(2,6,11)$. This completes the discussion of the third case, and hence the solution.

### Comment

In both solutions, there are many alternative ways to proceed in each of its cases. Here we present a different treatment of the part “$a < b$” of Case $3$ in Solution $2$, assuming that $(8)$ and $(9)$ have already been written down:

Put $d = \gcd(a,b)$ and define the integers $p$ and $q$ by $a = dp$ and $b = dq$; notice that $p < q$ and $\gcd(p,q) = 1$. Now $(8)$ implies $c = d^2pq-1$ and thus we have

$$\begin{aligned}
2^\alpha &= d(d^2pq^2-p-q)\\
\text{and}\quad 2^\beta &= d(d^2p^2q-p-q).
\end{aligned} \tag{12}$$

Now $2^\beta$ divides $2^\alpha-2^\beta = d^3pq(q-p)$ and, as $p$ and $q$ are easily seen to be coprime to $d^2p^2q-p-q$, it follows that

$$(d^2p^2q-p-q)\mid d^2(q-p). \tag{13}$$

In particular, we have $d^2p^2q-p-q \leqslant d^2(q-p)$, i.e., $d^2(p^2q+p-q) \leqslant p+q$. As $p^2q+p-q > 0$, this may be weakened to $p^2q+p-q \leqslant p+q$. Hence $p^2q \leqslant 2q$, which is only possible if $p = 1$.

Going back to $(13)$, we get

$$(d^2q-q-1)\mid d^2(q-1). \tag{14}$$

Now $2(d^2q-q-1) \leqslant d^2(q-1)$ would entail $d^2(q+1) \leqslant 2(q+1)$ and thus $d = 1$. But this would tell us that $a = dp = 1$, which is absurd. This argument proves $2(d^2q-q-1) > d^2(q-1)$ and in the light of $(14)$ it follows that $d^2q-q-1 = d^2(q-1)$, i.e., $q = d^2-1$. Plugging this together with $p = 1$ into $(12)$ we infer $2^\beta = d^3(d^2-2)$. Hence $d$ and $d^2-2$ are powers of $2$. Consequently, $d = 2$, $q = 3$, $a = 2$, $b = 6$, and $c = 11$, as desired.



# <lo-sample/> WW.IMOSHL.2015.N6

Let $\mathbb{Z}_{>0}$ denote the set of positive integers. Consider a function $f:\mathbb{Z}_{>0}\to\mathbb{Z}_{>0}$. For any $m,n\in\mathbb{Z}_{>0}$ we write $f^n(m)=\underbrace{f(f(\ldots f}_{n}(m)\ldots))$. Suppose that $f$ has the following two properties:

(i) If $m,n\in\mathbb{Z}_{>0}$, then $\frac{f^n(m)-m}{n}\in\mathbb{Z}_{>0}$;

(ii) The set $\mathbb{Z}_{>0}\setminus\{f(n)\mid n\in\mathbb{Z}_{>0}\}$ is finite.

Prove that the sequence $f(1)-1,f(2)-2,f(3)-3,\ldots$ is periodic.

<small>

* domain:NT
* source:Singapore
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We split the solution into three steps. In the first of them, we show that the function $f$ is injective and explain how this leads to a useful visualization of $f$. Then comes the second step, in which most of the work happens: its goal is to show that for any $n\in\mathbb{Z}_{>0}$ the sequence $n,f(n),f^2(n),\ldots$ is an arithmetic progression. Finally, in the third step we put everything together, thus solving the problem.

**Step 1.** We commence by checking that $f$ is injective. For this purpose, we consider any $m,k\in\mathbb{Z}_{>0}$ with $f(m)=f(k)$. By $(i)$, every positive integer $n$ has the property that

$$\frac{k-m}{n}=\frac{f^n(m)-m}{n}-\frac{f^n(k)-k}{n}$$

is a difference of two integers and thus integral as well. But for $n=|k-m|+1$ this is only possible if $k=m$. Thereby, the injectivity of $f$ is established.

Now recall that due to condition $(ii)$ there are finitely many positive integers $a_1,\ldots,a_k$ such that $\mathbb{Z}_{>0}$ is the disjoint union of $\{a_1,\ldots,a_k\}$ and $\{f(n)\mid n\in\mathbb{Z}_{>0}\}$. Notice that by plugging $n=1$ into condition $(i)$ we get $f(m)>m$ for all $m\in\mathbb{Z}_{>0}$.

We contend that every positive integer $n$ may be expressed uniquely in the form $n=f^j(a_i)$ for some $j\geqslant 0$ and $i\in\{1,\ldots,k\}$. The uniqueness follows from the injectivity of $f$. The existence can be proved by induction on $n$ in the following way. If $n\in\{a_1,\ldots,a_k\}$, then we may take $j=0$; otherwise there is some $n'<n$ with $f(n')=n$ to which the induction hypothesis may be applied.

The result of the previous paragraph means that every positive integer appears exactly once in the following infinite picture, henceforth referred to as “the Table”:

$$\begin{array}{|c|c|c|c|c}
\hline
a_1 & f(a_1) & f^2(a_1) & f^3(a_1) & \ldots\\
\hline
a_2 & f(a_2) & f^2(a_2) & f^3(a_2) & \ldots\\
\hline
\vdots & \vdots & \vdots & \vdots & \\
\hline
a_k & f(a_k) & f^2(a_k) & f^3(a_k) & \ldots\\
\hline
\end{array}$$

The Table

**Step 2.** Our next goal is to prove that each row of the Table is an arithmetic progression. Assume contrariwise that the number $t$ of rows which are arithmetic progressions would satisfy $0\leqslant t<k$. By permuting the rows if necessary we may suppose that precisely the first $t$ rows are arithmetic progressions, say with steps $T_1,\ldots,T_t$. Our plan is to find a further row that is “not too sparse” in an asymptotic sense, and then to prove that such a row has to be an arithmetic progression as well.

Let us write $T=\operatorname{lcm}(T_1,T_2,\ldots,T_t)$ and $A=\max\{a_1,a_2,\ldots,a_t\}$ if $t>0$; and $T=1$ and $A=0$ if $t=0$. For every integer $n\geqslant A$, the interval $\Delta_n=[n+1,n+T]$ contains exactly $T/T_i$ elements of the $i^{\text{th}}$ row ($1\leqslant i\leqslant t$). Therefore, the number of elements from the last $(k-t)$ rows of the Table contained in $\Delta_n$ does not depend on $n\geqslant A$. It is not possible that none of these intervals $\Delta_n$ contains an element from the $k-t$ last rows, because infinitely many numbers appear in these rows. It follows that for each $n\geqslant A$ the interval $\Delta_n$ contains at least one member from these rows.

This yields that for every positive integer $d$, the interval $[A+1,A+(d+1)(k-t)T]$ contains at least $(d+1)(k-t)$ elements from the last $k-t$ rows; therefore, there exists an index $x$ with $t+1\leqslant x\leqslant k$, possibly depending on $d$, such that our interval contains at least $d+1$ elements from the $x^{\text{th}}$ row. In this situation we have

$$f^d(a_x)\leqslant A+(d+1)(k-t)T.$$

Finally, since there are finitely many possibilities for $x$, there exists an index $x\geqslant t+1$ such that the set

$$X=\left\{d\in\mathbb Z_{>0}\mid f^d(a_x)\leqslant A+(d+1)(k-t)T\right\}$$

is infinite. Thereby we have found the “dense row” promised above.

By assumption $(i)$, for every $d\in X$ the number

$$\beta_d=\frac{f^d(a_x)-a_x}{d}$$

is a positive integer not exceeding

$$\frac{A+(d+1)(k-t)T}{d}\leqslant\frac{Ad+2d(k-t)T}{d}=A+2(k-t)T.$$

This leaves us with finitely many choices for $\beta_d$, which means that there exists a number $T_x$ such that the set

$$Y=\left\{d\in X\mid\beta_d=T_x\right\}$$

is infinite. Notice that we have $f^d(a_x)=a_x+d\cdot T_x$ for all $d\in Y$.

Now we are prepared to prove that the numbers in the $x^{\text{th}}$ row form an arithmetic progression, thus coming to a contradiction with our assumption. Let us fix any positive integer $j$. Since the set $Y$ is infinite, we can choose a number $y\in Y$ such that $y-j>\left|f^j(a_x)-(a_x+jT_x)\right|$. Notice that both numbers

$$f^y(a_x)-f^j(a_x)=f^{y-j}\bigl(f^j(a_x)\bigr)-f^j(a_x)\quad\text{and}\quad f^y(a_x)-(a_x+jT_x)=(y-j)T_x$$

are divisible by $y-j$. Thus, the difference between these numbers is also divisible by $y-j$. Since the absolute value of this difference is less than $y-j$, it has to vanish, so we get $f^j(a_x)=a_x+j\cdot T_x$.

Hence, it is indeed true that all rows of the Table are arithmetic progressions.

*Step 3.* Keeping the above notation in force, we denote the step of the $i^{\text{th}}$ row of the table by $T_i$. Now we claim that we have $f(n)-n=f(n+T)-(n+T)$ for all $n\in\mathbb Z_{>0}$, where

$$T=\operatorname{lcm}(T_1,\ldots,T_k).$$

To see this, let any $n\in\mathbb Z_{>0}$ be given and denote the index of the row in which it appears in the Table by $i$. Then we have $f^j(n)=n+j\cdot T_i$ for all $j\in\mathbb Z_{>0}$, and thus indeed

$$f(n+T)-f(n)=f^{1+T/T_i}(n)-f(n)=(n+T+T_i)-(n+T_i)=T.$$

This concludes the solution.

### Comment 1

There are some alternative ways to complete the second part once the index $x$ corresponding to a “dense row” is found. For instance, one may show that for some integer $T_x^*$ the set

$$Y^*=\{j\in\mathbb{Z}_{>0}\mid f^{j+1}(a_x)-f^j(a_x)=T_x^*\}$$

is infinite, and then one may conclude with a similar divisibility argument.

### Comment 2

It may be checked that, conversely, any way to fill out the Table with finitely many arithmetic progressions so that each positive integer appears exactly once, gives rise to a function $f$ satisfying the two conditions mentioned in the problem. For example, we may arrange the positive integers as follows:

$$\begin{array}{|c|c|c|c|c|c}
\hline
2&4&6&8&10&\ldots\\
\hline
1&5&9&13&17&\ldots\\
\hline
3&7&11&15&19&\ldots\\
\hline
\end{array}$$

This corresponds to the function

$$f(n)=\begin{cases}
n+2&\text{if }n\text{ is even;}\\
n+4&\text{if }n\text{ is odd.}
\end{cases}$$

As this example shows, it is not true that the function $n\mapsto f(n)-n$ has to be constant.



# <lo-sample/> WW.IMOSHL.2015.N7

Let $\mathbb{Z}_{>0}$ denote the set of positive integers. For any positive integer $k$, a function $f:\mathbb{Z}_{>0}\to\mathbb{Z}_{>0}$ is called *$k$-good* if $\gcd(f(m)+n,f(n)+m)\leqslant k$ for all $m\ne n$. Find all $k$ such that there exists a $k$-good function.

<small>

* domain:NT
* source:Canada
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$k\geqslant 2$.

</small>

## Solution-1

**Answer:** $k\geqslant 2$.

For any function $f:\mathbb{Z}_{>0}\to\mathbb{Z}_{>0}$, let $G_f(m,n)=\gcd(f(m)+n,f(n)+m)$. Note that a $k$-good function is also $(k+1)$-good for any positive integer $k$. Hence, it suffices to show that there does not exist a $1$-good function and that there exists a $2$-good function.

We first show that there is no $1$-good function. Suppose that there exists a function $f$ such that $G_f(m,n)=1$ for all $m\ne n$. Now, if there are two distinct even numbers $m$ and $n$ such that $f(m)$ and $f(n)$ are both even, then $2\mid G_f(m,n)$, a contradiction. A similar argument holds if there are two distinct odd numbers $m$ and $n$ such that $f(m)$ and $f(n)$ are both odd. Hence we can choose an even $m$ and an odd $n$ such that $f(m)$ is odd and $f(n)$ is even. This also implies that $2\mid G_f(m,n)$, a contradiction.

We now construct a $2$-good function. Define $f(n)=2^{g(n)+1}-n-1$, where $g$ is defined recursively by $g(1)=1$ and $g(n+1)=(2^{g(n)+1})!$.

For any positive integers $m>n$, set

$$A=f(m)+n=2^{g(m)+1}-m+n-1,\qquad B=f(n)+m=2^{g(n)+1}-n+m-1.$$

We need to show that $\gcd(A,B)\leqslant 2$. First, note that $A+B=2^{g(m)+1}+2^{g(n)+1}-2$ is not divisible by $4$, so that $4\nmid\gcd(A,B)$. Now we suppose that there is an odd prime $p$ for which $p\mid\gcd(A,B)$ and derive a contradiction.

We first claim that $2^{g(m-1)+1}\geqslant B$. This is a rather weak bound; one way to prove it is as follows. Observe that $g(k+1)>g(k)$ and hence $2^{g(k+1)+1}\geqslant 2^{g(k)+1}+1$ for every positive integer $k$. By repeatedly applying this inequality, we obtain $2^{g(m-1)+1}\geqslant 2^{g(n)+1}+(m-1)-n=B$.

Now, since $p\mid B$, we have $p-1<B\leqslant 2^{g(m-1)+1}$, so that $p-1\mid (2^{g(m-1)+1})!=g(m)$. Hence $2^{g(m)}\equiv 1\pmod p$, which yields $A+B\equiv 2^{g(n)+1}\pmod p$. However, since $p\mid A+B$, this implies that $p=2$, a contradiction.


## Solution-2

**Answer:** $k\geqslant 2$.

We provide an alternative construction of a $2$-good function $f$.

Let $\mathcal P$ be the set consisting of $4$ and all odd primes. For every $p\in\mathcal P$, we say that a number $a\in\{0,1,\ldots,p-1\}$ is *$p$-useful* if $a\not\equiv -a\pmod p$. Note that a residue modulo $p$ which is neither $0$ nor $2$ is $p$-useful (the latter is needed only when $p=4$).

We will construct $f$ recursively; in some steps, we will also define a $p$-useful number $a_p$. After the $m^{\text{th}}$ step, the construction will satisfy the following conditions:

(i) The values of $f(n)$ have already been defined for all $n\leqslant m$, and $p$-useful numbers $a_p$ have already been defined for all $p\leqslant m+2$;

(ii) If $n\leqslant m$ and $p\leqslant m+2$, then $f(n)+n\not\equiv a_p\pmod p$;

(iii) $\gcd(f(n_1)+n_2,f(n_2)+n_1)\leqslant 2$ for all $n_1<n_2\leqslant m$.

If these conditions are satisfied, then $f$ will be a $2$-good function.

*Step 1.* Set $f(1)=1$ and $a_3=1$. Clearly, all the conditions are satisfied.

*Step $m$, for $m\geqslant 2$.* We need to determine $f(m)$ and, if $m+2\in\mathcal P$, the number $a_{m+2}$.

*Defining $f(m)$.* Let $X_m=\{p\in\mathcal P:p\mid f(n)+m\text{ for some }n<m\}$. We will determine $f(m)\bmod p$ for all $p\in X_m$ and then choose $f(m)$ using the Chinese Remainder Theorem.

Take any $p\in X_m$. If $p\leqslant m+1$, then we define $f(m)\equiv -a_p-m\pmod p$. Otherwise, if $p\geqslant m+2$, then we define $f(m)\equiv 0\pmod p$.

*Defining $a_{m+2}$.* Now let $p=m+2$ and suppose that $p\in\mathcal P$. We choose $a_p$ to be a residue modulo $p$ that is not congruent to $0$, $2$, or $f(n)+n$ for any $n\leqslant m$. Since $f(1)+1=2$, there are at most $m+1<p$ residues to avoid, so we can always choose a remaining residue.

We first check that $(ii)$ is satisfied. We only need to check it if $p=m+2$ or $n=m$. In the former case, we have $f(n)+n\not\equiv a_p\pmod p$ by construction. In the latter case, if $n=m$ and $p\leqslant m+1$, then we have $f(m)+m\equiv -a_p\not\equiv a_p\pmod p$, where we make use of the fact that $a_p$ is $p$-useful.

Now we check that $(iii)$ holds. Suppose, to the contrary, that $p\mid\gcd\bigl(f(n)+m,f(m)+n\bigr)$ for some $n<m$. Then $p\in X_m$ and $p\mid f(m)+n$. If $p\geqslant m+2$, then $0\equiv f(m)+n\equiv n\pmod p$, which is impossible since $n<m<p$.

Otherwise, if $p\leqslant m+1$, then

$$0\equiv\bigl(f(m)+n\bigr)+\bigl(f(n)+m\bigr)\equiv\bigl(f(n)+n\bigr)+\bigl(f(m)+m\bigr)\equiv\bigl(f(n)+n\bigr)-a_p\pmod p.$$

This implies that $f(n)+n\equiv a_p\pmod p$, a contradiction with $(ii)$.

### Comment 1

For any $p\in\mathcal P$, we may also define $a_p$ at step $m$ for an arbitrary $m\leqslant p-2$. The construction will work as long as we define a finite number of $a_p$ at each step.

### Comment 2

When attempting to construct a $2$-good function $f$ recursively, the following way seems natural. Start with setting $f(1)=1$. Next, for each integer $m>1$, introduce the set $X_m$ like in Solution $2$ and define $f(m)$ so as to satisfy

$$\begin{aligned}
f(m)&\equiv f(m-p)\pmod p &&\text{for all }p\in X_m\text{ with }p<m,\quad\text{and}\\
f(m)&\equiv 0\pmod p &&\text{for all }p\in X_m\text{ with }p\geqslant m.
\end{aligned}$$

This construction might seem to work. Indeed, consider a fixed $p\in\mathcal P$, and suppose that $p$ divides $\gcd\bigl(f(n)+m,f(m)+n\bigr)$ for some $n<m$. Choose such $m$ and $n$ so that $\max(m,n)$ is minimal. Then $p\in X_m$. We can check that $p<m$, so that the construction implies that $p$ divides $\gcd\bigl(f(n)+(m-p),f(m-p)+n\bigr)$. Since $\max(n,m-p)<\max(m,n)$, this *almost* leads to a contradiction—the only trouble is the possibility that $n=m-p$. However, this flaw may happen to be not so easy to fix.

We will present one possible way to repair this argument in the next comment.

### Comment 3

There are many recursive constructions for a $2$-good function $f$. Here we sketch one general approach which may be specified in different ways. For convenience, we denote by $\mathbb Z_p$ the set of residues modulo $p$; all operations on elements of $\mathbb Z_p$ are also performed modulo $p$.

The general structure is the same as in Solution $2$, i.e. using the Chinese Remainder Theorem to successively determine $f(m)$. But instead of designating a common “safe” residue $a_p$ for future steps, we act as follows.

For every $p\in\mathcal P$, in some step of the process we define $p$ subsets $B_p^{(1)},B_p^{(2)},\ldots,B_p^{(p)}\subset\mathbb Z_p$. The meaning of these sets is that

$$f(m)+m\text{ should be congruent to some element in }B_p^{(i)}\text{ whenever }m\equiv i\pmod p\text{ for }i\in\mathbb Z_p. \tag{1}$$

Moreover, in every such subset we specify a *safe* element $b_p^{(i)}\in B_p^{(i)}$. The meaning now is that in future steps, it is safe to set $f(m)+m\equiv b_p^{(i)}\pmod p$ whenever $m\equiv i\pmod p$. In view of $(1)$, this safety will follow from the condition that $p\nmid\gcd\bigl(b_p^{(i)}+(j-i),c^{(j)}-(j-i)\bigr)$ for all $j\in\mathbb Z_p$ and all $c^{(j)}\in B_p^{(j)}$. In turn, this condition can be rewritten as

$$-b_p^{(i)}\notin B_p^{(j)},\qquad\text{where}\quad j\equiv i-b_p^{(i)}\pmod p. \tag{2}$$

The construction in Solution 2 is equivalent to setting $b_p^{(i)}=-a_p$ and $B_p^{(i)}=\mathbb{Z}_p\setminus\{a_p\}$ for all $i$. However, there are different, more technical specifications of our approach.

One may view the (incomplete) construction in Comment 2 as defining $B_p^{(i)}$ and $b_p^{(i)}$ at step $p-1$ by setting $B_p^{(0)}=\{b_p^{(0)}\}=\{0\}$ and $B_p^{(i)}=\{b_p^{(i)}\}=\{f(i)+i\ \operatorname{mod} p\}$ for every $i=1,2,\ldots,p-1$. However, this construction violates $(2)$ as soon as some number of the form $f(i)+i$ is divisible by some $p$ with $i+2\leqslant p\in\mathcal{P}$, since then $-b_p^{(i)}=b_p^{(i)}\in B_p^{(i)}$.

Here is one possible way to repair this construction. For all $p\in\mathcal{P}$, we define the sets $B_p^{(i)}$ and the elements $b_p^{(i)}$ at step $(p-2)$ as follows. Set $B_p^{(1)}=\{b_p^{(1)}\}=\{2\}$ and $B_p^{(-1)}=B_p^{(0)}=\{b_p^{(-1)}\}=\{b_p^{(0)}\}=\{-1\}$. Next, for all $i=2,\ldots,p-2$, define $B_p^{(i)}=\{i,f(i)+i\ \operatorname{mod} p\}$ and $b_p^{(i)}=i$. One may see that these definitions agree with both $(1)$ and $(2)$.



# <lo-sample/> WW.IMOSHL.2015.N8

For every positive integer $n$ with prime factorization $n=\prod_{i=1}^{k}p_i^{\alpha_i}$, define

$$\Upsilon(n)=\sum_{i:\,p_i>10^{100}}\alpha_i.$$

That is, $\Upsilon(n)$ is the number of prime factors of $n$ greater than $10^{100}$, counted with multiplicity.

Find all strictly increasing functions $f:\mathbb Z\to\mathbb Z$ such that

$$\Upsilon\bigl(f(a)-f(b)\bigr)\leqslant\Upsilon(a-b)\qquad\text{for all integers }a\text{ and }b\text{ with }a>b. \tag{1}$$

<small>

* domain:NT
* source:Brazil
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=ax+b$, where $b$ is an arbitrary integer, and $a$ is an arbitrary positive integer with $\Upsilon(a)=0$.

</small>

## Solution-1

**Answer:** $f(x)=ax+b$, where $b$ is an arbitrary integer, and $a$ is an arbitrary positive integer with $\Upsilon(a)=0$.

A straightforward check shows that all the functions listed in the answer satisfy the problem condition. It remains to show the converse.

Assume that $f$ is a function satisfying the problem condition. Notice that the function $g(x)=f(x)-f(0)$ also satisfies this condition. Replacing $f$ by $g$, we assume from now on that $f(0)=0$; then $f(n)>0$ for any positive integer $n$. Thus, we aim to prove that there exists a positive integer $a$ with $\Upsilon(a)=0$ such that $f(n)=an$ for all $n\in\mathbb Z$.

We start by introducing some notation. Set $N=10^{100}$. We say that a prime $p$ is *large* if $p>N$, and $p$ is *small* otherwise; let $\mathcal S$ be the set of all small primes. Next, we say that a positive integer is *large* or *small* if all its prime factors are such (thus, the number $1$ is the unique number which is both large and small). For a positive integer $k$, we denote the greatest large divisor of $k$ and the greatest small divisor of $k$ by $L(k)$ and $S(k)$, respectively; thus, $k=L(k)S(k)$.

We split the proof into three steps.

*Step 1. We prove that for every large $k$, we have $k\mid f(a)-f(b)\iff k\mid a-b$. In other words, $L\bigl(f(a)-f(b)\bigr)=L(a-b)$ for all integers $a$ and $b$ with $a>b$.*

We use induction on $k$. The base case $k=1$ is trivial. For the induction step, assume that $k_0$ is a large number, and that the statement holds for all large numbers $k$ with $k<k_0$.

*Claim 1.* For any integers $x$ and $y$ with $0<x-y<k_0$, the number $k_0$ does not divide $f(x)-f(y)$.

*Proof.* Assume, to the contrary, that $k_0\mid f(x)-f(y)$. Let $\ell=L(x-y)$; then $\ell\leqslant x-y<k_0$. By the induction hypothesis, $\ell\mid f(x)-f(y)$, and thus $\operatorname{lcm}(k_0,\ell)\mid f(x)-f(y)$. Notice that $\operatorname{lcm}(k_0,\ell)$ is large, and $\operatorname{lcm}(k_0,\ell)\geqslant k_0>\ell$. But then

$$\Upsilon\bigl(f(x)-f(y)\bigr)\geqslant\Upsilon\bigl(\operatorname{lcm}(k_0,\ell)\bigr)>\Upsilon(\ell)=\Upsilon(x-y),$$

which is impossible.

Now we complete the induction step. By Claim 1, for every integer $a$ each of the sequences

$$f(a),f(a+1),\ldots,f(a+k_0-1)\quad\text{and}\quad f(a+1),f(a+2),\ldots,f(a+k_0)$$

forms a complete residue system modulo $k_0$. This yields $f(a)\equiv f(a+k_0)\pmod{k_0}$. Thus, $f(a)\equiv f(b)\pmod{k_0}$ whenever $a\equiv b\pmod{k_0}$.

Finally, if $a\not\equiv b\pmod{k_0}$ then there exists an integer $b'$ such that $b'\equiv b\pmod{k_0}$ and $|a-b'|<k_0$. Then $f(b)\equiv f(b')\not\equiv f(a)\pmod{k_0}$. The induction step is proved.

*Step 2. We prove that for some small integer $a$ there exist infinitely many integers $n$ such that $f(n)=an$. In other words, $f$ is linear on some infinite set.*

We start with the following general statement.

*Claim 2.* There exists a constant $c$ such that $f(t)<ct$ for every positive integer $t>N$.

*Proof.* Let $d$ be the product of all small primes, and let $\alpha$ be a positive integer such that $2^\alpha>f(N)$. Then, for every $p\in\mathcal S$ the numbers $f(0),f(1),\ldots,f(N)$ are distinct modulo $p^\alpha$. Set $P=d^\alpha$ and $c=P+f(N)$.

Choose any integer $t>N$. Due to the choice of $\alpha$, for every $p\in\mathcal S$ there exists at most one nonnegative integer $i\leqslant N$ with $p^\alpha\mid f(t)-f(i)$. Since $|\mathcal S|<N$, we can choose a nonnegative integer $j\leqslant N$ such that $p^\alpha\nmid f(t)-f(j)$ for all $p\in\mathcal S$. Therefore, $S\bigl(f(t)-f(j)\bigr)<P$.

On the other hand, Step 1 shows that $L\bigl(f(t)-f(j)\bigr)=L(t-j)\leqslant t-j$. Since $0\leqslant j\leqslant N$, this yields

$$f(t)=f(j)+L\bigl(f(t)-f(j)\bigr)\cdot S\bigl(f(t)-f(j)\bigr)<f(N)+(t-j)P\leqslant\bigl(P+f(N)\bigr)t=ct.$$

Now let $\mathcal T$ be the set of large primes. For every $t\in\mathcal T$, Step 1 implies $L\bigl(f(t)\bigr)=t$, so the ratio $f(t)/t$ is an integer. Now Claim 2 leaves us with only finitely many choices for this ratio, which means that there exists an infinite subset $\mathcal T'\subseteq\mathcal T$ and a positive integer $a$ such that $f(t)=at$ for all $t\in\mathcal T'$, as required.

Since $L(t)=L\bigl(f(t)\bigr)=L(a)L(t)$ for all $t\in\mathcal T'$, we get $L(a)=1$, so the number $a$ is small.

*Step 3. We show that $f(x)=ax$ for all $x\in\mathbb Z$.*

Let $R_i=\bigl\{x\in\mathbb Z:x\equiv i\pmod{N!}\bigr\}$ denote the residue class of $i$ modulo $N!$.

*Claim 3.* Assume that for some $r$, there are infinitely many $n\in R_r$ such that $f(n)=an$. Then $f(x)=ax$ for all $x\in R_{r+1}$.

*Proof.* Choose any $x\in R_{r+1}$. By our assumption, we can select $n\in R_r$ such that $f(n)=an$ and $|n-x|>\bigl|f(x)-ax\bigr|$. Since $n-x\equiv r-(r+1)=-1\pmod{N!}$, the number $|n-x|$ is large. Therefore, by Step 1 we have $f(x)\equiv f(n)=an\equiv ax\pmod{n-x}$, so $n-x\mid f(x)-ax$. Due to the choice of $n$, this yields $f(x)=ax$.

To complete Step 3, notice that the set $\mathcal T'$ found in Step 2 contains infinitely many elements of some residue class $R_i$. Applying Claim 3, we successively obtain that $f(x)=ax$ for all $x\in R_{i+1},R_{i+2},\ldots,R_{i+N!}=R_i$. This finishes the solution.

### Comment 1

As the proposer also mentions, one may also consider the version of the problem where the condition $(1)$ is replaced by the condition that $L\bigl(f(a)-f(b)\bigr)=L(a-b)$ for all integers $a$ and $b$ with $a>b$. This allows to remove of Step 1 from the solution.

### Comment 2

Step 2 is the main step of the solution. We sketch several different approaches allowing to perform this step using statements which are weaker than Claim 2.

*Approach 1.* Let us again denote the product of all small primes by $d$. We focus on the values $f(d^i)$, $i\geqslant 0$. In view of Step 1, we have $L\bigl(f(d^i)-f(d^k)\bigr)=L(d^i-d^k)=d^{i-k}-1$ for all $i>k\geqslant 0$.

Acting similarly to the beginning of the proof of Claim 2, one may choose a number $\alpha\geqslant 0$ such that the residues of the numbers $f(d^i)$, $i=0,1,\ldots,N$, are distinct modulo $p^\alpha$ for each $p\in\mathcal S$. Then, for every $i>N$, there exists an exponent $k=k(i)\leqslant N$ such that $S\bigl(f(d^i)-f(d^k)\bigr)<P=d^\alpha$.

Since there are only finitely many options for $k(i)$, as well as for the corresponding numbers $S\bigl(f(d^i)-f(d^k)\bigr)$, there exists an infinite set $I$ of exponents $i>N$ such that $k(i)$ attains the same value $k_0$ for all $i\in I$, and such that, moreover, $S\bigl(f(d^i)-f(d^{k_0})\bigr)$ attains the same value $s_0$ for all $i\in I$. Therefore, for all such $i$ we have

$$f(d^i)=f(d^{k_0})+L\bigl(f(d^i)-f(d^{k_0})\bigr)\cdot S\bigl(f(d^i)-f(d^{k_0})\bigr)=f(d^{k_0})+\bigl(d^{i-k_0}-1\bigr)s_0,$$

which means that $f$ is linear on the infinite set $\{d^i:i\in I\}$ (although with rational coefficients).

Finally, one may implement the relation $f(d^i)\equiv f(1)\pmod{d^i-1}$ in order to establish that in fact $f(d^i)/d^i$ is a (small and fixed) integer for all $i\in I$.

*Approach 2.* Alternatively, one may start with the following lemma.

*Lemma.* There exists a positive constant $c$ such that

$$L\left(\prod_{i=1}^{3N}(f(k)-f(i))\right)=\prod_{i=1}^{3N}L(f(k)-f(i))\geqslant c(f(k))^{2N}$$

for all $k>3N$.

*Proof.* Let $k$ be an integer with $k>3N$. Set $\Pi=\prod_{i=1}^{3N}(f(k)-f(i))$.

Notice that for every prime $p\in S$, at most one of the numbers in the set

$$\mathcal H=\{f(k)-f(i):1\leqslant i\leqslant 3N\}$$

is divisible by a power of $p$ which is greater than $f(3N)$; we say that such elements of $\mathcal H$ are *bad*. Now, for each element $h\in\mathcal H$ which is not bad we have $S(h)\leqslant f(3N)^N$, while the bad elements do not exceed $f(k)$. Moreover, there are less than $N$ bad elements in $\mathcal H$. Therefore,

$$S(\Pi)=\prod_{h\in\mathcal H}S(h)\leqslant (f(3N))^{3N^2}\cdot(f(k))^N.$$

This easily yields the lemma statement in view of the fact that $L(\Pi)S(\Pi)=\Pi\geqslant\mu(f(k))^{3N}$ for some absolute constant $\mu$.

As a corollary of the lemma, one may get a weaker version of Claim $2$ stating that there exists a positive constant $C$ such that $f(k)\leqslant Ck^{3/2}$ for all $k>3N$. Indeed, from Step $1$ we have

$$k^{3N}\geqslant\prod_{i=1}^{3N}L(k-i)=\prod_{i=1}^{3N}L(f(k)-f(i))\geqslant c(f(k))^{2N},$$

so $f(k)\leqslant c^{-1/(2N)}k^{3/2}$.

To complete Step $2$ now, set $a=f(1)$. Due to the estimates above, we may choose a positive integer $n_0$ such that $|f(n)-an|<\frac{n(n-1)}{2}$ for all $n\geqslant n_0$.

Take any $n\geqslant n_0$ with $n\equiv 2\pmod{N!}$. Then $L(f(n)-f(0))=L(n)=n/2$ and $L(f(n)-f(1))=L(n-1)=n-1$; these relations yield $f(n)\equiv f(0)=0\equiv an\pmod{n/2}$ and $f(n)\equiv f(1)=a\equiv an\pmod{n-1}$, respectively. Thus, $\frac{n(n-1)}{2}\mid f(n)-an$, which shows that $f(n)=an$ in view of the estimate above.

### Comment 3

In order to perform Step $3$, it suffices to establish the equality $f(n)=an$ for any infinite set of values of $n$. However, if this set has some good structure, then one may find easier ways to complete this step.

For instance, after showing, as in Approach $2$, that $f(n)=an$ for all $n\geqslant n_0$ with $n\equiv 2\pmod{N!}$, one may proceed as follows. Pick an arbitrary integer $x$ and take any large prime $p$ which is greater than $|f(x)-ax|$. By the Chinese Remainder Theorem, there exists a positive integer $n>\max(x,n_0)$ such that $n\equiv 2\pmod{N!}$ and $n\equiv x\pmod p$. By Step $1$, we have $f(x)\equiv f(n)=an\equiv ax\pmod p$. Due to the choice of $p$, this is possible only if $f(x)=ax$.
